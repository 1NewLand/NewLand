# Îles signalées pour la première fois par NewLand (v0.5 à v0.7)

> **Rectificatif (version 0.12.0, 6 décembre 2026).** Ce journal est conservé tel qu'il a été produit pour la version 0.7. Depuis : TN-0110 est retirée (rattachée à la rive sur Sentinel-2), les coordonnées de TN-0089 sont corrigées (74,72625 ; −56,53683) et la séparation de TN-0112 est datée 2002-2013 au lieu de 1992-2000. Le « glacier Sermersuaq » des champs de région de TN-0112 et TN-0118 était le nom groenlandais de l'inlandsis dans OpenStreetMap, pas celui d'un glacier : ces champs disent maintenant Hayes Gletscher et De Dødes Fjord. Les valeurs à jour sont dans `data/catalogue.csv` et `data/first_reports_v0.12.0.csv` ; les contrôles sont décrits dans `validation/v012/VERIFICATIONS_2026-12-06.md`.

Fichier produit par `tools/first_reports.py` à partir de `data/catalogue.csv`, `data/v07/islands_v07.geojson` et `validation/v07/prior_mentions_v07.json`. Les contours sont dans `data/v07/first_reports_v07.geojson`.

**Ce que « premier signalement » veut dire ici.** La terre peut figurer sur une carte (OpenStreetMap, trait de côte PGS) ou dans un jeu de données (les nouvelles côtes 2000-2020 de Kavan et al. 2025), mais aucune source trouvée ne décrit son émergence ni ne la date (`novelty = first_scientific_report`). La recherche d'antériorité a porté sur les listes publiées d'îles nouvelles (Ziaja et Ostafin 2019 ; Ziaja et Haska 2023 ; Kavan et al. 2025), le jeu de nouvelles côtes de Kavan et al., l'historique d'OpenStreetMap, le blog « From a Glacier's Perspective » de M. Pelto (liste de 2017 et billets par glacier), une recherche Consensus (29 articles) et une recherche web par nom de glacier. Une absence de résultat ne prouve pas l'absence de mention : chaque fiche dit ce qui a été cherché.

**Ce que la lecture vaut.** Chaque île a été vérifiée sur des séries datées Landsat et Sentinel-2 par un seul lecteur, qui a aussi conçu la méthode (lecture non aveugle). Une seconde lecture indépendante reste à faire avant tout usage comme référence.

## Synthèse : 18 premiers signalements et 2 îles reclassées

