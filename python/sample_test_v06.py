#!/usr/bin/env python3
"""Test indépendant v0.6 : base de sondage, strates et tirage (PROTOCOLE.md, entrée v0.6 du 8 novembre 2026).

Entrées : tuiles frame_<xi>_<yi>.tif exportées par TN.frameV06() (EPSG:3413, cellules de 10 km ; bandes fr, rt, gl),
indep/windows.json (fenêtres v0.5), results/catalogue_v0_5.csv (entrées géolocalisées).
Sorties : test_v06/frame_cells.csv (toutes les cellules de la base), test_v06/sample_cells.csv (cellules tirées).

Tirage : cellules de la base triées par (strate, identifiant), puis numpy.random.default_rng(20261108).choice sans
remise : 45 cellules dans A, ensuite 15 dans B.
"""
import csv, glob, json, os, sys
import numpy as np
import rasterio
from pyproj import Transformer
from shapely.geometry import Point, Polygon, box
from shapely.ops import transform as shp_transform

SEED, N_A, N_B = 20261108, 45, 15
FR_MIN = 0.25 / 100.0   # 0,25 km² dans une cellule de 100 km²
EXCL_M = 30000.0

frame_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
T = Transformer.from_crs(4326, 3413, always_xy=True)
proj = lambda g: shp_transform(lambda x, y, z=None: T.transform(x, y), g)

# zones de développement
excl = []
lon = np.linspace(-63.0, -56.3, 60); lat = np.linspace(74.4, 76.5, 30)
ring = [(x, 74.4) for x in lon] + [(-56.3, y) for y in lat] + [(x, 76.5) for x in lon[::-1]] + [(-63.0, y) for y in lat[::-1]]
excl.append(('pilote', proj(Polygon(ring))))
for w in json.load(open('indep/windows.json')):
    excl.append(('fenetre_' + w['id'], proj(Polygon(w['ring']))))
n_cat = 0
for r in csv.DictReader(open('results/catalogue_v0_5.csv')):
    try:
        la, lo = float(r['lat']), float(r['lon'])
    except (KeyError, ValueError):
        continue
    if 58.0 <= la <= 84.5 and -75.0 <= lo <= -8.0:
        excl.append(('catalogue_' + (r.get('id_tn') or r.get('id') or ''), Point(T.transform(lo, la))))
        n_cat += 1

cells = []
for f in sorted(glob.glob(os.path.join(frame_dir, 'frame_*.tif'))):
    with rasterio.open(f) as s:
        fr, rt, gl = s.read(1), s.read(2), s.read(3)
        tr = s.transform
    for i in range(fr.shape[0]):
        for j in range(fr.shape[1]):
            x0 = tr.c + j * tr.a
            y1 = tr.f + i * tr.e
            cid = f'{int(round(x0 / 1000))}_{int(round(y1 / 1000))}'
            cells.append(dict(cell=cid, x0=int(round(x0)), y1=int(round(y1)), fr=float(fr[i, j]), rt=float(rt[i, j]), gl=float(gl[i, j])))
print('cells read', len(cells), '; catalogue exclusion points', n_cat, file=sys.stderr)

# Groenland seulement : écarter les cellules plus proches du Canada (LSIB) que du Groenland (détroit de Nares)
dist = {}
for f in sorted(glob.glob(os.path.join(frame_dir, 'tnd_*.tif'))):
    with rasterio.open(f) as s:
        dgl, dca = s.read(1), s.read(2)
        tr = s.transform
    for i in range(dgl.shape[0]):
        for j in range(dgl.shape[1]):
            cid = f'{int(round((tr.c + j * tr.a) / 1000))}_{int(round((tr.f + i * tr.e) / 1000))}'
            dist[cid] = (float(dgl[i, j]), float(dca[i, j]))

frame = []
for c in cells:
    if not (c['fr'] >= FR_MIN and c['gl'] >= 0.5):
        continue
    if c['cell'] in dist and dist[c['cell']][1] < dist[c['cell']][0]:
        continue   # plus proche du Canada
    ctr = Point(c['x0'] + 5000, c['y1'] - 5000)
    near = [n for n, g in excl if g.distance(ctr) < EXCL_M]
    c['exclu'] = ';'.join(sorted(set(n.split('_')[0] for n in near)))
    c['strate'] = 'A' if c['rt'] >= FR_MIN else 'B'
    lo, la = Transformer.from_crs(3413, 4326, always_xy=True).transform(c['x0'] + 5000, c['y1'] - 5000)
    c['lon_c'], c['lat_c'] = round(lo, 5), round(la, 5)
    frame.append(c)
keep = [c for c in frame if not c['exclu']]
A = sorted([c for c in keep if c['strate'] == 'A'], key=lambda c: c['cell'])
B = sorted([c for c in keep if c['strate'] == 'B'], key=lambda c: c['cell'])
rng = np.random.default_rng(SEED)
ia = rng.choice(len(A), N_A, replace=False)
ib = rng.choice(len(B), N_B, replace=False)
sample = [dict(A[k], ordre=n + 1) for n, k in enumerate(ia)] + [dict(B[k], ordre=N_A + n + 1) for n, k in enumerate(ib)]

flds = ['cell', 'x0', 'y1', 'lon_c', 'lat_c', 'fr', 'rt', 'gl', 'strate', 'exclu']
with open(os.path.join(out_dir, 'frame_cells.csv'), 'w', newline='') as fo:
    wr = csv.DictWriter(fo, fieldnames=flds); wr.writeheader()
    for c in frame:
        wr.writerow({k: c[k] for k in flds})
with open(os.path.join(out_dir, 'sample_cells.csv'), 'w', newline='') as fo:
    wr = csv.DictWriter(fo, fieldnames=['ordre'] + flds); wr.writeheader()
    for c in sample:
        wr.writerow({k: c[k] for k in ['ordre'] + flds})
summary = dict(seed=SEED, frame_cells_before_exclusion=len(frame), excluded=len(frame) - len(keep), N_A=len(A), N_B=len(B), n_A=N_A, n_B=N_B)
json.dump(summary, open(os.path.join(out_dir, 'design.json'), 'w'), indent=1)
print(json.dumps(summary))
