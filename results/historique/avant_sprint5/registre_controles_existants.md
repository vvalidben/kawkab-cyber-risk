# Registre des contrôles existants — Sprint 3

État décrit au 30 novembre 2026. Existence, opération, efficacité et couverture sont distinguées. Un diagnostic existant n’est pas une correction. Aucun coût du catalogue ne constitue une preuve de déploiement.

## C01 — EDR partiellement déployé

**Type / périmètre :** Prévention/détection ; Postes compagnie et serveurs.

**Sources / risques :** P01 ; R02, R03, R04.

**Opération attestée par le cas :** Inventaire 11/2026 : 88 % des postes et 65 % des serveurs couverts.

**Efficacité démontrée et limite de preuve :** Couverture déclarée établie ; ni fonctionnement de chaque agent ni arrêt d’une attaque mesurés.

**Couverture et limites :** Postes agents hors domaine non gérés par la compagnie ; protection locale de ces agents inconnue.

**Écarts / incertitude :** Vérifier santé des agents, périmètres exclus, règles et tests ; aucun taux de réduction repris du taux de couverture.

**Crédit de cotation :** Aucune baisse centrale V/I attribuée ; barrière présente mais efficacité contre chaque chaîne non démontrée.

## C02 — MFA sur le VPN salariés

**Type / périmètre :** Authentification ; VPN salariés uniquement.

**Sources / risques :** P02 ; R02, R03, R04, R12.

**Opération attestée par le cas :** Export IAM 11/2026 indique la MFA VPN.

**Efficacité démontrée et limite de preuve :** Existence de la barrière sur ce vecteur ; aucun test de contournement ou statistique fourni.

**Couverture et limites :** Ni portail, ni accès éditeur, ni console cloud couverts par extension implicite.

**Écarts / incertitude :** Confirmer les chemins d’entrée et comptes ; ne pas créditer contre une charge exécutée sur un poste déjà connecté.

**Crédit de cotation :** Pas de réduction générale du scénario ; la répartition des vecteurs et la couverture des comptes privilégiés sont inconnues.

## C03 — Mot de passe du portail

**Type / périmètre :** Authentification ; Connexion au portail intermédiaires.

**Sources / risques :** P02 ; R01.

**Opération attestée par le cas :** P02 décrit un accès par mot de passe seul ; I05 confirme au moins une compromission.

**Efficacité démontrée et limite de preuve :** Une authentification est exigée ; elle n’est pas équivalente à un portail ouvert. Résistance du secret non mesurée.

**Couverture et limites :** Pas de MFA établie ; 140 comptes partagés ; périmètres des autorisations et règles des secrets inconnus.

**Écarts / incertitude :** Confirmer politique des mots de passe, comptes, droits et journaux ; absence de mesure de résistance.

**Crédit de cotation :** V5→V4 proposé sur le seul obstacle d’authentification, confiance C ; la borne haute actuelle V5 conserve le cas sans bénéfice. Aucune baisse de I ou crédit d’autorisation non prouvée.

## C04 — Limite de validation individuelle jusqu’à 50 kMAD

**Type / périmètre :** Habilitation partielle ; Gestionnaire sinistres créant bénéficiaire et validant le règlement.

**Sources / risques :** P03 ; R05.

**Opération attestée par le cas :** Revue des droits 10/2026 : cumul possible et seuil 50 kMAD.

**Efficacité démontrée et limite de preuve :** Seuil de droit connu ; aucun second regard démontré sous le seuil.

**Couverture et limites :** Ni plafond universel des paiements ni absence de fraude au-delà de 50 kMAD démontrés.

**Écarts / incertitude :** Obtenir la matrice des droits, les circuits au-dessus du seuil, les rapprochements et contrôles RIB.

**Crédit de cotation :** Aucune baisse de V/I : la limite n’empêche pas le détournement d’un règlement et n’est pas appliquée comme plafond au paramètre net 15–80 kMAD.

## C05 — Correction de l’exposition GED constatée

**Type / périmètre :** Correctif ponctuel ; Un espace GED identifié dans P04.

**Sources / risques :** P04 ; R07.

**Opération attestée par le cas :** L’audit cloud indique une exposition corrigée.

**Efficacité démontrée et limite de preuve :** Le chemin d’exposition connu est fermé selon le cas ; pas de preuve de protection continue du parc cloud.

**Couverture et limites :** Revue trimestrielle prévue mais aucune exécution prouvée ; absence d’intégration des journaux cloud.

**Écarts / incertitude :** Rechercher preuve de correction, revue des droits et changements ; ne pas compter P04/I04 deux fois.

**Crédit de cotation :** V4→V3 estimé pour une exposition d’un espace comparable après fermeture du chemin connu ; confiance C et borne haute V4. Pas de crédit de CSPM ou de revue périodique non démontrée.

## C06 — Scan et prise en charge des correctifs par l’éditeur

**Type / périmètre :** Identification de vulnérabilités ; Scan interne et progiciel.

**Sources / risques :** P05 ; R02, R03, R04.

