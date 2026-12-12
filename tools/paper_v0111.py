#!/usr/bin/env python3
"""Statistiques, tableaux et figures de l'article (version 0.11.1 du catalogue), et GeoPackage du dépôt.

    python tools/paper_v0111.py OUTDIR
"""
import csv, json, os, sys, collections
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'catalogue.csv'), encoding='utf-8')))
num = lambda v: float(v) if v not in ('', None) else None

GEN = {'G1': 'Glacier retreat', 'G2': 'Glacier retreat', 'G3': 'Glacier retreat',
       'G4': 'Glacier retreat', 'G5': 'Ice-shelf break-up', 'V': 'Volcanism', 'S': 'Sedimentation',
       'L': 'Lake or sea-level fall', 'T': 'Tectonic or isostatic uplift', 'I': 'Tectonic or isostatic uplift', 'M': 'Mud volcano'}
COL = {'Glacier retreat': '#2f6db5', 'Ice-shelf break-up': '#7fb0e0', 'Volcanism': '#c0392b',
       'Sedimentation': '#b9863b', 'Lake or sea-level fall': '#6aa84f', 'Tectonic or isostatic uplift': '#7d5ba6', 'Mud volcano': '#555555'}


def region(r):
    g = (r['region'] or '').lower()
    for k, v in (('groenland', 'Greenland'), ('svalbard', 'Svalbard'), ('antarct', 'Antarctica'), ('shetland', 'Antarctica'),
                 ('zemble', 'Russian Arctic'), ('françois-joseph', 'Russian Arctic'), ('severna', 'Russian Arctic'),
                 ('alaska', 'Alaska'), ('nunavut', 'Canadian Arctic'), ('canada', 'Canadian Arctic'), ('islande', 'Iceland')):
        if k in g:
            return v
    return 'Other regions'


