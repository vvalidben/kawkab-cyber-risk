# Kawkab Assurances — mission EMSI Bac+5

Évaluation et traitement des risques cyber d’un assureur marocain fictif. Travail académique en français pour quatre consultants ; aucun développement d’application.

Lire d’abord [PROJECT_STATE.md](PROJECT_STATE.md) à chaque reprise. Le **Sprint 1 — compréhension et fondation** est achevé. Il prolonge la collecte initiale, dont l’état est conservé dans `results/historique/avant_sprint1/`. Il ne constitue pas l’évaluation finale.

## Source et dates

- Original : `C:/Users/us/Downloads/Kawkab_Assurances_Enonce_EMSI.pptx`.
- Copie conservée sans modification : [sources/Kawkab_Assurances_Enonce_EMSI.pptx](sources/Kawkab_Assurances_Enonce_EMSI.pptx).
- Extraction brute OOXML : [sources/enonce_extrait.md](sources/enonce_extrait.md), et `data/source_extraction.json`. Cette version conserve l’ordre interne des objets, où les pieds de page peuvent précéder le corps.
- Lecture organisée : [sources/enonce_ordre_lecture.md](sources/enonce_ordre_lecture.md), disposition `data/source_layout.json` et sept tableaux `data/source_tables.json`.
- Inventaire des 21 slides et références : [sources/inventaire_sources.md](sources/inventaire_sources.md).
- Arrêté du cas : **30 novembre 2026**, explicitement confirmé par l’énoncé, diapositive 5.
- Date de préparation de ce lot : **18 décembre 2026**, fuseau Africa/Casablanca. Une recherche postérieure ne devra pas conduire à appliquer rétroactivement une disposition.

## Organisation

| Dossier | Usage |
|---|---|
| sources | Énoncé original, instructions, extraction, futures sources officielles |
| data | Données du cas transcrites avec unités et provenance |
| analysis | Scripts de collecte, registre des preuves, hypothèses, décisions et exigences |
| models | Futurs calculs SLE/ARO/ALE et simulation reproductible |
| results | Résultats et journal de validation réellement exécutée |
| slides | Structure proposée, puis contenu et notes de la présentation |
| deliverables | Livrables finaux uniquement ; vide à ce stade |

## Reproduire la collecte

Python 3, bibliothèque standard uniquement, depuis `kawkab-cyber-risk/` :

```powershell
python -X utf8 analysis/extract_source.py
python -X utf8 analysis/inspect_source_layout.py
python -X utf8 analysis/prepare_source_data.py
python -X utf8 analysis/enrich_sprint1_ledgers.py
python -X utf8 analysis/build_sprint1_foundation.py
python -X utf8 analysis/build_requirements_matrix.py
python -X utf8 analysis/validate_sprint1.py
```

Ces scripts lisent la copie et reconstruisent les extractions. Ils n’altèrent pas l’original. Les données JSON sont en UTF-8. F01–F09 et M01–M12 sont des identifiants internes de traçabilité ; P01–P15 et I01–I05 viennent de l’énoncé. L’enrichissement suit obligatoirement `prepare_source_data.py`, qui ne reconstruit que les champs initiaux.

Les vues déjà inspectées sont conservées dans `sources/lecture_formes/`, avec leurs empreintes dans `data/visual_review.json`. Le script facultatif `analysis/render_source_shapes.ps1` peut les régénérer avec System.Drawing sur Windows ; il ne remplace pas une inspection visuelle. Une image modifiée doit être revue avant de mettre à jour son empreinte. Le registre de revue n’est pas réécrit automatiquement. Aucune modification de politique système n’est nécessaire au traitement documentaire.

`analysis/validate_source_data.py` et `results/validation_collecte.*` sont conservés comme éléments historiques de la collecte initiale ; le contrôle courant est `validate_sprint1.py` et son résultat `results/validation_sprint1.*`.

## Contraintes de restitution

22 diapositives principales, annexes si nécessaire, 20 minutes à quatre voix, puis 10 minutes de questions. Le fichier fourni contient 21 diapositives d’énoncé ; aucun gabarit de réponse de 22 diapositives n’y figure. La structure du dossier `slides/` sera donc une proposition de notre équipe. Aucun rapport Word.

Budget additionnel année 1 : **2 200 000 MAD = 2 200 kMAD**. Coûts partagés comptés une fois. Aucune interruption planifiée pendant l’ouverture des agences ou du centre d’appels.

Une seule démarche ISO/IEC 27005:2022, enrichie par NIST SP 800-30 Rev. 1. Distinguer systématiquement faits du cas, hypothèses, estimations et décisions proposées. Toute mesure future et tout risque résiduel cible restent conditionnels jusqu’à mise en œuvre et vérification.

Les schémas 04 et 12 et le catalogue 10 ont été inspectés à partir de vues de lecture des formes OOXML. Leur sens et les limites de lecture sont documentés ; aucune ouverture native réussie ni fidélité typographique PowerPoint n’est revendiquée. Aucune présentation finale, cotation ou étude juridique vérifiée n’est produite au Sprint 1.

Les principaux documents de travail sont [la compréhension du projet](analysis/comprehension_projet.md), [la matrice des exigences](analysis/matrice_exigences_validation.md), [les registres P/I](analysis/registre_preuves.md), [les données financières](analysis/donnees_financieres_catalogue.md) et [la structure proposée](slides/structure_proposee_22_slides.md).
