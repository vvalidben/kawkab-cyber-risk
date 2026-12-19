# PRA cyber — R02, restauration sûre après compromission

**Plan opérationnel de conception, non exécuté et non validé.** R02 est le scénario majeur ; R12 en est une branche de récupération. Les capacités chiffrées dans PA ne sont ni achetées ni démontrées disponibles. Le plan n’autorise pas une bascule aveugle vers Rabat.

[Objectifs et preuves](objectifs_reprise.md) · [Exercices conçus](exercice_restauration_crise.md) · [Notifications](notifications_obligations.md)

## Activation, horloges et pouvoir de décision

Horodater premier signal, connaissance, perte du service et décisions séparément ; ne pas attendre 8 h ni le délai moyen SOC4 h.
Activer si chiffrement du cœur confirmé, compromission privilégiée menaçant copies/confiance, ou prévision de dépassement RTO. Ouvrir cellule et journal hors domaine compromis.
Cible interne proposée : alerter RSSI/DSI/DG ou suppléant dans les 15 min du signal sérieux et réunir la cellule sous 30 min ; ce ne sont pas des délais légaux et ils ne retardent jamais une notification applicable. Le SOC a un délai moyen source 4 h de qualification : rien ne prouve qu’il respecte déjà ces cibles.
RTO compté depuis interruption du service jusqu’à minimum métier validé, pas depuis activation ou démarrage DB. RPO calculé depuis interruption jusqu’au point transactionnel propre récupérable. Horodatages UTC avec fuseau ; dates inconnues restent inconnues, pas zéro.

## Rôles à nommer et suppléer

| Rôle | Fonction proposée | Responsabilité |
|---|---|---|
| Directeur de crise | DG ou délégataire formel | Activer/créer cellule, arbitrer services, ressources, communication et reprise sous critères sûrs ; suppléant à désigner. |
| Responsable sécurité | RSSI | Qualifier, piloter confinement, preuve de confiance des identités/copies et contrôler les conditions de reconnexion ; alerter tout écart bloquant. |
| Responsable restauration | DSI/exploitation | Exécuter séquence et journal technique avec éditeur/hébergeur ; fournir temps et preuves, sans accepter le risque métier. |
| Détection et investigation | SOC et intervenants habilités | Signaler et préserver traces ; périmètres cloud/portail non intégrés à compenser par collecte autorisée, outils/capacité non présumés. |
| Propriétaire déclarations/paiements | Direction Sinistres avec Finance | Fixer minimum de service, rapprocher dossiers/RIB/paiements et signer validation métier ; aucun paiement réel de test sans mandat. |
| Propriétaire émission/canaux | Direction Distribution | Valider contrats, intermédiaires et canaux ; mobile isolé tant que tests manquants. |
| Conformité et notifications | Conformité/juridique | Qualifier champ, faits, obligations et destinataires ; mandat de notification et suppléant à prévoir pour ne pas attendre le comité. |
| Porte-parole | Communication sous DG | Messages factuels cohérents, versionnés et accessibles aux assurés/intermédiaires ; pas confirmation de vol sans preuve. |
| Autorité stratégique | Conseil et comité des risques | Conseil examine exposition exceptionnelle et financement ; comité recommande, pas pouvoir de signature présumé. |
| Prestataires et tiers | Éditeur PR02, cloud PR03, SOCPR05, DNSPR09, banques exécutantes PR11 | Contacts/SLA à vérifier via M12 ; PR11 n’est pas présumé identique aux 3 banques API PR06. |

Chaque rôle requiert titulaire, suppléant, mandat, contact hors domaine et disponibilité à collecter ; aucun nom ou numéro compagnie n’est inventé. Les consultants préparent le dossier, ne prennent pas la direction réelle d’un incident.

## Capacités et limites

