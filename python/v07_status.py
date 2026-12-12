#!/usr/bin/env python3
"""NewLand v0.7.0 : statut, genèse, datation et priorité des îles à partir des états par époque calculés dans Earth Engine
(V7.islands, pipeline/ee/tn_v07.js).

Époques historiques : R84 1984-1990, R91 1991-1995, R96 1996-2002, L03 2003-2007, L08 2008-2012, L13 2013-2017,
L18 2018-2021 ; la fin (F, 2022-2025) est isolée par construction (l'île n'est retenue que si son anneau est de la mer).

Valeurs par époque : fd, ft (emprise lisible, terrain), rd, rt, rc, ru, rw (anneau lisible, terrain, glace posée, glace
ambiguë, eau ou glace mobile) et, depuis v0.7.0, fl (roche de l'emprise).

États (dans cet ordre) :
  nd       emprise lisible < 0,5 ou anneau lisible < 0,6 ;
  abs      moins de 20 % de l'emprise était du terrain (eau ou glace flottante) ;
  join     au moins 20 % de l'anneau lisible était du terrain (roche ou glace posée) : l'île était reliée ;
  contact  au moins 10 % de l'anneau lisible était de la glace (posée ou ambiguë) : contact de glacier possible ;
  iso      au moins 80 % de l'anneau lisible était de l'eau (ou de la glace vue ouverte) ;
  trace    3 à 10 % de glace dans l'anneau sans 80 % d'eau ;
  mix      autre cas.
Aux époques de référence (R84, R91, R96), join et contact viennent du test de connexité (D10, propriété « bridges ») :
join = un polygone de roche ou de glace posée touchant l'île atteint le bord d'une fenêtre autour d'elle ; contact = même
test en ajoutant la glace persistante sur l'eau ; sans pont, l'île était isolée (iso), quelle que soit la composition de
l'anneau. Sans propriété « bridges » (sorties antérieures), les seuils de fraction s'appliquent aussi à la référence.
Statut = état de la référence (première époque lisible parmi R84, R91, R96) : abs -> nee, join -> revelee,
contact -> contact_glace, trace -> contact_faible, mix -> a_verifier, iso -> preexistante ; aucune référence lisible ->
nouvelle_tardive si une époque ultérieure est abs/join/contact, sinon reference_indeterminee.
Une candidate qui n'a pas au moins trois époques historiques lisibles devient « lecture_insuffisante » (couche
secondaire, non comptée comme candidate).
Datation (D7) : séparation (ou émergence) entre le début de la dernière époque abs/join/contact et la fin de la première
époque iso après laquelle l'île n'est plus jamais abs ni join ; un contact ultérieur est noté « contact transitoire »
(banquise, mélange) et ne déplace pas la date.
Genèse (D9) : nee -> « emergee » (l'emprise était de l'eau) ; sinon roche >= 50 % de l'emprise à la référence ->
« detachee » (roche reliée devenue île), < 50 % -> « degagee_glace » (emprise sous la glace à la référence).
Priorité de vérification : P1 = référence abs/join, anneau de référence lisible >= 0,8 et anneau final lisible >= 0,8 ;
P2 = référence contact (ou abs/join moins lisible) ; P3 = autres candidates.
Usage : v07_status.py <fc.json> [catalogue.csv ...]
"""
import csv, json, math, sys

VERSION = '0.7.0'
EP = [('R84', 1984, 1990), ('R91', 1991, 1995), ('R96', 1996, 2002), ('L03', 2003, 2007), ('L08', 2008, 2012),
      ('L13', 2013, 2017), ('L18', 2018, 2021), ('F', 2022, 2025)]
REF = 3
TH = dict(fd=0.5, rd=0.6, born=0.2, join=0.2, contact=0.10, trace=0.03, iso=0.8, rock=0.5, p1=0.8, min_epochs=3)
NEW = ('abs', 'join', 'contact')
STRONG = ('abs', 'join')
CANDIDATES = ('nee', 'revelee', 'contact_glace', 'a_verifier', 'nouvelle_tardive')
SECONDARY = ('contact_faible', 'lecture_insuffisante')


def epoch_state(v):
    fd, ft, rd, rt, rc, ru, rw = v[:7]
    if fd < TH['fd'] or rd < TH['rd']:
        return 'nd'
    if ft / fd < TH['born']:
        return 'abs'
    if rt / rd >= TH['join']:
        return 'join'
    ice = (rc + ru) / rd
    if ice >= TH['contact']:
        return 'contact'
    if rw / rd >= TH['iso']:
        return 'iso'
    if ice >= TH['trace']:
        return 'trace'
    return 'mix'


