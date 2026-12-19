# Évaluation et décision de qualité — Sprint 5

**DP1 : assez étayé pour recommander un portefeuille conditionnel ; insuffisant pour accepter les risques ou certifier leurs fréquences/impacts.** Réparations effectuées avant sélection, sans changer les critères v1. Aucune consultation effective ou signature n’est prétendue.

## Réparations avant arbitrage

| ID | Sujet | Réparation / effet |
|---|---|---|
| IR01 | Crédit de probabilité non calibré au Sprint 3 | Révision Sprint 5 : contrôle constaté mais aucune ampleur de réduction annuelle démontrée. Retrait du crédit numérique de jugement ; valeurs de travail de l’inhérent conservées par prudence, non preuve d’absence d’effet. Le mot de passe existe, sans efficacité mesurée contre secrets volés et comptes partagés. Score 12→15. |
| IR02 | Crédit de probabilité non calibré au Sprint 3 | Révision Sprint 5 : contrôle constaté mais aucune ampleur de réduction annuelle démontrée. Retrait du crédit numérique de jugement ; valeurs de travail de l’inhérent conservées par prudence, non preuve d’absence d’effet. La correction ferme le seul espace connu ; elle ne mesure pas la récurrence des erreurs sur l’ensemble de la GED. Score 12→16. |
| IR03 | P annuel du registre90 % incompatible avec le point de modèle financier99,9918 % | Révision Sprint 5 : point central aligné sur le Gamma-Poisson du Sprint 4, sous stationnarité et prior subjectif. Ce n’est pas une mesure empirique de 99,9918 %. Bas60 % conservé comme scénario de rupture de régime ; haut99,9999 % de précaution. Plage non statistique, V5 central inchangé. Score 15→15. |
| IR04 | Horizon cible après déploiement confondu avec horizon actuel | Actuel :01/12/2026–30/11/2027. Cible : douze mois après vérification de la configuration fin M12, date dépendant deT0 non fixé. Même échelle annuelle, pas le même calendrier ni une réduction de l’exposition pendant toute l’année 1. |
| IR05 | Niveau réputation5 exige plus qu’une durée>90 jours | La borne haute n’est retenue que sous hypothèse de défiance>90 jours ET départs/ruptures menaçant structurellement les services ; aucun tel fait établi. |
| IR06 | Audit de tiers M12 confondu avec audit cyber indépendant J12 | M12 n’inclut pas automatiquement l’audit indépendant triennal. Dates/accord éventuel et devis à obtenir, coût non renseigné ; aucune échéance inventée. |

R01 : V5/I3/S15 ; R07 : V4/I4/S16. Cinq risques actuels Critiques et sept Élevés après correction, contre quatre/huit auparavant. Les douze sont désormais de confiance globale C ; le fait des 14 fraudes ne perd pas sa qualité de fait, seule la projection annuelle chiffrée est requalifiée.

## Évaluation de chaque risque

| Priorité | Risque | Actuel central | Borne haute | Disposition | Autorité provisoire |
|---:|---|---|---|---|---|
| 1 | R06 — Lecture inter-banques via l’autorisation défaillante des API | V4/I4/S16 — Critique | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 2 | R07 — Nouvelle exposition publique d’un espace GED cloud | V4/I4/S16 — Critique | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 3 | R12 — Compromission des copies et de l’identité de reprise | V3/I5/S15 — Critique | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 4 | R02 — Rançongiciel sur le cœur métier à Casablanca | V3/I5/S15 — Critique | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 5 | R04 — Panne du cœur par exploitation d’un correctif critique en retard | V3/I5/S15 — Critique | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 6 | R01 — Consultation illicite par un compte intermédiaire compromis | V5/I3/S15 — Élevé | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 7 | R05 — Détournement d’un paiement par changement frauduleux de RIB | V5/I3/S15 — Élevé | Élevé | Réduction financée et exposition restante à escalader | DG sous délégation Conseil |
| 8 | R08 — Réutilisation indue de données par le centre d’appels étranger | V3/I4/S12 — Élevé | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 9 | R03 — Altération de garanties via un accès privilégié éditeur | V3/I4/S12 — Élevé | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 10 | R11 — Panne du fournisseur cloud ou d’une dépendance d’accès | V3/I4/S12 — Élevé | Critique | Réduction financée et exposition restante à escalader | Conseil |
| 11 | R09 — Saturation malveillante du service mobile | V4/I3/S12 — Élevé | Critique | Réduction différée non financée ; maintien temporaire à demander ou évitement ciblé à instruire | Conseil |
| 12 | R10 — Indemnisation d’un faux sinistre à partir d’images manipulées | V4/I3/S12 — Élevé | Élevé | Réduction différée non financée ; maintien temporaire à demander ou évitement ciblé à instruire | DG sous délégation Conseil |

