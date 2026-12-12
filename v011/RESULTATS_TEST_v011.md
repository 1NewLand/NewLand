# Test de rappel v0.11.0 — journal d'exécution et résultats

Cadre : `validation/v011/CADRE_TEST_v011.md` (b617a834…), suivi sans modification.

## 1er décembre 2026 — reprise de l'environnement et lancement

- L'espace de travail cloud a été remplacé dans la nuit ; le dépôt de travail a disparu. Avant tout calcul, les fichiers
  gelés du test ont été reconstruits en rejouant, dans l'ordre, les opérations d'écriture enregistrées dans l'historique de
  la session, et chacun a été vérifié par son empreinte : `pipeline/ee/tn_v11.js` 4de066a8… (sources des fonctions
  dans la page 75e6068a…), `pipeline/js/tn_status_v11.js` c940d497…, `pipeline/ee/tn_lib.js` 62664d03… (archive
  `newland-v0.7.1.zip`), `validation/v011/reference_rappel_v011.csv` c887825b…,
  `validation/v011/reference_rappel_v011_svalbard.csv` 92fb1449…, `validation/v011/CADRE_TEST_v011.md` b617a834….
- Étage 1 : copie de travail vérifiée du code gelé v0.10.0, conservée dans le navigateur (`localStorage`
  `__tn_frozen_v010_page`, empreinte c580332f… vérifiée dans la page avant évaluation), la même que pour la phase 1 du
  test v0.10 ; elle porte aussi les fonctions de lancement (`__cellWins`, `__optsL1`, `__optsL2`, `__single`,
  `__exprWin`, `__postExpr`). Options identiques à la phase 1 : `t2` non fixé, mois et projection par groupe.
- Fenêtres (§4 du cadre) : niveau 1 = cellule ± 4 km, niveau 2 = cellule ± 45 km ; noyau = cellule ± 4 km dans les deux
  cas. 28 tâches (14 cellules × 2 niveaux) lancées le 1er décembre entre 9 h 17 et 9 h 21 UTC vers `tn/v011test/`
  (`v011test_<i>_<j>_L1`, `_L2`). Repli à 60 m prévu seulement pour une cellule dont le niveau 1 échoue.

## 1er décembre, 12 h 45 (Paris) — premières cellules

État de l'étage 1 à 11 h 45 UTC : 4 tâches terminées (niveau 1 de (-69, 27), (-80, 33), (-80, 37), (-78, 76)), 2 en
cours ((-82, 36) depuis 11 h 02, (-88, 51) depuis 10 h 27), 22 en attente ; les tâches passent une à une ou deux à deux.

Classe de produit de l'étage 1 (`TNS.productClass(TNS.status10(...))`, copie de page vérifiée) : sont « candidates » les
objets en `nouvelle`, `nouvelle_recente`, `en_formation` ou `lacustre` ; les autres (`hors_produit`) ne vont pas à
l'étage 2 (§4 du cadre). Doublons des passes A et B fusionnés (centres à moins de 50 m).

| Cellule | Objets | Candidates |
|---|---|---|
| (-69, 27) Digitise | 4 | 0 |
| (-80, 33) Todorova | 12 | 0 |
| (-80, 37) Alabak | 28 | 15 (`nouvelle_recente` 1, `en_formation` 14) |
| (-78, 76) Simeonov | 57 | 6 (`en_formation`) |

Observation provisoire (l'appariement définitif se fera sur l'ensemble, §3) : aucun objet de l'étage 1 à moins de 4 km
de Digitise ni de 2,5 km de Todorova ; Alabak correspond à un objet `nouvelle_recente` de 0,63 km² (81 m) ; Simeonov
correspond à un objet de 0,14 km² vu par l'étage 1 mais classé `pont_roche` (hors produit), donc non transmis à
l'étage 2. Étage 2 lancé sur les 21 candidates de (-80, 37) et (-78, 76) : lot `tn/v011test/s2_c0`.

