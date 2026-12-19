# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté du cas : **30 novembre 2026**.

## Statut et périmètre autorisé

**Sprint 1 — compréhension de l’énoncé et fondation documentaire : achevé.** La consigne explicite du Sprint 1 prévaut sur le prochain sprint simplement proposé à la fin du lot initial. Elle n’autorisait ni cotation finale ni production de présentation ; aucune n’a été commencée. Aucune recherche juridique substantielle, fréquence, SLE/ARO/ALE, simulation ou sélection de mesures n’a été réalisée dans ce sprint.

À la première reprise, le répertoire était vide. La collecte initiale a été préservée et augmentée ; l’état antérieur, sa matrice, sa structure et ses validations sont conservés dans `results/historique/avant_sprint1/`. Ne pas supposer l’existence d’autres travaux achevés hors de cet espace.

## Fondation accomplie

- Source originale accessible dans `C:/Users/us/Downloads/Kawkab_Assurances_Enonce_EMSI.pptx` ; copie sans modification dans `sources/`.
- SHA-256 : `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`.
- **21 slides sources** inspectées textuellement et inventoriées, avec numéros d’origine. Version brute OOXML conservée et version d’ordre de lecture organisée ajoutée.
- **Sept tableaux** normalisés : trois tableaux d’audit, incidents, finances, catalogue et barème. Un seul est natif, source 21 ; les autres sont des formes textuelles.
- **11 parties de notes**, sans note substantielle détectée après exclusion des placeholders ; aucun média, graphique ou SmartArt embarqué.
- Sens des schémas **04 et 12 inspecté visuellement** sur des vues issues des formes OOXML ; catalogue 10 également inspecté pour les couples mesure/coût. L’architecture a neuf blocs, six flèches horizontales et un bandeau de dépendances. Ses limites sont documentées sans inventer de flux techniques.
- Compréhension du mandat, contexte, acteurs, périmètre/exclusions, contraintes, analyses attendues, format, livrables et barème écrite en français.
- **15 observations P01–P15 et cinq incidents/signaux I01–I05** capturés exactement et enrichis : source/date, slide, observation, portée, limites et questions ouvertes. Dates manquantes explicitement inconnues ; aucun score.
- Cinq paramètres financiers indicatifs, quatre autres montants et **12 mesures candidates** conservés avec source et unités. Registre F01–F09 ; M01–M12 sont des IDs internes, P/I sont ceux de l’énoncé.
- Catalogue recalculé indépendamment : **1 830 + 1 840 = 3 670 kMAD = 3 670 000 MAD**. Somme du registre normalisé identique ; aucun écart au total attendu. Budget **2 200 kMAD** ; différence **1 470 kMAD**. Aucune mesure retenue.
- **36 exigences** tracées : slide source/consigne, travail, artefact, slide de réponse, critère, preuve disponible, statut et travail restant. Les exigences de l’évaluation finale restent marquées à réaliser.
- Structure proposée de **22 diapositives principales**, alignée sur le Sprint 1 : 07 dépendances/contrôles, 08 scénarios, 22 décisions/limites. Registres et calculs complets en annexe. Allocation provisoire : **20 minutes, quatre voix de cinq minutes**, puis 10 minutes de questions.
- Registres des hypothèses et décisions, inventaire des sources et scripts de reproduction mis à jour.

## Artefacts à lire à la reprise

| Fichier | Contenu |
|---|---|
| README.md | Mission, navigation et reproduction |
| analysis/comprehension_projet.md | Compréhension complète fondée sur les slides sources |
| sources/inventaire_sources.md | Documents, références, 21 slides, pièces absentes |
| sources/enonce_ordre_lecture.md | Texte organisé avec numéros d’origine |
| sources/enonce_extrait.md | Extraction brute préservée, ordre interne OOXML |
| data/source_extraction.json ; data/source_layout.json | Textes, notes, tableau natif ; disposition et flèches |
| data/source_tables.json ; data/grading_rubric.json | Sept tableaux et barème recompté à 20 points |
| analysis/architecture_dependances.md | Sens des schémas et limites des flux représentés |
| data/visual_review.json ; sources/lecture_formes/ | Inspection des trois vues, empreintes et limites |
| analysis/registre_preuves.md | P01–P15 et I01–I05 avec portée et questions |
| data/audit_evidence.json ; data/incidents.json | Registres structurés complets |
| analysis/donnees_financieres_catalogue.md | Montants, précautions, douze mesures et rapprochement |
| data/financial_inputs.json ; data/financial_ledger.json | Paramètres indicatifs et montants complémentaires |
| data/candidate_measures.json ; data/catalogue_reconciliation.json | Catalogue non sélectionné et deux sommes concordantes |
| data/recovery_source_inputs.json | Tolérances métier, réplication et bascule |
| analysis/matrice_exigences_validation.md ; data/requirements_matrix.json | 36 exigences reliées aux artefacts et réponses prévues |
| analysis/registre_hypotheses.md ; analysis/journal_decisions.md | Lacunes et décisions |
| data/references_extraites.json | Références transcrites, pas encore vérifiées |
| slides/structure_proposee_22_slides.md | Structure et allocation de soutenance |
| results/validation_sprint1.md ; results/validation_sprint1.json | Contrôles exécutés sur la fondation |

