# Registres des observations et des incidents

Faits issus d’un cas fictif. Les rubriques « étaye », « ne démontre pas » et « questions » sont des annotations documentaires de l’analyste ; aucune cotation. Dates non fournies laissées inconnues.

## Éléments d’audit P01–P15

### P01 — source, diapositive 05

**Source :** Inventaire EDR. **Date :** 11/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 88 % des postes compagnie et 65 % des serveurs couverts ; postes des agents généraux (hors domaine) non gérés par la compagnie.

**Ce que cela étaye :** Couverture EDR déclarée par catégorie et absence de gestion des postes agents hors domaine.

**Ce que cela ne démontre pas :** La couverture déclarée ne démontre ni bon fonctionnement ni efficacité. L’absence de gestion par la compagnie n’établit pas l’absence de protection déployée par les agents eux-mêmes.

**Questions ouvertes :**

- Quel inventaire de référence ? Quels serveurs non couverts ? Les agents EDR remontent-ils et sont-ils supervisés ?

### P02 — source, diapositive 05

**Source :** Export IAM. **Date :** 11/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** MFA sur le VPN salariés ; portail intermédiaires par mot de passe seul ; 140 comptes partagés chez les agents généraux.

**Ce que cela étaye :** MFA sur le VPN salariés, authentification simple du portail et 140 comptes partagés chez les agents.

**Ce que cela ne démontre pas :** MFA VPN salariés uniquement ; aucune MFA généralisée établie.

**Questions ouvertes :**

- Combien de comptes nominatifs ? Quels droits et journaux pour les comptes partagés ? Quelle MFA sur les accès administrateurs ?

### P03 — source, diapositive 05

**Source :** Revue des droits. **Date :** 10/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Un gestionnaire sinistres peut créer un bénéficiaire et valider un règlement jusqu’à 50 kMAD seul.

**Ce que cela étaye :** Cumul possible création de bénéficiaire et validation individuelle jusqu’à 50 kMAD.

**Ce que cela ne démontre pas :** Possibilité de cumul de fonctions ; ne démontre pas un détournement par ce gestionnaire.

**Questions ouvertes :**

- Quels contrôles compensatoires, contrôles RIB et rapprochements ? Qui dispose du droit et comment sont traités les montants supérieurs ?

### P04 — source, diapositive 05

**Source :** Audit cloud. **Date :** 09/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 1 espace GED exposé publiquement par erreur, corrigé ; revue trimestrielle prévue depuis 01/2026, aucune exécution prouvée.

**Ce que cela étaye :** Une exposition GED corrigée ; revue trimestrielle prévue sans preuve d’exécution.

**Ce que cela ne démontre pas :** Exposition corrigée ; aucune exécution prouvée de la revue ; pas de vol établi.

**Questions ouvertes :**

- Quels objets et destinataires concernés ? Quels logs d’accès ? Quel lien temporel avec I04 ? Quelles revues réellement effectuées ?

### P05 — source, diapositive 05

**Source :** Scan interne. **Date :** 11/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 41 correctifs critiques hors délai ; 8 sur le progiciel, patchés par l’éditeur qui s’y connecte via un compte partagé.

**Ce que cela étaye :** 41 correctifs critiques hors délai dont huit sur le progiciel ; accès éditeur via compte partagé.

**Ce que cela ne démontre pas :** Ne pas interpréter « patchés par l’éditeur » comme preuve de correction des huit retards.

**Questions ouvertes :**

- Quelle date de scan et quel état par correctif ? « Patchés par l’éditeur » signifie-t-il responsabilité ou correction achevée ? Quels privilèges et traces ?

### P06 — source, diapositive 06

**Source :** Test d’intrusion. **Date :** 06/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** API bancassurance : une banque partenaire peut consulter les contrats d’une autre banque ; aucun retest.

**Ce que cela étaye :** Défaut de séparation des consultations de contrats entre banques au test ; pas de retest.

**Ce que cela ne démontre pas :** Défaut d’autorisation interbanque constaté au test ; exploitation réelle non établie.

**Questions ouvertes :**

- Quels endpoints, identifiants et droits ? Correction livrée ? Retest indépendant ? Logs d’exploitation et contrat d’API ?

### P07 — source, diapositive 06

**Source :** Rapport antifraude. **Date :** 11/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 1 900 déclarations auto suspectes en 2026 contre 1 350 en 2025 (photos réutilisées ou générées par IA) ; contrôle par échantillonnage.

**Ce que cela étaye :** Volume de déclarations auto suspectes et contrôle par échantillonnage.

**Ce que cela ne démontre pas :** Déclarations suspectes, et non fraudes prouvées ; échantillonnage d’efficacité inconnue.

**Questions ouvertes :**

