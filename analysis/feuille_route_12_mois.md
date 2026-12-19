# Feuille de route 12 mois — Sprint 5

**M1 à M12 après T0 approuvé, date non fournie.** Tous les jalons sont proposés, non réalisés. Aucun arrêt planifié pendant l’ouverture des agences ou du centre d’appels. Prévoir fenêtre compatible et retour arrière ; sans créneau sûr, replanifier ou escalader, pas inventer une exception.

| Lot | Responsable proposé | Coût kMAD | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 |
|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| M02 | DSI/RSSI | 450 | ● | ● | ●/Revue | ● | ● | Revue | — | — | Revue | — | — | Revue |
| M03 | Direction Sinistres | 160 | — | ● | ●/Revue | ● | — | Revue | — | — | Revue | — | — | Revue |
| M04 | DSI avec éditeur | 260 | ● | ● | ●/Revue | ● | ● | ●/Revue | — | — | Revue | — | — | Revue |
| M05 | DSI/API | 300 | — | ● | ●/Revue | ● | — | Revue | — | — | Revue | — | — | Revue |
| M07 | DSI/cloud et RSSI | 250 | — | ● | ●/Revue | ● | ● | ●/Revue | — | — | Revue | — | — | Revue |
| M09 | DSI/PRA | 520 | — | — | ●/Revue | ● | ● | ●/Revue | ● | ● | Revue | — | — | Revue |
| M12 | Conformité/juridique/achats | 180 | ● | ● | ●/Revue | ● | — | Revue | — | — | Revue | — | — | Revue |

Le parallélisme suppose des ressources à confirmer à G00 ; un graphe sans cycle n’est pas une preuve de capacité humaine. Les coûts des jalons et revues ne répètent pas les lots. G02 audit indépendant et G03 communication/crise ont des charges non chiffrées, pas des lots gratuits. M10 exercice complet reste non financé.

## Jalons et dépendances

| ID | Échéance | Jalon | Prérequis |
|---|---:|---|---|
| G00 | M1 | Visa T0, périmètres, ressources, devis all-in, autorités et fenêtres hors ouverture | Aucun |
| G02 | M1 | Vérifier dates d’audit J12, calendrier légal et devis si besoin | G00 |
| M12-01 | M1 | Qualifier pays, flux, rôle des tiers, pièces CNDP et contrats ; alerter si pratique ne peut être démontrée licite | G00 |
| M02-01 | M1 | Inventorier comptes partagés, accès portail/éditeur/cloud et comptes de secours | G00 |
| M04-01 | M1 | Qualifier exposition/CVE et priorité des 8 cœur ; compensations immédiates proposées si correction attend fenêtre | G00 |
| G03 | M2 | Faire approuver destinataires/procédure de communication et besoins de crise ; charge à confirmer, sans prétendre réaliser M10 | G00, M12-01 |
| M02-02 | M2 | Rôles et comptes nominatifs validés ; pilote sans interruption | M02-01 |
| M03-01 | M2 | Définir tous canaux, droits nominatifs, deux validateurs et vérification RIB indépendante | G00, M12-01 |
| M04-02 | M2 | Corriger et rescanner les 8 cœur sous compatibilité éditeur et fenêtre approuvée | M04-01 |
| M05-01 | M2 | Matrice d’autorisation et correctif pilote desAPI après accord partenaires | G00, M12-01 |
| M07-01 | M2 | Inventaire complet des espaces et politique public par défaut interdit | G00, M12-01 |
| M03-02 | M3 | Piloter les workflows et tests adverses, y compris petits/gros montants et overrides | M03-01 |
| M05-02 | M3 | Corriger le périmètre3 banques et tester droits légitimes et interdits | M05-01 |
| M09-01 | M3 | Périmètre données/volumes/rétention et architecture de copie isolée contractualisés | G00, M12-01 |
| M12-02 | M3 | Clauses, voie légale des flux et plan de régularisation justifiés ; sinon restriction soumise | M12-01 |
| GTRIM1 | M3 | Revue trimestrielle des risques et retards, même si un lot n’est pas achevé | G00 |
| M02-03 | M4 | MFA portail généralisée, partage supprimé, secours et rôles de coffre isolés | M02-02 |
| M03-03 | M4 | Déployer après validation Sinistres et tests, rapprocher routes des 14 cas | M03-02 |
| M05-03 | M4 | Retest indépendant satisfaisant, pas seule déclaration de correction | M05-02 |
| M07-02 | M4 | Pilote des garde-fous, exceptions approuvées et traitement local des alertes | M07-01 |
| M12-03 | M4 | Pièces et actions vérifiées, tiers auditables, besoins non couverts chiffrés/escaladés | M12-02 |
| M02-04 | M5 | PAM éditeur/cloud en production contrôlée et tests de contournement | M02-03, M12-02 |
| M04-03 | M6 | Traiter les 41 retards ou exceptions documentées, corriger images de reprise et pérenniser le suivi | M04-02 |
| M07-03 | M6 | Couverture et dérives testées, revues effectives avec preuve | M07-02, M02-04 |
| M09-02 | M6 | Copie immuable administrée séparément et suppression adverse testée | M09-01, M02-04 |
| GTRIM2 | M6 | Revue trimestrielle des preuves, périmètres, dépenses et risques non traités | G00 |
| M09-03 | M8 | Restauration isolée et validation d’intégrité ; temps/RPO mesurés et écarts P14 escaladés | M09-02, M04-03 |
| GREV | M9 | Challenge trimestriel du portefeuille et données d’exploitation, même si une mise en service a glissé | G00 |
| GCIBLE | M12 | Revue des 12 scénarios et demandes de décision ; pas de crédit cible si preuve/dépendance non vérifiée | G00 |

