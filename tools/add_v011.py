#!/usr/bin/env python3
"""Ajouts au catalogue de la version 0.11.1 (5 décembre 2026).

1. Îles trouvées par le criblage libre v0.10 hors du Groenland (lecture datée du 25 novembre 2026) :
   deux îlots sans mention antérieure trouvée (premières descriptions, à confirmer) et trois îles nouvelles
   déjà signalées hors de la littérature révisée (Flotte du Nord, blog de M. Pelto).
2. Île Boatin, retrouvée par la chaîne v0.11 hors de la liste de référence.
3. Îles nouvelles des gazetiers (SCAR, Institut polaire norvégien) utilisées comme référence du test v0.11 :
   celles dont l'émergence et sa date sont écrites par l'autorité de nommage. Les autres vont dans
   data/candidates_to_verify.csv.

Usage : python tools/add_v011.py   (refuse d'ajouter une seconde fois)
"""
import csv, os, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'data', 'catalogue.csv')
REG = os.path.join(ROOT, 'data', 'id_registry.txt')
CAND = os.path.join(ROOT, 'data', 'candidates_to_verify.csv')
V = '0.11'


def scar_url(name):
    flt = quote("place_name_mapping='%s'" % name, safe='')
    return ('https://placenames.aq/geoserver/SCAR/ows?service=WFS&version=1.0.0&request=GetFeature'
            '&typeName=SCAR:composite_gazetteer&outputFormat=application/json&CQL_FILTER=' + flt)


def npi_url(uid):
    return 'https://next.api.npolar.no/placename/' + uid


TEST = 'NewLand v0.11.0 (test de rappel pré-enregistré, 1er-5 décembre 2026)'
PRIOR_D1077B = ("2026-11-25 : OpenStreetMap API 0.6 (aucun contour à 220 m) ; annonces russes de 2015-2019 (recherche "
                "partielle, sans coordonnées publiées) ; nouvelles côtes 2000-2020 de Kavan et Szczypińska (segment de "
                "2,17 km à 90 m, sans identification d'île) ; aucune mention trouvée")
PRIOR_D599 = ("2026-11-25 : OpenStreetMap API 0.6 (aucun contour à 170 m) ; littérature sur le glissement du bras Barry "
              "et le recul des glaciers Barry, Coxe et Cascade (sans mention d'îlots) ; nouvelles côtes 2000-2020 de "
              "Kavan et Szczypińska ; cartes marines de la NOAA non consultées ; aucune mention trouvée")

