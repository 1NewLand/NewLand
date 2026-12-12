#!/usr/bin/env python3
"""Append the islands confirmed by the v0.7 visual verification to data/catalogue.csv (new persistent identifiers,
registered in data/id_registry.txt). Idempotent: an island already in the catalogue (same source_id) is skipped.

Usage: add_v07_confirmed.py validation/v07/verification_v07.csv validation/v07/prior_mentions_v07.json
prior_mentions_v07.json: {"<island_id or source>": {"osm": "...", "kavan_m": 1234, "novelty": "...", "region": "...",
                          "name": "", "checked": "..."}}
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'data', 'catalogue.csv')
REG = os.path.join(ROOT, 'data', 'id_registry.txt')
ver = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
prior = json.load(open(sys.argv[2], encoding='utf-8'))
rows = list(csv.DictReader(open(CAT, encoding='utf-8')))
fields = list(rows[0].keys())
have = {r['source_id'] for r in rows}
import math
def dist_m(a, b, c, d):
    k = math.cos(math.radians((a + c) / 2))
    return math.hypot((b - d) * 111320 * k, (a - c) * 110570)
def known(v):   # île déjà au catalogue (liste publiée) : confirmée par la lecture mais pas ajoutée une seconde fois
    la, lo, a = float(v['lat']), float(v['lon']), float(v['area_km2'] or 0)
    lim = 500 + math.sqrt(a / math.pi) * 1000
    for r in rows:
        try:
            if not r['source_id'].startswith('V7N') and dist_m(la, lo, float(r['lat']), float(r['lon'])) <= lim:
                return r['persistent_id']
        except ValueError:
            pass
    return ''
reg = [l.strip() for l in open(REG, encoding='utf-8') if l.strip().startswith('TN-')]
nxt = max(int(x.split('-')[1]) for x in reg) + 1
added = []
for v in ver:
    if v['verdict'] != 'confirmee':
        continue
    sid = v['source'] if v['source'].startswith('V7N') else 'V7N%06.3fW%07.3f' % (abs(float(v['lat'])), abs(float(v['lon'])))
    sid = sid.replace('.', '')
    if sid in have:
        continue
    kn = known(v)
    if kn:
        print('already in the catalogue:', sid, '->', kn)
        continue
    p = prior.get(sid, {})
    y0, y1 = (v['v3_visual_separation'].split('-') + [''])[:2]
    seen = max(int(y) for y in re.findall(r'(?<!\d)(19[89]\d|20[0-2]\d)(?!\d)', v['scenes'] + ' ' + v['v1_isolated']))
    pid = f'TN-{nxt:04d}'; nxt += 1
    r = {k: '' for k in fields}
    r.update(persistent_id=pid, source_id=sid, name=p.get('name', ''), region=p.get('region', 'Groenland'), lat=v['lat'], lon=v['lon'],
             coord_precision='exact', coord_uncertainty_km='0.1', genesis='G1', entity_type='island', year_min=y0, year_max=y1,
             since_1972='true', status='present', status_note=f'présente ({seen})', last_seen_year=str(seen), area_km2=v['area_km2'],
             evidence_level='A', image_check=f"Landsat ({v['scenes']}) : {v['v2_attached_at_reference']} ; isolée : {v['v1_isolated']} ; {v['notes']}",
             existence='first_described_here', contribution_this_work='première description et première datation de la séparation (lecture visuelle)',
             detected_by='NewLand v0.7.0 (dépistage du Groenland) puis vérification visuelle datée', osm_status=p.get('osm', ''),
             remarks=p.get('remarks', ''), added_in='0.7', changed_in='0.7', novelty=p.get('novelty', 'first_scientific_report'),
             prior_mentions_checked=p.get('checked', ''))
    rows.append(r); added.append(pid); have.add(sid)
    with open(REG, 'a', encoding='utf-8') as f:
        f.write(pid + '\n')
w = csv.DictWriter(open(CAT, 'w', encoding='utf-8', newline=''), fieldnames=fields)
w.writeheader(); w.writerows(rows)
print('added', added)
