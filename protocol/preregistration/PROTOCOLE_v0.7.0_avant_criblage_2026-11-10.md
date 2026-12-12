# Inventaire mondial des terres nouvelles (1972-2025)
## Protocole pré-enregistré, version 0.1 (1er novembre 2026)

Ce protocole est écrit avant les résultats. Toute modification ultérieure est datée et justifiée dans le journal en fin de document.

---

### 1. Objet

Recenser à l'échelle mondiale les terres émergées d'origine naturelle apparues depuis le début de l'observation satellitaire systématique de la Terre (Landsat 1, 23 juillet 1972) jusqu'en 2025. Chaque terre est une entité cartographiée, datée et classée, avec un niveau de preuve.

### 2. Définitions

**Classes de surface** (par pixel et par période) :
- **EAU** : mer, lac, cours d'eau, à son niveau ordinaire.
- **GLACE** : glacier, calotte, inlandsis, plate-forme de glace, neige pérenne. La neige saisonnière, la banquise et les icebergs ne sont pas séparables spectralement de la glace ; ils sont écartés par les règles de persistance (section 7).
- **TERRE** : roche, sédiment, sol, végétation, moraine.

**Terre nouvelle** : pixel classé TERRE sur la période finale (2021-2025) et classé EAU ou GLACE sur la période de référence, c'est-à-dire la première période observable à partir de 1972.

**Entité** : groupe connexe (8 voisins) de pixels de terre nouvelle, d'une surface au moins égale à l'unité minimale (section 9).

