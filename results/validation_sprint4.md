# Validation Sprint4

**70/70 contrôles réussis** —18 décembre2026.

Contrôles de données, calculs, supports et rejeu numérique ; aucune validation empirique des paramètres, décision d’acceptation ou certification juridique.

| Contrôle | Résultat | Preuve / portée |
|---|---|---|
| Original inchangé | OK | SHA-256 conservé depuis Sprint1 |
| Sources financières/P/I et critères préservés | OK | Empreintes au début du Sprint4 ; aucune estimation substituée aux faits |
| Historique Sprint3 archivé | OK | État et registres avant ajout financier |
| Critères figés conservés | OK | Aucun changement de seuil après calculs financiers |
| Horizon annuel explicite | OK | Historique12 mois relatif séparé de la prévision |
| Unités explicites | OK | 1 kMAD=1 000 MAD ; ARO en événements/an |
| Deux modèles actuels exécutés | OK | Pas une troisième ALE autonome R12 ni résiduel cible |
| Entrées et script identifiés | OK | Résultats liés à la version réellement exécutée |
| 16 fiches paramétrées | OK | Chaque entrée matérielle a source, valeur/plage, rationale, qualité et sensibilité |
| Événements et dépendances documentés | OK | Cas, campagnes, cœur, branche de récupération séparés |
| Historique I02 conservé | OK | 6 centre/5 mobile/3 inconnus ; une population, nombre de campagnes inconnu |
| Moyenne historique par cas | OK | 37,142857 kMAD/cas ; pas SLE520 |
| SLE R02 recomputée | OK | Durée totale attendue47 h ×120 ; pas de durée R12 additionnée |
| ARO R02 distincte de p | OK | Gamma-Poisson, ARO0,454835 épisodes/an, p35 % |
| SLE R05 recomputée | OK | Espérance future42,38095 différente du mode historique37,142857 |
| ARO R05 calibrée et incertaine | OK | Prior subjectif2/0,25 +14/1 ; pas14 futurs cas imposés |
| ALE analytiques recomputées | OK | SLE×ARO avec unité d’événement cohérente |
| Conversion MAD/kMAD exacte | OK | Pas d’échelle×1 000 omise ou appliquée deux fois |
| F03 non ajouté au central | OK | F02 inclut IT : faute de ventilation, aucun supplément F03 ; F01 exclu |
| Allocation F03 conditionnelle calculée | OK | 0/50/100 % réellement supplémentaires, autres paramètres centraux constants |
| Paramètres sources sans plafond50 | OK | Fourchette F04 ; seuil P03 n’est pas plafond général |
| R02 :200 000 années à graine fixée | OK | Vecteurs complets, tirages annuels, zéro événement possible |
| R02 :échantillons intacts | OK | Empreintes JSON et gzip des valeurs sauvegardées |
| R02 :valeurs finies non négatives | OK | Pas de NaN, perte négative ou fréquence non entière |
| R02 :statistiques recomputées | OK | Relecture des échantillons ; moyenne, médiane et écart type |
| R02 :percentiles ordonnés et corrects | OK | Interpolation type7 et ordre médiane/P90/P95/P99/max observé |
| R02 :moyenne cohérente avec ALE | OK | Écart relatif 0.252 %, tolérance max(1 % ALE,5 erreurs standards) et<3 % |
| R02 :variance cohérente | OK | Second moment analytique incluant les paramètres annuels partagés ; tolérance5 % |
| R02 :années nulles reconnues | OK | Aucune perte d’un événement facturée à une année sans événement |
| R02 :espérance fréquence cohérente | OK | ARO simulée et ARO analytique<3 % |
| R02 :queue non plafonnée au P95 | OK | Le maximum simulé est lui-même seulement une observation synthétique |
| R02 :jeux cohérents ordonnés | OK | Bas/central/haut distincts des percentiles ; haut R02 F03 conditionnel |
| R05 :200 000 années à graine fixée | OK | Vecteurs complets, tirages annuels, zéro événement possible |
| R05 :échantillons intacts | OK | Empreintes JSON et gzip des valeurs sauvegardées |
| R05 :valeurs finies non négatives | OK | Pas de NaN, perte négative ou fréquence non entière |
| R05 :statistiques recomputées | OK | Relecture des échantillons ; moyenne, médiane et écart type |
| R05 :percentiles ordonnés et corrects | OK | Interpolation type7 et ordre médiane/P90/P95/P99/max observé |
| R05 :moyenne cohérente avec ALE | OK | Écart relatif 0.102 %, tolérance max(1 % ALE,5 erreurs standards) et<3 % |
| R05 :variance cohérente | OK | Second moment analytique incluant les paramètres annuels partagés ; tolérance5 % |
| R05 :années nulles reconnues | OK | Aucune perte d’un événement facturée à une année sans événement |
| R05 :espérance fréquence cohérente | OK | ARO simulée et ARO analytique<3 % |
| R05 :queue non plafonnée au P95 | OK | Le maximum simulé est lui-même seulement une observation synthétique |
| R05 :jeux cohérents ordonnés | OK | Bas/central/haut distincts des percentiles ; haut R02 F03 conditionnel |
| Bornes de coût R02 respectées | OK | Seul coût horaire effectif90–150 ×durée totale, pas supplément caché |
| Durées et branches R02 cohérentes | OK | Support total12–168 h/épisode ; branche jamais comptée comme épisode supplémentaire |
| Pas de dépassement calendaire dans tirages livrés | OK | Sans dates simulées : ce contrôle ne prouve pas absence de chevauchement réel, hypothèse documentée |
| Bornes nettes par cas R05 respectées | OK | 15–80 kMAD/cas ; aucun ajout de réponse majeur/campagne au paiement central |
| Répétition exacte de14/520 non imposée | OK | Fréquence et gravité aléatoires ;520 est calibration historique |
| Dix facteurs et13 variantes exécutés | OK | Espérance OAT et queues : dispersions, gravité partagée, dépendance, campagnes, support |
| Espérances des variantes cohérentes | OK | Écarts comparés à la précision Monte-Carlo ; aucune différence matérielle inexpliquée |
| Campagnes et cas ont même ALE | OK | 4,2667 campagnes/an ×127,1429 kMAD/campagne ; pas14 campagnes historiques |
| Queue campagnes augmente | OK | Comparaison à même espérance et50k tirages ; effet structurel visible |
| Dépendance R02 intégrée analytiquement | OK | Moyennes marginales conservées ; E[lambda×gravité] augmente par covariance |
| Quantiles variantes cohérents | OK | Tous les modèles alternatifs, pas seulement les deux centraux |
| Script exécuté à nouveau avec succès | OK | Même Python et graines, nouvelle exécution réelle complète |
| Huit sorties numériques reproduites à l’identique | OK | Deux200k +treize50k, résultats et échantillons ; comparaison binaire, pas simple réemploi du fichier |
| CDF exactes aux abscisses sélectionnées | OK | Valeurs répétées à zéro traitées au bord droit, aucune masse omise |
| Quatre graphiques PNG/SVG livrés | OK | Distribution, dépassement, sensibilité ALE et P95, fichiers réels |
| Quatre PNG réellement inspectés | OK | Revue consignée après affichage, pas créée par génération |
| Dépendances et versions documentées | OK | Moteur standard Python séparé des dépendances graphiques locales |
| Cotations ordinales conservées sans altération | OK | Seuls champs financiers et avertissement courant ajoutés ; aucun score/rang/critère changé |
| Champs financiers reliés aux résultats | OK | Une seule valeur ALE par modèle dans JSON central, overlay et registre |
| R12 sans ALE autonome | OK | Branche conditionnelle25 %, pas le p annuel global du scénarioR12 |
| Aucune cible financière ou agrégation | OK | Ni portefeuille de risques ni retour sur traitement prématuré |
| Écart de probabilité R05 explicitement rapproché | OK | Divergence au-delà du hautAR05 antérieur documentée ; V5 inchangé, confiance financièreC |
| Hypothèses et décisions antérieures préservées | OK | Ajouts H32–H40, AF01–AF16 etD36–D44 après l’historique |
| 52 exigences suivies | OK | Finance terminée, traitements/cibles/deck encore à venir |
| Manuel et rapport réellement présents | OK | Équations, hypothèses, paramètres, distributions, dépendances, supports, graines, instructions |
| Unités, limites et percentile expliqués | OK | Vérité du modèle et précision de calcul séparées |
| État courant et prochaine limite explicites | OK | Pas de choix de traitement, résiduel cible ou présentation commencé |

## Reproduction

Le modèle complet a été réellement relancé. Les huit sorties numériques sont comparées octet par octet ; voir `results/finance/reproduction_check.json`. Aucun rejeu de graphique n’est confondu avec une inspection visuelle.

## Limites matérielles

- Fréquence centrale, prior fraude, formes de gravité et dépendances sont hypothèsesC
- Une année de fraude agrégée, aucun regroupement ni montant individuel observé
- Coûts horaires linéaires et supports de queue synthétiques, pas plafonds réels
- Aucune cible résiduelle ni somme de portefeuille
