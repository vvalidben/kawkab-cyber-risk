# Kawkab Assurances — mission EMSI Bac+5

**État courant : Sprint 6 achevé.** [PRA cyber R02](analysis/pra_cyber_R02.md), [objectifs de reprise](analysis/objectifs_reprise.md), [exercices conçus](analysis/exercice_restauration_crise.md), [acceptations proposées](analysis/acceptations_proposees.md), [communication](analysis/communication_consultation.md), [KRI/revues](analysis/kri_surveillance.md) et [notifications sourcées](analysis/notifications_obligations.md).

Budget PA2120/marge 80 et scores du Sprint 5 conservés. Objectifs proposés RTO 6/18/36 h et RPO 15/30/120 min, pas capacités acquises. Aucun exercice, contrôle, acceptation ou envoi réellement exécuté. Les sections Sprint 1–5 ci-dessous sont historiques ; le statut courant est dans PROJECT_STATE.

Contrôle courant : `python -X utf8 analysis/validate_sprint6.py`, [rapport de validation](results/validation_sprint6.md). Il contrôle la conception et des calculs synthétiques, pas une reprise réelle.

**État historique : Sprint5 achevé.** [Évaluation et DP1](analysis/evaluation_risques.md), [portefeuille](analysis/portefeuille_traitement.md), [budget](analysis/budget_traitement.md), [feuille12 mois](analysis/feuille_route_12_mois.md), [cibles et DP2](analysis/registre_residuel_cible.md).

PA recommandé : **2 120 kMAD, marge80**, sept lots catalogue entiers. Aucun achat/déploiement, aucune acceptation. Actuel réparé :5 Critiques/7 Élevés ; cible conditionnelle :3 Critiques/8 Élevés/1 Modéré, tousC. DP1 permet la planification conditionnelle ; DP2 ne démontre pas l’acceptabilité globale. Lire PROJECT_STATE pour les risques, dépenses inconnues et portes d’engagement.

**Contrôle historique Sprint5 : `python -X utf8 analysis/validate_sprint5.py`.** Les sections Sprint1–4 ci-dessous sont historiques ; leurs mentions de modèles/cibles absents ou d’anciens comptes de niveaux ne sont pas le statut courant. Le JSON catalogue conserve l’état initial de la source ; la recommandation actuelle est dans `data/treatment_portfolio.json`.

**État historique : Sprint4 achevé.** Modèles actuels R02/R05, SLE/ARO/ALE, deux simulations annuelles, graphiques et sensibilités exécutés. Lire [la synthèse financière](analysis/quantification_financiere.md), [les hypothèses](analysis/hypotheses_financieres.md), [la reproduction](models/README.md) et [PROJECT_STATE](PROJECT_STATE.md).

Le contrôle historique Sprint4 est `python -X utf8 analysis/validate_sprint4.py`, avec [résultats de validation](results/validation_sprint4.md) et rejeu des huit fichiers numériques. Les sections Sprint1–3 ci-dessous décrivent les étapes historiques ; leurs mentions « pas encore de modèle » ne sont plus le statut courant. Les cotations ordinales restent préliminaires, les paramètres financiers sont en confianceC ; aucun traitement ou résiduel cible.

Évaluation et traitement des risques cyber d’un assureur marocain fictif. Travail académique en français pour quatre consultants ; aucun développement d’application.

Lire d’abord [PROJECT_STATE.md](PROJECT_STATE.md) à chaque reprise. Les Sprints 1 et 2 couvrent la fondation puis le contexte, l’inventaire, le droit et les critères. Le Sprint3 ajoute les douze scénarios et leur appréciation inhérente/actuelle préliminaire, sans cible ni modèle financier. Les états antérieurs sont conservés dans `results/historique/avant_sprint1/` et `avant_sprint2/` et `avant_sprint3/`. Le statut de vérification courant est dans PROJECT_STATE ; aucune évaluation finale n’est encore produite.

## Source et dates

- Original : `C:/Users/us/Downloads/Kawkab_Assurances_Enonce_EMSI.pptx`.
- Copie conservée sans modification : [sources/Kawkab_Assurances_Enonce_EMSI.pptx](sources/Kawkab_Assurances_Enonce_EMSI.pptx).
- Extraction brute OOXML : [sources/enonce_extrait.md](sources/enonce_extrait.md), et `data/source_extraction.json`. Cette version conserve l’ordre interne des objets, où les pieds de page peuvent précéder le corps.
- Lecture organisée : [sources/enonce_ordre_lecture.md](sources/enonce_ordre_lecture.md), disposition `data/source_layout.json` et sept tableaux `data/source_tables.json`.
- Inventaire des 21 slides et références : [sources/inventaire_sources.md](sources/inventaire_sources.md).
- Arrêté du cas : **30 novembre 2026**, explicitement confirmé par l’énoncé, diapositive 5.
- Date de préparation de ce lot : **18 décembre 2026**, fuseau Africa/Casablanca. Une recherche postérieure ne devra pas conduire à appliquer rétroactivement une disposition.

## Organisation

