#!/usr/bin/env python3
"""Build validation/v07/RESULTATS_v07.md from the aggregated outputs (validation_v07.json, candidates_v07.csv,
islands_v07.geojson, tiles_v07.csv), the verification register and the catalogue.
Usage: v07_report.py <out dir of v07_aggregate> <verification csv> <catalogue csv> [relecture csv]
relecture csv (optional): source_id, relecture, note — re-reading of the published islands on which the method and
the published list disagree (pre-registered: both counts are reported)."""
import csv, json, math, os, sys, collections

out, verpath, catpath = sys.argv[1:4]
relpath = sys.argv[4] if len(sys.argv) > 4 else None
V = json.load(open(os.path.join(out, 'validation_v07.json'), encoding='utf-8'))
C = list(csv.DictReader(open(os.path.join(out, 'candidates_v07.csv'), encoding='utf-8')))
G = json.load(open(os.path.join(out, 'islands_v07.geojson'), encoding='utf-8'))['features']
T = list(csv.DictReader(open(os.path.join(out, 'tiles_v07.csv'), encoding='utf-8')))
R = list(csv.DictReader(open(verpath, encoding='utf-8')))
CAT = list(csv.DictReader(open(catpath, encoding='utf-8')))
REL = {r['source_id']: r for r in csv.DictReader(open(relpath, encoding='utf-8'))} if relpath and os.path.exists(relpath) else {}


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 1.0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0.0, (c - s) / d), min(1.0, (c + s) / d))


def pct(a):
    return f'{100 * a:.0f} %'


st = collections.Counter(f['properties']['status'] for f in G)
tri = collections.Counter(r['triage'] or 'aucun' for r in C)
cand = {r['island_id']: r for r in C}
byid = {}
for r in R:
    byid.setdefault(r['source'], r)
v07cat = {r['source_id']: r for r in CAT if r.get('added_in') == '0.7'}
TS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(verpath)))), 'data', 'v07', 'tiles_v07.csv')
tstat = collections.Counter(t['status'] for t in csv.DictReader(open(TS, encoding='utf-8'))) if os.path.exists(TS) else collections.Counter()
L = []
L.append('# NewLand v0.7.0 — résultats du criblage du Groenland\n')
L.append('Résultats de la méthode gelée le 10 novembre 2026 (protocole : `protocol/PROTOCOLE.md`, entrées v0.7.0). '
         'Les nombres ci-dessous sont recalculés par `tools/v07_report.py` à partir des sorties.\n')
L.append('## Couverture\n')
L.append(f"Tuiles calculées : **{V['tiles_done']} sur 570** (455 fines, 115 larges), dont {tstat['calculee_sous_tuiles']} en sous-tuiles "
         f"après un dépassement de mémoire ; tuiles partielles (une sous-tuile au moins manquante, îles des parties calculées incluses) : "
         f"{tstat['partielle']} ; non calculées : {tstat['non_calculee']}. Détail : `data/v07/tiles_v07.csv`.\n")
L.append(f"Îles vues en 2022-2025 dans la zone de contact glace-océan : {V['islands']}. Statuts : "
         + ', '.join(f'{k} {v}' for k, v in st.most_common()) + '.\n')
L.append(f"Candidates : {V['candidates']} (P1 {V['by_priority']['P1']}, P2 {V['by_priority']['P2']}, P3 {V['by_priority']['P3']}). "
         'Triage de vérification : ' + ', '.join(f'{k} {v}' for k, v in tri.most_common()) + '.\n')

# --- validation externe
P = [d for d in V['detail'] if d['set'] == 'P']
N = [d for d in V['detail'] if d['set'] in ('N', 'N2')]
L.append('## Validation externe pré-enregistrée\n')
L.append(f"Décompte strict, tel que pré-enregistré : rappel sur les îles publiées séparées en 1991 ou après **{V['recall_P']}** "
         f"(IC de Wilson à 95 % : {V['recall_ci'][0]} à {V['recall_ci'][1]}) ; îles publiées formées avant 1985 non candidates "
         f"**{V['negatives_ok']}**. Critère (au moins 21/26 et 6/7) : **{ {True: 'atteint', False: 'non atteint'}.get(V['criteria_met'], V['criteria_met']) }**.\n")
if REL:
    # positive manquée dont la relecture montre une erreur de la liste : retirée du dénominateur ;
    # négative candidate dont la relecture donne raison à la méthode : comptée correcte
    CAND = ('nee', 'revelee', 'contact_glace', 'a_verifier', 'nouvelle_tardive')
    Pk = [d for d in P if d['covered'] and REL.get(d['source_id'], {}).get('relecture') not in ('liste_en_defaut', 'hors_definition')]
    kP = sum(1 for d in Pk if d['status'] in CAND)
    nP = len(Pk)
    kN = sum(1 for d in N if d['covered'] and (d['status'] not in ('nee', 'revelee', 'contact_glace', 'a_verifier', 'nouvelle_tardive')
                                                 or REL.get(d['source_id'], {}).get('relecture') == 'liste_en_defaut'))
    nN = sum(1 for d in N if d['covered'])
    L.append(f"Décompte après relecture des désaccords sur images (prévu par le protocole, non aveugle) : rappel {kP}/{nP}, "
             f"négatives correctes {kN}/{nN}. Détail dans la colonne « Relecture ».\n")