| ID | Capacité | Statut | Lot retenu lié | Limite |
|---|---|---|---|---|
| CP01 | Casablanca et secours Rabat, réplication 30 min | Existant déclaré | Pas de capacité acquise prouvée | Disponibilité géographique ne garantit pas isolation ou absence de corruption propagée. |
| CP02 | Bascule progiciel 12 h, perte 1 h en mars 2026 | Résultat de test ordinaire | Pas de capacité acquise prouvée | Rapport technique détaillé absent, pas test de restauration saine ni reprise mobile. |
| CP03 | SOC24/7, EDR partiel, MFA VPN | Existant partiel | Pas de capacité acquise prouvée | Journaux cloud/portail absents du SOC ;4 h de qualification moyenne ne vaut ni maximum ni confinement. |
| CP04 | Identités de reprise indépendantes, PAM et secrets de secours | Lot chiffré, non approuvé/non déployé | M02 | Rôles séparés, clés récupérables hors AD et procédure de secours restent à prouver. |
| CP05 | Copies immuables et restauration intègre | Lot chiffré, non approuvé/non déployé | M09 | Immutabilité, anti-suppression et restauration sont non démontrées ; rétention et volumes à contractualiser. |
| CP06 | Images corrigées et autorisations des points d’entrée | Lots chiffrés, non déployés | M04, M05, M07 | Ni correction de cause ni configuration sûre ne sont déjà attestées. |
| CP07 | Environnement propre isolé, capacité de calcul/stockage et réseau | Capacité requise non prouvée, coût non chiffré | M09 | Le prix du test de copie ne prouve pas financement d’un cleanroom complet ni capacité de retour à 6 h. |
| CP08 | GED cloud, contrats et rapport de test hébergeur | Test déclaré, détails non joints | M09, M12 | P13 mentionne un rapport fourni dans le cas, mais rapport détaillé non annexé ; délais/RPO/non-compromission inconnus. |
| CP09 | Reprise mobile et dépendances fournisseurs | Non testée dans le PV source | M12 | Aucune bascule mobile achetée implicitement ; qualifier DNS, OTP si requis, clés et hébergement avant ouverture. |
| CP10 | Exercice de crise complet et télémétrie étendue | Lots exclus du portefeuille retenu | Pas de capacité acquise prouvée | M10=150 et M01=380 non financés dans PA ; journalisation minimale fiable et coordination restent des lacunes. |
| CP11 | Rejeu transactionnel pour RPO 15 min et rapprochement indépendant | Requis, non démontré et non chiffré | Pas de capacité acquise prouvée | Cadence 30 min et perte 1 h ne prouvent pas 15 min ; source de transactions et cohérence à établir. |
| CP12 | Cellule/procédure de crise et moyens dégradés | Cellule existante, dispositif incomplet | Pas de capacité acquise prouvée | Dernier exercice 2023 ; contacts hors SI, délégations et capacité de saisie alternative non fournis. |
| CP13 | Séparation des validations et contrôle du bénéficiaire lors du retour des paiements | Lot chiffré, non approuvé/non déployé | M03 | P03 autorise une personne jusqu’à 50 kMAD ; ce seuil ne borne pas toutes les pertes. Workflow sûr et rapprochement de toutes les voies non prouvés. |

## Séquence et portes de sécurité

### RC00 — Détection, qualification et activation

**Responsable :** SOC/RSSI puis DG ou délégataire ; prérequis signal qualifié.
- Horodater premier signal, connaissance, perte du service et décisions séparément ; ne pas attendre 8 h ni le délai moyen SOC4 h.
- Activer si chiffrement du cœur confirmé, compromission privilégiée menaçant copies/confiance, ou prévision de dépassement RTO. Ouvrir cellule et journal hors domaine compromis.

**Sortie / décision :** Responsable/suppléant identifié et incident qualifié ; si contact indisponible, escalade immédiate, pas attente administrative.
**Preuves à conserver :** Journal d’incident, périmètre, faits/hypothèses et noms/mandats réellement mobilisés
**Capacités nécessaires :** CP03, CP12.

### RC01 — Confinement et préservation

**Responsable :** RSSI/DSI avec SOC ; prérequis RC00.
- Isoler les hôtes et accès suspects selon périmètre, révoquer sessions suspectes, suspendre réplication qui propagerait corruption et protéger copies contre suppression.
- Préserver traces, copies et chaîne de possession avec horodatage ; ne pas effacer/réinstaller avant collecte autorisée. Ne pas faire une bascule aveugle vers Rabat.

**Sortie / décision :** Propagation contenue selon preuves disponibles ; points de reprise protégés et cause à investiguer. Absence d’alerte ne prouve pas absence de compromission.
**Preuves à conserver :** Décisions d’isolement, captures et empreintes, journaux, restrictions de réplication/droits
**Capacités nécessaires :** CP01, CP03, CP05.

