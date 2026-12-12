#!/usr/bin/env python3
"""NewLand v0.7 : assemble les sorties du criblage du Groenland (lots de tuiles exportés depuis la page Earth Engine),
dérive statut, genèse, datation et priorité (v07_status), écarte les doublons de la passe large, et évalue la validation
externe pré-enregistrée.

Usage : v07_aggregate.py <dossier des lots> <sortie> <catalogue.csv> <validation_set_v07.csv> [candidates_to_verify.csv]
Lots : fichiers JSON {"G": {"F<x>,<y>" | "L<x>,<y>": {"fc": FeatureCollection} | {"err": "..."}}}
Sorties : islands_v07.geojson (toutes les îles), candidates_v07.csv, secondary_v07.csv, tiles_v07.csv, validation_v07.json
"""
import csv, glob, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v07_status as v

src, out, cat_path, val_path = sys.argv[1:5]
extra = sys.argv[5:]
os.makedirs(out, exist_ok=True)
G = {}
groups = {}
for path in sorted(glob.glob(os.path.join(src, '*.json'))):
    base = os.path.basename(path)
    m = re.match(r'asset_(.+)_(\d+)\.json$', base)
    part = json.load(open(path, encoding='utf-8'))['G']
    if m:   # un asset lu en plusieurs tranches : fusionner les entités tuile par tuile
        grp = groups.setdefault(m.group(1), {})
        for k, res in part.items():
            grp.setdefault(k, {'fc': {'type': 'FeatureCollection', 'features': []}})['fc']['features'] += res['fc']['features']
    else:
        G.update(part)
for name in sorted(groups):
    G.update(groups[name])
G = {k: v for k, v in G.items() if not k.startswith('CHK_')}
# une tuile calculée entière l'emporte sur ses sous-tuiles, et une sous-tuile sur les siennes (si les deux existent)
def _ancestors(k):
    p = k.split('~')
    return ['~'.join(p[:i]) for i in range(1, len(p))]
G = {k: v for k, v in G.items() if not any('fc' in G.get(a, {}) for a in _ancestors(k))}
refs = v.load_refs([cat_path] + extra)

tiles, feats = [], []
for key, res in sorted(G.items()):
    if 'fc' not in res:
        tiles.append(dict(tile=key, n_islands='', error=res.get('err', 'pending'))); continue
    fs = res['fc']['features']
    tiles.append(dict(tile=key, n_islands=len(fs), error=''))
    for f in fs:
        rows = v.rows_for([f], refs, key)
        r = rows[0]
        P = v.parse(f['properties']['states'], f['properties'].get('bridges'))
        ref = next((i for i in range(3) if P[i][1] != 'nd'), None)
        r['_ref'] = P[ref][2] if ref is not None else None
        B = f['properties'].get('bridges') or ''
        r['_strong'] = any(part.split(':')[1].startswith('1') for part in B.split(';') if ':' in part)
        r['pass'] = 'large' if key.startswith('L') else 'fine'
        feats.append((r, f.get('geometry')))

# doublons : une île de la passe large proche d'une île de la passe fine est écartée
fine = [r for r, g in feats if r['pass'] == 'fine']
def near_fine(r):
    req = math.sqrt(r['area_km2'] / math.pi) * 1000
    return any(v.dist_m(r['lat'], r['lon'], q['lat'], q['lon']) <= 500 + req for q in fine)
kept = [(r, g) for r, g in feats if r['pass'] == 'fine' or not near_fine(r)]
for r, g in kept:   # identifiant stable : position du centroïde au millième de degré (environ 100 m)
    r['island_id'] = f"V7N{abs(r['lat']):06.3f}W{abs(r['lon']):07.3f}".replace('.', '')
# Sous-tuiles (« F<x>,<y>~a » à « ~d ») : tuiles calculées en quatre parties après un dépassement de mémoire. Une île dont le
# centroïde tombe sur la limite de deux sous-noyaux peut sortir deux fois : même identifiant et même aire, une seule est
# gardée. Deux îles différentes qui auraient le même identifiant reçoivent un suffixe.
uniq, seen_id = [], {}
for r, g in kept:
    prev = seen_id.get(r['island_id'])
    if prev is not None:
        if abs(prev['area_km2'] - r['area_km2']) <= 0.01 * max(prev['area_km2'], r['area_km2']):
            continue
        n = sum(1 for x, _ in uniq if x['island_id'].startswith(r['island_id']))
        r['island_id'] += 'bcdefgh'[n - 1]
    seen_id.setdefault(r['island_id'], r)
    uniq.append((r, g))
kept = uniq

fields = ['island_id', 'tile', 'pass', 'lat', 'lon', 'area_km2', 'status', 'priority', 'genese', 'ref_epoch', 'states', 'separation',
          'sep_from', 'sep_to', 'transient_contact', 'triage', 'f_sea', 'f_open', 'f_amb', 'r_det', 'f_wbm', 'pers', 'catalogue']
def dump(name, rows):
    w = csv.DictWriter(open(os.path.join(out, name), 'w', encoding='utf-8', newline=''), fieldnames=fields, extrasaction='ignore')
    w.writeheader(); w.writerows(rows)