# (persistent_id, champs) ; les champs absents sont vides
NEW = [
    # --- 1. criblage libre v0.10 hors du Groenland -------------------------------------------------------------
    dict(source_id='D1077B', name='', region="Nouvelle-Zemble (Russie), île Severny, fjord de la côte de la mer de Barents, 1 km au sud-est de l'île Kouznetsova",
         lat='75.5689', lon='58.3001', coord_precision='exact', coord_uncertainty_km='0.1', genesis='G1', entity_type='island',
         year_min='2013', year_max='2021', status='present', status_note='présente (2025)', last_seen_year='2025', area_km2='0.15',
         evidence_level='A',
         image_check="Landsat et Sentinel-2 (1990-07-17 TM ; 2011-07-11 TM ; 2017-08-10 OLI ; 2018-07-08 S2 ; 2023-07-22 S2 ; 2025-07-01 S2) : glace crevassée du glacier en 1990, île courbe entourée d'eau en 2023 et 2025 (lecture IA, première lectrice ; second lecteur à faire)",
         existence='first_described_here', novelty='first_scientific_report',
         contribution_this_work="première description et datation de la séparation (lecture visuelle datée), à confirmer",
         detected_by='NewLand v0.10.0 (criblage libre hors du Groenland, fenêtre wz_1077) puis vérification visuelle datée',
         osm_status='aucun contour à 220 m (25 novembre 2026)',
         remarks="Seconde île révélée par le même recul que l'île Kouznetsova ; dates de séparation données par la méthode. À confirmer : relecture par un second lecteur et recherche d'antériorité complète, car la Flotte du Nord a annoncé une quarantaine d'îles nouvelles dans l'Arctique russe, dont neuf sur la côte ouest de l'île Severny en 2015, sans coordonnées publiées.",
         prior_mentions_checked=PRIOR_D1077B),
    dict(source_id='D599', name='', region="États-Unis (Alaska), détroit du Prince-William, fond du bras Barry",
         lat='61.1198', lon='-148.1574', coord_precision='exact', coord_uncertainty_km='0.1', genesis='G1', entity_type='island',
         year_min='2003', year_max='2017', status='present', status_note='présente (2025)', last_seen_year='2025', area_km2='0.07',
         evidence_level='A',
         image_check="Landsat et Sentinel-2 (1989-08-13 TM ; 2002-08-01 ETM+ ; 2023-09-26 S2 ; 2025-07-27, 08-03 et 09-17 S2) : sous la glace en 1989 et 2002, deux îlots rocheux végétalisés entourés d'eau en 2023 et 2025 (lecture IA, première lectrice ; second lecteur à faire)",
         existence='first_described_here', novelty='first_scientific_report',
         contribution_this_work="première description et datation de la séparation (lecture visuelle datée), à confirmer",
         detected_by='NewLand v0.10.0 (criblage libre hors du Groenland, fenêtre wz_599) puis vérification visuelle datée',
         osm_status='aucun contour à 170 m (25 novembre 2026)',
         remarks="Deux îlots révélés par le recul d'un glacier de marée : le grand (environ 350 × 150 m, 0,07 km²) est retenu ici ; le petit (environ 150 × 80 m, 0,03 km²) est sous l'unité minimale. Dates de séparation données par la méthode. À confirmer : second lecteur, cartes marines de la NOAA ; secteur très étudié pour le glissement du bras Barry.",
         prior_mentions_checked=PRIOR_D599),
    dict(source_id='D1077A', name='Île Kouznetsova (остров Кузнецова)', region="Nouvelle-Zemble (Russie), île Severny, fjord de la côte de la mer de Barents",
         lat='75.5753', lon='58.2770', coord_precision='exact', coord_uncertainty_km='0.1', genesis='G1', entity_type='island',
         year_min='2011', year_max='2017', status='present', status_note='présente (2025)', last_seen_year='2025', area_km2='0.40',
         evidence_level='A',
         image_check="Landsat et Sentinel-2 (1990-07-24 TM ; 1994-09-18 TM ; 2011-07-11 TM ; 2017-08-10 OLI ; 2018-07-08 S2 ; 2023-07-22 S2 ; 2025-07-01 S2) : front du glacier en 1990, butte au contact de la glace en 2011, île d'environ 900 × 500 m avec un petit lac, entourée d'eau, de 2017 à 2025 (lecture IA)",
         source="Flotte du Nord (service hydrographique, expéditions 2014-2015) ; nom approuvé par le gouvernement russe en octobre 2020 ; OpenStreetMap, chemin 720165650 (contour fermé depuis le 30 août 2019, nommé le 4 octobre 2021)",
         url='https://www.openstreetmap.org/way/720165650', existence='published', novelty='known',
         contribution_this_work="datation de la séparation et aire sur images (lecture visuelle datée)",
         detected_by='NewLand v0.10.0 (criblage libre hors du Groenland, fenêtre wz_1077) puis vérification visuelle datée',
         osm_status='île fermée dans OSM (chemin 720165650)',
         remarks="Île révélée par le recul d'un glacier vêlant ; découverte annoncée par la Flotte du Nord, sans publication scientifique trouvée."),
    dict(source_id='D1062', name='Îles de la baie de Vize (бухта Визе)', region="Nouvelle-Zemble (Russie), île Severny, baie de Vize (côte de la mer de Kara), front du glacier Vylka (Nansen)",
         lat='76.2544', lon='63.4078', coord_precision='exact', coord_uncertainty_km='0.2', genesis='G1', entity_type='island',
         year_min='2012', year_max='2016', status='present', status_note='présente (2025)', last_seen_year='2025', area_km2='0.19',
         evidence_level='A',
         image_check="Landsat et Sentinel-2 (1985-07-30 TM ; 2006-07-04 TM ; 2012-09-16 ETM+ ; 2023-07-03 et 07-25 S2 ; 2024-07-28 et 07-29 S2 ; 2025-07-06 S2) : sous la glace de 1985 à 2012, île allongée d'environ 1,2 × 0,3 km entourée d'eau et d'icebergs de 2023 à 2025 (lecture IA)",
         source="Ministère russe de la Défense et Flotte du Nord, annonce du 27 août 2019 (cinq îles de 900 à 54 500 m², repérées en 2016 sur images satellitaires), relayée par The Moscow Times le 28 août 2019",
         url='https://www.themoscowtimes.com/2019/08/28/russia-discovers-5-arctic-islands-as-glaciers-melt-a67051',
         existence='published', novelty='known',
         contribution_this_work="datation sur images et aire actuelle (lecture visuelle datée)",
         detected_by='NewLand v0.10.0 (criblage libre hors du Groenland, fenêtre wz_1062) puis vérification visuelle datée',
         osm_status='aucun contour (25 novembre 2026)',
         remarks="Correspondance très probable avec le groupe de cinq îles annoncé en 2019 ; l'île lue ici mesure environ 0,19 km² en 2023-2025 (îlots réunis ou dégagés depuis). Séparation entre la dernière image sous la glace (2012) et le repérage de 2016."),
    dict(source_id='D705', name='', region="Canada (Nunavut), île Devon, cap Caledon (détroit de Lady Ann)",
         lat='75.6494', lon='-80.4592', coord_precision='exact', coord_uncertainty_km='0.1', genesis='G1', entity_type='island',
         year_min='2009', year_max='2017', status='present', status_note='présente (2025)', last_seen_year='2025', area_km2='0.10',
         evidence_level='A',
         image_check="Landsat et Sentinel-2 (1989-08-21 TM ; 1997-09-26 TM ; 2003-09-18 TM ; 2009-09-12 ETM+ ; 2023-07-20 S2 ; 2025-07-19 S2) : au contact du front de 1989 à 2009, île rocheuse entourée d'eau et d'icebergs en 2023 et 2025 (lecture IA)",
         source="M. Pelto, « Three New Islands Released from Devon Ice Cap, Canada », blog From a Glacier's Perspective (AGU), 4 septembre 2018",
         url='https://blogs.agu.org/fromaglaciersperspective/?p=25069', existence='published', novelty='known',
         contribution_this_work="datation sur images, confirmation de la séparation complète ; aire à préciser",
         detected_by='NewLand v0.10.0 (criblage libre hors du Groenland, fenêtre wz_705) puis vérification visuelle datée',
         osm_status="côte présente (import CanVec 10.0, 2025)",
         remarks="Très probablement l'une des trois îles du cap Caledon décrites en 2018 (littérature grise : séparées du glacier entre 2002 et 2017). Aire de la méthode (0,097 km²) à vérifier."),
    # --- 2. île Boatin -------------------------------------------------------------------------------------------
    dict(source_id='SCAR-Boatin', name='Boatin Island', region="Antarctique, îles Shetland du Sud, côte nord-ouest de l'île Robert",
         lat='-62.3424', lon='-59.6486', coord_precision='source_centroid', genesis='G1', entity_type='attached_land',
         year_min='2000', year_max='2009', status='present', status_note="présente (gazetier, 2013)", area_km2='',
         evidence_level='C', image_check='non vérifié',
         source="Gazetier composite de l'Antarctique du SCAR, entrée bulgare (2013)", url=scar_url('Boatin Island'),
         existence='published', novelty='known', contribution_this_work='aucun (reprise de la source, non vérifiée)',
         detected_by=TEST + ' : objet à vérifier (référence mélangée), hors de la liste de référence',
         osm_status='non contrôlée',
         remarks="Le gazetier la décrit comme formée par le retrait de la calotte de l'île Robert pendant la première décennie du XXIe siècle, et reliée à l'île Robert par un tombolo morainique de 250 m : terre rattachée au sens de ce catalogue."),
]