**Opération attestée par le cas :** Scan 11/2026 : 41 correctifs critiques hors délai, dont huit sur le progiciel ; intervention éditeur.

**Efficacité démontrée et limite de preuve :** Les retards sont identifiés ; cela ne prouve pas leur correction ou une réduction de l’exposition.

**Couverture et limites :** Compte éditeur partagé ; formulation « patchés par l’éditeur » non interprétée comme correction achevée.

**Écarts / incertitude :** État par correctif, exposition technique, fenêtres et preuve de retest à obtenir.

**Crédit de cotation :** Aucun crédit de correction. Le diagnostic est conservé comme activité existante, pas comme barrière ayant résolu la faille.

## C07 — Test d’intrusion API

**Type / périmètre :** Contrôle diagnostique ; API bancassurance.

**Sources / risques :** P06 ; R06.

**Opération attestée par le cas :** Test 06/2026 démontre une consultation interbanque non autorisée ; aucun retest.

**Efficacité démontrée et limite de preuve :** Capacité de repérer le défaut démontrée ; correction non démontrée.

**Couverture et limites :** Pas de résultat positif d’autorisation objet/partenaire après correction.

**Écarts / incertitude :** Obtenir correction et retest, périmètre des endpoints et logs.

**Crédit de cotation :** V/I actuels non réduits au motif qu’un test a été réalisé.

## C08 — Contrôle antifraude par échantillonnage

**Type / périmètre :** Contrôle métier ; Déclarations automobiles suspectes.

**Sources / risques :** P07 ; R10.

**Opération attestée par le cas :** Rapport antifraude 11/2026 et contrôle par échantillonnage décrits.

**Efficacité démontrée et limite de preuve :** Une activité de contrôle existe ; sensibilité, faux positifs et fraudes arrêtées non fournis.

**Couverture et limites :** 1 900 signalements en 2026 ne constituent pas 1 900 fraudes payées.

**Écarts / incertitude :** Obtenir taux d’échantillonnage, décisions finales, récupérations et tests sur images manipulées.

**Crédit de cotation :** Pas de réduction centrale chiffrée V/I faute d’efficacité démontrée ; ne pas présenter la mesure candidate à 600 kMAD comme déjà disponible.

## C09 — Relation contractuelle du centre d’appels

**Type / périmètre :** Cadre contractuel ; Prestataire à l’étranger et accès aux coordonnées des assurés.

**Sources / risques :** P08 ; R05, R08.

**Opération attestée par le cas :** Contrat 2026 cité ; absence de clause d’audit sécurité dans le constat.

**Efficacité démontrée et limite de preuve :** Existence d’un contrat ; aucune garantie complète de sécurité déduite de sa seule existence.

**Couverture et limites :** Droits de modification RIB connus ; clauses complètes, sous-traitants et contrôles non fournis.

**Écarts / incertitude :** Revoir les stipulations, habilitations, auditabilité, instructions et sous-traitance en chaîne.

**Crédit de cotation :** Aucune baisse V/I attribuée à des clauses non examinées.

## C10 — SOC 24/7 et qualification des alertes

**Type / périmètre :** Détection ; Périmètre supervisé existant, sans cloud ni portail.

**Sources / risques :** P09 ; R01, R02, R03, R04, R06, R07, R09, R11, R12.

**Opération attestée par le cas :** Rapport SOC 10/2026 : service 24/7, qualification moyenne 4 h.

**Efficacité démontrée et limite de preuve :** Service et métrique de qualification décrits ; ni temps de confinement ni taux de détection démontrés.

**Couverture et limites :** Journaux cloud et portail non intégrés ; autres sources exactes et règles à confirmer.

**Écarts / incertitude :** Mesurer couverture, délai complet, cas manqués et tests ; 4 h n’est ni un maximum ni un délai de rétablissement.

**Crédit de cotation :** Pas de réduction de durée ou fréquence sans preuve de la chaîne de détection/réponse ; les angles morts sont amplificateurs des scénarios concernés.

## C11 — Formalités CNDP suivies pour le siège

**Type / périmètre :** Conformité documentaire ; Traitements du siège selon l’entretien conformité.

**Sources / risques :** P10 ; R08, R07.

**Opération attestée par le cas :** Entretien 11/2026 : déclarations à jour pour le siège ; autorisation de transfert non retrouvée.

**Efficacité démontrée et limite de preuve :** Suivi partiel déclaré ; conformité de tous les canaux et flux non prouvée.

**Couverture et limites :** Absence de pièce retrouvée n’établit pas l’absence juridique d’autorisation ; pays inconnus.

**Écarts / incertitude :** Rapprocher formalités par traitement/transfert et rechercher les pièces ; aucune infraction certaine créée dans le registre.

**Crédit de cotation :** Pas de réduction cyber V/I ni d’escalade numérique automatique ; vérifier la légalité de la pratique dépendante.

## C12 — Réplication vers Rabat

**Type / périmètre :** Continuité technique ; Progiciel, réplication toutes les 30 minutes.

**Sources / risques :** P11 ; R02, R04, R12.

