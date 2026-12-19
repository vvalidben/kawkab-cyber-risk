# Contrôles existants — actualisation Sprint 5

Aucune mesure catalogue n’est déployée. C03/C05 existent ; leurs crédits numériques antérieurs sont retirés. Source et portée des observations restent inchangées.

## C01 — EDR partiellement déployé

**Périmètre :** Postes compagnie et serveurs. Sources : P01 ; slides 5.
**Opération :** Inventaire 11/2026 : 88 % des postes et 65 % des serveurs couverts.
**Efficacité démontrée :** Couverture déclarée établie ; ni fonctionnement de chaque agent ni arrêt d’une attaque mesurés.
**Limites :** Postes agents hors domaine non gérés par la compagnie ; protection locale de ces agents inconnue.
**Incertitude :** Vérifier santé des agents, périmètres exclus, règles et tests ; aucun taux de réduction repris du taux de couverture.
**Crédit :** Aucune baisse centrale V/I attribuée ; barrière présente mais efficacité contre chaque chaîne non démontrée.

## C02 — MFA sur le VPN salariés

**Périmètre :** VPN salariés uniquement. Sources : P02 ; slides 5.
**Opération :** Export IAM 11/2026 indique la MFA VPN.
**Efficacité démontrée :** Existence de la barrière sur ce vecteur ; aucun test de contournement ou statistique fourni.
**Limites :** Ni portail, ni accès éditeur, ni console cloud couverts par extension implicite.
**Incertitude :** Confirmer les chemins d’entrée et comptes ; ne pas créditer contre une charge exécutée sur un poste déjà connecté.
**Crédit :** Pas de réduction générale du scénario ; la répartition des vecteurs et la couverture des comptes privilégiés sont inconnues.

## C03 — Mot de passe du portail

**Périmètre :** Connexion au portail intermédiaires. Sources : P02 ; slides 5.
**Opération :** P02 décrit un accès par mot de passe seul ; I05 confirme au moins une compromission.
**Efficacité démontrée :** Une authentification est exigée ; elle n’est pas équivalente à un portail ouvert. Résistance du secret non mesurée.
**Limites :** Pas de MFA établie ; 140 comptes partagés ; périmètres des autorisations et règles des secrets inconnus.
**Incertitude :** Confirmer politique des mots de passe, comptes, droits et journaux ; absence de mesure de résistance.
**Crédit :** Sprint 5 : aucun crédit numérique actuel. Présence/correction locale reconnue ; ampleur d’effet annuel non démontrée. Voir IR01/IR02.

## C04 — Limite de validation individuelle jusqu’à 50 kMAD

**Périmètre :** Gestionnaire sinistres créant bénéficiaire et validant le règlement. Sources : P03 ; slides 5.
**Opération :** Revue des droits 10/2026 : cumul possible et seuil 50 kMAD.
**Efficacité démontrée :** Seuil de droit connu ; aucun second regard démontré sous le seuil.
**Limites :** Ni plafond universel des paiements ni absence de fraude au-delà de 50 kMAD démontrés.
**Incertitude :** Obtenir la matrice des droits, les circuits au-dessus du seuil, les rapprochements et contrôles RIB.
**Crédit :** Aucune baisse de V/I : la limite n’empêche pas le détournement d’un règlement et n’est pas appliquée comme plafond au paramètre net 15–80 kMAD.

## C05 — Correction de l’exposition GED constatée

**Périmètre :** Un espace GED identifié dans P04. Sources : P04 ; slides 5.
**Opération :** L’audit cloud indique une exposition corrigée.
**Efficacité démontrée :** Le chemin d’exposition connu est fermé selon le cas ; pas de preuve de protection continue du parc cloud.
**Limites :** Revue trimestrielle prévue mais aucune exécution prouvée ; absence d’intégration des journaux cloud.
**Incertitude :** Rechercher preuve de correction, revue des droits et changements ; ne pas compter P04/I04 deux fois.
**Crédit :** Sprint 5 : aucun crédit numérique actuel. Présence/correction locale reconnue ; ampleur d’effet annuel non démontrée. Voir IR01/IR02.

## C06 — Scan et prise en charge des correctifs par l’éditeur

