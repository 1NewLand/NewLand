#!/usr/bin/env python3
"""Estimateurs d'Olofsson et al. (2014) / Stehman (2014) pour la terre nouvelle du pilote v0.5.
Entrées : olofsson/scelle/labels_lecture1.csv (lecture en aveugle), olofsson/scelle/key_DO_NOT_READ_BEFORE_LABELS.csv (strates), olofsson/design.json."""
import json, sys
import numpy as np, pandas as pd
lab = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else 'olofsson/scelle/labels_lecture1.csv')
key = pd.read_csv('olofsson/scelle/key_DO_NOT_READ_BEFORE_LABELS.csv')
des = json.load(open('olofsson/design.json'))
d = key.merge(lab, on='sid')
assert len(d) == 225
A = {h: des['strata'][h]['area_km2'] for h in ('S1', 'S2', 'S3')}; Atot = sum(A.values())
N = {h: des['strata'][h]['n_px'] for h in A}
d['map_nl'] = d.stratum == 'S1'
# lisible pour la question « terre nouvelle ? » : fin eau/glace => non ; référence terre => non ; sinon il faut les deux
d['readable'] = (d.fin.isin(['W', 'I'])) | (d.ref == 'L') | ((d.ref != 'U') & (d.fin != 'U'))
d['ref_nl'] = d.ref.isin(['W', 'I']) & (d.fin == 'L')
def estimate(df, fill=None):
    """fill: None = unreadable excluded ; 'best' = unreadable counted as agreeing with the map ; 'worst' = disagreeing."""
    df = df.copy()
    if fill is None:
        df = df[df.readable]
    else:
        u = ~df.readable
        df.loc[u, 'ref_nl'] = df.loc[u, 'map_nl'] if fill == 'best' else ~df.loc[u, 'map_nl']
    out = {}
    Y = X = 0.0; var_terms = []
    p_nl, var_area, oa = 0.0, 0.0, 0.0
    for h in ('S1', 'S2', 'S3'):
        s = df[df.stratum == h]; n = len(s); W = A[h] / Atot
        x = s.ref_nl.astype(float).values                    # reference new land
        y = (s.ref_nl & s.map_nl).astype(float).values       # mapped and reference new land
        c = (s.ref_nl == s.map_nl).astype(float).values      # agreement
        p = x.mean(); p_nl += W * p; var_area += W ** 2 * p * (1 - p) / (n - 1)
        oa += W * c.mean()
        out[h] = dict(n=n, nl_ref=int(x.sum()), p=round(p, 4))
        var_terms.append((N[h], n, x, y))
    area = p_nl * Atot; se_area = np.sqrt(var_area) * Atot
    s1 = df[df.stratum == 'S1']; ua = s1.ref_nl.mean(); se_ua = np.sqrt(ua * (1 - ua) / (len(s1) - 1))
    # producer's accuracy, ratio estimator (Stehman 2014, eq. 25-28)
    Yh = sum(Nh * y.mean() for Nh, n, x, y in var_terms); Xh = sum(Nh * x.mean() for Nh, n, x, y in var_terms)
    R = Yh / Xh if Xh else np.nan
    v = 0.0
    for Nh, n, x, y in var_terms:
        sxx = x.var(ddof=1); syy = y.var(ddof=1); sxy = np.cov(x, y, ddof=1)[0, 1] if n > 1 else 0
        v += Nh ** 2 * (1 - n / Nh) * (syy + R ** 2 * sxx - 2 * R * sxy) / n
    se_pa = np.sqrt(v) / Xh if Xh else np.nan
    out.update(area_km2=round(area, 2), ci95_km2=round(1.96 * se_area, 2), ua=round(ua, 3), ua_ci95=round(1.96 * se_ua, 3),
               pa=round(R, 3), pa_ci95=round(1.96 * se_pa, 3), oa=round(oa, 4), mapped_km2=round(A['S1'], 2))
    return out
res = {'exclus': estimate(d), 'bornes_favorable': estimate(d, 'best'), 'bornes_defavorable': estimate(d, 'worst'),
       'sans_lectures_incertaines': estimate(d[d.conf == 1])}
res['illisibles_par_strate'] = d[~d.readable].groupby('stratum').size().to_dict()
res['incertains_par_strate'] = d[d.conf < 1].groupby('stratum').size().to_dict()
res['matrice'] = d[d.readable].groupby(['stratum', 'ref_nl']).size().unstack(fill_value=0).to_dict()
print(json.dumps(res, indent=1, ensure_ascii=False))
json.dump(res, open('results/olofsson_pilote_v05.json', 'w'), indent=1, ensure_ascii=False)
d.to_csv('results/olofsson_pilote_v05_points.csv', index=False)