**Opération attestée par le cas :** Rapport exploitation mentionne réplication 30 min vers le site de secours.

**Efficacité démontrée et limite de preuve :** Réplication déclarée ; test P13 mesure une perte 1 h, pas un RPO garanti de 30 min.

**Couverture et limites :** Réplication de corruption possible ; ni copie indépendante ni séparation d’identité démontrées.

**Écarts / incertitude :** Vérifier rétention, isolement, dépendances et points sains.

**Crédit de cotation :** Pas de crédit de sauvegarde isolée ou de reprise saine. Le bénéfice technique possible est conservé en hypothèse de borne basse, pas en capacité cyber garantie.

## C13 — Sauvegarde GED et test hébergeur

**Type / périmètre :** Sauvegarde/reprise ; GED cloud, contrat non vérifié.

**Sources / risques :** P11, P13 ; R07, R11, R12.

**Opération attestée par le cas :** P11 déclare une sauvegarde hébergeur ; P13 dit un test avec rapport fourni dans le cas.

**Efficacité démontrée et limite de preuve :** Existence d’un test GED reconnue ; le rapport détaillé n’est pas joint à notre énoncé.

**Couverture et limites :** Pas de durée/RPO GED ou d’immutabilité démontrés ; mobile hors test.

**Écarts / incertitude :** Obtenir contrat, rapport, restauration saine, suppression de copies et couverture de l’application.

**Crédit de cotation :** Aucune durée de 12 h du progiciel transposée à la GED ; aucun retour mobile présumé testé.

## C14 — Bascule du progiciel testée

**Type / périmètre :** Reprise technique ; Test PRA de mars 2026.

**Sources / risques :** P13 ; R02, R04, R11, R12.

**Opération attestée par le cas :** Bascule en 12 h et perte mesurée 1 h.

**Efficacité démontrée et limite de preuve :** Résultat ponctuel sur le périmètre testé, pas capacité de reconstruction après compromission.

**Couverture et limites :** Confiance du SI de secours, IAM/DNS, copies saines, neutralisation de la cause et mobile non démontrés.

**Écarts / incertitude :** Distinguer panne ordinaire et cyber ; obtenir protocole et validation métier.

**Crédit de cotation :** Pas de baisse centrale I5 du cœur ou de la reprise compromise. Borne optimiste de travail distincte de l’objectif métier et de la capacité testée.

## C15 — Cellule et procédure de crise

**Type / périmètre :** Organisation de crise ; Cellule définie, exercice 2023.

**Sources / risques :** P15 ; R02, R07, R08, R09, R11, R12.

**Opération attestée par le cas :** Procédure de crise et dernier exercice cités.

**Efficacité démontrée et limite de preuve :** Organisation existe ; aptitude opérationnelle actuelle non éprouvée par les éléments fournis.

**Couverture et limites :** Information intermédiaires/autorités absente de la procédure décrite ; pas absence totale de gestion de crise.

**Écarts / incertitude :** Compléter les contacts, déclencheurs, communication et exercices cyber.

**Crédit de cotation :** Pas de gain automatique sur V/I ni sur la réputation à partir d’une cellule seulement définie.

## C16 — Passerelle API/WAF dans l’architecture

**Type / périmètre :** Composant de sécurité nominal ; Schéma fonctionnel source 04.

**Sources / risques :** Slide source 4 ; R06, R09.

**Opération attestée par le cas :** Composant nommé sur le dessin, sans configuration ni résultat de test fourni.

**Efficacité démontrée et limite de preuve :** Présence déclarée dans l’architecture ; efficacité spécifique non établie.

**Couverture et limites :** Ni contrôle d’autorisation interbanque ni protection DDoS démontrés.

**Écarts / incertitude :** Obtenir périmètre, règles, capacité, journaux et essais.

**Crédit de cotation :** Aucune réduction accordée pour l’autorisation objet ou le DDoS du seul fait du nom WAF.

## C17 — Directions métier et contrôle distinctes

**Type / périmètre :** Organisation ; Sinistres, distribution, DSI, RSSI, risques, conformité, antifraude.

**Sources / risques :** Slide source 3 ; R03, R05, R08, R10.

**Opération attestée par le cas :** Organisation indiquée dans la source 03.

**Efficacité démontrée et limite de preuve :** Fonctions séparées nominalement ; séparation effective des tâches non déduite.

**Couverture et limites :** P03 montre un cumul de droits sur un règlement ; pas de matrice des délégations complète.

**Écarts / incertitude :** Vérifier les pouvoirs dans le SI et les contrôles indépendants.

**Crédit de cotation :** Aucun crédit de double validation ou de PAM issu du catalogue.

## Éléments non crédités comme contrôles

- P14 : besoin métier, pas capacité de reprise.
- I01 : portail non atteint dans cet incident, pas preuve de cloisonnement général.
- Immutabilité, PAM, MFA portail, extension SOC, double validation et autres mesures candidates : non présentées comme mises en œuvre.
- Les plans cibles et tests futurs ne réduisent pas les scores actuels.
