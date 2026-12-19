# Lecture courante après Sprint 8

Les sections datées ci-dessous gardent leur contexte historique. H06 « non estimé » concerne le Sprint2 ; le modèle courant R02 utilise p=35 %, confiance C. H27 R01/R07 est dépassé par le retrait des crédits au Sprint5. R05 : ancienne hypothèse90% remplacée par le modèle99,9918%, V5. Registres courants : data/risk_register.json, data/risk_assumptions.json et data/financial_model_inputs.json. Voir analysis/reconciliation_sprint8.md et le gel final. Aucun ancien statut préparatoire ne remplace les résultats actuels.

# Registre des hypothèses, estimations et incertitudes

Version du 18 décembre 2026, après Sprint 2. Aucun scénario n’est coté. Les seuils et cadres proposés sont des hypothèses de méthode, distinctes des données financières du cas.

| ID | Nature | Élément | Fondement / portée | Validation ou action requise | Statut |
|---|---|---|---|---|---|
| H01 | Convention proposée | Plan de traitement sur 12 mois après lancement | Énoncé, diapositives 2 et 13 ; M1 à M12 sans date de lancement inventée | Distinguer l’horizon probabiliste fixe H15 de l’exécution réelle du plan | Proposé |
| H02 | Incertitude | Horaires d’ouverture et fenêtres de maintenance absents | Interdiction d’arrêt planifié en heures d’ouverture, diapositive 2 | Faire approuver les fenêtres par agences, centre d’appels et métiers ; prévoir retour arrière | Ouvert |
| H03 | Incertitude juridique | Désignation IIV/SIS et statut public non établis | Diapositive 11 ; registre JC01–JC04 | Champs officiels étudiés au Sprint 2 ; obtenir statut/désignation et qualifier aussi les rôles opérateur, sans présumer l’assujettissement | Applicabilité étudiée, preuve du statut ouverte |
| H04 | Incertitude juridique | Autorisation CNDP du transfert non retrouvée | P10 | Demander registre, récépissés, autorisations, pays, destinataires et contrats ; vérifier droit applicable | Ouvert |
| H05 | Incertitude de preuve | Efficacité des contrôles partiellement documentée | P01–P15 | Distinguer présence, couverture, exploitation et efficacité ; justifier chaque crédit | Ouvert |
| H06 | Incertitude financière | Fréquence d’un incident central majeur insuffisamment documentée | I01 concerne un agent, pas le cœur compagnie | Choisir et justifier basse/centrale/haute dans le sprint quantitatif ; confiance explicite | Non estimé |
| H07 | Incertitude de dénominateur | « dossier concerné » pour le coût d’exposition | 8 200 documents et environ 2 500 assurés dans I04 ; diapositive 9 | Définir l’unité facturée sans confondre documents, assurés, contrats et dossiers | Ouvert |
| H08 | Incertitude de recouvrement | Coûts métiers et IT de l’arrêt central, puis réponse à incident | Diapositive 9 | Décomposer les coûts pour éviter de recompter la même remédiation ou perte | Ouvert |
| H09 | Incertitude de reprise | Test de bascule de mars 2026 et reprise après attaque | P11–P14 | Définir périmètre, dépendances et critères de restauration saine ; aucune preuve d’immutabilité | Ouvert |
| H10 | Incertitude de preuve | P05 : « 8 sur le progiciel, patchés par l’éditeur » | Ces correctifs figurent dans les 41 critiques hors délai | Interprétation prudente : responsabilité de l’éditeur, correction non démontrée | À confirmer |
| H11 | Incertitude technique | Diagramme fonctionnel sans détail d’exploitation | Diapositive 4 | Liens inspectés visuellement dans la vue OOXML le 18/12/2026 ; ne pas inférer segmentation, ACL, protocoles ou efficacité du WAF | Sens du schéma clarifié ; détail technique absent |
| H12 | Incertitude de date | Dates individuelles des incidents non fournies | Diapositive 8 : « sur les 12 derniers mois » | Conserver la période relative ; ne pas l’assimiler automatiquement à l’année civile 2026 | Ouvert |
| H13 | Incertitude financière | Ventilation CAPEX/OPEX, fiscalité et récurrence après année 1 absentes | Catalogue, diapositive 10 | Conserver les coûts pédagogiques agrégés année 1 ; ne pas inventer une TVA ou un coût récurrent | Ouvert |
| H14 | Incertitude de métrique métier | « 1 200 déclarations / jour, dont 70 % de remboursements santé » | Diapositive 3 | Garder la formulation ; clarifier déclarations, remboursements, dossiers et opérations avant toute dérivation | Ouvert |
| H15 | Convention analyste | Horizon probabiliste 01/12/2026–30/11/2027 | Douze mois après l’arrêté 30/11/2026 ; aucune réalisation postérieure supposée connue | Si lancement du plan décalé, préciser et réviser la projection ; garder les faits à l’arrêté | Fixé v1 avant cotation |
| H16 | Proposition organisationnelle | Propriétaires métier et délégations | Sinistres, distribution, antifraude ; DG/Conseil ; comité sans signature présumée | Obtenir organigramme, mandats et approbations ; aucun propriétaire effectivement nommé par les consultants | Proposé |
| H17 | Convention analyste | Probabilité V1–V5 : bornes 5/20/50/80 % sur douze mois | Grille commune, pas seuil ISO/NIST imposé | Documenter l’estimation et les bornes ; une alerte ou ARO n’est pas une probabilité | Fixé v1 avant cotation |
| H18 | Convention analyste | Six impacts, max et bornes financières/opérationnelles/confidentialité | Méthode v1 ; finances par épisode en kMAD ; besoins C/I/D séparés sur 1–3 | Valider auprès métiers ; appliquer sans adapter les seuils au résultat souhaité | Fixé v1 avant cotation |
| H19 | Convention analyste | S=V×I ; bandes 1–4/5–9/10–15/16–25 ; planchers I4/I5 | Grille de décision ; score ordinal sans valeur monétaire | Conserver score brut et motif des surclassements ; droit impératif prioritaire | Fixé v1 avant cotation |
| H20 | Convention analyste | Confiance A/B/C séparée de V ; preuves anciennes à challenger après douze mois | Qualité, couverture, représentativité et hypothèses, pas multiplicateur | Qualifier V/I et borne haute crédible ; âge de preuve pas délai légal de péremption | Fixé v1 |
| H21 | Convention analyste | Porte de qualité et traitement des inconnues | Pas d’acceptation ordinaire avec entrée déterminante indéterminée | Recueillir les preuves et itérer ; pas de score 1 ou 5 fabriqué | Fixé v1 |
| H22 | Proposition d’inventaire | Six services, six actifs métier et 21 supports ; C/I/D 1–3 | Regroupements fonctionnels et besoins proposés, liens fins à confirmer | Valider contenu santé, flux, accès réels, héritage et tolérances non chiffrées | Inventaire v1 proposé |
| H23 | Proposition de délégation | Durées maximales 365/180/90/30 jours ; revues 180/90/30/7 jours | Cadre d’acceptation v1 ; adoption du Conseil nécessaire | Renseigner dates réelles, délégations et conditions ; première revue du cadre proposée au 31/01/2027 | Proposé, non approuvé |
| H24 | Incertitude de version juridique | Consolidations 17-99 et 01/AS/19 non certifiées exhaustives au 30/11/2026 | Articles officiels lus, mais datations internes et version 2022 de circulaire signalées | Maintenir veille ciblée ; ne pas effacer les sources ou prétendre une certification exhaustive | Réserve documentée |
| H25 | Incertitude de date opposable | Transition cloud calculée à partir de BO7432 FR du 21/08/2025 | Art.18–19 et arrêté3-17-25 ; 24 mois donnent 21/08/2027 comme repère | Confirmer édition générale opposable et conditions de recours existant avant invoquer une échéance contraignante | Conditionnel ; aucun dépassement affirmé |

