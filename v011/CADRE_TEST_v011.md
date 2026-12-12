# Cadre du test de rappel v0.11 (pré-enregistré)

Rédigé le 28 novembre 2026, avant tout calcul de v0.10 ou de v0.11 dans les fenêtres du test. Les empreintes des
fichiers gelés sont consignées à la fin ; toute modification après le premier calcul invalide le test.

## 1. Question

Quelle part des îles nouvelles publiées indépendamment de nous, dans le domaine du produit, la chaîne gelée
(étage 1 v0.10.0, étage 2 v0.11.0) met-elle dans la liste à vérifier (statut « nouvelle » ou « à vérifier ») ?
La base de référence finale passe par une vérification humaine à deux lecteurs : le rappel de cette liste est la mesure
principale ; la précision automatique des « nouvelles » et la taille de la liste par cellule sont rapportées.

## 2. Listes de référence (figées)

- Antarctique : `reference_rappel_v011.csv` (gazetier composite du SCAR, requête WFS reproductible décrite dans
  `docs/SOURCES_COMPILATION.md`). Sept îles « estimation principale », quatre secondaires (date de séparation inconnue),
  quatre exclues (dans les cellules de développement de la phase 1 du Sud).
- Svalbard : `reference_rappel_v011_svalbard.csv` (registre des noms de lieux de l'Institut polaire norvégien,
  `next.api.npolar.no/placename`, 17 152 noms lus). Quatre principales (émergence écrite dans la description officielle),
  une secondaire (Nykomlingane, nouveauté suggérée par le nom seul), sept exclues (moins de 30 km d'une donnée de
  développement, ou nommée avant la référence). L'île de l'Austfonna annoncée le 4 septembre 2026 est hors du domaine
  temporel : elle s'est détachée à la fin de l'automne 2025, après la dernière saison Sentinel-2 du produit.

Aucune île de ces listes n'a servi au développement ; les exclusions ont été décidées sur la distance aux données de
développement, pas sur un résultat de la méthode.

## 3. Domaine et appariement

- Domaine : île d'au moins 0,05 km², séparée après 1984-1990. Une île de référence plus petite (aire publiée, ou aire
  lue sur l'image Sentinel-2 de référence par le lecteur avant de voir les résultats) est hors domaine ; elle est
  rapportée à part et ne compte pas au dénominateur.
- Retrouvée : un objet de l'étage 2 au statut « nouvelle » ou « à vérifier » dont le centroïde de la composante
  (stricte, ou de niveau B pour le motif `isolee_niveau_B`) est à moins de max(500 m ; racine de l'aire de la
  composante) du point de référence (coordonnées à quatre décimales) ; max(2 km ; racine de l'aire) quand la source ne
  donne que deux décimales ou moins. Un groupe d'îlots est retrouvé si l'un de ses îlots l'est.
- Manquée à l'étage 1 / à l'étage 2 : la cause est notée (pas de candidate, rattachée, hors produit, écartée
  préexistante, etc.).

## 4. Fenêtres et chaîne

Cellules de 30 km de la grille de l'étage 1 qui contiennent un point de référence principal ou secondaire (indices
i, j de `V10.cellRect`, calculés le 28 novembre sans exécuter la méthode). Pour qu'une île à cheval sur le bord d'une
cellule soit gardée, l'étage 1 reçoit comme noyau le rectangle entier (noyau = cellule + marge de 4 km) : le code gelé
n'est pas modifié, seul le paramètre `core` de `V10.islands` l'est. Les cellules de développement (40 cellules de la
phase 1 du Sud, dont (-81, 33) voisine de Todorova et (-82, 35) voisine de Belogushev) ne sont pas calculées pour
elles-mêmes ; une candidate de la marge dont le centre tombe dans le noyau d'une cellule de développement sert à
l'appariement mais n'est comptée ni dans la précision ni parmi les découvertes. Aucune cellule du test n'appartient aux
échantillons scellés p2 et p3 de v0.10.