def parse(states, bridges=None):
    B = {}
    for part in (bridges or '').split(';'):
        if ':' in part:
            k, vals = part.split(':')
            B[k] = tuple(int(x) for x in vals.split(','))
    out = []
    for part in states.split(';'):
        k, vals = part.split(':')
        v = tuple(float(x) for x in vals.split(','))
        s = epoch_state(v)
        if k in B and s not in ('nd', 'abs'):
            s = 'join' if B[k][0] else 'contact' if B[k][1] else 'iso'
        out.append((k, s, v))
    return out


def status(states, r_det=1.0, bridges=None):
    P = parse(states, bridges)
    st = [s for _, s, _ in P] + ['iso']
    ref = next((i for i in range(REF) if st[i] != 'nd'), None)
    if ref is None:
        late = next((i for i in range(REF, len(st) - 1) if st[i] in NEW), None)
        s = 'nouvelle_tardive' if late is not None else 'reference_indeterminee'
    else:
        s = {'abs': 'nee', 'join': 'revelee', 'contact': 'contact_glace', 'trace': 'contact_faible', 'iso': 'preexistante',
             'mix': 'a_verifier'}[st[ref]]
    # au moins trois époques historiques lisibles pour établir une histoire (sinon lecture insuffisante)
    if s in CANDIDATES and sum(x != 'nd' for x in st[:-1]) < TH['min_epochs']:
        s = 'lecture_insuffisante'
    # D7 : première époque isolée sans rattachement fort ensuite
    sep = next((i for i in range(len(st)) if st[i] == 'iso' and any(st[j] in NEW for j in range(i))
                and not any(st[j] in STRONG for j in range(i + 1, len(st)))), None)
    bracket, y0, y1, transient = '', '', '', ''
    if sep is not None:
        last = max(j for j in range(sep) if st[j] in NEW)
        y0, y1 = EP[last][1], EP[sep][2]
        bracket = f'{y0}-{y1}'
        transient = ','.join(EP[j][0] for j in range(sep + 1, len(st)) if st[j] == 'contact')
    # D9 : genèse
    genese = ''
    if ref is not None and s in CANDIDATES + SECONDARY:
        v = P[ref][2]
        if s == 'nee':
            genese = 'emergee'
        elif len(v) >= 8:
            genese = 'detachee' if v[7] / max(v[0], 1e-6) >= TH['rock'] else 'degagee_glace'
    # priorité
    prio = ''
    if s in CANDIDATES + SECONDARY:
        rd_ref = P[ref][2][2] if ref is not None else 0
        if st[ref if ref is not None else 0] in STRONG and rd_ref >= TH['p1'] and r_det >= TH['p1']:
            prio = 'P1'
        elif s in ('nee', 'revelee', 'contact_glace'):
            prio = 'P2'
        else:
            prio = 'P3'
    return dict(status=s, ref_epoch=(EP[ref][0] if ref is not None else ''), states=','.join(st[:-1]), separation=bracket,
                sep_from=y0, sep_to=y1, transient_contact=transient, genese=genese, priority=prio)


def dist_m(la1, lo1, la2, lo2):
    p1, p2 = math.radians(la1), math.radians(la2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def load_refs(paths):
    refs = []
    for path in paths:
        for r in csv.DictReader(open(path, encoding='utf-8')):
            sid = r.get('source_id') or r.get('candidate_id')
            if r.get('lat') and r.get('lon'):
                refs.append((sid, r.get('persistent_id', ''), float(r['lat']), float(r['lon'])))
    return refs


def match(p, refs):
    if not refs:
        return ''
    req = math.sqrt(p['area_km2'] / math.pi) * 1000
    d, sid, pid = min((dist_m(p['lat'], p['lon'], la, lo), sid, pid) for sid, pid, la, lo in refs)
    return f'{sid} {pid} ({d:.0f} m)'.replace('  ', ' ') if d <= 500 + req else ''


def rows_for(feats, refs, tile=''):
    rows = []
    for f in feats:
        p = f['properties']
        r = status(p['states'], p.get('r_det') or 0, p.get('bridges'))
        rows.append(dict(tile=tile, lat=round(p['lat'], 5), lon=round(p['lon'], 5), area_km2=round(p['area_km2'], 3), **r,
                         candidate=r['status'] in CANDIDATES, f_sea=round(p['f_sea'], 2), f_open=round(p.get('f_open') or 0, 2),
                         f_amb=round(p.get('f_amb') or 0, 2), r_det=round(p.get('r_det') or 0, 2), f_wbm=round(p.get('f_wbm') or 0, 2),
                         pers=round(p.get('pers') or 0, 2), catalogue=match(p, refs)))
    return rows


def main():
    fc = json.load(open(sys.argv[1], encoding='utf-8'))
    feats = fc['features'] if isinstance(fc, dict) else fc
    return rows_for(feats, load_refs(sys.argv[2:]))


if __name__ == '__main__':
    rows = main()
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()) if rows else ['status'])
    w.writeheader(); w.writerows(rows)