# Triage de vérification (ajouté après le gel, sans effet sur les statuts ni sur la validation) : une emprise qui était de
# l'eau ou de la glace flottante en 2018-2021 (L18 = abs), ou à toutes les époques lisibles, désigne presque toujours de la
# glace de fjord ou des débris classés terre en 2022-2025 (Victoria Fjord) ; ces candidates sont vérifiées par échantillon.
# Deux autres signaux tirés des fractions de l'époque de référence (10 novembre 2026, après la lecture des 20 premières
# candidates, sans effet sur les statuts) : une île « reliée » sans glace posée dans son anneau (glace posée < 5 % de
# l'anneau lisible) ne l'était que par de la roche, c'est-à-dire par un chenal plus étroit que deux pixels ou par une
# ombre ; une île « en contact » sans aucun pont fort et avec moins de 25 % de glace persistante autour était dans du
# mélange ou de la banquise.
for r, g in kept:
    st = r['states'].split(',')
    seen = [x for x in st if x != 'nd']
    flag = ''
    if st[-1] == 'abs' or (seen and all(x == 'abs' for x in seen)):
        flag = 'glace_flottante_probable'
    elif r['status'] in v.CANDIDATES and r.get('_ref'):
        fd, ft, rd, rt, rc, ru, rw = r['_ref'][:7]
        if r['status'] == 'revelee' and rc / max(rd, 1e-6) < 0.05:
            flag = 'pont_de_roche_seulement'
        elif r['status'] == 'contact_glace' and not r['_strong'] and ru / max(rd, 1e-6) < 0.25:
            flag = 'melange_probable'
    r['triage'] = flag
gj = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'geometry': g, 'properties': {k: x for k, x in r.items() if not k.startswith('_')}} for r, g in kept]}
json.dump(gj, open(os.path.join(out, 'islands_v07.geojson'), 'w', encoding='utf-8'))
cands = sorted([r for r, g in kept if r['status'] in v.CANDIDATES], key=lambda r: (r['triage'] != '', r['priority'], -r['area_km2']))
dump('candidates_v07.csv', cands)
dump('secondary_v07.csv', [r for r, g in kept if r['status'] in v.SECONDARY])
w = csv.DictWriter(open(os.path.join(out, 'tiles_v07.csv'), 'w', encoding='utf-8', newline=''), fieldnames=['tile', 'n_islands', 'error'])
w.writeheader(); w.writerows(tiles)

# validation externe (pré-enregistrée le 10 novembre 2026)
def wilson(k, n, z=1.96):
    if n == 0:
        return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - s) / d, 3), round((c + s) / d, 3))
_ok = {t['tile'] for t in tiles if not t['error']}
_seen = {t['tile'] for t in tiles}
def complete(k):   # une tuile compte si elle a abouti, ou si ses quatre sous-tuiles sont complètes (récursivement)
    if k in _ok:
        return True
    subs = [k + '~' + c for c in 'abcd']
    return any(s in _seen or any(x.startswith(s + '~') for x in _seen) for s in subs) and all(complete(s) for s in subs)
done_tiles = {k for k in {t['tile'].split('~')[0] for t in tiles} if complete(k)}
VAL = []
for r in csv.DictReader(open(val_path, encoding='utf-8')):
    if r['set'] not in ('P', 'N', 'N2'):
        continue
    keys = []
    for t in r['fine_tile'].split(';'):
        m = re.match(r'F([+-]\d+)([+-]\d+)$', t)
        if m:
            keys.append(f'F{int(m.group(1))},{int(m.group(2))}')
    covered = bool(keys) and all(k in done_tiles for k in keys)
    la, lo = float(r['lat']), float(r['lon'])
    best = None
    for q, g in kept:
        d = v.dist_m(la, lo, q['lat'], q['lon'])
        if d <= 500 + math.sqrt(q['area_km2'] / math.pi) * 1000 and (best is None or d < best[0]):
            best = (d, q)
    VAL.append(dict(source_id=r['source_id'], set=r['set'], covered=covered, matched=best is not None,
                    status=best[1]['status'] if best else '', island_id=best[1]['island_id'] if best else '',
                    dist_m=round(best[0]) if best else '', area_v07=best[1]['area_km2'] if best else '', area_pub=r['area_km2'],
                    separation=best[1]['separation'] if best else '', pub=f"{r['year_min']}-{r['year_max']}"))
P = [x for x in VAL if x['set'] == 'P' and x['covered']]
N = [x for x in VAL if x['set'] in ('N', 'N2') and x['covered']]
kP = sum(x['status'] in v.CANDIDATES for x in P)
kN = sum(x['status'] not in v.CANDIDATES for x in N)
rep = dict(tiles_done=len(done_tiles), tiles_err=sum(1 for t in tiles if t['error']), islands=len(kept), candidates=len(cands),
           by_priority={p: sum(r['priority'] == p for r in cands) for p in ('P1', 'P2', 'P3')},
           floating_flag=sum(r['triage'] != '' for r in cands),
           recall_P=f'{kP}/{len(P)}', recall_ci=wilson(kP, len(P)), negatives_ok=f'{kN}/{len(N)}',
           criteria_met=(len(P) == 26 and kP >= 21 and len(N) == 7 and kN >= 6) if len(P) == 26 and len(N) == 7 else 'couverture incomplète',
           detail=VAL)
json.dump(rep, open(os.path.join(out, 'validation_v07.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(json.dumps({k: rep[k] for k in rep if k != 'detail'}, ensure_ascii=False))
