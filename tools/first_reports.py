#!/usr/bin/env python3
"""Fiches détaillées des îles signalées pour la première fois (et des îles reclassées après recherche d'antériorité).

Lit data/catalogue.csv, data/v07/islands_v07.geojson et validation/v07/prior_mentions_v07.json ;
écrit validation/v07/ILES_NOUVELLES_v07.md et data/v07/first_reports_v07.geojson.
Usage : python3 tools/first_reports.py [repo]   (repo = dossier courant par défaut)
Les textes descriptifs (LECTURE) résument les séries d'images datées du registre de vérification ;
les chiffres (coordonnées, surfaces, fenêtres, distances) viennent des fichiers de données.
"""
import csv, json, os, sys, math, re

R = sys.argv[1] if len(sys.argv) > 1 else '.'
EP = ['R84', 'R91', 'R96', 'L03', 'L08', 'L13', 'L18']
EPY = {'R84': '1984-1990', 'R91': '1991-1995', 'R96': '1996-2002', 'L03': '2003-2007', 'L08': '2008-2012',
       'L13': '2013-2017', 'L18': '2018-2021'}

# identifiant de l'île dans la couche v0.7 (quand la méthode v0.7 l'a vue)
V7ID = {'TN-0089': 'V7N74726W056537', 'TN-0107': 'V7N72795W054475', 'TN-0108': 'V7N72776W054466',
        'TN-0109': 'V7N72790W054425'}

# glacier le plus proche dans le jeu « nouvelles côtes 2000-2020 » de Kavan et al. (2025) et distance (m)
KAVAN = {'TN-0089': ('HAYES_GLETSCHER_M_SS', 76), 'TN-0107': ('UPERNAVIK_ISSTROM_SS', 4407),
         'TN-0108': ('UPERNAVIK_ISSTROM_SS', 2558), 'TN-0109': ('UPERNAVIK_ISSTROM_SS', 2099),
         'TN-0110': ('UPERNAVIK_ISSTROM_SS', 222), 'TN-0111': ('RGI60-05.07490', 88),
         'TN-0112': ('HAYES_GLETSCHER_M_SS', 986), 'TN-0113': ('KAKIVFAAT_SERMIAT', 1561),
         'TN-0114': ('RGI60-05.12344', 199), 'TN-0115': ('RINK_GLETSCHER', 196),
         'TN-0116': ('UNNAMED_ANORITUUP_KA', 84), 'TN-0117': ('UNNAMED_ANORITUUP_KA', 102),
         'TN-0118': ('NW_NONAME3', 187), 'TN-0119': ('RGI60-05.04361', 73), 'TN-0120': ('QALERALLIT_SERMIAT', 70),
         'TN-0121': ('ZACHARIAE_ISSTROM', 463), 'TN-0122': ('ZACHARIAE_ISSTROM', 21),
         'TN-0123': ('ZACHARIAE_ISSTROM', 52), 'TN-0124': ('ZACHARIAE_ISSTROM', 5681), 'TN-0125': ('NW_NONAME3', 203)}

