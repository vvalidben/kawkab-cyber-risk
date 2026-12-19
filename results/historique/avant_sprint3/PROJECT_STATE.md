# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Cas arrêté au **30 novembre 2026**.

## Statut

**Sprint 2 achevé — 38 contrôles sur 38 réussis.** Le périmètre demandé est le contexte et les règles avant cotation. Aucun R01–R12 n’est coté, aucun modèle financier, traitement budgété ou deck final n’est commencé. Les cadres sont des propositions d’analystes, pas des politiques adoptées ou des acceptations signées par la compagnie.

Le Sprint 1 reste préservé : 21 slides sources, sept tableaux, 15 observations P, cinq incidents/signaux I, neuf montants financiers consolidés, 12 mesures candidates et structure proposée de22 slides. Ses 36 contrôles avaient réussi. Lire `results/historique/avant_sprint2/PROJECT_STATE.md` pour le détail de l’état précédent ; ne pas le confondre avec le suivi courant.

## Livrables Sprint 2

| Artefact | Contenu et statut |
|---|---|
| analysis/contexte_evaluation.md | Mandat, objectifs, périmètre/exclusions, horizon, acteurs, propriétaires et autorités proposés |
| analysis/inventaire_services_actifs.md | Six services, six ensembles d’information métier, 21 supports et onze acteurs/dépendances ; besoins C/I/D 1–3 séparés des impacts de risque |
| data/service_asset_inventory.json | Chaînes métier→information→support→tiers, sources, tolérances et liens inférés identifiés |
| analysis/registre_juridique.md | Douze obligations retenues, dispositions officielles, dates, champ, preuves, actions, fonctions et incertitudes |
| data/legal_register.json | Onze fiches de sources, douze obligations J01–J12, quatre branches conditionnelles JC01–JC04 |
| analysis/sources_juridiques_lecture.md | Journal de lecture et limites des versions/archives |
| sources/juridique/ | Six PDF CNDP/ACAPS archivés, extractions et manifeste ; six pages de l’instruction cyber rendues et inspectées |
| analysis/methodologie_criteres.md | Trois états, V/I1–5, six dimensions, agrégation, bandes, exceptions et confiance, version1.0 avant cotation |
| data/scoring_framework.json ; analysis/risk_criteria.py | Paramètres et règles déterministes pour essais de frontières ; aucun scénario coté |
| analysis/cadre_acceptation.md ; data/acceptance_framework.json | Autorités proposées, conditions, durées, dates de revue, escalades et droit impératif |
| analysis/matrice_exigences_validation.md ; data/requirements_matrix.json | 41 exigences ; EX01–EX36 conservées, EX37–EX41 ajoutées ; collecte/cadre distingués de l’analyse à venir |
| analysis/registre_hypotheses.md ; analysis/journal_decisions.md | Hypothèses H15–H25 et décisions Sprint2 ajoutées sans effacer les anciennes |
| results/validation_sprint2.md ; .json | 38 contrôles réussis : sources, inventaire, règles et essais de frontières |
| results/criteria_boundary_checks.json | 25 essais abstraits deV/I, pas les scénarios Kawkab |

## Décisions de référence

1. **Dates :** faits et droit au30/11/2026 ; recherche le18/12/2026 ; horizon probabiliste01/12/2026–30/11/2027. Le plan reste M1–M12 après une date de lancement à approuver. Aucun fait postérieur à l’arrêté n’est supposé connu.
2. **Méthode :** un processus ISO/IEC27005:2022, NIST800-30 Rev.1 en soutien. Fiche ISO publique consultée ; pas de texte payant ni de clauses inventées. Seuils et délégations choisis par l’analyste et marqués hypothèses.
3. **Impact :** maximum de six dimensions ; indice V×I. Finances par épisode en kMAD, pas ALE. Bandes brutes1–4/5–9/10–15/16–25 ; I4 impose au moins Élevé, I5 Critique, en conservant score brut et motif.
4. **Incertitude :** A/B/C sur qualité des preuves, V et I séparés ; pas de multiplicateur de probabilité ou de score. Bornes crédibles visibles ; circuit d’acceptation suivant borne haute. Une entrée indéterminée ne devient pas1 ou5 comme un fait.
5. **Droit :** obligation impérative applicable non satisfaite = non acceptable en l’état, quel que soit le score. Une pièce non retrouvée n’est pas une infraction démontrée. La conformité des pratiques n’est pas certifiée.
6. **Découverte sectorielle :** instruction ACAPS P.IN.05/2023 du20/12/2023, applicable aux assureurs (art.1), entrée en vigueur au01/01/2024 (art.22), distincte des orientations SBR. Cartographie, gouvernance, tests/reprise, communication, tiers et audit ont des dispositions précises dans cette instruction.
7. **Applicabilité conditionnelle :** public/IIV et classification à confirmer pour05-20/DNSSI/cloud ; examiner aussi la branche opérateurs. Absence de désignation IIV ne signifie pas exclusion de toute la loi05-20. Pas de RGPD ajouté au seul motif du cloud européen.
8. **Cloud :** effet du décret lié à l’arrêté, pas à la date de signature. Publication vérifiée BO7432 FR du21/08/2025 ; transition de24mois pour les usages existants, repère calculé21/08/2027 à confirmer sur la date opposable. Aucun dépassement de cette transition n’est affirmé au30/11/2026. Elle ne dispense pas des obligations préexistantes de la loi05-20 si son champ est établi.
9. **Acceptation :** délégations proposées sous adoption Conseil ; comité des risques sans pouvoir de signature présumé. Propriétaires métier et DG selon niveau ; exposition critique seulement exceptionnelle/temporaire/licite par Conseil. Aucun consultant, RSSI seul ou fournisseur n’accepte un risque métier.
10. **Temps :** plafonds365/180/90/30jours, revues180/90/30/7jours ; dates réelles à inscrire lors de signature. Revue initiale du cadre proposée au31/01/2027 ; aucune approbation fictive.
11. **Cible :** intention conditionnelle jusqu’à mise en œuvre, tests et recotation. Aucune mesure cible ne réduit l’état actuel avant preuve.

