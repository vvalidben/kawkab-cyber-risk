# Compréhension du projet — fondation Sprint 1

Version du 18 décembre 2026. Référence principale : énoncé EMSI, 21 diapositives, arrêté au **30 novembre 2026** (source 05). Les données sont fictives (source 03). Les numéros cités ci-dessous désignent les **slides sources**, distinctes des 22 slides de réponse proposées.

## Mandat de conseil

Le comité des risques d’un assureur marocain mandate quatre consultants pour identifier, apprécier et hiérarchiser les risques cyber, puis proposer un traitement chiffré sur 12 mois. L’objectif métier est de protéger les services, les données et la confiance des assurés pendant la digitalisation des contrats et des sinistres (01–02). La restitution doit permettre au comité d’arbitrer les mesures, les écarts de reprise et les risques conservés sous conditions. Les consultants proposent ; les propriétaires et autorités compétentes décident (18).

Ce Sprint 1 constitue la fondation documentaire. Il ne définit ni cotations finales, ni pertes annuelles modélisées, ni mesures retenues, ni décisions d’acceptation.

## Contexte de l’assureur

Les données de la slide 03 décrivent :

- **1,1 million d’assurés**, dont **300 000 utilisateurs** de l’application mobile.
- Automobile : **55 % des primes** ; autres branches : santé collective, habitation et épargne. Ce pourcentage n’est ni une proportion d’assurés ni une exposition financière calculable sans autres données.
- **420 intermédiaires**, **900 salariés**, **trois banques partenaires** connectées via API.
- **1 200 déclarations de sinistres par jour** ; la formulation « dont 70 % de remboursements santé » est conservée telle quelle. Ne pas en déduire un volume payé sans préciser l’unité métier.
- Des pics automobiles après intempéries et des règlements par virement, dont certains urgents en santé et automobile.
- Production à **Casablanca**, secours à **Rabat** ; GED et application mobile chez un hébergeur cloud en **Europe**. Éditeur, centre d’appels et SOC sont des dépendances externes identifiées.

Le dessin fonctionnel et ses limites sont expliqués dans [architecture_dependances.md](architecture_dependances.md). Il ne fournit pas de topologie technique exploitable ni de garantie de sécurité.

## Périmètre et exclusions

Le périmètre inclut le progiciel contrats/sinistres, l’application mobile, le portail des agents et courtiers, les API bancassurance, les données assurés et la GED cloud, l’identité et les accès privilégiés, les sauvegardes et la reprise, les accès et services des prestataires, ainsi que la fraude exploitant le SI (02, 04–08).

Les risques de souscription assurantielle et de placements sont exclus (02). L’exploitation du progiciel, l’émission opérationnelle de contrats et l’intégrité des opérations restent dans le périmètre cyber ; les décisions actuarielles de sélection et de tarification ne deviennent pas des scénarios du registre. Cette distinction de travail devra être conservée dans la restitution.

Les services explicitement cités pour la continuité sont la déclaration de sinistres, les règlements et l’émission de contrats. P14 donne des tolérances déclarées, pas une capacité de reprise démontrée :

| Service | Interruption maximale déclarée | Perte de données tolérée | Source |
|---|---:|---:|---|
| Déclaration de sinistre | 8 h | 30 min | P14, 07 |
| Règlements | 24 h | 1 h | P14, 07 |
| Émission de contrats | 48 h | 4 h | P14, 07 |

P13 rapporte une bascule du progiciel en 12 h avec perte mesurée de 1 h en mars 2026 ; la GED a été testée par l’hébergeur et l’application mobile était hors test. Ces observations devront être comparées aux objectifs service par service, sans conclure à une reprise sûre après compromission ni assimiler réplication et sauvegarde (07).

## Parties prenantes

