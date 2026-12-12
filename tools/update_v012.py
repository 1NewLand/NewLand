#!/usr/bin/env python3
"""Passage du catalogue de la version 0.11.1 à la version 0.12.0 (6 décembre 2026).

    python tools/update_v012.py            # applique les corrections et les ajouts (une seule fois)

Contenu :
- corrections issues du contrôle de l'auteur (ArcticDEM, Google Earth) et de la reprise sur Sentinel-2 / Landsat :
  TN-0089 (coordonnées), TN-0110 (retirée : terre rattachée), TN-0112 (datation), TN-0111 et TN-0113 (contrôle ajouté) ;
- reprise d'antériorité : TN-0126 était déjà annoncée en 2018 (groupe RiskSat) -> novelty = known ;
- noms officiels russes de 2020 (îles Ossokina et Kouznetsova, Nortbrouk occidental et oriental) ;
- ajouts trouvés par la reprise bibliographique (presse russe, décrets de 2020, gazetier SCAR élargi, éruptions de 2026,
  îlots « les plus septentrionaux » au nord du Groenland, démentis en 2025) ;
- nouvelles pistes dans data/candidates_to_verify.csv.
Le script refuse de tourner deux fois (il s'arrête si TN-0147 existe déjà).
"""
import csv, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'data', 'catalogue.csv')
REG = os.path.join(ROOT, 'data', 'id_registry.txt')
CAND = os.path.join(ROOT, 'data', 'candidates_to_verify.csv')
V = '0.12'
TODAY = '2026-12-06'

with open(CAT, encoding='utf-8', newline='') as fh:
    rd = csv.DictReader(fh)
    FIELDS = rd.fieldnames
    rows = list(rd)
by = {r['persistent_id']: r for r in rows}
if 'TN-0147' in by:
    sys.exit('déjà appliqué (TN-0147 existe)')


def upd(pid, **kw):
    r = by[pid]
    for k, v in kw.items():
        assert k in FIDS, k
        r[k] = v
    r['changed_in'] = V


def app(pid, field, text, sep=' '):
    r = by[pid]
    r[field] = (r[field].rstrip() + sep + text).strip() if r[field] else text
    r['changed_in'] = V


FIDS = set(FIELDS)

# ---------------------------------------------------------------- corrections
upd('TN-0089', lat='74.72625', lon='-56.53683', coord_precision='exact', coord_uncertainty_km='0.05')
app('TN-0089', 'image_check', "; reprise du 6 décembre 2026 : îlot entouré d'eau au point corrigé sur Sentinel-2 le 4 août 2022 et le 3 juillet 2023")
app('TN-0089', 'remarks', "Coordonnées corrigées le 6 décembre 2026 : l'ancien point (74,7262 ; −56,54, longitude arrondie à deux décimales) "
    "tombait à environ 95 m à l'ouest du centre de l'îlot, au bord de l'eau ; l'auteur ne trouvait que de l'eau à ce point sur ArcticDEM "
    "et Google Earth. Le point est désormais le centre du contour de la méthode.")

upd('TN-0110', status='retracted',
    status_note="pas une île : terre rattachée à la rive sud (Sentinel-2 du 28 juillet 2023 et du 4 juillet 2024 ; contrôle de l'auteur sur ArcticDEM et Google Earth)")
app('TN-0110', 'image_check', "; reprise du 6 décembre 2026 : sur Sentinel-2 (2023-07-28, 2024-07-04), le lobe rocheux est continu avec la rive sud, "
    "le chenal vu sur Landsat le 19 septembre 2013 n'est pas résolu (zone d'ombre portée)")
app('TN-0110', 'remarks', "RETIRÉE le 6 décembre 2026 : l'auteur ne voit pas d'île sur ArcticDEM ni sur Google Earth (bout de terre collé à la côte), "
    "OpenStreetMap la rattache au continent et Sentinel-2 ne montre aucun chenal. C'est une terre découverte par le recul du front, "
    "rattachée à la côte ; le catalogue n'inventorie pas ces côtes déglacées (voir Kavan et al. 2025). Gardée pour mémoire.")

