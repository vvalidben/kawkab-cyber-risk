# Audit contradictoire et validation — Sprint 8

Date : 19 décembre 2026. Faits arrêtés au 30 novembre 2026. Le barème sert à vérifier la complétude ; **aucune note obtenue ou prédite**.

## Revue du barème

| Critère | Points du barème | Couverture vérifiable | Réserve substantielle |
|---|---:|---|---|
| Contexte | 2 | Principales1–5, processus/actifs/parties prenantes ; source21slides | Cas académique, pas audit de terrain |
| Identification | 3 | R01–R12, P01–P15/I01–I05, fiches A05–A16 et matrice de preuve | Rapports techniques détaillés manquants ; frontières explicites, pas douze pertes indépendantes |
| Analyse | 4 | V/I six dimensions, trois points, confiance, ALE/SLE/ARO, 200000 tirages par risque, sensibilités | Paramètres C ; pas validation empirique ou total financier du portefeuille |
| Évaluation | 3 | Priorités, planchers I4/I5, critères figés, DP1/DP2, cibles conditionnelles | Règles internes proposées ; produit ordinal, pas euro ni moyenne de gravité |
| Traitement et PRA cyber | 4 | PA sept lots, 2120kMAD, dépendances/roadmap, tests, RC00–RC11 et dix écarts de reprise | M10 hors PA ; ressources non chiffrées ; reprise saine non prouvée |
| Acceptation | 1 | ACC-R01–R12, autorité proposée, conditions/durée, aucun signataire fictif | Mandats réels non fournis, aucune acceptation effective |
| Communication, surveillance, revue | 1 | Messages/notifications, dix KRI avec formule/source/seuil/action et règles de révision | Collecte non déployée ; donnée inconnue jamais verte |
| Soutenance et maîtrise individuelle | 2 | 22 principales,20minutes,4×5minutes,24 questions et répétition croisée | La maîtrise des personnes ne peut être prouvée par un fichier ; répétition réelle non effectuée |
| Total du barème | **20** | Huit critères examinés | Aucun score de soutenance promis |

## Traçabilité et examen de fond

La chaîne complète pour les douze risques est fournie en JSON et CSV dans `results/sprint8/traceability_chain.*` : diapositives sources → P/I → scénario → inhérent/actuel → rang → lots → coût/roadmap → cible → propriétaire/ACC → KRI. Les coûts associés à plusieurs risques **ne sont pas additionnables** : chaque lot n’est facturé qu’une fois au portefeuille. Pour R12, M04/M12 sont des prérequis financés sans crédit chiffré ; M02/M07/M09 portent le crédit conditionnel de vraisemblance.

La revue des scénarios distingue : lecture portail R01, chiffrement cœur R02, abus privilégié R03, indisponibilité par exploitation technique R04, fraude RIB R05, autorisation inter-banques R06, publication GED R07, réutilisation par tiers R08, saturation mobile R09, fausse image R10, défaillance d’un tiers R11, puis branche de reprise compromise R12. Des causes/contrôles sont partagés ; les conséquences et frontières sont précisées, et les pertes hybrides sont attribuées une seule fois. R12 n’a pas d’ALE indépendante.

Les cotes ont été recalculées à chaque borne : V selon probabilité annuelle, I maximum des six dimensions, produit ordinal, planchers d’impact et circuit selon borne haute. Les critères n’ont pas été déplacés pour favoriser le portefeuille. Les contrôles observés restent reconnus ; aucune nouvelle capacité financée seulement sur le papier n’est devenue contrôle actuel. Cibles : impact conservé, effet V conditionnel, tests et portes préalables, échec ramenant à l’actuel.

Les dépendances des29jalons sont sans cycle ni dépendance postérieure à l’échéance du jalon ; l’ordre précis intra-mois reste à planifier. Les13capacités de reprise ne sont jamais marquées « restauration sûre vérifiée ». Le test source12h/perte1h est distingué de la tolérance déclaration8h/30min ; le mobile est hors test. Aucun environnement propre, clé indépendante ou rejeu15min n’est présumé acquis. STOP/escalade est maintenu si confiance insuffisante, même en dépassement métier.

## Défauts réparés

