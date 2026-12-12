# Test indépendant de NewLand v0.8.0 — cadre d'échantillonnage (14 novembre 2026)

Rédigé avant tout calcul de v0.8 hors des données de développement et avant toute lecture d'image sur les sites ci-dessous.
Le jeu de test lui-même (coordonnées, dates lues, scènes) sera établi par lecture d'images, puis scellé par son empreinte
SHA-256 dans `protocol/PROTOCOLE.md` avant le premier calcul de v0.8.0 (gelée) sur ces sites.

## T1 — positives : îles nouvelles signalées hors du Groenland

Sources, dans cet ordre : billets du blog « From a Glacier's Perspective » (M. Pelto) qui décrivent une île nouvelle ; puis,
si moins de 15 îles restent après exclusion, d'autres publications (à consigner ici avant lecture). Exclusions : île à moins
de 2 km d'une entrée du catalogue (déjà utilisée, ex. Z01 près de Krivoshein, Z02 près de Taisiya, Z03 près de Chernyshev),
îles de l'hémisphère sud (mois de l'été austral hors du protocole), îles de lac (G2) comptées à part.

| Glacier (nom RGI 7 ou du billet) | Région | Front (RGI 7 : lat, lon) | Billet(s) |
|---|---|---|---|
| Nizky | Nouvelle-Zemble | 75,062 ; 56,579 | 2012-04-18, 2017-05-25, 2022-09-20 |
| Vilkitsky North / South | Nouvelle-Zemble | 75,622 ; 58,306 / 75,571 ; 58,326 | 2015-12-08, 2020-06-12 |
| Sredny, Roze | Nouvelle-Zemble (mer de Kara) | 75,921 ; 65,715 / 75,986 ; 66,186 | 2011-11-04 |
| Rikeva | Nouvelle-Zemble | à localiser | 2025-11-28 (séparation peut-être après 2021 : exclue si c'est le cas) |
| Samarinbreen | Svalbard | 76,913 ; 16,29-16,38 | 2015-07-15 |
| Vasilievbreen | Svalbard | 76,84-76,85 ; 16,79-16,99 | 2014-09-04 |
| Freemanbreen | Svalbard (Barentsøya) | 78,269 ; 21,802 | 2022-09-14 |
| Coronation Glacier | Île de Baffin | 67,154 ; -64,930 (Nominatim) | 2017-01-09, 2023-10-11 (île sédimentaire : genèse S, comptée à part si elle n'est pas rocheuse) |
| Glaciers de la côte nord de la calotte de Devon (cap Caledon) | Arctique canadien | à localiser | 2018-09-04 (trois îles) |

Inclusion : île d'au moins 0,05 km², séparée (ou émergée) entre 1991 et 2021 d'après les images datées, isolée par l'eau sur au
moins deux scènes claires de 2022-2025. Chaque île garde l'identifiant de sa source et la fourchette lue.

## T2 — négatives : îles anciennes près des fronts glaciaires

Mêmes régions que T1. Îles fermées du trait de côte OpenStreetMap (requête Overpass `natural=coastline` fermée ou
`place=island|islet`) d'au moins 0,05 km² et à moins de 10 km du front d'un glacier marin de RGI 7 (`term_type = 1`), tirées
au hasard avec la graine 20261114 ; gardées si elles sont isolées sur une scène TM de 1984-1990 et sur une scène de 2022-2025 ;
au moins 15 négatives.

## T3 — précision en criblage

Région : les côtes à glaciers marins de l'île du Nord de la Nouvelle-Zemble (cellules de 30 km de la grille EPSG:3413 dont le
carré touche à moins de 2 km un front RGI 7 de `term_type = 1` entre 73,5° N et 77° N, 50° E et 70° E), jamais calculées par le
projet. Toutes les candidates de v0.8.0 sont lues (échantillon aléatoire de 60, graine 20261114, si elles sont plus nombreuses).

## Amendement 1 (14 novembre 2026, avant toute lecture d'image des sites du test et avant tout calcul de v0.8 hors des données de développement)

Recherche des sources de T1 faite le 14 novembre (moteur de recherche du blog « From a Glacier's Perspective », liste
récapitulative du blog du 20 octobre 2017, pages d'étiquettes du blog, presse sur les îles de la Flotte du Nord russe) :

| Réf. | Île publiée | Source | Décision avant lecture |
|---|---|---|---|
| T1-01 | Vilkitskogo Sud : île « au centre du glacier », découverte avant 2015 | Pelto 2015-12-08 ; 2020-06-12 | retenue |
| T1-02 | Vilkitskogo Sud : seconde île, front posé dessus en 2015, quittée en 2020 | Pelto 2020-06-12 | retenue |
| T1-03 | Sredniy : île découverte entre 2006 et 2011 (flèche rouge) | Pelto 2011-11-04 | retenue |
| T1-04 | Rikeva, point A : front posé sur l'île en 2018, quittée en 2025 | Pelto 2025-11-28 | exclue à la lecture si la séparation est postérieure à 2021 |
| T1-05 à T1-07 | Cap Caledon (calotte de Devon) : trois pointes rocheuses reliées en 2000-2002, îles en 2017 | Pelto 2018-09-04 | retenues |
| T1-08 | Vasilievbreen : Fallknatten, nunatak de 1990 au front en 2014, île en 2017 | Pelto 2014-09-04 ; 2017-10-20 | retenue |
| T1-09 | Vasilievbreen : île « sur le point d'être libérée » en 2017 | Pelto 2017-10-20 | exclue à la lecture si non séparée avant 2022 |
| T1-10 | Samarinbreen : île nouvelle (flèche rouge, TopoSvalbard 2012) | Pelto 2015-07-15 | retenue |
| T1-11 | Freemanbreen, point D : front posé sur l'île en 2010, quittée en 2013 | Pelto 2022-09-14 | retenue |
| T1-12 | Krayniy : île nouvelle (flèche rouge en haut à droite) | Pelto 2016-04-28 ; 2017-10-20 | exclue si à moins de 2 km de Z02 |
| T1-13 | Krivosheina, point A | Pelto 2013-04-02 ; 2017-10-20 | exclue si à moins de 2 km de Z01 |
| T1-14 | Baie de Vize : îles signalées par la Flotte du Nord (900 à 54 500 m²) | presse, octobre 2019 | seulement celles d'au moins 0,05 km² |
| hors décompte | Coronation (Baffin) : île de sable et de cailloux au front, 0,25 km² | Pelto 2017-01-09 ; 2023-10-11 | genèse S, comptée à part |
| exclues | Nizkiy (île de lac), Kropotkina (île de lac), Chernysheva (Z03), Hall et Littrow (Z05) | | déjà au catalogue ou îles de lac |

Le nombre d'îles éligibles hors du Groenland et jamais utilisées par le projet est inférieur à 15. **Le minimum de T1
passe de 15 à 10 positives** ; le critère de rappel reste 80 %. Si moins de 10 positives restent après lecture, T1 est
rapporté sans verdict (non concluant) et v0.8.0 ne peut pas être déclarée validée. Les îles retenues gardent leur
référence ci-dessus. Détection : une île de statut candidate (née, révélée, contact_glace, à vérifier, nouvelle tardive) à
moins de 500 m + rayon équivalent du point lu ; « attenante » comptée dans un second décompte seulement. Fenêtre de calcul
centrée sur le point lu, comme au développement (côté 6 km au moins, 3 √aire km au-delà ; mois de début 8 au-delà de
70° N, 7 sinon).