upd('TN-0112', year_min='2002', year_max='2013')
app('TN-0112', 'image_check', "; reprise du 6 décembre 2026 : au contact de la glace du glacier sur son flanc est le 10 août 2002 (Landsat 7) "
    "et à moitié sous la glace dans le masque GIMP de 2000 ; entourée d'eau libre le 16 septembre 2013 (Landsat 7) ; "
    "sur Sentinel-2 en août 2022, 2024 et 2025, glace de mer côtière au sud-ouest (la même zone est de l'eau libre en 2013 et de l'océan dans le masque GIMP)")
app('TN-0112', 'remarks', "Datation corrigée le 6 décembre 2026 : l'ancienne fourchette 1992-2000 datait le dégagement de la roche, "
    "pas sa séparation du glacier (entre 2002 et 2013). ArcticDEM v4.1 est aplati au niveau de la mer sur toute la baie (22 m ellipsoïdaux), "
    "ce qui explique que l'île n'y apparaisse pas ; l'auteur la voit sur Google Earth.")

app('TN-0113', 'image_check', "; reprise du 6 décembre 2026 : chenal d'eau de 200 à 400 m entre l'île et la côte continentale au nord "
    "sur Sentinel-2 (2024-07-04, 2024-09-03) ; l'île paraît collée à la côte sur Google Earth à cause de l'ombre portée")
app('TN-0111', 'image_check', "; reprise du 6 décembre 2026 : îlot entouré d'eau et de glaces flottantes devant le front "
    "sur Sentinel-2 (2023-08-18, 2024-09-02, 2025-09-26) ; absent d'ArcticDEM (bandes antérieures à l'émergence)")

# TN-0126 : déjà annoncée en 2018
upd('TN-0126', novelty='known', existence='published',
    source="Groupe de projet scolaire RiskSat (A. Makarenko et V. Saenko) : première annonce le 31 janvier 2018 (lectures Korolev, Samara), "
           "relayée par Roscosmos et la presse russe en février 2018 ; île de 410 × 780 m au front du glacier Vilkitski Iouzhny, "
           "centre 75°34′06,67″ N, 58°17′52,2″ E (à environ 75 m du point du catalogue), reconnue par le service hydrographique de la Marine",
    url='https://forbes.kz/news/newsid_166050',
    contribution_this_work="datation de la séparation et aire sur images ; identification avec l'île annoncée en 2018",
    remarks="Île révélée par le recul du glacier Vilkitski Iouzhny, à 1 km au sud-est de l'île Kouznetsova (TN-0128). "
            "Présentée comme première mention dans la version 0.11.1 ; la reprise du 6 décembre 2026 a trouvé l'annonce de 2018 (même position). "
            "C'est probablement aussi l'île signalée par M. Pelto (2017) au front du glacier Tchernycheva (golfe de Vilkitski).")
app('TN-0126', 'prior_mentions_checked', f"; {TODAY} : annonce RiskSat/Roscosmos de 2018 trouvée (même île, à 75 m), "
    "billet de M. Pelto du 20 octobre 2017 (glacier Tchernycheva), décrets russes de 2020 (îles Kouznetsova, Boukhmeïer, Ossokina)")

# noms officiels russes de 2020
upd('TN-0002', name='Île Ossokina (остров Осокина)')
app('TN-0002', 'source', "; nom donné par le décret du gouvernement russe n° 2716-r du 20 octobre 2020 (75°57,9′ N, 60°20,3′ E, à environ 75 m du point publié)")
app('TN-0006', 'remarks', "Les deux parties ont été nommées Zapadny Nortbrouk (79°58,0′ N, 50°14,0′ E) et Vostotchny Nortbrouk (79°59,0′ N, 50°55,0′ E) "
    "par le décret du gouvernement russe n° 2700-r du 19 octobre 2020.")
app('TN-0128', 'remarks', "Coordonnées du décret n° 2701-r du 19 octobre 2020 : 75°34,5′ N, 58°16,7′ E.")

