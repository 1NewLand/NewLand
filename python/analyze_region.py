#!/usr/bin/env python3
"""
Inventaire des terres nouvelles - analyse d'une region a partir du raster 'code'
exporte par Earth Engine (bandes : code int32, n0, n1, n2, n8 uint8).

code = somme_k c_k << (3k), k = 0..8 (periodes E0..E8)
c_k : 0 indetermine, 1 eau, 2 glace, 3 terre, 4 non-terre mixte (eau+glace)

Sorties (GeoPackage) :
  - nl_entities : terres nouvelles (polygones) avec attributs
  - e8_islands  : toutes les iles de E8 >= unite minimale, avec statut a la reference
  - e8_nunataks : toutes les terres de E8 entourees de glace, avec statut

v0.5 (4 novembre 2026, PROTOCOLE.md) : raster auxiliaire 'aux' (int32 : bits 0-6 pente en degres, 7 eau du MNT (WBM),
8 glace vers 2000 (GIMP ou RGI 7), 9-14 w2 = observations EAU a la reference, 15-20 n2 = observations valides a la
reference, 21-26 i2 = observations GLACE a la reference).
  R1 : EAU ou MELANGE (reference et fin) -> INDETERMINE si pente > 10 deg ou altitude > 20 m, sauf eau du MNT ou glace 2000.
  R2 : pour le statut 'revelee', la glace de reference ne relie que si w2 <= 10 % de n2.
  Surfaces des polygones en EPSG:6931 (equivalente).

v0.6 (8 novembre 2026, PROTOCOLE.md) : bande 'aux6' (int32 : bits 0-6 w8, 7-13 i8, 14-20 l8 = observations EAU,
GLACE, TERRE scene par scene en 2022-2025 ; bit 21 ocean du MNT ; bit 22 a moins de 1 km de l'ocean du MNT).
Regles R1' (ombres), R2' (glace qui relie), R3 (neige tardive symetrique), R4 (mer de l'anneau), R5 (glace posee
sur l'ile), R6 (controle par le relief 2011-2015) et statut redefini : voir run_v06().
v0.6.1 (9 novembre 2026, amendement avant test) : --r2 open (A1) et --r3_islands no (A2) par defaut.
"""
import argparse, json, math, sys
import numpy as np
import rasterio
from rasterio import features
from scipy import ndimage as ndi
import geopandas as gpd
from shapely.geometry import shape
from shapely.ops import unary_union

EPOCH_YEARS = [(1972, 1976), (1977, 1983), (1984, 1990), (1991, 1999), (2000, 2005),
               (2006, 2012), (2013, 2017), (2018, 2020), (2021, 2025)]
WATER, ICE, LAND, MIX = 1, 2, 3, 4
NONLAND = (WATER, ICE, MIX)


def decode_blocks(code, nrows=512):
    """Derive per-pixel products row-block by row-block to limit memory.
    Returns uint8 arrays: ref_k (255 none), ref_c, c8, em (255 none), nonmono flag."""
    H, W = code.shape
    ref_k = np.full((H, W), 255, np.uint8)
    ref_c = np.zeros((H, W), np.uint8)
    c8 = np.zeros((H, W), np.uint8)
    em = np.full((H, W), 255, np.uint8)
    nonmono = np.zeros((H, W), np.uint8)
    for r0 in range(0, H, nrows):
        blk = code[r0:r0 + nrows].astype(np.int64)
        cs = np.stack([((blk >> (3 * k)) & 7).astype(np.uint8) for k in range(9)])  # (9,h,w)
        # baseline: first determined among E0..E2
        rk = np.full(blk.shape, 255, np.uint8); rc = np.zeros(blk.shape, np.uint8)
        for k in (2, 1, 0):
            m = cs[k] > 0
            rk[m] = k; rc[m] = cs[k][m]
        c8b = cs[8]
        # emergence: smallest k > ref_k such that c_k == LAND and all c_j (j>=k) in {LAND, 0}
        ok_suffix = np.ones(blk.shape, bool)
        emb = np.full(blk.shape, 255, np.uint8)
        for k in range(8, -1, -1):
            ok_suffix &= (cs[k] == LAND) | (cs[k] == 0)
            cand = ok_suffix & (cs[k] == LAND) & (rk != 255) & (k > rk)
            emb[cand] = k
        # non-monotonic: some land epoch strictly between ref_k and em that is followed by non-land
        nm = np.zeros(blk.shape, bool)
        seen_land = np.zeros(blk.shape, bool)
        for k in range(9):
            after_ref = (rk != 255) & (k > rk) & ((emb == 255) | (k < emb))
            nm |= seen_land & after_ref & np.isin(cs[k], NONLAND)
            seen_land |= after_ref & (cs[k] == LAND)
        ref_k[r0:r0 + nrows] = rk; ref_c[r0:r0 + nrows] = rc
        c8[r0:r0 + nrows] = c8b; em[r0:r0 + nrows] = emb; nonmono[r0:r0 + nrows] = nm
    return ref_k, ref_c, c8, em, nonmono