| Id | Lieu | Glacier | Lat. | Lon. | Surface (km²) | Genèse | Séparation | Vue en | OSM depuis | Côte de Kavan (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| TN-0089 | Îlot du front de Hayes Gletscher (branche médiane), baie de Melville | Hayes Gletscher | 74.7262 | -56.54 | 0,080 | G1 | 2012-2014 | 2024 | 29 novembre 2020 | 76 |
| TN-0107 | Île de 3,6 km² devant le front sud de l'Upernavik Isstrøm | Upernavik Isstrøm (front sud) | 72.79364 | -54.49521 | 3,60 | G1 | 1997-2003 | 2024 | 12 décembre 2008 (PGS) | 4407 |
| TN-0108 | Île de 2,8 km² devant le front sud de l'Upernavik Isstrøm | Upernavik Isstrøm (front sud) | 72.77543 | -54.45247 | 2,80 | G1 | 1988-1997 | 2024 | 12 décembre 2008 (PGS) | 2558 |
| TN-0109 | Îlot de 0,05 km² devant le front sud de l'Upernavik Isstrøm | Upernavik Isstrøm (front sud) | 72.79053 | -54.42478 | 0,050 | G1 | 1997-2000 | 2024 | 29 novembre 2020 | 2099 |
| TN-0110 | Îlot de 0,27 km² au sud du front de l'Upernavik Isstrøm | Upernavik Isstrøm (front sud) | 72.77368 | -54.35927 | 0,270 | G1 | 2009-2013 | 2024 | non séparée | 222 |
| TN-0111 | Îlot du sud-est, archipel Søren Norby | glacier local RGI60-05.07490 | 64.4646 | -40.4462 | 0,092 | G1 | 2004-2017 | 2024 | 20 septembre 2021 | 88 |
| TN-0112 | Îlot de Hayes Gletscher, baie de Melville | Hayes Gletscher | 74.8170 | -56.6346 | 0,085 | G1 | 1992-2000 | 2024 | 29 novembre 2020 | 986 |
| TN-0113 | Île de 3,4 km² au nord-ouest de la baie Kangerlussuaq (région d'Upernavik) | Kakivfaat Sermiat | 73.51936 | -55.49978 | 3,44 | G1 | 1996-2004 | 2025 | 29 novembre 2020 (PGS) | 1561 |
| TN-0114 | Rocher allongé de Nordre Parallelgletsjer, côte est | Nordre Parallelgletsjer (RGI60-05.12344) | 67.81595 | -32.55718 | 0,102 | G1 | 2000-2016 | 2023 | 22 janvier 2026 | 199 |
| TN-0116 | Îlot de la baie d'Isortoq, sud-est | glacier d'Anorituup Kangerlua | 61.43998 | -42.5777 | 0,092 | G1 | 2001-2015 | 2023 | 20 juillet 2019 | 84 |
| TN-0117 | Second îlot de la baie d'Isortoq, sud-est | glacier d'Anorituup Kangerlua | 61.44577 | -42.57693 | 0,102 | G1 | 1999-2019 | 2023 | 20 juillet 2019 | 102 |
| TN-0118 | Îlot de De Dødes Fjord, nord-ouest (près de Kap York) | glacier sans nom (NW_NONAME3) | 76.21687 | -66.62591 | 0,142 | G1 | 2013-2019 | 2023 | 12 mai 2023 | 187 |
| TN-0120 | Îlot de la baie Qalerallit Imaa, sud | Qalerallit Sermia | 61.03353 | -46.74884 | 0,084 | G1 | 2014-2019 | 2023 | 5 mai 2021 | 70 |
| TN-0121 | Îlot du secteur des fronts de Zachariae Isstrøm et 79N, nord-est | Zachariae Isstrøm | 79.10425 | -19.19331 | 0,185 | G1 (G5 ?) | 2000-2019 | 2023 | 23 décembre 2018 | 463 |
| TN-0122 | Îlot voisin (580 m) sur la même crête, secteur de Zachariae Isstrøm | Zachariae Isstrøm | 79.10944 | -19.20182 | 0,173 | G1 (G5 ?) | 2014-2019 | 2025 | 23 décembre 2018 | 21 |
| TN-0123 | Îlot des îles Achton Friis, Zachariae Isstrøm | Zachariae Isstrøm | 78.98980 | -19.19291 | 0,051 | G1 | 2014-2019 | 2025 | 11 mars 2023 | 52 |
| TN-0124 | Île de 7,7 km² libérée de la plate-forme de Zachariae Isstrøm | Zachariae Isstrøm | 78.73225 | -20.78143 | 7,75 | G1 (G5 ?) | 2014-2020 | 2025 | 23 décembre 2018 | 5681 |
| TN-0125 | Île de De Dødes Fjord, nord-ouest | glacier sans nom (NW_NONAME3) | 76.25026 | -66.81950 | 0,205 | G1 | 2013-2020 | 2025 | 12 mai 2023 | 203 |
| TN-0115 (reclassée) | Île de Rink Gletscher, baie de Melville | Rink Gletscher | 76.2038 | -60.99963 | 0,169 | G1 | 1985-2001 | 2023 | 23 décembre 2008 (PGS) | 196 |
| TN-0119 (reclassée) | Îlot du détroit Ikerasassuaq (Prins Christian Sund), sud | Sermeq Kujalleq (RGI60-05.04361) | 60.11927 | -43.36587 | 0,129 | G1 | 2014-2019 | 2024 | 16 mars 2023 | 73 |

Surface totale des 18 premiers signalements : 19,30 km², dont 7,75 km² pour TN-0124. Toutes sont au Groenland et toutes viennent du recul d'un glacier qui se jette dans la mer (G1) ; pour TN-0121, TN-0122 et TN-0124 la glace d'origine a pu être flottante (G5).

## Fiches

### TN-0089 — Îlot du front de Hayes Gletscher (branche médiane), baie de Melville

- **Position** : 74.7262° N, 56.54° O (Groenland, ouest) ; glacier : Hayes Gletscher (nom du jeu de Kavan et al. : HAYES_GLETSCHER_M_SS).
- **Surface** : 0,080 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : rocher sorti de sous le front du glacier.
- **Séparation** : entre 2012 et 2014 (lecture visuelle) ; présente en 2024.
- **Images** : Sous le front du glacier le 28 août 2012 (Landsat 7) ; langue de glace résiduelle le 8 septembre 2013 ; îlot entouré d'eau le 3 août 2014 (Landsat 8). Îlot rocheux de 0,08 à 0,09 km², à environ 140 m de la côte, avec un reste de glace, le 8 août 2016, le 28 août 2020 et le 4 août 2024 (Sentinel-2).
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 contact · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — île fermée dans OSM ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 76 m.
- **Mentions antérieures** : 2026-11-09 : listes d'îles nouvelles (Ziaja & Ostafin 2019 ; Ziaja & Haska 2023 ; Kavan et al. 2025, tableau S2), jeu de nouvelles côtes 2000-2020 de Kavan & Szczypińska (Zenodo 10.5281/zenodo.14538245), recherche web et Consensus (dont le blog « From a Glacier's Perspective » de M. Pelto), OpenStreetMap (API 0.6, historique des chemins) : contour sans nom dans OSM depuis le 29 novembre 2020 ; nouvelle côte tracée à 86 m dans le jeu de Kavan & Szczypińska (glacier HAYES_GLETSCHER_M_SS, 29 août 2020), mais îlot absent des listes d'îles (sous leur seuil de 0,5 km²).
- **Apport de ce travail** : première description et première datation (séparation entre le 28 août 2012 et le 3 août 2014)
- **Incertitudes** : Datation serrée (deux ans). Sous le seuil de 0,5 km² des listes publiées.

### TN-0107 — Île de 3,6 km² devant le front sud de l'Upernavik Isstrøm

- **Position** : 72.79364° N, 54.49521° O (Groenland, ouest) ; glacier : Upernavik Isstrøm (front sud) (nom du jeu de Kavan et al. : UPERNAVIK_ISSTROM_SS).
- **Surface** : 3,60 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : terre rattachée par la glace du glacier, isolée par son recul.
- **Séparation** : entre 1997 et 2003 (lecture visuelle) ; présente en 2024.
- **Images** : Rattachée par la glace du glacier sud (glace à moraines médianes) le 8 septembre 1985, le 31 août 1988, le 6 août 1991, le 22 septembre 1994 et le 8 août 1997 ; séparée, avec un reste de glace morte sur son flanc est, le 8 août 2000 ; entourée d'eau le 24 août 2003 et sur toutes les scènes suivantes (2006 à 2024).
- **Vue par la méthode v0.7** : statut `contact_glace`, historique par époque R84 contact · R91 join · R96 contact · L03 iso · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1996-2007.
- **Cartes et données** : OpenStreetMap — île fermée sans nom dans OSM (géométrie du Prototype Global Shoreline importée le 12 décembre 2008, chemins 28946889 et 1033696689, 4,0 km²) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 4407 m.
- **Mentions antérieures** : 2026-11-09 : listes d'îles nouvelles (Ziaja & Ostafin 2019 ; Ziaja & Haska 2023 ; Kavan et al. 2025, tableau S2), jeu de nouvelles côtes 2000-2020 de Kavan & Szczypińska (Zenodo 10.5281/zenodo.14538245), recherche web et Consensus (dont le blog « From a Glacier's Perspective » de M. Pelto), OpenStreetMap (API 0.6, historique des chemins) : contour fermé sans nom dans OSM depuis 2008 ; aucune nouvelle côte de Kavan & Szczypińska à moins de 4,4 km (séparation antérieure à 2000).
- **Apport de ce travail** : première description et première datation de la séparation (probablement vers 2000)
- **Incertitudes** : La glace morte de 2000 laisse la séparation entre 1997 et 2003. Déjà dessinée comme île dans le trait de côte PGS (imagerie des environs de 2000), sans mention de son origine.