## 1er décembre, 15 h 50 (Paris)

Étage 1 à 14 h 48 UTC : 6 tâches terminées, 1 en échec (niveau 1 de (-82, 36), Belogushev : « out of memory » après
48 min), 2 en cours, 19 en attente. Repli du cadre lancé pour (-82, 36) : niveau 1 à 60 m, 0,5 km² minimum
(`v011test_m82_36_L1_60m`), mêmes fenêtre et noyau.

| Cellule | Objets | Candidates |
|---|---|---|
| (-89, 51) Tatul | 64 | 23 (`nouvelle_recente` 14, `en_formation` 9) |
| (-81, 38) Komuniga, Baurene | 30 | 13 (`nouvelle_recente` 7, `en_formation` 6) |

Étage 2 : lots `s2_c1` (30) et `s2_c2` (5) ; une candidate de plus de 5 km² garde le statut de l'étage 1.
Observation provisoire : Tatul ↔ objet `nouvelle_recente` de 0,051 km² (33 m) ; Komuniga (secondaire) ↔ objet
`nouvelle_recente` de 1,0 km² (18 m) ; Baurene (secondaire) ↔ objet de 0,30 km² classé `preexistante` (hors produit).

## 1er décembre, 18 h 55 (Paris)

Étage 1 à 17 h 51 UTC : 7 tâches terminées, 1 en échec (repli lancé), 2 en cours, 19 en attente. Le niveau 1 de
(-88, 51) (Tirizis) en est à sa troisième tentative (relances automatiques d'Earth Engine) ; s'il échoue, repli à 60 m.

| Cellule | Objets | Candidates |
|---|---|---|
| (-83, 39) Moot Point | 37 | 20 (`nouvelle_recente`) |

Étage 2 : lot `s2_c3` (19) ; une candidate de plus de 5 km² garde le statut de l'étage 1. Les lots `s2_c0` à `s2_c2`
attendent leur tour. Observation provisoire : aucun objet de l'étage 1 à moins de 3,0 km de Moot Point (secondaire,
coordonnées à une décimale : tolérance de 2 km).

## 1er décembre, 22 h 55 (Paris)

Étage 1 à 21 h 52 UTC : 9 tâches terminées, 3 en « échec » dont 2 sans erreur de calcul (niveaux 2 de (-69, 27) et
(-80, 37) : « Table is empty », aucun objet de 10 km² ou plus, compté comme zéro candidate), 2 en cours (niveau 1 de
(-88, 51), troisième tentative depuis 17 h 34 ; niveau 1 de (-78, 31), cinquième tentative), 15 en attente dont le repli
à 60 m de (-82, 36). Niveaux 2 de (-80, 33) et (-82, 36) : 2 et 1 objets, aucune candidate. Les lots d'étage 2
`s2_c0` à `s2_c3` attendent leur tour derrière l'étage 1.

## 2 décembre, 3 h 54 (Paris)

Lecture prévue non faite : l'ordinateur de l'auteur n'est plus relié (« not connected to the bridge »), donc le
navigateur intégré, qui porte la session Earth Engine et l'état de la page, est injoignable. Les tâches continuent côté
serveur Earth Engine ; rien n'a été lu ni lancé. Lecture suivante programmée à 8 h 37.

## 2 décembre, 8 h 17 (Paris)

Le navigateur intégré répond de nouveau, mais la session Google y est déconnectée : l'adresse de l'éditeur Earth Engine
renvoie vers le choix du compte (« Déconnecté »). La reconnexion revient à l'auteur (aucun mot de passe saisi par
l'assistant). Rien n'a été lu ni lancé ; demande de reconnexion envoyée à l'auteur.

## 2 décembre, 8 h 30 (Paris) — reprise, étage 2 des lots 0 à 3, appariement provisoire

