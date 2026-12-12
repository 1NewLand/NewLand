# NewLand v0.7.0 — résultats du criblage du Groenland

> **Rectificatif (version 0.12.0, 6 décembre 2026).** Journal conservé tel quel. Les corrections faites depuis (TN-0110 retirée, coordonnées de TN-0089, datation de TN-0112, régions de TN-0112 et TN-0118, où « glacier Sermersuaq » était le nom groenlandais de l'inlandsis dans OpenStreetMap) sont décrites dans `validation/v012/VERIFICATIONS_2026-12-06.md` et `CHANGELOG.md`.

Résultats de la méthode gelée le 10 novembre 2026 (protocole : `protocol/PROTOCOLE.md`, entrées v0.7.0). Les nombres ci-dessous sont recalculés par `tools/v07_report.py` à partir des sorties.

## Couverture

Tuiles calculées : **565 sur 570** (455 fines, 115 larges), dont 34 en sous-tuiles après un dépassement de mémoire ; tuiles partielles (une sous-tuile au moins manquante, îles des parties calculées incluses) : 5 ; non calculées : 0. Détail : `data/v07/tiles_v07.csv`.

Îles vues en 2022-2025 dans la zone de contact glace-océan : 3083. Statuts : preexistante 1468, reference_indeterminee 823, revelee 303, lecture_insuffisante 193, contact_glace 137, nouvelle_tardive 121, nee 38.

Candidates : 599 (P1 193, P2 285, P3 121). Triage de vérification : aucun 216, pont_de_roche_seulement 189, glace_flottante_probable 156, melange_probable 38.

## Validation externe pré-enregistrée

Décompte strict, tel que pré-enregistré : rappel sur les îles publiées séparées en 1991 ou après **16/26** (IC de Wilson à 95 % : 0.425 à 0.776) ; îles publiées formées avant 1985 non candidates **5/7**. Critère (au moins 21/26 et 6/7) : **non atteint**.

Décompte après relecture des désaccords sur images (prévu par le protocole, non aveugle) : rappel 16/25, négatives correctes 6/7. Détail dans la colonne « Relecture ».

| Île | Jeu | Couverte | Trouvée | Statut v0.7 | Séparation auto | Date publiée | Relecture |
|---|---|---|---|---|---|---|---|
| Z08 | P | oui | oui | revelee | 2008-2017 | 2013-2015 |  |
| Z09 | P | oui | oui | revelee | 2008-2017 | 2013-2015 |  |
| Z21 | P | oui | oui | revelee | 1996-2007 | 2005-2005 |  |
| Z22 | P | oui | oui | preexistante | 1991-2002 | 2005-2005 | positive classée préexistante : en 1989 et 1994 la langue du glacier touche le flanc nord-est de l'île, isolée en 2014 ; la date publiée (2005) est cohérente, la méthode a manqué le lien (pas de pont au test D10) |
| Z23 | P | oui | non | — | — | 2017-2017 | positive sans île détectée : rocher allongé collé au flanc ouest du glacier de 1989 à 2014, encore bordé de mélange dense ou de glace à l'est en 2023 ; en 2022-2025 son emprise se fond dans celle de la glace voisine (D6), d'où l'absence d'île |
| Z24 | P | oui | oui | revelee | 2008-2017 | 2014-2014 |  |
| Z25 | P | oui | oui | revelee | 1996-2007 | 2003-2003 |  |
| Z26 | P | oui | non | — | — | 2014-2014 |  |
| Z30 | P | oui | oui | revelee | 2003-2017 | 2009-2010 |  |
| Z33 | P | oui | oui | revelee | 1996-2007 | 2006-2007 |  |
| K11 | P | oui | oui | revelee | 2003-2017 | 2008-2008 |  |
| K12 | P | oui | oui | contact_glace | 1996-2007 | 2007-2007 |  |
| K13 | P | oui | oui | revelee | 2018-2025 | 2016-2016 |  |
| K14 | P | oui | non | — | — | 2012-2012 | positive sans île détectée : terre montagneuse découpée de chenaux pris dans la glace (glace de glacier ou banquise côtière) en 1987, 1995 et 2023 ; son emprise se fond dans les terres voisines ; vignettes intermédiaires manquantes |
| K15 | P | oui | non | — | — | 2012-2012 | positive sans île détectée : île prise dans la glace de 1988 à 2014 ; en 2019 de l'eau la borde au sud et à l'est mais une glace à bandes d'écoulement (langue de glacier ou glace côtière) la touche encore à l'ouest, glace de mer en 2023 : son emprise se fond dans la glace voisine (D6) ; on ne peut pas dire si la liste ou la méthode est en défaut |
| K16 | P | oui | non | — | — | 2012-2012 | positive sans île détectée : la glace de Zachariae Isstrøm, à bandes d'écoulement, longe encore tout le flanc ouest de l'île en 2019 et 2023 (eau seulement à l'est) ; selon les définitions du protocole (la glace flottante d'une langue relie), l'île n'est pas encore isolée, et son emprise se fond dans celle de la glace (D6) ; la liste la date de 2012 en traitant sans doute la langue comme de l'eau |
| K17 | P | oui | non | — | — | 2012-2012 | positive sans île détectée : grande île prise dans la langue flottante de Zachariae Isstrøm en 2006, entourée de glace de mer et de chenaux en 2014-2023 ; mécanisme probable : le masque d'eau du MNT, antérieur au recul de la langue, classe ces surfaces hors de l'eau, si bien que la glace de mer y compte comme glace posée et que l'emprise de l'île se fond dans la glace (D2, D6) |
| K26 | P | oui | non | — | — | 2014-2015 | positive sans île détectée : terre à calotte de glace contiguë au glacier voisin en 1985-2000 et encore en 2019 ; son emprise se fond dans celle de la glace (D6) ; vignettes 2016 et 2023 en échec |
| K28 | P | oui | oui | revelee | 1996-2007 | 2003-2004 |  |
| K29 | P | oui | oui | revelee | 1996-2007 | 2004-2004 |  |
| ZH01 | P | oui | non | — | — | 2013-2013 | positive sans île détectée : au point publié on voit de la glace de glacier en 2019 et 2023 et aucune île ; la candidate la plus proche (V7N73470W055470, 1,8 km² à 1,4 km) est une crête encore au contact de la glace en 2024-2025 ; position publiée ou séparation à vérifier |
| ZH02 | P | oui | non | — | — | 2019-2019 | positive sans île détectée (248 km²) : à l'échelle de la vignette (36 km), la glace occupe encore l'ouest en 2019 et 2023 et la séparation publiée (2019) n'est pas lisible ; la passe large a trouvé une île « révélée » de 79,6 km² à 7 km du point publié, peut-être une partie de ZH02 |
| ZH03 | P | oui | oui | revelee | 2003-2025 | 2019-2019 |  |
| ZH04 | P | oui | oui | contact_glace | 1991-2002 | 1997-1997 |  |
| ZH05 | P | oui | oui | contact_glace | 1996-2007 | 2001-2001 |  |
| ZH06 | P | oui | oui | revelee | 2013-2021 | 2021-2021 |  |
| Z12 | N | oui | oui | preexistante | — | -1972 |  |
| Z15 | N2 | oui | oui | contact_glace | 2008-2017 | 1976-1985 |  |
| Z16 | N | oui | oui | preexistante | — | 1963-1976 |  |
| Z18 | N2 | oui | oui | preexistante | 1991-2002 | -1985 |  |
| Z20 | N2 | oui | oui | revelee | 2008-2017 | -1985 | négative N2 classée « révélée » : sur les images, la glace qui entoure l'île à l'est est continue avec la glace du continent en 1989-2000 et ne l'est plus en 2014 ; selon les définitions du protocole (lien par glace posée), l'île est révélée entre 2000 et 2014, ce qui contredit la date publiée (avant 1985) |
| Z27 | N | oui | oui | preexistante | 1991-2002 | -1973 |  |
| Z32 | N | oui | oui | preexistante | 1991-2002 | -1972 |  |

## Vérification visuelle des candidates

Lecteur 1 (l'auteur des calculs, non aveugle), sur des séries datées Landsat et Sentinel-2. Une île est confirmée si elle est isolée sur les deux scènes claires les plus récentes (V1) et reliée à un glacier, ou sous sa glace, sur la première scène claire (V2) ; la date est la fourchette entre la dernière scène reliée et la première scène isolée (V3). Sinon elle reste « à vérifier » (niveau C) et n'entre pas au catalogue.

| Classe | Candidates | Lues | Confirmées | Rejetées | À vérifier | Non lues |
|---|---|---|---|---|---|---|
| sans signal (toutes à lire) | 216 | 201 | 30 | 133 | 38 | 15 |
| signalées (échantillon aléatoire) | 383 | 27 | 0 | 21 | 6 | 356 |

Précision des candidates sans signal (confirmées / lues) : 30/201 = 15 % (IC de Wilson : 11 % à 21 %).
 Candidates signalées : 0/27 confirmées dans l'échantillon (IC : 0 % à 12 %), soit au plus environ 48 îles nouvelles attendues parmi les 383 signalées.


### Îles nouvelles confirmées et ajoutées au catalogue

| Identifiant | Île v0.7 | Lieu | Surface (km²) | Séparation lue | Nouveauté | Premières traces trouvées |
|---|---|---|---|---|---|---|
| TN-0111 | V7N64465W040446 (64.4646, -40.4462) | Groenland (sud-est, archipel Søren Norby) | 0.092 | 2004-2017 | first_scientific_report | côte fermée sans nom (chemin 984998651, créé le 20 septembre 2021) ; relations voisines : île Tsikiviitsor (r10780832), archipel Søren Norby |
| TN-0112 | V7N74817W056635 (74.8170, -56.6346) | Groenland (baie de Melville, glacier Sermersuaq) | 0.085 | 1992-2000 | first_scientific_report | côte fermée sans nom (chemin 878948649, créé le 29 novembre 2020) |
| TN-0113 | V7N73519W055500 (73.5194, -55.4998) | Groenland (nord-ouest, baie Kangerlussuaq) | 3.44 | 1996-2004 | first_scientific_report | côte fermée sans nom de 4,27 km² (chemin 878948639, créé le 29 novembre 2020, source PGS) |
| TN-0114 | V7N67816W032557 (67.8160, -32.5572) | Groenland (est, Nordre Parallelgletsjer) | 0.102 | 2000-2016 | first_scientific_report | côte fermée sans nom (chemin 1469405347, créé le 22 janvier 2026) |
| TN-0115 | V7N76204W061000 (76.2038, -60.9996) | Groenland (nord-ouest, Qimusseriarsuaq, Rink Gletscher) | 0.169 | 1985-2001 | known | côte fermée sans nom (chemin 29209289, créé le 23 décembre 2008 depuis le trait de côte PGS, révisé en 2019) |
| TN-0116 | V7N61440W042578 (61.4400, -42.5777) | Groenland (sud-est, baie Isortoq) | 0.092 | 2001-2015 | first_scientific_report | côte fermée sans nom (chemin 705889695, créé le 20 juillet 2019) |
| TN-0117 | V7N61446W042577 (61.4458, -42.5769) | Groenland (sud-est, baie Isortoq) | 0.102 | 1999-2019 | first_scientific_report | côte fermée sans nom de 0,094 km² (chemin 705889694, créé le 20 juillet 2019) |
| TN-0118 | V7N76217W066626 (76.2169, -66.6259) | Groenland (nord-ouest, De Dødes Fjord, glacier Sermersuaq) | 0.142 | 2013-2019 | first_scientific_report | côte fermée sans nom de 0,166 km² (chemin 1171880877, créé le 12 mai 2023) |
| TN-0119 | V7N60119W043366 (60.1193, -43.3659) | Groenland (sud, détroit Ikerasassuaq / Prins Christian Sund, glacier Sermeq Kujalleq) | 0.129 | 2014-2019 | known | côte fermée sans nom de 0,099 km² (chemin 1154849198, créé le 16 mars 2023) |
| TN-0120 | V7N61034W046749 (61.0335, -46.7488) | Groenland (sud, baie Qalerallit Imaa, glacier Qalerallit Sermiat) | 0.084 | 2014-2019 | first_scientific_report | côte fermée sans nom de 0,087 km² (chemin 939243932, créé le 5 mai 2021) |
| TN-0121 | V7N79104W019193 (79.1042, -19.1933) | Groenland (nord-est, front de Zachariae Isstrøm) | 0.185 | 2000-2019 | first_scientific_report | îlot (place=islet) de 0,198 km², côte fermée sans nom (chemin 657287297, créé le 23 décembre 2018) |
| TN-0122 | V7N79109W019202 (79.1094, -19.2018) | Groenland (nord-est, front de Zachariae Isstrøm) | 0.173 | 2014-2019 | first_scientific_report | îlot (place=islet) de 0,235 km², côte fermée sans nom (chemin 657287298, créé le 23 décembre 2018) |
| TN-0123 | V7N78990W019193 (78.9898, -19.1929) | Groenland (nord-est, Zachariae Isstrøm, îles Achton Friis) | 0.051 | 2014-2019 | first_scientific_report | côte fermée sans nom de 0,050 km² (chemin 1153378833, créé le 11 mars 2023), dans l'emprise de l'archipel Achton Friis |
| TN-0124 | V7N78732W020781 (78.7322, -20.7814) | Groenland (nord-est, Zachariae Isstrøm, à 5 km au sud de Z08) | 7.748 | 2014-2020 | first_scientific_report | île (place=island) de 9,17 km², côte fermée sans nom (chemin 657202127, créé le 23 décembre 2018) |
| TN-0125 | V7N76250W066820 (76.2503, -66.8195) | Groenland (nord-ouest, De Dødes Fjord) | 0.205 | 2013-2020 | first_scientific_report | côte fermée sans nom de 0,220 km² (chemin 1171880879, créé le 12 mai 2023) |

### Îles déjà publiées confirmées par la lecture

| Île v0.7 | Surface (km²) | Séparation lue | Notes |
|---|---|---|---|
| V7N75303W058316 | 15.09 | 2014-2019 | île publiée déjà au catalogue (Z24, Tugtuligssûp, TN-0024, séparation publiée 2014) ; glace de glacier contre le flanc est en 1989 et 2014, île entourée de mélange en 2019 et 2023 avec un reste de gla |
| V7N75099W058038 | 6.264 | 2000-2014 | île publiée déjà au catalogue (Z20, Red Head, TN-0020) et négative N2 de la validation (formée avant 1985 selon la liste publiée) ; sur les images, la glace qui l'entoure à l'est est continue avec la  |
| V7N81762W014632 | 2.945 | 1988-2020 | île publiée déjà au catalogue (K13, TN-0038, séparation publiée 2016) ; eau libre au sud et à l'est en 2019, mais glace au contact au nord et à l'ouest en 2019 et 2023 ; isolement non établi à cette r |
| V7N63760W040569 | 2.066 | 2003-2019 | île publiée déjà au catalogue (K28, TN-0045, séparation publiée 2003-2004) ; à l'échelle de la vignette (4 km), le mélange et le front du glacier au sud empêchent de trancher l'isolement en 2015 et 20 |
| V7N75080W058063 | 1.776 | 1994-2019 | île publiée déjà au catalogue (Z21, TN-0021, séparation publiée 2005) ; île allongée séparée de la côte par un chenal étroit en 2019 et 2023 ; lecture cohérente avec la date publiée (scènes 2000-2016  |
| V7N81467W026659 | 1.344 | 2006-2016 | île publiée déjà au catalogue (K11, TN-0036, séparation publiée 2008) ; lecture cohérente |
| V7N64520W040255 | 0.672 | 2015-2019 | île publiée déjà au catalogue (K27, TN-0044, séparation publiée 2017) ; lecture cohérente |
| V7N78782W020764 | 1.693 | 2006-2020 | île publiée déjà au catalogue (Z08, TN-0008, séparation publiée 2013-2015) ; une seule scène lisible (2006 : crêtes rocheuses dans la glace), les autres en échec ; série r : eau et floes tout autour e |
| V7N76253W061993 | 0.59 | 1998-2013 | île publiée déjà au catalogue (Z30, TN-0030, séparation publiée 2009-2010) ; lecture cohérente |
| V7N76526W022348 | 0.334 | 2005-2019 | île publiée déjà au catalogue (ZH03, TN-0082, séparation publiée 2019) ; chenal d'eau entre l'île et le glacier en 2019 ; lecture cohérente |
| V7N74726W056537 | 0.108 | 1992-2019 | île déjà au catalogue (P_MB01, TN-0089, séparation 2012-2014) ; lecture cohérente (scènes 2002 et 2014 en échec) |
| V7N71485W021861 | 13.275 | 1996-2015 | île publiée déjà au catalogue (Z10, île Warming / Uunartoq Qeqertaq, TN-0010, séparation publiée 2004-2005) ; lecture cohérente |
| V7N68051W032044 | 2.891 | 2013-2019 | île publiée déjà au catalogue (Z11, Kap Deichmann, TN-0011, séparation publiée 2016-2017) ; lecture cohérente |
| V7N74781W057126 | 4.612 | 1985-2019 | île publiée déjà au catalogue (Z19, Kiataussaptimilia, TN-0019, séparation publiée 1984-1985, hors validation) ; la glace au contact en septembre 1985 suggère une séparation un peu plus tardive que la |
| V7N81464W026504 | 2.165 | 1988-2019 | île publiée déjà au catalogue (K12, TN-0037, séparation publiée 2007) ; eau libre en 2019, glace de mer en 2023 : seconde scène récente en eau libre nécessaire ; série r : eau semée de floes en 2019,  |

### À vérifier (niveau C, hors catalogue) : 44

| Île v0.7 | Surface (km²) | Statut v0.7 | Raison |
|---|---|---|---|
| V7N79606W019563 | 0.052 | revelee | même secteur que la précédente |
| V7N68411W029256 | 0.209 | revelee | île non visible à cette échelle ; zoom 1,6 km : pas d’île nette à la position |
| V7N82075W054467 | 0.402 | nouvelle_tardive | pas d'île nette ; aucune scène avant 2000 |
| V7N63215W050091 | 0.273 | nee | banc sédimentaire apparu vers 2015-2020 (genèse S possible) ; vérifier s'il s'agit d'un estran découvert à marée basse ; zoom Sentinel-2 : plaine de delta apparue entre 2015 et 2019 (lac qui baisse ou delta qui avance),  |
| V7N63218W050106 | 0.113 | nee | même système de bancs que V7N63215W050091 ; marée à vérifier |
| V7N80850W063389 | 0.531 | nouvelle_tardive | flèche ou îlot côtier ; aucune scène avant 2002 |
| V7N62336W042537 | 3.054 | revelee | rocher au front d’un glacier en 2019 et 2023 ; aucune scène TM lisible ; fz : front de glacier qui va et vient au bord sud-ouest de l'île : glace de glacier au contact en 1999, mélange de 2002 à 2015, glace de glacier ou |
| V7N66294W037749 | 1.042 | contact_glace | île dans le mélange en 2019 et 2023 ; scène de 1986 enneigée ; fz : seule la scène 2023 est lisible (rocher dans le mélange près de la côte) ; scènes 1986 et 2019 en échec ; série r : île séparée d'une grande terre au su |
| V7N76263W066050 | 0.143 | revelee | confiance moyenne : la scène 2013 est ambiguë et celle de 2019 n’a pas pu être lue ; contradiction : île dans le trait de côte PGS (vers 2000, chemin OSM 29209276) alors que la scène de 1998 montre un contact de glace ;  |
| V7N80311W016329 | 0.116 | revelee | île en eau libre en 2021-2023 ; pas de scène TM 1984-1990 ; f2 : île prise dans la glace en 2014, en eau libre en 2021 ; aucune scène ancienne lisible |
| V7N80307W016362 | 0.07 | revelee | îles en eau libre en 2021-2023 ; pas de scène TM 1984-1990 ; f2 : en 1991 le lien avec la côte passe par de la glace (banquise ?) ; séparé par l’eau en 2021-2023 |
| V7N80306W016282 | 0.058 | revelee | îlot en eau libre en 2021-2023 ; pas de scène TM 1984-1990 ; f2 : seule la scène de 2021 est lisible |
| V7N76332W064173 | 0.306 | revelee | échantillon triage pont_de_roche : île dans la banquise en 2019-2023, pas de scène ancienne |
| V7N71497W021796 | 3.394 | revelee | échantillon triage pont_de_roche : terre découpée de fjords, isolement non établi |
| V7N82555W045814 | 0.059 | nouvelle_tardive | échantillon triage glace_flottante : aucune image lisible |
| V7N73580W055708 | 4.382 | contact_glace | échantillon triage melange : en 1985 le bord est de l’île touche un front de glacier, en 2019 l’eau l’en sépare ; île détachée possible, à dater ; série 6 dates : glacier au contact du flanc est en 1985 et 1992, eau en 2 |
| V7N81305W061871 | 1.717 | contact_glace | échantillon triage melange : île dans la banquise en 2019-2023, pas de scène ancienne |
| V7N67665W032820 | 0.078 | contact_glace | échantillon triage melange : petit rocher dans la glace en 1985, glace fragmentée en 2019 |
| V7N78763W020703 | 0.519 | revelee | île rocheuse entourée de glace de mer ou de glace flottante en 2019 et 2023 (pas d'eau libre) ; glace au contact à l'ouest en 1987 sans pouvoir dire si elle était posée ; à 2,4 km de Z08 ; série r : eau libre tout autour |
| V7N78771W020854 | 3.721 | revelee | île publiée déjà au catalogue (Z09, TN-0009, séparation publiée 2013-2015) ; glace de mer et mélange autour en 2019 et 2023 ; isolement en eau libre non vu ; série r : eau à l'est en 2019 seulement, glace de mer en 2022  |
| V7N73470W055470 | 1.836 | revelee | crête rocheuse allongée au flanc du glacier : glace au contact sur le flanc nord-est en 2019 et 2023 (front ou mélange dense) ; isolement non établi ; à 1,4 km de ZH01 et 5,5 km de TN-0113 ; série r : eau semée de floes  |
| V7N77680W066243 | 0.102 | revelee | îlot rocheux arrondi entouré de mélange ou de glace de mer en 2019 et 2023 (pas d'eau libre) ; glace partout en 1993 et 2002 sans pouvoir dire si c'était un glacier ou de la banquise ; série r : eau libre autour en 2020  |
| V7N68235W030702 | 0.054 | revelee | glaces flottantes sur l'eau au point de 1988 à 2013 ; en 2023 objet ambigu au bord d'une côte enneigée ; scène 2019 en échec ; lecture impossible à cette échelle |
| V7N67286W033411 | 9.217 | contact_glace | masse couverte de glace avec affleurements, contiguë à une grande surface de glace au sud-ouest en 1985 et 2023 (calotte, glacier ou glace côtière ?) ; eau libre seulement au nord-est en 2023 ; scène 2019 en échec ; séri |
| V7N78674W020891 | 3.832 | contact_glace | île entourée de fragments de glace flottante et de chenaux d'eau en 2019 et 2023 ; scène 1988 en échec, lien de référence inconnu ; série r : V1 satisfaite (2020, 2021) mais aucune scène TM 1984-1990 disponible au point  |
| V7N63930W040694 | 1.475 | contact_glace | île en eau libre et mélange en 2019 et 2023 ; scène 1986 en échec, lien de référence inconnu ; série r : île en eau libre et floes en 2020-2024, glace de glacier ou gros iceberg au sud-est en 2021 ; la scène de référence |
| V7N78884W017977 | 0.665 | contact_glace | seule la scène 1988 est lisible (île dans une glace uniforme, banquise côtière probable) ; scènes récentes en échec |
| V7N67401W033285 | 0.373 | contact_glace | îlot enneigé à bord rocheux dans le mélange en 2019, sur une masse de glace en 2023 (glacier ou glace de mer ?) ; scène 1985 en échec |
| V7N67386W033303 | 0.262 | contact_glace | rocher au bord d'une masse de glace en 1985 (front du glacier Kangerlussuaq de l'est, ou glace côtière ?), dans le mélange en 2019 ; scènes 2023-2025 absentes ; à 5 km de K26 |
| V7N79313W019145 | 0.227 | contact_glace | seule la scène 1987 est lisible (île dans la glace) ; scènes récentes en échec |
| V7N78889W019147 | 0.216 | contact_glace | île dans la glace de mer et des chenaux en 2019 et 2023 ; scène 1988 en échec, lien de référence inconnu |
| V7N65030W041009 | 0.184 | contact_glace | rocher au bord d'une masse de glace texturée en 1985 (front de glacier ou mélange ?), en eau libre et floes en 2019 ; série décennale nécessaire pour trancher |
| V7N78854W019177 | 0.077 | contact_glace | îlot dans l'eau et la glace de mer en 2019 et 2023 ; scène 1988 en échec, lien de référence inconnu |
| V7N76620W022365 | 0.109 | revelee | îlot rocheux déjà visible en 1988 et 1994, bordé de glace à l'ouest (glacier ou banquise ?) ; en eau libre en 2023 ; scènes 2001 et 2019 en échec ; lien de référence non tranché |
| V7N76700W022991 | 0.063 | revelee | cordon très étroit (moraine ou flèche ?) parallèle à la côte, entouré d'eau et de floes en 2023 ; glace au point en 1988 et 2001 (glacier ou banquise ?) ; genèse et date non établies |
| V7N65909W038367 | 5.563 | contact_glace | île rocheuse séparée de la côte par un chenal, dans l'eau et le mélange en 2016 et 2023 ; scènes 1985 et 1992 en échec : lien de référence inconnu |
| V7N76746W022212 | 0.95 | revelee | île publiée déjà au catalogue (ZH06, TN-0085, séparation publiée 2021) ; isolée en eau libre en 2023, mais une seule scène récente lisible (2019 en échec) |
| V7N81787W032437 | 1.091 | contact_glace | île arrondie dans la glace de mer côtière (2019) puis dans des floes (2023) ; scènes 1988-2014 en échec : lien de référence inconnu |
| V7N76725W022106 | 1.665 | contact_glace | île publiée déjà au catalogue (ZH05, TN-0084, séparation publiée 2001) ; en eau libre en 2019 et 2023 ; en 1988 la glace qui l'entoure ressemble à de la banquise, sans pouvoir l'exclure d'une langue de glacier (V2 non tr |
| V7N79874W020151 | 0.183 | contact_glace | île en eau libre et floes de 2019 à 2024 (V1 satisfaite) ; scène de référence 1987 en échec : lien de référence inconnu (V2) |
| V7N81905W031806 | 0.077 | contact_glace | îlot avec une glace lisse au sud-est en 2014 (glace de mer ou langue ?), dans des floes en 2023 ; scènes de référence illisibles : lien inconnu |
| V7N81888W032009 | 0.055 | contact_glace | îlot de même forme de 2006 à 2023, dans la glace de mer ; scènes 1988 et 1993 saturées (blanches) : lien de référence inconnu |
| V7N75549W058389 | 0.212 | contact_glace | île de même forme en 1989 et 2019-2023 ; glace lisse au contact du flanc est en 1989 (glacier ou banquise ?) ; dans le mélange en 2019 et 2023 ; scènes 1992-2014 en échec |
| V7N72879W054402 | 0.251 | revelee | secteur d'Upernavik Isstrøm (comme TN-0107 à TN-0110) : île en eau et floes en 2023 ; scènes 1992, 2015 et 2019 en échec : une seule scène récente lisible (V1) |

## Restant à faire

Candidates sans signal non lues : 15.

| Île v0.7 | Tuile | Surface (km²) | Statut v0.7 | Priorité | Catalogue |
|---|---|---|---|---|---|
| V7N72785W054361 | F-330,-1860~b | 0.466 | revelee | P1 | K01 TN-0035 (48 m) |
| V7N78280W019571 | F540,-1170~c | 45.502 | contact_glace | P2 |  |
| V7N78301W019250 | F540,-1170~c | 28.961 | contact_glace | P2 |  |
| V7N78212W019455 | F540,-1170~a | 11.803 | contact_glace | P2 |  |
| V7N66856W033935 | F480,-2520~c~d | 6.141 | contact_glace | P2 |  |
| V7N72795W054475 | F-330,-1860~b | 3.516 | contact_glace | P2 | W04 TN-0107 (659 m) |
| V7N78338W019148 | F540,-1170~c | 3.136 | contact_glace | P2 |  |
| V7N72776W054466 | F-330,-1860~b | 2.772 | contact_glace | P2 | W06 TN-0108 (457 m) |
| V7N78257W019804 | F540,-1170~c | 1.315 | contact_glace | P2 |  |
| V7N78306W019025 | F540,-1170~d | 0.768 | contact_glace | P2 |  |
| V7N78201W019851 | F540,-1170~a | 0.371 | contact_glace | P2 |  |
| V7N78385W019638 | F540,-1170~c | 0.196 | contact_glace | P2 |  |
| V7N71339W021892 | F780,-1890~b | 0.101 | revelee | P2 |  |
| V7N72790W054425 | F-330,-1860~b | 0.055 | contact_glace | P2 | W05 TN-0109 (23 m) |
| V7N79982W019529 | F450,-990~b | 0.153 | nouvelle_tardive | P3 |  |

Tuiles incomplètes : 5 — F180,-2850 (partielle), F600,-2310 (partielle), F-360,-1740 (partielle), F540,-1170 (partielle), L-400,-1900 (partielle).

Ces calculs et lectures reprennent après la remise à zéro du quota Earth Engine (mode restreint depuis le 10 novembre 2026).