Les données financières de l’énoncé sont des **estimations fournies**, même lorsqu’elles sont transcrites exactement. Les pertes I02 et I03 sont des **faits historiques du cas fictif**. Les futurs résultats de modèles seront des estimations de l’analyste.

## Sprint3 — hypothèses de cotation, non faits établis

| ID | Hypothèse / convention | Justification et limite | Action / statut |
|---|---|---|---|
| H26 | Probabilités et gravités AR01–AR12 en cas bas/central/haut | Jugements explicites non calibrés ; les incidents motivent les scénarios, pas les pourcentages | Ouvert ; validation propriétaires et preuves. Si impossible à borner, rendre la cotation indéterminée |
| H27 | Deux crédits numériques de jugement seulement : R01 etR07 | Mot de passe exigé et espace connu fermé ; taille des réductions non mesurée ; bornes hautes conservent la classeV inhérente centrale | Ouvert ; retirer/revoir les crédits sans preuve suffisante ; aucune efficacité générale affirmée |
| H28 | Repères financiers par épisode pour la seule dimension de gravité | F02×durée ou proxy F03 ; montants supplémentaires spéculatifs marqués hypothèses ; pas SLE complète/ARO/ALE | Ouvert ; coûts nets et chevauchements à préciser avant Sprint4 |
| H29 | R12 est branche de reprise compromise d’un événement parent | V annuelle de l’événement conjoint, pas P(échec seul sachant reprise) ; pas indépendance présumée | Fixé comme règle anti-double-compte ; paramètres à confirmer |
| H30 | Aucun manquement impératif confirmé sur la seule absence de pièces | Obligations Sprint2 maintenues ; flux étrangerR08 juridiquement non résolu | Obtenir preuves, pays, contrats et voie CNDP ; un écart confirmé imposera régularisation |
| H31 | Départage ordinal : bande, S, vérification juridique, dépendances, ID | Critères de départage annoncés ; ne modifient ni S ni les seuils v1 | Proposé, sans poids financier ni approbation entreprise |