### RC02 — Bootstrap et communications hors SI

**Responsable :** DSI/RSSI et DG ; prérequis RC01.
- Mobiliser postes d’administration réputés sains, canal de crise indépendant, comptes locaux/de secours et clés sous double garde.
- Valider habilitations sans dépendre de l’annuaire compromis ; si ces moyens manquent, arrêter la remise en ligne et demander moyens spécialisés.

**Sortie / décision :** Identités et moyen d’administration indépendants de la compromission établis ; jamais reconstruire la confiance avec le seul AD suspect.
**Preuves à conserver :** Visa des habilitations, garde des secrets, canal et postes utilisés, sans stocker les secrets dans ce dossier
**Capacités nécessaires :** CP04, CP07, CP12.

### RC03 — Environnement propre isolé

**Responsable :** DSI avec fournisseurs qualifiés selon champ ; prérequis RC02.
- Préparer réseau/stockage/calcul isolés, images d’installation fiables corrigées, services de temps et DNS de reprise contrôlés ; pas de confiance automatique du site Rabat.
- Vérifier capacité et outils de sécurité/journaux de l’environnement. Ne pas présumer un cleanroom financé par le seul achat de copies.
- Ne pas improviser un transfert vers un nouveau pays/tenant/prestataire : avis conformité sur données, champ 05-20 éventuel, clauses et formalités CNDP avant ce changement.

**Sortie / décision :** Environnement et administration protégés, capacité attestée ; aucun raccordement aux flux de production infectés.
**Preuves à conserver :** Versions/images, règles réseau, capacité, validation d’isolement et collecte minimale de traces
**Capacités nécessaires :** CP06, CP07, CP10.

### RC04 — Identités, privilèges et secrets

**Responsable :** DSI/IAM et RSSI ; prérequis RC03.
- Reconstruire ou restaurer annuaire selon procédure éditeur vérifiée ; vérifier persistance et privilèges, supprimer accès partagés suspects.
- Renouveler secrets de services, certificats/jetons et clés API en coordination avec partenaires ; tester MFA/PAM et secours sans réactiver anciennes fédérations non fiables.

**Sortie / décision :** Chaîne de confiance administrateur/annuaire/services requalifiée ; rôle et compte distincts pour sauvegardes et restauration.
**Preuves à conserver :** Tests de connexion/révocation, habilitations, rotations attestées et dépendances de clés récupérables
**Capacités nécessaires :** CP04, CP07.

### RC05 — Choisir une copie propre et un point cohérent

**Responsable :** DSI/sauvegardes, RSSI et propriétaire données ; prérequis RC04.
- Vérifier provenance, rétention, isolement d’identité, droits de suppression et récupérabilité des clés ; tester la suppression sur objet d’exercice, jamais la dernière copie utile.
- Comparer empreintes et cohérence, rechercher contamination/persistance avec outils appropriés. Une empreinte correcte prouve des bits, pas une absence de malware.
- Choisir un point sain cohérent entre bases, files et pièces. S’il est antérieur à la tolérance, le signaler ; aucun point propre prouvé implique blocage de reconnexion.

**Sortie / décision :** Copie lisible et confiance suffisante documentée ; âge du point propre/RPO mesuré, incertitudes et dépassements escaladés.
**Preuves à conserver :** Catalogue, tests d’immutabilité, analyse de contamination, clé récupérée, point transactionnel choisi et écarts P14
**Capacités nécessaires :** CP05, CP11.

### RC06 — Restaurer socle et cœur en zone isolée

**Responsable :** DSI et éditeur PR02 ; prérequis RC05.
- Installer versions corrigées, restaurer données du cœur de manière cohérente, rejouer uniquement les transactions vérifiables et documenter tout rejet.
- Vérifier configuration, droits, tâches planifiées et intégrité ; garder endpoints et intégrations externes bloqués. Ne pas ramener le défaut dans une image ancienne.

**Sortie / décision :** Socle technique stable, transactions cohérentes et tests de sécurité satisfaisants ; démarrage de DB seul ne clôt pas le RTO.
**Preuves à conserver :** Temps de restauration technique, versions, test de données et liste de transactions rejouées/rejetées
**Capacités nécessaires :** CP05, CP06, CP07, CP11.

