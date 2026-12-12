# Audit d'antériorité de la méthode NewLand v0.6.1

Date : 9 novembre 2026. Rédigé selon le module « audit d'antériorité scientifique » : les cinq niveaux sont écrits avant toute recherche.

## Les cinq niveaux (écrits avant recherche)

| Niveau | Formulation pour NewLand v0.6.1 |
|---|---|
| 1. Variable | État de surface d'un pixel (terre, eau, glace) observé scène par scène à deux époques ; statut topologique d'un corps de terre (relié ou isolé) à chaque époque. |
| 2. Mécanisme | Détection de changement par comparaison de classifications multi-temporelles (indices d'eau et de neige, fréquences d'observation) ; topologie (composantes connexes, contacts) pour décider qu'un corps de terre est une île. |
| 3. Structure | Classification de chaque scène en cinq classes (terre, eau, glace, mixte, indéterminé) avec un minimum d'observations valides ; référence TM 1984-1990 et fin OLI 2022-2025, mois choisis selon la latitude ; règles R1' à R6b pour la terre nouvelle ; statut de chaque île : née (sous l'eau ou sous un glacier non relié à une terre à la référence), révélée (terre reliée à une terre ou à un glacier à la référence, entourée d'eau à la fin), préexistante (déjà entourée d'eau ou de banquise), référence indéterminée. |
| 4. Architecture | Chaîne complète : classification par scène aux deux époques → pixels de terre nouvelle → îles par composantes connexes et règles de contact → statut topologique → rapprochement avec les listes publiées et OpenStreetMap ; évaluation par protocole pré-enregistré, code figé par empreinte SHA-256, lecture visuelle en aveugle d'un échantillon stratifié de cellules avant le calcul, estimateur par le rapport sur la sous-population évaluable. |
| 5. Combinaison fonctionnelle | Inventaire automatique et reproductible des îles nouvelles d'origine naturelle depuis 1972 (dès 0,05 km²) qui sépare îles nées, révélées et préexistantes (donc distingue l'émergence vraie de l'île libérée par la glace et de l'île déjà là mais masquée par la glace de mer), toutes genèses confondues, **et** qui publie une précision et un rappel estimés par un test indépendant pré-enregistré. |

