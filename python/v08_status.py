#!/usr/bin/env python3
"""NewLand v0.8.0 (gelé le 14 novembre 2026) : statut, genèse, datation et priorité des îles à partir des sorties de V8.islands
(pipeline/ee/tn_v08.js). Reprend v07_status.py (gelé) et ajoute :

  ponts de référence « s,i,w » (E3, E4) : s = pont fort (roche ou glace posée jusqu'au bord de la fenêtre) ;
      i = ce pont contient de la glace posée ; w = pont faible (avec la glace persistante sur l'eau) qui atteint le bord
      et rejoint la glace de 2000. État de référence (hors nd et abs) : s et i -> join ; s sans i -> roche ;
      sinon w -> contact ; sinon iso.
  statuts hors candidates (couche secondaire) :
      pont_roche  (E4) référence reliée par de la roche seule : chenal non résolu ou genèse non glaciaire ;
      recente     (E5) séparation jamais vue avant 2022 (aucune époque historique lisible non reliée après la dernière
                  époque reliée) : à revoir l'année suivante ;
      sans_roche  (E6) aucune roche vue dans l'emprise avant 2022 (fraction de roche < 0,3 à toutes les époques lisibles) :
                  glace sale, débris ou fragment de langue pris pour de la terre ;
      attenante   (E2) île de la passe « roche seule » encore au contact d'un glacier (5 à 50 % de glace de glacier dans
                  l'anneau) : île en formation.
Le reste (seuils des états, datation D7, genèse D9, priorité) est celui de v0.7.0.
Usage : v08_status.py <fc.json> [catalogue.csv ...]   (même format de sortie que v07_status.py, plus pass et attached)
"""
import json, sys
import v07_status as V7

VERSION = '0.8.0'
EP = V7.EP
REF = V7.REF
TH = dict(V7.TH, rock_seen=0.3)
CANDIDATES = V7.CANDIDATES
SECONDARY = V7.SECONDARY + ('pont_roche', 'recente', 'sans_roche', 'attenante')
NEW = V7.NEW
STRONG = V7.STRONG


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
        s = V7.epoch_state(v)
        if k in B and s not in ('nd', 'abs'):
            b = B[k]
            if len(b) == 3:
                s = 'join' if (b[0] and b[1]) else 'roche' if b[0] else 'contact' if b[2] else 'iso'
            else:                                   # sorties v0.7 (s, w)
                s = 'join' if b[0] else 'contact' if b[1] else 'iso'
        out.append((k, s, v))
    return out


def rock_seen(P):
    fr = [v[7] / v[0] for _, s, v in P if len(v) > 7 and v[0] >= TH['fd'] and s != 'nd']
    return (max(fr) if fr else None)


def status(states, r_det=1.0, bridges=None, attached=0):
    P = parse(states, bridges)
    st = [s for _, s, _ in P] + ['iso']
    ref = next((i for i in range(REF) if st[i] != 'nd'), None)
    if ref is None:
        late = next((i for i in range(REF, len(st) - 1) if st[i] in NEW), None)
        s = 'nouvelle_tardive' if late is not None else 'reference_indeterminee'
    else:
        s = {'abs': 'nee', 'join': 'revelee', 'contact': 'contact_glace', 'trace': 'contact_faible', 'iso': 'preexistante',
             'mix': 'a_verifier', 'roche': 'pont_roche'}[st[ref]]
    if s in CANDIDATES and sum(x != 'nd' for x in st[:-1]) < TH['min_epochs']:
        s = 'lecture_insuffisante'
    # E5 (tour 1 du développement) : la séparation doit être vue avant 2022, c'est-à-dire au moins une époque historique
    # lisible, ni reliée (join, ou roche comme en D7) ni absente (abs), après la dernière époque reliée ou absente ;
    # sinon « recente ».
    if s in CANDIDATES:
        s2 = ['join' if x == 'roche' else x for x in st]
        lastj = max([i for i in range(7) if s2[i] in STRONG] or [-1])
        if lastj >= 0 and not any(s2[i] not in ('nd',) + STRONG for i in range(lastj + 1, 7)):
            s = 'recente'
    # E6 : roche jamais vue dans l'emprise avant 2022
    rs = rock_seen(P)
    if s in CANDIDATES and rs is not None and rs < TH['rock_seen']:
        s = 'sans_roche'
    # E2 : île encore au contact d'un glacier
    if s in CANDIDATES and int(attached or 0) == 1:
        s = 'attenante'
    # datation D7 (états « roche » traités comme reliés)
    st2 = ['join' if x == 'roche' else x for x in st]
    sep = next((i for i in range(len(st2)) if st2[i] == 'iso' and any(st2[j] in NEW for j in range(i))
                and not any(st2[j] in STRONG for j in range(i + 1, len(st2)))), None)
    bracket, y0, y1, transient = '', '', '', ''
    if sep is not None:
        last = max(j for j in range(sep) if st2[j] in NEW)
        y0, y1 = EP[last][1], EP[sep][2]
        bracket = f'{y0}-{y1}'
        transient = ','.join(EP[j][0] for j in range(sep + 1, len(st2)) if st2[j] == 'contact')
    genese = ''
    if ref is not None and s in CANDIDATES + SECONDARY:
        v = P[ref][2]
        if s == 'nee':
            genese = 'emergee'
        elif len(v) >= 8:
            genese = 'detachee' if v[7] / max(v[0], 1e-6) >= TH['rock'] else 'degagee_glace'
    prio = ''
    if s in CANDIDATES:
        rd_ref = P[ref][2][2] if ref is not None else 0
        if st[ref if ref is not None else 0] in STRONG and rd_ref >= TH['p1'] and r_det >= TH['p1']:
            prio = 'P1'
        elif s in ('nee', 'revelee', 'contact_glace'):
            prio = 'P2'
        else:
            prio = 'P3'
    return dict(status=s, ref_epoch=(EP[ref][0] if ref is not None else ''), states=','.join(st[:-1]), separation=bracket,
                sep_from=y0, sep_to=y1, transient_contact=transient, genese=genese, priority=prio,
                rock_seen=('' if rs is None else round(rs, 2)))


def main():
    fc = json.load(open(sys.argv[1], encoding='utf-8'))
    feats = fc['features'] if isinstance(fc, dict) else fc
    out = []
    for f in feats:
        p = f['properties']
        r = status(p['states'], p.get('r_det') or 0, p.get('bridges'), p.get('attached', 0))
        r.update({k: p.get(k) for k in ('lat', 'lon', 'area_km2', 'pass', 'f_sea', 'f_open', 'f_amb', 'f_glac', 'r_det', 'f_wbm', 'f_seadyn')})
        out.append(r)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
