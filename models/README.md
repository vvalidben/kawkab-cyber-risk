# Modèles financiers reproductibles — Sprint 4

Lire d’abord [les résultats](../analysis/quantification_financiere.md) et [les hypothèses](../analysis/hypotheses_financieres.md). Entrées uniques : `data/financial_model_inputs.json`. Horizon :01/12/2026–30/11/2027 ; unité monétaire kMAD, conversion×1 000 vers MAD.

## Exécution

Depuis `kawkab-cyber-risk/`, Python **3.14.7** utilisé pour les résultats livrés :

```powershell
python -X utf8 models/financial_models.py
```

Le moteur de calcul n’utilise **que la bibliothèque standard Python** : random, math, statistics, json et gzip. Ni NumPy ni Matplotlib ne déterminent les tirages. Les flux pseudo-aléatoires distincts sont définis dans les deux fonctions `simulate_*` ; graines centrales R02=20261218 et R05=20261219. 200 000 tirages annuels pour chaque modèle ;13 variantes de50 000 tirages, graine20261300. Changer la graine ou le nombre de tirages change les résultats ; conserver la version Python pour une reproduction binaire.

Pour les quatre graphiques scientifiques PNG/SVG :

```powershell
python -m pip install --target .tools/sprint4_plot -r models/requirements-plots.txt
python -X utf8 models/plot_financial_results.py
```

Les versions effectivement utilisées et toutes les dépendances sont figées dans `requirements-plots.txt` et `results/finance/plot_environment.json`. Installation locale au projet ; le script prépare son chemin d’import. Matplotlib utilise Agg, sans navigateur. Une régénération n’atteste jamais une inspection visuelle ; revoir les PNG si leurs empreintes changent.

Pour reconstruire les documents et le suivi puis vérifier :

```powershell
python -X utf8 analysis/build_financial_report.py
python -X utf8 analysis/update_sprint4_tracking.py
python -X utf8 analysis/validate_sprint4.py
```

Le validateur **relance réellement le modèle complet** avec les mêmes graines dans `results/finance/reproduction/`, puis compare les huit fichiers numériques octet par octet et contrôle les unités, sources, formules, statistiques, supports, variantes et champs financiers. Les résultats sont conservés dans `results/validation_sprint4.*`.

Pour un rejeu manuel isolé :

```powershell
python -X utf8 models/financial_models.py --output results/finance/reproduction_manuelle
```

`prepare_sprint4_inputs.py` ne réinitialise pas un fichier d’entrées existant. Pour modifier une hypothèse, éditer le JSON canonique, relancer le moteur puis graphiques/documents/suivi/validation. Les preuves de revue visuelle et les résultats doivent correspondre aux nouveaux fichiers. Rejouer le Sprint3 seul remet ses suivis historiques ; réappliquer alors le Sprint4.

## Équations et distribution

R02 : lambda~Gamma(k=4,échelle θ), N|lambda~Poisson(lambda). θ=(1−p)^(-1/k)−1 sur un an, p=0,35. Le coût horaire C et q de reprise dégradée sont annuels communs. Pour chaque événement, B|q~Bernoulli(q), D~Tri(12,24,48) si B=0 sinon Tri(48,96,168). Y=C×D+a×R avec a=0 central et R~Tri(300,500,800). D est une durée totale, pas une durée à ajouter. E[D]=47 h ; SLE=5 640 kMAD ; ARO=0,4548353 ; ALE=2 565,2711 kMAD/an.

R05 : a priori lambda~Gamma(forme2,taux0,25 année), puis14 cas/1 an donnent Gamma(forme16,taux1,25 année). Les Gamma sont paramétrées explicitement en **échelle** dans `random.gammavariate`; pour R05 l’échelle vaut1/taux=0,8. N|lambda~Poisson(lambda). Mu~Tri(25,520/14,65) une fois par an ; chaque Y|mu=15+65×Beta(6×(mu−15)/65,6×(80−mu)/65). SLE=E[mu]=42,380952 kMAD/cas ; ARO=12,8 cas/an ; ALE=542,476190 kMAD/an. Un mode historique n’impose pas la moyenne future.

