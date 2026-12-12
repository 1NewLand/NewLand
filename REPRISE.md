# Reprise — état au 6 décembre 2026

- **6 déc., 23 h (Paris) — fin de la 0.12.0.** Seconde lecture de l'auteur : TN-0127, TN-0147, TN-0148 et TN-0157 validées (TN-0157 reste une terre rattachée) ; ORCID ajouté ; phrase de l'auteur ajoutée au résumé (198 mots) ; question préalable à la revue abandonnée (choix de l'auteur). Carte interactive terminée et testée (`docs/index.html`, visionneuse Earth Engine `docs/ee/newland_viewer.js`, guide `docs/README_MAP.md`) ; mise en ligne à faire par l'auteur (GitHub Pages, application Earth Engine `newland`). Reste avant soumission : texte de l'article à réécrire par l'auteur (politique d'IA de GEUS Bulletin), invites de `AI_DECLARATION.md`, dépôt Zenodo, adresse de la carte.
- **6 déc., 15 h (Paris) — version 0.12.0.** Catalogue 162 entrées (156 actives, 6 retirées), 18 premières mentions
  (17 au Groenland, TN-0127 en Alaska). Corrections après le contrôle de l'auteur (TN-0089, TN-0110 retirée, TN-0112),
  TN-0126 reclassée connue, balayage de complétude (+16), fichiers CSV réparés, validateur renforcé
  (`CHANGELOG.md`, `validation/v012/`). Article restructuré au modèle GEUS (document Claude « NewLand: a curated data
  set… » et `docs/paper_v012/manuscript_v0.12.0.md`) ; dossier de dépôt mis à jour. **Avant soumission, à faire par
  l'auteur** : relecture de TN-0127, TN-0147, TN-0148 et TN-0157 (`validation/v012/FICHE_RELECTURE_AUTEUR.md`) ;
  réécriture du texte de l'article par lui-même (politique d'IA de GEUS Bulletin : pas de texte généré par une IA) ;
  invites de `AI_DECLARATION.md` à compléter ; question préalable à la revue ; ORCID, Zenodo, soumission.

- **1er déc., 10 h 20 (Paris)** : test pré-enregistré de v0.11.0 lancé (étage 1 sur 14 cellules, 28 tâches vers
  `tn/v011test/`), journal `validation/v011/RESULTATS_TEST_v011.md`. Ensuite : lire l'étage 1, lancer l'étage 2 sur les
  candidates ≤ 5 km² (lots de 30), statuts, appariement (§3 du cadre), rappel principal et intervalle de Clopper-Pearson.
- **Perte du dépôt de travail (environnement cloud remplacé dans la nuit du 30 novembre au 1er décembre).** Reconstruits
  à l'identique (empreintes vérifiées) : code gelé v0.11.0 et statut, listes de référence, cadre du test, `tn_lib.js`.
  Base de travail restaurée depuis `newland-v0.7.1.zip` (état du 14 novembre, catalogue de 125 entrées). Encore à
  reconstruire depuis l'historique de la session (opérations d'écriture rejouables) : protocole et préenregistrements
  v0.8 à v0.10 (échantillons p1-p3), validation v0.10 (lecture scellée p1, contrôles), notes et spécifications v0.11,
  remarques du catalogue du 28 novembre, `tn_v10.js` (le calcul utilise la copie de page vérifiée c580332f…).
- Archive de secours : `/mnt/user-data/outputs/newland_recup_v011_2026-12-01.tgz`.
- Garder l'onglet Earth Engine au premier plan (en arrière-plan, Earth Engine ne répond qu'environ une fois par minute).
- **2 déc., 3 h 54 (Paris)** : navigateur intégré injoignable (ordinateur non relié) ; aucune lecture. Lecture
  suivante programmée à 8 h 37. Ne pas passer par Chrome sans l'accord de l'auteur.
- **2 déc., 8 h 17 (Paris)** : navigateur intégré joignable mais session Google déconnectée (Earth Engine renvoie au
  choix du compte). Reconnexion demandée à l'auteur ; ensuite réinjecter depuis localStorage et reprendre la lecture.
- **2 déc., 8 h 30 (Paris)** : reconnexion faite ; page réinjectée (empreintes vérifiées ; aides du test dans
  `localStorage` `__tn_helpers2_v011test`). Seuil de rappel de 80 % hors d'atteinte (au mieux 4 sur 11). En attente :
  niveau 1 de (-88, 51), repli 60 m de (-78, 31), lot d'étage 2 `s2_c4`.
- **2 déc., 10 h 40 (Paris)** : rappel principal 3 sur 10 tranchées (Tirizis en attente : final 3 ou 4 sur 11).
  Première lecture IA des 21 objets hors référence : aucune découverte ; Boatin (île nouvelle connue hors liste) retrouvée.
  En attente : lot `s2_c5` ; (-88, 51) selon la règle (niveau 1 à 30 m si réussi avant 17 h 34 UTC, sinon repli à 60 m).
- **2 déc., 12 h 50 (Paris)** : `s2_c5` lu (2 écartées rattachées). Seul reste (-88, 51) : règle à appliquer après
  17 h 34 UTC, puis étage 2 (lot `s2_c6`), appariement de Tirizis et résultat final.
- **5 déc., 8 h 30 (Paris)** : test v0.11 terminé (journal, section du 5 décembre). Rappel 3/11, précision des
  « nouvelles » 1/9, aucune découverte à la première lecture. Seconde lecture par l'auteur à proposer.
- **5 déc., 9 h (Paris)** : version 0.11.1. Catalogue 146 entrées (+21, `tools/add_v011.py`) : TN-0126 (Nouvelle-Zemble)
  et TN-0127 (bras Barry, Alaska), premières mentions à confirmer (second lecteur, antériorité complète) ; TN-0128 à
  TN-0131 îles nouvelles déjà signalées (Kouznetsova, baie de Vize, cap Caledon, Boatin) ; TN-0132 à TN-0146 îles des
  gazetiers (niveau C). Candidates +14. Lectures du criblage v0.10 récupérées dans `/home/claude/tn/recup/`.
- **5 déc., 9 h 30 (Paris)** : publication préparée. Revue retenue : GEUS Bulletin (DATA ARTICLE | SHORT). Article (document
  Claude « New islands of the satellite era (1972–2025) — manuscript ») et dossier de dépôt (document « Dossier de dépôt —
  NewLand 0.11.1 ») rédigés. Archives `newland-v0.11.1-data.zip` et `-full.zip`, figures et GeoPackage dans
  /mnt/user-data/outputs/newland_v0.11.1/. Avant soumission : seconde lecture TN-0126/0127, recoupement Kavan et al. 2025,
  noms groenlandais, question préalable à l'éditeur.