st = {
    'n': len(rows),
    'entity': collections.Counter(r['entity_type'] for r in rows),
    'genesis': collections.Counter(GEN[r['genesis']] for r in rows),
    'evidence': collections.Counter(r['evidence_level'] for r in rows),
    'novelty': collections.Counter(r['novelty'] for r in rows),
    'status': collections.Counter(r['status'] for r in rows),
    'region': collections.Counter(region(r) for r in rows),
    'since1972': sum(r['since_1972'] == 'true' for r in rows),
}
isl = [r for r in rows if r['entity_type'] == 'island']
areas = sorted(a for a in (num(r['area_km2']) for r in isl) if a is not None)
st['island_area'] = {'n_with_area': len(areas), 'median': areas[len(areas) // 2], 'min': areas[0], 'max': areas[-1],
                     'n_below_0.5': sum(a < 0.5 for a in areas)}
dec = collections.Counter()
for r in rows:
    y0, y1 = num(r['year_min']), num(r['year_max'])
    y = y1 if y1 is not None else y0
    if y is not None and y >= 1972:
        dec[int(y // 5 * 5)] += 1
st['emergence_by_5yr'] = dict(sorted(dec.items()))
st = json.loads(json.dumps(st, default=dict))
json.dump(st, open(os.path.join(OUT, 'stats_v0111.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# Tableau 1 : premières mentions
fr = [r for r in rows if r['novelty'] != 'known']
with open(os.path.join(OUT, 'table1_first_reports.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id', 'region', 'lat', 'lon', 'area_km2', 'separation', 'status_of_report'])
    for r in fr:
        to_confirm = 'to confirm' if r['added_in'] == '0.11' else 'confirmed (two readers)'
        w.writerow([r['persistent_id'], r['region'], r['lat'], r['lon'], r['area_km2'], f"{r['year_min']}-{r['year_max']}", to_confirm])

# Figure 1 : carte mondiale + Groenland
fig = plt.figure(figsize=(7.1, 3.9), dpi=300)
ax1 = fig.add_axes([0.0, 0.24, 0.64, 0.70])
m = Basemap(projection='robin', lon_0=0, resolution='c', ax=ax1)
m.drawcoastlines(linewidth=0.25, color='#888888')
m.fillcontinents(color='#eeeeee', lake_color='white')
m.drawmapboundary(fill_color='white', linewidth=0.4)
for g, c in COL.items():
    pts = [r for r in rows if GEN[r['genesis']] == g]
    if not pts:
        continue
    x, y = m([float(r['lon']) for r in pts], [float(r['lat']) for r in pts])
    ax1.scatter(x, y, s=9, c=c, edgecolors='white', linewidths=0.3, label=f'{g} ({len(pts)})', zorder=5)
fx, fy = m([float(r['lon']) for r in fr], [float(r['lat']) for r in fr])
ax1.scatter(fx, fy, s=22, facecolors='none', edgecolors='black', linewidths=0.6, zorder=6, label=f'First reported here ({len(fr)})')
ax1.legend(loc='upper left', bbox_to_anchor=(0.02, -0.01), ncol=3, fontsize=5.2, frameon=False, handletextpad=0.2, columnspacing=0.8)
ax1.set_title('a  All entries (n = %d)' % len(rows), fontsize=7, loc='left')
ax2 = fig.add_axes([0.665, 0.04, 0.33, 0.90])
g = Basemap(projection='stere', lat_0=72, lon_0=-42, llcrnrlon=-58, llcrnrlat=58.5, urcrnrlon=10, urcrnrlat=80.5, resolution='l', ax=ax2)
g.drawcoastlines(linewidth=0.25, color='#888888')
g.fillcontinents(color='#eeeeee', lake_color='white')
grl = [r for r in rows if region(r) == 'Greenland']
kn = [r for r in grl if r['novelty'] == 'known']
x, y = g([float(r['lon']) for r in kn], [float(r['lat']) for r in kn])
ax2.scatter(x, y, s=8, c=COL['Glacier retreat'], edgecolors='white', linewidths=0.3, zorder=5, label='Published')
nw = [r for r in grl if r['novelty'] != 'known']
x, y = g([float(r['lon']) for r in nw], [float(r['lat']) for r in nw])
ax2.scatter(x, y, s=20, facecolors='none', edgecolors='black', linewidths=0.7, zorder=6, label='First reported here')
ax2.legend(loc='lower right', fontsize=5.5, frameon=False)
ax2.set_title('b  Greenland (n = %d)' % len(grl), fontsize=7, loc='left')
fig.savefig(os.path.join(OUT, 'fig1_map.png'))
plt.close(fig)

# Figure 2 : date d'émergence (borne haute) par tranches de cinq ans et par genèse
periods = list(range(1970, 2030, 5))
fig, ax = plt.subplots(figsize=(3.4, 2.4), dpi=300)
bottom = [0] * len(periods)
for gname, c in COL.items():
    vals = []
    for p in periods:
        n = 0
        for r in rows:
            if GEN[r['genesis']] != gname:
                continue
            y = num(r['year_max']) if r['year_max'] else num(r['year_min'])
            if y is not None and y >= 1972 and p <= y < p + 5:
                n += 1
        vals.append(n)
    if sum(vals):
        ax.bar([p + 2.5 for p in periods], vals, width=4.2, bottom=bottom, color=c, label=gname, linewidth=0)
        bottom = [b + v for b, v in zip(bottom, vals)]
ax.set_xlabel('Latest possible year of emergence (5-year bins)', fontsize=6)
ax.set_ylabel('Entries', fontsize=6)
ax.tick_params(labelsize=6)
ax.spines[['top', 'right']].set_visible(False)
ax.legend(fontsize=4.8, frameon=False, loc='upper left')
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'fig2_timing.png'))
plt.close(fig)

# GeoPackage
import geopandas as gpd
from shapely.geometry import Point
gdf = gpd.GeoDataFrame([{k: v for k, v in r.items() if k not in ('lat', 'lon')} for r in rows],
                       geometry=[Point(float(r['lon']), float(r['lat'])) for r in rows], crs='EPSG:4326')
gdf.to_file(os.path.join(OUT, 'newland_catalogue_v0.11.1.gpkg'), layer='catalogue', driver='GPKG')
print(json.dumps({k: st[k] for k in ('n', 'entity', 'evidence', 'novelty', 'status', 'since1972', 'island_area')}, ensure_ascii=False))
print(json.dumps(st['genesis'], ensure_ascii=False)); print(json.dumps(st['region'], ensure_ascii=False)); print(st['emergence_by_5yr'])