**Topologie de l'entité en 2021-2025** :
- **île née** : terre entièrement entourée d'eau, dont toute la surface était EAU ou GLACE à la référence ;
- **île révélée** : terre entièrement entourée d'eau, dont la terre existait à la référence mais était reliée à une autre terre par de la glace (insularisation par recul glaciaire). Ce n'est pas une surface nouvelle, mais une île nouvelle ; elle est inventoriée dans une couche dédiée ;
- **île réapparue** : île cartographiée avant 1972, recouverte ensuite par une avancée glaciaire, puis libérée (attribut, d'après les cartes antérieures quand elles existent) ;
- **nunatak nouveau** : terre entièrement entourée de glace, entièrement GLACE à la référence ;
- **terre rattachée** : terre nouvelle contiguë à une terre préexistante (marge proglaciaire, delta, rive de lac asséché).

### 3. Classes de genèse

| Code | Genèse | Exemples attendus |
|---|---|---|
| G1 | Recul d'un glacier à front marin | îles du Groenland, de Svalbard |
| G2 | Recul d'un glacier à front lacustre | Alsek (Alaska), Patagonie |
| G3 | Recul ou amincissement d'un glacier terrestre | marges proglaciaires |
| G4 | Émergence d'un nunatak | inlandsis, champs de glace |
| G5 | Effondrement d'une plate-forme de glace | Péninsule antarctique, nord du Groenland |
| V | Volcanisme (île, delta de lave, cône) | Hunga Tonga, Nishinoshima, La Palma 2021 |
| S | Sédimentation (delta, flèche, banc, île de chenal) | deltas de l'Atchafalaya, du fleuve Jaune, du Bengale |
| L | Baisse d'un lac ou d'une mer fermée | Aral, Caspienne, Urmia, Tchad, Poopó |
| T | Soulèvement cosismique | Noto 2024, Kaikōura 2016 |
| I | Soulèvement isostatique | golfe de Botnie, Glacier Bay |
| M | Volcan de boue | Caspienne, Makran |

Exclues de l'inventaire naturel mais conservées dans une couche de contrôle : **A** anthropique (remblais, îles artificielles), **R** marnage de réservoir, **F** remaniement fluvial (bancs mobiles), **E** estran (terre seulement à marée basse).

### 4. Données

- Landsat MSS 1 à 5 (1972-1992, 60 m), Collection 2, niveaux T1 et T2, réflectance au sommet de l'atmosphère.
- Landsat TM et ETM+ (1984-2012, 30 m) et OLI 8-9 (depuis 2013), Collection 2 T1, réflectance au sommet de l'atmosphère.
- Sentinel-2 (depuis 2016, 10-20 m), masque nuageux Cloud Score+.
- Auxiliaires : masque glace/océan GIMP 2000 (Groenland), RGI 7 et GLIMS (glaciers), MNT Copernicus GLO-30 (ombres), JRC Global Surface Water 1.4 (eau 1984-2021), GHSL (bâti, exclusion A), GRanD (réservoirs).
- Calcul : Google Earth Engine (projet personnel non commercial), analyse finale en Python.

### 5. Périodes

| Période | Années | Capteurs |
|---|---|---|
| E0 | 1972-1976 | MSS |
| E1 | 1977-1983 | MSS |
| E2 | 1984-1990 | TM, MSS en complément |
| E3 | 1991-1999 | TM |
| E4 | 2000-2005 | ETM+, TM |
| E5 | 2006-2012 | TM, ETM+ |
| E6 | 2013-2017 | OLI, Sentinel-2 |
| E7 | 2018-2020 | OLI, Sentinel-2 |
| E8 | 2021-2025 | OLI, Sentinel-2 |

Fenêtre saisonnière de fin de fonte : juillet-septembre dans l'hémisphère Nord au-delà de 50°, janvier-mars dans l'hémisphère Sud au-delà de 50°, toute l'année ailleurs.

### 6. Classification

Règles spectrales par famille de capteurs (MSS sans infrarouge moyen ; TM, OLI, Sentinel-2 avec), étalonnées sur des pixels de référence stables : intérieur d'inlandsis à plus de 3 km de sa marge, océan à plus de 3 km de la côte, terre à plus de 1,5 km de la glace et de la mer. Les seuils et les distributions qui les justifient sont publiés.

Les pixels en ombre topographique (MNT et angles solaires de la scène) sont invalides.

Par période : vote majoritaire sur toutes les observations valides. La classe est retenue si le nombre d'observations est d'au moins 2 (MSS) ou 3 (autres capteurs) et si la classe majoritaire représente au moins 60 % des votes ; sinon la période est « indéterminée » pour ce pixel.

### 7. Détection et datation

Un pixel est une terre nouvelle si :
1. il est TERRE en E8 dans au moins 75 % de ses observations valides (3 au minimum) ;
2. il est EAU ou GLACE à la référence (classe retenue, part au moins égale à 60 %) ;
3. la référence est la première période déterminée parmi E0, E1, E2. Si aucune ne l'est, l'entité va dans une couche séparée « depuis 1991 ou plus tard », sans être mêlée aux terres datées depuis 1972-1990.

Période d'émergence : première période à partir de laquelle le pixel reste TERRE (les périodes indéterminées ne rompent pas la suite). Les historiques non monotones (terre, puis glace, puis terre) sont signalés comme « réapparus ». L'année d'émergence des entités est ensuite affinée sur les séries annuelles par un modèle de changement à une rupture (bayésien), avec intervalle de crédibilité.

### 8. Filtres de faux positifs (fixés à l'avance)

- **Estran** : part EAU en E8 supérieure à 25 % : rejet (classe E).
- **Neige saisonnière à la référence** : glace de référence non reliée à un glacier de l'inventaire RGI ou à un inlandsis : rejet.
- **Glace couverte de débris** : pixel dans l'emprise RGI 2000 dont l'amincissement (Hugonnet et al. 2021) est inférieur à -0,5 m/an : « incertain, glace sous débris ».
- **Icebergs échoués** : île dont la classe alterne GLACE/TERRE d'une année à l'autre, ou sans relief cohérent dans le MNT : rejet (cas des « îles » au nord du Groenland reconnues comme icebergs).
- **Réservoirs** : emprise GRanD : classe R.
- **Remaniement fluvial** : entité dans un chenal actif (eau saisonnière JRC) : classe F.
- **Anthropique** : bâti GHSL 2020 supérieur à 10 % de l'entité ou géométrie rectiligne : classe A.
- **Décalage géométrique MSS** : scènes T2 recalées par corrélation sur un composite OLI ; entités de moins de 2 pixels MSS de large rejetées.

### 9. Unité minimale

Surface au moins égale à 0,05 km² (environ 14 pixels MSS, 56 pixels TM) et largeur au moins égale à 120 m. Une liste secondaire 0,01-0,05 km² est publiée sans garantie d'exhaustivité.

### 10. Validation et critères d'échec

Fixés avant tout résultat :
- **Rappel glaciaire** : sur les îles publiées (Ziaja & Ostafin 2019, 34 îles ; Kavan et al. 2025, 13 îles décrites) nées ou révélées après la référence et d'au moins 0,5 km², objectif au moins 90 %. En dessous de 80 %, la méthode est révisée avant toute extension mondiale.
- **Précision** : sur un échantillon aléatoire stratifié de 100 détections inspectées visuellement, objectif au moins 90 %. En dessous de 80 %, révision.
- **Datation** : écart médian entre la période d'émergence calculée et l'année publiée au plus égal à une période.
- **Volcanique** : rappel sur les îles volcaniques de Plank et al. 2026 apparues après 1972 et d'au moins 0,05 km².

### 11. Niveaux de preuve

- **A** : détection automatique confirmée visuellement sur au moins deux capteurs.
- **B** : détection automatique cohérente sur au moins trois périodes.
- **C** : détection sur une seule période, ou référence incertaine.

### 12. Sorties

Couche des terres nouvelles (polygones), couche des îles nouvelles (nées, révélées, réapparues), couche des nunataks nouveaux, couche de contrôle (A, R, F, E), carte de couverture de la référence (première période observable par lieu), tables et code.

---

### Journal des modifications

- v0.1, 1er novembre 2026 : version initiale.
- v0.2, 1er novembre 2026, avant tout résultat de détection :
  - Périodes E6 à E8 : Landsat OLI seul. Sentinel-2 est réservé à la vérification visuelle et à la liste secondaire (0,01-0,05 km²). Raison : cohérence à 30 m sur toute la série et coût de calcul.
  - Fenêtre saisonnière au-delà de 70° N : août-septembre au lieu de juillet-septembre. Raison : la banquise de juillet serait classée GLACE et simulerait des détroits de glace autour d'îles déjà isolées. Le risque est visible sur Josephine Peary Ø : l'île est entourée d'eau libre en août 1976, août 1983 et août 2023, mais de banquise en juillet 1989 et juillet 2002.
  - Ombres : le masque d'ombre par scène est retiré (coût de calcul). Le MNT et la pente sont exportés ; toute entité dont la référence est de l'EAU à plus de 60 m d'altitude est signalée pour revue, car c'est plus probablement une ombre portée qu'un lac vidangé.
  - Géolocalisation MSS (niveau T2) : le test de recalage par corrélation a échoué par manque de mémoire sur Earth Engine. Le décalage n'est pas corrigé en v0.2 ; il est contrôlé a posteriori par le filtre de largeur et par les faux positifs le long des côtes stables.
- v0.3, 1er novembre 2026, avant tout résultat de détection :
  - **Décalage MSS mesuré** : sur Surtsey, la scène Landsat 1 MSS du 19 août 1973 (niveau T2) place l'île à environ 1,6 km à l'ouest de sa position TM 1986 (niveau T1). L'estimation automatique par `displacement` d'Earth Engine échoue (déplacement estimé 66 m, confiance 0,11) car la zone est surtout de la mer. Conséquence : **la référence systématique devient E2 (TM 1985-1990, niveau T1, bien géoréférencé)**. Les images MSS 1972-1983 servent à la vérification visuelle entité par entité, où un décalage d'un kilomètre ne gêne pas le jugement « île ou non ». Une référence MSS automatique (recalage par entité sur fenêtres avec relief) est reportée à la v0.4.
  - **Coût de calcul** : depuis le 27 avril 2026, les projets non commerciaux d'Earth Engine ont un quota mensuel (150 EECU-heures au niveau Community, 1 000 au niveau Contributor). Le composite de toutes les scènes sur neuf périodes a coûté plus de 140 EECU-heures sur le seul pilote, sans aboutir. La détection n'utilise plus que deux composites (TM 1985-1990 et OLI 2022-2025, août-septembre, 120 scènes au plus chacun, triées par couverture nuageuse). Les masques statiques (domaine côtier) sont précalculés une fois comme assets : recalculés à chaque tuile d'export, ils dominaient le coût.
  - **Couche mondiale « îles nouvelles depuis 2000 »** (peu coûteuse) : îles d'ESA WorldCover 2021 (terre ou glace entourée d'eau à au moins 85 % sur un anneau de 300 m), d'au moins 0,05 km², à moins de 50 % de glace en 2021 (pour écarter les icebergs), et reliées à la glace vers 2000 (au moins 5 % de l'anneau dans les contours RGI 7 ou le masque glace GIMP 2000) ou couvertes par elle (au moins 50 % de l'île). Domaine : 15 km autour des fronts des glaciers RGI 7 marins ou en contact avec de l'eau, et marge côtière de l'inlandsis groenlandais. Les dates des contours RGI 7 varient selon les régions (années 1990 à 2010) : la référence « 2000 » est nominale.
  - **Eau devenue terre 1984-2021** : JRC GSW 1.4, classe de transition « eau permanente perdue », agrégée à 300 m (surface sommée des pixels de 30 m), polygones d'au moins 0,05 km², puis attributs (distance à la mer, lacs et réservoirs HydroLAKES, bâti GHSL 2020, rivières GRWL, glaciers RGI 7) pour une genèse provisoire.
- v0.4, 1er novembre 2026, **après** les premiers résultats du pilote (révision prévue par la section 10, signalée comme telle) :
  - **Pilote de la baie de Melville** (74,4-76,5° N, 63-56,3° O ; TM 1985-1990 contre OLI 2021-2025, août-septembre, 30 m). Terres nouvelles : 192 entités, 51,4 km², dont 187 sur de la glace à la référence.
  - **Rappel, topologie v0.3** (anneau d'un pixel, au moins 90 % d'eau parmi les pixels déterminés) : 7 îles sur les 16 de Ziaja & Ostafin (2019) situées dans la zone, soit 44 %. C'est sous le seuil de 80 % : la méthode est révisée avant toute extension.
  - **Diagnostic** : (a) le pixel de rivage est presque toujours « indéterminé » (pixel mixte) ; (b) la neige de fin de saison rend une partie des îles indéterminée en 2021-2025, l'emprise rétrécit et l'anneau tombe sur l'île elle-même ; (c) la glace flottante devant les fronts est classée GLACE.
  - **Topologie v0.4** : emprise = terre de 2021-2025, plus les pixels indéterminés en 2021-2025 qui étaient TERRE à la référence (une terre persiste tant qu'on n'observe pas le contraire) ; voisinage mesuré sur un anneau de 60 à 120 m (2 à 4 pixels), en sautant le pixel de rivage. Île : au plus 10 % de terre et au moins 80 % d'eau ou de mélange eau-glace parmi les pixels déterminés de l'anneau (au moins 40 % de pixels déterminés). Nunatak : au moins 80 % de glace. Statut d'une île : « née » si moins de 20 % de son emprise était TERRE à la référence ; « révélée (candidate) » si, à la référence, son emprise faisait partie d'un ensemble terre + glace plus de trois fois plus grand qu'elle ; sinon « préexistante ».
  - **Rappel v0.4** : 14 sur 16, soit 88 % (IC 95 % de Wilson : 64-97 %). Ce rappel est mesuré **sur les îles qui ont servi à réviser les seuils** : il est optimiste et doit être confirmé sur une autre région avant l'extension. Manquées : Z23 (2017) et Z30 (2009-2010), encore au contact de la glace sur les composites 2021-2025.
  - **Statut contre les dates publiées** : sur les 10 îles retrouvées dont la date publiée tombe nettement avant ou après 1984-1990, 8 statuts concordent ; 4 îles datées de 1983 à 1990 ne sont pas évaluables contre une référence 1984-1990. Désaccords examinés sur images : Z20 (« avant 1985 » selon la source) est au contact de la glace sur les images du 7 septembre 1985, du 29 septembre 1989 et du 12 septembre 2000, et libre en 2021 : notre statut « révélée » est cohérent avec les images, la date publiée est à revoir. Z22 (« 2005 ») : la langue glaciaire est très proche de l'île en 2000 et 2004, avec de la glace flottante entre les deux ; non tranché. Z21 et Z25 (2005 et 2003) : séparation visible entre 2002 et 2005, conforme à la source.
  - **Précision** : 30 entités tirées au hasard parmi les 192 (graine 20261101), examinées sur une paire d'images Landsat (TM 1985-1990, OLI 2021-2025) avec leur contour. 27 vraies (dont une partielle), 1 fausse probable (versant à l'ombre puis enneigé), 2 illisibles (neige ou image hors scène). Précision 27/30 = 90 % (IC 95 % : 74-97 %) en comptant les illisibles comme fausses ; 27/28 = 96 % sinon. L'échantillon de 100 prévu à la section 10 reste à compléter.
  - **Eau devenue terre** : l'agrégation par somme (v0.3) ne réunissait pas les pixels de 30 m (export vide). Désormais : moyenne du masque binaire « eau permanente perdue » sur des pixels de 300 m, multipliée par la surface du pixel ; segments = pixels de 300 m avec au moins 20 % d'eau perdue, 8-connexes ; entités gardées si elles ont perdu au moins 0,1 km² d'eau (0,05 km² est sous la surface d'un pixel de 300 m et ne serait que du bruit). Tuiles de 10° ; les entités coupées aux bords de tuile sont recollées en Python.
  - **Îles nouvelles depuis 2000** : le masque raster du domaine échouait (« Reprojection output too large »). Il est remplacé par la liste des cellules de 1° contenant le front d'un glacier RGI 7 d'au moins 0,5 km², marin ou lacustre, ou à moins d'environ 600 m d'une eau GSW. Les îles sont cherchées dans toute la cellule (le domaine ne limite que le calcul), avec une marge de 0,03° ; une île appartient à la cellule qui contient son centroïde ; les entités de plus de 300 km² sont écartées avant le test d'anneau (masses continentales).
  - **Contact glaciaire résiduel** : trois grandes « îles révélées » du pilote (48 à 85 km²) touchent encore, sur les composites 2021-2025, le grand corps de glace de l'inlandsis (23 000 km² connexes dans la scène) ; sur images, leur extrémité est au contact d'un front glaciaire. Le test d'anneau tolère jusqu'à 20 % de glace (glace flottante, icebergs), ce qui laisse passer ces contacts. Toute île dont l'anneau touche un corps de glace de plus de 50 km² reçoit l'attribut `contact_glace_e8` (12 des 25 révélées, dont Z24 et Z28 qui sont de vraies îles bordées de glace flottante continue avec le front) : elle reste candidate, à vérifier sur image.