### RC07 — Vérifier fournisseurs et canaux séparément

**Responsable :** DSI, métiers et propriétaires de contrats ; prérequis RC04, RC05.
- Obtenir preuve de confiance des services GED/mobile, comptes cloud, clés, DNS et éventuel SMSOTP ; qualifier leur dépendance réelle. Pas de durée GED/mobile déduite des 12 h du cœur.
- Coordonner relevés et contrôles avec banques exécutant les paiements PR11 ; API de bancassurance PR06 soumise auretest d’autorisation M05, périmètre distinct.
- Une dépendance non critique peut rester isolée ; un service qui requiert une GED ou un canal indisponible ne peut être déclaré repris. Mobile reste fermé tant que ses essais ne sont pas satisfaisants.

**Sortie / décision :** Dépendances nécessaires à chaque service minimum identifiées et vérifiées ; autres canaux explicitement fermés, pas ouverture par héritage.
**Preuves à conserver :** Rapport hébergeur complet, SLA/contacts, essais GED/mobile, preuves partenaires et périmètres ouverts/fermés
**Capacités nécessaires :** CP08, CP09, CP10.

### RC08 — Rapprochement métier avant reconnexion

**Responsable :** Sinistres/Finance et Distribution ; prérequis RC06, RC07.
- Déclaration : rapprocher identifiants, pièces et reçus sûrs ; traiter doublons et files. Aucune saisie alternative efficace n’est présumée sans capacité/protection démontrées.
- Paiements : rapprocher ordres et relevés bancaires indépendants, vérifier RIB et bénéficiaires avec deux personnes distinctes ; bloquer incertitudes et doublons, ne pas réémettre un lot sans contrôle.
- Émission : contrôler droits/garanties, avenants et pièces ; réconcilier le même point partagé. Mesurer la perte avant puis après toute reconstruction prouvée, sans transformer l’espoir de rejeu en perte nulle.

**Sortie / décision :** Visa métier par fonction sur service minimum et données fiables ; écarts/ordres suspects isolés, perte résiduelle explicitée.
**Preuves à conserver :** Listes de rapprochement, écarts, visas métier, preuve de non-duplication et dernière transaction vérifiée
**Capacités nécessaires :** CP11, CP08, CP13.

### RC09 — Autorisation technique/métier de reconnexion

**Responsable :** DG/directeur de crise avec RSSI,DSI et métiers ; prérequis RC08.
- Vérifier cause neutralisée dans le périmètre, identités/points propres, contrôles de sécurité, traces, dépendances et capacité de retour arrière vers un état sûr.
- Recueillir visas techniques/métier et avis conformité. Un délai métier dépassé ne justifie pas la reconnexion à un système réputé compromis ; une exception de risque ne rend pas licite un acte interdit.
- Vérifier toute décision de continuité sous le circuit de risque : un visa technique DG ne remplace pas le Conseil pour une exception Critique. La procédure de décision urgente/suppléance manque encore au titre GR09.

**Sortie / décision :** Aucun écart bloquant de confiance ; décision nominative, périmètre et conditions horodatés. Si confiance ou propreté de la copie non établie : STOP et alternatives/escalade.
**Preuves à conserver :** Check-list de go/no-go, objections, délégations et décision réelle, pas signature présumée par les consultants
**Capacités nécessaires :** CP04, CP05, CP07, CP10.

### RC10 — Retour contrôlé par service

**Responsable :** DSI avec Sinistres/Finance/Distribution ; prérequis RC09.
- Ouvrir aux utilisateurs pilotes et aux fonctions validées : déclaration prioritaire, puis règlements et émission selon dépendances ; droits minimaux, pas réactivation globale des intégrations.
- Tester la fonction minimum réelle avant arrêt de son chronomètre. Un canal mobile non vérifié demeure fermé même si le cœur fonctionne ; toute transaction financière réelle nécessite autorisation métier.
- Surveiller et ré-isoler immédiatement en cas de signal de persistance ou d’intégrité ; pas retour arrière vers la production infectée.

**Sortie / décision :** Chaque propriétaire constate son service minimum utilisable ; temps de reprise et données réellement récupérées consignés, sans arrêter les autres horloges.
**Preuves à conserver :** Horodatages par service, pilote, résultats et décision d’élargissement ou de repli
**Capacités nécessaires :** CP03, CP08, CP09, CP12.