### TN-0108 — Île de 2,8 km² devant le front sud de l'Upernavik Isstrøm

- **Position** : 72.77543° N, 54.45247° O (Groenland, ouest) ; glacier : Upernavik Isstrøm (front sud) (nom du jeu de Kavan et al. : UPERNAVIK_ISSTROM_SS).
- **Surface** : 2,80 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : terre rattachée au nord par la glace du glacier.
- **Séparation** : entre 1988 et 1997 (lecture visuelle) ; présente en 2024.
- **Images** : Rattachée au nord par la glace du glacier sud le 8 septembre 1985 et le 31 août 1988 ; front en recul le 6 août 1991 et le 22 septembre 1994 ; entourée d'eau le 8 août 1997 et sur toutes les scènes suivantes (2000 à 2024).
- **Vue par la méthode v0.7** : statut `contact_glace`, historique par époque R84 contact · R91 join · R96 contact · L03 iso · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1996-2007.
- **Cartes et données** : OpenStreetMap — île fermée sans nom dans OSM (géométrie du Prototype Global Shoreline importée le 12 décembre 2008, chemins 28946651 et 1033696690, 2,9 km²) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 2558 m.
- **Mentions antérieures** : 2026-11-09 : listes d'îles nouvelles (Ziaja & Ostafin 2019 ; Ziaja & Haska 2023 ; Kavan et al. 2025, tableau S2), jeu de nouvelles côtes 2000-2020 de Kavan & Szczypińska (Zenodo 10.5281/zenodo.14538245), recherche web et Consensus (dont le blog « From a Glacier's Perspective » de M. Pelto), OpenStreetMap (API 0.6, historique des chemins) : contour fermé sans nom dans OSM depuis 2008 ; aucune nouvelle côte de Kavan & Szczypińska à moins de 2,6 km.
- **Apport de ce travail** : première description et première datation de la séparation
- **Incertitudes** : Fenêtre large (1988-1997) : les scènes de 1991 et 1994 sont à revoir en pleine résolution.

### TN-0109 — Îlot de 0,05 km² devant le front sud de l'Upernavik Isstrøm

- **Position** : 72.79053° N, 54.42478° O (Groenland, ouest) ; glacier : Upernavik Isstrøm (front sud) (nom du jeu de Kavan et al. : UPERNAVIK_ISSTROM_SS).
- **Surface** : 0,050 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : îlot sorti de sous la glace.
- **Séparation** : entre 1997 et 2000 (lecture visuelle) ; présente en 2024.
- **Images** : Sous la glace du glacier sud de 1985 à 1994 ; au bord du front le 8 août 1997 ; îlot rocheux dans l'eau le 8 août 2000 et sur toutes les scènes suivantes (2003 à 2024).
- **Vue par la méthode v0.7** : statut `contact_glace`, historique par époque R84 contact · R91 contact · R96 iso · L03 iso · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1991-2002.
- **Cartes et données** : OpenStreetMap — îlot fermé sans nom dans OSM depuis le 29 novembre 2020 (chemin 878948573, 0,047 km²) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 2099 m.
- **Mentions antérieures** : 2026-11-09 : listes d'îles nouvelles (Ziaja & Ostafin 2019 ; Ziaja & Haska 2023 ; Kavan et al. 2025, tableau S2), jeu de nouvelles côtes 2000-2020 de Kavan & Szczypińska (Zenodo 10.5281/zenodo.14538245), recherche web et Consensus (dont le blog « From a Glacier's Perspective » de M. Pelto), OpenStreetMap (API 0.6, historique des chemins) : contour sans nom dans OSM depuis 2020 ; aucune nouvelle côte de Kavan & Szczypińska à moins de 2,1 km.
- **Apport de ce travail** : première description et première datation
- **Incertitudes** : Au seuil de surface de la méthode (0,05 km²).