# --- 3. îles des gazetiers (référence du test v0.11) ----------------------------------------------------------
SCAR = [  # nom, lat, lon, année min, année max, aire, détection v0.11, remarque
    ('Digitise Island', '-69.7641', '-68.4105', '2024', '2024', '', TEST + ' : manquée à l\'étage 1 (aucun objet)', "Séparation datée de 2024 par le gazetier."),
    ('Todorova Island', '-66.4036', '-67.265', '2011', '2012', '', TEST + ' : manquée à l\'étage 1 (aucun objet à moins de 2,5 km)', "Séparation datée de 2011-2012 par le gazetier."),
    ('Belogushev Island', '-65.7672', '-66.1494', '2005', '2010', '0.68', TEST + ' : manquée à l\'étage 1 (calcul à 30 m hors mémoire, aucun objet au repli à 60 m)', "Séparation datée de 2005-2010 ; aire publiée 0,68 km²."),
    ('Bona Mansio Island', '-66.2517', '-67.1069', '1995', '2005', '', 'hors du test v0.11 (cellule de développement de la phase 1 du Sud) ; manquée par la lecture aveugle de la phase 1', "Séparation datée de 1995-2005 par le gazetier."),
    ('Biruni Island', '-61.109', '-54.9844', '1995', '2005', '', 'hors du test v0.11 (cellule de développement de la phase 1 du Sud) ; manquée par la lecture aveugle de la phase 1', "Séparation datée de 1995-2005 par le gazetier."),
    ('Alabak Island', '-65.9903', '-64.7306', '1990', '1999', '', TEST + ' : retrouvée (à vérifier, motif « incohérente »)', "Séparation datée de 1990-1999 par le gazetier."),
    ('Simeonov Island', '-60.6881', '-45.3131', '2000', '2009', '0.20', TEST + ' : manquée à l\'étage 1 (classée pont de roche)', "Séparation datée de 2000-2009 ; aire publiée 0,20 km²."),
    ('Tirizis Island', '-62.3889', '-59.3542', '2005', '2010', '', TEST + ' : manquée à l\'étage 1 (repli à 60 m, aucun objet à moins de 6,4 km)', "Séparation datée de 2005-2010 par le gazetier."),
    ('Tatul Island', '-62.3342', '-59.5394', '1990', '2010', '', TEST + ' : manquée à l\'étage 2 (aire mesurée 0,047 km², sous l\'unité minimale)', "Séparation datée de 1990-2010 par le gazetier ; aire proche de l'unité minimale de 0,05 km²."),
]
SCAR_GAZ = {'Digitise Island': ('USA', ''), 'Dead Seal Island': ('USA', '')}
DEAD_SEAL = ('Dead Seal Island', '-64.7814', '-63.9686', '2010', '2019', '', 'hors du test v0.11 (cellule de développement de la phase 1 du Sud) ; manquée par la lecture aveugle de la phase 1', "Séparation datée de 2010-2019 (gazetier et Antarctic Sun).")
SCAR.append(DEAD_SEAL)

