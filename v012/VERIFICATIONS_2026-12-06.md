# Vérifications du 6 décembre 2026 (version 0.12.0)

Lecteur : assistant IA (Claude), sous la direction de l'auteur. Images : Sentinel-2 L1C harmonisé et Landsat Collection 2 TOA dans Google Earth Engine (projet `cellular-arbor-456819-f9`), vignettes RVB et classes eau / glace / roche (NDWI > 0,15 ; NDSI > 0,4), boîtes en EPSG:3413.

## 1. Les cinq îles signalées par l'auteur

L'auteur a contrôlé visuellement les 18 premières mentions du Groenland sur ArcticDEM et Google Earth (28 novembre puis 6 décembre 2026) et en a signalé cinq.

| Entrée | Remarque de l'auteur | Constat sur images | Décision |
|---|---|---|---|
| TN-0089 | « que de l'eau » sur ArcticDEM et Google Earth, le point tombe à côté d'une petite île | Îlot de 0,08 à 0,09 km² entouré d'eau sur Sentinel-2 le 4 août 2022 et le 3 juillet 2023. Le point du catalogue (74,7262 ; −56,54) avait une longitude arrondie à deux décimales : il tombait à environ 95 m à l'ouest du centre du contour (74,72625 ; −56,53683), au bord de l'eau. | Coordonnées corrigées ; île maintenue. |
| TN-0110 | pas d'île sur ArcticDEM ni Google Earth, « bout de terre collé » | Sur Sentinel-2 (28 juillet 2023, 4 juillet 2024), le lobe rocheux est continu avec la rive sud ; le chenal lu sur Landsat le 19 septembre 2013 n'est pas résolu (zone d'ombre portée). OpenStreetMap le rattache aussi au continent. | **Retirée** (`status = retracted`) : terre découverte par le recul du front, rattachée à la côte, hors du champ du catalogue. |
| TN-0111 | absente d'ArcticDEM, bien visible sur Google Earth | Îlot entouré d'eau et de glaces flottantes à 400-500 m du front sur Sentinel-2 (18 août 2023, 2 septembre 2024, 26 septembre 2025). L'absence sur ArcticDEM vient de l'âge des bandes. | Maintenue. |
| TN-0112 | le point tombe juste à côté d'une île, absente d'ArcticDEM, visible sur Google Earth | Le point tombe sur la roche sur Sentinel-2. Landsat 7 : au contact de la glace du glacier sur son flanc est le 10 août 2002 ; le masque GIMP de 2000 classe la moitié est de son contour en glace et le reste de la baie en océan ; entourée d'eau libre le 16 septembre 2013. En août 2022, 2024 et 2025, une étendue blanche au sud-ouest est de la glace de mer côtière (eau libre en 2013, océan dans le masque GIMP). La mosaïque ArcticDEM v4.1 vaut 22 m (hauteur ellipsoïdale du niveau de la mer) sur toute la baie, d'où l'absence de l'île. | Maintenue ; **séparation datée 2002-2013** au lieu de 1992-2000 (l'ancienne fourchette datait le dégagement de la roche). |
| TN-0113 | visible mais semble collée à la côte (ombre sur Google Earth) | Chenal d'eau de 200 à 400 m entre l'île et la côte continentale au nord, continu de la mer à la baie est, sur Sentinel-2 (4 juillet et 3 septembre 2024). L'île figurait déjà dans le trait de côte PGS (vers 2000), cohérent avec l'absence de nouvelle côte 2000-2020 chez Kavan et al. | Maintenue. |

Les vignettes ont été produites par `__site()`, `__plate()` et `__ls()` dans la page de l'éditeur Earth Engine ; les identifiants de scènes sont dans la colonne `image_check` de chaque entrée.

## 2. Contrôle d'antériorité des premières mentions

- **TN-0126 (Nouvelle-Zemble)** : déjà annoncée. Le groupe de projet scolaire RiskSat (A. Makarenko et V. Saenko) l'a présentée le 31 janvier 2018 aux lectures Korolev de Samara (relais Roscosmos et presse russe, février 2018) : île de 410 × 780 m au front du glacier Vilkitski Iouzhny, centre 75°34′06,67″ N, 58°17′52,2″ E, à 75 m du point du catalogue. Reclassée `known`. Le même groupe a annoncé en juillet 2020 un second îlot à 540 m au sud-sud-est (RGO, 14 juillet 2020 ; confirmé par la Flotte du Nord en août 2020), ajouté comme TN-0147. Contrôle complémentaire du même jour sur Sentinel-2 du 27 juillet 2024 (scène 20240727T084559_20240727T084600_T40XEJ, vignette centrée entre les deux points) : l'îlot TN-0147 est entouré d'eau, au sud-sud-est de TN-0126 (relèvement 168°, 541 m entre les points du catalogue). La mention « nord-est » de la première lecture venait de la rotation de la vignette en EPSG:3413, d'environ 100° à 58° E ; elle est corrigée dans `image_check`.
- **Noms officiels du Groenland** : le registre Nunat Aqqi a été importé dans OpenStreetMap en janvier 2026 (noms approuvés, anciens et danois). Une requête `map` de l'API 0.6 autour de chaque île (environ 2 km) ne trouve aucun nom sur les 17 îles. Îles nommées voisines, distinctes : Uilortusoq (56 km², à 1,35 km de TN-0107 et 1,37 km de TN-0108) ; Pukkittivaalagajik / Fladø (7,4 km², à 390 m de TN-0114, qui n'est pas dedans) ; Tsikiviitsor / Jens Munk Ø (TN-0111) ; Achton Friis Ø (TN-0123). Le service cartographique du registre (kort.nunagis.gl) ne répond pas aux requêtes d'identification ; une vérification visuelle sur nunataqqi.gl reste possible.
- **Kavan et al. 2025** : les 35 îles (> 0,5 km², 2000-2020) sont au catalogue, 13 sous les identifiants K (tableau S2 de l'article, qui ne liste que les 13 îles qu'il signale pour la première fois) et 22 sous les identifiants Ziaja de leurs mentions antérieures (attribution par la carte de la figure 4a et la période ; `kavan2025_35_iles_correspondance.csv`). Aucune des 18 premières mentions n'est parmi elles.
- **Autres sources** : NASA Earth Observatory (Warming Island 2005 = TN-0010 ; Prow Knob 2025 = TN-0073), presse danoise et groenlandaise, liste de M. Pelto (20 octobre 2017) : aucune mention des 17 îles du Groenland ni de TN-0127 (Barry Arm).

## 3. Balayage de complétude

| Source | Trouvé | Suite |
|---|---|---|
| Décrets du gouvernement russe des 19 et 20 octobre 2020 (n° 2700-r, 2701-r, 2716-r) | île Boukhmeïer (absente, ajoutée : TN-0148, vue sur Sentinel-2) ; île Ossokina = TN-0002 ; île Kouznetsova = TN-0128 ; Nortbrouk occidental et oriental = TN-0006 ; cinq caps nouveaux | noms ajoutés ; caps hors champ (côte déglacée) |
| RGO, RiskSat (2018, 2020) | îlot de 2020 du golfe de Vilkitski (ajouté : TN-0147) ; île « Khroustalny » de 2016 sans coordonnées | piste ajoutée |
| Gazetier SCAR, récits contenant recul, séparation, formation ou disparition de glace | Amsler Island (2005), Napier et Buffer islands (vers 1999), îlot du passage Vladigerov (années 2000), Kaliman Island (rattachée par tombolo) : ajoutés (TN-0149 à TN-0153) ; Renard Island (chenal avant 2000-2001) | Renard en piste (date) ; pointes, caps, anses et baies formés par recul de glace : hors champ |
| Veille 2025-2026 (NASA, agences) | deux îlots et extension de 32,8 ha d'Anak Krakatau (septembre 2026) ; extension d'environ 50 ha d'Iwo Jima (novembre 2026) : ajoutés (TN-0154 à TN-0157) ; éruption de la mer de Bismarck (2026), sans île | piste ajoutée pour Bismarck |
| Îlots « les plus septentrionaux » au nord du Groenland (1978-2021) | Oodaaq, ATOW1996, 83-42, Stray Dog West, Qeqertaq Avannarleq : icebergs échoués selon Nissen et al. 2025 | ajoutés comme `retracted` (TN-0158 à TN-0162) |
| Liste de M. Pelto (2017) | îles des glaciers Tasija/Krayniy, Nizkiy, Krivosheina (Nouvelle-Zemble), Vasilievbreen, Samarinbreen (Svalbard), Kong Oscar (Groenland) ; île deltaïque du glacier Coronation (Baffin, 2016) | pistes à localiser |
| Flotte du Nord, 2014-2019 | environ 40 îles, caps et détroits annoncés, coordonnées non publiées | piste agrégée |

## 4. Ce qui reste ouvert

- ~~Relecture par l'auteur de TN-0127 et des entrées ajoutées avec une lecture d'images~~ : faite le 6 décembre 2026 au soir, les quatre entrées (TN-0127, TN-0147, TN-0148, TN-0157) sont validées ; TN-0157 est une terre rattachée (`FICHE_RELECTURE_AUTEUR.md`).
- Localisation des sept îles de la liste de M. Pelto et de l'île deltaïque du glacier Coronation ; coordonnées des îles de la Flotte du Nord non nommées.
- Attribution une à une des 22 îles de Kavan et al. 2025 mentionnées antérieurement, avec la couche Zenodo de l'article (le serveur Zenodo ne répondait pas le 6 décembre 2026).