**Périmètre :** Scan interne et progiciel. Sources : P05 ; slides 5.
**Opération :** Scan 11/2026 : 41 correctifs critiques hors délai, dont huit sur le progiciel ; intervention éditeur.
**Efficacité démontrée :** Les retards sont identifiés ; cela ne prouve pas leur correction ou une réduction de l’exposition.
**Limites :** Compte éditeur partagé ; formulation « patchés par l’éditeur » non interprétée comme correction achevée.
**Incertitude :** État par correctif, exposition technique, fenêtres et preuve de retest à obtenir.
**Crédit :** Aucun crédit de correction. Le diagnostic est conservé comme activité existante, pas comme barrière ayant résolu la faille.

## C07 — Test d’intrusion API

**Périmètre :** API bancassurance. Sources : P06 ; slides 6.
**Opération :** Test 06/2026 démontre une consultation interbanque non autorisée ; aucun retest.
**Efficacité démontrée :** Capacité de repérer le défaut démontrée ; correction non démontrée.
**Limites :** Pas de résultat positif d’autorisation objet/partenaire après correction.
**Incertitude :** Obtenir correction et retest, périmètre des endpoints et logs.
**Crédit :** V/I actuels non réduits au motif qu’un test a été réalisé.

## C08 — Contrôle antifraude par échantillonnage

**Périmètre :** Déclarations automobiles suspectes. Sources : P07 ; slides 6.
**Opération :** Rapport antifraude 11/2026 et contrôle par échantillonnage décrits.
**Efficacité démontrée :** Une activité de contrôle existe ; sensibilité, faux positifs et fraudes arrêtées non fournis.
**Limites :** 1 900 signalements en 2026 ne constituent pas 1 900 fraudes payées.
**Incertitude :** Obtenir taux d’échantillonnage, décisions finales, récupérations et tests sur images manipulées.
**Crédit :** Pas de réduction centrale chiffrée V/I faute d’efficacité démontrée ; ne pas présenter la mesure candidate à 600 kMAD comme déjà disponible.

## C09 — Relation contractuelle du centre d’appels

**Périmètre :** Prestataire à l’étranger et accès aux coordonnées des assurés. Sources : P08 ; slides 6.
**Opération :** Contrat 2026 cité ; absence de clause d’audit sécurité dans le constat.
**Efficacité démontrée :** Existence d’un contrat ; aucune garantie complète de sécurité déduite de sa seule existence.
**Limites :** Droits de modification RIB connus ; clauses complètes, sous-traitants et contrôles non fournis.
**Incertitude :** Revoir les stipulations, habilitations, auditabilité, instructions et sous-traitance en chaîne.
**Crédit :** Aucune baisse V/I attribuée à des clauses non examinées.

## C10 — SOC 24/7 et qualification des alertes

**Périmètre :** Périmètre supervisé existant, sans cloud ni portail. Sources : P09 ; slides 6.
**Opération :** Rapport SOC 10/2026 : service 24/7, qualification moyenne 4 h.
**Efficacité démontrée :** Service et métrique de qualification décrits ; ni temps de confinement ni taux de détection démontrés.
**Limites :** Journaux cloud et portail non intégrés ; autres sources exactes et règles à confirmer.
**Incertitude :** Mesurer couverture, délai complet, cas manqués et tests ; 4 h n’est ni un maximum ni un délai de rétablissement.
**Crédit :** Pas de réduction de durée ou fréquence sans preuve de la chaîne de détection/réponse ; les angles morts sont amplificateurs des scénarios concernés.

## C11 — Formalités CNDP suivies pour le siège

**Périmètre :** Traitements du siège selon l’entretien conformité. Sources : P10 ; slides 6.
**Opération :** Entretien 11/2026 : déclarations à jour pour le siège ; autorisation de transfert non retrouvée.
**Efficacité démontrée :** Suivi partiel déclaré ; conformité de tous les canaux et flux non prouvée.
**Limites :** Absence de pièce retrouvée n’établit pas l’absence juridique d’autorisation ; pays inconnus.
**Incertitude :** Rapprocher formalités par traitement/transfert et rechercher les pièces ; aucune infraction certaine créée dans le registre.
**Crédit :** Pas de réduction cyber V/I ni d’escalade numérique automatique ; vérifier la légalité de la pratique dépendante.

