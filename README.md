# Kawkab Assurances — soumission finale Sprint 8

**Sprint 8 achevé le 19 décembre 2026.** Cas académique EMSI, faits arrêtés au **30 novembre 2026**. L’audit vérifie la complétude au regard du barème de 20 points ; il ne prédit aucune note.

## Livrables à utiliser

| Fichier | Contenu |
|---|---|
| [Présentation finale éditable](deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx) | **22 principales**, couverture comprise, et **62 annexes** A01–A62 ; notes françaises, tableaux/matrices natifs et quatre graphiques avec classeurs incorporés |
| [Dossier complet](deliverables/Kawkab_Dossier_Complet_Sprint8.zip) | Présentation, scripts financiers/Monte Carlo, entrées, résultats, sources, audit, traçabilité, checklist et instructions, avec manifeste SHA-256 |
| [Plan oral et Q&A](deliverables/soumission_finale/Preparation_orale_et_QA.md) | Quatre voix de **300 secondes** chacune ; total **1 200 secondes**. Dix questions initiales plus quatorze objections ; choix de dix questions pour dix minutes |
| [Audit et réserves](deliverables/soumission_finale/Audit_et_validation_Sprint8.md) | Huit critères du barème, examen des scénarios/PRA/acceptations, défauts réparés et limites matérielles |
| [Checklist de validation](results/validation_sprint8.md) | Contrôles du fichier réellement livré, notes, chiffres, sources, rendu, édition et protection du socle |
| [Chaînes complètes](results/sprint8/traceability_chain.csv) | Source → P/I → scénario → états → rang → lot/budget/roadmap → cible → propriétaire/ACC → KRI, pour R01–R12 |
| [Revue juridique](analysis/revue_juridique_sprint8.md) | Sources officielles rouvertes, provisions, dates, conditions et limites de vérification |

Les annexes sont **masquées pendant le diaporama**, accessibles et éditables dans le volet Normal ; le numéro physique23 ouvre A01. Les notes sont disponibles dans le volet Notes et en mode Présentateur. Les références à l’énoncé indiquent ses propres diapositives sources, distinctes des numéros de réponse. Les quatre consultants sont des rôles proposés, sans noms ou entraînement inventés.

## Vérifié, sous hypothèses

Le budget a été recalculé : **2 120 kMAD**, plafond **2 200**, marge **80** ; sept lots complets. Catalogue : **3 670**. Ajouter M10=150 donne **2 270**, soit au moins **70** au-delà du plafond si toute marge est disponible. Les engagements U01–U05 non chiffrés restent inconnus, jamais zéro.

Les deux simulations centrales de **200 000 années**, puis **13 variantes de 50 000**, ont réellement été rejouées au Sprint8. Huit fichiers numériques sont identiques octet pour octet aux originaux. Recalcul indépendant : SLE, ARO, ALE, conversion MAD/kMAD, moyenne, médiane, percentiles et masse à zéro. [Preuve de reproduction](results/sprint8/reproduction_check.json), [263 contrôles numériques et de traçabilité](results/sprint8/numerical_traceability_audit.json).

| kMAD/an | R02 | R05 |
|---|---:|---:|
| ALE analytique | 2 565,3 | 542,5 |
| P95 simulé | 14 115,7 | 979,3 |

Les sorties sont exactes pour le modèle et ses entrées. Fréquences, gravités et effets de traitement restent des hypothèses de **confiance C**. P95 signifie quantile annuel type7 par interpolation, pas plafond ou intervalle de confiance. Aucun total financier multi-risques ni ALE cible n’est fourni. Les quatre graphiques natifs conservent leurs données précises ; les étiquettes sont arrondies. Les classes rares arrondies à zéro ne sont pas impossibles.

## Reproduire les calculs

Depuis la racine `kawkab-cyber-risk/`, avec **Python 3.14.7** utilisé pour les sorties livrées :

```powershell
python -X utf8 models/financial_models.py --output results/sprint8/reproduction
python -X utf8 analysis/audit_sprint8.py
```

Bibliothèque standard uniquement. Entrées : `data/financial_model_inputs.json`. Graines centrales : **20261218** et **20261219** ; variantes définies dans le script. Les sorties originales restent sous `results/finance/`. Le répertoire de reproduction est distinct. Conserver la version Python pour l’égalité binaire ; les fichiers JSON livrent aussi les résultats lisibles. Équations, choix de lois et graphiques scientifiques optionnels : [models/README.md](models/README.md). Les scripts de suivi des anciens sprints sont historiques : les exécuter seuls peut réinitialiser leur ancien état.

## Construire et exporter le PowerPoint