def ring(mask_bbox, it=1):
    d = ndi.binary_dilation(mask_bbox, structure=np.ones((3, 3), bool), iterations=it)
    return d & ~mask_bbox


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('raster')
    ap.add_argument('out_gpkg')
    ap.add_argument('--min_px', type=int, default=56)       # 0.0504 km2 at 30 m
    ap.add_argument('--min_inradius_px', type=float, default=2.0)  # width >= ~120 m
    ap.add_argument('--region', default='')
    ap.add_argument('--packed', action='store_true', help='int32 band packed by TN.mainPacked (pilot: bf2)')
    ap.add_argument('--aux', default='', help='aux raster aligned with the main raster (TN.auxV05); "band2" = band 2 of the main file')
    ap.add_argument('--rules', default='v05', choices=['v04', 'v05', 'v06'])
    ap.add_argument('--aux6', default='', help='aux6 raster aligned with the main raster (TN.aux6); "band3" = band 3 of the main file')
    ap.add_argument('--slope_max', type=float, default=10.0)
    ap.add_argument('--z_max', type=float, default=20.0)
    ap.add_argument('--w2_max', type=float, default=0.10)
    ap.add_argument('--g8_max_km2', type=float, default=500.0)
    ap.add_argument('--r2', default='open', choices=['strict', 'open', 'permissive'])   # v0.6.1 : open (amendement A1)
    ap.add_argument('--r3_islands', default='no', choices=['yes', 'no'])   # v0.6.1 : no (amendement A2)
    ap.add_argument('--r6b_ratio', type=float, default=3.0)
    a = ap.parse_args()
    if a.rules == 'v06':
        return run_v06(a)

    with rasterio.open(a.raster) as src:
        raw = src.read(1)
        nod = src.read_masks(1) == 0
        tr, crs = src.transform, src.crs
        if a.packed:
            # bits 0-5 n8, 6-8 E2, 9-20 dem, 24-26 E8, 27-30 n2  (see tn_lib.js TN.packBF)
            r64 = raw.astype(np.int64)
            n8 = (r64 & 63).astype(np.uint8)
            dem = ((r64 >> 9) & 4095).astype(np.int16)
            code = (((r64 >> 6) & 7) << 6 | ((r64 >> 24) & 7) << 24).astype(np.int32)
            nod |= raw == 0
            del r64
        else:
            code = raw
            n8 = src.read(5) if src.count >= 5 else None
            dem = src.read(6) if src.count >= 6 else None
        aux = None
        if a.aux == 'band2':
            aux = src.read(2).astype(np.int32)
        del raw
    if a.aux and a.aux != 'band2':
        with rasterio.open(a.aux) as sa:
            assert sa.transform == tr and sa.shape == nod.shape, 'aux raster must be aligned with the main raster'
            aux = sa.read(1).astype(np.int32)
    if a.rules == 'v05' and aux is None:
        sys.exit('rules v05 need --aux')
    px_km2 = abs(tr.a * tr.e) / 1e6
    code[nod] = 0
    ref_k, ref_c, c8, em, nonmono = decode_blocks(code)
    del code
    r1_ref = r1_e8 = np.zeros(nod.shape, bool)
    glacier_ref = (ref_c == ICE)
    if a.rules == 'v05':
        slope = (aux & 127).astype(np.uint8)
        wbm = ((aux >> 7) & 1).astype(bool)
        ice00 = ((aux >> 8) & 1).astype(bool)
        w2 = ((aux >> 9) & 63).astype(np.uint8)
        n2f = ((aux >> 15) & 63).astype(np.uint8)
        demv = dem if dem is not None else np.zeros(nod.shape, np.int16)
        suspect = ((slope > a.slope_max) | (demv > a.z_max)) & ~wbm & ~ice00
        r1_ref = suspect & np.isin(ref_c, (WATER, MIX))
        r1_e8 = suspect & np.isin(c8, (WATER, MIX))
        ref_c = np.where(r1_ref, 0, ref_c).astype(np.uint8)
        c8 = np.where(r1_e8, 0, c8).astype(np.uint8)
        # R2: reference ice counts as a connection only if (almost) never seen as open water
        glacier_ref = (ref_c == ICE) & (w2.astype(np.float32) <= a.w2_max * np.maximum(n2f, 1))
        print('R1: ref water->undet', int(r1_ref.sum()), 'px ; E8 water->undet', int(r1_e8.sum()), 'px ; R2: ref ice not glacier',
              int(((ref_c == ICE) & ~glacier_ref).sum()), 'px', file=sys.stderr)
        del slope, wbm, ice00, w2, n2f, suspect

    nl = (c8 == LAND) & np.isin(ref_c, NONLAND)
    nl &= ~nod
    # remove slivers: opening 3x3 then inradius test per component
    nl = ndi.binary_opening(nl, structure=np.ones((3, 3), bool))
    lab, nlab = ndi.label(nl, structure=np.ones((3, 3), int))
    print('raw new-land components after opening:', nlab, file=sys.stderr)
    sizes = np.bincount(lab.ravel())
    keep = np.zeros(nlab + 1, bool); keep[1:] = sizes[1:] >= a.min_px
    objs = ndi.find_objects(lab)
    rows = []
    for i, sl in enumerate(objs, start=1):
        if sl is None or not keep[i]:
            continue
        sub = lab[sl] == i
        inr = ndi.distance_transform_edt(sub).max()
        if inr < a.min_inradius_px:
            keep[i] = False; continue
        rk = ref_k[sl][sub]; rc = ref_c[sl][sub]; e = em[sl][sub]; nmo = nonmono[sl][sub]
        ev = e[e != 255]
        rows.append(dict(
            lab=i, npx=int(sub.sum()), area_km2=float(sub.sum() * px_km2), inradius_m=float(inr * abs(tr.a)),
            ref_epoch=int(np.bincount(rk[rk != 255]).argmax()) if (rk != 255).any() else -1,
            ref_frac_water=float((rc == WATER).mean()), ref_frac_ice=float((rc == ICE).mean()), ref_frac_mix=float((rc == MIX).mean()),
            em_mode=int(np.bincount(ev).argmax()) if ev.size else -1,
            em_min=int(ev.min()) if ev.size else -1, em_max=int(ev.max()) if ev.size else -1,
            em_hist=json.dumps(np.bincount(ev, minlength=9).tolist()) if ev.size else '[]',
            frac_nonmono=float(nmo.mean()),
            n8_med=float(np.median(n8[sl][sub])) if n8 is not None else float('nan'),
            dem_med=float(np.median(dem[sl][sub])) if dem is not None else float('nan'),
            dem_max=float(np.max(dem[sl][sub])) if dem is not None else float('nan'),
        ))
    keepmask = keep[lab]
    lab_k = np.where(keepmask, lab, 0).astype(np.int32)
    geoms = {}
    for geom, val in features.shapes(lab_k, mask=lab_k > 0, transform=tr, connectivity=8):
        geoms.setdefault(int(val), []).append(shape(geom))
    for r in rows:
        r['geometry'] = unary_union(geoms[r['lab']])
    gdf = gpd.GeoDataFrame(rows, geometry='geometry', crs=crs) if rows else gpd.GeoDataFrame({'area_km2': []}, geometry=gpd.GeoSeries([], crs=crs), crs=crs)
    if len(gdf):
        gdf['ref_years'] = gdf.ref_epoch.map(lambda k: f"{EPOCH_YEARS[k][0]}-{EPOCH_YEARS[k][1]}" if k >= 0 else '')
        gdf['em_years'] = gdf.em_mode.map(lambda k: f"{EPOCH_YEARS[k][0]}-{EPOCH_YEARS[k][1]}" if k >= 0 else '')
        gdf['genesis_hint'] = np.where(gdf.ref_frac_ice + 0.5 * gdf.ref_frac_mix >= 0.5, 'G', 'W')
        # baseline 'water' well above sea level is more likely a cast shadow than a drained lake: flag for review
        gdf['flag_shadow'] = (gdf.ref_frac_water >= 0.5) & (gdf.dem_med > 60)
    gdf['region'] = a.region

    # ---------------- E8 topology: islands and nunataks (journal v0.4) -----------------
    # Footprint = E8 land, plus E8-undetermined pixels that were land at the baseline (land persists
    # unless observed otherwise; E8 'undetermined' is mostly late-season snow on land).
    # Surroundings measured on a ring 2-4 px away (60-120 m), skipping the mixed coastline pixel.
    land8 = (((c8 == LAND) | ((c8 == 0) & (ref_c == LAND))) & ~nod)
    lab8, n8lab = ndi.label(land8, structure=np.ones((3, 3), int))
    sizes8 = np.bincount(lab8.ravel())
    objs8 = ndi.find_objects(lab8)
    isl, nun = [], []
    H, W = c8.shape
    S3 = np.ones((3, 3), bool)

    def ring_stats(cls, sub, a, b):
        da = ndi.binary_dilation(sub, S3, iterations=a) if a > 0 else sub
        db = ndi.binary_dilation(sub, S3, iterations=b)
        rg = db & ~da
        rc = cls[rg]
        det = rc[rc > 0]
        if det.size == 0:
            return None, rg
        return dict(w=float((det == WATER).mean()), i=float((det == ICE).mean()), l=float((det == LAND).mean()),
                    m=float((det == MIX).mean()), det=float(det.size / rc.size)), rg

    # E2 connectivity: components of baseline non-water (land or grounded/sea ice) used to test whether
    # an E8 island was attached to a larger body (mainland, ice sheet, glacier tongue) at the baseline.
    nw2 = ((ref_c == LAND) | glacier_ref) & ~nod
    lab2, n2lab = ndi.label(nw2, structure=np.ones((3, 3), int))
    sizes2 = np.bincount(lab2.ravel())
    edge2 = np.zeros(n2lab + 1, bool)
    for e in (lab2[0, :], lab2[-1, :], lab2[:, 0], lab2[:, -1]):
        edge2[np.unique(e)] = True
    edge2[0] = False
    # E8 ice bodies: an island whose ring touches a large E8 ice body (a glacier or the ice sheet, or melange
    # continuous with them in the composite) may still be attached: flagged, not removed (v0.4).
    labI, nI = ndi.label((c8 == ICE) & ~nod, structure=np.ones((3, 3), int))
    szI = np.bincount(labI.ravel()) * px_km2
    szI[0] = 0
    PAD = 6
    for j, sl in enumerate(objs8, start=1):
        if sl is None or sizes8[j] < a.min_px:
            continue
        r0, r1 = sl[0].start - PAD, sl[0].stop + PAD
        q0, q1 = sl[1].start - PAD, sl[1].stop + PAD
        if r0 < 0 or q0 < 0 or r1 > H or q1 > W:
            continue  # topology unknown at the raster edge
        win = (slice(r0, r1), slice(q0, q1))
        sub = lab8[win] == j
        e8, rg = ring_stats(c8[win], sub, 1, 4)
        if e8 is None or e8['det'] < 0.4:
            continue
        fnod = float(nod[win][rg].mean())
        if fnod >= 0.3:
            continue
        kind = None
        if e8['l'] <= 0.10 and (e8['w'] + e8['m']) >= 0.80:
            kind = 'island'
        elif e8['l'] <= 0.10 and e8['i'] >= 0.80:
            kind = 'nunatak'
        if kind is None:
            continue
        c8_in = c8[win][sub]
        rc_in = ref_c[win][sub]
        old_land = float((rc_in == LAND).mean())
        undet_ref = float((rc_in == 0).mean())
        e2, _ = ring_stats(ref_c[win], sub, 1, 4)
        da = ndi.binary_dilation(sub, S3, iterations=1); db = ndi.binary_dilation(sub, S3, iterations=4)
        e2_und = float((ref_c[win][db & ~da] == 0).mean())
        nlfrac = float(nl[win][sub].mean())
        rec = dict(lab8=j, npx=int(sub.sum()), area_km2=float(sub.sum() * px_km2),
                   land8_strict_frac=float((c8_in == LAND).mean()),
                   ring8_water=e8['w'], ring8_mix=e8['m'], ring8_ice=e8['i'], ring8_land=e8['l'], ring8_det=e8['det'],
                   ring_nodata=fnod, old_land_frac=old_land, ref_undet_frac=undet_ref, newland_frac=nlfrac,
                   ref_ring_ice=(e2['i'] + e2['m'] * 0) if e2 else float('nan'), ref_ring_water=(e2['w'] + e2['m']) if e2 else float('nan'),
                   ref_ring_land=e2['l'] if e2 else float('nan'), ref_ring_undet=e2_und)
        li = labI[win][rg]
        li = li[li > 0]
        rec['ring_r1_e8'] = float(r1_e8[win][rg].mean())
        rec['ice_adj_km2'] = float(szI[np.unique(li)].max()) if li.size else 0.0
        rec['contact_glace_e8'] = bool(rec['ice_adj_km2'] > 50.0)
        if kind == 'island':
            l2 = lab2[win][sub]
            l2 = l2[l2 > 0]
            if l2.size:
                k2 = int(np.bincount(l2).argmax())
                comp2_px = int(sizes2[k2]); comp2_edge = bool(edge2[k2])
            else:
                comp2_px, comp2_edge = 0, False
            rec['ref_comp_px'] = comp2_px; rec['ref_comp_ratio'] = comp2_px / max(int(sub.sum()), 1); rec['ref_comp_edge'] = comp2_edge
            if undet_ref > 0.5 or e2 is None or e2_und > 0.5:
                st = 'reference_indeterminee'
            elif old_land < 0.2:
                st = 'nee'
            elif comp2_edge or rec['ref_comp_ratio'] > 3.0:
                st = 'revelee_candidate'   # attached at the baseline to a body >3x its size (or running off the scene)
            else:
                st = 'preexistante'
            rec['status'] = st; isl.append((rec, sub, win))
        else:
            if undet_ref > 0.5:
                st = 'reference_indeterminee'
            elif old_land < 0.2:
                st = 'nouveau'
            else:
                st = 'preexistant'
            rec['status'] = st; nun.append((rec, sub, win))

    def polys(items):
        out = []
        for rec, sub, win in items:
            t = rasterio.windows.transform(rasterio.windows.Window(win[1].start, win[0].start, sub.shape[1], sub.shape[0]), tr)
            gs = [shape(g) for g, v in features.shapes(sub.astype(np.uint8), mask=sub, transform=t, connectivity=8)]
            rec = dict(rec); rec['geometry'] = unary_union(gs); out.append(rec)
        return gpd.GeoDataFrame(out, geometry='geometry', crs=crs) if out else gpd.GeoDataFrame({'status': [], 'area_km2': [], 'contact_glace_e8': []}, geometry=gpd.GeoSeries([], crs=crs), crs=crs)

    gi, gn = polys(isl), polys(nun)
    for g in (gdf, gi, gn):
        if len(g):
            g['area_px_km2'] = g['area_km2']
            g['area_km2'] = g.geometry.to_crs(6931).area / 1e6
            c = g.geometry.representative_point().to_crs(4326)
            g['lon'] = c.x.round(5); g['lat'] = c.y.round(5)
    gdf.to_crs(4326).to_file(a.out_gpkg, layer='nl_entities', driver='GPKG')
    gi.to_crs(4326).to_file(a.out_gpkg, layer='e8_islands', driver='GPKG')
    gn.to_crs(4326).to_file(a.out_gpkg, layer='e8_nunataks', driver='GPKG')
    summ = dict(region=a.region, rules=a.rules, px_km2=px_km2, n_newland=len(gdf), newland_km2=float(gdf.area_km2.sum()) if len(gdf) else 0,
                islands=gi.status.value_counts().to_dict() if len(gi) else {}, nunataks=gn.status.value_counts().to_dict() if len(gn) else {})
    print(json.dumps(summ, indent=1))


