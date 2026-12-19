# Quantification financière de R02 et R05 — Sprint 4

**Actualisation Sprint5 :** chiffres financiers et graines inchangés. Les cotations ordinales actuelles R01/R07 et l’hypothèse d’occurrence R05 sont révisées dans [l’évaluation courante](evaluation_risques.md). Les mentions de cotations conservées ci-dessous décrivent l’état historique Sprint4. Aucune ALE résiduelle ou ROI réalisé.

**État actuel sous hypothèses, horizon du 1er décembre 2026 au 30 novembre 2027.** Arrêté des faits : 30 novembre 2026 ; calculs exécutés le 18 décembre 2026. Modèles synthétiques en confiance **C**, distincts des cotations ordinales et de toute acceptation.

## Résultats centraux

1 kMAD = 1 000 MAD. SLE = espérance de perte nette par événement défini ; ARO = nombre moyen de ces événements par an ; ALE = espérance de la somme des pertes sur un an. Les chiffres présentés sont arrondis ; les JSON conservent la précision de calcul, pas une précision empirique.

| Risque et unité événement | SLE (kMAD/événement) | ARO (événements/an) | ALE analytique (kMAD/an) | Moyenne simulée | Médiane | P90 | P95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| R02 — épisode central | 5 640,0 | 0,455 | 2 565,3 | 2 571,7 | 0,0 | 9 261,3 | 14 115,7 |
| R05 — cas individuel | 42,4 | 12,800 | 542,5 | 541,9 | 509,1 | 858,6 | 979,3 |

Les colonnes moyenne, médiane, P90 et P95 sont des **pertes annuelles en kMAD**, calculées sur 200 000 années fictives par risque. Le P95 est un percentile du modèle : **ni pire cas, ni plafond, ni intervalle de confiance**. Il subsiste une queue au-delà, et des pertes hors hypothèses peuvent être supérieures.

R02 présente environ 65 % d’années sans épisode : sa médiane nulle ne signifie pas gravité nulle. Son coût moyen par épisode reste élevé. Les deux risques ne sont pas agrégés en un portefeuille : ni les dépendances entre eux ni les pertes simultanées ne sont établies.

## R02 — chiffrement du cœur et reprise

**Événement :** un épisode central, de l’interruption à la remise en service métier, comprenant sa branche de récupération compromise R12. Ce n’est pas un incident agent I01 transposé au cœur ; I01 ne calibre pas une fréquence centrale. Aucune exfiltration, rançon ou pénalité n’est supposée.

La probabilité de travail de 35 % d’au moins un épisode annuel provient de AR02, confiance C. Un taux annuel aléatoire Gamma de forme 4 (CV 50 %) alimente le nombre Poisson. Avec θ = (1−p)^(−1/4)−1, P(N=0)=(1+θ)^−4 et ARO=4θ. On obtient **ARO=0,455 épisode/an**, différent de 0,35. Ni le score V3 ni une alerte ne sont convertis en argent ou en fréquence.

La durée totale D suit une triangulaire 12/24/48 h si reprise normale (moyenne 28 h), ou 48/96/168 h si reprise dégradée (moyenne 104 h). La probabilité annuelle commune de branche dégradée est Beta(2,6), puis chaque épisode tire sa branche. Sa moyenne de 25 % est une hypothèse conditionnelle au R02, **pas** la probabilité annuelle du risque R12 tous déclencheurs confondus. E[D]=0,75×28+0,25×104=**47 h**.

Le coût effectif horaire est triangulaire 90/120/150 kMAD/h, moyenne 120, tiré une fois par année et commun aux épisodes de cette année. Le mode 120 vient de F02 ; les bornes ±25 % sont analystes. Une durée de test de 12 h ne garantit ni une durée cyber ni le profil économique horaire.

**SLE = E[D]×E[C] = 47×120 = 5 640 kMAD/épisode ; ALE = 0,454835×5 640 = 2 565,27 kMAD/an.**

F01 appli/portail est exclu : aucune perte supplémentaire à celle du cœur démontrée. F03 (300–800 kMAD/incident, mode de travail 500) est conservé dans les entrées mais **aucun supplément n’est ajouté au central**, car F02 inclut des coûts IT. Les variantes 50/100 % d’incrémentalité exigent une ventilation prouvant que ces frais ne sont pas déjà comptés. La durée dégradée est totale : elle ne s’ajoute pas à une seconde durée normale, et aucune ALE R12 autonome ne s’ajoute.