### RC11 — Stabilisation, bilan et révision

**Responsable :** DG/RSSI/DSI et Risques ; prérequis RC10.
- Observation renforcée proposée 24 h après chaque ouverture, sans la confondre avec un délai légal de notification ; continuer les informations requises en parallèle.
- Rapprocher backlog et incidents résiduels, mener retour d’expérience, corriger PRA/KRI/contrats et recoter avant toute clôture ou crédit cible.

**Sortie / décision :** Clôture explicite après preuves et traitement des écarts, pas retour à la normale du seul fait d’un serveur accessible.
**Preuves à conserver :** Bilan, chronologie, pertes et écarts, actions avec responsables/échéances, communications et mise à jour du registre
**Capacités nécessaires :** CP03, CP12.

## Lacunes bloquantes et financement

| ID | Lacune | Responsable | Preuve de clôture | Coût |
|---|---|---|---|---|
| GR01 | Environnement propre indépendant et capacité pour 6 h | DSI/Finance | Devis/capacité, isolement et images signées prouvés | Non chiffré ; pas zéro |
| GR02 | Accès de secours, annuaire sain et clés récupérables sans AD compromis | DSI/RSSI | Tests de bootstrap, rotation et garde des clés, séparation des opérateurs | Non chiffré ; pas zéro |
| GR03 | Immutabilité et point propre de profondeur suffisante | DSI/hébergeur | Tentatives de suppression sans détruire une copie utile, rétention et restauration testées | Non chiffré ; pas zéro |
| GR04 | RPO déclaration 15 min, cohérence et rejeu fiable | Sinistres/DSI | Point transactionnel indépendant, déduplication et mesure de perte démontrés | Non chiffré ; pas zéro |
| GR05 | Rapport GED et capacité de reprise dans dépendances métier | Sinistres/DSI/hébergeur | Rapport complet, temps/RPO, données et liens documents vérifiés | Non chiffré ; pas zéro |
| GR06 | Reprise mobile hors test et dépendances DNS/OTP | Distribution/DSI/prestataires | Tests bout en bout, comptes, certificats, régions et services tiers qualifiés | Non chiffré ; pas zéro |
| GR07 | Exercice cyber et crise complet M10 | DG/Finance/RSSI | Financement et organisation explicites, puis exercice intégré | 150 kMAD catalogue, non retenu |
| GR08 | Collecte fiable des journaux cloud/portail et confinement | RSSI/SOC | Sources disponibles et accès hors SI, ou périmètre M01 financé ;4 h ne vaut pas capacité maximale | Non chiffré ; pas zéro |
| GR09 | Contacts, délégations, moyens de communication et mode alternatif | DG/métiers/conformité | Annuaire nominatif, canal hors domaine, capacité et protection des saisies alternatives prouvés | Non chiffré ; pas zéro |
| GR10 | Paiements repris sans doublon et bénéficiaire fiable | Sinistres/Finance/DSI | T-M03 et relevés indépendants, blocage des ordres/RIB suspects, toutes voies rapprochées ; lot 160 déjà dans PA mais pas disponible prouvé | Non chiffré ; pas zéro |

**STOP :** aucun environnement, identité ou point propre prouvé⇒pas de reconnexion. La DG examine la continuité et les moyens ; le Conseil examine l’exposition exceptionnelle/financement. Cela ne permet pas de contourner une obligation légale ou de déclarer propre un système douteux.

Un mode papier/téléphone ou une reconstruction depuis banque peut être étudié, mais sa capacité, ses données, ses contrôles et ses ressources ne sont pas fournis. Il ne permet donc pas de prétendre dès maintenant respecter 6 h ou 15 min. Les objectifs manqués sont consignés et escaladés, pas effacés par choix d’un autre point de départ.

Le PRA s’intègre au PCA et doit être exercé selon le champ applicable de l’instruction ACAPS art. 16. L’existence du test de mars 2026 ne prouve pas son périmètre cyber complet ; conformité vérifie le cycle et toute échéance exigible sans la reporter automatiquement à M8. Les scores cibles et la finance ne diminuent pas du fait de ce document.
