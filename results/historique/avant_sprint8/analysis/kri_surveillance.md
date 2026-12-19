# KRI et surveillance — Sprint 6

**Dix indicateurs d’exposition/efficacité, pas jalons de projet.** Formules et seuils proposés par l’analyste ; aucune collecte ou supervision créée par ce dossier. Les seuls nombres de baseline sont des faits/borne du cas, pas des mesures live.

| ID / indicateur | Risques | Formule et unité | Source plausible / fréquence / propriétaire | Alerte / critique |
|---|---|---|---|---|
| K01 — Correctifs critiques cœur échus | R02, R04, R12 | Nombre de correctifs critiques du cœur arrivés à échéance et sans preuve de correction, dédupliqués par vulnérabilité/actif selon registre. [nombre] | Scan interne P05, inventaire et confirmations éditeur ; M04 prévu ; Quotidienne et après changement ; DSI/gestion vulnérabilités | >=1 / >=5 ; variantes/forçages ci-dessous |
| K02 — Comptes partagés à haut risque sans propriétaire nominatif | R01, R02, R03, R05, R12 | Nombre de comptes partagés encore utilisables sur portail/accès privilégiés, inventaire par système+compte ; ne pas additionner identités en double. [nombre] | Exports IAM P02 et droits éditeur P05 ; contrôle manuel, puis PAM M02 si déployé ; Quotidienne privilégiés ; hebdomadaire portail ; DSI/IAM avec Distribution | >=1 / >=10 ; variantes/forçages ci-dessous |
| K03 — Fraudes confirmées payées par type | R05, R10 | Nombre de paiements/dossiers avérés payés à tort dans les 30 jours glissants, stratifiés RIB/images ; un événement hybride reçoit une catégorie principale et n’est pas additionné deux fois. [cas/30 jours par type] | Rapprochements Finance/Sinistres, relevés et investigations antifraude ; canal et montant net justifiés ; Quotidienne, revue hebdomadaire ; Sinistres/Finance et Antifraude | >=1 / >=2 ; variantes/forçages ci-dessous |
| K04 — Espaces GED publics non autorisés | R07 | Nombre d’espaces GED accessibles publiquement sans exception légitime approuvée ; vérification des permissions et de l’accès réel sans divulguer le contenu. [espaces] | Inventaire/console cloud et revues P04 ; CSPM M07 prévu, pas intégration SOC présumée ; Quotidienne et après changement de permission ; DSI/cloud avec RSSI et Sinistres | >=1 / >=2 ; variantes/forçages ci-dessous |
| K05 — Âge du dernier point propre vérifié | R02, R04, R11, R12 | minutes(heure courante−dernière transaction propre cohérente effectivement récupérable), par jeu de données critique ; job terminé ou cadence nominale ne suffit pas. [minutes par données/service] | Catalogue sauvegardes, restauration et intégrité vérifiées, clés/identités ; M09 prévu ; Chaque cycle disponible, suivi quotidien ; continu en crise ; DSI/sauvegardes et propriétaires données | >15 / >30 ; variantes/forçages ci-dessous |
| K06 — Ratio de reprise sûre mesurée au maximum tolérable | R02, R04, R11, R12 | RTO métier complet d’un test cyber représentatif / maximum d’interruption P14, par sous-fonction ; prendre le ratio le plus haut du périmètre validé. [ratio] | PV d’exercice représentatif et chronologie métier, pas simple test de bascule ; EX02 prévu non financé ; Àchaque test et changement majeur ; revue mensuelle de disponibilité de la preuve ; DSI/PRA avec Sinistres/Distribution | >0.75 / >1 ; variantes/forçages ci-dessous |
| K07 — Sources critiques sans traces fiables collectables | R01, R02, R03, R04, R06, R07, R09, R11, R12 | 100×sources critiques attendues sans journal fiable/collectable au délai de contrôle / toutes sources critiques attendues ; inventaire nécessaire, pas périmètre réduit pour améliorer le taux. [%] | État SOC P09, inventaire de sources et collecte locale vérifiée ; M01 non retenu, sources M02/M07 non automatiquement intégrées ; Quotidienne et contrôle à chaque incident ; RSSI/SOC et DSI | >0 / >=10 ; variantes/forçages ci-dessous |
| K08 — Âge de défaut d’autorisation API sans preuve de clôture | R06 | Maximum des jours depuis constat d’un défaut d’autorisation inter-banques encore sans retest concluant ; zéro seulement avec inventaire complet et preuve de clôture. [jours] | Rapport P06, registre des défauts, versions et retests M05 ; Hebdomadaire et à chaque version/retest ; DSI/API et Distribution | >7 / >30 ; variantes/forçages ci-dessous |
| K09 — Durée d’indisponibilité de l’épisode en cours | R02, R04, R09, R11 | minutes(maintenant−début de perte de la fonction), par service/canal ; arrêter seulement à validation du minimum utilisable, pas à un ping réussi. [minutes par épisode et service] | Supervision fonctionnelle si disponible et signalement opérateur horodaté ; chronologie incident ; outils de mesure à qualifier ; Continue en incident, synthèse quotidienne ; DSI/exploitation avec propriétaires de service | >=30 / >=120 ; variantes/forçages ci-dessous |
| K10 — Flux externes à haut risque sans preuves suffisantes | R03, R07, R08, R11 | Nombre de flux actifs à haut risque dont voie légale, garanties ou clauses nécessaires ne sont pas établies par pièces ; dédupliquer par flux/finalité/destinataire. [flux en attente de preuve] | Conformité/contrats P08/P10/P11 et inventaire M12 prévu ; avis juridique documenté ; Mensuelle, et avant tout changement/incident ; Conformité/juridique et propriétaire de flux | >=1 / >=3 ; variantes/forçages ci-dessous |