## M02 — MFA portail intermédiaires et PAM

**Risques :** R01, R02, R03, R05, R07, R12 ; obligations J01, J05, J08, J11.
**Responsable :** DSI/RSSI ; associés Distribution ; métiers des comptes privilégiés.
**Dépendances de phase :** G00, M12-02.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M02 :** Refus mot de passe seul, accès de secours contrôlé, révocation jeton, compte éditeur partagé désactivé, sessions privilégiées attribuées ; couverture exhaustive du périmètre.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M03 — Double validation règlements / RIB

**Risques :** R05 ; obligations J01, J05, J06, J08.
**Responsable :** Direction Sinistres ; associés Contrôle interne/RSSI.
**Dépendances de phase :** G00, M12-01.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M03 :** Cas centre/mobile/autres routes, auto-approbation et double session du même opérateur refusées, modification après accord invalidant la validation ; rapprochement des 14 cas.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M04 — Durcissement et gestion des correctifs

**Risques :** R02, R03, R04, R12 ; obligations J01, J08, J11.
**Responsable :** DSI avec éditeur ; associés Sinistres/Distribution et RSSI.
**Dépendances de phase :** G00.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M04 :** Inventaire complet, rescans et version applicative, fermeture des 8 cœur, non-régression métier ; exceptions explicites sans leur donner le statut de correction.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M05 — Sécurité API bancassurance / retests

**Risques :** R06 ; obligations J01, J08.
**Responsable :** DSI/API ; associés Distribution, banques partenaires et RSSI.
**Dépendances de phase :** G00, M12-01.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M05 :** Retest indépendant de tous les accès croisés et rôles, preuves de refus et droits légitimes conservés ; pas un test positif unique.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M07 — Gestion de la posture cloud (CSPM)

**Risques :** R07, R12 ; obligations J01, J02, J08.
**Responsable :** DSI/cloud et RSSI ; associés Sinistres, responsable des données et hébergeur.
**Dépendances de phase :** G00, M02-04, M12-01.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M07 :** Tentative de publication interdite, dérive injectée détectée et traitée, inventaire complet et revues signées ; toutes les exceptions vérifiées.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M09 — Sauvegardes immuables / test restauration

**Risques :** R02, R04, R11, R12 ; obligations J01, J08, J09, J11.
**Responsable :** DSI/PRA ; associés Sinistres/Distribution/RSSI et hébergeur.
**Dépendances de phase :** G00, M02-04, M04-03, M12-01.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M09 :** Suppression par compte AD/admin production refusée, copie propre restaurée en environnement isolé, intégrité métier contrôlée, temps/RPO mesurés et comparés à P14.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## M12 — Audit tiers, contrats et conformité CNDP

**Risques :** R03, R05, R07, R08, R11, R12 ; obligations J02, J03, J04, J07, J11.
**Responsable :** Conformité/juridique/achats ; associés DSI et métiers contractants.
**Dépendances de phase :** G00.
**Fenêtre :** Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.
**Achèvement et test T-M12 :** Pièces opposables et voie applicable validées, clauses signées, auditabilité et actions suivies ; pas simple liste de documents manquants.
**Réception :** Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.
**Limite du test :** Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.

## Contrôle des échéances et risques pendant déploiement

Les escalades actuelles démarrent dès décisionD, sans attendre la fin du plan. BornesCritiques : saisine Conseil sous24 h proposée, revue<=7 jours et plafond30 jours si exposition licite autorisée ; plan12 mois ne vaut jamais dérogation12 mois.
La revue G02 doit rapprocher le plan des vraies échéances juridiques ; M4/M8 n’autorise jamais à reporter une obligation déjà exigible. M09 teste restauration de copie et intégrité, pas l’ensemble de la cellule de crise, de la bascule des canaux ou des délais métier. Toute extension de périmètre doit être devisée, pas dissimulée dans le lot.
La cible fin M12 est annualisée sur les 12 mois après validation, non l’exposition moyenne de la première année. Avant chaque mise en service, la cotation actuelle reste celle de référence ; seuls contrôles vérifiés et recotation ultérieure pourront la modifier.