Reconnexion de l'auteur à 8 h 19 ; la page avait été rechargée. Réinjection depuis `localStorage`, empreintes vérifiées
avant évaluation : copie de page v0.10.0 c580332f…, statut v0.10 de la page
4f63d0259cf6a9ab45596e3d081749e5a0be836841321eb382797dded5125b38 (empreinte consignée ici pour la première fois ; même
copie que pour les lectures du 1er décembre), V11 4de066a8… (sources des fonctions dans la page 75e6068a…), statut
v0.11 c940d497…. Aides du test enregistrées dans `localStorage` (`__tn_helpers2_v011test`, ccd3ea13…).

Contrôle de couverture (projections calculées par Earth Engine) : chaque point de référence est dans la fenêtre de sa
cellule, à au moins 4,1 km du bord de la fenêtre.

Étage 1 à 7 h 20 UTC : 25 tâches terminées (dont 8 niveaux 2 « Table is empty », zéro candidate), niveau 1 de (-82, 36)
remplacé par son repli à 60 m (terminé), niveau 1 de (-78, 31) (Loewe) en échec à la cinquième tentative (« Internal
error », 22 h 19 UTC) : repli G1 à 60 m lancé (`v011test_m78_31_L1_60m`). Niveau 1 de (-88, 51) (Tirizis) toujours en
cours, troisième tentative depuis le 1er décembre à 17 h 34 UTC.

| Cellule (nouvelles lectures) | Objets | Candidates |
|---|---|---|
| (-82, 36) Belogushev, repli 60 m | 5 | 2 (`nouvelle` 2,7 km², `nouvelle_recente` 3,1 km²) |
| (-78, 31) Loewe, niveau 2 | 3 | 1 (`nouvelle`, 46,9 km²) |
| (-78, 76), (-88, 51) niveaux 2 | 1 ; 2 | 0 |
| (34, -9) Kvitøyholmane | niveau 1 : 1 ; niveau 2 : vide | 1 (`en_formation`, 8,9 km²) |
| (34, -8) Austskjera | 1 ; 1 | 1 (`en_formation`, 0,21 km²) |
| (35, -12) Isisøyane, Nykomlingane | 10 ; vide | 5 (`en_formation` 4, `nouvelle` 1) |
| (36, -22) Boreholmane | 9 ; 2 | 4 + 2 (`en_formation` 5 dont 47,2, 50,0 et 27,7 km² ; `nouvelle` 1) |
| niveaux 2 de (-81, 38), (-83, 39), (-89, 51) | vides | 0 |

