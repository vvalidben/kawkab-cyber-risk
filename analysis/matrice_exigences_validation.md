# Matrice des exigences — soumission Sprint 8

83 exigences suivies. Le rapport du barème couvre les huit critères ; aucune note n’est prédite. Les preuves historiques restent datées, les contrôles courants sont dans results/validation_sprint8.*.

| ID | Travail exigé | Preuves | Statut |
|---|---|---|---|
| EX01 | Préserver l’original | data/source_inventory.json ; results/validation_sprint1.md | Conservation vérifiée |
| EX02 | Lire les 21 slides, tableaux, schémas et notes | sources/enonce_ordre_lecture.md ; data/source_tables.json ; data/visual_review.json ; analysis/architecture_dependances.md | Fondation accomplie : texte, tableaux et sens des schémas inspectés |
| EX03 | Répertoires et continuité du projet | README.md ; PROJECT_STATE.md ; analysis/registre_hypotheses.md ; analysis/journal_decisions.md | Produit |
| EX04 | Mission, périmètre, exclusions et acteurs | analysis/comprehension_projet.md ; analysis/architecture_dependances.md ; analysis/contexte_evaluation.md ; analysis/inventaire_services_actifs.md ; data/service_asset_inventory.json | Contexte et inventaire proposés, validation métier à obtenir |
| EX05 | Méthode unique ISO 27005 enrichie de NIST | analysis/registre_risques.md | Démarche unique appliquée aux douze scénarios |
| EX06 | Au moins quatre obligations marocaines | data/references_extraites.json ; analysis/registre_juridique.md ; data/legal_register.json ; analysis/sources_juridiques_lecture.md | Douze obligations retenues sur sources précises ; conformité des faits à instruire |
| EX07 | Vérifier le champ 05-20, DNSSI et décret cloud | analysis/registre_hypotheses.md ; analysis/registre_juridique.md ; data/legal_register.json | Applicabilités conditionnelles et délais étudiés, sans présumer IIV |
| EX08 | Échelles V/I de 1 à 5 | analysis/methodologie_criteres.md ; data/scoring_framework.json ; analysis/risk_criteria.py | Échelles et agrégation v1 établies avant cotation |
| EX09 | Acceptation et escalade | analysis/cadre_acceptation.md ; data/acceptance_framework.json | Seuils, circuits et dérogations licites définis comme propositions |
| EX10 | 12 scénarios distincts R01–R12 | data/risk_register.json ; analysis/registre_risques.md | 12 chaînes conservées, actuel réparé et cible conditionnelle ajoutée |
| EX11 | Traçabilité P01–P15 et I01–I05 | analysis/tracabilite_risques.md ; data/risk_traceability.json | 15 P et5 I reliés, rôles et limites explicites |
| EX12 | Besoins de confidentialité/intégrité/disponibilité | analysis/inventaire_services_actifs.md ; data/service_asset_inventory.json | Besoins C/I/D des services/actifs proposés sur une échelle distincte |
| EX13 | Cotations inhérentes, actuelles et cibles | data/target_residual_register.json ; analysis/registre_residuel_cible.md | Trois états cotés ; cible estimée après portefeuille non exécuté |
| EX14 | V et I justifiés séparément | analysis/registre_risques.md ; data/target_residual_register.json | V/I/S actuels et cibles séparés ; six impacts et écarts explicites |
| EX15 | Confiance A/B/C et incertitude | data/sprint5_repairs.json ; data/target_residual_assumptions.json | Toutes projections actuelles et cibles de confianceC après révision |
| EX16 | Deux quantifications SLE/ARO/ALE | analysis/quantification_financiere.md ; results/finance/model_results.json ; models/financial_models.py | Deux modèles SLE/ARO/ALE actuels exécutés |
| EX17 | Monte-Carlo pour au moins un risque | models/financial_models.py ; results/finance/R02_results.json ; results/finance/R05_results.json ; results/finance/sensitivity_tail.json | Deux simulations annuelles centrales et13 variantes exécutées |
| EX18 | Éviter doubles comptes et fausse précision | analysis/quantification_financiere.md ; data/financial_model_inputs.json | Frontières et exclusions appliquées aux calculs |
| EX19 | Matrices, classement et qualité de l’appréciation | analysis/evaluation_risques.md ; analysis/matrices_risques.md ; data/assessment_decision_points.json | Évaluation courante, trois matrices et DP1/DP2 produits |
| EX20 | Alternatives retenues et écartées | analysis/portefeuille_traitement.md ; data/treatment_portfolio.json | Quatre modes comparés par risque, trois portefeuilles comparés |
| EX21 | Budget additionnel année 1 ≤ 2 200 kMAD | analysis/budget_traitement.md ; data/treatment_budget.json ; results/validation_sprint5.md | PA recommandé :2 120 kMAD, marge80 sans rabais |
| EX22 | Feuille de route sur 12 mois sans arrêt en ouverture | analysis/feuille_route_12_mois.md ; data/treatment_roadmap.json | Feuille12 mois, responsables, dépendances et fenêtres définis |
| EX23 | PRA cyber sur un risque majeur du registre | analysis/pra_cyber_R02.md ; data/cyber_recovery_plan.json ; analysis/exercice_restauration_crise.md | PRA cyber R02 conçu, portes de confiance et lacunes explicites |
| EX24 | Réduction résiduelle causale et vérifiable | data/target_residual_register.json ; analysis/registre_residuel_cible.md | Réductions cibles causales et critères de vérification définis |
| EX25 | Acceptations seulement proposées | analysis/acceptations_proposees.md ; data/proposed_acceptance_records.json | Douze fiches proposées, zéro autorisation réelle |
| EX26 | Communication et consultation transversales | analysis/communication_consultation.md ; analysis/notifications_obligations.md | Communication et six consultations conçues ; notifications sourcées |
| EX27 | KRI, surveillance et revue | analysis/kri_surveillance.md ; analysis/revues_declencheurs.md ; data/kri_register.json | Dix KRI et revues/déclencheurs définis |
| EX28 | 22 slides principales et annexes utiles | slides/structure_proposee_22_slides.md ; deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx ; deliverables/Preparation_orale_Kawkab.md ; results/validation_sprint7.md | Restitution finale livrée et inspectée, sans exécution opérationnelle ni acceptation réelle |
| EX29 | 20 minutes, quatre voix et 10 minutes de questions | slides/structure_proposee_22_slides.md ; deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx ; deliverables/Preparation_orale_Kawkab.md ; results/validation_sprint7.md | Restitution finale livrée et inspectée, sans exécution opérationnelle ni acceptation réelle |
| EX30 | Français professionnel et calculs joints ; aucun Word | deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx ; deliverables/Preparation_orale_Kawkab.md ; results/validation_sprint7.md | Restitution finale livrée et inspectée, sans exécution opérationnelle ni acceptation réelle |
| EX31 | Véracité des déclarations de validation | results/validation_sprint6.md ; results/sprint6/notification_reading_record.json ; deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx ; deliverables/Preparation_orale_Kawkab.md ; results/validation_sprint7.md | Restitution finale livrée et inspectée, sans exécution opérationnelle ni acceptation réelle |
| EX32 | Attendre le sprint demandé | PROJECT_STATE.md | Sprint 7 demandé exécuté ; aucune nouvelle phase opérationnelle engagée |
| EX33 | Inventorier les sources, références et 21 slides | sources/inventaire_sources.md ; data/source_inventory.json ; data/source_slide_inventory.json ; data/references_extraites.json ; data/legal_register.json ; sources/juridique/download_manifest.json | Inventaire Sprint1 conservé et sources juridiques ajoutées |
| EX34 | Écrire la compréhension complète du mandat | analysis/comprehension_projet.md ; analysis/contexte_evaluation.md | Compréhension Sprint1 complétée par le contexte v1 |
| EX35 | Compléter tous les champs des registres P/I | data/audit_evidence.json ; data/incidents.json ; analysis/registre_preuves.md | Fondation achevée |
| EX36 | Recalculer indépendamment les 12 coûts du catalogue | analysis/donnees_financieres_catalogue.md ; data/catalogue_reconciliation.json | Fondation achevée |
| EX37 | Établir contexte, horizon, acteurs et autorités | analysis/contexte_evaluation.md | Sprint2 accompli, cadre proposé v1 |
| EX38 | Mapper services → informations → supports → dépendances et besoins C/I/D | analysis/inventaire_services_actifs.md ; data/service_asset_inventory.json | Sprint2 accompli, cadre proposé v1 |
| EX39 | Vérifier au moins quatre obligations marocaines distinctes et leur statut | analysis/registre_juridique.md ; data/legal_register.json | Sprint2 accompli, cadre proposé v1 |
| EX40 | Fixer critères 1–5 et confiance avant scénarios | analysis/methodologie_criteres.md ; data/scoring_framework.json ; analysis/risk_criteria.py | Sprint2 accompli, cadre proposé v1 |
| EX41 | Fixer acceptation, conditions, durée, revue et restrictions légales | analysis/cadre_acceptation.md ; data/acceptance_framework.json | Sprint2 accompli, cadre proposé v1 |
| EX42 | Décrire chaînes cause/événement/conséquence, actifs, propriétaire et hypothèses | data/risk_register.json ; analysis/registre_risques.md | Sprint3 produit ; appréciation proposée, non approuvée |
| EX43 | Qualifier couverture, opération, efficacité et limites des contrôles existants | data/existing_controls.json ; analysis/registre_controles_existants.md | Sprint3 produit ; appréciation proposée, non approuvée |
| EX44 | Coter les deux états, justifier séparément V/I/S et tout écart | data/risk_register.json ; data/risk_assumptions.json | Sprint3 produit ; appréciation proposée, non approuvée |
| EX45 | Produire deux matrices, classement ordinal et priorités droit/dépendances | results/risk_matrices.json ; analysis/synthese_appreciation.md | Sprint3 produit ; appréciation proposée, non approuvée |
| EX46 | Sélectionner deux risques majeurs pour quantification future | analysis/selection_quantification.md ; analysis/quantification_financiere.md | Sélection Sprint3 appliquée : R02/R05 modélisés |
| EX47 | Livrer registres lisibles et machine, puis maintenir état et registres | analysis/registre_risques.md ; data/risk_register.json ; PROJECT_STATE.md | Sprint3 produit ; appréciation proposée, non approuvée |
| EX48 | Définir événement, horizon, SLE/ARO/ALE et unités pour deux risques | analysis/quantification_financiere.md ; data/financial_risk_fields.json | Produit au Sprint4, hypothèses financièresC non validées par Kawkab |
| EX49 | Sourcer les paramètres matériels bas/central/haut, confiance et sensibilité | data/financial_model_inputs.json ; analysis/hypotheses_financieres.md | Produit au Sprint4, hypothèses financièresC non validées par Kawkab |
| EX50 | Exécuter Monte-Carlo annuel avec distributions, paramètres, dépendances et graines | models/financial_models.py ; results/finance/model_results.json | Produit au Sprint4, hypothèses financièresC non validées par Kawkab |
| EX51 | Restituer distribution, dépassement, sensibilité, percentiles et comparaison ALE | analysis/quantification_financiere.md ; results/finance/charts_manifest.json ; results/finance/sensitivity_ale.json | Produit au Sprint4, hypothèses financièresC non validées par Kawkab |
| EX52 | Conserver scripts, dépendances, résultats et preuve de reproduction | models/README.md ; models/requirements-plots.txt ; results/validation_sprint4.md | Produit au Sprint4, hypothèses financièresC non validées par Kawkab |
| EX53 | Évaluer acceptabilité, traitement, escalade et ordre de priorité | analysis/evaluation_risques.md ; data/risk_evaluation.json | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX54 | Compléter DP1 et réparer les incohérences avant sélection | data/sprint5_repairs.json ; data/assessment_decision_points.json | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX55 | Comparer réduction, évitement, partage et rétention par scénario | analysis/portefeuille_traitement.md ; data/treatment_portfolio.json | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX56 | Choisir catalogue, coûts partagés uniques et alternative plausible | data/treatment_budget.json ; analysis/budget_traitement.md | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX57 | Planifier12 mois avec propriétaires, jalons, coûts, dépendances et tests | data/treatment_roadmap.json ; analysis/feuille_route_12_mois.md | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX58 | Estimer V/I/S/confiance cibles pourR01–R12 sans résultat présumé | data/target_residual_register.json ; data/target_residual_assumptions.json | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX59 | Compléter DP2 et escalader obligations/risques non acceptables | analysis/registre_residuel_cible.md ; analysis/traitement_obligations.md ; data/assessment_decision_points.json | Sprint5 produit, proposition non approuvée/non mise en œuvre |
| EX60 | Relier PRA au scénario majeur, capacités et financements réels/proposés | analysis/pra_cyber_R02.md ; data/cyber_recovery_plan.json | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX61 | Rapprocher cadence30 min, test12 h/perte1 h, tolérances et objectifs | analysis/objectifs_reprise.md ; data/recovery_service_objectives.json | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX62 | Définir restauration sûre, identités, copie propre et retour métier contrôlé | data/cyber_recovery_plan.json ; analysis/pra_cyber_R02.md | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX63 | Concevoir tests/restauration et crise avec mesures, échecs et rejeu | analysis/exercice_restauration_crise.md ; data/recovery_exercise_plan.json | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX64 | Proposer acceptation/décision pour chacun des12 risques, dates et escalades | data/proposed_acceptance_records.json ; analysis/acceptations_proposees.md | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX65 | Distinguer escalade, consultation et notifications légales sourcées | data/communication_consultation_plan.json ; data/notification_legal_register.json | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX66 | KRI compacts avec formule, source, propriétaire, seuils et réponse | data/kri_register.json ; analysis/kri_surveillance.md | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX67 | Périodicités et déclencheurs de revue du dispositif | data/review_monitoring_framework.json ; analysis/revues_declencheurs.md | Sprint6 conçu et sauvegardé ; non exécuté/non approuvé |
| EX68 | Réconcilier et figer les résultats courants | analysis/reconciliation_sprint7.md ; slides/frozen_results.json | Réalisé et vérifié Sprint 7 |
| EX69 | Créer le vrai support avec 22 diapositives principales et annexes | deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx | Réalisé et vérifié Sprint 7 |
| EX70 | Appliquer un système visuel et conserver des objets éditables | slides/build/editability_check.json ; slides/build/chart_audit.json | Réalisé et vérifié Sprint 7 |
| EX71 | Rédiger des notes françaises substantielles et sourcées | slides/deck_content.json ; deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx | Réalisé et vérifié Sprint 7 |
| EX72 | Répartir quatre voix, 20 minutes, puis préparer 10 minutes de questions | deliverables/Preparation_orale_Kawkab.md | Réalisé et vérifié Sprint 7 |
| EX73 | Relier chaque affirmation juridique/cas aux preuves précises | deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx ; data/legal_register.json | Réalisé et vérifié Sprint 7 |
| EX74 | Ouvrir, rendre et inspecter le fichier final sauvegardé | results/sprint7_visual_review.json ; results/validation_sprint7.md | Réalisé et vérifié Sprint 7 |
| EX75 | Finaliser README, étapes de reproduction et état du projet | README.md ; PROJECT_STATE.md | Réalisé et vérifié Sprint 7 |
| EX76 | Auditer les huit critères du barème sans prédire de note | deliverables/soumission_finale/Audit_et_validation_Sprint8.md | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX77 | Vérifier douze chaînes complètes jusqu’au KRI | results/sprint8/traceability_chain.json ; results/sprint8/numerical_traceability_audit.json | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX78 | Reproduire finance et Monte Carlo, recalculer budget et percentiles | results/sprint8/reproduction_check.json ; analysis/audit_sprint8.py | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX79 | Rouvrir les sources légales et consigner champ, dates et réserves | analysis/revue_juridique_sprint8.md ; results/sprint8/legal_verification.json | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX80 | Examiner scénarios, preuves, dépendances, reprise et acceptation | deliverables/soumission_finale/Audit_et_validation_Sprint8.md ; data/cyber_recovery_plan.json | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX81 | Rendre et lire chaque diapositive, réparer et revérifier | results/sprint8/visual_review.json ; results/validation_sprint8.json ; deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX82 | Vérifier quatre voix, vingt minutes et contre-examen | deliverables/soumission_finale/Preparation_orale_et_QA.md | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
| EX83 | Livrer le paquet complet et clôturer le suivi | README.md ; PROJECT_STATE.md ; deliverables/Kawkab_Dossier_Complet_Sprint8.zip | Réalisé ; vérification documentaire et numérique, réserves matérielles explicites |
