# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté : **30 novembre 2026** ; horizon financier et ordinal : **01/12/2026–30/11/2027**, un an.

## Statut

**Sprint4 achevé : modèles financiers actuels R02/R05 exécutés, Monte-Carlo annuel pour les deux, sensibilités et graphiques produits.** **70/70 contrôles réussis**, y compris rejeu des huit fichiers numériques.

Les résultats sont des estimations sous hypothèses, confiance financière **C** pour les deux risques. Aucun traitement choisi, budget de portefeuille, ROI, acceptation, score ou ALE résiduel cible, ni présentation finale. Attendre la prochaine consigne pour ces étapes.

Sprints1/2/3 préservés :21 slides sources,15 constatsP,5 incidents/signauxI,12 mesures candidates total3 670 kMAD pour budget2 200 kMAD ; contexte, inventaire, droit et critères v1 ;12 scénarios et17 contrôles/activités, deux matrices et classement. Résultats historiques :36/36,38/38 puis68/68 contrôles. Copies dans `results/historique/avant_sprint1/` à `avant_sprint4/`. Les anciens validateurs vérifiaient leurs propres états et ne sont pas le contrôle courant.

## Résultats centraux

| Risque | Unité événement | SLE kMAD/événement | ARO/an | ALE kMAD/an | Moyenne simulée | Médiane annuelle | P90 annuel | P95 annuel |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R02 | épisode central | 5 640,0 | 0,455 | 2 565,3 | 2 571,7 | 0,0 | 9 261,3 | 14 115,7 |
| R05 | cas individuel | 42,4 | 12,800 | 542,5 | 541,9 | 509,1 | 858,6 | 979,3 |

Toutes les distributions sont annuelles en kMAD ;1 kMAD=1 000 MAD. 200 000 années fictives par risque ; graines20261218 et20261219. Treize variantes de50 000 années, graine20261300. P95 est un percentile du modèle, pas plafond, pire cas ou intervalle de confiance. Aucun total de portefeuille n’est calculé.

## Livrables

| Fichier | Contenu |
|---|---|
| analysis/quantification_financiere.md | Synthèse, équations, unités, historique, jeux bas/central/haut, écarts analytiques/MC, sensibilité et conclusions |
| analysis/hypotheses_financieres.md ; data/financial_model_inputs.json | Seize fiches AF01–AF16, distributions, paramètres, sources, justifications, confiance et tests |
| models/financial_models.py | Moteur exécutable standard Python, analytique et Monte-Carlo annuel, variantes, échantillons et empreintes |
| models/plot_financial_results.py | Matplotlib : distribution, dépassement, sensibilité ALE et P95 ; PNG etSVG |
| models/README.md ; models/requirements-plots.txt | Reproduction, environnement, équations et dépendances graphiques figées |
| results/finance/model_results.json ; R02_results.json ; R05_results.json | Résultats numériques complets, ARO/SLE/ALE, percentiles, erreur numérique et scénarios |
| results/finance/annual_samples_R02.json.gz ; annual_samples_R05.json.gz | Échantillons annuels complets, nombres de cas/événements et heures de cœur |
| results/finance/sensitivity_ale.json ; sensitivity_tail.json | Dix facteurs d’espérance, treize variantes de queue, paramètres et graines |
| results/finance/response_allocation_sensitivity.json | F03 conditionnellement supplémentaire à0/50/100 %, sans ajout central |
| results/finance/chart_data.json ; charts/ ; charts_manifest.json | Données de CDF et quatre graphiques PNG/SVG, toute plage simulée incluse |
| results/finance/chart_visual_review.json | Inspection réelle des quatre PNG liée aux empreintes, non créée par rendu seul |
| data/financial_risk_fields.json ; data/risk_register.json | Champs financiers actuels ajoutés à R02/R05 ; R12 branche sans ALE autonome |
| analysis/registre_risques.md ; data/risk_assumptions.json | Rapprochement explicite finance/Sprint3, sans changer les cotations ordinales |
| analysis/registre_hypotheses.md ; journal_decisions.md | H32–H40, AF01–AF16, D36–D44 ajoutés, historique conservé |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md | 52 exigences, étapes réalisées et limites restantes |
| results/validation_sprint4.json/.md ; results/finance/reproduction/ | Contrôles, rejeu réel du moteur et comparaison des huit fichiers numériques |

## Décisions et limites importantes