def _edge_flags(lab, n):
    e = np.zeros(n + 1, bool)
    for v in (lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]):
        e[np.unique(v)] = True
    e[0] = False
    return e


def run_v06(a):
    """Regles v0.6 (PROTOCOLE.md, entree du 8 novembre 2026), sans reglage sur les donnees de test."""
    S3 = np.ones((3, 3), bool)
    S3i = np.ones((3, 3), int)
    with rasterio.open(a.raster) as src:
        raw = src.read(1)
        nod = (src.read_masks(1) == 0) | (raw == 0)
        tr, crs = src.transform, src.crs
        aux = src.read(2) if a.aux == 'band2' else None
        aux6 = src.read(3) if a.aux6 == 'band3' else None
    if aux is None:
        with rasterio.open(a.aux) as sa:
            assert sa.transform == tr and sa.shape == raw.shape, 'aux raster must be aligned with the main raster'
            aux = sa.read(1)
    if aux6 is None:
        with rasterio.open(a.aux6) as sb:
            assert sb.transform == tr and sb.shape == raw.shape, 'aux6 raster must be aligned with the main raster'
            aux6 = sb.read(1)
    raw = raw.astype(np.int32); aux = aux.astype(np.int32); aux6 = aux6.astype(np.int32)
    H, W = raw.shape
    px_km2 = abs(tr.a * tr.e) / 1e6
    c2 = ((raw >> 6) & 7).astype(np.uint8)
    c8 = ((raw >> 24) & 7).astype(np.uint8)
    dem = ((raw >> 9) & 4095).astype(np.int16)
    del raw
    slope = (aux & 127).astype(np.uint8)
    wbm = ((aux >> 7) & 1).astype(bool)
    ice00 = ((aux >> 8) & 1).astype(bool)
    w2 = ((aux >> 9) & 63).astype(np.int16)
    n2 = ((aux >> 15) & 63).astype(np.int16)
    i2 = ((aux >> 21) & 63).astype(np.int16)
    del aux
    w8 = (aux6 & 127).astype(np.int16)
    i8 = ((aux6 >> 7) & 127).astype(np.int16)
    l8 = ((aux6 >> 14) & 127).astype(np.int16)
    del aux6
    n8 = w8 + i8 + l8
    l2 = np.clip(n2 - w2 - i2, 0, None)
    ice_regime_open = (n8 >= 5) & (i8 <= 0.2 * n8)   # utilisé seulement par --r2 open (développement)
    del i8, i2
    c2[nod] = 0; c8[nod] = 0
    # R1' : ombres
    suspect = ((slope > a.slope_max) & ~wbm) | ((dem > a.z_max) & ~wbm & ~ice00)
    del slope
    r1_ref = suspect & np.isin(c2, (WATER, MIX))
    r1_e8 = suspect & np.isin(c8, (WATER, MIX))
    c2[r1_ref] = 0; c8[r1_e8] = 0
    # R3 : neige tardive, symetrique
    land8_rel = (l8 >= 3) & (l8 >= 0.25 * n8) & (w8 == 0) & ~wbm
    land8 = (c8 == LAND) | land8_rel
    land2cap = (c2 == LAND) | ((l2 >= 3) & (l2 >= 0.25 * n2) & (w2 == 0))
    del l8, l2
    # R2' : glace de reference qui relie
    if a.r2 == 'strict':        # R2' tel que pré-enregistré
        conn2 = (c2 == ICE) & (~wbm | (ice00 & (w2 == 0) & (n2 >= 5)))
    elif a.r2 == 'open':        # variante : sur l'eau du MNT, jamais vue ouverte et (glace vers 2000 ou mer libre de glace en été aujourd'hui)
        conn2 = (c2 == ICE) & (~wbm | ((w2 == 0) & (n2 >= 5) & (ice00 | ice_regime_open)))
    else:                       # variante permissive : sur l'eau du MNT, jamais vue ouverte
        conn2 = (c2 == ICE) & (~wbm | ((w2 == 0) & (n2 >= 5)))
    del ice_regime_open
    terrain2 = (land2cap | conn2) & ~nod
    # R4 : mer
    sea8 = (np.isin(c8, (WATER, MIX)) | (np.isin(c8, (ICE, 0)) & wbm) | (np.isin(c8, (ICE, 0)) & (w8 >= 2) & ~suspect)) & ~nod
    persist = (c8 == 0) & (c2 == LAND) & ~sea8
    landE = ((land8 if a.r3_islands == 'yes' else (c8 == LAND)) | persist) & ~nod   # terre de la topologie des iles
    print('R1: ref water->undet', int(r1_ref.sum()), '; E8 water->undet', int(r1_e8.sum()),
          '| R3: E8 relaxed land px', int((land8_rel & (c8 != LAND)).sum()), '; ref land-capable (not composite land)', int((land2cap & (c2 != LAND)).sum()),
          '| R2: ref ice connecting', int(conn2.sum()), 'of', int((c2 == ICE).sum()), file=sys.stderr)
    del r1_ref, r1_e8

    # ---------------- terre nouvelle ----------------
    nl = land8 & np.isin(c2, NONLAND) & ~land2cap & ~nod
    relaxed_nl = nl & land8_rel & (c8 != LAND)
    nl = ndi.binary_opening(nl, structure=S3)
    lab, nlab = ndi.label(nl, structure=S3i)
    print('raw new-land components after opening:', nlab, file=sys.stderr)
    sizes = np.bincount(lab.ravel())
    objs = ndi.find_objects(lab)
    rows = []
    keep = np.zeros(nlab + 1, bool)
    for i, sl in enumerate(objs, start=1):
        if sl is None or sizes[i] < a.min_px:
            continue
        sub = lab[sl] == i
        inr = ndi.distance_transform_edt(sub).max()
        if inr < a.min_inradius_px:
            continue
        keep[i] = True
        rc = c2[sl][sub]
        rows.append(dict(lab=i, npx=int(sub.sum()), area_km2=float(sub.sum() * px_km2), inradius_m=float(inr * abs(tr.a)),
                         ref_frac_water=float((rc == WATER).mean()), ref_frac_ice=float((rc == ICE).mean()), ref_frac_mix=float((rc == MIX).mean()),
                         frac_relaxed=float(relaxed_nl[sl][sub].mean()),
                         n8_med=float(np.median(n8[sl][sub])), dem_med=float(np.median(dem[sl][sub])), dem_max=float(np.max(dem[sl][sub]))))
    lab_k = np.where(keep[lab], lab, 0).astype(np.int32)
    del lab, relaxed_nl
    geoms = {}
    for geom, val in features.shapes(lab_k, mask=lab_k > 0, transform=tr, connectivity=8):
        geoms.setdefault(int(val), []).append(shape(geom))
    for r in rows:
        r['geometry'] = unary_union(geoms[r['lab']])
    del lab_k, geoms
    gdf = gpd.GeoDataFrame(rows, geometry='geometry', crs=crs) if rows else gpd.GeoDataFrame({'area_km2': []}, geometry=gpd.GeoSeries([], crs=crs), crs=crs)
    if len(gdf):
        gdf['ref_years'] = '1984-1990'
        gdf['em_years'] = '2022-2025'
        gdf['genesis_hint'] = np.where(gdf.ref_frac_ice + 0.5 * gdf.ref_frac_mix >= 0.5, 'G', 'W')
        gdf['flag_shadow'] = (gdf.ref_frac_water >= 0.5) & (gdf.dem_med > 60)
    gdf['region'] = a.region

    # ---------------- topologie 2022-2025 : iles et nunataks ----------------
    # R5 : corps de glace posee (jamais vue en eau, hors eaux du MNT) ; les petits rejoignent l'emprise
    g8 = (c8 == ICE) & (w8 == 0) & (n8 >= 5) & ~wbm & ~nod
    labG, nG = ndi.label(g8, structure=S3i)
    szG = np.bincount(labG.ravel(), minlength=nG + 1)
    smallG = (szG * px_km2 <= a.g8_max_km2) & ~_edge_flags(labG, nG)
    smallG[0] = False
    g8s = smallG[labG]
    del labG, g8
    foot = landE | g8s
    # R6 : terrain haut de 2011-2015
    high = ~wbm & (dem > 5) & ~ice00 & ~nod
    labH, nH = ndi.label(high, structure=S3i)
    szH = np.bincount(labH.ravel(), minlength=nH + 1)
    edgeH = _edge_flags(labH, nH)
    # composantes de reference (terre possible + glace qui relie)
    lab2, n2lab = ndi.label(terrain2, structure=S3i)
    sizes2 = np.bincount(lab2.ravel(), minlength=n2lab + 1)
    edge2 = _edge_flags(lab2, n2lab)
    # corps de glace rattaches en 2022-2025 (attribut contact_glace_e8)
    att = (c8 == ICE) & ~sea8 & ~nod
    labI, nI = ndi.label(att, structure=S3i)
    szI = np.bincount(labI.ravel(), minlength=nI + 1) * px_km2
    szI[0] = 0
    del att
    # classes de l'anneau : 0 indetermine, 1 mer, 2 glace, 3 terre
    rcls = np.zeros((H, W), np.uint8)
    rcls[sea8] = 1
    rcls[(c8 == ICE) & ~sea8] = 2
    rcls[landE] = 3
    rcls[nod] = 0
    labF, nF = ndi.label(foot, structure=S3i)
    sizesF = np.bincount(labF.ravel(), minlength=nF + 1)
    objsF = ndi.find_objects(labF)
    isl, nun, rej = [], [], []
    PAD = 6
    for j, sl in enumerate(objsF, start=1):
        if sl is None or sizesF[j] < a.min_px:
            continue
        r0, r1 = sl[0].start - PAD, sl[0].stop + PAD
        q0, q1 = sl[1].start - PAD, sl[1].stop + PAD
        if r0 < 0 or q0 < 0 or r1 > H or q1 > W:
            continue
        win = (slice(r0, r1), slice(q0, q1))
        sub = labF[win] == j
        lsub = landE[win] & sub
        land_px = int(lsub.sum())
        if land_px < a.min_px:
            continue
        da = ndi.binary_dilation(sub, S3, iterations=1)
        db = ndi.binary_dilation(sub, S3, iterations=4)
        rg = db & ~da
        fnod = float(nod[win][rg].mean())
        if fnod >= 0.3:
            continue
        rv = rcls[win][rg]
        det = rv > 0
        if det.mean() < 0.4:
            continue
        nd = det.sum()
        fl, fs, fi = (rv == 3).sum() / nd, (rv == 1).sum() / nd, (rv == 2).sum() / nd
        if fl <= 0.10 and fs >= 0.80:
            kind = 'island'
        elif fl <= 0.10 and fi >= 0.80:
            kind = 'nunatak'
        else:
            continue
        npx = int(sub.sum())
        c2in = c2[win][sub]
        ref_und = float((c2in == 0).mean())
        ring_ref_und = float((c2[win][rg] == 0).mean())
        t2 = terrain2[win] & sub
        frac_t2 = float(t2.sum() / npx)
        li = labI[win][rg]
        li = li[li > 0]
        ice_adj = float(szI[np.unique(li)].max()) if li.size else 0.0
        rec = dict(lab8=j, npx=npx, area_km2=float(npx * px_km2), land_px=land_px, g8_px=int((g8s[win] & sub).sum()),
                   ring_land=float(fl), ring_sea=float(fs), ring_ice=float(fi), ring_det=float(det.mean()), ring_nodata=fnod,
                   ref_terrain_frac=frac_t2, ref_land_frac=float(land2cap[win][sub].mean()), ref_undet_frac=ref_und, ref_ring_undet=ring_ref_und,
                   newland_frac=float(nl[win][sub].mean()), ice_adj_km2=ice_adj, contact_glace_e8=bool(ice_adj > 50.0))
        if kind == 'island':
            r6a = float((~wbm[win][lsub]).mean())
            hs = high[win] & sub
            if hs.any():
                kh = int(np.bincount(labH[win][hs]).argmax())
                r6b_ratio, r6b_edge = float(szH[kh] / npx), bool(edgeH[kh])
            else:
                r6b_ratio, r6b_edge = 0.0, False
            rec.update(r6a_terrain_frac=r6a, r6b_ratio=r6b_ratio, r6b_edge=r6b_edge)
            if t2.any():
                k2 = int(np.bincount(lab2[win][t2]).argmax())
                rec['ref_comp_px'] = int(sizes2[k2]); rec['ref_comp_ratio'] = float(sizes2[k2] / npx); rec['ref_comp_edge'] = bool(edge2[k2])
            else:
                rec['ref_comp_px'] = 0; rec['ref_comp_ratio'] = 0.0; rec['ref_comp_edge'] = False
            if ref_und > 0.5 or ring_ref_und > 0.5:
                st = 'reference_indeterminee'
            elif frac_t2 < 0.2:
                st = 'nee'
            elif rec['ref_comp_edge'] or rec['ref_comp_ratio'] > 3.0:
                st = 'revelee_candidate'
            else:
                st = 'preexistante'
            rec['status'] = st
            reason = 'R6a' if r6a < 0.5 else ('R6b' if (r6b_edge or r6b_ratio > a.r6b_ratio) else '')
            if reason:
                rec['reject'] = reason; rej.append((rec, sub, win))
            else:
                isl.append((rec, sub, win))
        else:
            if ref_und > 0.5:
                st = 'reference_indeterminee'
            elif float(land2cap[win][sub].mean()) < 0.2:
                st = 'nouveau'
            else:
                st = 'preexistant'
            rec['status'] = st
            nun.append((rec, sub, win))

    def polys(items):
        out = []
        for rec, sub, win in items:
            t = rasterio.windows.transform(rasterio.windows.Window(win[1].start, win[0].start, sub.shape[1], sub.shape[0]), tr)
            gs = [shape(g) for g, v in features.shapes(sub.astype(np.uint8), mask=sub, transform=t, connectivity=8)]
            rec = dict(rec); rec['geometry'] = unary_union(gs); out.append(rec)
        return gpd.GeoDataFrame(out, geometry='geometry', crs=crs) if out else gpd.GeoDataFrame({'status': [], 'area_km2': [], 'contact_glace_e8': []}, geometry=gpd.GeoSeries([], crs=crs), crs=crs)

    gi, gn, gr = polys(isl), polys(nun), polys(rej)
    for g in (gdf, gi, gn, gr):
        if len(g):
            g['area_px_km2'] = g['area_km2']
            g['area_km2'] = g.geometry.to_crs(6931).area / 1e6
            c = g.geometry.representative_point().to_crs(4326)
            g['lon'] = c.x.round(5); g['lat'] = c.y.round(5)
    gdf.to_crs(4326).to_file(a.out_gpkg, layer='nl_entities', driver='GPKG')
    gi.to_crs(4326).to_file(a.out_gpkg, layer='e8_islands', driver='GPKG')
    gn.to_crs(4326).to_file(a.out_gpkg, layer='e8_nunataks', driver='GPKG')
    gr.to_crs(4326).to_file(a.out_gpkg, layer='e8_rejected', driver='GPKG')
    summ = dict(region=a.region, rules='v06', px_km2=px_km2, n_newland=len(gdf), newland_km2=float(gdf.area_km2.sum()) if len(gdf) else 0,
                islands=gi.status.value_counts().to_dict() if len(gi) else {}, nunataks=gn.status.value_counts().to_dict() if len(gn) else {},
                rejected=gr.reject.value_counts().to_dict() if len(gr) else {})
    print(json.dumps(summ, indent=1))


if __name__ == '__main__':
    main()