Les fiches AR suivantes relient les hypothèses numériques à leur propriétaire et aux données manquantes. Le détail de chaque dimension et des deux états figure dans `data/risk_assumptions.json` et `data/risk_register.json`. Aucun nombre prospectif ci-dessous n’est une fréquence observée.

| ID | Risque | P annuel actuel bas / central / haut | Vérification déterminante | Propriétaire proposé |
|---|---|---|---|---|
| AR01 | R01 | 20% / 60% / 95% | Personnes distinctes et contenu des 300 contrats I05 ; Droits et journaux des comptes partagés ; Tests d’authentification et couverture réelle des agents | Distribution |
| AR02 | R02 | 10% / 35% / 70% | Chemins de propagation, efficacité EDR et comptes privilégiés ; Test de restauration propre sous identité isolée ; Durées, modes dégradés et pertes nettes sans chevauchement | Sinistres ; coordination DG des services partagés |
| AR03 | R03 | 10% / 35% / 70% | Matrice des privilèges éditeur et sessions nominatives ; Rapprochements détectant les modifications de garanties ; Volumes de contrats modifiables par session | Distribution |
| AR04 | R04 | 10% / 35% / 70% | Liste CVE, preuve de patch et tests de régression ; Exposition réelle du cœur et chemins réseau ; Défaut commun au secours et capacité de correction en urgence | Sinistres ; coordination DG des services partagés |
| AR05 | R05 | 60% / 90% / 99% | Montants et dates des14 cas, rattachements pour éviter doublons ; Flux et habilitations RIB/validation par canal ; Vérification indépendante et récupération nette | Sinistres |
| AR06 | R06 | 20% / 60% / 90% | Retest complet autorisation et segmentation des portefeuilles ; Journaux API et usages réels depuis juin ; Nombre de personnes et champs accessibles | Distribution |
| AR07 | R07 | 15% / 40% / 75% | Preuve de correction et inventaire complet des espaces ; Logs d’accès aux19 jours et personnes distinctes ; Rapports de revue cloud et nature santé des pièces | Sinistres |
| AR08 | R08 | 10% / 35% / 75% | Pays, destinataires, flux et sous-traitants ultérieurs ; Autorisation/voie CNDP et formalités couvrant les traitements ; Contrats complets, instructions et droit d’audit effectif | Distribution ; Sinistres associé pour les données RIB |
| AR09 | R09 | 20% / 60% / 90% | Capacité anti-DDoS testée et métriques WAF ; Modes dégradés et tolérance métier du canal ; Composantes réelles des45 kMAD I03 | Distribution |
| AR10 | R10 | 5% / 60% / 90% | Échantillon de dossiers payés réellement frauduleux ; Performance et couverture du contrôle photo ; Distribution des montants propres aux faux sinistres | Antifraude ; Sinistres responsable du paiement |
| AR11 | R11 | 10% / 30% / 65% | SLA, architecture zones, DNS et indépendance GED/mobile ; Rapport GED et test mobile de bout en bout ; Mode dégradé, pièces locales et effets sur instruction | Sinistres ; Distribution associée et coordination DG |
| AR12 | R12 | 10% / 35% / 65% | Suppression contrôlée et restauration isolée avec identité de secours ; Preuves d’immutabilité/retention et indépendance AD/cloud ; Temps de retour métier, données perdues et réconciliation | Sinistres ; coordination DG des services partagés |