- Périodes comparables ? Nombre total de déclarations ? Faux positifs et fraudes confirmées ? Taux et critères d’échantillonnage ?

### P08 — source, diapositive 06

**Source :** Contrat centre d’appels. **Date :** 2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Prestataire à l’étranger pouvant modifier les coordonnées bancaires des assurés ; pas de clause d’audit sécurité.

**Ce que cela étaye :** Prestataire à l’étranger habilité à modifier les RIB ; absence de clause d’audit sécurité dans le constat.

**Ce que cela ne démontre pas :** Habilitation et lacune contractuelle établies ; clauses non fournies intégralement.

**Questions ouvertes :**

- Pays et sous-traitants ? Justification des habilitations ? Double contrôle et preuve de consentement ? Contrat complet et clauses de sécurité ?

### P09 — source, diapositive 06

**Source :** Rapport SOC. **Date :** 10/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Supervision 24/7 ; journaux cloud et portail intermédiaires non intégrés ; délai moyen de qualification : 4 h.

**Ce que cela étaye :** SOC 24/7, deux périmètres de logs non intégrés, qualification moyenne à 4 h.

**Ce que cela ne démontre pas :** SOC 24/7 existant ; couverture partielle ; moyenne de qualification, pas délai maximal.

**Questions ouvertes :**

- Période et échantillon de la moyenne ? Distribution des délais ? Couverture IAM, banques et éditeur ? Règles et tests de détection ?

### P10 — source, diapositive 06

**Source :** Entretien conformité. **Date :** 11/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Transfert vers le centre d’appels à l’étranger : autorisation CNDP non retrouvée ; déclarations CNDP à jour pour le siège seulement.

**Ce que cela étaye :** Pièce d’autorisation du transfert non retrouvée et déclarations à jour pour le siège seulement.

**Ce que cela ne démontre pas :** Autorisation non retrouvée, et non absence juridiquement démontrée ; pays non précisé.

**Questions ouvertes :**

- Quel pays, quelles données et quelles formalités ? Pièces archivées ailleurs ? Autorisations et sous-traitants de la GED/application ?

### P11 — source, diapositive 07

**Source :** Rapport exploitation. **Date :** Non indiquée. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Progiciel répliqué toutes les 30 min vers Rabat ; GED cloud sauvegardée par l’hébergeur (contrat non vérifié).

**Ce que cela étaye :** Réplication du progiciel vers Rabat toutes les 30 min ; sauvegarde GED déclarée par l’hébergeur.

**Ce que cela ne démontre pas :** Réplication différente d’une sauvegarde ; contrat de sauvegarde GED non vérifié.

**Questions ouvertes :**

- Quels périmètres, rétentions et comptes ? Contrat GED ? Copies isolées, restauration et dépendances réseau/identité ?

### P12 — source, diapositive 07

**Source :** Audit sauvegardes. **Date :** Non indiquée. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Sauvegardes gérées via l’annuaire ; copies cloud supprimables par les admins cloud ; immutabilité non démontrée.

**Ce que cela étaye :** Gestion des sauvegardes liée à l’annuaire et copies cloud supprimables par les administrateurs.

**Ce que cela ne démontre pas :** Immutabilité non démontrée ; ne pas affirmer que toutes les copies ont été supprimées.

**Questions ouvertes :**

- Quelles copies sont isolées ? Rétention verrouillée ? Comptes de secours ? Séparation des rôles et tests de suppression ?

### P13 — source, diapositive 07

**Source :** PV test PRA. **Date :** 03/2026. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Bascule du progiciel en 12 h ; perte mesurée : 1 h. GED cloud testée par l’hébergeur (rapport fourni) ; appli mobile hors test.

**Ce que cela étaye :** Bascule du progiciel en 12 h avec perte mesurée 1 h au test de mars ; GED testée, mobile exclu.

**Ce que cela ne démontre pas :** Test de bascule, sans preuve de reprise sûre après compromission ; mobile hors test.

**Questions ouvertes :**

- Quel périmètre et quelles conditions de test ? Rapport GED détaillé ? Compromission simulée ? Validation métier et restauration de dépendances ?

### P14 — source, diapositive 07

**Source :** Entretien métiers. **Date :** Non indiquée. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Interruption maximale déclarée : déclaration de sinistre 8 h, règlements 24 h, émission de contrats 48 h. Perte tolérée : 30 min, 1 h et 4 h.

**Ce que cela étaye :** Tolérances métier déclarées par service, distinctes des résultats de test.

**Ce que cela ne démontre pas :** Tolérances déclarées par les métiers ; ne pas les confondre avec une capacité testée.

**Questions ouvertes :**

- Qui a validé les tolérances ? En heures ouvrées ou continues ? Services prioritaires, volumes minimum et modes dégradés ?

### P15 — source, diapositive 07

