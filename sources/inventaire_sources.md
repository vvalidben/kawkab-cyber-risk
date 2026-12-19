# Inventaire des sources et couverture des 21 diapositives

Date de collecte : 18 décembre 2026. Arrêté du cas : 30 novembre 2026.

## Documents disponibles

| Source | Rôle | Octets | SHA-256 |
|---|---|---:|---|
| sources/Kawkab_Assurances_Enonce_EMSI.pptx | Énoncé original, copie de travail non modifiée | 89927 | `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a` |
| sources/instructions_utilisateur.txt | Master prompt reçu | 7410 | `d7b35180ef25c89c725ac637233a9600bdc8b603f0219a38e797451544dbe5e2` |
| sources/consigne_sprint1.md | Relevé de la consigne Sprint 1 | 2240 | `9f215a519fdf4998d3927d18105bb751c82255eeb93eba2224a86645df201bfa` |

L’original de Downloads a été comparé à la copie conservée. Les extractions sont dérivées de cet unique énoncé et ne constituent pas des preuves indépendantes.

## Inventaire par slide source

| Source | Titre | Éléments pris en compte | Artefact de traçabilité | Statut |
|---|---|---|---|---|
| 01 | Kawkab Assurances : évaluer et réduire l’exposition aux risques cyber | Cadre académique, quatre consultants, ISO/NIST, PRA/fraude/réglementation. | analysis/comprehension_projet.md | Texte et données inspectés |
| 02 | Le comité des risques vous mandate | Mandat, périmètre/exclusions, budget 2,2 MMAD et interdiction d’arrêt en ouverture. | analysis/comprehension_projet.md | Texte et données inspectés |
| 03 | Un assureur multibranche en transformation | 1,1 M assurés ; 300 000 utilisateurs ; 55 % primes auto ; 420 intermédiaires ; 900 salariés ; trois banques ; 1 200 déclarations/jour ; 70 % santé ; deux sites + cloud. | analysis/comprehension_projet.md | Texte et données inspectés |
| 04 | Architecture fonctionnelle simplifiée | Neuf blocs ; six flèches ; sept dépendances transversales ; architecture non technique. | analysis/architecture_dependances.md | Texte et sens du schéma inspectés |
| 05 | Éléments d’audit : postes, identité et cloud | P01–P05 : EDR, IAM, droits, GED et correctifs. | data/audit_evidence.json | Texte et données inspectés |
| 06 | Éléments d’audit : canaux digitaux et tiers | P06–P10 : API, signaux antifraude, centre d’appels, SOC et formalités. | data/audit_evidence.json | Texte et données inspectés |
| 07 | Sauvegardes et reprise | P11–P15 : réplication, sauvegardes, tests, tolérances métier et crise. | data/audit_evidence.json | Texte et données inspectés |
| 08 | Incidents et signaux sur les 12 derniers mois | I01–I05 : incidents avérés et signaux distingués ; pertes et populations. | data/incidents.json | Texte et données inspectés |
| 09 | Chiffrer deux risques cyber majeurs | Cinq paramètres de coût indicatifs, unités et précautions ; fréquences à justifier. | data/financial_inputs.json | Texte et données inspectés |
| 10 | Catalogue de mesures envisageables | Douze mesures en deux colonnes ; coûts CAPEX + OPEX année 1 ; 2 200 kMAD disponibles. | data/candidate_measures.json | Texte et tableau de coûts inspectés |
| 11 | Réglementation et référentiels à investiguer | ISO, NIST, CNDP/DGSSI et ACAPS ; textes et champs à vérifier. | data/references_extraites.json | Texte et données inspectés |
| 12 | La démarche à suivre | Une démarche ; appréciation 2–4 ; deux décisions ; activités transversales. | analysis/architecture_dependances.md | Texte et sens du schéma inspectés |
| 13 | Établir le contexte de l’étude | Contexte et critères, au moins quatre obligations ; réponse 03–05. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 14 | Identifier les risques cyber | Actifs/CID, dépendances, 10–12 scénarios, traçabilité ; réponse 06–08. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 15 | Analyser les risques | Inhérent/actuel, V/I, A/B/C, deux SLE/ARO/ALE, Monte-Carlo ; réponse 09–12. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 16 | Évaluer et prioriser les risques | Matrices, seuils, priorités, décision de qualité et itération ; réponse 13–14. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 17 | Traiter les risques et arbitrer | Alternatives, coûts, 12 mois, PRA et cible ; réponse 15–18. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 18 | Soumettre les risques à acceptation | Propriétaires, autorité, conditions et réexamen ; réponse 19. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 19 | Maintenir la maîtrise des risques | Communication, consultation, KRI et revue ; réponse 20–21. | analysis/matrice_exigences_validation.md | Texte et données inspectés |
| 20 | Le travail à rendre | 22 slides hors annexes ; 20 min + 10 min de questions ; quatre membres ; aucun Word. | slides/structure_proposee_22_slides.md | Texte et données inspectés |
| 21 | Critères d’évaluation | Huit critères ; points 2 + 3 + 4 + 3 + 4 + 1 + 1 + 2 = 20. | data/grading_rubric.json | Texte et données inspectés |