| Dossier | Usage |
|---|---|
| sources | Énoncé original, instructions, extraction, futures sources officielles |
| data | Données du cas transcrites avec unités et provenance |
| analysis | Scripts de collecte, registre des preuves, hypothèses, décisions et exigences |
| models | Futurs calculs SLE/ARO/ALE et simulation reproductible |
| results | Résultats et journal de validation réellement exécutée |
| slides | Structure proposée, puis contenu et notes de la présentation |
| deliverables | Livrables finaux uniquement ; vide à ce stade |

## Reproduire la collecte initiale, puis conserver le suivi courant

Python 3, bibliothèque standard uniquement, depuis `kawkab-cyber-risk/` :

```powershell
python -X utf8 analysis/extract_source.py
python -X utf8 analysis/inspect_source_layout.py
python -X utf8 analysis/prepare_source_data.py
python -X utf8 analysis/enrich_sprint1_ledgers.py
python -X utf8 analysis/build_sprint1_foundation.py
python -X utf8 analysis/build_requirements_matrix.py
python -X utf8 analysis/validate_sprint1.py
```

Ces scripts lisent la copie et reconstruisent les extractions. Ils n’altèrent pas l’original. Les données JSON sont en UTF-8. F01–F09 et M01–M12 sont des identifiants internes de traçabilité ; P01–P15 et I01–I05 viennent de l’énoncé. L’enrichissement suit obligatoirement `prepare_source_data.py`, qui ne reconstruit que les champs initiaux.

La séquence ci-dessus représente le **lot Sprint 1** ; elle recrée sa matrice de 36 exigences. Pour l’état courant après Sprint 2, exécuter ensuite la séquence suivante, qui rétablit l’enrichissement juridique et les 41 exigences. Ne pas interpréter l’ancien validateur Sprint 1 comme le contrôle du suivi augmenté.

```powershell
python -X utf8 analysis/build_service_asset_inventory.py
python -X utf8 analysis/build_legal_register.py
python -X utf8 analysis/update_sprint2_tracking.py
python -X utf8 analysis/validate_sprint2.py
```

Les textes d’analyse, seuils et propositions sont versionnés dans les fichiers Markdown/JSON. Les scripts les vérifient ; ils ne constituent pas une approbation par Kawkab. Les sources juridiques consultées, leur statut temporel et les copies effectivement archivées figurent dans `data/legal_register.json` et `sources/juridique/download_manifest.json`. Le journal de lecture précise les échecs d’archivage et les inspections accomplies. Les dépendances de rendu PDF sont locales dans `.tools/python/`, séparées des livrables ; les validations courantes n’en ont pas besoin.

Les vues déjà inspectées sont conservées dans `sources/lecture_formes/`, avec leurs empreintes dans `data/visual_review.json`. Le script facultatif `analysis/render_source_shapes.ps1` peut les régénérer avec System.Drawing sur Windows ; il ne remplace pas une inspection visuelle. Une image modifiée doit être revue avant de mettre à jour son empreinte. Le registre de revue n’est pas réécrit automatiquement. Aucune modification de politique système n’est nécessaire au traitement documentaire.

`validate_source_data.py`, `validate_sprint1.py` et leurs résultats sont conservés pour les étapes antérieures. Le contrôle historique Sprint2 est **`validate_sprint2.py`**, résultat **`results/validation_sprint2.*`**. Après ajout des scénarios, utiliser le validateur Sprint3 ci-dessous ; celui du Sprint2 vérifiait expressément leur absence. Il teste notamment les frontières numériques et les 25 combinaisons abstraites V/I, sans coter un scénario du cas.

## Contraintes de restitution

22 diapositives principales, annexes si nécessaire, 20 minutes à quatre voix, puis 10 minutes de questions. Le fichier fourni contient 21 diapositives d’énoncé ; aucun gabarit de réponse de 22 diapositives n’y figure. La structure du dossier `slides/` sera donc une proposition de notre équipe. Aucun rapport Word.

Budget additionnel année 1 : **2 200 000 MAD = 2 200 kMAD**. Coûts partagés comptés une fois. Aucune interruption planifiée pendant l’ouverture des agences ou du centre d’appels.

Une seule démarche ISO/IEC 27005:2022, enrichie par NIST SP 800-30 Rev. 1. Distinguer systématiquement faits du cas, hypothèses, estimations et décisions proposées. Toute mesure future et tout risque résiduel cible restent conditionnels jusqu’à mise en œuvre et vérification.

Les schémas 04 et 12 et le catalogue 10 ont été inspectés à partir de vues de lecture des formes OOXML. Leur sens et les limites de lecture sont documentés ; aucune ouverture native réussie ni fidélité typographique PowerPoint n’est revendiquée. Aucune présentation finale, cotation ou étude juridique vérifiée n’est produite au Sprint 1.

Les principaux documents de travail sont [la compréhension du projet](analysis/comprehension_projet.md), [la matrice des exigences](analysis/matrice_exigences_validation.md), [les registres P/I](analysis/registre_preuves.md), [les données financières](analysis/donnees_financieres_catalogue.md) et [la structure proposée](slides/structure_proposee_22_slides.md).