| Acteur | Rôle établi par le cas ou consultation à prévoir | Source / qualification |
|---|---|---|
| Comité des risques | Commanditaire et destinataire des arbitrages | 02 ; autorités exactes à formaliser |
| Direction et fonction risques | Décisions et gouvernance à préciser ; pas de délégation inventée | 02–03, 13, 18 |
| Directions sinistres et antifraude | Règlements, bénéficiaires, tolérances et contrôle des signalements | 03, P03, P07, P14 |
| Distribution, agents et courtiers | Accès au portail, continuité des agences, comptes partagés | 03, P01–P02, I01, I05 |
| DSI et exploitation | Progiciel, cloud, annuaire, correctifs, sauvegardes et reprise | 03–07 |
| RSSI et SOC externalisé | Sécurité et supervision ; couverture des logs limitée par P09 | 03, P09 |
| Conformité | Formalités, transferts, contrats et recherche d’obligations | 03, P10, 11 |
| Assurés | Données, application, déclaration et règlement de sinistres | 03–04, I02–I04 |
| Trois banques partenaires | API et séparation des consultations | 03, P06 |
| Hébergeur cloud, éditeur, centre d’appels, experts | Chaînes de service et accès externes | 03–04, P05, P08, P11–P13 |
| CNDP, ACAPS et DGSSI | Organismes à investiguer pour déterminer le cadre applicable | 11 ; compétences, obligations et procédures exactes non encore vérifiées |

Les responsabilités ci-dessus n’attribuent pas encore les R01–R12. Les propriétaires métier, autorités d’acceptation et modalités de consultation seront proposés dans les sprints d’analyse, puis soumis aux décideurs fictifs.

## Budget et contraintes opérationnelles

L’enveloppe **additionnelle année 1** est **2,2 MMAD = 2 200 kMAD = 2 200 000 MAD** (02, 10). Les douze mesures candidates sont des estimations pédagogiques **CAPEX + OPEX de l’année 1**. Leur total recalculé indépendamment est **3 670 kMAD**, soit **1 470 kMAD** au-dessus de l’enveloppe. Ce total n’est pas un plan d’achat ; aucune mesure n’est sélectionnée dans ce sprint.

Les interventions ne doivent occasionner **aucune interruption planifiée pendant les heures d’ouverture des agences ou du centre d’appels** (02). Les horaires ne sont pas fournis. Le futur calendrier devra prévoir des fenêtres approuvées hors ouverture, les dépendances et le retour arrière, sans inventer une plage horaire. L’année 1 et les mois M1–M12 ne sont pas ancrés sur une date de lancement inexistante.

Tous les montants, unités, précautions et coûts sont repris dans [donnees_financieres_catalogue.md](donnees_financieres_catalogue.md). Le budget des contrôles partagés sera compté une fois ; les coûts de l’indisponibilité centrale ne devront pas être additionnés aux mêmes pertes des canaux.

## Travail d’analyse attendu après la fondation

Les sources 11–19 demandent une démarche unique ISO/IEC 27005:2022, avec NIST SP 800-30 Rev. 1 en soutien à l’identification et à l’analyse. La communication, la consultation, la surveillance et la revue accompagnent toutes les étapes. Deux décisions doivent être explicites : qualité satisfaisante de l’appréciation, puis acceptabilité du risque résiduel.

Les travaux attendus sont :