### TN-0110 — Îlot de 0,27 km² au sud du front de l'Upernavik Isstrøm

- **Position** : 72.77368° N, 54.35927° O (Groenland, ouest) ; glacier : Upernavik Isstrøm (front sud) (nom du jeu de Kavan et al. : UPERNAVIK_ISSTROM_SS).
- **Surface** : 0,270 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : rocher sorti de sous le front, puis séparé de la rive par un chenal.
- **Séparation** : entre 2009 et 2013 (lecture visuelle) ; présente en 2024.
- **Images** : Sous le front du glacier sud de 1985 à 1997 ; roche au front, encore au contact de la glace, de 2000 à 2009 ; îlot séparé de la rive sud par un chenal étroit le 19 septembre 2013 et sur les scènes suivantes (2017, 2021, 2024).
- **Vue par la méthode v0.7** : non isolée par la méthode (rocher rattaché au continent dans ses données).
- **Cartes et données** : OpenStreetMap — non séparée dans OSM (à gauche de la côte continentale 28946653, donc rattachée au continent) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 222 m.
- **Mentions antérieures** : 2026-11-09 : listes d'îles nouvelles (Ziaja & Ostafin 2019 ; Ziaja & Haska 2023 ; Kavan et al. 2025, tableau S2), jeu de nouvelles côtes 2000-2020 de Kavan & Szczypińska (Zenodo 10.5281/zenodo.14538245), recherche web et Consensus (dont le blog « From a Glacier's Perspective » de M. Pelto), OpenStreetMap (API 0.6, historique des chemins) : nouvelle côte tracée à 222 m dans le jeu de Kavan & Szczypińska (UPERNAVIK_ISSTROM_SS, 2 août 2020), îlot absent des listes d'îles ; non séparé dans OSM. ; 2026-11-14 : billet de Pelto du 30 mai 2017 relu (texte et image 2001-2016) : point 2 = K01 probable, îlot non décrit
- **Apport de ce travail** : première description comme île et première datation
- **Incertitudes** : Le chenal est étroit : à confirmer en pleine résolution (OSM rattache encore le rocher au continent).

### TN-0111 — Îlot du sud-est, archipel Søren Norby