NPI = [  # nom, lat, lon, uuid, année min, année max, détection, remarque (paraphrase de la description officielle)
    ('Kvitøyholmane', '80.2173', '31.9003', 'c97fcbd3-2de9-4ccf-2e49-0c643c17e865', '', '2021', TEST + ' : manquée à l\'étage 1 (aucun objet)', "Groupe d'îlots et d'écueils de la côte ouest de Kvitøya, devenus visibles par le recul du glacier (nom de 2021)."),
    ('Austskjera', '80.188', '33.4843', 'aab1916b-6659-5743-9e5d-df7708483c41', '', '2013', TEST + ' : manquée à l\'étage 1 (aucun objet)', "Groupe d'îlots et d'écueils à l'est de Kvitøya, émergés avec la réduction de la calotte (nom de 2013)."),
    ('Isisøyane', '79.7005', '26.6582', '6b1b2b3f-a596-5511-8e0b-9d6f1587174c', '', '2009', TEST + ' : retrouvée (à vérifier, chenal plus étroit que la résolution de Landsat)', "Groupe de petites îles à l'est de l'Austfonna : ancienne pointe que le recul de la calotte a révélée comme îles (nom de 2009)."),
    ('Boreholmane', '78.4003', '14.15516', '9c043bf3-f1e8-5228-9186-1fc081fdc9b9', '', '2011', TEST + ' : retrouvée (nouvelle, révélée 1984-1995)', "Groupe d'îlots apparus avec la diminution du glacier Borebreen (nom de 2011)."),
    ('Mayerholmen', '79.2657', '12.1569', 'eca361f9-4e43-4c75-8b01-37dffea3e28f', '2000', '2005', 'hors du test v0.11 (à 19,6 km d\'une donnée de développement)', "Îlot de Mayerbukta devenu visible au début des années 2000 avec le recul du glacier Mayerbreen (nom de 2018)."),
]