Attendu : niveaux 1 et 2 connus (indices d'eau, changement de surface en eau, composantes connexes). L'information est aux niveaux 3, 4 et 5.

## Tableau par niveau

| Niveau | Statut | Document(s) | Degré | Date | Priorité | Famille | Divulgue | Ne divulgue pas |
|---|---|---|---|---|---|---|---|---|
| 1. Variable | connu (attendu) | Donchyts et al., Nat. Clim. Change 6:810-813, doi:10.1038/nclimate3111 | L2 | 2016 | | | gains de terre et d'eau par pixel, Landsat 1985-2015, 173 000 km² de terre gagnée | statut d'île, glace, origine, échantillon de test |
| 1. Variable | connu (attendu) | Pekel et al., Nature 540:418-422 (transitions d'eau 1984-2015) | L⁻ (de mémoire) | 2016 | | | transitions eau permanente/saisonnière/perdue par pixel | idem |
| 2. Mécanisme | connu (attendu) | Zhu, ISPRS J. 130:370-384, revue de la détection de changement Landsat | L2 | 2017 | | | comparaison post-classification, séries temporelles, seuils | topologie d'îles |
| 2. Mécanisme | connu | US 9 430 839 B2 (Univ. Minnesota), « Unsupervised framework to monitor lake dynamics » | L1 | 2016 (délivrance) | 2014 env. | US | étiquetage terre/eau par pixel sur série temporelle, graphe de voisinage | îles, glace, statut topologique |
| 3. Structure | partiellement connu | Cao et al., Remote Sens. Environ. 239:111665 (MNDWI, segments temporels, eau/estran/terre, GEE) | L2 | 2020 | | | classes eau/estran/terre par segment temporel, année de bascule | classe glace, statuts née/révélée/préexistante |
| 3. Structure | aucune divulgation identifiée pour les statuts née/révélée/préexistante définis par contact à la référence | Ziaja & Ostafin, Ambio 48:25-34 ; Kavan et al., Nat. Clim. Change 15:528-537 | L3 (tableaux lus en v0.5) | 2019, 2025 | | | îles nouvelles par recul glaciaire, repérage manuel | règle automatique, île née sous l'eau, île préexistante masquée par la banquise |
| 4. Architecture | analogue | Percacci, Braitenberg & Pellegrino, Remote Sens. 18:42, « Detection and Monitoring of Volcanic Islands in Tonga from Sentinel-2 Data » | L2 | 2025-2026 | | | détection automatique d'îles volcaniques nouvellement créées (U-Net + changement, GEE, Sentinel-2) | Landsat 1984-1990, glace, îles révélées, toutes genèses, test pré-enregistré |
| 4. Architecture | analogue | Kok, TU Delft (ACDet), validé sur l'île artificielle Marker Wadden | L2 | 2018 | | | changement durable par séries Sentinel-2 | îles naturelles, statut topologique |
| 4. Évaluation | connu | Olofsson et al., Remote Sens. Environ. 148:42-57 ; Stehman & Foody, Remote Sens. Environ. 231:111199 ; Pengra et al. 2020 (double interprétation LCMAP) | L2 | 2014, 2019, 2020 | | | échantillonnage probabiliste stratifié, estimateurs, double lecture indépendante | pré-enregistrement daté avec code figé par empreinte avant lecture et calcul |
| 5. Combinaison | aucune divulgation identifiée dans le corpus recherché | — | — | — | | | | |

## Corpus recherché (9 novembre 2026)

1. Formulation directe : Consensus « automated detection of newly emerged islands from Landsat time series » (25 résultats) ; Consensus « new islands formed by glacier retreat inventory Greenland Svalbard Arctic satellite » (40 résultats).
2. Mécanisme : recherche web sur Donchyts et al. 2016 (gains de terre) ; revue de Zhu 2017 vue dans les résultats Consensus.
3. Fonction technique : Consensus « preregistration blind interpretation accuracy assessment land cover change map remote sensing » (15 résultats) ; recherche web « pre-registered remote sensing map accuracy assessment » (aucun pré-enregistrement trouvé).
4. Architecture (synonymes : land gain, accretion, shoreline change, island change, island recognition, emergence) : couvert en partie par les deux premières requêtes ; non instruit séparément pour « accretion » et « delta land gain ».
5. Terminologie brevet : une recherche web (« patent method detecting newly formed island land mass satellite image time series ») ; Google Patents non interrogé directement. **Instruit partiellement.**

## Classification

Pas d'anticipation directe ni de combinaison anticipée identifiée. Niveaux 1-2 : connus (attendu). Niveau 3 : structure en partie connue (classes eau/terre par scène), statuts topologiques sans divulgation identifiée. Niveau 4 : architectures analogues (Percacci et al. pour les îles volcaniques ; Kok pour une île artificielle). Niveau 5 : aucune divulgation identifiée dans le corpus recherché. Décision : la méthode peut être présentée comme « à notre connaissance, la première à combiner… », jamais comme « la première » tout court.

## Inconnu et déterminant

- Google Patents et CPC G06V 20/13, G06T 7/00 (Earth observation) non interrogés directement.
- Littérature russe et chinoise sur les îles nouvelles (Terre François-Joseph, Nouvelle-Zemble ; îles de sable du delta du Yangzi) non instruite.
- Texte intégral de Percacci et al. non lu (L2) : vérifier s'ils distinguent îles nouvelles et îles préexistantes réapparues après une éruption.
- Pré-registration en télédétection : une seule requête ; une recherche dans OSF Registries (« remote sensing », « land cover ») déciderait.