Le Sprint 2 ajoute [le contexte](analysis/contexte_evaluation.md), [les services et actifs](analysis/inventaire_services_actifs.md), [le registre juridique](analysis/registre_juridique.md), [la méthode et les critères](analysis/methodologie_criteres.md), [le cadre d’acceptation](analysis/cadre_acceptation.md) et [le journal de lecture juridique](analysis/sources_juridiques_lecture.md). Ces cadres sont proposés avant les scénarios ; les signatures, désignations, pièces de conformité et résultats de contrôle non fournis ne sont pas présumés.

## Livrables et vérification Sprint3

Lire [le registre lisible](analysis/registre_risques.md), [le JSON complet](data/risk_register.json), [les contrôles existants](analysis/registre_controles_existants.md), [la traçabilité P/I](analysis/tracabilite_risques.md), [la synthèse et la porte de qualité](analysis/synthese_appreciation.md), [les deux matrices](analysis/matrices_risques.md) et [la sélection R02/R05](analysis/selection_quantification.md). Les visuels sont dans `results/matrice_inherent.svg/.png` et `results/matrice_current.svg/.png`.

**Douze scénarios, quatre risques actuels Critiques au point central, huit Élevés.** Onze confiancesC et unB ; cas de travail AR explicites. Les seuils v1 sont conservés. Aucun résiduel cible, calcul annuel de perte, simulation, portefeuille de traitement ou présentation finale à ce stade.

Depuis la fondation Sprint2, reconstruction Sprint3 :

```powershell
python -X utf8 analysis/build_existing_controls.py
python -X utf8 analysis/build_risk_register.py
& ([scriptblock]::Create((Get-Content -LiteralPath 'analysis/render_risk_matrices.ps1' -Raw -Encoding UTF8)))
python -X utf8 analysis/update_sprint3_tracking.py
python -X utf8 analysis/validate_sprint3.py
```

Le rendu Windows utilise System.Drawing. Les JSON, Markdown etSVG sont produits sans bibliothèque externe. Les PNG livrés ont été réellement inspectés ; toute image modifiée doit être revue, avec nouvelle empreinte dans `results/matrices_visual_review.json`. Le rendu ne crée jamais cette attestation automatiquement. Le script de suivi préserve les versions antérieures et lit le résultat de validation quand il existe.

Le contrôle historique Sprint3 est **`analysis/validate_sprint3.py`**, résultat [validation Sprint3](results/validation_sprint3.md). La vérification porte sur le dossier et les calculs, sans certifier les hypothèses prospectives ni une conformité juridique. Attendre la consigne du Sprint4 pour les modèles R02/R05.

## Livraison Sprint4

Les résultats complets sont sous `results/finance/`, les quatre PNG/SVG sous `results/finance/charts/`. Le moteur numérique ne requiert aucune bibliothèque externe ; seules les figures utilisent les dépendances locales figées. Les scripts de mise à jour se rejouent depuis l’instantané avant_sprint4, sans effacer les hypothèses ou décisions précédentes. Après reconstruction des sprints antérieurs, rejouer la séquence du manuel modèles pour restaurer le suivi financier courant. Attendre la consigne Sprint5 pour les traitements et cibles.

## Reproduction Sprint5

Depuis `kawkab-cyber-risk/` :

```powershell
python -X utf8 analysis/build_sprint5.py
& ([scriptblock]::Create((Get-Content -LiteralPath 'analysis/render_sprint5_matrices.ps1' -Raw -Encoding UTF8)))
python -X utf8 analysis/update_sprint5_tracking.py
python -X utf8 analysis/validate_sprint5.py
```

Les scripts utilisent Python standard et System.Drawing sur Windows pour les PNG. Les JSON/Markdown/SVG n’exigent pas de paquet tiers. Après modification d’un PNG, le revoir et actualiser sa preuve d’inspection avec empreinte ; la génération seule ne certifie jamais une revue.

Le calcul financier validé Sprint4 reste inchangé ; pas de simulation résiduelle ou de ROI garanti. Le suivi repart de l’instantané `results/historique/avant_sprint5/` pour préserver les états antérieurs sans effacer les décisions. Après reconstruction d’un ancien sprint, réappliquer Sprint5 pour restaurer l’état courant.

Résultat de contrôle dans [validation Sprint5](results/validation_sprint5.md). Les étapes techniques et juridiques futures restent proposées, non exécutées ; attendre la prochaine consigne.

## Reproduction Sprint6

```powershell
python -X utf8 analysis/build_sprint6_recovery.py
python -X utf8 analysis/build_sprint6_governance.py
python -X utf8 analysis/update_sprint6_tracking.py
python -X utf8 analysis/validate_sprint6.py
```

Ces scripts n’activent aucun PRA, n’envoient aucun message, ne créent aucune réunion et ne collectent aucune donnéeKRI en production. Les sources/finances et choix de traitement sont préservés ; la revue des pages officielles est consignée séparément de toute génération. Après reconstruction d’un sprint antérieur, réappliquer Sprint6 pour restaurer l’index courant. Attendre la consigne suivante avant le deck final.