## C12 — Réplication vers Rabat

**Périmètre :** Progiciel, réplication toutes les 30 minutes. Sources : P11 ; slides 7.
**Opération :** Rapport exploitation mentionne réplication 30 min vers le site de secours.
**Efficacité démontrée :** Réplication déclarée ; test P13 mesure une perte 1 h, pas un RPO garanti de 30 min.
**Limites :** Réplication de corruption possible ; ni copie indépendante ni séparation d’identité démontrées.
**Incertitude :** Vérifier rétention, isolement, dépendances et points sains.
**Crédit :** Pas de crédit de sauvegarde isolée ou de reprise saine. Le bénéfice technique possible est conservé en hypothèse de borne basse, pas en capacité cyber garantie.

## C13 — Sauvegarde GED et test hébergeur

**Périmètre :** GED cloud, contrat non vérifié. Sources : P11, P13 ; slides 7.
**Opération :** P11 déclare une sauvegarde hébergeur ; P13 dit un test avec rapport fourni dans le cas.
**Efficacité démontrée :** Existence d’un test GED reconnue ; le rapport détaillé n’est pas joint à notre énoncé.
**Limites :** Pas de durée/RPO GED ou d’immutabilité démontrés ; mobile hors test.
**Incertitude :** Obtenir contrat, rapport, restauration saine, suppression de copies et couverture de l’application.
**Crédit :** Aucune durée de 12 h du progiciel transposée à la GED ; aucun retour mobile présumé testé.

## C14 — Bascule du progiciel testée

**Périmètre :** Test PRA de mars 2026. Sources : P13 ; slides 7.
**Opération :** Bascule en 12 h et perte mesurée 1 h.
**Efficacité démontrée :** Résultat ponctuel sur le périmètre testé, pas capacité de reconstruction après compromission.
**Limites :** Confiance du SI de secours, IAM/DNS, copies saines, neutralisation de la cause et mobile non démontrés.
**Incertitude :** Distinguer panne ordinaire et cyber ; obtenir protocole et validation métier.
**Crédit :** Pas de baisse centrale I5 du cœur ou de la reprise compromise. Borne optimiste de travail distincte de l’objectif métier et de la capacité testée.

## C15 — Cellule et procédure de crise

**Périmètre :** Cellule définie, exercice 2023. Sources : P15 ; slides 7.
**Opération :** Procédure de crise et dernier exercice cités.
**Efficacité démontrée :** Organisation existe ; aptitude opérationnelle actuelle non éprouvée par les éléments fournis.
**Limites :** Information intermédiaires/autorités absente de la procédure décrite ; pas absence totale de gestion de crise.
**Incertitude :** Compléter les contacts, déclencheurs, communication et exercices cyber.
**Crédit :** Pas de gain automatique sur V/I ni sur la réputation à partir d’une cellule seulement définie.

## C16 — Passerelle API/WAF dans l’architecture

**Périmètre :** Schéma fonctionnel source 04. Sources :  ; slides 4.
**Opération :** Composant nommé sur le dessin, sans configuration ni résultat de test fourni.
**Efficacité démontrée :** Présence déclarée dans l’architecture ; efficacité spécifique non établie.
**Limites :** Ni contrôle d’autorisation interbanque ni protection DDoS démontrés.
**Incertitude :** Obtenir périmètre, règles, capacité, journaux et essais.
**Crédit :** Aucune réduction accordée pour l’autorisation objet ou le DDoS du seul fait du nom WAF.

## C17 — Directions métier et contrôle distinctes

**Périmètre :** Sinistres, distribution, DSI, RSSI, risques, conformité, antifraude. Sources :  ; slides 3.
**Opération :** Organisation indiquée dans la source 03.
**Efficacité démontrée :** Fonctions séparées nominalement ; séparation effective des tâches non déduite.
**Limites :** P03 montre un cumul de droits sur un règlement ; pas de matrice des délégations complète.
**Incertitude :** Vérifier les pouvoirs dans le SI et les contrôles indépendants.
**Crédit :** Aucun crédit de double validation ou de PAM issu du catalogue.