Étage 2, lots `s2_c0` à `s2_c3` (75 candidates, terminés entre 22 h 51 et 23 h 54 UTC le 1er décembre), statut
`TNS11.status` : 5 `nouvelle`, 14 `a_verifier` (réapparition possible 6, isolée au niveau B 3, référence faible 2,
incohérente 1, sans roche 1, référence mélangée 1), 30 écartées rattachées, 20 écartées préexistantes, 6 hors produit
(moins de 0,05 km²). Lot `s2_c4` lancé (11 candidates : repli de (-82, 36) 2, (34, -8) 1, (35, -12) 5, (36, -22) 3).
Candidates de plus de 5 km² (statut de l'étage 1 conservé) : entrent dans la liste à vérifier celles dont le statut
annonce une île nouvelle (`nouvelle` de (-78, 31) niveau 2, 46,9 km² ; `nouvelle_recente` de (-81, 38), 7,8 km², et de
(-83, 39), 5,6 km²) ; les `en_formation` (île encore rattachée : 8,9, 47,2, 50,0 et 27,7 km²) n'y entrent pas. Aucune de
ces grandes candidates n'est à moins de 5 km d'une île de référence : ce choix ne touche pas le rappel.

Appariement provisoire (§3) :

| Île de référence | Rang | Résultat | Cause ou détail |
|---|---|---|---|
| Digitise | principale | manquée, étage 1 | aucun objet à moins de 4,3 km |
| Todorova | principale | manquée, étage 1 | aucun objet à moins de 2,5 km (le plus proche : préexistant) |
| Belogushev | principale | manquée, étage 1 | niveau 1 à 30 m hors mémoire ; repli à 60 m : aucun objet à moins de 6 km |
| Alabak | principale | **retrouvée** | `a_verifier` (incohérente), centroïde à 192 m, 0,89 km² |
| Simeonov | principale | manquée, étage 1 | objet à 36 m classé `pont_roche` (hors produit) |
| Tirizis | principale | en attente | niveau 1 en cours |
| Tatul | principale | manquée, étage 2 | candidate `nouvelle_recente` 0,051 km² à 33 m ; étage 2 : 0,047 km², hors produit |
| Kvitøyholmane | principale | manquée, étage 1 | aucun objet à moins de 6 km |
| Austskjera | principale | manquée, étage 1 | objet le plus proche à 6,0 km |
| Isisøyane | principale | en attente | candidate `nouvelle` 0,76 km² à 638 m, lot `s2_c4` |
| Boreholmane | principale | en attente | candidate `nouvelle` 0,25 km² à 485 m, lot `s2_c4` |
| Komuniga | secondaire | **retrouvée** | `a_verifier` (sans roche), 8 m |
| Baurene | secondaire | manquée, étage 1 | objet à 63 m écarté préexistant |
| Moot Point | secondaire | manquée, étage 1 | objet le plus proche à 3,0 km (tolérance 2 km) |
| Loewe | secondaire | en attente | repli à 60 m du niveau 1 en cours ; niveau 2 : rien à moins de 6 km |
| Nykomlingane | secondaire | en attente | candidate `en_formation` 1,23 km² à 1,19 km, lot `s2_c4` |

Tatul : l'aire mesurée à l'étage 2 (0,047 km²) est juste sous le seuil du domaine, mais le domaine se fixe par l'aire
publiée ou par une lecture faite avant les résultats (§3) ; aucune des deux n'existe pour Tatul, qui reste au
dénominateur.

**Seuil du §5 non atteint, quel que soit le résultat des trois cellules en attente.** Rappel principal : 1 retrouvée sur
8 îles tranchées ; au mieux 4 sur 11 (36 %, intervalle de Clopper-Pearson à 95 % : 11-69 %), au pire 1 sur 11 (9 %,
0,2-41 %). Six des sept manques viennent de l'étage 1 (v0.10.0), dont cinq sans aucun objet près de l'île ; un vient du
seuil d'aire de l'étage 2. Conformément au §5, l'échec ne se corrige pas sur ces fenêtres ; le test est mené à son terme
pour les chiffres définitifs, la précision des « nouvelles » et la lecture des découvertes possibles (§6).

## 2 décembre, 9 h 50 (Paris) — règle pour le niveau 1 de (-88, 51), fixée avant tout résultat de cette cellule

Le niveau 1 de (-88, 51) (Tirizis) est « en cours » depuis le 1er décembre à 17 h 34 UTC (troisième tentative) ; sa
consommation de calcul est figée à 1 224 EECU-secondes depuis au moins 7 h 20 UTC (les autres niveaux 1 ont consommé
de 890 à 1 710 EECU-secondes au total). Règle : si ce niveau 1 à 30 m réussit avant le 2 décembre à 17 h 34 UTC (24 h
après le début de la troisième tentative), il fait foi ; s'il échoue, ou s'il tourne encore à cette heure (la tâche est
alors annulée), le repli G1 à 60 m fait foi. Le repli est lancé dès maintenant pour gagner du temps ; sa sortie ne sera
pas lue avant que la règle ait tranché.

## 2 décembre, 10 h 40 (Paris) — étage 2 du lot 4, replis, première lecture des objets hors référence

Lot `s2_c4` (11 candidates) et repli à 60 m de (-78, 31) terminés (8 h 28 et 8 h 35 UTC). Repli de (-78, 31) : 5 objets,
3 candidates (`nouvelle` 46,8 km², `en_formation` 1,40 et 0,51 km²) ; les deux petites vont au lot `s2_c5` (lancé),
la grande garde son statut de l'étage 1 et entre dans la liste. Repli à 60 m de (-88, 51) lancé selon la règle de 9 h 50.

Appariement (§3), suite :

| Île de référence | Rang | Résultat | Cause ou détail |
|---|---|---|---|
| Isisøyane | principale | **retrouvée** | `a_verifier` (chenal sous Landsat), centroïde à 580 m, 0,82 km² (tolérance 903 m) |
| Boreholmane | principale | **retrouvée** | `nouvelle` révélée 1984-1995, centroïde à 497 m, 0,24 km² (tolérance 500 m : marge de 3 m) |
| Nykomlingane | secondaire | manquée, étage 2 | candidate la plus proche écartée rattachée ; isolée au niveau B la plus proche à 2,9 km |
| Loewe | secondaire | retrouvée selon la règle, **fortuitement** | par la composante `nouvelle` de 46,8 km² (centroïde à 6,3 km, tolérance 6,8 km), qui est l'île Day (gazetier du SCAR : levée en 1936) ; Loewe elle-même (1,1 km de long) n'est pas vue : le repli à 60 m ne garde que les objets de 0,5 km² ou plus |

Rappel principal : 3 retrouvées (Alabak, Isisøyane, Boreholmane) sur 10 îles tranchées ; Tirizis en attente. Résultat
final : 3 sur 11 (27 %, Clopper-Pearson 6-61 %) ou 4 sur 11 (36 %, 11-69 %).

### Première lecture (lectrice : une IA, déclarée comme telle ; second lecteur : l'auteur, à venir)

Objets de la liste à vérifier qui ne correspondent à aucune île de référence, hors noyaux des 40 cellules de
développement (liste retrouvée dans l'historique des tâches Earth Engine de la phase 1) : 21 objets, plus un objet
écarté car situé dans le noyau de (-89, 50). Supports : vignettes Landsat 5 TM 1984-1990 (TOA, scènes les moins nuageuses)
et Sentinel-2 L1C 2022-2025 (médiane des scènes les moins nuageuses), mêmes saisons que la chaîne ; gazetier composite
du SCAR (requête WFS par emprise) ; registre des noms de lieux de l'Institut polaire norvégien (17 152 noms relus).

| Objet | Statut | Lecture | Antériorité |
|---|---|---|---|
| m89_51_L1_43 | à vérifier (référence mélangée), 0,11 km² | îlot dégagé par le recul du front de glace | **île Boatin** (BGR 2013) : « formée par le retrait de la calotte de l'île Robert pendant la première décennie du XXIe siècle », reliée par un tombolo morainique de 250 m. Île nouvelle connue, absente de la liste figée : vrai positif, pas une découverte |
| m89_51_L1_51 | nouvelle, révélée 2018-2025, 3,6 km² | promontoire rocheux relié à la calotte, aucun chenal visible | anse Coppermine (île Robert) à 108 m : presqu'île, faux positif |
| m89_51_L1_56, _52 | à vérifier (niveau B), 0,13 et 0,28 km² | roches au bord de la calotte, contact probable | îles Churicheni (cartographie britannique de 1968) et Vilare à 0,4-0,5 km ; havre Clothier à 175 m |
| m81_38_L1_15 | nouvelle_recente, 7,8 km² | île visible aux deux dates | île Chavez (1951) à 359 m : faux positif |
| m81_38_L1_26 | à vérifier (niveau B), 1,0 km² | île visible aux deux dates | île Lizard (1950) à 827 m |
| m81_38_L1_12 | à vérifier (réapparition), 0,18 km² | îlot visible aux deux dates | aucun nom à moins de 1,5 km |
| m82_36_L1_60m_0, _1 | à vérifier, 2,6 et 3,2 km² | îles de même forme aux deux dates | îles Bates et Laktionov (1959) à 0,5 km |
| m83_39_L1_14, _32, _33, _23 | nouvelle (3) / référence faible (1), 0,08-0,24 km² | îles visibles aux deux dates ; référence voilée | îles Bodloperka, Tsankov, Spatnik (BGR 2020, archipel Dannebrog) à 30-48 m ; _23 sans nom, à 634 m de Bodloperka ; aucune mention d'émergence : faux positifs probables |
| m83_39_L1_19, _30 | à vérifier (réapparition) | îles visibles aux deux dates | îles Yastreb et Pegas (BGR 2020) |
| m83_39_L1_35 | nouvelle, révélée 1984-1995, 0,65 km² | île visible aux deux dates | île Pléneau à 630 m : faux positif |
| m83_39_L1_29 | nouvelle_recente, 5,6 km² | île visible aux deux dates | île Hovgaard à 0,6-1,2 km : faux positif |
| m83_39_L1_6, _25, _15 | à vérifier | îles ou rives visibles aux deux dates | îles Cruls (0,4-0,8 km) ; île Petermann (port Circumcision à 62 m) |
| m78_31_L1_60m_0 | nouvelle, 46,8 km² (grande) | — | île Day (levée en 1936) : faux positif |
| 35_m12_L1_1 (Svalbard) | à vérifier (niveau B), 0,077 km² | terre révélée par le recul de l'Austfonna (sous la glace en 1984-1990) ; contact probable avec le front ; îlot voisin à l'est apparemment séparé | Nykomlingane (« les nouveaux venus », nommé en 2021) à 2,9 km : antériorité probable, à trancher par le second lecteur |

Bilan provisoire de la première lectrice : **aucune découverte** dans les cellules du test ; une île nouvelle connue hors
liste retrouvée (Boatin) ; précision automatique des « nouvelles » : 1 vraie (Boreholmane) sur 9 (11 %), à confirmer par
le second lecteur. Les faux positifs viennent surtout de références 1984-1990 voilées (archipel Dannebrog, Pléneau,
Hovgaard) et de grandes îles anciennes ceinturées de glace de mer ou de glace de fjord à la référence (Chavez, Day).

Règle pour (-88, 51) inchangée : lecture du niveau 1 ou du repli après le 2 décembre 17 h 34 UTC.

## 2 décembre, 12 h 50 (Paris)

Lot `s2_c5` terminé (11 h 15 UTC) : les deux candidates du repli de (-78, 31) sont écartées rattachées (composantes de
81,6 et 29,1 km² touchant la côte). Liste à vérifier de (-78, 31) : la seule grande composante (île Day). Niveau 1 à
30 m de (-88, 51) toujours « en cours », consommation figée à 1 224 EECU-secondes ; repli à 60 m en cours depuis
11 h 39 UTC, non lu. Règle de 9 h 50 appliquée après 17 h 34 UTC.

## 2 décembre, 22 h 35 (Paris) — règle de (-88, 51) appliquée, Tirizis tranchée

La lecture prévue à 18 h 41 n'a été déclenchée qu'à 22 h 30. Page rechargée entre-temps : réinjection depuis
`localStorage`, mêmes empreintes vérifiées (copie v0.10.0 c580332f…, statut v0.10 4f63d025…, V11 4de066a8… et
sources 75e6068a…, statut v0.11 c940d497…, aides f900f3fb… et ccd3ea13…).

Règle de 9 h 50 : le niveau 1 à 30 m de (-88, 51) n'avait pas réussi à 17 h 34 UTC (toujours « en cours » à 21 h 31 UTC,
consommation figée à 1 224 EECU-secondes) ; il est annulé (21 h 32 UTC) et le repli G1 à 60 m (terminé à 12 h 10 UTC)
fait foi. Repli : 12 objets, 7 candidates (toutes `en_formation`, 0,53 à 2,71 km²) envoyées à l'étage 2 (lot `s2_c6`).
Plusieurs sont dans la marge commune avec (-89, 51) et doublent des objets déjà lus (presqu'île Coppermine, havre
Clothier).

**Tirizis : manquée à l'étage 1** (aucun objet du repli à moins de 6,4 km ; le repli à 60 m ne garde que les objets de
0,5 km² ou plus).