Allocation F03 à 0 % / 50 % / 100 % supplémentaire, autres paramètres centraux : ALE=2 565,3 / 2 686,6 / 2 807,8 kMAD/an. Il s’agit de calculs analytiques conditionnels, sans preuve d’une addition réelle.

## R05 — paiements individuels et campagnes

**Événement central :** un paiement réellement détourné par changement frauduleux de RIB sur un sinistre légitime. F04 et I02 sont nets ; on ne soustrait pas une seconde récupération et on n’ajoute pas F03 majeur à chacun des paiements.

**Historique conservé : 14 cas confirmés, 520 kMAD nets, soit 37,14 kMAD/cas.** Six cas centre d’appels, cinq mobile, trois inconnus constituent la même population de 14. Le nombre de campagnes n’est pas connu ; 520 n’est pas une SLE, et les 14 cas ne sont pas 14 campagnes établies.

Le comptage conditionnel Poisson est régularisé par un faible prior analyste Gamma(forme 2, taux 0,25 année), moyenne préalable 8 cas/an. Une année relative d’observation de 14 cas donne Gamma(forme 16, taux 1,25 année), **ARO=12,8 cas/an**. Le prior est une convention contestable testée en sensibilité, pas une statistique officielle. La détection incomplète et la non-stationnarité restent des limites.

La moyenne annuelle de gravité μ est triangulaire 25 / (520÷14) / 65 kMAD/cas. Le **mode** est historique ; son espérance future est 42,38. Ce choix asymétrique permet une évolution de gravité, sans affirmer une tendance observée. Chaque perte conditionnelle est Beta affine sur 15–80 kMAD, concentration 6, paramétrée pour E[Y|μ]=μ. Faute de montants individuels, cette forme et sa variance ne sont pas identifiables dans les données.

**SLE = 42,38 kMAD/cas ; ALE = 12,8×42,380952 = 542,48 kMAD/an**, soit 542 476 MAD/an. Fréquence et gravité futures sont aléatoires, sans imposer la répétition de 14 cas et 520 kMAD.

La variante campagnes prend une taille géométrique de moyenne 3 cas/campagne et un taux de campagnes égal au taux cas/3. ARO=4,267 campagnes/an ; SLE=127,14 kMAD/campagne. Leur produit conserve l’ALE=542,48. C’est une comparaison contrôlée à même espérance de cas, **pas un posterior de campagnes recalibré sur des regroupements observés**.

## Jeux bas, central et haut

Jeux alternatifs cohérents, pas quantiles ni intervalles statistiques. Pour R02, le haut comprend F03 entièrement supplémentaire **seulement sous cette condition de ventilation**. Une ligne haute n’est pas un maximum réel.

| Risque | Jeu | SLE (kMAD/événement) | ARO/an | ALE (kMAD/an) |
|---|---|---:|---:|---:|
| R02 | Bas | 2 358,0 | 0,107 | 251,7 |
| R02 | Central | 5 640,0 | 0,455 | 2 565,3 |
| R02 | Haut | 13 133,3 | 1,405 | 18 449,7 |
| R05 | Bas | 26,7 | 8,000 | 213,3 |
| R05 | Central | 42,4 | 12,800 | 542,5 |
| R05 | Haut | 55,0 | 21,000 | 1 155,0 |

Paramètres exacts, sources, justifications et confiance dans [les hypothèses financières](hypotheses_financieres.md) et `data/financial_model_inputs.json`.

## Concordance analytique et Monte-Carlo

| Risque | Moyenne moins ALE (kMAD/an) | Écart relatif | Erreur standard numérique de moyenne (kMAD/an) | Écart en erreurs standards |
|---|---:|---:|---:|---:|
| R02 | 6,47 | 0,252 % | 11,25 | 0,58 |
| R05 | -0,55 | -0,102 % | 0,53 | -1,05 |

Les écarts de moyenne sont compatibles avec le bruit des tirages ; aucun écart matériel d’espérance inexpliqué. Cette erreur standard décrit la précision numérique de la moyenne simulée **sous le modèle**, pas l’incertitude sur la vérité de ses paramètres. Les formules analytiques intègrent les paramètres annuels communs dans les seconds moments ; elles ne supposent pas toutes les gravités annuelles indépendantes.

## Sensibilité et facteurs dominants

Pour R02, la fréquence non observée du cœur domine l’amplitude d’ALE des plages testées. La reprise dégradée et le coût économique des heures interrompues suivent. Pour R05, le taux des cas et la moyenne annuelle de gravité dominent. Les conclusions dépendent des amplitudes de test choisies, pas d’une part universelle de variance expliquée.

