# Contexte de l’évaluation — version 1.0, Sprint 2

Établi le **18 décembre 2026**, avant toute cotation de scénario. Sources du cas : slides 02–08 et 11–20 ; registres P/I du Sprint 1. Le cadre constitue une proposition de consultants destinée au comité ; aucune validation par un organe de Kawkab n’est supposée.

## Dates et horizon

- **État de référence et arrêté juridique : 30 novembre 2026.** Les faits et mesures sont ceux établis à cette date. Une cible future ne modifie pas rétroactivement l’état actuel.
- **Horizon probabiliste : les douze mois suivant cet arrêté**, soit du 1er décembre 2026 au 30 novembre 2027. Convention H15 : une fenêtre fixe rend les cotations comparables ; elle ne prouve aucun événement après l’arrêté.
- **Plan de traitement : M1–M12 après lancement approuvé**, date réelle inconnue. Si son lancement diffère de décembre 2026, préciser le décalage et mettre à jour les projections, pas les faits historiques.
- **Recherche : 18 décembre 2026.** Un texte consulté à cette date est retenu seulement s’il était applicable à l’arrêté. Une date de dépôt sur un site n’est pas une date d’entrée en vigueur. Les changements postérieurs restent en veille et ne sont pas appliqués au cas.

## Objectifs métier

| Objectif | Manifestation attendue | Fondement |
|---|---|---|
| Recevoir et instruire les sinistres | Préserver l’accès aux déclarations et aux pièces, notamment pour les dossiers urgents | Source 03 ; P14 |
| Régler au bon bénéficiaire | Intégrité du RIB, du bénéficiaire, de la validation et du virement | P03, P08 ; I02 |
| Émettre et consulter les contrats | Disponibilité des fonctions de distribution et séparation des accès partenaires | Sources 02–04 ; P06 ; I05 |
| Préserver la confiance et les droits des assurés | Accès légitime aux données et protection contre exposition, altération et perte | P04, P10 ; I04–I05 |
| Maîtriser la fraude utilisant le SI | Contrôles traçables, sans assimiler déclarations suspectes et fraude établie | P07 ; I02 |
| Reprendre après compromission | Rétablissement sain et vérifié, au-delà de la simple bascule technique | P11–P15 |
| Rendre les décisions auditables | Critères communs, propriétaires, obligations et exceptions documentées | Sources 12–19 ; registre juridique |

Les tolérances déclarées sont conservées : déclaration 8 h / perte 30 min ; règlements 24 h / perte 1 h ; émission 48 h / perte 4 h (P14). Ce sont des références métier, pas des RTO/RPO définitivement approuvés. La bascule testée du progiciel en 12 h avec perte 1 h (P13) ne constitue pas une démonstration de restauration saine après attaque. Les besoins des services non chiffrés restent à valider ; aucun délai n’est inventé comme fait.

## Périmètre

Inclus : services de déclaration, gestion et règlement de sinistres ; émission/gestion opérationnelle des contrats ; application mobile ; portail de 420 intermédiaires ; trois API bancaires partenaires et passerelle/WAF ; bases assurés ; GED cloud ; identité et accès privilégiés ; postes/serveurs et accès externes ; sauvegardes, réplication et sites Casablanca/Rabat ; éditeur, centre d’appels, SOC, hébergeur et autres dépendances identifiées ; fraude exploitant le SI.

Exclus : risques actuariels de sélection et tarification, sinistralité technique de souscription et risques de placements/investissements. Les opérations et données informatiques qui supportent les contrats restent incluses. La cybersécurité des prestataires est étudiée au niveau de ses effets sur Kawkab et des garanties attendues, sans prétendre auditer leurs infrastructures entières.

Budget additionnel de traitement année 1 : **2 200 kMAD = 2 200 000 MAD**. Catalogue non retenu : 3 670 kMAD ; écart 1 470 kMAD. Aucun financement de mesure n’est décidé au Sprint 2. Aucun arrêt planifié pendant l’ouverture des agences et du centre d’appels ; les horaires réels et fenêtres autorisées devront être obtenus avant la planification.

## Parties prenantes et propriétaires proposés