# reprise d'antériorité des premières mentions restantes (6 décembre 2026)
GL = ['TN-0089', 'TN-0107', 'TN-0108', 'TN-0109', 'TN-0111', 'TN-0112', 'TN-0113', 'TN-0114', 'TN-0116', 'TN-0117', 'TN-0118',
      'TN-0120', 'TN-0121', 'TN-0122', 'TN-0123', 'TN-0124', 'TN-0125']
NEIGH = {'TN-0107': "l'île nommée Uilortusoq (56 km²) est à 1,35 km et ne la contient pas",
         'TN-0108': "l'île nommée Uilortusoq (56 km²) est à 1,37 km et ne la contient pas",
         'TN-0114': "l'île nommée Pukkittivaalagajik (Fladø, 7,4 km²) est à 390 m et ne la contient pas",
         'TN-0111': "îles nommées voisines : Tsikiviitsor (Jens Munk Ø), archipel Søren Norby",
         'TN-0123': "îles nommées voisines : Achton Friis Ø et archipel Achton Friis Øer"}
for pid in GL:
    t = (f"; {TODAY} : OpenStreetMap avec les noms officiels du registre Nunat Aqqi importés en janvier 2026 (API 0.6, environ 2 km autour du point) : "
         "aucun nom sur l'île" + (f" ({NEIGH[pid]})" if pid in NEIGH else '') +
         " ; NASA Earth Observatory, presse danoise et groenlandaise, liste de M. Pelto (20 octobre 2017) : aucune mention")
    app(pid, 'prior_mentions_checked', t, sep='')
app('TN-0127', 'prior_mentions_checked', f"; {TODAY} : recherche web (Barry Glacier, Barry Arm, « new island ») et OpenStreetMap "
    "(seuls Barry Arm Fjord et Coxe Glacier sont nommés à 2 km) : aucune mention", sep='')

# ---------------------------------------------------------------- ajouts
BASE = {k: '' for k in FIELDS}


def new(**kw):
    r = dict(BASE)
    r.update(kw)
    r.setdefault('added_in', V)
    r['added_in'] = V
    r['changed_in'] = V
    assert set(r) == FIDS, set(r) ^ FIDS
    return r


SCAR = ('https://placenames.aq/geoserver/SCAR/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=SCAR:composite_gazetteer'
        '&outputFormat=application/json&CQL_FILTER=place_name_mapping%3D%27{}%27')
SCAR_DET = "requête élargie du gazetier SCAR (récits mentionnant recul, séparation, disparition de glace ou formation), 6 décembre 2026"
NORTH_SRC = ("Nissen, Forsberg et Rasch 2025, Polar Record (doi:10.1017/S0032247425000051) : l'expédition de 2022 n'a trouvé à ces positions "
             "que des icebergs échoués chargés de débris")
NORTH_REM = ("Îlot annoncé comme la terre émergée la plus septentrionale, au nord de Kaffeklubben (Inuit Qeqertaat). "
             "Nissen et al. (2025) montrent que ces îlots sont des icebergs échoués et non des îles ; la pointe nord de Kaffeklubben "
             "reste la terre la plus septentrionale. Gardé pour mémoire.")