**Acceptables ordinairement : aucun. Traitement et escalade : les douze.** Le circuit suit la borne haute et le droit, pas le seul score central. La priorité numérique conserve bande/score/urgence de vérification juridique/dépendance/ID. Les actions rapides comme M03 peuvent démarrer en parallèle ; ce classement n’est pas un ordre de dépenses ni une ALE.

BornesCritiques : DG/RSSI immédiatement, saisine Conseil sous24 h, exception temporaire licite<=30 jours, revue<=7 jours et suivi quotidien selon cadre proposé. Bornes Élevées R05/R10 : DG sous2 jours ouvrés, maintien<=90 jours, revue<=30 jours, comité/Conseil informé sous10 jours ouvrés. D est une vraie signature à obtenir ; pas d’accord implicite ou de dérogation12 mois par ce plan.

## Preuves manquantes et suite d’analyse

| ID | Sources | Responsable proposé | Pièce / analyse | Jalon | Effet bloquant |
|---|---|---|---|---|---|
| E01 | P01, P02, I05 | RSSI/Distribution | Couverture réelle, sessions, MFA et comptes partagés ; tests T-M02 | M02-02 | Bloque crédit cible/acceptation, pas la conception du lot |
| E02 | P05 | DSI/éditeur | CVE/exposition, preuves des 8 correctifs cœur et droits éditeur | M04-01 | Bloque choix de changement précis et contrôle de sécurité, urgence à qualifier |
| E03 | P06 | DSI/API/banques | Rapport de test et retest de toutes autorisations, population exposable | M05-03 | Bloque clôture R06 et tout crédit cible |
| E04 | P04, I04, P09 | DSI/cloud/Sinistres | Tous espaces, personnes distinctes, sensibilité, journaux et revues ; consultation non établie | M07-01 | Bloque confiance sur impact et crédit de couverture |
| E05 | P08, P10 | Conformité/juridique | Pays, flux, récépissés/voies CNDP, contrats et champ exact SI du centre | M12-01 | Bloque acceptation de la pratique dépendante, pas constat automatique d’illégalité |
| E06 | P11, P12, P13, P14 | DSI/PRA et métiers | Suppression adverse, copie propre, identité isolée, temps/RPO, IAM/DNS et mobile ; pas seulement bascule | M09-03 | Bloque baisse d’impact, acceptation et preuve de reprise métier |
| E07 | I02, P03, P07 | Sinistres/antifraude/Finance | Dates/montants et regroupements des 14 cas, voies inconnues, opportunités, fraude image payée | M03-01 | Bloque rendement financier/efficacité et baisse V de R05/R10 |
| E08 | P09, P13, P15 | Audit interne/Conseil | Date/cycle audit indépendant, transmission et devis si besoin ; ressources et engagements récurrents | G02 | Bloque déclaration de budget complet et engagement si obligations à échéance non financées |
| E09 | P15 | DG/crise/conformité | Procédure communication, contacts, autorités, modalités/délais applicables ; exercice M10 non financé | G03 | Bloque déclaration de préparation crise complète et éventuelle baisse I |
| E10 | P09, I03 | DSI/achats/métiers | Capacité SOC hors lots, disponibilité cloud/mobile, SLA, profils de coût et fenêtres d’ouverture | G00 | Bloque garantie de capacité, RTO et respect effectif des fenêtres |

## Décisions pouvant avancer

- Recommandation et comparaison de lots catalogue sans réduction arbitraire de prix
- Collecte des pièces et conception des contrôles ciblant des conditions directement observées
- Préparation du phasage, critères de réception et demandes de ressources, sous visas G00/G02

## Décisions suspendues / à escalader

- Engagement contractuel si capacité, scope, coûts légaux et obligations à échéance non financés
- Acceptation ordinaire, déclaration de conformité ou baisse effective de l’actuel
- Réduction financière garantie, promesse deRTO ou remise à zéro des risques après achat
- Maintien d’une pratique dont la licéité demeure non établie sans instruction et décision de l’autorité

Les plages TR de cible sont des hypothèses de conception, sans preuve de taux d’efficacité. Si elles ne peuvent être bornées par les propriétaires, laisser indéterminé lors de la décision réelle. L’achat seul ne prouve jamais la baisse de risque.