Environnement utilisé : Windows, **PowerPoint 16.0 et Excel 16.0** installés, Arial, Python 3.14.7. Construction par API COM Office. Aucun moteur de présentation distant ou installation de bibliothèque n’est nécessaire pour ce chemin.

```powershell
python -X utf8 slides/build_content.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/build_powerpoint.ps1 -OutputName '../slides/build/Kawkab_candidate.pptx'
python -X utf8 slides/export_sprint8.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/inspect_sprint8.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File slides/check_editability.ps1 -FileName 'soumission_finale/Kawkab_Assurances_Soumission_Final.pptx' -ReportPath 'results/sprint8/editability_check.json'
python -X utf8 analysis/validate_sprint8.py
```

L’option PowerShell est limitée au processus, sans changement persistant de politique. Office utilise une fenêtre minimisée pour les objets incorporés. Le candidat reste privé sous `slides/build/`. L’étape Python relie les séries aux cellules des classeurs, vérifie leurs caches et écrit la présentation finale. Pour rejouer les seules corrections du support Sprint7 archivé : `slides/refine_sprint8.py`, puis `slides/finalize_sprint8.ps1` ; cette voie exige l’archive avant Sprint8. Le contenu final contrôlé est `slides/deck_content.json`, le gel courant `slides/frozen_results.json`.

**Une reconstruction n’est pas une inspection.** Le script d’inspection rouvre le fichier sauvegardé et exporte les 84 images privées dans `slides/build/sprint8/rendered/`. Afficher chaque rendu, corriger, puis réinspecter les images modifiées avant de renouveler `results/sprint8/visual_review.json` avec les empreintes réelles et la liste des slides effectivement lues. Le validateur refuse un ancien relevé dont les empreintes ne correspondent plus. Aucun script ne remplace une revue humaine par un statut automatique.

Le test d’édition travaille sur une copie privée : premières/dernières cellules de table, valeur de graphique, sauvegarde, réouverture et valeur tracée. Il ne modifie pas le fichier livré. Les rendus, checkpoints et essais restent hors de `deliverables/` et de l’archive de soumission.

Pour utiliser/exporter : ouvrir le `.pptx` livré dans PowerPoint puis **Fichier → Enregistrer sous** pour une copie éditable. Pour un PDF facultatif : **Fichier → Exporter → Créer PDF/XPS → Options**, choisir les diapositives souhaitées et **inclure les diapositives masquées** pour les annexes. L’export standard des diapositives ne contient pas les notes ; sélectionner « Pages de notes » pour un support séparé. Aucun PDF ou fichier natif distant n’est annoncé comme livré. La compatibilité GoogleSlides n’a pas été testée.

## Limites et décisions conservées

Actuel/inhérent : **5 Critiques, 7 Élevés**. Cible conditionnelle après vérification fin M12 : **3 Critiques, 8 Élevés, 1 Modéré**, tous C ; impact conservé. DP1 conditionnel, **DP2 négatif**. Douze acceptations proposées, aucune signature. Autorités/délégations et durées de rétention sont proposées et à confirmer.

PRA conçu, aucune reprise saine ni exercice exécuté. Les objectifs **RTO 6/18/36 h, RPO 15/30/120 min** sont proposés. La réplication 30 min et le test 12 h/perte 1 h ne prouvent pas ces objectifs ni l’intégrité cyber ; mobile hors test, rapport GED détaillé non joint. M10 reste hors PA, environnement propre, clés, identités indépendantes, rejeu et capacité à prouver et chiffrer.

Revue juridique ciblée effectivement réalisée avec réserves : instruction ACAPS relue sur ses six pages, J06 corrigé, publication générale cloud confirmée. **Conformité globale et consolidation exhaustive 2026 non certifiées**. Statut Kawkab public/IIV/opérateur, classification sensible, contrats, dates des recours et formalités CNDP manquent. Les textes conditionnels ne deviennent pas obligations établies par le seul risque élevé. Certains PDF DGSSI n’ont pas pu être archivés par téléchargement direct à cause de TLS local ; leur contenu officiel a été relu par l’outil web, sans désactiver TLS. DNSSI : champ vérifié sur page officielle, pas revue nouvelle des contrôles techniques du PDF scanné.

La maîtrise individuelle et la durée en situation réelle exigent une répétition humaine, non effectuée ici. Aucun achat, déploiement, notification, consultation, restauration ou acceptation réelle n’a été exécuté. Ces limites ne sont pas des fichiers de production restant à terminer.

Le [suivi des 83 exigences](analysis/matrice_exigences_validation.md), [la réconciliation](analysis/reconciliation_sprint8.md) et [PROJECT_STATE.md](PROJECT_STATE.md) indiquent l’état actuel. L’original et l’état avant Sprint 8 sont préservés. Aucun rapport Word, site ou application n’a été créé.