NEW = [
    new(persistent_id='TN-0147', source_id='RGO-2020',
        name='Îlot du golfe de Vilkitski (2020)',
        region="Nouvelle-Zemble (Russie), île Severny, golfe de Vilkitski (mer de Barents), front du glacier Vilkitski Iouzhny",
        lat='75.56414', lon='58.30410', coord_precision='source_centroid', coord_uncertainty_km='0.1', genesis='G1', entity_type='island',
        year_min='2020', year_max='2020', since_1972='true', status='present', status_note='présent (Sentinel-2, 27 juillet 2024)',
        last_seen_year='2024', area_km2='0.056', evidence_level='A',
        image_check="Sentinel-2 : langue de glace reliée au glacier le 3 juillet 2019 ; îlot séparé du front le 24 juillet 2020 ; "
                    "îlot rocheux entouré d'eau le 27 juillet 2024, à environ 540 m au sud-sud-est de TN-0126 (lecture IA, 6 décembre 2026 ; direction corrigée le 6 décembre 2026 : la vignette en EPSG:3413 est tournée d'environ 100° à cette longitude)",
        source="Société russe de géographie (RGO), 14 juillet 2020 : îlot formé le 9 juillet 2020 par l'effondrement du pont de glace "
               "qui le reliait au glacier, 410 × 200 m, 5,6 ha, centre 75°33′50,89″ N, 58°18′14,76″ E (groupe scolaire RiskSat) ; "
               "existence confirmée par un détachement de la Flotte du Nord en août 2020",
        url='https://rgo.ru/activity/redaction/articles/rossiyskie-shkolniki-otkryli-novyy-ostrov-v-arktike/',
        existence='published', contribution_this_work='vérification et datation sur images (2019, 2020, 2024)',
        detected_by="recherche bibliographique (contrôle d'antériorité de TN-0126, 6 décembre 2026)",
        osm_status='aucun contour fermé contenant le point (6 décembre 2026)',
        remarks="Troisième île nouvelle du golfe de Vilkitski, après l'île Kouznetsova (TN-0128) et l'île annoncée en 2018 (TN-0126).",
        novelty='known'),
    new(persistent_id='TN-0148', source_id='RUS-2716r-Bukhmeyer',
        name='Île Boukhmeïer (остров Бухмейера)',
        region="Nouvelle-Zemble (Russie), île Severny, côte de la mer de Kara, à 2,2 km à l'est de l'île Ossokina (TN-0002)",
        lat='75.96167', lon='60.42000', coord_precision='source_centroid', coord_uncertainty_km='0.2', genesis='G1', entity_type='island',
        year_min='2001', year_max='2015', since_1972='true', status='present', status_note='présente (Sentinel-2, juillet 2024)',
        last_seen_year='2024', evidence_level='A',
        image_check="Landsat 7 (2000-08-12, 2001-08-08) : position au bord de la glace du glacier ; Landsat 8 (2015-07-31) : front en retrait ; "
                    "Sentinel-2 (2024-07-25) : îlot allongé d'environ 500 × 150 m entouré d'eau près de la position du décret (lecture IA, 6 décembre 2026)",
        source="Gouvernement de la Fédération de Russie, décret n° 2716-r du 20 octobre 2020 (75°57,7′ N, 60°25,2′ E) ; "
               "île découverte par le service hydrographique de la Flotte du Nord (expéditions de 2014-2015)",
        url='http://static.government.ru/media/files/MtQ1My03FMbF2hCJd63CIGHsXENHBOdU.pdf',
        existence='published', contribution_this_work='vérification sur images et fourchette de séparation',
        detected_by='recherche bibliographique (décrets russes de 2020, 6 décembre 2026)',
        osm_status='aucun contour fermé contenant le point (6 décembre 2026)',
        remarks="Île « vytaïavchi » (sortie de la glace) nommée en même temps que les îles Ossokina (TN-0002) et Kouznetsova (TN-0128). "
                "Fourchette de séparation large, à resserrer.",
        novelty='known'),
    new(persistent_id='TN-0149', source_id='SCAR-Amsler', name='Amsler Island',
        region="Antarctique, archipel Palmer, au large de la côte sud de l'île Anvers (station Palmer)",
        lat='-64.7611', lon='-64.0917', coord_precision='source_centroid', coord_uncertainty_km='0.5', genesis='G1', entity_type='island',
        year_min='2005', year_max='2005', since_1972='true', status='present', status_note='présente (gazetier, 2007)',
        evidence_level='C', image_check='non vérifié',
        source="Gazetier composite de l'Antarctique du SCAR, entrées des États-Unis (US-ACAN, 2007) et du Royaume-Uni (2008)",
        url=SCAR.format('Amsler%20Island'), existence='published', contribution_this_work='aucun (reprise de la source, non vérifiée)',
        detected_by=SCAR_DET, osm_status='non contrôlée',
        remarks="Cartographiée pendant des décennies comme une pointe de l'île Anvers (pointe Norsel), le piémont glaciaire Marr en recouvrant "
                "la partie est ; un recul rapide en 2005 a ouvert un chenal de plusieurs centaines de mètres. Longue d'environ 1,6 km.",
        novelty='known'),
    new(persistent_id='TN-0150', source_id='SCAR-Napier', name='Napier Island',
        region="Antarctique, baie Marguerite (côte Fallières), ancienne plate-forme de glace Wordie",
        lat='-69.2333', lon='-67.7833', coord_precision='source_centroid', coord_uncertainty_km='0.5', genesis='G5', entity_type='island',
        year_max='1999', since_1972='true', status='present', status_note='île en grande partie englacée (gazetier)',
        evidence_level='C', image_check='non vérifié',
        source="Gazetier composite de l'Antarctique du SCAR, entrée des États-Unis (nom modifié par l'UK-APC)",
        url=SCAR.format('Napier%20Island'), existence='published', contribution_this_work='aucun (reprise de la source, non vérifiée)',
        detected_by=SCAR_DET, osm_status='non contrôlée',
        remarks="Cartographiée en 1958 comme « Napier Ice Rise » dans la plate-forme Wordie ; renommée île après le recul général du front "
                "de la plate-forme vers 1999, qui a montré qu'il s'agissait d'une île. Date d'isolement non précisée (recul engagé dans les années 1970).",
        novelty='known'),
    new(persistent_id='TN-0151', source_id='SCAR-Buffer', name='Buffer Island',
        region="Antarctique, côte Fallières, à l'ouest de l'ancienne plate-forme de glace Wordie",
        lat='-69.1667', lon='-67.3167', coord_precision='source_centroid', coord_uncertainty_km='0.5', genesis='G5', entity_type='island',
        year_max='1999', since_1972='true', status='present', status_note='île en grande partie englacée (gazetier)',
        evidence_level='C', image_check='non vérifié',
        source="Gazetier composite de l'Antarctique du SCAR, entrée des États-Unis (nom modifié par l'UK-APC)",
        url=SCAR.format('Buffer%20Island'), existence='published', contribution_this_work='aucun (reprise de la source, non vérifiée)',
        detected_by=SCAR_DET, osm_status='non contrôlée',
        remarks="Cartographiée en 1958 comme « Buffer Ice Rise » ; renommée île après le recul général du front de la plate-forme Wordie vers 1999.",
        novelty='known'),
    new(persistent_id='TN-0152', source_id='SCAR-Vladigerov', name='Îlot du passage Vladigerov',
        region="Antarctique, îles Biscoe, passage Vladigerov entre les îles Lavoisier et Krogh",
        lat='-66.2825', lon='-66.8972', coord_precision='approximate', coord_uncertainty_km='1.0', genesis='G1', entity_type='island',
        year_min='2000', year_max='2013', since_1972='true', status='present', status_note='présent (gazetier, 2013)',
        area_km2='0.05', evidence_level='C', image_check='non vérifié',
        source="Gazetier composite de l'Antarctique du SCAR, entrée bulgare du passage Vladigerov (2013)",
        url=SCAR.format('Vladigerov%20Passage'), existence='published', contribution_this_work='aucun (reprise de la source, non vérifiée)',
        detected_by=SCAR_DET, osm_status='non contrôlée',
        remarks="Îlot de 420 × 150 m dans la partie la plus étroite du passage, formé par le recul de la calotte de l'île Lavoisier "
                "au début du XXIe siècle ; position approximative (milieu du passage).",
        novelty='known'),
    new(persistent_id='TN-0153', source_id='SCAR-Kaliman', name='Kaliman Island',
        region="Antarctique, îles Shetland du Sud, baie Walker (île Livingston)",
        lat='-62.6253', lon='-60.6622', coord_precision='source_centroid', coord_uncertainty_km='0.2', genesis='G1', entity_type='attached_land',
        year_min='2000', year_max='2009', since_1972='true', status='present', status_note='présente (gazetier, 2017)',
        area_km2='0.02', evidence_level='C', image_check='non vérifié',
        source="Gazetier composite de l'Antarctique du SCAR, entrée bulgare",
        url=SCAR.format('Kaliman%20Island'), existence='published', contribution_this_work='aucun (reprise de la source, non vérifiée)',
        detected_by=SCAR_DET, osm_status='non contrôlée',
        remarks="Îlot rocheux de 250 × 80 m relié à l'île Livingston par un tombolo morainique de 600 m, formé par le recul du glacier Verila "
                "pendant la première décennie du XXIe siècle : île rattachée au sens de ce catalogue (comme Boatin Island, TN-0131).",
        novelty='known'),
    new(persistent_id='TN-0154', source_id='BG-2026-NW', name="Îlot nord-ouest d'Anak Krakatau (2026)",
        region="Indonésie, détroit de la Sonde, à environ 760 m au nord-ouest de la côte d'Anak Krakatau",
        lat='-6.0885', lon='105.4144', coord_precision='approximate', coord_uncertainty_km='0.5', genesis='V', entity_type='island',
        year_min='2026', year_max='2026', since_1972='true', status='unknown',
        status_note='signalé le 24 septembre 2026 ; persistance non vérifiée', last_seen_year='2026', evidence_level='C',
        image_check="non concluant (nuages) sur Sentinel-2 le 18 octobre et le 2 décembre 2026",
        source="Badan Geologi (Agence géologique d'Indonésie), annonce du 24 septembre 2026 reprise par ANTARA : deux îlots détectés par des marins "
               "et sur une image Sentinel du 23 septembre 2026, à 760 m (nord-ouest) et 495 m (sud-est) de la côte, après l'éruption continue des 4-6 septembre 2026",
        url='https://en.antaranews.com/news/432589/two-new-islands-form-near-mount-anak-krakatau-after-eruptions',
        existence='published', contribution_this_work='aucun (reprise de la source ; position estimée)',
        detected_by='veille de presse (6 décembre 2026)', osm_status='non contrôlée',
        remarks="Position estimée à partir de la distance et de la direction annoncées. Les îlots volcaniques de ce type sont souvent éphémères.",
        novelty='known'),
    new(persistent_id='TN-0155', source_id='BG-2026-SE', name="Îlot sud-est d'Anak Krakatau (2026)",
        region="Indonésie, détroit de la Sonde, à environ 495 m au sud-est de la côte d'Anak Krakatau",
        lat='-6.1098', lon='105.4359', coord_precision='approximate', coord_uncertainty_km='0.5', genesis='V', entity_type='island',
        year_min='2026', year_max='2026', since_1972='true', status='unknown',
        status_note='signalé le 24 septembre 2026 ; persistance non vérifiée', last_seen_year='2026', evidence_level='C',
        image_check="non concluant (nuages) sur Sentinel-2 le 18 octobre et le 2 décembre 2026",
        source="Badan Geologi (Agence géologique d'Indonésie), annonce du 24 septembre 2026 reprise par ANTARA (voir TN-0154)",
        url='https://en.antaranews.com/news/432589/two-new-islands-form-near-mount-anak-krakatau-after-eruptions',
        existence='published', contribution_this_work='aucun (reprise de la source ; position estimée)',
        detected_by='veille de presse (6 décembre 2026)', osm_status='non contrôlée',
        remarks="Position estimée ; l'AFP place cet îlot au sud-ouest, l'agence géologique au sud-est.",
        novelty='known'),
    new(persistent_id='TN-0156', source_id='BG-2026-ext', name="Extension d'Anak Krakatau (éruption des 4-6 septembre 2026)",
        region="Indonésie, détroit de la Sonde, côtes nord-ouest à sud-ouest d'Anak Krakatau",
        lat='-6.1000', lon='105.4160', coord_precision='approximate', coord_uncertainty_km='1.0', genesis='V', entity_type='attached_land',
        year_min='2026', year_max='2026', since_1972='true', status='present', status_note="mesurée le 15 septembre 2026",
        last_seen_year='2026', area_km2='0.328', evidence_level='C', image_check='non vérifié',
        source="Badan Geologi : surface d'Anak Krakatau portée de 312,3 ha (8 août 2026) à 345,1 ha (15 septembre 2026) "
               "par les coulées de lave de l'éruption continue des 4-6 septembre 2026 (analyse d'images Sentinel)",
        url='https://www.idxchannel.com/news/luas-gunung-anak-krakatau-bertambah-328-hektare-pascaerupsi/all',
        existence='published', contribution_this_work='aucun (reprise de la source)',
        detected_by='veille de presse (6 décembre 2026)', osm_status='non contrôlée',
        remarks="Gain de 32,8 ha sur la mer et sur l'ancienne surface ; point placé sur la côte ouest.",
        novelty='known'),
    new(persistent_id='TN-0157', source_id='NASA-EO-2026-Iwo', name="Extension de la côte sud-est d'Iwo Jima (Iōtō), novembre 2026",
        region="Japon, îles Volcano (Ogasawara), côte sud-est d'Iwo Jima",
        lat='24.7590', lon='141.3260', coord_precision='approximate', coord_uncertainty_km='0.3', genesis='V', entity_type='attached_land',
        year_min='2026', year_max='2026', since_1972='true', status='present', status_note="présente le 21 novembre 2026 ; érosion attendue",
        last_seen_year='2026', area_km2='0.5', evidence_level='A',
        image_check="Sentinel-2 du 21 novembre 2026 : lobe de terre nouveau sur la côte sud-est, avec panache de vapeur (lecture IA, 6 décembre 2026)",
        source="NASA Earth Observatory, « Eruption Extends Iwo Jima's Beach », 24 novembre 2026 : environ 50 ha de plage nouvelle "
               "(Landsat 9, 26 octobre et 11 novembre 2026), terre confirmée par les garde-côtes japonais le 16 novembre 2026",
        url='https://science.nasa.gov/?p=1517146',
        existence='published', contribution_this_work='vérification sur une image datée',
        detected_by='veille de presse (6 décembre 2026)', osm_status='non contrôlée',
        remarks="Distincte de l'île née en 2023 au large d'Iwo Jima (TN-0070).",
        novelty='known'),
]
NORTH = [
    ('TN-0158', 'NORTH-Oodaaq', 'Oodaaq (îlot au nord de Kaffeklubben)', '83.6667', '-30.6667', '1978', 'annoncé en 1978 (U. Petersen, levé danois)'),
    ('TN-0159', 'NORTH-ATOW1996', 'ATOW1996', '83.67633', '-30.64406', '1996', 'annoncé en 1996 (American Top of the World Expedition)'),
    ('TN-0160', 'NORTH-83-42', '83-42 (Eklipse)', '83.70144', '-30.64706', '2003', 'annoncé en 2003 (D. Schmitt)'),
    ('TN-0161', 'NORTH-StrayDogWest', 'Stray Dog West (Kitaa Qeqertaq)', '83.67694', '-31.18333', '2007', 'annoncé en 2007 (D. Schmitt)'),
    ('TN-0162', 'NORTH-QeqertaqAvannarleq', 'Qeqertaq Avannarleq', '83.68308', '-30.69783', '2021',
     "annoncé le 27 août 2021 (Université de Copenhague, expédition Leister)"),
]
for pid, sid, name, la, lo, yr, first in NORTH:
    NEW.append(new(persistent_id=pid, source_id=sid, name=name,
                   region="Groenland, nord (mer de Lincoln, au nord de Kaffeklubben / Inuit Qeqertaat)",
                   lat=la, lon=lo, coord_precision='approximate', coord_uncertainty_km='1.0', genesis='S', entity_type='island',
                   year_min=yr, year_max=yr, since_1972='true', status='retracted',
                   status_note='iceberg échoué chargé de débris, pas une île (Nissen et al. 2025)', evidence_level='B',
                   image_check='non vérifié', source=f"{NORTH_SRC} ; {first}",
                   url='https://doi.org/10.1017/S0032247425000051', existence='published',
                   contribution_this_work='aucun (reprise de la source)',
                   detected_by="recherche bibliographique (îles « les plus septentrionales », 6 décembre 2026)",
                   osm_status='non contrôlée', remarks=NORTH_REM, novelty='known'))