Les directions sinistres, distribution, DSI, RSSI, risques, conformité et antifraude sont mentionnées dans le cas. Les titulaires, délégations et organigrammes détaillés ne sont pas fournis. Les rattachements ci-dessous sont des **propositions H16**, pas des nominations effectives.

| Partie prenante | Contribution / intérêt | Responsabilité proposée |
|---|---|---|
| Comité des risques | Mandat, arbitrages et suivi des écarts | Examen et recommandation ; décision uniquement si délégation écrite du Conseil |
| Conseil d’administration ou de surveillance | Appétence, stratégie et politique cyber | Adoption du cadre et surveillance ; organe exact à confirmer |
| DG ou directoire | Exécution, moyens et continuité | Autorité déléguée d’acceptation selon le cadre ; sponsor des risques transversaux |
| Direction sinistres | Déclarations, instruction, bénéficiaires et règlements | Propriétaire métier SV01, SV02 et pièces sinistres de SV05 |
| Direction distribution | Contrats, canaux, intermédiaires et relation client | Propriétaire SV03/SV04 ; propriétaire des pièces contractuelles de SV05 |
| Direction antifraude | Investigation et qualité des contrôles | Propriétaire SV06 ; consultation obligatoire sur les scénarios de fraude |
| Direction risques | Cohérence, appétence, agrégation et contestation | Garant de méthode et suivi des acceptations ; ne se substitue pas au propriétaire |
| RSSI | Menaces, preuves, efficacité, incident et reprise sûre | Avis sécurité et coordination ; pas d’acceptation unilatérale d’un risque métier |
| DSI / exploitation | Inventaires, changements, tiers techniques et reprise | Propriétaires techniques des supports ; fourniture des preuves |
| Conformité / fonction juridique | Champ, formalités, contrats et notifications | Avis sur légalité ; vérification des exigences non dérogeables |
| Audit interne / commissaires aux comptes | Assurance indépendante | Vérifier le dispositif ; ne pas approuver leurs propres travaux de contrôle |
| Assurés / bénéficiaires | Accès aux prestations, intégrité des paiements, vie privée | Parties consultées par canaux métier, sans leur transférer l’acceptation du risque compagnie |
| Agents/courtiers et salariés | Continuité, accès et signalements | Consultation des besoins, règles de comptes et fenêtres de changement |
| Banques, centre d’appels, experts | Échanges et opérations déléguées | Consultation des droits, garanties, incidents et continuité |
| Hébergeur, éditeur, SOC, opérateurs réseau/OTP | Dépendances et niveaux de service | Exigences contractuelles et preuves ; pas de transfert automatique de responsabilité |
| CNDP / ACAPS / DGSSI selon champ | Contrôle et interlocuteurs compétents | Relations pilotées par conformité/DG/RSSI ; aucune saisine effectuée dans cet exercice |

Tout futur R01–R12 sera affecté à **un propriétaire métier principal**, avec contributeurs et propriétaires techniques séparés. Pour un incident touchant plusieurs services, le propriétaire du service au dommage dominant coordonne ; la DG arbitre si conflit. Il n’est pas désigné automatiquement propriétaire de tous les risques parce qu’il existe une dépendance partagée à la DSI.

Le Conseil fixe les orientations ; les limites numériques et délégations opérationnelles proposées sont détaillées dans `cadre_acceptation.md`. Les seuils de ce dossier ne sont pas imposés par ISO, NIST ou par un texte marocain.

## Validation et consultation à organiser

Avant utilisation décisionnelle : métiers valident les tolérances et le périmètre ; DSI confirme les supports et dépendances ; RSSI confronte les preuves et contrôles ; conformité vérifie l’applicabilité et les formalités ; risques vérifie les critères et les regroupements ; DG/Conseil adoptent la politique et les délégations. Les désaccords sont consignés avec avis, arbitre et date.

Pour le travail académique, la version 1.0 sert de **référence analyste fixée avant les cotations**. Une validation organisationnelle n’est pas prétendue réalisée. Si une modification ultérieure change un seuil ou une définition, versionner, motiver et recalculer l’ensemble des risques affectés ; ne pas adapter le barème pour favoriser une mesure.