## Sprint4 — finance exécutée, hypothèses non validées

Les tableaux précédents sont historiques. H06 est maintenant modélisé, toujours non calibré empiriquement ; H08 reste ouvert, fraction supplémentaire F03=0 au central ; H12 retient12 mois relatifs pour I02 sans dates individuelles ; H28 est complété par les SLE/ARO/ALE. AR02 etAR05 reçoivent une actualisation financière explicite dans le JSON, sans effacer leurs jugements ordinaux Sprint3.

| ID | Choix / réserve | Source et justification | Statut / sensibilité |
|---|---|---|---|
| H32 | Deux modèles annuels actuels R02/R05 | AF01–AF16 ; données canoniques financial_model_inputs.json | Exécutés, qualité financièreC ; aucune cible |
| H33 | Fréquence centrale cœur Gamma-Poisson, p35 %, ARO0,454835 | AR02 reste un jugement, aucune fréquence centrale tirée de I01 | C ; tester p10/70 %, dispersion1/16 |
| H34 | Durée totale en mélange normal/dégradé, moyenne47 h | Branche R12 intégrée ;168 h n’est pas une garantie de reprise ni une borne réelle | C ; q et durées en sensibilité |
| H35 | F03 entièrement exclu du supplément central | F02 inclut IT et ventilation absente ; fractions50/100 % uniquement conditionnelles | Ouvert ; calculs analytiques distincts, pas double compte |
| H36 | Prior de comptage fraude subjectif et pertes individuelles synthétiques | 14 cas/520 kMAD calibrent des moments, pas une fréquence future certaine ni une variance observée | C ; ARO12,8, moyenne perte42,38 ; aucun montant individuel inventé |
| H37 | Campagnes inconnues : géométrique moyenne3 en variante seulement | Comparaison à espérance de cas inchangée ; pas14 campagnes déduites de14 paiements | C ; P95 change, ALE inchangée |
| H38 | Dépendances annuelles et indépendances centrales explicites | q/coût ou gravité moyenne communs par année ; stress fréquence/reprise corrélé exécuté | C ; aucune somme de risques ou P95 portefeuille |
| H39 | Probabilité fraude financière≈99,9918 % vs AR05 initial90 % | Affinement par modèle génératif sous stationnarité ; hors ancienne plage haute99 %, divergence documentée | V5 inchangé ; C financier distinct duB ordinal |
| H40 | P95 modélisé et supports synthétiques | Pas pire cas, plafond, intervalle de confiance ni garantie empirique | Jeux bas/haut pas quantiles ; confirmer queues et sous-détection |

### Fiches AF01–AF16

Chaque fiche complète contient valeur/plage, unité, source, rationale, confiance et sensibilité dans [hypotheses_financieres.md](hypotheses_financieres.md). Le JSON canonique reste la seule entrée des calculs.

| ID | Paramètre | Confiance | Référence |
|---|---|---|---|
| AF01 | Unité et horizon | B | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF02 | Fréquence R02 | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF03 | Durée normale R02 | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF04 | Reprise dégradée conditionnelle | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF05 | Durée totale dégradée R02 | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF06 | Taux de coût effectif du cœur | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF07 | Frais de réponse et allocation | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF08 | Fréquence de cas fraude | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF09 | Bornes de perte nette individuelle | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF10 | Moyenne annuelle de gravité fraude | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF11 | Dispersion conditionnelle des cas | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF12 | Dépendances annuelles | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF13 | Campagnes fraude alternatives | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF14 | Simulation | B | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF15 | Temps et extrapolation de coût | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |
| AF16 | Exclusions et plafonds | C | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |

## Sprint5 — évaluation, arbitrage et cibles de conception

Les sections précédentes sont historiques. H27/D32 (crédits de jugement sur mot de passe et fermeture locale) sont explicitement révisés par IR01/IR02 : crédits numériques retirés. IR03 aligne p fraude dans les états inhérent/actuel sur la calibration courante et élargit la plage, sans changer V5. Aucune observationP/I n’est réécrite.

