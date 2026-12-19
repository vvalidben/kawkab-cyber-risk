# Registre résiduel cible et point de décision 2 — Sprint 5

**DP2 : NON, acceptabilité globale non démontrée.** Cibles de conception, après portefeuille PA mis en œuvre et testé ; aucune baisse effective de l’actuel. Horizon normalisé :12 mois après configuration vérifiée à fin M12, date à fixer selon T0. Confiance C partout ; aucune acceptation signée.

| Risque | Actuel V/I/S, décision | Cible V/I/S, décision | Haut cible | Lots retenus | Confiance | Acceptation |
|---|---|---|---|---|---|---|
| R01 | V5/I3/S15 — Élevé | V3/I3/S9 — Modéré | Critique | M02 | C | Non établie |
| R02 | V3/I5/S15 — Critique | V2/I5/S10 — Critique | Critique | M02, M04, M09 | C | Non établie |
| R03 | V3/I4/S12 — Élevé | V2/I4/S8 — Élevé | Critique | M02, M04, M12 | C | Non établie |
| R04 | V3/I5/S15 — Critique | V2/I5/S10 — Critique | Critique | M04, M09 | C | Non établie |
| R05 | V5/I3/S15 — Élevé | V5/I3/S15 — Élevé | Élevé | M03, M02, M12 | C | Non établie |
| R06 | V4/I4/S16 — Critique | V2/I4/S8 — Élevé | Critique | M05 | C | Non établie |
| R07 | V4/I4/S16 — Critique | V2/I4/S8 — Élevé | Critique | M07, M02, M12 | C | Non établie |
| R08 | V3/I4/S12 — Élevé | V3/I4/S12 — Élevé | Critique | M12 | C | Non établie |
| R09 | V4/I3/S12 — Élevé | V4/I3/S12 — Élevé | Critique | Aucun lot spécifique | C | Non établie |
| R10 | V4/I3/S12 — Élevé | V4/I3/S12 — Élevé | Élevé | Aucun lot spécifique | C | Non établie |
| R11 | V3/I4/S12 — Élevé | V3/I4/S12 — Élevé | Critique | M09, M12 | C | Non établie |
| R12 | V3/I5/S15 — Critique | V2/I5/S10 — Critique | Critique | M02, M07, M09 | C | Non établie |

Au central : troisCritiques R02/R04/R12, huit Élevés, unModéré R01. I4 impose Élevé et I5Critique même avec faible V. Les dix bornes hautesCritiques et deux Élevées commandent encore le circuit. R01 centralModéré reste non acceptable ordinairement tant que sa borne hauteCritique et sa confiance C persistent.

**Gravités conservées pour les six dimensions de tous les risques.** Aucune limite robuste de volume divulgué, de corruption ou de reprise métier totale n’est établie ; on ne transforme pas un contrôle préventif en réduction de conséquence d’un épisode réussi. Les baisses de V sont hypothèses spécifiques au chemin, pas gains mesurés ou pourcentages uniformes.

## Justifications et preuves de chaque cible

### R01 — Consultation illicite par un compte intermédiaire compromis

**V cible :** 3 ; cas de travail bas/central/haut 5 %/30 %/75 %. MFA portail, fin du partage et PAM réduiraient les accès usurpés. Vol de session et postes agents non gérés persistent ; M11/M01 non financés.
**Impacts :** Opérationnel=1, Financier=3, Confidentialité/vie privée=3, Intégrité/fraude=1, Juridique=3, Réputation=3. Maximum 3 ; aucune dimension abaissée.
**Calcul et décision :** V3 × I3 = 9, brut Modéré, décision Modéré après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** Collecter essais de contournement, couverture et incidents/volumes ; la plage reste hypothèse TR01, pas effet mesuré.
**Prérequis de réception :** T-M02 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R02 — Rançongiciel sur le cœur métier à Casablanca

**V cible :** 2 ; cas de travail bas/central/haut 4 %/15 %/40 %. Réduction des entrées par privilèges/patchs et des échecs de copie ; M09 ne supprime pas l’infection. EDR/SOC étendus et exercice M10 absents.
**Impacts :** Opérationnel=5, Financier=5, Confidentialité/vie privée=1, Intégrité/fraude=3, Juridique=3, Réputation=3. Maximum 5 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** T-M02/T-M04/T-M09 ; aucune baisse I5 car retour métier propre total dans tolérances non démontré, ni mode dégradé financé.
**Prérequis de réception :** T-M02, T-M04, T-M09 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R03 — Altération de garanties via un accès privilégié éditeur