rows.extend(NEW)
with open(CAT, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
with open(REG, 'a', encoding='utf-8') as fh:
    for r in NEW:
        fh.write(r['persistent_id'] + '\n')

# ---------------------------------------------------------------- pistes
C = [
    ['SCAR-Renard', '-65.0261', '-63.7764', 'Antarctique, côte de Graham (cap Renard)', '', 'île',
     "gazetier SCAR : chenal apparu avant 2000-2001 par perte de glace (Renard Island, nommée en 2008)", 'UK-APC 2008', 'non contrôlé',
     "dater le chenal sur Landsat (1973-2000) pour savoir s'il est postérieur au 23 juillet 1972", V],
    ['RiskSat-2016', '', '', 'Nouvelle-Zemble (Russie), glacier Vize', '', 'île',
     "île « Khroustalny » signalée en 2016 par le groupe scolaire RiskSat (non enregistrée)", 'presse russe 2018-2020', 'non contrôlé',
     "retrouver les coordonnées ; vérifier si elle fait partie des îles de la baie de Vize (TN-0129)", V],
    ['Pelto2017-Tasija', '', '', 'Nouvelle-Zemble (Russie), glaciers Tasija et Krayniy', '', 'île',
     "île nouvelle au front de 1990 (Landsat 1990 et 2015)", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser l'île sur Landsat 1990/2015 à partir des images du billet", V],
    ['Pelto2017-Nizkiy', '', '', 'Nouvelle-Zemble (Russie), glacier Nizkiy', '', 'île',
     "île nouvelle au front de 1990 (Landsat 1990 et 2015)", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser l'île sur Landsat 1990/2015 à partir des images du billet", V],
    ['Pelto2017-Krivosheina', '', '', 'Nouvelle-Zemble (Russie), glacier Krivosheina', '', 'île',
     "île nouvelle (point A, Landsat 1990 et 2015)", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser l'île sur Landsat 1990/2015 à partir des images du billet", V],
    ['Pelto2017-Vasilievbreen', '', '', 'Svalbard, Vasilievbreen', '', 'île',
     "une île formée entre 1990 et 2017, une autre érodée, une troisième presque séparée", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser ; comparer aux îles du registre norvégien (NPI)", V],
    ['Pelto2017-Samarinbreen', '', '', 'Svalbard, Samarinbreen (Hornsund)', '', 'île',
     "île formée pendant le recul de 2,1 km (1990-2014)", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser ; comparer aux îles du registre norvégien (NPI)", V],
    ['Pelto2017-KongOscar', '', '', 'Groenland, ouest (Kong Oscar Gletscher)', '', 'île',
     "île A formée, îles B et C sur le point de se former (2017)", 'M. Pelto, blog, 20 octobre 2017', 'non contrôlé',
     "localiser ; comparer aux îles Z25 et Z26 (Ziaja et Ostafin 2019)", V],
    ['Pelto2017-Coronation', '', '', 'Canada (Nunavut), île de Baffin, fjord Coronation', '', 'île',
     "île deltaïque nouvelle au front du glacier Coronation en 2016 (deux îlots de 1989 disparus en 2002)", 'M. Pelto, blog, 9 janvier 2017',
     'non contrôlé', "localiser sur Sentinel-2 2016-2025 ; vérifier sa persistance", V],
    ['NF-agrégat', '', '', 'Arctique russe (Nouvelle-Zemble, Terre François-Joseph)', '', 'îles',
     "environ 40 îles, caps et détroits annoncés par le service hydrographique de la Flotte du Nord (2014-2019), coordonnées non publiées",
     'presse russe (The Barents Observer, 2020)', 'non contrôlé', "obtenir les coordonnées (Flotte du Nord, Rosreestr) ; seules celles nommées par décret sont au catalogue", V],
    ['Bismarck-2026', '', '', 'Papouasie-Nouvelle-Guinée, mer de Bismarck', '', 'île possible',
     "éruption sous-marine depuis le 8 mai 2026 ; aucune île confirmée en juillet 2026", 'NASA Earth Observatory, 2026', 'non contrôlé',
     "surveiller les images Sentinel-2", V],
]
with open(CAND, 'a', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    for c in C:
        assert len(c) == 11
        w.writerow(c)
print(f'catalogue : {len(rows)} lignes ({len(NEW)} ajoutées) ; pistes ajoutées : {len(C)}')