- v0.4.1, 2 novembre 2026, **après** la première exécution mondiale des îles depuis 2000 :
  - **Erreur trouvée** : le masque de glace « vers 2000 » (RGI 7 ou GIMP) était vide hors de l'empreinte de GIMP, donc hors du Groenland. La première exécution (101 îles, rappel 16 sur 28) ne vaut que pour les 1 031 cellules entièrement couvertes par GIMP. Les 1 626 autres cellules (Arctique canadien et russe, Svalbard, Alaska, Patagonie, Islande, Scandinavie, Asie) sont recalculées avec le masque corrigé. Les seuils ne changent pas.
  - **Limite connue de la couche** : une île nouvelle couverte en majorité de glace en 2021 (calotte sur l'île, comme Hall en Terre François-Joseph) est écartée par le filtre anti-iceberg (moins de 50 % de glace en 2021).
  - **Eau devenue terre** : les distances à la mer et aux glaciers au-delà du voisinage de calcul (30 km et 10 km) sont plafonnées ; la jointure des attributs se fait sur une clé de contenu (tuile, pixels, surface). Règle ajoutée avant la règle côtière : rive de la Caspienne sous le niveau de la mer = genèse L (baisse d'une mer fermée), car LSIB y compte la Caspienne comme mer. Deux alertes par entité : haute latitude (glace de mer ou de lac possible dans GSW) ; perte peut-être temporaire pour les lacs (2021 est une année sèche dans plusieurs bassins).
- v0.4.2, 2 novembre 2026, contrôles sur images des deux couches mondiales (échantillons tirés au hasard, graine 20261102, images Landsat de jour, niveau T1) :
  - **Îles depuis 2000 (WorldCover)** : 4 vraies sur 20 (20 % ; IC 95 % : 8-42 %), 12 fausses, 4 illisibles. Causes : versants à l'ombre classés « eau » par WorldCover, qui dessinent de fausses îles sur les pentes ; glace flottante et icebergs ; promontoires. C'est très en dessous du seuil de 80 % : **la couche est retirée de la base** et gardée comme liste de candidats bruts (`controle_candidats_iles_2000_non_valides`). Révision prévue (v0.5) : confirmation par les composites Landsat du pilote (eau tout autour, d'une saison à l'autre) et anneau plat dans le MNT (une vraie île est entourée d'une surface d'eau horizontale, une pente à l'ombre non).
  - **Eau devenue terre (GSW)** : sur 18 entités de genèse « naturelle » (L, L?, S, G?), 13 sont bien de l'eau devenue terre et le restent jusqu'en 2023-2025 (72 % ; IC 95 % : 49-88 %) ; 3 sont redevenues eau (plaine d'inondation, retenue, lac) ; 2 sont illisibles. Mais la genèse naturelle n'est juste que pour 6 des 18 (33 % ; IC 95 % : 16-56 %) : étangs drainés, rizières et bassins, remblais côtiers (Bahreïn, baie de Jiaozhou), retenues absentes de HydroLAKES passent les règles. Les 6 entités de contrôle (F) sont toutes des remaniements fluviaux réels. Conséquence : la couche est publiée comme **changements eau → terre toutes causes** (niveau C) ; la genèse reste un attribut provisoire et aucun total « naturel » n'est avancé. Les grandes entités, qui portent l'essentiel de la surface (mer d'Aral 32 788 km², Mar Chiquita, Poopó, Grand Lac Salé, Urmia, lacs Hamun), sont des assèchements connus. Révision prévue : test de persistance 2022-2025, masques des cultures et du bâti à 10 m (WorldCover), bassins aquacoles, retenues GeoDAR.
- v0.4.3, 4 novembre 2026, vérification sur images des îles du pilote absentes des listes publiées :
  - **Listes de comparaison** : Ziaja & Ostafin (2019, 34 îles), Ziaja & Haska (2023, 9 îles, aucune dans la baie de Melville), Kavan et al. (2025, tableau S2, 13 îles nouvellement signalées, aucune dans la zone) et le catalogue. Ces inventaires ne retiennent que les îles de 0,4 à 0,5 km² et plus.
  - **Candidates** : sur les 32 îles « nées » ou « révélées » du pilote, 10 sont à moins de 2 km d'une île publiée, 9 touchent peut-être encore un glacier (`contact_glace_e8`, non vérifiées ici) et 13 ne correspondent à rien. Les 13 ont été comparées à OpenStreetMap (contours de côte fermés) et 11 examinées sur des séries Landsat (1972-2025, août-septembre, de jour) et Sentinel-2 (2016-2025, 10 m) ; les 2 autres sont contenues dans des îles déjà cartographiées (ligne de côte PGS, vers 2000).
  - **Verdicts** : 1 îlot nouveau réel (C4, 0,08 km², 74,726° N, 56,540° O : sous le front du glacier le 28 août 2012, entouré d'eau le 3 août 2014, présent en 2024 ; contour sans nom dans OpenStreetMap depuis le 29 novembre 2020) ; 2 terres nouvelles rattachées à une terre existante (pointe est de Red Head, côte nouvelle) ; 8 fausses : 5 versants ou fonds de vallée à l'ombre classés « eau », 1 moitié enneigée d'une île préexistante, 1 îlot préexistant entouré de banquise à la référence, 1 presqu'île rattachée par un col portant un glacier résiduel.
  - **Conséquence** : hors des îles déjà publiées, le statut « née » ou « révélée » du pilote n'est juste que pour 1 candidate examinée sur 11 (9 % ; IC 95 % : 2-38 %). Les ombres, déjà en cause dans l'échec de la couche WorldCover, touchent aussi la méthode Landsat. Révision prévue (v0.5) : exiger une eau plate (pente nulle dans le MNT) et persistante sur plusieurs dates autour de l'île, et un ensemble de référence connecté par de la glace de glacier plutôt que par la banquise (dates multiples de la période de référence).
  - **Catalogue** : l'îlot C4 entre au catalogue (P_MB01, niveau A). La pointe est de Red Head est notée dans l'entrée Z20.
- v0.4.4, 4 novembre 2026, évaluation de la base (détail dans `EVALUATION.md`) :
  - **Catalogue** : ajout des 9 îles de Ziaja & Haska (2023), absentes jusque-là (89 entrées, 21 au niveau A). Le catalogue n'est pas une revue systématique : des genèses entières manquent (isostasie, séismes autres que Noto, deltas, atolls, marges déglacées à terre).
  - **Complétude des couches mondiales** : la couche « eau devenue terre » retrouve 1 des 88 terres géolocalisées du catalogue à moins de 2 km (1 % ; IC 95 % : 0-6 %), et 9 de 19 terres nouvelles notoires hors catalogue à moins de 5 km (coordonnées approchées ; 47 % ; IC : 27-68 %). Elle ne voit ni la glace devenue terre, ni les terres volcaniques, ni les soulèvements, ni les changements postérieurs à 2021.
  - **Nouveauté** : 88 des 89 terres étaient publiées ; P_MB01 était cartographiée sans nom dans OpenStreetMap depuis 2020. Apports propres : 2 datations publiées contredites, 1 première datation, 18 confirmations datées (dont Kap Deichmann, vérifiée le 4 novembre) et 1 confirmation de présence.
  - **Cartographie** : comparaison des 89 terres aux côtes d'OpenStreetMap (API 0.6, 4 novembre 2026) ; 2 îles publiées y sont encore dessinées rattachées (Z11 Kap Deichmann, Z02), vérifié sur Sentinel-2 2019-2023 avec la côte superposée.
  - **Reproductibilité** : les fonctions de vérification visuelle (`TN.col4`, `TN.pick4`, `TN.film4`) sont versées dans `tn_lib.js` ; les vignettes antérieures au 4 novembre avaient été produites avec une fonction de session non conservée (même principe : scène de jour la moins nuageuse, NIR-R-V).
  - **Verdict** : la base n'est pas une référence. Plan de la v1.0 et forme de diffusion : `EVALUATION.md`, sections 5 et 6.
- v0.5, 4 novembre 2026, **avant** tout calcul v0.5 (règles fixées a priori, sans en regarder l'effet) :
  - **Recette des composites reconstituée.** La fonction de session qui avait produit l'asset `pilot_core_bf2` n'avait pas été conservée. Elle a été reconstituée et vérifiée pixel à pixel contre l'asset : identité de 100 % des classes E2 et E8 et des nombres d'observations n2 et n8 sur deux fenêtres de contrôle (75,40-75,48° N, 58,6-58,3° O ; 75,9-76,0° N, 61,5-61,1° O).
    - Référence E2 : TM et ETM+ niveau T1 (réflectance TOA), 1984-1990, août-septembre, scènes de couverture nuageuse inférieure à 40 % (49 scènes sur le pilote).
    - Finale E8 : OLI niveau T1, **2022-2025**, août-septembre, les 120 scènes les moins nuageuses. L'entrée v0.4 écrivait « 2021-2025 » : c'est une erreur de transcription, la finale du pilote est 2022-2025.
    - Sur le pilote, « couverture nuageuse < 40 % » et « les 49 scènes les moins nuageuses » donnent le même résultat. La règle retenue pour les autres régions est la première, qui ne dépend pas de la taille de la région.
    - Versée dans `tn_lib.js` (`TN.bfCode`).
  - **R1, eau sur pente ou en altitude (ombres).** Un pixel EAU ou MÉLANGE, à la référence comme à la fin, devient INDÉTERMINÉ si la pente du MNT Copernicus GLO-30 dépasse 10° ou si son altitude dépasse 20 m. Deux exceptions : le pixel est dans le masque des eaux du MNT (bande WBM : océan, lac, rivière), ou dans le masque de glace vers 2000 (GIMP ou RGI 7), où une eau nouvelle est attendue après le recul d'un glacier.
    - Justification : une surface d'eau est horizontale, et au niveau de la mer sur la côte. Le MNT aplatit les eaux de son époque (2011-2015). Les ombres portées sont sur des versants ou en altitude.
    - Seuils fixés avec une marge large : la précision verticale du MNT est de quelques mètres et une eau aplatie a une pente proche de 0°.
    - Effet attendu : les fausses îles dessinées par les ombres perdent leur anneau d'eau. Limite acceptée et signalée : un lac vidangé hors glacier avant 2011 peut être perdu.
  - **R2, banquise ou glace de glacier à la référence.** Pour le statut « révélée », la glace qui relie l'île à un ensemble plus grand à la référence ne compte que si elle n'a presque jamais été vue en eau libre : au plus 10 % d'observations EAU parmi les observations valides de 1984-1990.
    - Justification : la glace de glacier est permanente ; la banquise d'août-septembre varie d'une année et d'une date à l'autre et laisse voir l'eau libre au moins une fois en six ans.
  - **Surfaces** : calculées sur les polygones en projection équivalente EPSG:6931 (EASE-Grid 2.0 Nord), et non plus par comptage de pixels en EPSG:3413, qui sous-estime les surfaces d'environ 2,7 % à 75° N.
  - **Inchangé** : seuils spectraux, vote majoritaire, unité minimale, anneau et seuils d'île, nunataks, attribut `contact_glace_e8`.
  - **Validation indépendante, critères fixés ici.**
    - Jeu de test : îles glaciaires du catalogue situées hors du rectangle du pilote, d'au moins 0,5 km², dont l'année d'émergence publiée est 1991 ou après. Les îles de 0,05 à 0,5 km² forment une liste secondaire.
    - Fenêtre carrée centrée sur le point publié, de demi-côté max(6 km ; 2,5 × racine de la surface publiée). Même recette, mêmes règles, aucun réglage.
    - Saison : août-septembre au-delà de 70° N, juillet-septembre entre 50° et 70° N (section 5 et entrée v0.2).
    - Évaluable : au moins la moitié des pixels à moins de 500 m du point publié ont au moins 3 observations à la référence et à la fin.
    - Retrouvée : une île de 2022-2025 de statut « née » ou « révélée » contient le point publié ou passe à moins de 1 km.
    - Seuil : rappel d'au moins 80 % parmi les îles évaluables (objectif 90 %). La couverture (part des îles évaluables) est publiée à part.
    - Les îles « née » ou « révélée » trouvées dans les fenêtres et absentes des listes publiées sont contrôlées sur images, pour mesurer la précision du statut hors des listes.
    - Pour comparaison, la v0.4 est appliquée aux mêmes fenêtres.
  - **Évaluation stratifiée du pilote** (Olofsson et al. 2014 ; Stehman 2014).
    - Unité : pixel de 30 m.
    - Strates : S1, terre nouvelle cartographiée (v0.5) ; S2, voisinage et changements possibles non cartographiés (à moins de 300 m de S1, ou pixel brut de terre nouvelle écarté par les filtres, ou référence eau, glace ou mélange avec une fin indéterminée) ; S3, reste du domaine.
    - Tirage aléatoire simple dans chaque strate, graine 20261104 : 100, 75 et 50 points.
    - Lecture de référence sur des scènes individuelles et non sur les composites : les deux scènes TM 1984-1990 et les deux scènes Sentinel-2 ou OLI 2022-2025 d'août-septembre les moins nuageuses sur la vignette. L'interprète ne voit ni la carte ni la strate (identifiants aléatoires). Il note la classe à la référence et à la fin : eau, glace, terre ou illisible.
    - Estimateurs : précisions utilisateur et producteur, surface de terre nouvelle corrigée de l'erreur, avec intervalle de confiance à 95 %. Les points illisibles sont exclus, avec les deux bornes (tous justes, tous faux).
    - Seconde lecture en aveugle par un second interprète, sur les mêmes vignettes : taux d'accord et kappa de Cohen.
  - **Catalogue, recherche bibliographique documentée.**
    - Sources : index Semantic Scholar et OpenAlex (outil de recherche Consensus) et moteur web, avec les requêtes et le nombre de résultats examinés consignés dans `validation/recherche_bibliographique.csv`.
    - Inclusion : terre émergée d'origine naturelle, apparue après le 23 juillet 1972, localisable, datée à l'année ou à un intervalle près, décrite par une publication relue ou par un organisme public (USGS, NASA, GSI, JMA, etc.).
    - Les terres disparues depuis restent au catalogue avec leur statut. Les gains diffus sans entité (soulèvement isostatique d'une côte entière) sont inscrits comme zones, avec la surface publiée et sans contour.
- v0.5, 4 novembre 2026, **résultats** (règles appliquées telles qu'écrites ci-dessus, sans réglage) :
  - **Pilote, effet des règles** (mêmes données que celles qui ont servi au diagnostic : ce n'est pas un test indépendant).
    - Terres nouvelles : 186 entités, 52,1 km² en surface équivalente (v0.4 recalculée avec les mêmes surfaces : 192 entités, 52,8 km²).
    - R1 a rendu indéterminés 152 080 pixels d'eau de référence et 213 603 pixels d'eau de 2022-2025 ; R2 a écarté de la connexité 254 892 pixels de glace de référence vus en eau libre plus d'une fois sur dix.
    - Îles publiées de la zone retrouvées comme îles : 14 sur 16, inchangé ; avec le statut « née » ou « révélée » : 7 sur 16 (v0.4 : 8 ; Z28, datée de 1983-1988, passe en « préexistante »).
    - Candidates contrôlées sur images le 4 novembre : 5 des 8 fausses îles disparaissent (les ombres C2, P1, P15, P16, P21) ; l'îlot réel P_MB01 reste « né ». Restent fausses : C1 (presqu'île reliée par un glacier résiduel), P19 (îlot entouré de banquise vue en eau libre une seule fois sur plus de dix observations, sous le seuil de R2) et P14 (versant à l'ombre dans le masque de glace de 2000, exempté par R1).
  - **Validation indépendante (critères pré-enregistrés).**
    - 30 îles au jeu principal, 26 évaluables (87 %). Non évaluables : K29 (aucune scène TM de juillet-septembre 1984-1990 au niveau T1), Z05, Z33 et ZH09 (moins de 3 observations de référence).
    - Rappel v0.5 : 18 sur 26 retrouvées avec le statut « née » ou « révélée », soit 69 % (IC 95 % de Wilson : 50-83 %). **Sous le seuil de 80 % : la méthode échoue au test indépendant.** Île détectée quel que soit le statut : 19 sur 26 (73 %). v0.4 sur les mêmes fenêtres : 19 sur 26 (73 %).
    - Manquées : K13 et K26 (île couverte de neige ou de sa propre calotte en 2022-2025, aucune terre au point publié) ; K15, K16, K17 et Z08 (îles du nord-est du Groenland entourées de glace persistante, l'anneau n'est pas de l'eau) ; G_A01 (Prow Knob détectée « révélée » à 1,35 km du point du catalogue, dont la coordonnée était décalée) ; Z11 (Kap Deichmann classée « préexistante » à cause de R2).
    - Liste secondaire : 0 sur 1 évaluable.
    - Îles « née » ou « révélée » des fenêtres absentes des listes : 41 contrôlées sur images (Landsat 1984-1990, Sentinel-2 2022-2025). 14 vraies (dont Prow Knob elle-même), 17 fausses, 10 non tranchées. Précision du statut hors listes, Prow Knob exclue : 13 sur 30, soit 43 % (IC 95 % : 27-61 %). 12 des 21 détections du nord-est du Groenland sont fausses (îles préexistantes dans la banquise persistante).
  - **Évaluation stratifiée du pilote, première lecture en aveugle** (225 points, graine 20261104, lecture faite avant d'ouvrir la clé des strates).
    - Lisibles pour la question « terre nouvelle ? » : 220 sur 225. Lectures notées incertaines : 98 (pixels de bord surtout).
    - Précision utilisateur de la terre nouvelle cartographiée : 89 sur 99, soit 90 % (IC 95 % : 84-96 %).
    - Strate S2 (465,6 km²) : 11 points sur 75 sont de la terre nouvelle non cartographiée (15 %), dont 5 où la fin est indéterminée (neige tardive), 3 écartés par les filtres de taille ou de forme, 1 par R1, 1 dont la référence est indéterminée et 1 que le composite de référence classe déjà en terre (lecture incertaine).
    - Strate S3 (65 370 km²) : 0 sur 46 lisibles.
    - **Surface de terre nouvelle corrigée de l'erreur : 115 km² ± 38 km² (IC 95 %), contre 52,1 km² cartographiés.** Précision producteur : 41 % ± 13 %. Précision globale : 99,9 % (dominée par la mer et l'inlandsis).
    - En ne gardant que les lectures sûres : précision utilisateur 50 sur 50, surface corrigée 119 ± 55 km², précision producteur 44 % ± 20 %.
    - Les 4 points illisibles de S3 comptés comme terre nouvelle donnent une borne haute sans valeur (5 344 km²) : la strate S3 demande plus de points lisibles ou une seconde source d'images de référence.
    - Seconde lecture en aveugle : non faite (planches et fiche préparées dans `olofsson/`).
  - **Catalogue** : 17 entrées ajoutées et 4 mises à jour à partir de 12 recherches consignées (167 résultats examinés). 106 entrées, dont 10 zones sans contour (soulèvements, deltas, atolls) ; genèses couvertes : G1, G2, G5, V, S, L, T, I, M.
  - **Conclusion** : la règle des ombres fonctionne ; la carte du pilote est précise mais incomplète (environ 40 % de la terre nouvelle) ; la méthode des îles ne passe pas le test indépendant (69 %) ni le contrôle de précision hors listes (43 %). Elle ne doit pas être étendue au monde en l'état. Révisions à tester sur un nouveau jeu indépendant (v0.6) : emprise île = terre + glace posée sur l'île ; fin « indéterminée » traitée par une saison ou une année plus favorable ; persistance de l'eau de l'anneau mesurée image par image ; seuil de R2 et exemption du masque de glace de 2000 revus.
- v0.6, 8 novembre 2026, **avant** tout calcul v0.6 (règles tirées des échecs mesurés en v0.5 ; leur effet n'a pas été mesuré). Le pilote et les 31 fenêtres v0.5 deviennent des **données de développement** : ils ne pourront plus servir de test.
  - **Données ajoutées.** Bande `aux6` (int32) : nombre d'observations EAU (w8), GLACE (i8) et TERRE (l8) scène par scène sur les scènes OLI 2022-2025 du composite final (7 bits chacune, 0-127) ; n8 = w8 + i8 + l8. À la référence, l2 = n2 − w2 − i2 (bande v0.5). « Eau du MNT » : masque WBM du MNT Copernicus (océan, lac ou rivière, acquisitions 2011-2015). « Glace vers 2000 » : GIMP ou RGI 7.
  - **R1' (ombres).** L'EAU et le MÉLANGE deviennent INDÉTERMINÉS si la pente dépasse 10° hors des eaux du MNT, ou si l'altitude dépasse 20 m hors des eaux du MNT et hors de la glace vers 2000. L'exemption de la glace vers 2000 ne vaut plus que pour l'altitude : un fjord libéré par le recul garde dans le MNT l'altitude de l'ancien glacier, pas une pente forte. Cause : P14 (73 % de l'eau de son anneau est sur une pente de plus de 10°, dans la glace vers 2000).
  - **R2' (glace de référence qui relie).** Remplace R2. Un pixel GLACE de 1984-1990 relie l'île à un ensemble plus grand s'il n'est pas sur une eau du MNT (glace posée sur ce qui est de la terre ou un glacier en 2011-2015), ou s'il est sur une eau du MNT, dans la glace vers 2000 et jamais vu en eau libre en 1984-1990 (w2 = 0, n2 ≥ 5 ; front ou langue de glacier disparus depuis). Sinon c'est de la banquise ou de la glace de lac, qui ne relie pas. Causes : P19 (sa glace de référence est à 100 % sur l'eau du MNT et hors de la glace vers 2000) ; les fausses « révélées » du nord-est (glace de mer jamais vue ouverte, w2 = 0 pour 67 à 99 % des pixels, donc non écartée par R2 ; pour 6 des 8, elle est sur l'eau du MNT et hors de la glace vers 2000) ; Z11 (glace qui relie vue en eau plus d'une fois sur dix).
  - **R3 (neige tardive, appliquée aux deux périodes).** En 2022-2025, un pixel est TERRE si le composite le classe TERRE, ou si la terre y est vue dans au moins 3 scènes et au moins 25 % des observations valides, sans aucune observation EAU, hors des eaux du MNT. En 1984-1990, un pixel est « terre possible » si le composite le classe TERRE, ou si la terre y est vue dans au moins 3 scènes et 25 % des observations, sans observation EAU. Terre nouvelle = TERRE en 2022-2025, classe EAU, GLACE ou MÉLANGE au composite de référence (après R1'), et pas « terre possible » en 1984-1990. La règle symétrique empêche qu'une neige tardive de 1984-1990 fabrique une fausse terre nouvelle. Causes : 5 des 11 omissions de la strate S2 (fin indéterminée sous la neige) ; K13.
  - **R4 (mer autour d'une île).** Dans l'anneau, un pixel GLACE ou INDÉTERMINÉ compte comme mer s'il est sur une eau du MNT, ou s'il a été vu en eau libre au moins deux fois en 2022-2025 sans être suspect au sens de R1'. Causes : K15, K16, K17, Z08 (îles entourées de glace de mer persistante).
  - **R5 (glace posée sur l'île).** La GLACE de 2022-2025 jamais vue en eau (w8 = 0, n8 ≥ 5) et hors des eaux du MNT forme des corps de glace posée (8-connexité). Ceux qui ne touchent pas le bord de la zone et font au plus 500 km² rejoignent l'emprise de l'île (calotte ou névé posé sur l'île). Les plus grands (inlandsis, glaciers reliés à lui) restent hors de l'emprise et comptent comme glace dans l'anneau. Une île doit contenir au moins 0,05 km² de TERRE au sens de R3 : un corps de glace sans terre n'est pas compté. Causes : K26 (île sous sa calotte), C1 (col portant un petit glacier résiduel).
  - **R6 (contrôle par le relief de 2011-2015).** (a) Au moins la moitié de la terre de l'île doit être hors des eaux du MNT : une « île » dessinée sur un plan d'eau de 2011-2015 (glace flottante, eau turbide) est écartée. (b) Terrain haut = hors des eaux du MNT, altitude supérieure à 5 m et hors de la glace vers 2000. Si le terrain haut de l'île appartient à un ensemble de terrain haut plus de trois fois plus grand que l'emprise, ou touchant le bord, l'île est rattachée par la terre en 2011-2015 : ce n'est pas une île (presqu'île, col). Une île séparée après 2015 par le recul d'un glacier reste détectable, car son chenal était de la glace vers 2000. Causes : C1 (presqu'île reliée par un col), faux W15, W24, W25, W39, W40 (bandes de terre, presqu'îles, eau au pied d'un versant), W01, W03, W35 (glace flottante).
  - **Statut redéfini.** Terrain de référence = « terre possible » (R3) ou glace qui relie (R2'). « Née » : moins de 20 % de l'emprise était terrain en 1984-1990 (l'île sort de l'eau ou de la banquise). « Révélée » : son terrain de 1984-1990 faisait partie d'un terrain de référence (8-connexité) plus de trois fois plus grand que l'emprise, ou touchant le bord. Sinon « préexistante ». « Référence indéterminée » : inchangé. En v0.5, une île sortie de sous un glacier était « née » ; elle est désormais « révélée ». Les deux statuts comptent comme îles nouvelles.
  - **Inchangé.** Recettes des composites, seuils spectraux, unité minimale (0,05 km²), anneau de 2 à 4 pixels, seuils de l'anneau (au plus 10 % de terre, au moins 80 % de mer parmi les pixels déterminés, au moins 40 % de pixels déterminés), filtres de la terre nouvelle (ouverture 3 × 3, rayon inscrit ≥ 2 pixels), attribut `contact_glace_e8`, surfaces en EPSG:6931.
  - **Développement.** v0.6 est appliquée au pilote et aux 31 fenêtres v0.5. À ce stade, seules les corrections de bogues sont permises, pas les changements de règles ou de seuils ; tout changement serait signalé comme tel. Le code est ensuite figé : les empreintes SHA-256 de `scripts/analyze_region.py` et `scripts/tn_lib.js` seront inscrites ici avant tout calcul sur les cellules du test.
  - **Test indépendant v0.6 (plan fixé ici).**
    - Population : les bords des glaciers marins du Groenland hors des zones de développement. Unité : cellule de 10 km × 10 km de la grille EPSG:3413 (coins multiples de 10 km).
    - Base de sondage : cellules contenant au moins 0,25 km² de glace vers 2000 à moins de 1 km de l'océan du MNT (WBM = 1), calculé à 150 m. Exclues : cellules dont le centre est à moins de 30 km du rectangle du pilote, d'une fenêtre v0.5 ou d'une entrée géolocalisée du catalogue.
    - Strates : A, cellules contenant au moins 0,25 km² de glace vers 2000 devenue océan dans le MNT de 2011-2015 (zone de recul) ; B, les autres.
    - Tirage aléatoire simple sans remise dans chaque strate, graine 20261108 : 45 cellules en A, 15 en B.
    - Lecture de référence en aveugle, sans aucune sortie de la méthode : deux scènes TM ou ETM+ de 1984-1990 et deux scènes Sentinel-2 de 2022-2025, les plus claires parmi celles qui couvrent la cellule (août-septembre au-delà de 70° N, juillet-septembre en dessous), sur la cellule et une marge de 1 km, avec un quadrillage de 1 km. Le lecteur relève chaque île de 2022-2025 d'environ 0,05 km² ou plus dont le centre est dans la cellule, et la classe : nouvelle (en 1984-1990 sous la glace ou l'eau, ou rattachée par de la glace de glacier ou de la terre), préexistante (déjà entourée d'eau ou de banquise) ou indécidable. Le relevé est enregistré, avec son empreinte SHA-256, avant tout calcul v0.6 sur ces cellules.
    - Lecteur : Claude (assistant IA) pour le compte de l'auteur, seul lecteur. Une seconde lecture humaine sur les mêmes planches est demandée.
    - Calcul : fenêtre de 20 km × 20 km centrée sur chaque cellule (contexte de la topologie), même recette, code figé.
    - Cellule évaluable : au moins une scène TM et une scène Sentinel-2 lisibles sur la cellule, et au moins 3 observations à la référence et à la fin sur au moins la moitié des pixels côtiers de la cellule (à moins de 1 km de l'océan du MNT).
    - Correspondance : une île nouvelle de référence est retrouvée si une île v0.6 « née » ou « révélée » contient son point relevé ou passe à moins de 500 m.
    - Rappel : îles nouvelles de référence retrouvées sur îles nouvelles de référence, dans les cellules évaluables. Estimateur par le rapport, pondéré par la taille des strates, IC à 95 % par linéarisation ; proportion brute avec IC de Wilson en complément. Seuil : rappel ≥ 80 % (objectif 90 %), comme en v0.5.
    - Précision : îles v0.6 « née » ou « révélée » des cellules évaluables qui correspondent à une île nouvelle de référence, sur toutes ces îles v0.6. Même estimateur. Seuil : ≥ 80 %. Les détections sans correspondance sont ensuite revues avec leur contour (lecture non aveugle) pour séparer les oublis du lecteur des fausses détections ; les deux précisions, avant et après revue, sont publiées, et c'est celle d'avant revue qui juge le seuil.
    - Si un seuil n'est pas atteint, la méthode échoue : le résultat est publié tel quel, aucune règle n'est ajustée sur ces cellules, et une v0.7 demanderait un nouveau test.
    - Note d'exécution (9 novembre 2026, avant le tirage) : « Groenland » = cellule à moins de 20 km du Groenland (LSIB, voisinage carré de 2 cellules sur la grille de 10 km) et plus proche du Groenland que du Canada (distances LSIB à 1 km, minimum dans la cellule) ; cela écarte la côte de l'île d'Ellesmere le long du détroit de Nares. Points d'exclusion du catalogue : entrées situées entre 58° et 84,5° N et entre 75° et 8° O. Fractions de surface par moyenne des pixels de 150 m (`TN.frameV06`). Code du tirage : `scripts/sample_test_v06.py`.
- v0.6.1, 9 novembre 2026, **amendement de développement, avant tout calcul sur les cellules du test** (aucune cellule du test n'a encore été calculée ; seule la lecture en aveugle est en cours). Les règles v0.6 telles qu'écrites ont été appliquées aux 22 fenêtres v0.5 disposant de la bande aux6 (les fenêtres ZH ne sont pas encore calculées). Résultats de développement : 15 îles publiées sur 20 évaluables retrouvées (v0.5 : 12 sur ces 20) ; parmi les îles hors listes contrôlées en v0.5, 5 vraies sur 14 encore détectées et 3 fausses sur 12. Deux défauts sont apparus, d'où deux changements de règle (et non des corrections de bogue), décidés sur ces seules données de développement :
  - **A1 (R2', glace qui relie).** Sous la forme stricte, la glace de 1984-1990 posée sur une eau actuelle ne relie que dans le masque de glace de 2000. Les îles révélées entre 1990 et 2000 sont alors perdues (K35, Z03, W04 à W06) : la glace qui les reliait n'était plus là vers 2000. Leurs pixels de liaison sont aujourd'hui presque toujours libres de glace en fin d'été (glace dans 0 à 9 % des observations 2022-2025), alors que la banquise persistante du nord-est, que R2' vise, l'est encore dans 26 à 49 % des observations. Nouvelle règle : sur une eau du MNT, la glace jamais vue ouverte en 1984-1990 (w2 = 0, n2 ≥ 5) relie si elle est dans le masque de glace de 2000 **ou** si le pixel est aujourd'hui libre de glace en fin d'été (i8 ≤ 0,2 n8, n8 ≥ 5). Effet en développement : 18 îles publiées sur 20 ; 7 vraies hors listes sur 14 ; 4 fausses sur 12. Risque connu : une île préexistante entourée d'une banquise d'été disparue depuis serait dite révélée (cas P19 du pilote).
  - **A2 (R3, neige tardive).** R3 est gardée pour la terre nouvelle mais retirée de la topologie des îles (emprise et anneau), où la terre « possible » sous la neige ou la glace sale soudait des îlots à leurs voisins (W07, W20, W21). Effet en développement, avec A1 : 18 sur 20 ; 10 vraies sur 14 ; 4 fausses sur 12.
  - Essayé et non retenu : relever à 10 le rapport de R6b (une vraie de plus, une fausse de plus).
  - Les chiffres de développement figurent dans `results/developpement_v06*_fenetres.csv` et `*_hors_listes.csv`. Le pilote (v0.6.1) sera recalculé dès que sa bande aux6 sera disponible ; ce sera aussi du développement.

- v0.6.1, 9 novembre 2026 (22 h 40, heure de Paris), **scellement de la lecture en aveugle (lecteur 1) et gel du code, avant tout calcul de la méthode sur les cellules du test.** Aucune fenêtre de test n'a été exportée ni calculée à ce stade.
  - Lecture : 60 cellules relevées ; 35 évaluables (25 dans la strate A, 10 dans la strate B) ; 25 non évaluables (15 sans aucune scène TM de juillet-septembre 1984-1990, 10 dont les scènes TM couvrent moins de 90 % de la cellule ou sont nuageuses ou saturées). Six îles relevées dans les cellules évaluables : une nouvelle, révélée par le recul d'un glacier (cellule 18, case H8, environ 2,5 km²), et cinq préexistantes (cellules 18, 47 et 52). Aucune île classée « indécidable ».
  - Précisions de lecture fixées en cours de lecture, sans voir de sortie de la méthode (détail dans `test_v06/LECTURE.md`) : seuil de couverture de 90 % par période ; scènes TM de rangs 2 et 3 quand les rangs 0 et 1 ne suffisent pas ; scènes Sentinel-2 dont l'emprise contient la cellule (ou mosaïque du jour quand aucune tuile seule ne la contient) ; la neige sur la terre ne rend pas une scène illisible ; transfert des images par vignettes WebP faute de place sur le Drive.
  - Empreintes SHA-256 des fichiers de lecture :
    - `test_v06/releve_lecteur1.csv` : `3cfa284d8023fbb335b21322d5a64e6b19892ba0e23117154673889f0c2a24bb`
    - `test_v06/LECTURE.md` : `7b06362c7b34ae2c9fb4bc55d169d611f7120eaf560caeda103938ef48548a5b`
    - `test_v06/labels.json` : `9e40f1c6abc424d79a695ecb429dd923f2be9fde3cfacea2512fcff7127438c3`
    - `test_v06/labels_b.json` : `d99bfbe98038926f32ea1609e65f2f35fb84819323df4cd6a88f4551fad645c5`
    - `test_v06/labels_c.json` : `7083c968ca33507ecf3ff45c36ae400add29ee981773280d08d5e621c28263bc`
    - `test_v06/labels_tmx.json` : `e471ccca53991845af6235e5b3fd9b08d7d17206d1438ea269f0e0de0aaa3c87`
    - `test_v06/labels_s2w.json` : `2418fd6cbd1e0d2a8bb388bc3343ef793fc6ba8512898db98cc90135889d875e`
  - **Code gelé** pour le test (v0.6.1, options `--rules v06 --r2 open --r3_islands no`, R6b à 3) :
    - `scripts/analyze_region.py` : `ddc6968832d03eba421f4ab60db8a4dcebcb6d72df0520326e02a7d14a24b782`
    - `scripts/tn_lib.js` : `62664d039b553ecb7925b62b739a5471aeb3fb53a0cc0497a8d6e6d3fc27db96`
  - Suite prévue, sans changement possible : export des fenêtres de 20 km (668 × 668 pixels à 30 m) des 35 cellules évaluables, calcul par `scripts/run_test_v06.py`, puis appariement et estimation par `scripts/evaluate_test_v06.py` (estimateur par quotient stratifié sur la sous-population évaluable, appariement à 500 m). Les détections sans correspondance seront ensuite revues (lecture non aveugle, signalée comme telle).

- v0.6.1, 9 novembre 2026 (23 h, heure de Paris), **entrées du test figées avant calcul.** Les 35 fenêtres (668 × 668 pixels, 3 bandes, EPSG:3413) ont été calculées dans Earth Engine par `TN.testWinImg`, transférées par le dossier Téléchargements (archives `tn_t06_part00.tar` à `tn_t06_part11.tar`) et placées dans `test_v06/raw/win_XX.tif`. Empreintes dans `test_v06/raw/SHA256_windows.txt` ; empreinte de ce manifeste : `6bbf0fc97e814dbddb007bc8b2a8636114aabf37191c64502d5dc28b3853d18a`. Aucune sortie de la méthode n'a encore été produite sur ces fenêtres.

- v0.6.1, 9 novembre 2026 (23 h 30, heure de Paris), **résultat du test indépendant : échec.** Calcul par `scripts/run_test_v06.py` (code gelé, empreintes vérifiées par le script), estimation par `scripts/evaluate_test_v06.py`, sans aucune modification.
  - Cellules : 60 tirées ; 35 lisibles par le lecteur ; **26 évaluables** après le critère de couverture côtière (19 en strate A, 7 en strate B ; 9 cellules lisibles écartées parce que moins de la moitié des pixels côtiers ont 3 observations aux deux époques : 8, 11, 33, 34, 37, 39, 50, 52, 54).
  - Îles nouvelles de référence dans les cellules évaluables : 1 (cellule 18, révélée, environ 2,5 km²). **Retrouvées : 0.** La méthode délimite bien l'île (2,65 km², à 0 m du point relevé) mais la classe préexistante.
  - Détections nées ou révélées dans les cellules évaluables : 3 ; **correctes : 0.**
  - Rappel 0/1 (IC de Wilson à 95 % : 0 à 0,79) ; précision 0/3 (IC de Wilson : 0 à 0,56). L'estimateur par le rapport stratifié donne 0 avec une erreur type nulle, faute de variabilité ; seuls les intervalles de Wilson ont un sens ici. **Verdict pré-enregistré : échec** (seuils 0,8 et 0,8).
  - Revue non aveugle des détections sans correspondance (après le verdict, signalée comme telle ; détail dans `test_v06/revue_non_aveugle/revue.csv`) : les trois sont fausses (glace couverte de débris au front d'un glacier ; affleurement au bord d'un glacier ; corps rocheux encore au contact de la glace). Précision après revue : 0/3.
  - Conformément au protocole, aucune règle n'est ajustée sur ces cellules. Les inventaires satellitaires v0.6.1 sont publiés comme non validés ; une v0.7 exigerait un nouveau tirage et une nouvelle lecture en aveugle. Le test a une faible puissance (une seule île nouvelle de référence) : il montre surtout que, dans ce cadre, les erreurs viennent de la glace (glace de glacier mal reconnue en 1984-1990, mélange de glace pris pour de l'eau, débris sur la glace pris pour de la terre).

- v0.7.0, 10 novembre 2026 (vers 10 h 30, heure de Paris), **gel de la méthode v0.7.0 et pré-enregistrement d'une validation externe, avant tout calcul sur les tuiles du Groenland.**
  - **Méthode** (`pipeline/ee/tn_v07.js`, `pipeline/python/v07_status.py`) : dépistage vectoriel dans Earth Engine, tuile par tuile, puis vérification visuelle datée des candidates. Corrections des défauts du test v0.6.1 et du développement :
    - D1 référence = première époque lisible parmi R84 (1984-1990), R91 (1991-1995), R96 (1996-2002) ;
    - D2 glace « reliante » seulement si posée (hors eau du MNT) ou dans le masque de glace 2000 ;
    - D3 la mer finale est l'eau dans au moins 75 % des années lisibles 2022-2025 (le mélange n'est plus de la mer) ;
    - D4 la terre finale est la terre dans au moins 75 % des années lisibles (débris sur glace écartés) ;
    - D5 états par époque (R84, R91, R96, L03, L08, L13, L18) conservés pour chaque île ;
    - D6 l'emprise d'une île comprend sa glace posée (île Warming manquée sinon ; un nunatak ou un rocher de marge se fond dans son glacier et sort du filtre) ;
    - D7 datation : séparation entre le début de la dernière époque reliée et la fin de la première époque isolée après laquelle l'île n'est plus jamais reliée par de la roche ou de la glace posée ; un contact ultérieur est noté « contact transitoire » ;
    - D8 au plus 12 scènes par an (les moins nuageuses) ; vectorisation avec tileScale 16 ;
    - D9 genèse : roche ≥ 50 % de l'emprise à la référence → « détachée », sinon « dégagée de la glace » ; emprise d'eau → « émergée » ;
    - D10 rattachement de référence par connexité : une île était reliée si un polygone de roche ou de glace posée (pont fort) ou de glace persistante sur l'eau (pont faible) qui la touche atteint le bord d'une fenêtre de max(1 km, 0,5 × √aire) autour d'elle ; sans pont, elle était isolée ;
    - seuils : époque lisible si emprise lisible ≥ 0,5 et anneau lisible ≥ 0,6 ; candidate seulement avec au moins 3 époques historiques lisibles (sinon « lecture insuffisante », couche secondaire) ; priorité de vérification P1 (pont fort, anneaux lisibles ≥ 0,8), P2, P3.
  - **Développement** (10 tuiles de 30 km : UPS, C17, C20, C02, Z10, Z11, K27, PMB, C47, T18 ; les quatre cellules C02, C17, C20 et T18 du test v0.6.1 sont désormais des données de développement). Sorties dans `v07/dev/dev_e.csv`.
    - Îles nouvelles connues des tuiles : K01, W04, W05, W06, W08, K27, P_MB01, Warming (Z10), Kap Deichmann (Z11) : **9 candidates sur 9**. W07 n'est pas encore une île stable en 2022-2025.
    - Îles anciennes publiées (formées avant 1985) dans les tuiles : Z13, Z14, Z17 : **3 préexistantes sur 3**.
    - Fausses détections du test v0.6.1 : cellule 2 (C02) plus aucune île ; cellule 20 (C20) seulement « lecture insuffisante » ; cellule 17 (C17) le rocher de 5 km² reste « contact_glace » (pont faible par du mélange persistant), à écarter par la vérification.
    - Cellule 18 (T18) : la série datée montre une glace qui revient autour de l'île après des années d'eau libre (1994-1997 libre, 2000 prise) : du mélange autour d'une île ancienne et nommée (Simiilagajia). L'étiquette « île nouvelle » de la lecture v0.6.1 est donc douteuse.
    - Datation automatique contredite sur trois îles connues (Warming 2008-2017 contre 2004 publié ; Kap Deichmann 1991-2002 contre 2016-2017 ; K27 2003-2012 contre 2017) : la fourchette automatique est indicative ; les dates du catalogue viennent de la vérification visuelle seule.
    - Candidates inconnues des tuiles de développement, à vérifier : C17 0,111 km² (65,534° N, 39,374° O), K27 0,092 km² (64,465° N, 40,446° O), PMB 0,085 km² (74,817° N, 56,635° O), UPS 0,122 km² (72,750° N, 54,656° O).
  - **Code gelé** (SHA-256) :
    - `pipeline/ee/tn_v07.js` : `472773cdfb988e8ebe44cdc9d2d6f4280fdac2cf2e35af8b0292e4e4afc12e02`
    - `pipeline/ee/tn_lib.js` : `62664d039b553ecb7925b62b739a5471aeb3fb53a0cc0497a8d6e6d3fc27db96`
    - `pipeline/python/v07_status.py` : `5da08f2628fdabe24ff828cac5b7d587299baf0fa44b9c2e83f47bbcfe79b56f`
  - **Couverture** : 455 tuiles fines (noyaux de 30 km, tuiles de 40 km, 30 m) dont le noyau contient de l'océan à moins de 2 km de la glace du masque GIMP 2000, et 115 tuiles larges (noyaux de 100 km, tuiles de 120 km, 90 m, îles de 2 km² et plus) couvrant les mêmes noyaux, pour les grandes îles qui débordent une tuile fine. Une île de la passe large à moins de 500 m + rayon équivalent d'une île de la passe fine est écartée au profit de celle-ci. Ordre de calcul aléatoire (graines 20261110 et 20261111). Listes : `tiles_fine.json` (`8ceb65b41fd4b9d2fb1b99e4d666b6c1b526dd337a5dd7f01f570893f4492796`), `tiles_large.json` (`b8c7971eaa81986972a30ff8a7a11ffec679dbe7f3015ac3771f6a229829f194`). Hors champ de cette version : îles des lacs, du reste de l'Arctique et du monde.
  - **Validation externe pré-enregistrée** (`validation/v07/validation_set_v07.csv`, `254003df7bfce67198f855dafa5d24ed4aa683acfd370c6e32c89912fd330dda`) : îles du Groenland publiées par d'autres (Ziaja et Ostafin 2019 ; Ziaja et Haska 2023 ; Kavan et al. 2025), hors îles vues au développement.
    - Positives P : séparation publiée en 1991 ou après (26 îles : K11 à K17, K26, K28, K29, Z08, Z09, Z21 à Z26, Z30, Z33, ZH01 à ZH06).
    - Négatives N : formées avant 1981 (Z12, Z16, Z27, Z32) ; N2 : formées avant 1985 (Z15, Z18, Z20). Écartées : dates qui chevauchent 1984-1990 (Z19, Z28, Z29, Z31, Z34).
    - Détection : une île de statut candidate (née, révélée, contact_glace, à vérifier, nouvelle tardive) à moins de 500 m + rayon équivalent du point publié. Toutes les positives et négatives sont dans un noyau de tuile fine (vérifié avant calcul).
    - **Critères** : méthode validée pour les îles de retrait glaciaire du Groenland si le rappel sur P est d'au moins 21/26 (0,80) et si au moins 6 des 7 négatives N et N2 sont préexistantes ou absentes des candidates. Sinon, le dépistage est publié comme non validé. Intervalles de Wilson à 95 %. La précision des candidates sera mesurée par la vérification visuelle, pas par cette validation.
    - Limite : ces listes publiées ne sont pas exhaustives et leurs dates ne sont pas toutes vérifiées ; une île publiée que la méthode classe préexistante sera relue sur images avant d'être comptée comme manquée ou comme erreur de la liste, et les deux décomptes seront donnés.
  - **Vérification des candidates** (lecteur 1 : l'auteur des calculs, qui voit la sortie de la méthode ; lecteur 2 à venir) sur des séries datées de scènes Landsat (1985 à 2024, une par an choisi, la moins nuageuse) :
    - V1 existence : l'île est entourée d'eau libre sur les deux scènes claires les plus récentes ;
    - V2 rattachement : sur la première scène claire, l'emprise était sous la glace ou reliée par de la roche ou par une glace continue avec un glacier ; une glace qui revient après une année d'eau libre est du mélange ou de la banquise (île préexistante) ;
    - V3 date : entre la dernière scène où le lien est visible et la première scène d'eau libre qui n'est plus suivie d'un lien ;
    - V4 doute : si V1 ou V2 ne peut être tranché à la résolution de la série, la candidate reste « à vérifier » (niveau C) et n'entre pas au catalogue.
  - **Premières mentions** des îles confirmées : listes publiées du catalogue, données de Kavan et al. 2025 (nouvelles côtes), OpenStreetMap (côte, île, nom), noms de lieux, recherche bibliographique ; classes `known`, `first_scientific_report`, `first_report` comme en v0.6.
  - **Budget de calcul** : quota Earth Engine de 150 EECU-heures par mois (31,9 % consommés le 10 novembre à 9 h 30). Si le quota s'épuise, les tuiles restantes seront calculées en décembre ; l'ordre aléatoire garde alors un sous-échantillon sans biais, et la couverture atteinte sera indiquée avec les résultats.