## Sources et conservation

Original conservé : `sources/Kawkab_Assurances_Enonce_EMSI.pptx`, SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`. Aucune modification de l’original ou des observations exactes P/I.

Les six PDF CNDP/ACAPS sont archivés avec empreintes. Trois téléchargements DGSSI ont échoué à la validation TLS locale ; aucun contrôle de certificat n’a été désactivé. Les textes ont été lus par l’outil web aux URL officielles ; le registre ne prétend pas les conserver localement. Les six pages de l’instruction ACAPS numérisée ont réellement été affichées et lues après rendu local PyMuPDF. `data/legal_visual_review.json` relie les pages au PDF inspecté.

Les schémas sources04/12 restent ceux dont le sens a été inspecté dans des vues de formes OOXML au Sprint1 ; aucune ouverture native PowerPoint réussie n’a été revendiquée. Aucune présentation finale n’est produite dans les sprints1–2.

## Incertitudes et validations organisationnelles non réalisées

- Statut public/IIV/SIS, rôle opérateur de Kawkab/prestataires et notifications individuelles à établir.
- Pays, flux, sous-traitants, copies, nature exacte des données et voies/formalités CNDP à confirmer ; l’autorisation du transfert non retrouvée P10 reste une question de preuve.
- Consolidations officielles17-99 et01/AS/19 consultées avec limites de datation interne/version ; recherche ciblée, pas certification exhaustive de toutes modifications. Date opposable de la transition cloud à confirmer avant usage contraignant.
- Rapports techniques détaillés, contrats et PV non joints ; crédit d’efficacité des contrôles à limiter dans la future analyse.
- Contenu santé des pièces, flux fins et dépendances de reprise de l’inventaire à valider ; liens documentés fonctionnellement distingués des inférences. C/I/D sont des besoins proposés, pas des capacités mesurées.
- Tolérances P14 déclarées, pas objectifs formellement signés. Autres tolérances, horaires d’ouverture, fenêtres d’intervention et modes dégradés absents ; ne pas les inventer.
- Organes exacts, titulaires et délégations non fournis ; aucune consultation effective ni validation du Conseil n’est prétendue.
- Dates d’audits et premiers cycles, contenu des tests, accord éventuel de substitution d’audit à obtenir ; ne pas présumer un audit manquant ou une échéance triennale en partant arbitrairement de l’effet du texte.
- Les règles d’appréciation sont fixées v1 mais restent analystes ; toute modification ultérieure doit être versionnée et appliquée à l’ensemble des risques affectés.

## Vérification et reproduction

Le contrôle courant est `python -X utf8 analysis/validate_sprint2.py`, sans bibliothèque externe. Il vérifie les sources, l’inventaire, les obligations et liens, les données préservées, les dates, les bornes et les25 combinaisons abstraites, les surclassements, la séparation confiance/score, les restrictions légales et les délégations temporelles. Les résultats sont dans `results/validation_sprint2.*` ; les essais ne constituent pas une cotation du cas ni une validation juridique indépendante.

README donne les séquences de reconstruction. Après une reconstruction Sprint1, rejouer la séquence Sprint2 pour maintenir les41 exigences et les sources enrichies. Les anciens validateurs sont des outils des états précédents, pas le contrôle de la matrice augmentée.

## Prochain sprint proposé — attendre la consigne

**Sprint3 : identification des douze scénarios R01–R12 et traçabilité.** Décrire menace, événement, condition, actifs/services, conséquences, propriétaire et preuves P/I ; distinguer les scénarios et leurs recouvrements. Appliquer ou préparer la cotation seulement selon la prochaine consigne explicite, avec les critères v1 ci-dessus et les réserves juridiques.

Attendre l’instruction utilisateur avant ce travail. Ne pas démarrer la quantification, le traitement ou la présentation sur la seule base du Sprint2.
