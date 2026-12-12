# Lecture de référence du test indépendant v0.6

Ce dossier contient les planches et le relevé du test indépendant de la méthode v0.6 (plan dans `PROTOCOLE.md`, entrée v0.6 du 8 novembre 2026).

## Planches

Une planche par cellule tirée (`planches/tn_t06_cell_<ordre>_<cellule>.jpg`). Chaque planche montre la même zone de 12 km × 12 km (la cellule de 10 km dans le cadre jaune, plus une marge de 1 km), en projection EPSG:3413 (nord en haut à peu près au centre du Groenland) :

- en haut : les deux scènes Landsat TM ou ETM+ de 1984-1990 les plus claires (proche infrarouge, rouge, vert : la végétation et la terre nue en brun-rouge, l'eau en noir ou bleu sombre, la glace et la neige en blanc ou cyan) ;
- en bas : les deux scènes Sentinel-2 de 2022-2025 les plus claires, mêmes couleurs.

Le quadrillage est de 1 km : colonnes A à J d'ouest en est, lignes 1 à 10 du nord au sud. Aucune sortie de la méthode n'apparaît sur les planches.

## Ce qu'on relève

Pour chaque cellule :

1. **Évaluable ?** Oui si au moins une scène de chaque période est lisible sur la cellule (peu de nuages, pas d'image manquante). Sinon, noter la raison.
2. **Chaque île de 2022-2025 dont le centre est dans le cadre jaune** et dont la surface dépasse environ 0,05 km² (un carré d'environ 220 m de côté, soit un cinquième de case). Une île est une terre entourée d'eau ; de la glace de mer ou des glaçons autour ne l'empêchent pas d'être une île, un glacier qui la touche, si.
3. Pour chaque île, sa classe :
   - **nouvelle, née** : en 1984-1990, sa surface était sous l'eau ou sous la glace d'un glacier qui ne la reliait à aucune terre ;
   - **nouvelle, révélée** : en 1984-1990, elle était rattachée à une terre ou à un glacier plus grand par de la glace de glacier ou par de la terre ;
   - **préexistante** : déjà entourée d'eau ou de banquise en 1984-1990 ;
   - **indécidable** : les images ne permettent pas de trancher (nuages, neige, glace de mer qui cache le chenal, résolution).

## Fiche

Une ligne par île, dans `releve_lecteur1.csv` (premier lecteur) ou `releve_lecteur2.csv` (second lecteur) :

| Colonne | Contenu |
|---|---|
| `ordre`, `cellule` | Numéro et identifiant de la cellule (nom du fichier) |
| `evaluable` | `oui` ou `non` (une ligne sans île si la cellule n'en contient pas, ou si elle n'est pas évaluable) |
| `raison` | Si non évaluable |
| `ile` | Numéro de l'île dans la cellule (1, 2, …) ; vide si aucune île |
| `case` | Case du quadrillage contenant le centre de l'île (par exemple `D7`) |
| `quart` | Position dans la case : `C` (centre), `NO`, `NE`, `SO`, `SE` |
| `taille` | `P` (moins de 0,2 km²), `M` (0,2 à 1 km²), `G` (plus de 1 km²) |
| `classe` | `nee`, `revelee`, `preexistante` ou `indecidable` |
| `confiance` | `sure` ou `douteuse` |
| `note` | Ce qui a été vu, en quelques mots |

Le relevé du premier lecteur est fait avant tout calcul de la méthode sur ces cellules ; son empreinte SHA-256 est inscrite dans `PROTOCOLE.md`. Le second lecteur ne doit pas consulter le premier relevé ni les résultats de la méthode avant d'avoir fini.

## Précisions ajoutées pendant la lecture (9 novembre 2026, avant tout calcul de la méthode sur les cellules tirées)

Ces règles ont été fixées en cours de lecture, sans avoir vu aucune sortie de la méthode sur les cellules tirées (les fenêtres de test n'ont pas encore été exportées) ; elles s'appliquent à toutes les cellules, y compris celles déjà relevées.

1. **Seuil de couverture.** Une cellule est évaluable si, pour chaque période, les scènes disponibles (réunion des scènes de la planche, et des rangs 2 et 3 pour TM) couvrent au moins 90 % de la cellule sans nuages, sans saturation et sans données manquantes. En dessous, la cellule est non évaluable, même si la partie couverte est nette. La neige sur la terre ne rend pas une scène illisible : elle n'empêche pas de distinguer l'eau du reste, ce qui suffit pour les classes d'îles (une île révélée est rattachée à une terre ou à un glacier, une île préexistante est entourée d'eau ou de banquise). Quand la neige ou la glace de mer empêche de classer une île particulière, celle-ci est classée « indécidable ». Cette précision a été fixée le 9 novembre en cours de lecture, avant tout calcul de la méthode ; elle a fait passer les cellules 20, 37 et 39 de « non évaluable » (neige) à « évaluable » ; les cellules 1 et 14 restent non évaluables (nuages, saturation, couverture insuffisante).
2. **Scènes TM supplémentaires.** Quand les deux premières scènes TM (rangs 0 et 1 de la liste des quatre meilleures) ne rendent pas la cellule lisible, on regarde aussi les rangs 2 et 3 de la même liste. Ainsi la cellule 15 devient évaluable avec la scène du 1985-08-29 (rang 3) ; les cellules 1 et 14 n'ont pas de rang 2 ou 3 ; pour la cellule 19, les rangs 2 et 3 s'arrêtent au même bord de trace.
3. **Scènes Sentinel-2 couvrantes.** Quand les deux scènes Sentinel-2 de la planche ne couvrent pas la cellule ou laissent un doute, on prend les deux scènes de juillet-septembre 2022-2025 les moins nuageuses dont l'emprise contient toute la cellule (fonction `__s2cov` de `pipeline/ee`). Cela a servi pour les cellules 11, 17, 18 et 19 ; leurs étiquettes sont dans `labels_b.json`.
4. **Transfert sans Drive.** Faute de place sur le Drive, ces planches sont tirées de vignettes calculées par Earth Engine (même grille, 15 m pour Sentinel-2, 30 m pour TM), assemblées dans le navigateur en une mosaïque WebP (qualité 0,85 à 0,9) et décodées par `scripts/fr_unpack.py` et `scripts/tmx_unpack.py` dans `frames_b/`. La compression rend l'image un peu moins nette mais ne change pas la grille.
5. **Îlots sous le seuil.** Les îlots nettement plus petits que 0,05 km² sont mentionnés dans la note quand ils sont visibles, mais ne sont pas relevés comme îles.