## K01

**Alerte :** Qualifier exposition/priorité, fixer fenêtre hors ouverture et compensation avec RSSI.
**Critique :** Alerter DG/RSSI, traiter/restrictre le chemin exposé selon avis métier, rescanner et revoir le risque ; ne pas attendre M6.
**Forçage critique :** Toute exploitation active confirmée ou chemin critique exploitable non compensé
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** Huit cœur en retard parmi 41 P05, état rapporté 11/2026 ; exploitabilité/exposition non établies, pas nouvelle mesure en direct.

## K02

**Alerte :** Identifier titulaire/usage, supprimer partage ou proposer exception compensée à durée limitée.
**Critique :** DG/RSSI et propriétaire, restreindre accès non attribuable, exiger compte nominatif/MFA/PAM ; préserver service nécessaire sous décision licite.
**Forçage critique :** Tout accès privilégié éditeur/admin partagé sans attribution ou contrôle compensatoire vérifié
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** 140 comptes partagés agents signalés P02, statut encore utilisable et déduplication à vérifier ; pas 140 sessions compromises.

## K03

**Alerte :** Bloquer la route/le lot suspect sous décision métier, confirmer bénéficiaire, contrôler doublons et récupérer selon procédure.
**Critique :** Escalade DG/RSSI/antifraude, analyser campagne et étendue, suspendre fonction non vérifiable si nécessaire, revoir M03 ou traitement R10.
**Forçage critique :** Campagne liée ou défaillance de double contrôle confirmée
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** I02 fournit 14 cas/520 kMAD sur 12 mois, pas 30 jours ; P07 donne 1 900 suspects, pas fraudes payées.

## K04

**Alerte :** Vérifier et fermer la permission erronée sous procédure, préserver logs et qualifier les données/personnes.
**Critique :** RSSI/DG/conformité immédiatement, contenir et évaluer les communications requises ; ne pas déclarer vol sans preuve.
**Forçage critique :** Au moins un espace public non autorisé contenant des données personnelles ou sensibles
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** Une exposition corrigée P04/I04 ne prouve pas zéro autre espace public.

## K05

**Alerte :** Vérifier cause du vieillissement, intégrité et capacité de reprise ; corriger sans écraser la dernière copie fiable.
**Critique :** Escalade RSSI/DG, protéger les copies et suspendre crédit de reprise ; qualifier perte métier et ressources immédiates.
**Forçage critique :** Échec de contrôle d’immutabilité, suppression autorisée par compte compromis ou clé non récupérable
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** P11 cadence 30 min et P13 perte 60 min ne sont pas l’âge actuel d’un point propre prouvé.
**Seuils spécifiques :** `[{"scope": "SV01", "warning_minutes": 15, "critical_minutes": 30, "operators": ">"}, {"scope": "SV02", "warning_minutes": 30, "critical_minutes": 60, "operators": ">"}, {"scope": "SV03", "warning_minutes": 120, "critical_minutes": 240, "operators": ">"}]`.

## K06