**V cible :** 2 ; cas de travail bas/central/haut 4 %/15 %/60 %. Accès éditeur nominatifs, temporaires, contrôlés et trace des changements ; clauses seules ne valent pas contrôle technique.
**Impacts :** Opérationnel=2, Financier=3, Confidentialité/vie privée=2, Intégrité/fraude=4, Juridique=3, Réputation=3. Maximum 4 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** T-M02/T-M04, autorisations d’écriture réelles et tests d’abus ; lot altérable toujours potentiellement2 000, I4 conservé.
**Prérequis de réception :** T-M02, T-M04, T-M12 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R04 — Panne du cœur par exploitation d’un correctif critique en retard

**V cible :** 2 ; cas de travail bas/central/haut 4 %/15 %/40 %. Fermeture des retards et gestion durable réduiraient le succès d’exploitation ; ni tous les nouveaux défauts ni la récidive ne sont éliminés.
**Impacts :** Opérationnel=5, Financier=4, Confidentialité/vie privée=1, Intégrité/fraude=2, Juridique=3, Réputation=3. Maximum 5 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** Rescans et non-régression sur production/secours, preuves de restauration ; I5 conservé faute de délai métier vérifié.
**Prérequis de réception :** T-M04, T-M09 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R05 — Détournement d’un paiement par changement frauduleux de RIB

**V cible :** 5 ; cas de travail bas/central/haut 60 %/99,9918 %/99,9999 %. Double validation et vérification du bénéficiaire réduiraient le taux de succès, mais la probabilité d’au moins un cas peut rester>=80 % ; aucun crédit numérique de V sans calibration.
**Impacts :** Opérationnel=1, Financier=1, Confidentialité/vie privée=2, Intégrité/fraude=3, Juridique=3, Réputation=2. Maximum 3 ; aucune dimension abaissée.
**Calcul et décision :** V5 × I3 = 15, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Élevé interdisent l’acceptation ordinaire ici.
**Preuves :** T-M03 tous canaux, rapprochement des 14 cas, overrides et dépendance des validateurs ; taux futur à établir avant franchissement d’un seuil V.
**Prérequis de réception :** T-M03, T-M02, T-M12 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R06 — Lecture inter-banques via l’autorisation défaillante des API

**V cible :** 2 ; cas de travail bas/central/haut 2 %/12 %/55 %. Autorisation objet serveur correctement appliquée et retestée bloquerait le chemin démontré ; vulnérabilités futures et autres identités restent possibles.
**Impacts :** Opérationnel=1, Financier=3, Confidentialité/vie privée=4, Intégrité/fraude=1, Juridique=3, Réputation=3. Maximum 4 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** T-M05 complet3 banques/rôles, nouveau test après chaque version ; aucune hypothèse de plafond de personnes, I4 conservé.
**Prérequis de réception :** T-M05 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R07 — Nouvelle exposition publique d’un espace GED cloud

**V cible :** 2 ; cas de travail bas/central/haut 3 %/15 %/70 %. Blocage préventif des accès publics, revues effectives et moindre privilège cloud réduiraient la récurrence ; un outil seulement installé ne suffit pas.
**Impacts :** Opérationnel=1, Financier=3, Confidentialité/vie privée=4, Intégrité/fraude=1, Juridique=3, Réputation=3. Maximum 4 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** T-M07/T-M02, couverture de tous espaces et preuve de traitement des dérives ; volume/sensibilité exposable non limité, I4 central/I5 haut conservés.
**Prérequis de réception :** T-M07, T-M02, T-M12 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R08 — Réutilisation indue de données par le centre d’appels étranger

**V cible :** 3 ; cas de travail bas/central/haut 10 %/35 %/75 %. M12 établit pièces et remédiations ; M03 réduit le détournement RIB, pas la réutilisation de données. Pas de DLP ou supervision des copies démontrée.
**Impacts :** Opérationnel=2, Financier=3, Confidentialité/vie privée=4, Intégrité/fraude=1, Juridique=3, Réputation=3. Maximum 4 ; aucune dimension abaissée.
**Calcul et décision :** V3 × I4 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** Pas de baisse V/I. Pièces pays/flux/contrats et base juridique impératives ; audit seul ne prouve pas moindre fuite.
**Prérequis de réception :** T-M12 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R09 — Saturation malveillante du service mobile

**V cible :** 4 ; cas de travail bas/central/haut 20 %/60 %/90 %. M08 non financé ; ni PAM, correctif ni CSPM ne prouve capacité anti-saturation de bout en bout.
**Impacts :** Opérationnel=3, Financier=2, Confidentialité/vie privée=1, Intégrité/fraude=1, Juridique=2, Réputation=2. Maximum 3 ; aucune dimension abaissée.
**Calcul et décision :** V4 × I3 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** V/I inchangés. Proposer financement M08 ou alternative d’évitement limitée après validation de la capacité métier ; aucun mode dégradé efficace inventé.
**Prérequis de réception :** Pas de test de mesure financée propre àce risque ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R10 — Indemnisation d’un faux sinistre à partir d’images manipulées

