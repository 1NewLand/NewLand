#!/usr/bin/env python3
"""Évaluation du test indépendant v0.6 (PROTOCOLE.md, entrées v0.6 et v0.6.1).

Entrées : test_v06/sample_cells.csv (cellules, strates), test_v06/design.json (N_A, N_B), test_v06/releve_lecteur1.csv
(lecture en aveugle), test_v06/out/win_XX.gpkg (sorties v0.6.1 par fenêtre de 20 km), test_v06/raw/win_XX.tif (pour
l'évaluabilité côtière).
Sorties : test_v06/resultats_test_v06.json, test_v06/correspondances.csv, test_v06/detections_sans_correspondance.csv.

Règles (pré-enregistrées) :
- cellule évaluable : lecture « oui » et au moins 3 observations à la référence et à la fin sur au moins la moitié des pixels
  côtiers de la cellule (à moins de 1 km de l'océan du MNT) ;
- position d'une île de référence : centre de la case de 1 km, décalé de 250 m selon le quart (NO, NE, SO, SE) ;
- retrouvée : une île v0.6 « nee » ou « revelee_candidate » la contient ou passe à moins de 500 m ;
- rappel = retrouvées / nouvelles de référence ; précision = détections v0.6 née/révélée appariées à une île nouvelle
  de référence / détections v0.6 née/révélée dont le point représentatif est dans une cellule évaluable ;
- estimateur par le rapport stratifié (poids N_h / n_h des cellules évaluables), variance par linéarisation ;
  proportion brute avec IC de Wilson en complément.
"""
import csv, json, math, os, sys
import numpy as np, pandas as pd, geopandas as gpd, rasterio
from shapely.geometry import Point, box

D = 'test_v06'
design = json.load(open(f'{D}/design.json'))
Nh = {'A': design['N_A'], 'B': design['N_B']}
cells = pd.read_csv(f'{D}/sample_cells.csv')
R = pd.read_csv(f'{D}/releve_lecteur1.csv', dtype=str).fillna('')
TOL = 500.0


def ref_xy(c, case, quart):
    col = 'ABCDEFGHIJ'.index(case[0].upper()); row = int(case[1:]) - 1
    x = c.x0 + col * 1000 + 500; y = c.y1 - row * 1000 - 500
    dx = {'NO': -250, 'SO': -250, 'NE': 250, 'SE': 250}.get(quart, 0)
    dy = {'NO': 250, 'NE': 250, 'SO': -250, 'SE': -250}.get(quart, 0)
    return x + dx, y + dy


def coastal_ok(o, c):
    f = f'{D}/raw/win_{o:02d}.tif'
    if not os.path.exists(f):
        return None
    with rasterio.open(f) as s:
        main = s.read(1).astype(np.int64); aux = s.read(2).astype(np.int64); a6 = s.read(3).astype(np.int64); tr = s.transform
    c0, r0 = ~tr * (c.x0, c.y1)
    c0, r0 = int(round(c0)), int(round(r0)); n = int(round(10000 / 30))
    sl = (slice(r0, r0 + n), slice(c0, c0 + n))
    coast = ((a6 >> 22) & 1)[sl].astype(bool)
    n2 = ((aux >> 15) & 63)[sl]; n8 = ((a6 & 127) + ((a6 >> 7) & 127) + ((a6 >> 14) & 127))[sl]
    if coast.sum() == 0:
        return True
    return float(((n2 >= 3) & (n8 >= 3))[coast].mean()) >= 0.5