**Alerte :** Analyser le chemin critique et la réserve consommée ; proposer capacité/correction, tester avant tout crédit.
**Critique :** DG/Conseil, refuser la déclaration de capacité conforme, chiffrer et retester ; aucun abaissement I5 sur papier.
**Forçage critique :** Test échoué avec corruption/paiement incohérent ou capacité de sécurité indispensable perdue
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** P13 mesure 12 h techniques et non RTO cyber métier ; aucune valeur de ce KRI prouvée.

## K07

**Alerte :** Rétablir collecte ou collecte manuelle sûre, identifier la couverture exclue et son responsable.
**Critique :** Escalade DG/RSSI, compenser/réduire accès et qualifier budget M01 ; ne pas annoncer détection 24/7 sur les sources absentes.
**Forçage critique :** Perte de traces IAM/cœur/sauvegardes pendant un incident
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** Cloud et portail non intégrés P09 ; total des sources critiques absent, pourcentage non calculable.

## K08

**Alerte :** Prioriser correctif, définir matrice 3 banques et retest indépendant, vérifier les journaux disponibles.
**Critique :** DG/RSSI/partenaires, proposer restriction du chemin en attente de correction/retest ; qualifier exposition et communications, pas exploitation supposée.
**Forçage critique :** Lecture inter-banques réelle ou nouvel échec de test critique confirmé
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** Borne minimale à l’arrêté : constat daté 06/2026, au plus tard 30/06, puis 30/11=153 jours ; manque de preuve de retest, pas preuve de faille toujours exploitable.

## K09

**Alerte :** Qualifier impact, prévenir métier/SOC et prévoir activation sans attendre MTD.
**Critique :** DG/RSSI active la gestion de crise et PRA si pertinent, informer les personnes selon plan, maintenir sécurité des portes de reprise.
**Forçage critique :** Dépassement prévu du maximum tolérable ou incident compromettant confiance des identités/copies
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** I03 est un épisode passé 3 h/45 kMAD ; aucune indisponibilité courante ou mesure en direct fournie.
**Seuils spécifiques :** `[{"scope": "mobile/portail/GED", "warning_minutes": 30, "critical_minutes": 120, "basis": "Alarmes internes proposées, pas tolérance métier source"}, {"scope": "SV01", "warning_minutes": 180, "critical_minutes": 360, "basis": "MoitiéRTO proposé / RTO proposé ; pas remplacementMTD"}, {"scope": "SV02", "warning_minutes": 540, "critical_minutes": 1080, "basis": "MoitiéRTO proposé / RTO proposé ; pas remplacementMTD"}, {"scope": "SV03", "warning_minutes": 1080, "critical_minutes": 2160, "basis": "MoitiéRTO proposé / RTO proposé ; pas remplacementMTD"}]`.

## K10

**Alerte :** Obtenir pièces, pays et rôles, examiner la base de transfert et clauses ; aucune infraction affirmée sur absence de pièce seule.
**Critique :** DG/conformité, régulariser ou restreindre la pratique selon avis juridique, saisir Conseil si continuité affectée ; pas dispense budgétaire.
**Forçage critique :** Manquement impératif effectivement applicable confirmé ou échéance opposable dépassée
**Qualité :** Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas 0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous 24 h, cible interne.
**Point source :** P10 pièce non retrouvée pour centre étranger ; nombre exhaustif de flux et voies non fourni.

## Règles d’utilisation

La valeur inconnue ne devient pas verte : source/horloge/point propre manquant⇒NON_MESURE, responsable nommé et escalade. Dénominateur absent ou non pertinent ne devient pas 0 %. La source doit pouvoir produire identifiants, date, périmètre et preuve de complétude.
K03 conserve typologie RIB/images et identifiant de perte dédupliqué ; les signalements P07 ne sont pas du numérateur avéré. K05 ne lit pas une fréquence de réplication comme âge garanti. K06 n’utilise pas les 12 h du test ordinaire comme RTO cyber sûr. K07 ne prétend pas M01 installé. K08 suit absence de preuve de clôture, pas exploitation avérée.
Les seuils opérationnels K09 sur mobile/portail/GED sont des alarmes proposées, pas les tolérances P14. K05 suit 15/30/120 min d’objectif puis 30/60/240 min de tolérance par service. Ces objectifs ne sont pas des capacités actuellement démontrées.
Un lot installé ou un exercice tenu est un jalon ; la durée réelle de reprise, l’état d’une copie et les défauts encore ouverts sont des indicateurs de risque. Recalibrer seuils et charge après validation des données, sans les relever pour masquer un dépassement.