| ID | Constat de l’examinateur | Réparation / vérification |
|---|---|---|
| F8-01 | Anciens commentaires R01/R07 créditaient encore une baisse actuelle retirée au Sprint5 | Registre, ledger et notes alignés sur scores conservés ; hypothèses historiques archivées |
| F8-02 | Commentaire R05 conservait90% alors que le modèle courant donne99,9918% | Hypothèse alignée, C/V5 inchangés ; recalcul indépendant |
| F8-03 | Ancien lien circulaire bloqué, renvoi J06 à l’ancienne page41 | PDF officiel incluant2023 rouvert ; art.93 page46PDF, imprimée45 inspectée ; registre et notes corrigés |
| F8-04 | Date générale arabe de l’arrêté cloud non confirmée | Éditions arabe/française BO7432 du21/08/2025 relues ; repère24mois21/08/2027 conditionnel, pas échéance Kawkab présumée |
| F8-05 | Couleurs de matrice sans légende explicite ; certaines cellules chargées | Légende native ajoutée, IDs sur deux lignes ; rendu réinspecté |
| F8-06 | Étiquettes0,0% de classes rares pouvant signifier zéro | Arrondi expliqué près des graphiques et comptes exacts dans les notes ; données incorporées inchangées |
| F8-07 | Table PRA initiale et statuts catalogue trop verbeux | Texte projeté raccourci, détail intégral conservé dans les notes et données |
| F8-09 | Unité de la sensibilité non visible et synthèse au présent ambiguë | ALE en kMAD/an ajoutée ; réduction visée distinguée d’une réduction réalisée |
| F8-08 | Défense insuffisante des choix de prior/dispersion et des moyens non financés | Banque portée à24questions, contre-arguments et répétition croisée ajoutés aux notes et guide oral |

## Recalcul effectué et nature des résultats

Commande effectivement exécutée : `python -X utf8 models/financial_models.py --output results/sprint8/reproduction`, Python3.14.7. Deux simulations centrales de200000années et13variantes de50000. Huit sorties comparées octet pour octet aux fichiers d’origine : identiques. Le recalcul indépendant vérifie fréquence, gravité, ALE, unité MAD/kMAD, moyenne, médiane, P90/P95/P99 type7, masse à zéro et déduplication. Détails : `reproduction_check.json` et `numerical_traceability_audit.json`.

| Sortie vérifiée pour le modèle fourni | R02 | R05 |
|---|---:|---:|
| SLE analytique, kMAD/événement | 5640,000 | 42,381 |
| ARO, événements/an | 0,454835 | 12,800000 |
| ALE analytique, kMAD/an | 2565,271 | 542,476 |
| P95 simulé, kMAD/an | 14115,7 | 979,3 |

Budget recalculé : catalogue3670kMAD ; PA2120 ; plafond2200 ; marge80 ; PA+M10=2270 ; dépassement minimal70 si marge libre. U01–U05 restent `null`, jamais zéro. Aucun total de portefeuille, ALE cible, ROI garanti ou montant d’amende inventé. L’égalité de reproduction vérifie un calcul **sous hypothèses**, pas la probabilité future réelle.

## Droit et limites matérielles

La [revue juridique](../../analysis/revue_juridique_sprint8.md) consigne douze sources officielles complémentaires, dispositions, publications, effet et limites de champ. L’instruction ACAPS a été relue sur ses six pages rendues. Les textes matériels ont été rouverts ; l’ancien lien de circulaire a été remplacé. Pour DNSSI, le contrôle Sprint8 porte sur la page officielle et le champ, sans prétendre relire les contrôles techniques du PDF scanné. Les échecs TLS de certains téléchargements directs sont conservés ; contenu officiel lu par outil web, sans désactivation TLS. **Statut : vérification ciblée avec réserves**, pas validation juridique générale « passée ».

Restent non établis : statut public/IIV/opérateur et notifications individuelles de Kawkab, classification sensible, dates des recours cloud, contrats complets et formalités CNDP ; consolidation exhaustive à novembre2026 ; dates d’effet propres à certaines dispositions anciennes. Les orientations SBR ne sont pas comptées comme obligation autonome. Absence de document dans le cas ne prouve pas infraction.

Les autres limites sont matérielles : hypothèses de fréquence/gravité/population/efficacité C, moyens et récurrence non chiffrés, délégations non fournies, aucun achat/déploiement/restauration/exercice/notification/acceptation réellement exécuté. La compatibilité GoogleSlides n’a pas été testée. La maîtrise individuelle effective et les20minutes en situation réelle demandent une répétition humaine ; seuls l’allocation et le contenu sont vérifiables dans ce sprint.

## Preuves de clôture

Consulter `results/validation_sprint8.json/.md`, `results/sprint8/visual_review.json`, `results/sprint8/geometry_audit.json`, `results/sprint8/editability_check.json` et le manifeste du dossier complet. Ces relevés sont écrits après vérification du fichier réellement sauvegardé. Les fichiers temporaires, copies d’essai et rendus privés restent hors de `deliverables/`.