| Risque | Facteur | ALE valeur basse (kMAD/an) | ALE centrale | ALE valeur haute |
|---|---|---:|---:|---:|
| R02 | Probabilité annuelle du cœur | 602,1 | 2 565,3 | 7 923,1 |
| R02 | Taux effectif du cœur | 1 924,0 | 2 565,3 | 3 206,6 |
| R02 | Probabilité de reprise dégradée | 1 943,1 | 2 565,3 | 3 602,3 |
| R02 | Durée normale | 2 319,7 | 2 565,3 | 3 384,0 |
| R02 | Durée totale si reprise dégradée | 2 019,5 | 2 565,3 | 2 783,6 |
| R02 | F03 réellement supplémentaire | 2 565,3 | 2 565,3 | 2 807,8 |
| R02 | Profil de charge économique | 1 282,6 | 2 565,3 | 2 565,3 |
| R05 | Taux annuel des cas | 339,0 | 542,5 | 890,0 |
| R05 | Moyenne annuelle de gravité | 341,3 | 542,5 | 704,0 |
| R05 | Poids du prior de fréquence | 593,3 | 542,5 | 508,6 |

Le stress de dépendance R02 maintient les moyennes marginales de fréquence et de probabilité de reprise dégradée, mais les couple : 25 % d’années stressées, fréquence×2 et q=70 % ; sinon fréquence×2/3 et q=10 %. Son ALE vaut 3 187 kMAD/an, contre 2 565 au central, car fréquence et gravité sont positivement liées. Sa SLE est pondérée par les événements, pas la moyenne non pondérée des environnements.

À 50 000 tirages par variante, P95 R02 passe de 14 144 à 17 402 kMAD sous cette dépendance. Pour R05, le regroupement en campagnes fait passer le P95 de 982 à 1 281 kMAD, **sans changer l’ALE analytique**. Les petits écarts des autres variantes peuvent être du bruit numérique ; ne pas les surinterpréter.

Treize variantes de queue testent également dispersion des taux, paramètres annuels de gravité, dispersion Beta et support individuel porté à 160 kMAD. Cette dernière variante rappelle que la fourchette indicative 15–80 n’est pas une limite réelle garantie. La concentration Beta change surtout la variance, pas l’espérance conditionnelle.

## Graphiques

![Distribution annuelle](../results/finance/charts/distribution_pertes_annuelles.png)

![Dépassement annuel](../results/finance/charts/depassement_annuel.png)

![Sensibilité ALE](../results/finance/charts/sensibilite_ale.png)

![Sensibilité P95](../results/finance/charts/sensibilite_p95.png)

Versions SVG modifiables au même emplacement. Histogrammes : toutes les pertes simulées et les années nulles sont incluses, axe vertical logarithmique. Dépassement : P(L>x), la masse à zéro est conservée ; représentation comprimée à environ 2 000 points sélectionnés par risque.

## Rapprochement avec le Sprint 3 et limites de décision

Les indices V×I et leurs seuils ne sont pas convertis en argent et ne sont pas recalibrés pour obtenir une ALE. R02 conserve la probabilité de travail 35 % d’AR02. La durée moyenne financière 47 h remplace le seul repère de gravité 48 h ; le support monte à 168 h via la branche R12, sans garantie sur la queue réelle.

R05 : le modèle de comptage donne P(au moins un cas)≈99,9918 %, au-delà du jugement initial 90 % (borne haute 99 %) d’AR05. **Cette divergence est explicite :** la fréquence générative financière affine l’hypothèse d’occurrence sous stationnarité ; la plage du Sprint3 n’est pas un intervalle statistique. Le niveau V5 reste identique, et les cotations ordinales préliminaires sont conservées comme telles. Le B ordinal de R05 n’est pas une validation des paramètres financiers : qualité financière C pour les deux modèles.

Les événements synthétiques sont limités en durée et gravité individuelle, mais les fréquences annuelles ne sont pas plafonnées. Les supports sont des conventions de calcul, pas des plafonds économiques. Aucune somme d’ALE, de P95 ou de score de portefeuille n’est produite. Le budget de traitement de 2 200 kMAD est distinct d’un seuil d’acceptation des pertes ; une probabilité de le dépasser ne définit pas l’appétence au risque.

À obtenir avant usage décisionnel : fréquence centrale sur plusieurs années, chemins et résultats de reprise propre, profil de coût par heure et ventilation F02/F03, dates/montants nets des14 paiements, rapprochement des campagnes, fraudes non détectées et volumes d’opportunités. La sensibilité ne remplace pas ces preuves. Pas de décision de traitement, ROI, acceptation ou cible résiduelle réalisée au Sprint4.