**Rappel principal final : 3 sur 11, soit 27 % (intervalle de Clopper-Pearson à 95 % : 6-61 %).** Retrouvées : Alabak,
Isisøyane, Boreholmane. Manquées à l'étage 1 : Digitise, Todorova, Belogushev, Simeonov, Tirizis, Kvitøyholmane,
Austskjera ; à l'étage 2 : Tatul. Rappel secondaire : 2 sur 5 selon la règle (Komuniga ; Loewe fortuitement, par l'île
Day), 1 sur 5 en substance. Seuil du §5 (80 %) non atteint.

## 5 décembre, 8 h 30 (Paris) — fin du test : liste finale, précision, découvertes

Le lot `s2_c6` (repli de (-88, 51)) a réussi le 2 décembre à 21 h 37 UTC ; la lecture programmée n'a été déclenchée que
le 5 décembre (session inactive). Le niveau 1 à 30 m de (-88, 51) est bien « annulé ». Lot `s2_c6` : 1 `nouvelle`
(double de la presqu'île Coppermine), 5 `a_verifier` au niveau B (dont un double du havre Clothier et un dans le noyau de
la cellule de développement (-89, 50)), 1 écartée rattachée. Les trois objets nouveaux sont des caps nommés du gazetier
du SCAR : pointe Edwards et péninsule Kermen (île Robert, 0,5 km), pointe Canto (île Greenwich, 0,3 km), pointe Robert
(île Robert, 0,6 km) : rattachés, faux positifs.