| ID | Choix / incertitude | Fondement et limite | Validation requise |
|---|---|---|---|
| H41 | Retrait des deux crédits actuels insuffisamment étayés | R01 actuelV5/S15 ; R07V4/S16 ; existence des contrôles toujours reconnue | Effet annuel à prouver ; ne pas confondre absence de crédit et inefficacité certaine |
| H42 | Alignement p fraude≈99,9918 %, confianceV=C | ModèleGamma-Poisson stationnaire, pas probabilité mesurée ; bas60 %/haut99,9999 % non statistiques | Recalibrer cas/campagnes et régime ; niveauxV5 inhérent/actuel restent égaux |
| H43 | Sélection intégrale7 lots à2 120 kMAD, marge80 | M02/M03/M04/M05/M07/M09/M12 ; CAPEX+OPEX année1 agrégés | Devis all-in, charge interne, fiscalité et récurrence à confirmer ; pas rabais fictif |
| H44 | Cibles TR01–TR12 annualisées après finM12 vérifiée | Même durée12 mois, T0 et date cible non fixés ; pas exposition moyenne pendant déploiement | Fixer dates, config et preuves avant décision ; état actuel demeure jusqu’à recotation |
| H45 | Baisses de V spécifiques, aucune baisse de six impacts | Mesures préventives sans plafond robuste de conséquence d’un épisode réussi ; confianceC | Tests T-Mxx et hypothèses métier ; sinon aucun crédit cible |
| H46 | M03 peut réduire taux de cas sans franchir seuilV5 | Sous modèleS4, >86,7 % de succès empêchés environ seraient nécessaires pour p<80 % | Aucun tel effet annuel démontré ; conserverV5 cible, pas ALE résiduelle fabriquée |
| H47 | DAG de jalons faisable sous capacité confirmée | Parallélisme et périmètres catalogue proposés ; pas preuve des effectifs disponibles | G00 et fenêtres hors ouverture des deux réseaux ; pas exception inventée |
| H48 | Obligations et audit indépendant restent à financer si besoin | M12 audit tiers distinct deJ12 ; U01–U05 inconnus, pas coût zéro | G02 dates/devis ; si surcoût>80 sans budget existant prouvé, réarbitrer/escalader sans dispense |
| H49 | DP1 conditionnel, DP2 négatif | Aucun risque accepté ; troisCritiques/huitÉlevés/unModéré en ciblecentraleC, haut gouverne le circuit | Autorités réelles doivent décider ; plan12 mois ne vaut pas dérogation12 mois |

### Hypothèses TR de cible

| ID | Risque | Probabilités de travail bas/central/haut | Confiance | Vérification |
|---|---|---|---|---|
| TR01 | R01 | 5 % / 30 % / 75 % | C | Collecter essais de contournement, couverture et incidents/volumes ; la plage reste hypothèse TR01, pas effet mesuré. |
| TR02 | R02 | 4 % / 15 % / 40 % | C | T-M02/T-M04/T-M09 ; aucune baisse I5 car retour métier propre total dans tolérances non démontré, ni mode dégradé financé. |
| TR03 | R03 | 4 % / 15 % / 60 % | C | T-M02/T-M04, autorisations d’écriture réelles et tests d’abus ; lot altérable toujours potentiellement2 000, I4 conservé. |
| TR04 | R04 | 4 % / 15 % / 40 % | C | Rescans et non-régression sur production/secours, preuves de restauration ; I5 conservé faute de délai métier vérifié. |
| TR05 | R05 | 60 % / 99,9918 % / 99,9999 % | C | T-M03 tous canaux, rapprochement des14 cas, overrides et dépendance des validateurs ; taux futur à établir avant franchissement d’un seuil V. |
| TR06 | R06 | 2 % / 12 % / 55 % | C | T-M05 complet3 banques/rôles, nouveau test après chaque version ; aucune hypothèse de plafond de personnes, I4 conservé. |
| TR07 | R07 | 3 % / 15 % / 70 % | C | T-M07/T-M02, couverture de tous espaces et preuve de traitement des dérives ; volume/sensibilité exposable non limité, I4 central/I5 haut conservés. |
| TR08 | R08 | 10 % / 35 % / 75 % | C | Pas de baisse V/I. Pièces pays/flux/contrats et base juridique impératives ; audit seul ne prouve pas moindre fuite. |
| TR09 | R09 | 20 % / 60 % / 90 % | C | V/I inchangés. Proposer financement M08 ou alternative d’évitement limitée après validation de la capacité métier ; aucun mode dégradé efficace inventé. |
| TR10 | R10 | 5 % / 60 % / 90 % | C | V/I inchangés. Qualifier faux dossiers payés, corpus et performance des sondages avant arbitrage M06. |
| TR11 | R11 | 10 % / 30 % / 65 % | C | V/I inchangés ; obtenir SLA/rapport GED, dépendancesDNS et test mobile. M09 n’est pas un site alternatif mobile. |
| TR12 | R12 | 2 % / 10 % / 35 % | C | T-M02/T-M09, suppression adverse et restauration intègre ; I5 conservé si l’échec survient, IAM/DNS et retour métier complet restent des dépendances. |

