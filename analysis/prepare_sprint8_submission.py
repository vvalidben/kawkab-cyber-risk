"""Préparation documentaire de la soutenance et de l'audit, avant validation finale."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'deliverables/soumission_finale';OUT.mkdir(exist_ok=True)
spec=json.loads((ROOT/'slides/deck_content.json').read_text(encoding='utf-8'))
original=(ROOT/'results/historique/avant_sprint8/deliverables/Preparation_orale_Kawkab.md').read_text(encoding='utf-8')
extra=[
('Pourquoi une forme Gamma de 4 pour R02 ?', 'C’est une hypothèse de dispersion, pas un paramètre estimé sur des incidents comparables. Elle permet une hétérogénéité annuelle de fréquence. Le p=35 % est lui-même un jugement C ; la sensibilité explicite la dépendance à ces choix. Nous demanderions une série d’incidents, des expositions et l’avis métier avant calibrage. Ne pas présenter une simulation précise comme une fréquence prouvée.', 'A37–A44 ; data/financial_model_inputs.json'),
('Pourquoi un prior fraude Gamma(2 ; 0,25) ?', 'Le prior est un choix de modèle, non une preuve du cas. Après 14 cas sur un an, la moyenne du taux devient (2+14)/(0,25+1)=12,8. Le taux n’est pas remplacé par la probabilité d’au moins un cas. Revoir prior, stabilité de processus et gravité avec davantage d’historique ; confiance C.', '11–12 ; A38, A43–A44'),
('200 000 tirages rendent-ils le modèle fiable ?', 'Ils réduisent l’erreur d’échantillonnage Monte Carlo pour ce modèle. Ils ne corrigent ni biais d’entrée, ni événement oublié, ni dépendance erronée. La reproduction binaire et le recalcul des percentiles prouvent le fonctionnement du calcul ; ils ne valident pas empiriquement le risque.', 'results/sprint8/reproduction_check.json ; A39–A44'),
('Le P95 est-il une exigence de capital ou une perte maximale ?', 'Non. C’est le quantile empirique annuel du modèle courant, calculé par interpolation type7 avec position (n−1)p. Environ 5 % des années simulées le dépassent ; le maximum simulé n’est pas un plafond réel. Aucun calcul de solvabilité réglementaire ou total multi-risques n’est fourni.', '12 ; A39–A42 ; models/financial_models.py'),
('Pourquoi ne pas additionner R02 et R05 ou les bornes hautes ?', 'Aucun modèle conjoint de dépendance n’est établi. R12 est une branche de R02 ; R05/R10 peuvent concerner le même paiement, à attribuer une seule fois. Les bornes hautes sont des cas de travail cohérents, pas un intervalle statistique ni une somme de pertes indépendantes. Un portefeuille financier demanderait une règle d’événements et de dépendance explicite.', '08,11 ; fiches R02/R05/R10/R12 ; A44'),
('M03 finance la fraude mais R05 reste V5 : est-ce inutile ?', 'Une baisse conditionnelle de la probabilité peut rester dans la même classe annuelle V5, surtout avec plusieurs cas possibles. L’absence de changement ordinal ne prouve pas absence d’intérêt. Le taux d’efficacité et l’ALE résiduelle ne sont pas estimés faute de tests. Tous canaux, indépendance des validateurs et contournements doivent être éprouvés.', 'R05 A09 ; T-M03 ; 18'),
('Les planchers I4/I5 viennent-ils d’ISO ?', 'Ce sont les règles de décision internes proposées et figées dans scoring_framework.json. ISO27005 et NIST fournissent une démarche, pas ces seuils chiffrés. Le maximum des six dimensions et les planchers empêchent une dilution de gravité. S=V×I est ordinal : ni montant ni métrique à sommer.', '05,13 ; A03–A04 ; data/scoring_framework.json'),
('Ajouter 70 kMAD règle-t-il le PRA ?', '70 est seulement le dépassement minimal de PA+M10=2 270 par rapport au plafond2 200 si toute marge80 est disponible. Le coût M10 est150. Ce calcul ne finance pas nécessairement environnement propre, ressources internes, audit indépendant, régularisation et récurrence ; U01–U05 restent non chiffrés. Un devis et un arbitrage sont requis.', '15–17 ; A45–A48, A51 ; data/treatment_budget.json'),
('Comment promettre un RPO de 15 minutes avec réplication de 30 ?', 'Nous ne le promettons pas : 15 minutes est un objectif proposé pour la déclaration. La réplication30 min n’est ni indépendante d’une corruption ni suffisante. Un point propre indépendant et un rejeu transactionnel cohérent, dédupliqué et testé sont nécessaires. Le coût et la capacité restent à établir ; sans preuve, DP2 reste négatif.', '17 ; A49–A53 ; GR04, K05'),
('Faut-il reconnecter quand les 8 heures sont dépassées ?', 'Le dépassement métier déclenche escalade et moyens alternatifs, pas suppression d’une porte de confiance. Sans copie propre, identités sûres et validation de cohérence, STOP. La DG et les métiers arbitrent la continuité dégradée et ses impacts ; le RSSI/DSI documente les objections et preuves. Une reconnexion dangereuse ne devient pas acceptable parce que le chronomètre expire.', '17,19 ; A49–A53 ; RC05–RC10'),
('L’assurance figure dans le décret : Kawkab est-elle IIV ?', 'L’annexe du décret2-21-406 comprend assurances/prévoyance sociale avec ACAPS comme coordonnateur sectoriel. Cela ne démontre pas une désignation individuelle au sens de l’art.16 de la loi05-20. Le statut, les notifications et la classification sensibles doivent être obtenus par voie habilitée. Les obligations de l’instruction ACAPS restent examinées séparément.', '04,20 ; A31 ; results/sprint8/legal_verification.json'),
('La transition cloud jusqu’au 21 août 2027 autorise-t-elle tout ?', 'Non. La publication générale et française de l’arrêté3-17-25 est confirmée au 21/08/2025. Le repère24 mois de l’art.18 du décret2-24-921 vise certains recours existants dans son champ. Champ Kawkab, sensibilité et date du recours ne sont pas établis. L’art.17 impose ses propres conditions, et ce régime n’efface pas la loi05-20 ni les règles CNDP.', 'A33 ; art.17–19 décret ; BO7432 ; revue_juridique_sprint8.md'),
('Qui peut réellement accepter les risques et pour combien de temps ?', 'Le dossier propose Conseil pour les bornes hautes Critiques, DG pour Élevées, avec rétention temporaire proposée30/90 jours, conditions et échéance. Ce sont des règles internes proposées, pas des délégations réelles fournies par le cas. Aucun signataire ni date de décision n’est inventé. Le comité recommande et doit vérifier les mandats avant toute signature.', '19 ; A54–A55 ; ACC-R01–ACC-R12'),
('Un KRI sans donnée est-il au vert et chacun maîtrise-t-il le dossier ?', 'Un indicateur non mesuré est inconnu, pas vert. Collecte, dénominateur, fraîcheur et source fiable précèdent la couleur. Pour la maîtrise, le support permet une répétition croisée sur tous les thèmes ; aucun test réel des quatre personnes n’a été effectué par cet agent. Faire tirer au hasard risque, calcul, article et porte de reprise à chaque membre, puis vérifier la preuve.', '21 ; A56–A57 ; grille ci-dessous')]
oral=original+'\n## Banque complémentaire de contre-examen — Sprint 8\n\nCes quatorze questions complètent les dix premières. Pour les **10 minutes de questions**, choisir dix questions, environ une minute chacune ; ne pas lire toute la banque. Chaque réponse : conclusion20s, preuve25s, incertitude15s.\n\n'
for n,(q,a,ref) in enumerate(extra,11):oral+=f'### {n:02}. {q}\n\n{a}\n\nRepères : {ref}.\n\n'
oral+='''## Répétition croisée et participation

| Personne proposée | Parcours principal | Temps | Vérification hors de son bloc |
|---|---|---:|---|
| Consultant1 | Diapositives1–5 | 5:00 | Recalculer ALE R02, justifier RPO15 et trouver art.16 ACAPS |
| Consultant2 | Diapositives6–10 | 5:00 | Défendre PA/PB, art.43–44 et autorité ACC-R12 |
| Consultant3 | Diapositives11–16 | 5:00 | Expliquer P/I/scénarios, STOP reprise et KRI inconnu |
| Consultant4 | Diapositives17–22 | 5:00 | Recalculer R05, expliquer p/ARO, hypothèses et planchers |
| Total | Couverture incluse, annexes hors parcours | **20:00** | Chaque membre défend les douze risques et l’ensemble des décisions |

Pour chaque personne, vérifier cinq gestes sans lire sa propre séquence : retrouver la source, expliquer une hypothèse, refaire un calcul, qualifier une obligation, défendre une décision. Un autre membre contrôle la référence. Faire une réponse principale en45s puis un complément sourcé en15s, sans réponses simultanées. Les questions peuvent viser un membre au hasard. En cas de doute, indiquer la limite et ouvrir l’annexe exacte. Cette grille est une préparation ; aucune répétition ni évaluation individuelle effective n’est affirmée.
'''
oral=oral.replace('A38, A43–A44','A39, A43–A44').replace('A54–A55','A53–A54').replace('A56–A57','A55–A57')
(OUT/'Preparation_orale_et_QA.md').write_text(oral,encoding='utf-8')
audit='''# Audit contradictoire et validation — Sprint 8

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
'''
audit=audit.replace('A54–A55','A53–A54').replace('A56–A57','A55–A57')
audit=audit.replace('| F8-08 |', '| F8-09 | Unité de la sensibilité non visible et synthèse au présent ambiguë | ALE en kMAD/an ajoutée ; réduction visée distinguée d’une réduction réalisée |\n| F8-08 |')
(OUT/'Audit_et_validation_Sprint8.md').write_text(audit,encoding='utf-8')
print('Guide oral : 24 questions, 4×300 secondes. Audit contradictoire préparé sans note promise.')
