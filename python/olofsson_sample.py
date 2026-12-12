#!/usr/bin/env python3
"""Plan d'échantillonnage stratifié du pilote v0.5 (PROTOCOLE.md, entrée v0.5). Graine 20261104 ; S1 100, S2 75, S3 50.
Écrit olofsson/points_blind.csv (identifiants aléatoires, sans strate) et olofsson/key_DO_NOT_READ_BEFORE_LABELS.csv."""
import numpy as np, rasterio, geopandas as gpd, pandas as pd, json
from rasterio import features
from scipy import ndimage as ndi
from pyproj import Transformer
SEED, NS = 20261104, {'S1': 100, 'S2': 75, 'S3': 50}
WATER, ICE, LAND, MIX = 1, 2, 3, 4
with rasterio.open('data/pilot_core_bf2_packed.tif') as s:
    raw = s.read(1); tr, crs, shp = s.transform, s.crs, s.shape
nod = raw == 0
ref = ((raw >> 6) & 7).astype(np.uint8); c8 = ((raw >> 24) & 7).astype(np.uint8); dem = ((raw >> 9) & 4095).astype(np.int16)
del raw
with rasterio.open('data/pilot_aux05.tif') as s:
    aux = s.read(1)
slope = (aux & 127).astype(np.uint8); wbm = ((aux >> 7) & 1).astype(bool); ice00 = ((aux >> 8) & 1).astype(bool)
del aux
raw_nl = (c8 == LAND) & np.isin(ref, (WATER, ICE, MIX)) & ~nod
suspect = ((slope > 10) | (dem > 20)) & ~wbm & ~ice00
del slope, wbm, ice00, dem
ref5 = np.where(suspect & np.isin(ref, (WATER, MIX)), 0, ref).astype(np.uint8)
c85 = np.where(suspect & np.isin(c8, (WATER, MIX)), 0, c8).astype(np.uint8)
del suspect, ref, c8
nl = gpd.read_file('results/pilote_melville_v05.gpkg', layer='nl_entities').to_crs(crs)
S1 = features.rasterize(((g, 1) for g in nl.geometry), out_shape=shp, transform=tr, fill=0, dtype='uint8').astype(bool) & ~nod
near = ndi.distance_transform_edt(~S1) <= 10.0      # 300 m
S2 = ~S1 & ~nod & (near | raw_nl | (np.isin(ref5, (WATER, ICE, MIX)) & (c85 == 0)))
del near, raw_nl, ref5, c85
S3 = ~S1 & ~S2 & ~nod
rng = np.random.default_rng(SEED)
inv = Transformer.from_crs(crs, 'EPSG:4326', always_xy=True)
rows, areas = [], {}
for name, m in (('S1', S1), ('S2', S2), ('S3', S3)):
    idx = np.flatnonzero(m.ravel())
    pick = np.sort(rng.choice(idx, size=NS[name], replace=False))
    r, c = np.unravel_index(pick, shp)
    x = tr.c + (c + 0.5) * tr.a; y = tr.f + (r + 0.5) * tr.e
    lon, lat = inv.transform(x, y)
    # true pixel area: polar stereographic scale factor (true scale at 70N), spherical approximation of k
    sub = rng.choice(idx, size=min(20000, idx.size), replace=False)
    rr, cc = np.unravel_index(sub, shp)
    _, la = inv.transform(tr.c + (cc + 0.5) * tr.a, tr.f + (rr + 0.5) * tr.e)
    k = (1 + np.sin(np.radians(70))) / (1 + np.sin(np.radians(np.asarray(la))))
    areas[name] = dict(n_px=int(idx.size), area_km2=float(idx.size * 900 / 1e6 / np.mean(k ** 2)))
    for i in range(len(pick)):
        rows.append(dict(stratum=name, row=int(r[i]), col=int(c[i]), x=float(x[i]), y=float(y[i]), lon=round(float(lon[i]), 6), lat=round(float(lat[i]), 6)))
df = pd.DataFrame(rows)
perm = rng.permutation(len(df))
df = df.iloc[perm].reset_index(drop=True)
df['sid'] = [f"P{i+1:03d}" for i in range(len(df))]
df[['sid', 'x', 'y', 'lon', 'lat']].to_csv('olofsson/points_blind.csv', index=False)
df[['sid', 'stratum', 'row', 'col', 'x', 'y', 'lon', 'lat']].to_csv('olofsson/key_DO_NOT_READ_BEFORE_LABELS.csv', index=False)
json.dump(dict(seed=SEED, n=NS, strata=areas, domain_km2=sum(v['area_km2'] for v in areas.values())), open('olofsson/design.json', 'w'), indent=1)
print('ok', len(df))