CANDS = [  # candidate_id, lat, lon, région, aire, type, preuves, mentions, OSM, suite
    ('SZ1036', '81.203', '95.335', 'Severnaïa Zemlia (Russie)', '0.052 à 0.662 (6 objets)', 'îlots révélés',
     "criblage libre v0.10 (fenêtre wz_1036) : isolement par l'eau non établi en 2022-2025 (glace de baie persistante)", 'non recherchée', 'non contrôlé',
     "relire sur des scènes de fin de saison sans glace de baie"),
    ('AUSTF35', '79.7945', '26.9979', "Svalbard, est de l'Austfonna (près de Nykomlingane)", '0.077 (niveau B)', 'terre révélée, île possible',
     "test v0.11 (objet 35_m12_L1_1) : sous la glace en 1984-1990 ; en 2022-2025 terre rocheuse au front de l'Austfonna, contact probable avec la glace, îlot voisin à l'est apparemment séparé (lecture IA)",
     "Nykomlingane (« les nouveaux venus », nom de 2021) à 2,9 km", 'non contrôlé', "second lecteur sur Sentinel-2 à 10 m ; étendue du groupe Nykomlingane"),
    ('NPI-Nykomlingane', '79.77234', '26.9234', 'Svalbard, est de l\'Austfonna', '', 'groupe d\'îles probablement nouvelles',
     'nom de 2021 (« les nouveaux venus ») sans description officielle ; manqué par le test v0.11 (étage 2, candidate écartée rattachée)', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater l\'émergence sur images'),
    ('NPI-Nyskjeret', '78.70602', '20.50797', 'Svalbard, front du Sonklarbreen', '', 'îlot de front glaciaire', 'nom de 2006 sans mention d\'émergence', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater sur images'),
    ('NPI-Tynnholmen', '79.0112', '12.2153', 'Svalbard, devant le Blomstrandbreen', '', 'îlot de front glaciaire', 'nom de 2023 sans mention d\'émergence', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater sur images'),
    ('NPI-Tjukkholmen', '79.01203', '12.19984', 'Svalbard, devant le Blomstrandbreen', '', 'îlot de front glaciaire', 'nom de 2007 sans mention d\'émergence', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater sur images'),
    ('NPI-Bautaholmen', '76.96704', '16.3581', 'Svalbard, Hornsund, devant le Chomjakovbreen', '', 'îlot de front glaciaire', 'nom de 2010 sans mention d\'émergence', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater sur images'),
    ('NPI-Sjettebreholmane', '79.4526', '10.9352', 'Svalbard, à l\'ouest du Sjettebreen', '', 'groupe d\'îlots de front glaciaire', 'nom de 2019 sans mention d\'émergence', 'registre de l\'Institut polaire norvégien', 'non contrôlé', 'dater sur images'),
    ('NPI-Austfonna2026', '', '', 'Svalbard, Harald V Land, côte sud-est de l\'Austfonna', 'environ 0,02 (taille du parc Frogner)', 'île née en 2025',
     "annoncée le 4 septembre 2026 (Institut polaire norvégien, NTB) : sortie du front à la fin de l'automne 2025 d'après le radar, à environ 400 m du front", 'communiqué', 'non contrôlé', "localiser et vérifier sur Sentinel-1 et Sentinel-2 (mise à jour 2026)"),
    ('SCAR-Komuniga', '-65.7242', '-64.3936', 'Antarctique, côte de Graham', '', 'île', 'gazetier du SCAR sans date de séparation ; retrouvée par le test v0.11 (à vérifier, sans roche)', 'gazetier du SCAR', 'non contrôlé', 'dater la séparation sur images'),
    ('SCAR-Baurene', '-65.7106', '-64.4167', 'Antarctique, côte de Graham', '', 'île', 'gazetier du SCAR sans date de séparation ; jugée préexistante par la méthode v0.11', 'gazetier du SCAR', 'non contrôlé', 'dater la séparation sur images'),
    ('SCAR-MootPoint', '-65.2', '-64.1', 'Antarctique, côte de Graham', '', 'île', 'gazetier du SCAR sans date de séparation ; coordonnées à une décimale', 'gazetier du SCAR', 'non contrôlé', 'localiser et dater sur images'),
    ('SCAR-Stonington', '-68.1833', '-67.0', 'Antarctique, baie Marguerite', '', 'île', 'gazetier du SCAR sans date de séparation', 'gazetier du SCAR', 'non contrôlé', 'dater la disparition de la liaison glaciaire'),
    ('SCAR-Loewe', '-67.2153', '-67.8222', 'Antarctique, chenal Barlas (île Adélaïde)', '', 'île', "gazetier du SCAR : isthme en 1960, séparée de l'île Adélaïde par un chenal de 1 km aujourd'hui (date inconnue) ; non vue par le test v0.11", 'gazetier du SCAR', 'non contrôlé', 'dater la séparation (1960-2017) sur images'),
]


def check_against_reference():
    """Coordonnées, dates et identifiants recopiés : on les recompare aux listes de référence figées du test."""
    ref = {r['nom']: r for r in csv.DictReader(open(os.path.join(ROOT, 'validation', 'v011', 'reference_rappel_v011.csv'), encoding='utf-8'))}
    for name, lat, lon, y0, y1, area, _, _ in SCAR:
        r = ref[name]
        assert (r['lat'], r['lon']) == (lat, lon), name
        sep = r['separation_publiee']
        assert sep == (y0 if y0 == y1 else y0 + '-' + y1), (name, sep)
        assert r['aire_km2_publiee'] == area, name
    sv = {r['nom']: r for r in csv.DictReader(open(os.path.join(ROOT, 'validation', 'v011', 'reference_rappel_v011_svalbard.csv'), encoding='utf-8'))}
    for i, (name, lat, lon, uid, y0, y1, det, rem) in enumerate(NPI):
        r = sv[name]
        assert (r['lat'], r['lon']) == (lat, lon), name
        NPI[i] = (name, lat, lon, r['id_source'], y0, y1, det, rem)   # identifiant pris dans la liste figée
        assert r['annee_nom'] == y1 or name == 'Mayerholmen', name


def main():
    check_against_reference()
    rows = list(csv.DictReader(open(CAT, encoding='utf-8', newline='')))
    cols = list(rows[0].keys())
    if any(r['source_id'] in ('D1077B', 'D599') for r in rows):
        sys.exit('déjà ajouté')
    n = max(int(r['persistent_id'][3:]) for r in rows)
    added = []

    def push(rec):
        nonlocal n
        n += 1
        base = {c: '' for c in cols}
        base.update(rec)
        base.update(persistent_id='TN-%04d' % n, since_1972='true', added_in=V, changed_in=V)
        base.setdefault('osm_status', 'non contrôlée')
        rows.append(base)
        added.append(base['persistent_id'])

    for rec in NEW:
        push(rec)
    for name, lat, lon, y0, y1, area, det, rem in SCAR:
        country = SCAR_GAZ.get(name, ('Bulgarie', ''))[0]
        push(dict(source_id='SCAR-' + name.split()[0], name=name, region='Antarctique', lat=lat, lon=lon,
                  coord_precision='source_centroid', genesis='G1', entity_type='island', year_min=y0, year_max=y1,
                  status='present', status_note="présente (gazetier)", area_km2=area, evidence_level='C', image_check='non vérifié',
                  source="Gazetier composite de l'Antarctique du SCAR, entrée %s" % country, url=scar_url(name),
                  existence='published', novelty='known', contribution_this_work='aucun (reprise de la source, non vérifiée)',
                  detected_by=det, osm_status='non contrôlée', remarks=rem))
    for name, lat, lon, uid, y0, y1, det, rem in NPI:
        push(dict(source_id='NPI-' + uid[:8], name=name, region='Svalbard (Norvège)', lat=lat, lon=lon,
                  coord_precision='source_centroid', genesis='G1', entity_type='island', year_min=y0, year_max=y1,
                  status='present', status_note='présente (registre)', evidence_level='C', image_check='non vérifié',
                  source="Registre des noms de lieux de l'Institut polaire norvégien (stadnavn)", url=npi_url(uid),
                  existence='published', novelty='known', contribution_this_work='aucun (reprise de la source, non vérifiée)',
                  detected_by=det, osm_status='non contrôlée', remarks=rem))

    with open(CAT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with open(REG, 'a', encoding='utf-8') as fh:
        fh.write('\n'.join(added) + '\n')

    # ajout en fin de fichier, sans réécrire les lignes existantes
    ccols = next(csv.reader(open(CAND, encoding='utf-8', newline='')))
    with open(CAND, 'a', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        for c in CANDS:
            row = list(c) + [V]
            assert len(row) == len(ccols)
            w.writerow(row)
    print('ajoutés au catalogue :', len(added), added[0], '->', added[-1], '; candidates :', len(CANDS))


if __name__ == '__main__':
    main()