- EPSG:3031, mois 12-3 : (-69, 27) Digitise ; (-80, 33) Todorova ; (-82, 36) Belogushev ; (-80, 37) Alabak ;
  (-78, 76) Simeonov ; (-88, 51) Tirizis ; (-89, 51) Tatul ; (-81, 38) Komuniga et Baurene ; (-83, 39) Moot Point ;
  (-78, 31) Loewe.
- EPSG:3413, mois 8-9 : (34, -9) Kvitøyholmane ; (34, -8) Austskjera ; (35, -12) Isisøyane et Nykomlingane ;
  (36, -22) Boreholmane.

Soit 14 cellules. Étage 1 v0.10.0 complet (L1 30 m, L2 120 m, repli G1 60 m) ; étage 2 v0.11.0 sur toutes
les candidates d'au plus 5 km² de ces cellules (comme en développement ; au-delà, la mémoire d'Earth Engine ne suffit
pas toujours), par lots de 30 objets au plus ; une candidate plus grande garde le statut de l'étage 1 et entre dans la
liste à vérifier si ce statut annonce une île nouvelle ; statut par `pipeline/js/tn_status_v11.js` gelé. Mois et projection par
`V10.monthsFor` et `V10.crsFor`. Exécution en lots vers les actifs `tn/v011test/`, lecture par l'API REST.

## 5. Critères annoncés

- Rappel principal : îles principales dans le domaine, retrouvées dans la liste à vérifier. Seuil annoncé pour dire la
  méthode publiable comme méthode de recensement : au moins 80 %, avec l'intervalle de Clopper-Pearson à 95 % rapporté
  tel quel (l'effectif sera petit, de l'ordre de dix îles : l'intervalle sera large et sera écrit).
- Rappel secondaire (îles secondaires), précision automatique des « nouvelles » après lecture, taille de la liste à
  vérifier par cellule : rapportés sans seuil.
- Un échec au seuil ne se corrige pas sur ces fenêtres : toute correction ultérieure exige un nouveau jeu de référence.

## 6. Découvertes

Dans les mêmes cellules, tout objet « nouvelle » ou « à vérifier » qui ne correspond pas à une île de référence est lu
par deux lecteurs (premier lecteur : une IA, déclaré comme tel ; second lecteur : l'auteur), puis passé au contrôle
d'antériorité (gazetiers SCAR et NPI, GeoNames, littérature et presse). Il n'est compté comme découverte que confirmé par
les deux lecteurs et sans mention antérieure trouvée ; « aucune mention trouvée » ne veut pas dire « jamais vue ».

## 7. Empreintes

Gel du 28 novembre 2026, vers 11 h (heure de Paris), avant tout calcul dans les 14 cellules :

| Fichier | SHA-256 |
|---|---|
| `pipeline/ee/tn_v10.js` (étage 1, v0.10.0) | 73adbc90f6c3e3fa9018188bdcf279ca0708eed7904c6d14637d89ec3c602bf5 |
| `pipeline/ee/tn_v11.js` (étage 2, v0.11.0) | 4de066a80434836db419a99907bcc2ca6db1bb20ea2fe0797229dfe9827ad04d |
| sources des fonctions de V11 dans la page (`s2, landsat, verify, snap, levelB, measure, history`, paramètres, version) | 75e6068a0a2710f3f82271052e9f87a59e8f31c710583575443f1e2f91ad9b95 |
| `pipeline/js/tn_status_v11.js` (statut v0.11.0) | c940d4979c728230be54784c3530df97f16f4427588f06707a172f7d3bae3644 |
| `pipeline/ee/tn_lib.js` (bibliothèque commune) | 62664d039b553ecb7925b62b739a5471aeb3fb53a0cc0497a8d6e6d3fc27db96 |
| `validation/v011/reference_rappel_v011.csv` (SCAR) | c887825bcb630c5273346db4b44340b564b21e98e17a7ecaed5cf5297b38f94e |
| `validation/v011/reference_rappel_v011_svalbard.csv` (NPI) | 92fb14494918abf8feddacdc5eca3d70c6d25356020c4763e50ec9f6bfeee186 |

L'empreinte de ce document est consignée dans `CHANGELOG.md` (entrée 0.11.0).