# titre court, glacier, genèse en clair, lecture des images, incertitudes
LECTURE = {
 'TN-0089': ("Îlot du front de Hayes Gletscher (branche médiane), baie de Melville", "Hayes Gletscher",
   "née : rocher sorti de sous le front du glacier",
   "Sous le front du glacier le 28 août 2012 (Landsat 7) ; langue de glace résiduelle le 8 septembre 2013 ; îlot entouré "
   "d'eau le 3 août 2014 (Landsat 8). Îlot rocheux de 0,08 à 0,09 km², à environ 140 m de la côte, avec un reste de glace, "
   "le 8 août 2016, le 28 août 2020 et le 4 août 2024 (Sentinel-2).",
   "Datation serrée (deux ans). Sous le seuil de 0,5 km² des listes publiées."),
 'TN-0107': ("Île de 3,6 km² devant le front sud de l'Upernavik Isstrøm", "Upernavik Isstrøm (front sud)",
   "révélée : terre rattachée par la glace du glacier, isolée par son recul",
   "Rattachée par la glace du glacier sud (glace à moraines médianes) le 8 septembre 1985, le 31 août 1988, le 6 août 1991, "
   "le 22 septembre 1994 et le 8 août 1997 ; séparée, avec un reste de glace morte sur son flanc est, le 8 août 2000 ; "
   "entourée d'eau le 24 août 2003 et sur toutes les scènes suivantes (2006 à 2024).",
   "La glace morte de 2000 laisse la séparation entre 1997 et 2003. Déjà dessinée comme île dans le trait de côte PGS "
   "(imagerie des environs de 2000), sans mention de son origine."),
 'TN-0108': ("Île de 2,8 km² devant le front sud de l'Upernavik Isstrøm", "Upernavik Isstrøm (front sud)",
   "révélée : terre rattachée au nord par la glace du glacier",
   "Rattachée au nord par la glace du glacier sud le 8 septembre 1985 et le 31 août 1988 ; front en recul le 6 août 1991 et "
   "le 22 septembre 1994 ; entourée d'eau le 8 août 1997 et sur toutes les scènes suivantes (2000 à 2024).",
   "Fenêtre large (1988-1997) : les scènes de 1991 et 1994 sont à revoir en pleine résolution."),
 'TN-0109': ("Îlot de 0,05 km² devant le front sud de l'Upernavik Isstrøm", "Upernavik Isstrøm (front sud)",
   "née : îlot sorti de sous la glace",
   "Sous la glace du glacier sud de 1985 à 1994 ; au bord du front le 8 août 1997 ; îlot rocheux dans l'eau le 8 août 2000 "
   "et sur toutes les scènes suivantes (2003 à 2024).",
   "Au seuil de surface de la méthode (0,05 km²)."),
 'TN-0110': ("Îlot de 0,27 km² au sud du front de l'Upernavik Isstrøm", "Upernavik Isstrøm (front sud)",
   "née : rocher sorti de sous le front, puis séparé de la rive par un chenal",
   "Sous le front du glacier sud de 1985 à 1997 ; roche au front, encore au contact de la glace, de 2000 à 2009 ; îlot séparé "
   "de la rive sud par un chenal étroit le 19 septembre 2013 et sur les scènes suivantes (2017, 2021, 2024).",
   "Le chenal est étroit : à confirmer en pleine résolution (OSM rattache encore le rocher au continent)."),
 'TN-0111': ("Îlot du sud-est, archipel Søren Norby", "glacier local RGI60-05.07490",
   "née : rocher sorti de sous la glace d'un glacier local",
   "Sous la glace du glacier de 1985 à 2004 ; rocher apparu au front en 2013, puis entouré d'eau en 2017, 2021 et 2024 "
   "(Landsat, Sentinel-2).",
   "Fenêtre 2004-2017 (pas de scène lisible entre les deux)."),
 'TN-0112': ("Îlot de Hayes Gletscher, baie de Melville", "Hayes Gletscher",
   "révélée : affleurement dans le glacier dégagé par le recul du front",
   "Affleurement pris dans le glacier de 1985 à 1992 ; dégagé par le recul du front entre 1992 et 2000 ; îlot isolé en 2017 "
   "et 2021, dans le mélange de glace en 2024.",
   "Séparation antérieure à 2000, donc hors de la période couverte par Kavan et al. (2000-2020)."),
 'TN-0113': ("Île de 3,4 km² au nord-ouest de la baie Kangerlussuaq (région d'Upernavik)", "Kakivfaat Sermiat",
   "révélée : île détachée du front d'un glacier",
   "Extrémité ouest au contact du glacier de 1985 à 1996 ; détachée du front entre 1996 et 2000-2004 ; île isolée en 2020, "
   "2022, 2024 et 2025. La datation automatique de la méthode (2008-2021) est contredite par les images.",
   "La plus grande des îles nouvelles de l'ouest dans ce lot ; 4,27 km² dans OSM (contour PGS). L'île ZH01 de Ziaja et Haska "
   "(2023), à 7 km, est une autre île."),
 'TN-0114': ("Rocher allongé de Nordre Parallelgletsjer, côte est", "Nordre Parallelgletsjer (RGI60-05.12344)",
   "révélée : rocher détaché de la marge du glacier",
   "Rocher au contact de la glace du glacier le 9 août 1985, le 18 août 1994 et le 9 juillet 2000 ; détaché entre 2000 et le "
   "13 septembre 2016 ; isolé dans l'eau et le mélange sur Sentinel-2 le 1er août 2019 et le 29 juillet 2023.",
   "Fenêtre de seize ans (aucune scène lisible entre 2000 et 2016). Cartographié dans OSM en janvier 2026 seulement."),
 'TN-0115': ("Île de Rink Gletscher, baie de Melville", "Rink Gletscher",
   "née : rochers dégagés par le recul du front",
   "Sous la glace du glacier le 7 septembre 1985 ; rocher au front le 26 août 2001 ; isolé le 31 août 2013 ; présent sur "
   "Sentinel-2 le 9 août 2019 et le 15 août 2023.",
   "Déjà île dans le trait de côte PGS (vers 2000) : la séparation peut être antérieure à 2001. Émergence déjà signalée par "
   "M. Pelto (blog, 2013)."),
 'TN-0116': ("Îlot de la baie d'Isortoq, sud-est", "glacier d'Anorituup Kangerlua",
   "née : îlot dégagé par le recul du glacier",
   "Sous la glace du glacier le 12 juillet 1999 et le 17 juillet 2001 ; îlot dégagé par le recul du glacier le 16 juillet "
   "2015 ; en eau libre le 3 juillet 2019 et le 14 août 2023.",
   "Aucune scène TM lisible en 1984-1990. L'île K29 de Kavan et al. (2025), à 1,2 km, est une autre île."),
 'TN-0117': ("Second îlot de la baie d'Isortoq, sud-est", "glacier d'Anorituup Kangerlua",
   "née : emprise prise dans la glace du glacier en 1999",
   "Emprise dans la glace du glacier le 12 juillet 1999 (structures d'écoulement continues) ; îlot rocheux en eau libre le "
   "3 juillet 2019 et le 14 août 2023.",
   "Fenêtre large (1999-2019) : les scènes de 2001 et 2015 ne sont pas lisibles à la relecture fine. À 670 m de TN-0116 et "
   "1,1 km de K29."),
 'TN-0118': ("Îlot de De Dødes Fjord, nord-ouest (près de Kap York)", "glacier sans nom (NW_NONAME3)",
   "révélée : rocher pris dans une langue de glacier",
   "Traits de roche dans une langue de glacier le 20 septembre 1997 et le 30 septembre 2001 ; rocher au bout de la langue le "
   "16 septembre 2013 ; îlot rocheux avec un reste de glace, en eau libre, le 5 août 2019 et le 14 août 2023 ; le glacier au "
   "sud-est en est séparé par l'eau.",
   "Fenêtre 2013-2019."),
 'TN-0119': ("Îlot du détroit Ikerasassuaq (Prins Christian Sund), sud", "Sermeq Kujalleq (RGI60-05.04361)",
   "née : rocher sorti de sous le glacier",
   "Sous la glace le 21 septembre 1999 et le 16 septembre 2000 ; rocher au contact du front le 15 septembre 2014 ; îlot en "
   "eau libre le 3 juillet 2019 et le 1er septembre 2024, le front ayant reculé au nord.",
   "Île en formation déjà signalée par M. Pelto (blog, 2018, « Island 2 »)."),
 'TN-0120': ("Îlot de la baie Qalerallit Imaa, sud", "Qalerallit Sermia",
   "née : îlot sorti de sous le glacier",
   "Sous la glace le 30 juillet 1992 et le 30 août 2006 ; glace encore au contact au nord-ouest le 11 juillet 2014 ; îlot en "
   "eau libre le 4 juillet 2019 et le 8 juillet 2023.",
   "Le site figure, encore au front, sur les images 2012 d'un billet de M. Pelto, sans île décrite."),
 'TN-0121': ("Îlot du secteur des fronts de Zachariae Isstrøm et 79N, nord-est", "Zachariae Isstrøm",
   "révélée : crête rocheuse prise dans la glace (langue flottante possible)",
   "Crêtes rocheuses prises dans la glace le 21 août 1987, le 6 août 1995 et le 25 août 2000 ; eau libre tout autour le "
   "2 août 2019 et le 12 août 2021 ; glace de mer en 2022 et 2023.",
   "Scène de 2014 illisible, d'où la fenêtre 2000-2019. Si la glace de 1987-2000 était flottante, la genèse est G5 "
   "(plate-forme de glace) plutôt que G1. L'île K14 de Kavan et al. (34 km²) est à 5,5 km."),
 'TN-0122': ("Îlot voisin (580 m) sur la même crête, secteur de Zachariae Isstrøm", "Zachariae Isstrøm",
   "révélée : crête rocheuse prise dans la glace (langue flottante possible)",
   "Crête prise dans la glace le 21 août 1987, le 6 août 1995 et le 4 août 2014 ; eau libre le 2 août 2019 et le 12 août 2021 "
   "(vignette de l'îlot voisin) ; glace de mer en 2022, 2024 et 2025.",
   "Même remarque sur la genèse possible G5."),
 'TN-0123': ("Îlot des îles Achton Friis, Zachariae Isstrøm", "Zachariae Isstrøm",
   "révélée : rocher pris dans la glace du glacier",
   "Rocher dans la glace le 11 août 1988, le 6 août 1995 et le 4 août 2014 ; anneau d'eau le 2 août 2019 ; îlot en eau libre, "
   "séparé par l'eau du glacier qui le bordait, le 3 août 2020 et le 12 août 2021 ; glace de mer de 2022 à 2025.",
   "Le plus petit du lot (0,05 km²). L'île K15 de Kavan et al., à 1,1 km, est une autre île."),
 'TN-0124': ("Île de 7,7 km² libérée de la plate-forme de Zachariae Isstrøm", "Zachariae Isstrøm",
   "révélée : île prise dans la glace de Zachariae Isstrøm (plate-forme flottante possible)",
   "Prise dans la plate-forme de glace le 6 août 1995 et le 11 août 2006 ; eau libre à l'ouest mais glace encore au contact à "
   "l'est le 29 août 2014 et le 2 août 2019 ; eau semée de floes tout autour le 2 août 2020 et le 3 août 2021 ; glace de mer "
   "de 2022 à 2025.",
   "La plus grande du lot (9,2 km² dans OSM, île sans nom). Si la plate-forme était flottante, la terre était déjà une île "
   "sous une glace flottante : la nouveauté porte sur son dégagement (genèse G5) plus que sur la terre elle-même."),
 'TN-0125': ("Île de De Dødes Fjord, nord-ouest", "glacier sans nom (NW_NONAME3)",
   "révélée : rocher au bout d'une langue de glacier",
   "Rocher au bout d'une langue de glace le 30 septembre 2001 et le 16 septembre 2013 ; île arrondie en eau libre le 5 août "
   "2019, avec une fine bande de glace vers l'est ; bande disparue le 8 août 2020 ; eau libre le 8 août 2020, le 13 août 2021 "
   "et le 18 août 2025.",
   "Fenêtre 2013-2020. TN-0118, à 6,3 km, est une autre île du même fjord."),
}