1. Contexte, services, actifs, dépendances, besoins C/I/D, parties prenantes et horizon de 12 mois.
2. Au moins quatre obligations marocaines pertinentes étayées par textes officiels et articles/dispositions précis. Investiguer 09-08/CNDP, assurance/ACAPS et le champ conditionnel 05-20/DNSSI/décret 2-24-921. Aucun statut IIV n’est fourni. La slide 11 est une piste de recherche, pas une vérification juridique.
3. Critères V/I de 1 à 5, dimensions d’impact, agrégation, niveau de risque, seuils, autorités et escalades.
4. **Douze scénarios distincts R01–R12** : menace, événement, vulnérabilité/condition, actif, conséquence et traçabilité P/I. L’énoncé permet 10–12 ; le master prompt impose ici 12, ce qui respecte l’intervalle.
5. États inhérent et actuel séparés, crédit des contrôles limité aux preuves ; V et I justifiés séparément avec confiance A/B/C et incertitude.
6. Deux quantifications SLE/ARO/ALE et au moins une simulation Monte-Carlo reproductible ; moyenne, percentile, hypothèses et sensibilité. Ne pas convertir un score ordinal en MAD ou fabriquer une amende.
7. Matrices, classement, comparaison aux seuils et décision explicite sur la qualité de l’appréciation, avec itérations si nécessaire.
8. Options de réduction, évitement, partage et maintien ; mesures retenues/écartées, coûts, responsables, échéances, dépendances et preuves d’efficacité.
9. PRA cyber pour un scénario majeur du registre : RTO/RPO justifiés, dépendances, ordre, restauration saine et tests.
10. Résiduels cibles estimés et acceptations proposées sous conditions, avec propriétaires, autorités et date de revue ; aucun contrôle cible présenté comme déjà réalisé.
11. Communication/consultation, KRI avec seuils, sources, fréquence, responsables et réaction, puis revue périodique et déclencheurs.

Le cadre juridique devra être apprécié à l’arrêté du 30 novembre 2026. La date de recherche doit rester distincte des dates de publication et d’effet des textes. L’hébergement européen seul ne suffira pas à déclarer le RGPD applicable. Ces précautions reprennent les consignes ; aucune conclusion juridique n’est prise dans le Sprint 1.

## Livrables, présentation et annexes

Un seul support final, en français professionnel, comprendra **22 diapositives principales hors annexes** (20). Le PowerPoint source n’est pas ce gabarit : il contient 21 diapositives d’énoncé. En l’absence de modèle officiel joint, la structure est une **proposition**, alignée sur les 22 intitulés du Sprint 1. Aucune présentation n’est produite maintenant.

Les registres complets, calculs, paramètres et script de simulation, sources juridiques détaillées et explications techniques iront dans les annexes et les fichiers reproductibles associés. Aucun rapport Word, aucune application, aucun site ou tableau de bord ne fait partie de la mission.

La soutenance dure **20 minutes**, suivies de **10 minutes de questions**. Les quatre membres doivent intervenir et chacun doit pouvoir défendre l’intégralité du projet. L’allocation provisoire prévue est de cinq minutes par voix, sans noms de personnes inventés. La synthèse sera rédigée après les résultats ; les supports de questions et notes de défense viendront au sprint de restitution.

## Barème original

Transcription de la slide 21, total recompté : **20 points**.

| Critère | Points | Attendu exact |
|---|---:|---|
| Établissement du contexte | 2 | Périmètre, critères, réglementation et acceptabilité |
| Identification | 3 | Actifs, dépendances, scénarios et traçabilité |
| Analyse | 4 | Cotations, preuves, confiance et quantification |
| Évaluation | 3 | Comparaison, priorités et décision de poursuivre |
| Traitement et PRA cyber | 4 | Mesures, budget, reprise, risques résiduels cibles |
| Acceptation | 1 | Propriétaires, conditions, arbitrages |
| Communication, surveillance et revue | 1 | Consultation, KRI et déclencheurs de revue |
| Soutenance et maîtrise individuelle | 2 | Clarté, argumentation et maîtrise des quatre membres |

La conformité est intégrée au contexte, à l’évaluation et au traitement ; le barème n’en fait pas une rubrique autonome. La démarche et la cohérence des décisions sont explicitement valorisées, au-delà du remplissage de tableaux.

## Lacunes conservées sans invention

Le registre des hypothèses et les questions P/I recensent : horaires, pays et contrats, détails des journaux/rapports/tests, périmètre des sauvegardes, efficacité réelle des contrôles, situation des formalités CNDP et statut IIV/SIS, unité « dossier », dates exactes des incidents et fréquences futures. Aucun de ces manques n’empêche la fondation documentaire ; ils devront être traités explicitement dans les analyses suivantes.