Les tirages annuels de lambda et mu (ou q et C) sont indépendants au central, mais les événements d’une année partagent leurs paramètres annuels. Fréquence Gamma et gravités ne sont donc pas remplacées par leurs seules valeurs moyennes dans la simulation. Les variantes testent les dépendances ignorées.

ALE=E[ΣY]. Au central, elle vaut E[lambda]×E[Y]. Avec une dépendance entre fréquence et gravité, utiliser E[lambda×m], où m est la gravité moyenne conditionnelle ; une SLE utilisée dans SLE×ARO doit être pondérée par les événements. Le stress R02 utilise un état annuel commun et préserve les moyennes marginales tout en changeant leur covariance.

Pour contrôler la variance annuelle, si lambda est indépendant du bloc annuel de gravité :

```
E[L²] = E[lambda] E[Y²] + E[lambda²] E[m²]
Var(L) = E[L²] − ALE²
```

Les seconds moments triangulaires et Beta sont intégrés analytiquement ; pour le stress dépendant, sommer ces expressions conditionnellement aux deux environnements. Pour une campagne de taille géométrique K (support1,2,…, moyenne g=3) : E[K(K−1)]=2g(g−1) et E[S²]=gE[Y²]+2g(g−1)E[mu²]. Le taux des campagnes vaut le taux cas/g.

Quantiles : type7 par interpolation sur l’échantillon annuel trié, h=(n−1)p. P95 n’est ni pire cas, ni plafond, ni intervalle de confiance. L’erreur standard de Monte-Carlo de la moyenne est s/√n ; elle ne mesure pas la validité du modèle. Aucune borne d’incertitude empirique des paramètres n’est prétendue.

## Supports, dépendances et limites

Les triangulaires et Beta ont les supports indiqués dans les entrées ; aucune troncature supplémentaire n’est cachée. Gamma et Poisson sont non plafonnées ; le nombre annuel peut dépasser1 et aucune perte annuelle maximale réelle n’est affirmée. Les durées sont de12–168 h au central, sans garantie de reprise ni d’exhaustivité de queue ; des pannes plus longues sont possibles dans le monde réel. La somme de durées par année est contrôlée dans les tirages livrés ; le modèle ne simule pas les dates ni les chevauchements calendaires, hypothèse rare-événement à tester pour un horizon/fréquence différents.

Le comptage Poisson utilise une somme de petits taux<=20 pour éviter les problèmes numériques, **sans tronquer** le taux total. La géométrique des campagnes est sur1,2,…, sans plafond. Les périodes de coûts sont linéaires et le profil économique horaire est inconnu ; une sensibilité de charge50 % est fournie.

Pas de coût canal ajouté au coût cœur, pas de perte R12 autonome, pas de F03 par cas fraude, pas de donnée volée ni pénalité inventée. Les valeurs hautes d’allocation F03 sont conditionnelles à la preuve de coûts supplémentaires. Les deux risques sont présentés séparément ; aucune hypothèse de dépendance inter-risques ou de total de portefeuille n’est fournie.

## Fichiers

- `annual_samples_R02.json.gz` :200 000 pertes annuelles, nombres d’épisodes, heures et épisodes dégradés ; gzip déterministe, mtime0.
- `annual_samples_R05.json.gz` :200 000 pertes annuelles et nombres de cas/événements.
- `R02_results.json`, `R05_results.json` : équations intégrées, statistiques et jeux bas/central/haut.
- `model_results.json` : synthèse et empreintes des entrées/script, environnement de calcul.
- `sensitivity_ale.json` : dix facteurs un à un, valeurs testées et ALE.
- `sensitivity_tail.json` : treize variantes, configuration, graines, analytique, simulation et empreinte de l’échantillon.
- `chart_data.json` : environ2 000 points de CDF exacte aux abscisses sélectionnées, masse nulle préservée ; histogrammes issus des échantillons complets.
- `charts/` : quatre PNG/SVG ; `charts_manifest.json` pour empreintes ; revue visuelle séparée après affichage.

Les décimales des fichiers servent au contrôle de calcul, pas à exprimer une certitude financière. La sélection de mesures, leur retour sur investissement et la cible résiduelle restent hors Sprint4.