L.append('| Île | Jeu | Couverte | Trouvée | Statut v0.7 | Séparation auto | Date publiée | Relecture |\n|---|---|---|---|---|---|---|---|')
for d in P + N:
    rl = REL.get(d['source_id'], {})
    L.append(f"| {d['source_id']} | {d['set']} | {'oui' if d['covered'] else 'non'} | {'oui' if d['matched'] else 'non'} | "
             f"{d['status'] or '—'} | {d['separation'] or '—'} | {d['pub']} | {rl.get('note', '')} |")

# --- vérification
L.append('\n## Vérification visuelle des candidates\n')
L.append('Lecteur 1 (l\'auteur des calculs, non aveugle), sur des séries datées Landsat et Sentinel-2. '
         'Une île est confirmée si elle est isolée sur les deux scènes claires les plus récentes (V1) et reliée à un glacier, '
         'ou sous sa glace, sur la première scène claire (V2) ; la date est la fourchette entre la dernière scène reliée et la '
         'première scène isolée (V3). Sinon elle reste « à vérifier » (niveau C) et n\'entre pas au catalogue.\n')
unfl = [r for r in C if not r['triage']]
fl = [r for r in C if r['triage']]
def tally(rows):
    c = collections.Counter()
    for r in rows:
        v = byid.get(r['island_id'])
        c[v['verdict'] if v else 'non_lue'] += 1
    return c
cu, cf = tally(unfl), tally(fl)
L.append('| Classe | Candidates | Lues | Confirmées | Rejetées | À vérifier | Non lues |\n|---|---|---|---|---|---|---|')
for name, rows, c in (('sans signal (toutes à lire)', unfl, cu), ('signalées (échantillon aléatoire)', fl, cf)):
    read = len(rows) - c['non_lue']
    L.append(f"| {name} | {len(rows)} | {read} | {c['confirmee']} | {c['rejetee']} | {c['a_verifier']} | {c['non_lue']} |")
ru = len(unfl) - cu['non_lue']
if ru:
    lo, hi = wilson(cu['confirmee'], ru)
    L.append(f"\nPrécision des candidates sans signal (confirmées / lues) : {cu['confirmee']}/{ru} = {pct(cu['confirmee'] / ru)} "
             f"(IC de Wilson : {pct(lo)} à {pct(hi)}).")
rf = len(fl) - cf['non_lue']
if rf:
    lo, hi = wilson(cf['confirmee'], rf)
    L.append(f" Candidates signalées : {cf['confirmee']}/{rf} confirmées dans l'échantillon (IC : {pct(lo)} à {pct(hi)}), "
             f"soit au plus environ {round(hi * len(fl))} îles nouvelles attendues parmi les {len(fl)} signalées.\n")
known = [r for r in R if r['verdict'] == 'confirmee' and r['source'] not in v07cat]
new = [r for r in R if r['verdict'] == 'confirmee' and r['source'] in v07cat]
L.append('\n### Îles nouvelles confirmées et ajoutées au catalogue\n')
L.append('| Identifiant | Île v0.7 | Lieu | Surface (km²) | Séparation lue | Nouveauté | Premières traces trouvées |\n|---|---|---|---|---|---|---|')
for r in sorted(new, key=lambda r: v07cat[r['source']]['persistent_id']):
    c = v07cat[r['source']]
    L.append(f"| {c['persistent_id']} | {r['source']} ({float(r['lat']):.4f}, {float(r['lon']):.4f}) | {c['region']} | {r['area_km2']} | "
             f"{r['v3_visual_separation']} | {c['novelty']} | {c['osm_status'][:140]} |")
if known:
    L.append('\n### Îles déjà publiées confirmées par la lecture\n')
    L.append('| Île v0.7 | Surface (km²) | Séparation lue | Notes |\n|---|---|---|---|')
    for r in known:
        L.append(f"| {r['source']} | {r['area_km2']} | {r['v3_visual_separation']} | {r['notes'][:200]} |")
av = [r for r in R if r['verdict'] == 'a_verifier']
L.append(f"\n### À vérifier (niveau C, hors catalogue) : {len(av)}\n")
L.append('| Île v0.7 | Surface (km²) | Statut v0.7 | Raison |\n|---|---|---|---|')
for r in av:
    L.append(f"| {r['source']} | {r['area_km2']} | {r['status_v07']} | {r['notes'][:220]} |")
# --- restant à faire
todo = [r for r in unfl if r['island_id'] not in byid]
L.append(f"\n## Restant à faire\n")
L.append(f"Candidates sans signal non lues : {len(todo)}.\n")
if todo:
    L.append('| Île v0.7 | Tuile | Surface (km²) | Statut v0.7 | Priorité | Catalogue |\n|---|---|---|---|---|---|')
    for r in sorted(todo, key=lambda r: (r['priority'], -float(r['area_km2']))):
        L.append(f"| {r['island_id']} | {r['tile']} | {r['area_km2']} | {r['status']} | {r['priority']} | {r['catalogue']} |")
part = [t for t in csv.DictReader(open(TS, encoding='utf-8')) if t['status'] in ('partielle', 'non_calculee')] if os.path.exists(TS) else []
L.append(f"\nTuiles incomplètes : {len(part)} — " + ', '.join(f"{t['tile']} ({t['status']})" for t in part) + '.')
L.append('\nCes calculs et lectures reprennent après la remise à zéro du quota Earth Engine (mode restreint depuis le 10 novembre 2026).')
open(os.path.join(os.path.dirname(verpath), 'RESULTATS_v07.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L[:12]))
