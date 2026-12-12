#!/usr/bin/env python3
"""NewLand v0.7 : tableau de développement (une ligne par île sortie par V7.islands, statut v07_status, appariement catalogue).
Usage : v07_dev_report.py dev.json [--all] catalogue.csv [candidates_to_verify.csv] ; écrit aussi dev.csv à côté de dev.json.
dev.json = {"dev": {"<tuile>": [features GeoJSON] | {"err": ...}}}"""
import csv, json, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import v07_status as v

args = [a for a in sys.argv[1:] if not a.startswith('--')]
d = json.load(open(args[0], encoding='utf-8'))['dev']
refs = v.load_refs(args[1:])
rows = []
for tile in sorted(d):
    feats = d[tile]
    if not isinstance(feats, list):
        print(f'{tile:6s} ERREUR {feats}'); continue
    rows += v.rows_for(feats, refs, tile)
for r in rows:
    if r['status'] == 'preexistante' and not r['catalogue'] and '--all' not in sys.argv:
        continue
    print(f"{r['tile']:6s} {r['priority'] or '  '} {r['area_km2']:8.3f} {r['lat']:.4f} {r['lon']:9.4f} {r['status']:16s} {r['genese']:13s} "
          f"{r['states']:48s} {r['separation']:10s} {r['transient_contact']:8s} {r['catalogue']}")
out = args[0].rsplit('.', 1)[0] + '.csv'
w = csv.DictWriter(open(out, 'w', encoding='utf-8', newline=''), fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('->', out, len(rows), 'îles,', sum(r['candidate'] for r in rows), 'candidates')