1. **Événements cohérents.** R02=un chiffrement central et toute sa reprise ; R12 est une branche, pas une ALE à ajouter. R05=un paiement détourné ;14 cas et520 kMAD historiques ne deviennent ni14 campagnes ni une SLE520.
2. **Fréquence n’est pas probabilité.** R02 conserve p35 % d’AR02 avec Gamma-Poisson, donnant ARO0,454835. I01 reste une analogie chez un agent et ne calibre pas le cœur. R05 utilise un prior faible analyste puis14 cas/1 an : Gamma(16,taux1,25), moyenne12,8 cas/an ; fréquence future aléatoire, campagnes inconnues.
3. **Gravité future variable.** Cœur : coût horaire moyen120, mélange de durées totales de moyenne47 h ; reprise dégradée conditionnelle25 %, sans l’assimiler à la probabilité annuelleR12. Fraude : moyenne annuelle triangulaire25/37,142857/65, donc SLE42,38 et non moyenne historique imposée37,14 ; Beta individuelle15–80, dispersion non identifiable dans les seuls agrégats.
4. **Doubles comptes évités.** F01 canal exclu du cœur ; F03 entièrement exclu du supplément central sans ventilation des coûtsIT deF02. Variantes50/100 % seulement si coûts réellement supplémentaires. Pas F03 par paiement, pas seconde récupération sur pertes déjà nettes, pas pénalité ou exfiltration présumée.
5. **Sensibilité structurante.** Probabilité annuelle du cœur, reprise et coût effectif dominentR02 ; taux des cas et moyenne de gravité dominentR05. Campagnes : même ALE mais P95 supérieur. Dépendance positive fréquence/reprise : ALE et P95 supérieurs malgré moyennes marginales conservées. Indépendance centrale non présentée comme fait établi.
6. **Rapprochement Sprint3.** QuatreCritiques/huitÉlevés et seuils v1 restent inchangés. Modèle fraude : p au moins un cas≈99,9918 %, au-delà du jugement initial90 %/haut99 % AR05 ; divergence explicitée, V5 inchangé. Qualité financièreC distincte duB ordinal deR05. Pas de conversion du scoreV×I en argent ni de recotation opportuniste.
7. **Supports de calcul.** Durées et pertes individuelles bornées par hypothèses, fréquences annuelles non plafonnées. Ces supports et le maximum simulé ne sont pas plafonds réels. Pas de dates d’incidents simulées ni de profil horaire détaillé ; hypothèse d’épisodes non chevauchants et coût linéaire à valider, notamment pour longue panne.
8. **Confiance limitée.** Fréquence cœur non observée, prior fraude subjectif, une année agrégée sans dates ni montants individuels, rapports de reprise et ventilation financière absents. Aucune validation des propriétaires, preuve de stationnarité, assurance de conformité ou acceptation n’est revendiquée. Droit et branches conditionnelles du Sprint2 conservés, aucune nouvelle conclusion juridique.

## Vérification et reproduction

Commande courante : `python -X utf8 analysis/validate_sprint4.py`. Elle relance `models/financial_models.py` dans `results/finance/reproduction/`, compare les huit sorties numériques, puis contrôle source, unités, formules, distributions, moyens, quantiles, supports, champs du registre, critères inchangés et inspection tracée.

Le moteur requiert la bibliothèque standard Python seulement. Version et environnement exacts dans `results/finance/model_results.json`. Matplotlib/NumPy et dépendances graphiques sont isolés sous `.tools/sprint4_plot`, versions dans `models/requirements-plots.txt`. Le manuel `models/README.md` donne la séquence complète. Une régénération de PNG exige inspection si les empreintes changent ; aucun script ne crée automatiquement une attestation visuelle.

Source intacte : `sources/Kawkab_Assurances_Enonce_EMSI.pptx`, SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`. Les limites de revue nativePowerPoint et d’archives juridiques des sprints précédents sont inchangées ; voir états historiques et registres dédiés.

## Prochain sprint — attendre la consigne

**Sprint5 proposé : traitement et arbitrage**, à préciser selon la prochaine demande : choix justifié des mesures, coûts partagés, budget2 200 kMAD, dépendances, plan12 mois et reprise cyber. Aucun de ces travaux ne commence sur la seule base du Sprint4. Les cibles et acceptations resteront proposées et conditionnelles aux preuves et autorités compétentes.