**Source :** Procédure de crise. **Date :** Non indiquée. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** Cellule de crise définie ; pas de procédure d’information ni des intermédiaires ni des autorités ; dernier exercice : 2023.

**Ce que cela étaye :** Cellule de crise définie, information intermédiaires/autorités absente de la procédure, exercice en 2023.

**Ce que cela ne démontre pas :** Cellule définie ; exercice ancien ; procédure d’information manquante, pas absence totale de gestion de crise.

**Questions ouvertes :**

- Composition, astreintes et suppléance ? Déclenchement ? Contacts ? Comptes rendus et actions du dernier exercice ?

## Incidents et signaux I01–I05

### I01 — source, diapositive 08

**Source :** Historique pédagogique des incidents et signaux de l’énoncé. **Date :** Non indiquée pour chaque événement. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 1 attaque par rançongiciel chez un agent général (poste hors domaine)

**Conséquence exacte :** Portail non atteint ; agence arrêtée 3 jours ; impact compagnie non chiffré.

**Période :** sur les 12 derniers mois. Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.

**Ce que cela étaye :** Rançongiciel chez un agent hors domaine et interruption locale de trois jours.

**Ce que cela ne démontre pas :** Incident chez un agent ; pas de compromission du portail démontrée ; perte compagnie inconnue.

**Questions ouvertes :**

- Date exacte ? Mécanisme initial ? Pertes locales et compagnie ? Éléments techniques justifiant le portail non atteint ?

### I02 — source, diapositive 08

**Source :** Historique pédagogique des incidents et signaux de l’énoncé. **Date :** Non indiquée pour chaque événement. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 14 règlements de sinistres détournés (changement frauduleux de RIB)

**Conséquence exacte :** 520 kMAD nets ; 6 cas via le centre d’appels, 5 via l’appli, 3 non déterminés.

**Période :** sur les 12 derniers mois. Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.

**Ce que cela étaye :** 14 détournements de règlements et 520 kMAD nets, avec répartition de canaux renseignée.

**Ce que cela ne démontre pas :** 14 détournements avérés ; 6 + 5 + 3 = 14 ; ne pas compter trois fois les canaux.

**Questions ouvertes :**

- Dates et montants individuels ? Recouvrements inclus dans le net ? Étapes de changement RIB et validation ? Cause des trois cas indéterminés ?

### I03 — source, diapositive 08

**Source :** Historique pédagogique des incidents et signaux de l’énoncé. **Date :** Non indiquée pour chaque événement. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 1 saturation malveillante de l’application mobile

**Conséquence exacte :** 3 h d’indisponibilité ; 45 kMAD de coûts.

**Période :** sur les 12 derniers mois. Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.

**Ce que cela étaye :** Une saturation malveillante de l’application, trois heures indisponibles et coût historique de 45 kMAD.

**Ce que cela ne démontre pas :** 45 kMAD observés pour cet incident ; le taux indicatif de 30 kMAD/h ne remplace pas cette perte.

**Questions ouvertes :**

- Date, débit et mécanisme ? Coûts effectivement inclus ? Pourquoi ce coût diffère du taux indicatif prospectif ? Autres services affectés ?

### I04 — source, diapositive 08

**Source :** Historique pédagogique des incidents et signaux de l’énoncé. **Date :** Non indiquée pour chaque événement. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 1 espace de stockage de la GED exposé publiquement

**Conséquence exacte :** 8 200 documents (≈ 2 500 assurés) exposés pendant 19 jours ; consultation non établie.

**Période :** sur les 12 derniers mois. Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.

**Ce que cela étaye :** Exposition publique de 8 200 documents relatifs à environ 2 500 assurés pendant 19 jours.

**Ce que cela ne démontre pas :** 8 200 documents et environ 2 500 assurés sont deux dénominateurs ; consultation non établie.

**Questions ouvertes :**

- Dates de début/fin ? Nature des données et définition de dossier ? Traces de consultation ? Même événement que P04 à confirmer ?

### I05 — source, diapositive 08

**Source :** Historique pédagogique des incidents et signaux de l’énoncé. **Date :** Non indiquée pour chaque événement. **Arrêté du cas :** 30/11/2026.

**Observation exacte :** 4 signalements d’intermédiaires (connexions inhabituelles)

**Conséquence exacte :** 1 compte compromis confirmé ; 300 contrats consultés ; enquête en cours.

**Période :** sur les 12 derniers mois. Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.

**Ce que cela étaye :** Quatre signalements, un compte compromis confirmé, 300 contrats consultés et enquête ouverte.

**Ce que cela ne démontre pas :** 4 signalements, 1 compte compromis confirmé ; 300 contrats consultés ; enquête ouverte.

**Questions ouvertes :**

- Dates et état final de l’enquête ? Nature des données consultées ? Export possible ? Sort des trois autres signalements ?