`models/` et `deliverables/` sont vides. Aucune présentation finale, aucun rapport Word ni site n’a été produit. Les PNG représentent uniquement la source ; ce ne sont pas des diapositives de restitution.

## Vérifications effectuées

**36 contrôles documentaires sur 36 réussis**, détaillés dans `results/validation_sprint1.md`. Ils portent sur les empreintes et le ZIP, les 21 titres et textes, les notes, les sept tableaux, les champs et transcriptions P/I, les dates inconnues, les unités, les douze coûts, le rapprochement indépendant, le budget, le barème, les exigences et preuves existantes, la structure et les 1 200 secondes de parole.

La reproduction courante est décrite dans README. L’enrichissement suit l’extraction initiale pour reconstruire tous les champs des registres. `validate_source_data.py` et ses résultats sont historiques ; utiliser désormais `validate_sprint1.py`.

### Limite de visualisation, sans faux constat

Le rendu COM PowerPoint initial a échoué avec **0x80070520** ; l’essai de bureau n’a pas permis une ouverture réussie du fichier. Ces faits restent conservés. Pour le Sprint 1, les formes, positions, rotations, libellés et flèches ont été extraits et dessinés dans des vues OOXML, puis les vues 04/12/10 ont réellement été affichées et inspectées. Le sens documentaire des schémas est clarifié. **Aucun rendu natif PowerPoint, aucune fidélité typographique ni ouverture native réussie n’est revendiqué.** Le tableau natif 21 a été lu par ses cellules XML, pas par une image.

## Décisions de méthode à conserver

1. Un seul processus ISO/IEC 27005:2022 ; NIST SP 800-30 Rev. 1 approfondira identification/analyse. Aucun accès au standard payant ni numéro de clause inventé.
2. Faits du cas, hypothèses, estimations et décisions proposées restent séparés. Un contrôle cible n’est pas existant ; une cotation cible restera conditionnelle aux tests.
3. Alertes ≠ incidents ; déclarations suspectes ≠ fraude prouvée ; exposition ≠ vol ; pièce non retrouvée ≠ infraction démontrée ; réplication ≠ sauvegarde ; bascule ≠ restauration saine.
4. Le schéma 04 est logique et simplifié, sans preuve de topologie ou d’habilitation. Ne pas extrapoler la MFA du VPN au portail.
5. I03 coûte historiquement 45 kMAD pour trois heures ; le taux prospectif 30 kMAD/h ne corrige pas l’historique. P04/I04 ne sont pas deux expositions indépendantes démontrées.
6. Aucun gabarit officiel de réponse fourni : structure proposée du Sprint 1 conservée, anciennes versions archivées.
7. La validation documentaire ne prouve ni les futures conclusions juridiques, ni l’efficacité des contrôles, ni une cotation encore inexistante.

## Incertitudes et informations manquantes

- Horaires d’ouverture et fenêtres d’intervention non fournis ; aucun horaire inventé.
- Statut IIV/SIS, pays du centre d’appels, formalités CNDP, périmètre des transferts et contrats non établis par les pièces disponibles.
- Rapports complets, exports, scans, pentest, contrats et PV sous-jacents non joints ; seuls leurs résumés sont dans l’énoncé. Le rapport GED dit fourni dans le cas n’est pas matériellement joint ici.
- Dates individuelles des incidents absentes ; « 12 derniers mois » ne devient pas automatiquement l’année civile 2026.
- Fréquences futures, efficacité réelle des contrôles et distributions des durées/pertes non estimées.
- Dénominateur « dossier concerné » à clarifier ; documents, assurés et contrats distincts.
- P05 ambigu sur les huit correctifs du progiciel ; correction non démontrée.
- Les « 70 % de remboursements santé » sont conservés sans dériver un nombre de paiements à partir des déclarations/jour.
- CAPEX/OPEX détaillés, fiscalité et coûts après année 1 inconnus.
- Recherche juridique officielle non commencée : références collectées uniquement. Vérifier articles, statut, champ, dates et droit au 30/11/2026 ; ne pas présumer IIV ou RGPD.

Ces lacunes ne sont pas remplacées par des faits supposés. Elles figurent aussi dans les questions des vingt fiches P/I et le registre d’hypothèses.

## Prochain sprint proposé — attendre l’instruction

**Sprint 2 : contexte détaillé, cadre juridique et critères d’appréciation.** Réutiliser la fondation et vérifier les textes officiels, au moins quatre obligations, champ conditionnel 05-20/DNSSI/décret 2-24-921, puis proposer besoins C/I/D, échelles V/I, agrégation, confiance, seuils, autorités et escalades. Le périmètre exact dépendra de la prochaine consigne utilisateur.

Attendre le sprint demandé. Ne pas redemander l’original, accessible et préservé. Ne pas produire de cotations ou de présentation sur la seule base de ce Sprint 1.