rows, unmatched, per_cell = [], [], []
for _, c in cells.iterrows():
    o = int(c.ordre)
    rr = R[R.ordre == str(o)]
    read_ok = len(rr) > 0 and (rr.evaluable == 'oui').all()
    gp = f'{D}/out/win_{o:02d}.gpkg'
    cov = coastal_ok(o, c) if read_ok else None
    ev = bool(read_ok and cov)
    cellgeom = box(c.x0, c.y1 - 10000, c.x0 + 10000, c.y1)
    refs = rr[(rr.ile != '') & (rr.classe.isin(['nee', 'revelee']))] if ev else rr.iloc[0:0]
    x_i = len(refs); y_i = 0
    m_i = z_i = 0
    if ev and os.path.exists(gp):
        g = gpd.read_file(gp, layer='e8_islands').to_crs(3413)
        g = g[g.status.isin(['nee', 'revelee_candidate'])]
        g = g[g.geometry.representative_point().within(cellgeom)]
        matched_det = set()
        for _, ref in refs.iterrows():
            px, py = ref_xy(c, ref.case, ref.quart)
            d = g.distance(Point(px, py)) if len(g) else pd.Series(dtype=float)
            hit = bool(len(d) and d.min() <= TOL)
            if hit:
                y_i += 1; matched_det.add(int(d.idxmin()))
            rows.append(dict(ordre=o, strate=c.strate, ile=ref.ile, case=ref.case, classe=ref.classe, confiance=ref.confiance,
                             retrouvee=hit, dist_m=round(float(d.min()), 1) if len(d) else None))
        # précision : une détection appariée si elle est à moins de 500 m d'une île de référence nouvelle
        allrefs = rr[rr.ile != '']
        for i, det in g.iterrows():
            best, bestcls = None, ''
            for _, ref in allrefs.iterrows():
                px, py = ref_xy(c, ref.case, ref.quart)
                dd = det.geometry.distance(Point(px, py))
                if dd <= TOL and (best is None or dd < best):
                    best, bestcls = dd, ref.classe
            if bestcls == 'indecidable':
                continue                      # ni pour ni contre
            m_i += 1
            if bestcls in ('nee', 'revelee'):
                z_i += 1
            else:
                unmatched.append(dict(ordre=o, status=det.status, area_km2=round(float(det.area_km2), 4), lon=det.lon, lat=det.lat,
                                      ref_classe=bestcls or 'aucune'))
    per_cell.append(dict(ordre=o, strate=c.strate, evaluable=ev, lecture=read_ok, couverture_cotiere=cov, x=x_i, y=y_i, m=m_i, z=z_i))

P = pd.DataFrame(per_cell)
E = P[P.evaluable]


def ratio_est(E, num, den):
    """Estimateur par le rapport stratifié sur la sous-population évaluable : N'_h = N_h x (évaluables_h / tirées_h)."""
    Np, xb, yb, nh = {}, {}, {}, {}
    for h, Ng in Nh.items():
        e = E[E.strate == h]; n_all = int((P.strate == h).sum())
        if len(e) == 0 or n_all == 0:
            continue
        Np[h] = Ng * len(e) / n_all; xb[h] = e[den].mean(); yb[h] = e[num].mean(); nh[h] = len(e)
    X = sum(Np[h] * xb[h] for h in Np); Y = sum(Np[h] * yb[h] for h in Np)
    if X == 0:
        return None, None, None
    Rh = Y / X
    var = 0.0
    for h in Np:
        e = E[E.strate == h]
        if nh[h] < 2:
            continue
        d = e[num] - Rh * e[den]
        var += Np[h] ** 2 * (1 - nh[h] / Np[h]) * d.var(ddof=1) / nh[h]
    se = math.sqrt(var) / X
    return Rh, se, (max(0.0, Rh - 1.96 * se), min(1.0, Rh + 1.96 * se))


def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n; den = 1 + z * z / n; ctr = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (ctr - h, ctr + h)


rec, rec_se, rec_ci = ratio_est(E, 'y', 'x')
pre, pre_se, pre_ci = ratio_est(E, 'z', 'm')
out = dict(cellules_tirees=len(P), cellules_evaluables=int(E.shape[0]), par_strate={h: dict(tirees=int((P.strate == h).sum()), evaluables=int((E.strate == h).sum())) for h in Nh},
           iles_nouvelles_reference=int(E.x.sum()), retrouvees=int(E.y.sum()), detections=int(E.m.sum()), detections_correctes=int(E.z.sum()),
           rappel=rec, rappel_se=rec_se, rappel_ic95=rec_ci, rappel_brut=(E.y.sum() / E.x.sum()) if E.x.sum() else None, rappel_brut_wilson=wilson(int(E.y.sum()), int(E.x.sum())),
           precision=pre, precision_se=pre_se, precision_ic95=pre_ci, precision_brute=(E.z.sum() / E.m.sum()) if E.m.sum() else None, precision_brute_wilson=wilson(int(E.z.sum()), int(E.m.sum())),
           seuils=dict(rappel=0.8, precision=0.8))
out['verdict'] = ('passe' if (rec is not None and rec >= 0.8 and pre is not None and pre >= 0.8) else 'échec' if (rec is not None and pre is not None) else 'indéterminé')
json.dump(out, open(f'{D}/resultats_test_v06.json', 'w'), indent=1, ensure_ascii=False, default=float)
pd.DataFrame(rows).to_csv(f'{D}/correspondances.csv', index=False)
pd.DataFrame(unmatched).to_csv(f'{D}/detections_sans_correspondance.csv', index=False)
P.to_csv(f'{D}/cellules_evaluation.csv', index=False)
print(json.dumps(out, indent=1, ensure_ascii=False, default=float))
