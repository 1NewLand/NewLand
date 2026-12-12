#!/usr/bin/env python3
"""Export the v0.7 Greenland layers into data/v07/ with the verification verdicts joined.
Usage: v07_export.py <aggregate out dir> <verification csv> <tiles_fine.json> <tiles_large.json> [failed_tiles.json]"""
import csv, json, os, sys

out, verpath, tf, tl = sys.argv[1:5]
failed = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else {}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dst = os.path.join(ROOT, 'data', 'v07'); os.makedirs(dst, exist_ok=True)
V = {r['source']: r for r in csv.DictReader(open(verpath, encoding='utf-8'))}

g = json.load(open(os.path.join(out, 'islands_v07.geojson'), encoding='utf-8'))
for f in g['features']:
    p = f['properties']; v = V.get(p['island_id'])
    p['verification'] = v['verdict'] if v else ''
    p['visual_separation'] = v['v3_visual_separation'] if v else ''
g['crs_note'] = 'Coordinates in EPSG:3413 (NSIDC Sea Ice Polar Stereographic North), metres; lat/lon properties in WGS84.'
def _r(c):   # coordonnées au cent-millième de degré (environ 1 m), largement sous le pixel de 30 m
    return [_r(x) for x in c] if isinstance(c, list) else round(c, 5)
for f in g['features']:
    f['geometry']['coordinates'] = _r(f['geometry']['coordinates'])
json.dump(g, open(os.path.join(dst, 'islands_v07.geojson'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

rows = list(csv.DictReader(open(os.path.join(out, 'candidates_v07.csv'), encoding='utf-8')))
fields = list(rows[0].keys()) + ['verification', 'visual_separation', 'verification_notes']
for r in rows:
    v = V.get(r['island_id'])
    r['verification'] = v['verdict'] if v else 'non_lue'
    r['visual_separation'] = v['v3_visual_separation'] if v else ''
    r['verification_notes'] = v['notes'] if v else ''
w = csv.DictWriter(open(os.path.join(dst, 'candidates_v07.csv'), 'w', encoding='utf-8', newline=''), fieldnames=fields)
w.writeheader(); w.writerows(rows)

done = {t['tile']: t for t in csv.DictReader(open(os.path.join(out, 'tiles_v07.csv'), encoding='utf-8'))}
def complete(k):   # tuile aboutie, ou ses quatre sous-tuiles complètes (récursivement, clés « ~a » à « ~d »)
    if k in done and not done[k]['error']:
        return True
    subs = [k + '~' + c for c in 'abcd']
    return any(x == s or x.startswith(s + '~') for s in subs for x in done) and all(complete(s) for s in subs)
def n_isl(k):
    if k in done and not done[k]['error']:
        return int(done[k]['n_islands'])
    return sum(n_isl(k + '~' + c) for c in 'abcd')
T = []
for path, kind in ((tf, 'fine'), (tl, 'large')):
    for t in json.load(open(path)):
        key = ('F' if kind == 'fine' else 'L') + f"{t['core'][0] // 1000},{t['core'][1] // 1000}"
        d = done.get(key)
        if d and not d['error']:
            st, n = 'calculee', d['n_islands']
        elif complete(key):
            st, n = 'calculee_sous_tuiles', n_isl(key)
        elif any(x.startswith(key + '~') for x in done):
            st, n = 'partielle', ''
        else:
            st, n = ('echec' if key in failed else 'non_calculee'), ''
        T.append(dict(tile=key, pass_=kind, core_x0=t['core'][0], core_y0=t['core'][1], core_x1=t['core'][2], core_y1=t['core'][3],
                      lat=t['lat'], lon=t['lon'], start_month=t['m0'], status=st, n_islands=n,
                      error=failed.get(key, '')))
w = csv.DictWriter(open(os.path.join(dst, 'tiles_v07.csv'), 'w', encoding='utf-8', newline=''), fieldnames=list(T[0].keys()))
w.writeheader(); w.writerows(T)
import collections
print('islands', len(g['features']), 'candidates', len(rows), collections.Counter(r['verification'] for r in rows),
      collections.Counter(t['status'] for t in T))