Valeurs de conception, pas efficacités mesurées. L’incertitude est explicite et ne réduit pas artificiellement la vraisemblance. Pour les impacts, les bornes des six dimensions restent celles du courant ; justification et tests complets dans le registre cible.

## Sprint 6 — hypothèses de reprise et gouvernance

Le budget et les trois états de risque du Sprint 5 sont conservés. Les objectifs et procédures ci-dessous ne deviennent pas des capacités, des accords ou des notifications par leur rédaction.

| ID | Hypothèse / choix | Source / limite | Validation |
|---|---|---|---|
| H50 | RTO 6/18/36 h, distincts des maxima 8/24/48 h | Réserve 25 % analyste avant tolérance déclarée ; test 12 h technique ne vaut pas RTO cyber métier | Faire approuver par Sinistres/Distribution et tester, pas garantie |
| H51 | RPO 15/30/120 min, réserve par rapport à 30/60/240 min | Objectif de perte moindre ; point cohérent/rejeu 15 min non démontré par réplication 30 min/perte 60 min | Prouver copie propre, journaux/rejeu et cohérence des données partagées |
| H52 | Plan de restauration arrêté si confiance non établie | Identités/cleanroom/clé/copie sûrs non démontrés ; site Rabat pas automatiquement propre | Clore GR01–GR10 avec preuves, capacité et devis sans coûts zéro |
| H53 | EX01 technique lié M09, EX02 complet lié M10 distinct | M09 test de copie/restauration ne prouve pas PCA complet ; M10=150 non retenu, PA+M10=2 270 | Au minimum 70 supplémentaires si toute marge 80 disponible, plus besoins non chiffrés possibles |
| H54 | Douze fiches non approuvées ; revue dossier 23/12/2026 proposée | Date de suivi demandée, pas réunion créée ni date D ; expirations/revues effectives nulles | D réel déclenche 30/7 ou 90/30 selon borne haute et droit |
| H55 | Délais internes 15/30/60/120 min sont des cibles d’organisation | Pas délais légaux ni SLA fournisseur ; aucune règle générale 72 h importée | Conformité qualifie art. 17ACAPS, art. 8/14/27/30/33 conditionnels 05-20, changements art. 15 de 09-08 |
| H56 | Dix KRI, seuils analystes et source manquante non verte | Sources existantes/planned à valider ;140 comptes signalés pas 140 compromissions ;1 900 suspects pasfraudes payées | Dénominateurs/périmètres et fraîcheur à prouver avant mesure |
| H57 | Horloges avec fuseau et chronologie UTC | RTO depuis perte de fonction, pas activation ; RPO depuis dernier point transactionnel propre | Conserver durées techniques, métier, virtuelles et inconnues séparées |
| H58 | Périodicités internes distinctes des cycles légaux | Test P13 mars 2026 de portée limitée ; dernier cycle cyber complet/audit indépendant inconnu | Conformité vérifie échéances, pas report automatique à M8 ou au prochain calendrier |
| H59 | Canaux officiels actuels, contacts compagnie inconnus | SN04 consulté 18/12/2026, pas annuaire historique ; pages ACAPS5/6 réellement relues | Vérifier destinataires/canaux et remplir titulaires/suppléants/mandats |
| H60 | Aucun mode manuel ni rejeu bancaire crédité sans preuve | Pas de capacité ou flux détaillé dans le cas ; PR11 banques exécutantes distinctes de PR06 banques API | Établir données indépendantes, ressources, contrôles et validation avant compter une reprise |
