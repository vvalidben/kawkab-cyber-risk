# Énoncé original — extraction structurée

Texte extrait du fichier OOXML ; ce document ne remplace pas la lecture visuelle.
SHA-256 : `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`

## Diapositive 1

DOSSIER ÉTUDIANT
Sujet 3 — Assurance marocaine
Kawkab Assurances : évaluer et réduire l’exposition aux risques cyber
Mission de conseil fictive  |  ISO/IEC 27005:2022 • NIST SP 800-30 Rev. 1
Cyber-résilience (PRA), fraude et réglementation marocaine
GESTION DES RISQUES CYBER  •  BAC+5  •  GROUPES DE 4
EMSI
ÉCOLE MAROCAINE DES SCIENCES DE L’INGÉNIEUR


Aucune note substantielle détectée.

Objets : {"sp": 12, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 2

01 / MANDAT
Le comité des risques vous mandate
Vous êtes une équipe de quatre consultants en gestion des risques cyber.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
02
Situation
La compagnie digitalise la souscription et la gestion des sinistres. La direction veut connaître les risques cyber susceptibles de compromettre ses services, ses données et la confiance des assurés.
Décision attendue
Présenter une analyse argumentée, hiérarchiser les risques et proposer un plan de traitement chiffré sur 12 mois.
Périmètre
Progiciel contrats/sinistres, appli, portail intermédiaires, API bancassurance, GED cloud, identité, sauvegardes, prestataires. Fraude incluse si elle exploite le SI ; souscription et placements exclus.
Contraintes
Enveloppe additionnelle de 2,2 MMAD en année 1. Pas d’interruption planifiée pendant les heures d’ouverture des agences et du centre d’appels. Hypothèses explicites.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 3

02 / CONTEXTE
Un assureur multibranche en transformation
Toutes les informations et données de Kawkab Assurances sont fictives.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
03
1,1 million d’assurés
Dont 300 000 utilisateurs de l’appli mobile. Automobile (55 % des primes), santé collective, habitation, épargne.
420 intermédiaires · 900 salariés
Agents et courtiers sur le portail ; 3 banques via API. Directions sinistres, distribution, DSI, RSSI, risques, conformité et antifraude distinctes.
1 200 déclarations de sinistres / jour
Dont 70 % de remboursements santé ; pics auto après intempéries. Règlements par virement, certains urgents (santé, auto).
2 sites au Maroc + cloud
Production à Casablanca, secours à Rabat ; GED et appli chez un hébergeur cloud en Europe. Fournisseurs : éditeur du progiciel, centre d’appels, SOC externalisé.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 4

03 / SI
Architecture fonctionnelle simplifiée
Les liens représentent les dépendances logiques ; aucun détail d’exploitation technique n’est fourni.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
04
Assurés / appli mobile
Agents & courtiers (portail)
Centre d’appels / experts
Passerelle API / WAF
Réseau interne / IAM
Accès éditeur / prestataires
Progiciel contrats / sinistres
Bases assurés / GED cloud
Sauvegardes / site secours
Dépendances transverses : annuaire, DNS, réseau, journaux SOC, banques partenaires (API), SMS OTP et sauvegardes.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 36, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 5

04 / PREUVES
Éléments d’audit : postes, identité et cloud
Extraits d’audit arrêtés au 30 novembre 2026 ; les observations sont des indices, pas des scénarios déjà rédigés.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
05
ID
Source / date
Constat
P01
Inventaire EDR · 11/2026
88 % des postes compagnie et 65 % des serveurs couverts ; postes des agents généraux (hors domaine) non gérés par la compagnie.
P02
Export IAM · 11/2026
MFA sur le VPN salariés ; portail intermédiaires par mot de passe seul ; 140 comptes partagés chez les agents généraux.
P03
Revue des droits · 10/2026
Un gestionnaire sinistres peut créer un bénéficiaire et valider un règlement jusqu’à 50 kMAD seul.
P04
Audit cloud · 09/2026
1 espace GED exposé publiquement par erreur, corrigé ; revue trimestrielle prévue depuis 01/2026, aucune exécution prouvée.
P05
Scan interne · 11/2026
41 correctifs critiques hors délai ; 8 sur le progiciel, patchés par l’éditeur qui s’y connecte via un compte partagé.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 46, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 6

05 / PREUVES
Éléments d’audit : canaux digitaux et tiers
Interpréter les mesures existantes, leurs limites et la qualité de leurs preuves.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
06
ID
Source / date
Constat
P06
Test d’intrusion · 06/2026
API bancassurance : une banque partenaire peut consulter les contrats d’une autre banque ; aucun retest.
P07
Rapport antifraude · 11/2026
1 900 déclarations auto suspectes en 2026 contre 1 350 en 2025 (photos réutilisées ou générées par IA) ; contrôle par échantillonnage.
P08
Contrat centre d’appels · 2026
Prestataire à l’étranger pouvant modifier les coordonnées bancaires des assurés ; pas de clause d’audit sécurité.
P09
Rapport SOC · 10/2026
Supervision 24/7 ; journaux cloud et portail intermédiaires non intégrés ; délai moyen de qualification : 4 h.
P10
Entretien conformité · 11/2026
Transfert vers le centre d’appels à l’étranger : autorisation CNDP non retrouvée ; déclarations CNDP à jour pour le siège seulement.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 46, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 7

06 / PREUVES
Sauvegardes et reprise
La compagnie dispose d’un site de secours et d’un hébergement cloud ; il reste à établir sa capacité réelle de reprise après compromission.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
07
ID
Source
Observation
P11
Rapport exploitation
Progiciel répliqué toutes les 30 min vers Rabat ; GED cloud sauvegardée par l’hébergeur (contrat non vérifié).
P12
Audit sauvegardes
Sauvegardes gérées via l’annuaire ; copies cloud supprimables par les admins cloud ; immutabilité non démontrée.
P13
PV test PRA · 03/2026
Bascule du progiciel en 12 h ; perte mesurée : 1 h. GED cloud testée par l’hébergeur (rapport fourni) ; appli mobile hors test.
P14
Entretien métiers
Interruption maximale déclarée : déclaration de sinistre 8 h, règlements 24 h, émission de contrats 48 h. Perte tolérée : 30 min, 1 h et 4 h.
P15
Procédure de crise
Cellule de crise définie ; pas de procédure d’information ni des intermédiaires ni des autorités ; dernier exercice : 2023.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 46, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 8

07 / HISTORIQUE
Incidents et signaux sur les 12 derniers mois
Les volumes d’alertes, les incidents avérés et les pertes ne doivent pas être confondus.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
08
ID
Fait observé
Conséquence constatée
I01
1 attaque par rançongiciel chez un agent général (poste hors domaine)
Portail non atteint ; agence arrêtée 3 jours ; impact compagnie non chiffré.
I02
14 règlements de sinistres détournés (changement frauduleux de RIB)
520 kMAD nets ; 6 cas via le centre d’appels, 5 via l’appli, 3 non déterminés.
I03
1 saturation malveillante de l’application mobile
3 h d’indisponibilité ; 45 kMAD de coûts.
I04
1 espace de stockage de la GED exposé publiquement
8 200 documents (≈ 2 500 assurés) exposés pendant 19 jours ; consultation non établie.
I05
4 signalements d’intermédiaires (connexions inhabituelles)
1 compte compromis confirmé ; 300 contrats consultés ; enquête en cours.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 46, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 9

08 / DONNÉES FINANCIÈRES
Chiffrer deux risques cyber majeurs
Les estimations sont fictives ; elles servent à construire des hypothèses et non des résultats imposés.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
09
Poste
Donnée indicative
Précaution
Indisponibilité appli / portail
30 kMAD / heure
Coût net estimé ; exclut les déclarations simplement différées.
Interruption du progiciel central
120 kMAD / heure
Coûts métiers et IT ; éviter le double comptage avec l’appli et le portail.
Réponse à incident majeur
300 à 800 kMAD / événement
Investigation, assistance, remédiation initiale.
Fraude au règlement de sinistre
15 à 80 kMAD / cas
Perte nette par cas ; historique I02 comme point de calibration.
Exposition de données
50 à 150 MAD / dossier concerné
Gestion et information des assurés ; pas de sanction présumée.
Pour les fréquences sans historique suffisant, construire une hypothèse basse / centrale / haute et justifier la confiance.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 48, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 10

09 / BUDGET
Catalogue de mesures envisageables
Estimations de coût année 1 (CAPEX + OPEX année 1) ; alternatives permises si chiffrées et argumentées.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
10
Mesure candidate
kMAD
Mesure candidate
kMAD
EDR et SOC étendus (cloud, portail)
380
MFA portail intermédiaires et PAM
450
Double validation règlements / RIB
160
Durcissement et gestion des correctifs
260
Sécurité API bancassurance / retests
300
Antifraude sinistres (images, scoring)
600
Gestion de la posture cloud (CSPM)
250
Protection DDoS de l’appli mobile
200
Sauvegardes immuables / test restauration
520
Exercice de crise cyber et PRA
150
Sécurité des intermédiaires (charte, postes)
220
Audit tiers, contrats et conformité CNDP
180
Budget : 2 200 kMAD. Les coûts sont pédagogiques ; expliquer les dépendances et l’efficacité attendue des mesures.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 68, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 11

10 / RÉFÉRENCES
Réglementation et référentiels à investiguer
Pour chaque obligation, citer un texte en vigueur, son article ou sa disposition et justifier son applicabilité.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
11
ISO/IEC 27005:2022
Cadre de gestion des risques liés à la sécurité de l’information.
iso.org/fr/standard/80585.html
NIST SP 800-30 Rev. 1
Guide d’appréciation des risques : sources de menace, événements, vulnérabilités, vraisemblance, impact et incertitude.
csrc.nist.gov/pubs/sp/800/30/r1/final
CNDP / DGSSI
Loi 09-08 : sécurité des traitements, sous-traitants et transferts à l’étranger. Loi 05-20 et DNSSI : vérifier le statut IIV/SIS (et le décret cloud 2-24-921). Le cas ne fournit pas de désignation IIV.
cndp.ma • dgssi.gov.ma
ACAPS
Loi 17-99, loi 64-12 et circulaires ACAPS en vigueur. Orientations SBR Pilier 2 (contrôle interne, PCA, sous-traitance) : point de départ, pas preuve d’obligation.
acaps.ma
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 12

MÉTHODE / ISO 27005
La démarche à suivre
Une seule démarche d’appréciation et de traitement ; NIST approfondit l’identification et l’analyse.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
12
Communication et consultation
Surveillance et revue
1  Établissement du contexte
APPRÉCIATION DU RISQUE
2  Identification
3  Analyse
4  Évaluation
Appréciation satisfaisante ?  Non → revoir le contexte ou l’analyse
5  Traitement du risque
Risque résiduel acceptable ?  Non → nouveau traitement / arbitrage
6  Acceptation par les propriétaires des risques
↓
↓
↓
↓
Les activités transversales accompagnent chaque étape ; ne pas attendre la fin pour les réaliser.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 37, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 13

ÉTAPE 1 / CONTEXTE
Établir le contexte de l’étude
Question : dans quel cadre allons-nous gérer les risques cyber ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
13
Périmètre et enjeux
Précisez les services, actifs, sites, dépendances et exclusions. Identifiez les objectifs métier et l’horizon d’analyse (12 mois).
Parties prenantes et réglementation
Identifiez les acteurs, propriétaires et obligations applicables. Recherchez au moins quatre obligations pertinentes avec source officielle et justification.
Critères d’appréciation
Définissez les échelles V et I (1 à 5), les dimensions d’impact, la règle d’agrégation et de calcul du niveau de risque.
Critères d’acceptation
Fixez les seuils, les autorités de décision et les règles d’escalade. Livrables : restitution 03 à 05.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 14

ÉTAPE 2 / IDENTIFICATION
Identifier les risques cyber
Question : quels événements pourraient compromettre les objectifs de Kawkab Assurances ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
14
Processus et actifs
Identifiez les processus critiques, les actifs métier et supports ainsi que leurs besoins de confidentialité, intégrité et disponibilité.
Dépendances et mesures
Repérez les dépendances internes, externes et les dispositifs de sécurité en place à partir du dossier.
Scénarios cyber
Construisez 10 à 12 scénarios distincts : source de menace, événement, vulnérabilité ou condition, actif et conséquence métier.
Traçabilité
Reliez les scénarios aux preuves P01–P15 et incidents I01–I05. Distinguez faits et hypothèses. Ne cotez pas encore. Restitution 06 à 08.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 15

ÉTAPE 3 / ANALYSE
Analyser les risques
Question : quelle est l’exposition de la compagnie ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
15
Risque inhérent
Estimez V et I sans tenir compte des mesures de sécurité existantes ; utilisez les critères définis à l’étape 1.
Risque actuel
Examinez les mesures existantes et leur efficacité démontrée. Recalculez V et I en tenant compte de leurs limites.
Preuves et confiance
Justifiez séparément V et I ; précisez preuves, hypothèses, incertitudes et niveau de confiance A/B/C.
Quantification financière
Quantifiez deux risques : SLE, ARO, ALE. Réalisez une simulation Monte-Carlo pour au moins un risque ; commentez moyenne et percentile. Restitution 09 à 12.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 16

ÉTAPE 4 / ÉVALUATION
Évaluer et prioriser les risques
Question : l’exposition actuelle est-elle acceptable ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
16
Comparaison aux critères
Positionnez les risques inhérents et actuels dans les matrices ; comparez les scores actuels aux seuils retenus.
Priorisation
Déterminez les risques acceptables, à traiter ou à escalader ; justifiez les priorités, y compris les enjeux réglementaires.
Point de décision 1
L’appréciation est-elle satisfaisante ? Identifiez les lacunes, les hypothèses fragiles et les analyses à compléter.
Itération et livrable
Si nécessaire, revoyez le contexte, l’identification ou l’analyse avant de poursuivre. Restitution 13 et 14.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 17

ÉTAPE 5 / TRAITEMENT
Traiter les risques et arbitrer
Question : comment réduire l’exposition dans les limites du budget ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
17
Options et mesures
Choisissez réduction, évitement, partage ou maintien du risque. Reliez chaque mesure à un scénario et aux obligations applicables ; documentez les contrôles retenus/non retenus et leur justification.
Plan et budget
Construisez le plan sur 12 mois : coûts, responsables, échéances, dépendances et preuves de réalisation. Respectez 2 200 kMAD ; évitez les doubles comptes.
PRA cyber
Pour un scénario majeur du registre, justifiez RTO/RPO, ordre de reprise, restauration sûre et tests. Comparez objectifs métier et capacité testée.
Point de décision 2
Estimez les risques résiduels cibles et leur acceptabilité. Si non acceptable, proposez un traitement complémentaire ou escalade. Restitution 15 à 18.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 18

ÉTAPE 6 / ACCEPTATION
Soumettre les risques à acceptation
Question : qui peut décider de conserver un risque et sous quelles conditions ?
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
18
Propriétaires
Associez chaque risque à un propriétaire métier et identifiez l’autorité habilitée à prendre la décision.
Décisions proposées
Documentez le niveau résiduel cible, la justification, les conditions et l’échéance de réexamen.
Risques non acceptables
Précisez les écarts, mesures complémentaires ou demandes d’arbitrage. Ne présumez pas d’une acceptation contraire aux obligations.
Validation
Vous êtes consultants : proposez les décisions, sans vous substituer aux propriétaires. Un risque cible reste estimé jusqu’à vérification. Restitution 19.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 19

TRANSVERSAL / COMMUNICATION & REVUE
Maintenir la maîtrise des risques
Ces activités sont à mener pendant tout le processus, pas seulement à la fin.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
19
Communication
Identifiez les destinataires, le contenu, les canaux et le moment de communication des risques.
Consultation
Précisez les acteurs à solliciter pour valider les critères, les cotations et les options de traitement ; documentez désaccords et décisions.
Surveillance
Définissez des KRI reliés aux risques, avec seuils, sources, fréquence, responsables et réaction en cas d’alerte.
Revue
Prévoyez les revues périodiques et les déclencheurs : incident, changement, nouvelle obligation, résultat de test. Restitution 20–21.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 20

MODALITÉS / RESTITUTION
Le travail à rendre
Un seul PowerPoint par groupe, avec les détails techniques en annexe si nécessaire.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
20
Groupe de quatre
Chaque membre participe et doit pouvoir défendre l’ensemble des résultats. Répartissez les responsabilités, mais validez les décisions en commun.
Livrable principal
Complétez les 22 slides de restitution (hors annexes). Dupliquez les tableaux si besoin ; conservez les identifiants R01 à R12.
Soutenance
20 minutes de présentation, suivies de 10 minutes de questions. Présentez une synthèse, les résultats essentiels et les décisions attendues.
Règles de preuve
Distinguez constats, hypothèses, estimations et décisions proposées. Citez les textes en vigueur ; joignez les calculs ou simulations. Aucun rapport Word.
EMSI


Aucune note substantielle détectée.

Objets : {"sp": 26, "pic": 0, "cxnSp": 0, "graphicFrame": 0, "grpSp": 0}

## Diapositive 21

BARÈME / 20 POINTS
Critères d’évaluation
La note valorise la démarche et la cohérence des décisions, pas seulement les tableaux remplis.
KAWKAB ASSURANCES  /  CAS FICTIF  •  DOSSIER DE MISSION
21
Critère
Pts
Attendu
Établissement du contexte
2
Périmètre, critères, réglementation et acceptabilité
Identification
3
Actifs, dépendances, scénarios et traçabilité
Analyse
4
Cotations, preuves, confiance et quantification
Évaluation
3
Comparaison, priorités et décision de poursuivre
Traitement et PRA cyber
4
Mesures, budget, reprise, risques résiduels cibles
Acceptation
1
Propriétaires, conditions, arbitrages
Communication, surveillance et revue
1
Consultation, KRI et déclencheurs de revue
Soutenance et maîtrise individuelle
2
Clarté, argumentation et maîtrise des quatre membres
Total : 20 points. La conformité est intégrée au contexte, à l’évaluation et au traitement.
EMSI

### Tableau 1

Critère | Pts | Attendu
Établissement du contexte | 2 | Périmètre, critères, réglementation et acceptabilité
Identification | 3 | Actifs, dépendances, scénarios et traçabilité
Analyse | 4 | Cotations, preuves, confiance et quantification
Évaluation | 3 | Comparaison, priorités et décision de poursuivre
Traitement et PRA cyber | 4 | Mesures, budget, reprise, risques résiduels cibles
Acceptation | 1 | Propriétaires, conditions, arbitrages
Communication, surveillance et revue | 1 | Consultation, KRI et déclencheurs de revue
Soutenance et maîtrise individuelle | 2 | Clarté, argumentation et maîtrise des quatre membres

Aucune note substantielle détectée.

Objets : {"sp": 12, "pic": 0, "cxnSp": 0, "graphicFrame": 1, "grpSp": 0}