- **Position** : 64.4646° N, 40.4462° O (Groenland (sud-est, archipel Søren Norby)) ; glacier : glacier local RGI60-05.07490 (nom du jeu de Kavan et al. : RGI60-05.07490).
- **Surface** : 0,092 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : rocher sorti de sous la glace d'un glacier local.
- **Séparation** : entre 2004 et 2017 (lecture visuelle) ; présente en 2024.
- **Images** : Sous la glace du glacier de 1985 à 2004 ; rocher apparu au front en 2013, puis entouré d'eau en 2017, 2021 et 2024 (Landsat, Sentinel-2).
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 join · L08 contact · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom (chemin 984998651, créé le 20 septembre 2021) ; relations voisines : île Tsikiviitsor (r10780832), archipel Søren Norby Islands (r13114407) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 88 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue (Ziaja et Ostafin 2019, Ziaja et Haska 2023, Kavan et al. 2025) : absente ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 88 m (côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2021 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Søren Norby, Umiivik, billets de Pelto sur le sud-est (Puisortoq, Apuserajik, Tingmiarmit) : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Fenêtre 2004-2017 (pas de scène lisible entre les deux).

### TN-0112 — Îlot de Hayes Gletscher, baie de Melville

- **Position** : 74.8170° N, 56.6346° O (Groenland (baie de Melville, glacier Sermersuaq)) ; glacier : Hayes Gletscher (nom du jeu de Kavan et al. : HAYES_GLETSCHER_M_SS).
- **Surface** : 0,085 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : affleurement dans le glacier dégagé par le recul du front.
- **Séparation** : entre 1992 et 2000 (lecture visuelle) ; présente en 2024.
- **Images** : Affleurement pris dans le glacier de 1985 à 1992 ; dégagé par le recul du front entre 1992 et 2000 ; îlot isolé en 2017 et 2021, dans le mélange de glace en 2024.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2003-2012.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom (chemin 878948649, créé le 29 novembre 2020) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 986 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. : aucune à moins de 986 m (séparation antérieure à 2000) ; OpenStreetMap : îlot cartographié en 2020 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Hayes Gletscher, Kjer, Steenstrup, Hovgaard Kystland (billet du 6 juillet 2026), Alison, Kong Oscar : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Séparation antérieure à 2000, donc hors de la période couverte par Kavan et al. (2000-2020).

### TN-0113 — Île de 3,4 km² au nord-ouest de la baie Kangerlussuaq (région d'Upernavik)

- **Position** : 73.51936° N, 55.49978° O (Groenland (nord-ouest, baie Kangerlussuaq)) ; glacier : Kakivfaat Sermiat (nom du jeu de Kavan et al. : KAKIVFAAT_SERMIAT).
- **Surface** : 3,44 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : île détachée du front d'un glacier.
- **Séparation** : entre 1996 et 2004 (lecture visuelle) ; présente en 2025.
- **Images** : Extrémité ouest au contact du glacier de 1985 à 1996 ; détachée du front entre 1996 et 2000-2004 ; île isolée en 2020, 2022, 2024 et 2025. La datation automatique de la méthode (2008-2021) est contredite par les images.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 nd · L08 contact · L13 nd · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2021.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 4,27 km² (chemin 878948639, créé le 29 novembre 2020, source PGS) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 1561 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. : aucune à moins de 1,56 km (séparation antérieure à 2004) ; OpenStreetMap : île cartographiée en 2020 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Kakivfaat Sermiat, Kakiffaat, Ussing Bræer, îles nouvelles d'Upernavik ; ZH01 (Ziaja et Haska 2023) est une autre île, à 7 km : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : La plus grande des îles nouvelles de l'ouest dans ce lot ; 4,27 km² dans OSM (contour PGS). L'île ZH01 de Ziaja et Haska (2023), à 7 km, est une autre île.

### TN-0114 — Rocher allongé de Nordre Parallelgletsjer, côte est

- **Position** : 67.81595° N, 32.55718° O (Groenland (est, Nordre Parallelgletsjer)) ; glacier : Nordre Parallelgletsjer (RGI60-05.12344) (nom du jeu de Kavan et al. : RGI60-05.12344).
- **Surface** : 0,102 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : rocher détaché de la marge du glacier.
- **Séparation** : entre 2000 et 2016 (lecture visuelle) ; présente en 2023.
- **Images** : Rocher au contact de la glace du glacier le 9 août 1985, le 18 août 1994 et le 9 juillet 2000 ; détaché entre 2000 et le 13 septembre 2016 ; isolé dans l'eau et le mélange sur Sentinel-2 le 1er août 2019 et le 29 juillet 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 iso · L08 contact · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1996-2007.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom (chemin 1469405347, créé le 22 janvier 2026) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 199 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. : trait à 199 m ; OpenStreetMap : îlot cartographié en 2026 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Nordre Parallelgletsjer ; billet de Pelto sur Hutchinson et Polaric (2019), dont les îles sont à une trentaine de kilomètres : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Fenêtre de seize ans (aucune scène lisible entre 2000 et 2016). Cartographié dans OSM en janvier 2026 seulement.

### TN-0116 — Îlot de la baie d'Isortoq, sud-est

- **Position** : 61.43998° N, 42.5777° O (Groenland (sud-est, baie Isortoq)) ; glacier : glacier d'Anorituup Kangerlua (nom du jeu de Kavan et al. : UNNAMED_ANORITUUP_KA).
- **Surface** : 0,092 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : îlot dégagé par le recul du glacier.
- **Séparation** : entre 2001 et 2015 (lecture visuelle) ; présente en 2023.
- **Images** : Sous la glace du glacier le 12 juillet 1999 et le 17 juillet 2001 ; îlot dégagé par le recul du glacier le 16 juillet 2015 ; en eau libre le 3 juillet 2019 et le 14 août 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 nd · R96 join · L03 join · L08 join · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom (chemin 705889695, créé le 20 juillet 2019) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 84 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (K29 à 1,2 km est une autre île) ; nouvelles côtes 2000-2020 de Kavan et al. : trait à 84 m ; OpenStreetMap : îlot cartographié en 2019 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Isortoq, Anorituup Kangerlua (Anoritup) : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Aucune scène TM lisible en 1984-1990. L'île K29 de Kavan et al. (2025), à 1,2 km, est une autre île.

### TN-0117 — Second îlot de la baie d'Isortoq, sud-est

- **Position** : 61.44577° N, 42.57693° O (Groenland (sud-est, baie Isortoq)) ; glacier : glacier d'Anorituup Kangerlua (nom du jeu de Kavan et al. : UNNAMED_ANORITUUP_KA).
- **Surface** : 0,102 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : emprise prise dans la glace du glacier en 1999.
- **Séparation** : entre 1999 et 2019 (lecture visuelle) ; présente en 2023.
- **Images** : Emprise dans la glace du glacier le 12 juillet 1999 (structures d'écoulement continues) ; îlot rocheux en eau libre le 3 juillet 2019 et le 14 août 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 nd · R96 join · L03 iso · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1996-2007.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,094 km² (chemin 705889694, créé le 20 juillet 2019) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 102 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (K29 à 1,1 km à l'est et TN-0116 à 670 m au sud sont d'autres îles) ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 104 m (côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2019 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Isortoq, Anorituup Kangerlua (Anoritup) : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Fenêtre large (1999-2019) : les scènes de 2001 et 2015 ne sont pas lisibles à la relecture fine. À 670 m de TN-0116 et 1,1 km de K29.

### TN-0118 — Îlot de De Dødes Fjord, nord-ouest (près de Kap York)

- **Position** : 76.21687° N, 66.62591° O (Groenland (nord-ouest, De Dødes Fjord, glacier Sermersuaq)) ; glacier : glacier sans nom (NW_NONAME3) (nom du jeu de Kavan et al. : NW_NONAME3).
- **Surface** : 0,142 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : rocher pris dans une langue de glacier.
- **Séparation** : entre 2013 et 2019 (lecture visuelle) ; présente en 2023.
- **Images** : Traits de roche dans une langue de glacier le 20 septembre 1997 et le 30 septembre 2001 ; rocher au bout de la langue le 16 septembre 2013 ; îlot rocheux avec un reste de glace, en eau libre, le 5 août 2019 et le 14 août 2023 ; le glacier au sud-est en est séparé par l'eau.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 nd · R96 join · L03 join · L08 join · L13 contact · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2013-2021.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,166 km² (chemin 1171880877, créé le 12 mai 2023) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 187 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 187 m (glacier NW_NONAME3, côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2023 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : De Dødes Fjord, Kap York, Petowik, Pituffik : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Fenêtre 2013-2019.

### TN-0120 — Îlot de la baie Qalerallit Imaa, sud

- **Position** : 61.03353° N, 46.74884° O (Groenland (sud, baie Qalerallit Imaa, glacier Qalerallit Sermiat)) ; glacier : Qalerallit Sermia (nom du jeu de Kavan et al. : QALERALLIT_SERMIAT).
- **Surface** : 0,084 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : îlot sorti de sous le glacier.
- **Séparation** : entre 2014 et 2019 (lecture visuelle) ; présente en 2023.
- **Images** : Sous la glace le 30 juillet 1992 et le 30 août 2006 ; glace encore au contact au nord-ouest le 11 juillet 2014 ; îlot en eau libre le 4 juillet 2019 et le 8 juillet 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 join · R96 join · L03 join · L08 join · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,087 km² (chemin 939243932, créé le 5 mai 2021) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 70 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 70 m (glacier Qalerallit Sermiat, côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2021 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Qalerallit Sermia (« Qaleraliq Glacier » de Pelto, billet du 6 décembre 2012) : le site figure sur les images du billet, au front et au sud-ouest du nunatak B en 2012, sans île décrite
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Le site figure, encore au front, sur les images 2012 d'un billet de M. Pelto, sans île décrite.

### TN-0121 — Îlot du secteur des fronts de Zachariae Isstrøm et 79N, nord-est

- **Position** : 79.10425° N, 19.19331° O (Groenland (nord-est, front de Zachariae Isstrøm)) ; glacier : Zachariae Isstrøm (nom du jeu de Kavan et al. : ZACHARIAE_ISSTROM).
- **Surface** : 0,185 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1 (G5 possible), révélée : crête rocheuse prise dans la glace (langue flottante possible).
- **Séparation** : entre 2000 et 2019 (lecture visuelle) ; présente en 2023.
- **Images** : Crêtes rocheuses prises dans la glace le 21 août 1987, le 6 août 1995 et le 25 août 2000 ; eau libre tout autour le 2 août 2019 et le 12 août 2021 ; glace de mer en 2022 et 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 contact · L13 contact · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2013-2021.
- **Cartes et données** : OpenStreetMap — îlot (place=islet) de 0,198 km², côte fermée sans nom (chemin 657287297, créé le 23 décembre 2018) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 463 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (K14, île de 34 km² publiée par Kavan et al., est à 5,5 km) ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait le plus proche à 463 m (Zachariae Isstrøm) ; OpenStreetMap : îlot cartographié en 2018 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Zachariae Isstrøm (billet de Pelto de 2012, animation NASA SVS 1999-2022, articles sur le recul de 2012-2015), 79N : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Scène de 2014 illisible, d'où la fenêtre 2000-2019. Si la glace de 1987-2000 était flottante, la genèse est G5 (plate-forme de glace) plutôt que G1. L'île K14 de Kavan et al. (34 km²) est à 5,5 km.

### TN-0122 — Îlot voisin (580 m) sur la même crête, secteur de Zachariae Isstrøm

- **Position** : 79.10944° N, 19.20182° O (Groenland (nord-est, front de Zachariae Isstrøm)) ; glacier : Zachariae Isstrøm (nom du jeu de Kavan et al. : ZACHARIAE_ISSTROM).
- **Surface** : 0,173 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1 (G5 possible), révélée : crête rocheuse prise dans la glace (langue flottante possible).
- **Séparation** : entre 2014 et 2019 (lecture visuelle) ; présente en 2025.
- **Images** : Crête prise dans la glace le 21 août 1987, le 6 août 1995 et le 4 août 2014 ; eau libre le 2 août 2019 et le 12 août 2021 (vignette de l'îlot voisin) ; glace de mer en 2022, 2024 et 2025.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 contact · L13 contact · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2013-2021.
- **Cartes et données** : OpenStreetMap — îlot (place=islet) de 0,235 km², côte fermée sans nom (chemin 657287298, créé le 23 décembre 2018) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 21 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 21 m (Zachariae Isstrøm, côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2018 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Zachariae Isstrøm (billet de Pelto de 2012, animation NASA SVS 1999-2022, articles sur le recul de 2012-2015), 79N : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Même remarque sur la genèse possible G5.

### TN-0123 — Îlot des îles Achton Friis, Zachariae Isstrøm

- **Position** : 78.98980° N, 19.19291° O (Groenland (nord-est, Zachariae Isstrøm, îles Achton Friis)) ; glacier : Zachariae Isstrøm (nom du jeu de Kavan et al. : ZACHARIAE_ISSTROM).
- **Surface** : 0,051 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : rocher pris dans la glace du glacier.
- **Séparation** : entre 2014 et 2019 (lecture visuelle) ; présente en 2025.
- **Images** : Rocher dans la glace le 11 août 1988, le 6 août 1995 et le 4 août 2014 ; anneau d'eau le 2 août 2019 ; îlot en eau libre, séparé par l'eau du glacier qui le bordait, le 3 août 2020 et le 12 août 2021 ; glace de mer de 2022 à 2025.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 contact · L13 contact · L18 contact (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2018-2025.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,050 km² (chemin 1153378833, créé le 11 mars 2023), dans l'emprise de l'archipel Achton Friis ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 52 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (K15 à 1,1 km et K16 à 2,1 km sont d'autres îles) ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 52 m (Zachariae Isstrøm, côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2023 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Zachariae Isstrøm, îles Achton Friis, Schnauder Ø (NASA SVS 1999-2022) : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Le plus petit du lot (0,05 km²). L'île K15 de Kavan et al., à 1,1 km, est une autre île.

### TN-0124 — Île de 7,7 km² libérée de la plate-forme de Zachariae Isstrøm

- **Position** : 78.73225° N, 20.78143° O (Groenland (nord-est, Zachariae Isstrøm, à 5 km au sud de Z08)) ; glacier : Zachariae Isstrøm (nom du jeu de Kavan et al. : ZACHARIAE_ISSTROM).
- **Surface** : 7,75 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1 (G5 possible), révélée : île prise dans la glace de Zachariae Isstrøm (plate-forme flottante possible).
- **Séparation** : entre 2014 et 2020 (lecture visuelle) ; présente en 2025.
- **Images** : Prise dans la plate-forme de glace le 6 août 1995 et le 11 août 2006 ; eau libre à l'ouest mais glace encore au contact à l'est le 29 août 2014 et le 2 août 2019 ; eau semée de floes tout autour le 2 août 2020 et le 3 août 2021 ; glace de mer de 2022 à 2025.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 contact · L08 contact · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — île (place=island) de 9,17 km², côte fermée sans nom (chemin 657202127, créé le 23 décembre 2018) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 5681 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (Z08 et Z09, îles publiées voisines, sont à 5 et 3,4 km) ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : aucune à moins de 5,7 km (la côte de l'île bordait déjà la plate-forme de glace en 2000) ; OpenStreetMap : île cartographiée en 2018 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : Zachariae Isstrøm, Schnauder Ø (180 km², 78,82° N 19,46° O, une autre île), Franske Øer ; catalogue des noms de lieux du GEUS (Higgins 2010) dépouillé en partie seulement : aucun nom ni mention trouvés ; l'île est sans nom dans OSM
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : La plus grande du lot (9,2 km² dans OSM, île sans nom). Si la plate-forme était flottante, la terre était déjà une île sous une glace flottante : la nouveauté porte sur son dégagement (genèse G5) plus que sur la terre elle-même.

### TN-0125 — Île de De Dødes Fjord, nord-ouest

- **Position** : 76.25026° N, 66.8195° O (Groenland (nord-ouest, De Dødes Fjord)) ; glacier : glacier sans nom (NW_NONAME3) (nom du jeu de Kavan et al. : NW_NONAME3).
- **Surface** : 0,205 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, révélée : rocher au bout d'une langue de glacier.
- **Séparation** : entre 2013 et 2020 (lecture visuelle) ; présente en 2025.
- **Images** : Rocher au bout d'une langue de glace le 30 septembre 2001 et le 16 septembre 2013 ; île arrondie en eau libre le 5 août 2019, avec une fine bande de glace vers l'est ; bande disparue le 8 août 2020 ; eau libre le 8 août 2020, le 13 août 2021 et le 18 août 2025.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 nd · R96 join · L03 join · L08 contact · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2008-2017.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,220 km² (chemin 1171880879, créé le 12 mai 2023) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 203 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente (TN-0118 à 6,3 km est une autre île du même fjord) ; nouvelles côtes 2000-2020 de Kavan et al. (Zenodo 14538245) : trait à 203 m (glacier NW_NONAME3, côte tracée, île non listée) ; OpenStreetMap : îlot cartographié en 2023 ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu ; lieux cherchés : De Dødes Fjord, Kap York, Petowik, Pituffik : aucune mention de cette île
- **Apport de ce travail** : première description et première datation de la séparation (lecture visuelle)
- **Incertitudes** : Fenêtre 2013-2020. TN-0118, à 6,3 km, est une autre île du même fjord.

### TN-0115 — Île de Rink Gletscher, baie de Melville

- **Position** : 76.2038° N, 60.99963° O (Groenland (nord-ouest, Qimusseriarsuaq, Rink Gletscher)) ; glacier : Rink Gletscher (nom du jeu de Kavan et al. : RINK_GLETSCHER).
- **Surface** : 0,169 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : rochers dégagés par le recul du front.
- **Séparation** : entre 1985 et 2001 (lecture visuelle) ; présente en 2023.
- **Images** : Sous la glace du glacier le 7 septembre 1985 ; rocher au front le 26 août 2001 ; isolé le 31 août 2013 ; présent sur Sentinel-2 le 9 août 2019 et le 15 août 2023.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 join · R91 join · R96 join · L03 iso · L08 iso · L13 iso · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 1996-2007.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom (chemin 29209289, créé le 23 décembre 2008 depuis le trait de côte PGS, révisé en 2019) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 196 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue (Ziaja et Ostafin 2019, Ziaja et Haska 2023, Kavan et al. 2025) : absente ; nouvelles côtes 2000-2020 de Kavan et al. : trait à 196 m ; OpenStreetMap : île du trait de côte PGS (chemin 29209289, 2008) ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu : île décrite par Pelto le 22 novembre 2013 (texte lu, images 1999 et 2013 vues et comparées à OSM)
- **Source antérieure** : Pelto M. (2013). Rink Gletscher, Retreat NW Greenland. Blog From a Glacier's Perspective (AGU), 22 novembre 2013 (littérature grise) — https://glacierchange.blog/2013/11/22/rink-gletscher-retreat-nw-greenland/
- **Apport de ce travail** : première datation sur images datées (rocher dégagé entre 1985 et 2001, isolé au plus tard en 2013), contour et surface ; persistance vérifiée en 2019 et 2023
- **Incertitudes** : Déjà île dans le trait de côte PGS (vers 2000) : la séparation peut être antérieure à 2001. Émergence déjà signalée par M. Pelto (blog, 2013).

### TN-0119 — Îlot du détroit Ikerasassuaq (Prins Christian Sund), sud

- **Position** : 60.11927° N, 43.36587° O (Groenland (sud, détroit Ikerasassuaq / Prins Christian Sund, glacier Sermeq Kujalleq)) ; glacier : Sermeq Kujalleq (RGI60-05.04361) (nom du jeu de Kavan et al. : RGI60-05.04361).
- **Surface** : 0,129 km² (contour de la méthode, 2022-2025).
- **Genèse** : G1, née : rocher sorti de sous le glacier.
- **Séparation** : entre 2014 et 2019 (lecture visuelle) ; présente en 2024.
- **Images** : Sous la glace le 21 septembre 1999 et le 16 septembre 2000 ; rocher au contact du front le 15 septembre 2014 ; îlot en eau libre le 3 juillet 2019 et le 1er septembre 2024, le front ayant reculé au nord.
- **Vue par la méthode v0.7** : statut `revelee`, historique par époque R84 nd · R91 nd · R96 join · L03 join · L08 join · L13 join · L18 iso (join = rattachée, contact = au contact de la glace, iso = isolée, nd = illisible) ; fenêtre automatique 2013-2021.
- **Cartes et données** : OpenStreetMap — côte fermée sans nom de 0,099 km² (chemin 1154849198, créé le 16 mars 2023) ; nouvelles côtes 2000-2020 de Kavan et al. — trait le plus proche à 73 m.
- **Mentions antérieures** : 2026-11-10 : listes du catalogue : absente ; nouvelles côtes 2000-2020 de Kavan et al. : trait à 73 m (glacier RGI60-05.04361) ; OpenStreetMap : îlot cartographié en 2023 (chemin 1154849198) ; 2026-11-14 : blog « From a Glacier's Perspective » de M. Pelto (liste des îles nouvelles du 20 octobre 2017 et billets sur les glaciers de la région), Consensus (29 articles sur les îles nouvelles et le recul des glaciers au Groenland), recherche web par nom de glacier et de lieu : île en formation décrite par Pelto le 19 mars 2018 (texte lu, image 1999-2013-2017 vue et comparée à OSM)
- **Source antérieure** : Pelto M. (2018). Sermeq Kuadtleq, Greenland Retreat Island Development Nunatak Expansion. Blog From a Glacier's Perspective (AGU), 19 mars 2018 (littérature grise) — https://glacierchange.blog/2018/03/19/sermeq-kuadtleq-greenland-retreat-island-development-nunatak-expansion/
- **Apport de ce travail** : confirmation de la séparation complète (eau libre en 2019 et 2024), datation de la séparation (2014-2019), contour et surface
- **Incertitudes** : Île en formation déjà signalée par M. Pelto (blog, 2018, « Island 2 »).

## Îles reclassées le 14 novembre 2026

TN-0115 et TN-0119 avaient été publiées en v0.7.0 comme premiers signalements. La recherche élargie a trouvé leur émergence dans le blog de M. Pelto (2013 et 2018). Elles passent en `known` (source : littérature grise) ; la contribution de ce travail se limite à leur datation sur images, à leur contour et à la confirmation de leur isolement.