## Notes, tableaux et schémas

21 slides comptabilisées. 11 parties de notes sont présentes ; aucun texte substantiel n’est détecté, après exclusion des placeholders de date, numéro et miniature. Les notes n’ont pas été complétées par invention.

Sept tableaux documentaires sont normalisés dans `data/source_tables.json` : sources 05, 06, 07, 08, 09, 10 et 21. Le dernier seul est un tableau natif ; les six autres utilisent des formes textuelles. Le barème est aussi dans `data/grading_rubric.json`.

Les schémas 04 et 12 ont été inspectés par vues des formes OOXML. Le catalogue 10 a aussi été vérifié visuellement. Voir `data/visual_review.json` et `analysis/architecture_dependances.md`. Aucune inspection native PowerPoint n’est revendiquée.

## Références indiquées dans l’énoncé

Ces références sont des pistes fournies par la source 11, pas des articles ou obligations déjà vérifiés. Aucune recherche web juridique n’a été exécutée dans ce sprint.

- **REF01 — ISO/IEC 27005:2022** : Cadre de gestion des risques liés à la sécurité de l’information. Référence indiquée : iso.org/fr/standard/80585.html.
- **REF02 — NIST SP 800-30 Rev. 1** : Guide d’appréciation des risques : sources de menace, événements, vulnérabilités, vraisemblance, impact et incertitude. Référence indiquée : csrc.nist.gov/pubs/sp/800/30/r1/final.
- **REF03 — CNDP / DGSSI** : Loi 09-08 : sécurité des traitements, sous-traitants et transferts à l’étranger. Loi 05-20 et DNSSI : vérifier le statut IIV/SIS (et le décret cloud 2-24-921). Le cas ne fournit pas de désignation IIV. Référence indiquée : cndp.ma, dgssi.gov.ma.
- **REF04 — ACAPS** : Loi 17-99, loi 64-12 et circulaires ACAPS en vigueur. Orientations SBR Pilier 2 (contrôle interne, PCA, sous-traitance) : point de départ, pas preuve d’obligation. Référence indiquée : acaps.ma.

## Sources absentes et limites

- Aucun gabarit officiel des 22 slides de réponse n’a été fourni ; appliquer la structure proposée du Sprint 1.
- Les exports, scans, pentest, contrats, PV et rapports cités par P01–P15 ne sont pas joints séparément. L’énoncé en fournit des extraits pédagogiques.
- Le cas indique un rapport de test GED fourni à l’assureur ; ce rapport détaillé n’est pas matériellement joint au fichier reçu.
- Les dates exactes des incidents ne sont pas données ; « 12 derniers mois » est conservé sans le convertir en année civile 2026.
- Les textes juridiques officiels, leur statut et leurs dates d’effet restent à rechercher ; aucune conclusion de conformité n’est tirée.

## Actualisation juridique — Sprint 2

Recherche officielle du 18 décembre 2026, droit au 30 novembre 2026. Le corps antérieur décrit la collecte Sprint 1 ; sa mention de références non vérifiées est historique. Le statut courant est dans `data/legal_register.json` et `analysis/registre_juridique.md`.

Douze obligations retenues, quatre branches conditionnelles, onze sources officielles. Six PDF archivés avec empreintes ; trois échecs TLS DGSSI conservés au manifeste, textes néanmoins lus via outil web. Six pages de l’instruction cyber ACAPS réellement inspectées après rendu local. Voir `analysis/sources_juridiques_lecture.md` pour les passages et limites. Les pièces techniques Kawkab restent absentes.

## Actualisation Sprint6 — notifications

Recherche officielle ciblée du18/12/2026, droit au30/11/2026. SN01–SN04 dans `data/notification_legal_register.json` ; journal `sources/recherche_notifications_sprint6.md`. Pages5/6 de l’instructionACAPS réellement réaffichées ; art.33 de05-20 ajoute la branche conditionnelle prestataires numériques au suiviJC04. Les dates et champs restent qualifiés ; aucune notification envoyée, aucun contact interne inventé. Pas de nouvelle copie locale05-20 prétendue ; ancien registre juridique préservé.