**Liste à vérifier finale** (doublons entre cellules voisines et entre niveaux comptés une fois) : 31 objets, dont 2
dans un noyau de cellule de développement (exclus de la précision et des découvertes). Par cellule d'accueil : (-83, 39)
7 et (-83, 40) 4 (canal Lemaire), (-81, 38) 4, (-89, 51) 4, (-88, 51) 4, (35, -12) 2, et 1 pour (-78, 31), (-80, 37),
(-81, 36), (-82, 36), (-89, 50), (36, -22) ; aucun objet pour (-69, 27), (-80, 33), (-78, 76), (34, -9), (34, -8).

**Précision automatique des « nouvelles »** (première lectrice IA, à confirmer par le second lecteur) : 1 vraie île
nouvelle (Boreholmane) sur 9 objets `nouvelle` ou grandes `nouvelle`/`nouvelle_recente` hors noyaux de développement,
soit 11 % (Clopper-Pearson 0,3-48 %). Sur toute la liste hors noyaux, 5 vraies îles nouvelles sur 29 (17 %, 6-36 %) :
Boreholmane, Alabak, Komuniga, Isisøyane et l'île Boatin (île nouvelle connue absente de la liste figée) ; un objet reste
à trancher (35_m12_L1_1, front de l'Austfonna près de Nykomlingane).

**Découvertes (§6) : aucune** à la première lecture. Tous les autres objets sont des îles anciennes nommées ou des caps
rattachés.

### Conclusion du test

La chaîne gelée v0.10.0 + v0.11.0 n'est pas publiable comme méthode de recensement : rappel principal 3 sur 11 (27 %,
6-61 %) contre 80 % annoncés, et une précision des « nouvelles » d'environ 11 %. Sept des huit manques naissent à
l'étage 1 (v0.10.0) ; les fausses « nouvelles » viennent surtout des références 1984-1990 voilées et des îles anciennes
prises dans la glace de mer ou de fjord à la référence. Conformément au §5, rien n'est corrigé sur ces fenêtres ; une
version suivante devra être jugée sur un nouveau jeu de référence indépendant.