ORDER = ['TN-0089', 'TN-0107', 'TN-0108', 'TN-0109', 'TN-0110', 'TN-0111', 'TN-0112', 'TN-0113', 'TN-0114',
         'TN-0116', 'TN-0117', 'TN-0118', 'TN-0120', 'TN-0121', 'TN-0122', 'TN-0123', 'TN-0124', 'TN-0125',
         'TN-0115', 'TN-0119']


def fnum(x, d=None):
    try:
        v = float(x)
    except Exception:
        return str(x)
    if d is None:
        d = 2 if v >= 1 else 3
    return f"{v:.{d}f}".replace('.', ',')


MOIS = 'janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre'


def osm_short(r):
    """Date de première cartographie de l'île dans OSM, ou « non séparée »."""
    if r['osm_status'].startswith('non séparée'):
        return 'non séparée'
    for field in ('osm_status', 'source', 'prior_mentions_checked'):
        m = re.search(r'(\d{1,2}(?:er)? (?:' + MOIS + r') \d{4})', r[field] or '')
        if m:
            pgs = ' (PGS)' if 'PGS' in r['osm_status'] or 'Prototype Global Shoreline' in r['osm_status'] else ''
            return m.group(1) + pgs
    return ''


def main():
    cat = {r['persistent_id']: r for r in csv.DictReader(open(os.path.join(R, 'data/catalogue.csv'), encoding='utf-8'))}
    g = json.load(open(os.path.join(R, 'data/v07/islands_v07.geojson'), encoding='utf-8'))
    feats = {f['properties']['island_id']: f for f in g['features']}
    out_feats = []
    first = [p for p in ORDER if cat[p]['novelty'] != 'known']
    reclass = [p for p in ORDER if cat[p]['novelty'] == 'known']
    L = []
    L.append('# Îles signalées pour la première fois par NewLand (v0.5 à v0.7)\n')
    L.append(f"Fichier produit par `tools/first_reports.py` à partir de `data/catalogue.csv`, `data/v07/islands_v07.geojson` et "
             f"`validation/v07/prior_mentions_v07.json`. Les contours sont dans `data/v07/first_reports_v07.geojson`.\n")
    L.append("**Ce que « premier signalement » veut dire ici.** La terre peut figurer sur une carte (OpenStreetMap, trait de côte PGS) "
             "ou dans un jeu de données (les nouvelles côtes 2000-2020 de Kavan et al. 2025), mais aucune source trouvée ne décrit "
             "son émergence ni ne la date (`novelty = first_scientific_report`). La recherche d'antériorité a porté sur les listes "
             "publiées d'îles nouvelles (Ziaja et Ostafin 2019 ; Ziaja et Haska 2023 ; Kavan et al. 2025), le jeu de nouvelles côtes "
             "de Kavan et al., l'historique d'OpenStreetMap, le blog « From a Glacier's Perspective » de M. Pelto (liste de 2017 et "
             "billets par glacier), une recherche Consensus (29 articles) et une recherche web par nom de glacier. Une absence de "
             "résultat ne prouve pas l'absence de mention : chaque fiche dit ce qui a été cherché.\n")
    L.append("**Ce que la lecture vaut.** Chaque île a été vérifiée sur des séries datées Landsat et Sentinel-2 par un seul lecteur, "
             "qui a aussi conçu la méthode (lecture non aveugle). Une seconde lecture indépendante reste à faire avant tout usage "
             "comme référence.\n")
    L.append(f"## Synthèse : {len(first)} premiers signalements et {len(reclass)} îles reclassées\n")
    L.append('| Id | Lieu | Glacier | Lat. | Lon. | Surface (km²) | Genèse | Séparation | Vue en | OSM depuis | Côte de Kavan (m) |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|')
    for p in first + reclass:
        r = cat[p]
        t = LECTURE[p]
        kv = KAVAN.get(p, ('', ''))
        star = ' (reclassée)' if p in reclass else ''
        gd = r['genesis'] + (' (G5 ?)' if p in ('TN-0121', 'TN-0122', 'TN-0124') else '')
        L.append(f"| {p}{star} | {t[0]} | {t[1]} | {r['lat']} | {r['lon']} | {fnum(r['area_km2'])} | {gd} | "
                 f"{r['year_min']}-{r['year_max']} | {r['last_seen_year']} | {osm_short(r)} | {kv[1]} |")
    L.append('')
    tot = sum(float(cat[p]['area_km2']) for p in first)
    L.append(f"Surface totale des {len(first)} premiers signalements : {fnum(tot, 2)} km², dont {fnum(cat['TN-0124']['area_km2'], 2)} km² "
             f"pour TN-0124. Toutes sont au Groenland et toutes viennent du recul d'un glacier qui se jette dans la mer (G1) ; "
             f"pour TN-0121, TN-0122 et TN-0124 la glace d'origine a pu être flottante (G5).\n")
    L.append('## Fiches\n')
    for p in first + reclass:
        r = cat[p]
        t = LECTURE[p]
        kv = KAVAN.get(p, ('', ''))
        L.append(f"### {p} — {t[0]}\n")
        L.append(f"- **Position** : {r['lat']}° N, {abs(float(r['lon']))}° O ({r['region']}) ; glacier : {t[1]} "
                 f"(nom du jeu de Kavan et al. : {kv[0]}).")
        L.append(f"- **Surface** : {fnum(r['area_km2'])} km² (contour de la méthode, 2022-2025).")
        g5 = ' (G5 possible)' if p in ('TN-0121', 'TN-0122', 'TN-0124') else ''
        L.append(f"- **Genèse** : {r['genesis']}{g5}, {t[2]}.")
        L.append(f"- **Séparation** : entre {r['year_min']} et {r['year_max']} (lecture visuelle) ; présente en {r['last_seen_year']}.")
        L.append(f"- **Images** : {t[3]}")
        vid = V7ID.get(p, r['source_id'])
        f = feats.get(vid)
        if f:
            pr = f['properties']
            st = pr['states'].split(',')
            hist = ' · '.join(f"{e} {s}" for e, s in zip(EP, st))
            L.append(f"- **Vue par la méthode v0.7** : statut `{pr['status']}`, historique par époque {hist} "
                     f"(join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; "
                     f"fenêtre automatique {pr['separation']}.")
            geom = f['geometry']
            props = {'persistent_id': p, 'source_id': r['source_id'], 'novelty': r['novelty'], 'genesis': r['genesis'],
                     'area_km2': float(r['area_km2']), 'year_min': int(r['year_min']), 'year_max': int(r['year_max']),
                     'last_seen_year': int(r['last_seen_year']), 'glacier': t[1], 'method_status_v07': pr['status'],
                     'method_states_v07': pr['states'], 'method_window_v07': pr['separation'], 'kavan_m': kv[1]}
            out_feats.append({'type': 'Feature', 'geometry': geom, 'properties': props})
        else:
            L.append("- **Vue par la méthode v0.7** : non isolée par la méthode (rocher rattaché au continent dans ses données).")
            props = {'persistent_id': p, 'source_id': r['source_id'], 'novelty': r['novelty'], 'genesis': r['genesis'],
                     'area_km2': float(r['area_km2']), 'year_min': int(r['year_min']), 'year_max': int(r['year_max']),
                     'last_seen_year': int(r['last_seen_year']), 'glacier': t[1], 'method_status_v07': '',
                     'method_states_v07': '', 'method_window_v07': '', 'kavan_m': kv[1]}
            out_feats.append({'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [float(r['lon']), float(r['lat'])]},
                              'properties': props})
        L.append(f"- **Cartes et données** : OpenStreetMap — {r['osm_status']} ; nouvelles côtes 2000-2020 de Kavan et al. — "
                 f"trait le plus proche à {kv[1]} m.")
        L.append(f"- **Mentions antérieures** : {r['prior_mentions_checked']}")
        if r['novelty'] == 'known':
            L.append(f"- **Source antérieure** : {r['source']} — {r['url']}")
        L.append(f"- **Apport de ce travail** : {r['contribution_this_work']}")
        L.append(f"- **Incertitudes** : {t[4]}")
        L.append('')
    L.append('## Îles reclassées le 14 novembre 2026\n')
    L.append("TN-0115 et TN-0119 avaient été publiées en v0.7.0 comme premiers signalements. La recherche élargie a trouvé leur "
             "émergence dans le blog de M. Pelto (2013 et 2018). Elles passent en `known` (source : littérature grise) ; la "
             "contribution de ce travail se limite à leur datation sur images, à leur contour et à la confirmation de leur isolement.\n")
    open(os.path.join(R, 'validation/v07/ILES_NOUVELLES_v07.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    gj = {'type': 'FeatureCollection', 'name': 'first_reports_v07', 'features': out_feats}
    json.dump(gj, open(os.path.join(R, 'data/v07/first_reports_v07.geojson'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(first), 'first reports,', len(reclass), 'reclassified,', len(out_feats), 'features')


if __name__ == '__main__':
    main()
