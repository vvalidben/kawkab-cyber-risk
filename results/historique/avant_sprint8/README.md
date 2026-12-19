# Kawkab Assurances — restitution finale EMSI Bac+5

**Sprint 7 achevé.** Mission académique de quatre consultants pour le comité des risques d’un assureur marocain fictif. Arrêté des faits : **30 novembre 2026**. Préparation initiale : **18 décembre 2026**. Finalisation et inspection : **19 décembre 2026**.

## Livrables

| Livrable | Contenu |
|---|---|
| [Présentation finale éditable](deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx) | 22 diapositives principales, couverture comprise, puis 62 annexes A01–A62. Notes françaises, sources précises, tableaux/diagrammes natifs et quatre graphiques avec classeurs incorporés |
| [Préparation orale](deliverables/Preparation_orale_Kawkab.md) | Quatre séquences de cinq minutes, durée par diapositive, préparation croisée et dix questions pour dix minutes |
| [Sources et calculs](deliverables/Kawkab_Sources_Calculs.zip) | Modèles, entrées, résultats, registres, sources, contenu des diapositives et scripts de construction. Aucun fichier temporaire de test livré |
| [Réconciliation finale](analysis/reconciliation_sprint7.md) | Priorité des sources courantes, résolution des anciennes mentions et gel des valeurs |
| [Validation finale](results/validation_sprint7.md) | Contrôles du PPTX sauvegardé, notes, chiffres, structure, sources et traçabilité de l’inspection |

Les annexes sont **masquées dans le diaporama** afin de préserver le parcours de 20 minutes. Elles restent accessibles et éditables dans le volet des miniatures en mode Normal. Pour les inclure au parcours, sélectionner les diapositives concernées et désactiver « Masquer la diapositive » dans PowerPoint. Les notes se lisent dans le volet Notes ou le mode Présentateur. Le numéro physique 23 ouvre A01.

Le fichier contient deux sections natives : restitution principale et annexes techniques. Les numéros des diapositives sources de l’énoncé restent explicitement désignés comme tels, pour éviter de les confondre avec les numéros de réponse.

## Résultats gelés

- Actuel et inhérent : **5 Critiques, 7 Élevés**, confiance C. Les contrôles existants sont reconnus sans crédit numérique annuel non démontré.
- PA recommandé : **2 120 kMAD**, marge **80 kMAD** sur **2 200**. Sept lots complets, sans double charge. Les coûts inconnus et récurrents restent à chiffrer.
- Cible conditionnelle après vérification fin M12 : **3 Critiques, 8 Élevés, 1 Modéré**, confiance C. Aucune ALE résiduelle ni économie garantie.
- R02 : ALE analytique **2 565,3 kMAD/an**, P95 simulé **14 115,7 kMAD/an**. R05 : **542,5** et **979,3 kMAD/an**. Un P95 n’est ni un plafond ni un intervalle de confiance.
- DP1 conditionnel pour préparer/recommander. **DP2 négatif**, aucune acceptation signée. M10 reste hors PA. Aucun achat, déploiement, PRA, exercice ou message réellement exécuté.

## Reproduire les modèles

Depuis la racine `kawkab-cyber-risk/`, avec Python **3.14.7** utilisé pour les fichiers livrés :

```powershell
python -X utf8 models/financial_models.py --output results/finance/reproduction_manuelle
```

La bibliothèque standard suffit au calcul. Entrées : `data/financial_model_inputs.json`. Les graines centrales sont **20261218** pour R02 et **20261219** pour R05. Chaque risque comporte **200 000 années fictives**, les variantes **50 000**. Conserver la version Python pour une reproduction binaire. Les sorties d’origine restent dans `results/finance/`, avec les empreintes et le contrôle de reproduction du Sprint 4.

Le calcul complet et sa comparaison ont réellement été exécutés au Sprint 4. Le Sprint 7 préserve ces sorties et contrôle leur cohérence avec les chiffres affichés. Pour la procédure complète et les graphiques scientifiques PNG/SVG optionnels : [models/README.md](models/README.md). La présentation possède ses propres graphiques natifs, sans dépendance à Matplotlib.

