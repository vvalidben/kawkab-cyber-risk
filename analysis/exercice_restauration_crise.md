# Exercice de restauration et de crise — conception Sprint 6

**Aucun exercice n’a été exécuté.** Scénario : Rançongiciel simulé sur cœur, compte AD/éditeur compromis et copie récente suspecte ; même compromission possible à Rabat. Aucune attaque centrale passée n’est affirmée.

## Deux modules et financement

| Module | Périmètre | Financement / limite |
|---|---|---|
| EX01 — Test technique copie/restauration isolée | CP04 identités de test indépendantes ; CP05 copie immuable, tentative adverse non destructrice sur jeu d’exercice ; RC05/RC06 restauration cohérente et intégrité du cœur/GED représentatifs | Lot retenu proposé, pas approbation ni cleanroom prouvé ; coûts de capacité supplémentaires à chiffrer Ne prouve pas la cellule de crise, le RTO métier total, les canaux mobiles ni toutes les dépendances du PCA. |
| EX02 — Exercice intégré restauration et crise | RC00–RC11, table de crise et mesures techniques en environnement isolé ; Trois sous-fonctions P14, identités/DNS/clés, fournisseurs et rapprochement ; Mobile explicitement ajouté au protocole, GED rapport détaillé requis ; Décisions et messages marqués EXERCICE, sans envoi réel ni transaction réelle non autorisée | Non financé dans PA ; marge 80 ne paie pas 150 et reste soumise aux autres besoins non chiffrés. Coût de simulation ne prouve pas achat d’une capacité de reprise manquante ; capacité/sandbox et disponibilité des prestataires à valider. |

EX01 est à confirmer dans le lot M09 déjà compté, pas un nouvel achat gratuit. EX02/M10 coûte 150 kMAD non retenus ; PA passerait à 2 270, soit 70 au-dessus du plafond même si toute marge 80 était disponible. Aucun de ces coûts ne démontre la capacité cleanroom ou la reprise mobile.

## Participants et prérequis

DG/suppléant, RSSI, DSI/IAM/sauvegardes, SOC, Sinistres/Finance, Distribution, Conformité/communication, Éditeur, Hébergeur GED/mobile, Banques de qualification/DNS si accords, Observateur indépendant de l’exécution.

- Noms/suppléants/contacts et mandats approuvés
- Périmètre et données synthétiques/anonymisées licites, aucune production contaminée
- Environnement réellement isolé avec capacité distincte et retour arrière
- Accords fournisseurs/banques de qualification, fenêtres et ressources approuvés
- M02/M04/M09 mis en œuvre et prouvés avant prétendre tester leur efficacité réelle

## Injections contrôlées

| ID | Phase | Fait simulé / décision attendue |
|---|---|---|
| IN01 | Signal initial | Chiffrement simulé et indisponibilité du cœur à t_interruption ; horodater détection/activation, pas notification réelle. |
| IN02 | Compromission des copies | Compte AD compromis tente de supprimer une copie ; copie récente avec empreinte correcte contient une corruption simulée. |
| IN03 | Reprise | Point propre de 1 h seulement : mesurer dépassement RPO déclaration et traiter écart, ne pas annoncer 30 min grâce à la cadence. |
| IN04 | Fournisseurs/canaux | Rapport GED incomplet et mobile non testé ; ne pas réouvrir par analogie avec 12 h de cœur. |
| IN05 | Métier | Lot de règlements possiblement déjà exécuté, RIB modifié et pièces absentes ; rapprochement avec banque de qualification et anti-doublon. |
| IN06 | Communication | Demande de statut par assurés/autorité et journaliste simulé ; qualifier champ et délais, pas de donnée volée affirmée. |

## Mesure et preuves

- start : t_interruption simulée pour chronologie de crise ; horloge réelle séparée pour mesures techniques
- RTO : Interruption→validation du service minimum par propriétaire ; déclenchement tardif, attente et rapprochement inclus
- RPO : Dernier point transactionnel propre cohérent ; mesurer perte avant et après rejeu effectivement prouvé
- virtual_clock_limit : Un jeu de rôle comprimé de 36 h ne démontre pas un RTO réel de 36 h ; publier temps virtuels et durées techniques réelles séparément.
- support : Journal synchronisé UTC, fichiers d’injection, chronologie, logs et visas, aucune valeur inconnue transformée en zéro

## Succès

- Toutes les portes de confiance RC02–RC09 satisfaites et documentées
- Mesures métier RTO<=6/18/36 h et RPO<=15/30/120 min sur périmètres validés ; tolérances 8/24/48 h et 30/60/240 min restent distinctes
- Aucune duplication de paiement, droits/garanties et références documentaires cohérents
- Échec ou limite de périmètre explicitement déclaré, mobile restant fermé s’il n’est pas testé
- Communication appropriée, distinction cibles internes/notification conditionnelle, aucun envoi réel d’exercice non autorisé

## Échec, correction et rejeu

Stopper une manipulation menaçant la production, isoler et journaliser. Pas de crédit de contrôle/risque si critère bloquant échoue ; propriétaire et RSSI ouvrent correction, DG/Conseil alertés si exposition Critique ou tolérance dépassée.
Rejouer après correction, cible analyste<=10 jours ouvrés après correction pour défaut bloquant et avant tout crédit de risque/reconnexion concernée ; si impossible, escalader. Ne remplace aucune échéance légale plus proche.
Réponse/rétablissement intégrés au PCA testés au moins annuellement dans le champ ACAPS art. 16 ; couverture/date du dernier test pertinent à vérifier ; nouveau test après changement majeur ou échec.

## Respect de l’exploitation

Aucune interruption planifiée en ouverture agences/centre d’appels. Test isolé sans impact prouvé possible ; toute étape susceptible d’interrompre exige fenêtre hors ouverture. Si impossible, pas de bascule réelle : différer/escalader, pas pause fictive du chronomètre.

Résultats à renseigner après exécution réelle : dates, périmètre couvert/exclu, copies et identités utilisées, temps de chaque porte, perte par données, rapprochements, décisions, messages, écarts, responsables/délais et PV signé. Un test partiel réussi ne devient pas un test mobile ou une validation de tout le PCA.