**V cible :** 4 ; cas de travail bas/central/haut 5 %/60 %/90 %. M06 non retenu ; le second valideur RIB M03 peut être trompé par un faux sinistre au bon bénéficiaire.
**Impacts :** Opérationnel=1, Financier=1, Confidentialité/vie privée=1, Intégrité/fraude=3, Juridique=2, Réputation=2. Maximum 3 ; aucune dimension abaissée.
**Calcul et décision :** V4 × I3 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Élevé interdisent l’acceptation ordinaire ici.
**Preuves :** V/I inchangés. Qualifier faux dossiers payés, corpus et performance des sondages avant arbitrage M06.
**Prérequis de réception :** Pas de test de mesure financée propre àce risque ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R11 — Panne du fournisseur cloud ou d’une dépendance d’accès

**V cible :** 3 ; cas de travail bas/central/haut 10 %/30 %/65 %. Sauvegarde et clauses aident la reprise, mais aucune redondance indépendante GED/mobile ni tolérance de canal testée n’est achetée.
**Impacts :** Opérationnel=4, Financier=3, Confidentialité/vie privée=1, Intégrité/fraude=2, Juridique=2, Réputation=3. Maximum 4 ; aucune dimension abaissée.
**Calcul et décision :** V3 × I4 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** V/I inchangés ; obtenir SLA/rapport GED, dépendancesDNS et test mobile. M09 n’est pas un site alternatif mobile.
**Prérequis de réception :** T-M09, T-M12 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

### R12 — Compromission des copies et de l’identité de reprise

**V cible :** 2 ; cas de travail bas/central/haut 2 %/10 %/35 %. Copies immuables administrées séparément, PAM et garde-fous réduiraient la probabilité de l’événement conjoint compromission+besoin de restauration sans copie fiable.
**Impacts :** Opérationnel=5, Financier=5, Confidentialité/vie privée=2, Intégrité/fraude=4, Juridique=3, Réputation=4. Maximum 5 ; aucune dimension abaissée.
**Calcul et décision :** V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.
**Preuves :** T-M02/T-M09, suppression adverse et restauration intègre ; I5 conservé si l’échec survient, IAM/DNS et retour métier complet restent des dépendances.
**Prérequis de réception :** T-M02, T-M07, T-M09 ; G00/G02/G03/GCIBLE.
**Si échec :** Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.

## R05 : pourquoi conserver V5 malgré M03

Le modèle de fréquence du Sprint 4 donne une occurrence annuelle très élevée. Sous son seul modèle Gamma-Poisson et un amincissement constant hypothétique des succès, passer sous80 % requiert un taux de cas résiduels inférieur à [(0,2)^(-1/16)−1]/0,8, soit environ13 % du taux initial : plus de 86 % de succès empêchés. Ce seuil n’est pas une efficacité démontrée de la double validation. Les essais de workflow ne prouvent pas une telle réduction annuelle tous canaux ; V5 reste donc inchangé. Aucune ALE résiduelle ni ROI n’est fabriqué.

## Besoins supplémentaires et escalades

- R02/R04/R12 : limiter la gravité par reprise métier complète vérifiée ; M10 et besoins d’architecture/capacité à chiffrer, pas garantie de réduction deI5
- R01 : télémétrie et protection des intermédiaires M01/M11, vol de session et bornes à qualifier
- R07/R08 : prouver périmètre cloud, flux licites et contrôles sur copies/tiers ; formalités obligatoires indépendantes des scores
- R09 : protection DDoS M08 ou évitement ciblé sous capacité de secours prouvée
- R10 : qualifier pertes et arbitrer M06 ou contrôles métier chiffrés
- R11 : dépendances/redondance et délaisGED/mobile à établir, au-delà d’un seul test de copie

- Conseil : exposition critique actuelle/cible de borne haute, financement manquant, nécessité d’évitement et limitations temporaires licites
- DG : maintien temporaire des bandes Élevées, moyens de preuve et capacités internes, jalons et expirations
- Conformité : pièces et licéité des flux avant toute décision sur la pratique ; tout écart obligatoire confirmé doit être régularisé
- Risques : requalifier à fin M12 ; si une borne ne peut être défendue, laisser indéterminé et suspendre acceptation plutôt que forcer un score

R01 n’aurait un circuitModéré DG<=180 jours/revue<=90 jours que si bornes réduites àModéré, qualité A/B et licéité confirmées. Ce n’est pas le résultat du présent dossier. Les bandes Élevées/Critiques ne deviennent pas des rétentions permanentes faute de budget ; l’autorité doit décider d’un financement supplémentaire, d’une limitation/évitement ou d’un maintien temporaire licite avec échéance. Les tests, incidents, retards, changements de flux ou devis déclenchent une recotation.