## Reconstruire le PowerPoint

Environnement utilisé : Windows, Python 3.14.7, Microsoft **PowerPoint 16.0 et Excel 16.0** installés, police **Arial**. Les fichiers PowerShell sont UTF-8. L’API COM Office est nécessaire pour construire, incorporer les données et rendre les diapositives. Aucune installation de bibliothèque de présentation et aucun `python-pptx`.

```powershell
python -X utf8 slides/build_content.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/build_powerpoint.ps1 -OutputName '../slides/build/Kawkab_candidate.pptx'
python -X utf8 slides/link_chart_workbooks.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/inspect_powerpoint.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File slides/check_editability.ps1
python -X utf8 analysis/validate_sprint7.py
```

L’option d’exécution est ponctuelle pour le processus, sans changement persistant de politique Windows. PowerPoint utilise une fenêtre minimisée, nécessaire à la création des graphiques incorporés. `build_powerpoint.ps1` sauvegarde un candidat privé. `link_chart_workbooks.py` vérifie les cellules incorporées, relie les séries à ces cellules et écrit le PPTX final dans `deliverables/`. `inspect_powerpoint.ps1` **rouvre ce fichier sauvegardé** et exporte ses rendus dans `slides/build/rendered/`. Le test d’édition ne modifie qu’une copie privée de test et vérifie aussi la valeur tracée.

Une reconstruction ne vaut pas inspection visuelle. Après tout changement, afficher chaque rendu, vérifier la lisibilité et les chiffres, puis établir un nouveau relevé de revue. Le validateur exige que le relevé corresponde aux empreintes du fichier et des rendus. Le relevé livré décrit uniquement le fichier réellement inspecté. Les rendus et copies de test restent des fichiers privés de construction et ne sont pas inclus dans l’archive de sources.

Le moteur `@oai/artifact-tool`, son chargeur de dépendances et les outils de création/connexion Spaces ne sont pas disponibles dans cette session. Le repli local produit donc le PPTX demandé avec les API natives Office. Il n’y a pas de présentation native distante à exporter. Ouvrir directement le fichier `.pptx` dans PowerPoint, puis « Enregistrer sous » pour une copie. La compatibilité Google Slides n’a pas été testée.

## Sources, traçabilité et limites

[Original préservé](sources/Kawkab_Assurances_Enonce_EMSI.pptx), [lecture des 21 diapositives](sources/enonce_ordre_lecture.md), [registre des risques](data/risk_register.json), [droit](data/legal_register.json), [notifications](data/notification_legal_register.json), [budget](data/treatment_budget.json), [PRA](analysis/pra_cyber_R02.md), [hypothèses](analysis/registre_hypotheses.md).

Les notes de chaque diapositive concernée citent les articles/URLs officiels ou les diapositives sources et IDs P/I. Les annexes juridiques complètent ces liens. La recherche est ciblée, pas une certification exhaustive de conformité. 05-20, DNSSI et cloud restent conditionnels selon leur champ. Aucun statut IIV n’est inventé, aucune règle générale de violation à 72 h n’est importée.

Les hypothèses de fréquence du cœur, de gravité, de population et d’efficacité demeurent à valider. Les rapports détaillés de test, contrats, pièces CNDP, ressources et coûts récurrents ne sont pas joints au cas. Les objectifs de reprise restent proposés : **RTO 6/18/36 h et RPO 15/30/120 min**. Le test source de 12 h/perte 1 h ne démontre pas une restauration saine, et exclut le mobile.

Les travaux historiques sont préservés dans `results/historique/`. Le [registre d’exigences final](analysis/matrice_exigences_validation.md) et [PROJECT_STATE.md](PROJECT_STATE.md) portent le statut courant. Les générateurs des anciens sprints remettent leur propre état historique : ne pas les exécuter sur le projet final sans réappliquer les suivis ultérieurs. Aucun rapport Word, site ou application n’est produit.
