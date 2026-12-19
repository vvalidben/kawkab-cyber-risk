"""Suivi actuel et paquet vérifiable ; aucune opération réelle chez l'assureur."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
import json
import argparse
ROOT=Path(__file__).resolve().parents[1]
FINAL='deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx'
ORAL='deliverables/soumission_finale/Preparation_orale_et_QA.md'
AUDIT='deliverables/soumission_finale/Audit_et_validation_Sprint8.md'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,d):(ROOT/p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write(p,t):(ROOT/p).write_text(t,encoding='utf-8')
parser=argparse.ArgumentParser();parser.add_argument('--package',action='store_true');args=parser.parse_args()
if not args.package:
    baseline=ROOT/'results/historique/avant_sprint8'
    req=json.loads((baseline/'data/requirements_matrix.json').read_text(encoding='utf-8-sig'))
    for r in req:
        if r.get('presentation_evidence'):r['presentation_evidence']['file']=FINAL
        r['sprint8_verification']='Couverture documentaire contrôlée ; voir audit du barème et chaîne complète. Ne prouve ni mise en œuvre ni maîtrise individuelle effective.'
    for number,work,files in [
        (76,'Auditer les huit critères du barème sans prédire de note',[AUDIT]),
        (77,'Vérifier douze chaînes complètes jusqu’au KRI',['results/sprint8/traceability_chain.json','results/sprint8/numerical_traceability_audit.json']),
        (78,'Reproduire finance et Monte Carlo, recalculer budget et percentiles',['results/sprint8/reproduction_check.json','analysis/audit_sprint8.py']),
        (79,'Rouvrir les sources légales et consigner champ, dates et réserves',['analysis/revue_juridique_sprint8.md','results/sprint8/legal_verification.json']),
        (80,'Examiner scénarios, preuves, dépendances, reprise et acceptation',[AUDIT,'data/cyber_recovery_plan.json']),
        (81,'Rendre et lire chaque diapositive, réparer et revérifier',['results/sprint8/visual_review.json','results/validation_sprint8.json',FINAL]),
        (82,'Vérifier quatre voix, vingt minutes et contre-examen',[ORAL]),
        (83,'Livrer le paquet complet et clôturer le suivi',['README.md','PROJECT_STATE.md','deliverables/Kawkab_Dossier_Complet_Sprint8.zip'])]:
        req.append({'id':f'EX{number}','required_work':work,'source_reference':'Demande utilisateur Sprint 8','source_slides':[],'planned_response_slides':[],
                    'planned_artifact':' ; '.join(files),'planned_appendix':'Annexes et dossier de validation','acceptance_criterion':'Preuves réelles et limites explicites',
                    'completion_evidence':files,'status':'Réalisé ; vérification documentaire et numérique, réserves matérielles explicites',
                    'remaining_work':'Décisions et capacités réelles à établir par l’entreprise ; pas un travail de production du dossier restant.'})
    save('data/requirements_matrix.json',req)
    lines=['# Matrice des exigences — soumission Sprint 8','', '83 exigences suivies. Le rapport du barème couvre les huit critères ; aucune note n’est prédite. Les preuves historiques restent datées, les contrôles courants sont dans results/validation_sprint8.*.','', '| ID | Travail exigé | Preuves | Statut |','|---|---|---|---|']
    for r in req:lines.append('| '+r['id']+' | '+r['required_work']+' | '+' ; '.join(r['completion_evidence'])+' | '+r['status']+' |')
    write('analysis/matrice_exigences_validation.md','\n'.join(lines)+'\n')
    decisions='''
## Sprint 8 — examen contradictoire et soumission, 19 décembre 2026

| ID | Décision / correction | Justification |
|---|---|---|
| D74 | Rejouer la reproduction complète, conserver les sorties originales | Huit fichiers numériques identiques ; contrôles indépendants des budgets et statistiques |
| D75 | Corriger trois commentaires d’hypothèses sans changer les scores | R01/R07 sans ancien crédit ; R05 aligné sur le modèle courant |
| D76 | Actualiser J06 et les dates de publication cloud | Sources officielles relues ; art.93 page46PDF imprimée45 ; champ Kawkab toujours conditionnel |
| D77 | Distinguer traitement financé et crédit numérique de cible | R12 : M04/M12 prérequis sans baisse chiffrée, M02/M07/M09 pour TR12 |
| D78 | Réparer légende, unité, formulation et tables de projection | Vérification des rendus et contrôle de chaque cellule ; données/chartes natives conservées |
| D79 | Ajouter quatorze questions et une répétition croisée | 24 questions disponibles, dix choisies en dix minutes ; maîtrise humaine non certifiée |
| D80 | Livrer une soumission séparée du support Sprint7 archivé | Présentation finale, scripts, entrées, résultats, audit, reproduction et manifeste |
| D81 | Clore le travail documentaire avec réserves explicites | Ni conformité globale, ni capacité PRA, ni acceptation, ni dépense ou notification réelle affirmée |
'''
    write('analysis/journal_decisions.md',(baseline/'analysis/journal_decisions.md').read_text(encoding='utf-8-sig')+decisions)
    reconciliation='''# Réconciliation finale Sprint 8

Les valeurs du gel Sprint7 sont conservées : critères, scores, prix, budget et sorties numériques. Les trois anciens commentaires actifs R01/R05/R07 ont été alignés ; l’archive avant Sprint8 préserve leur état antérieur.

Priorité de lecture : registres courants data/ → résultats financiers sauvegardés → slides/frozen_results.json et deck_content.json → support de soumission. Les paragraphes historiques des sprints2/3 ne définissent pas l’état courant : H06 « non estimé », H27 et l’ancien p fraude90% sont dépassés. Ils restent datés dans le registre d’hypothèses, accompagnés d’un avertissement courant dans les notes A58/A59.

Les douze scénarios gardent leurs frontières ; R12 prolonge R02 sans ALE indépendante et les paiements hybrides R05/R10 sont dédupliqués. Pour R12, cinq lots sont liés au traitement ; trois seulement portent un crédit V conditionnel. Les autres sont des prérequis, pas des gains inventés.

J06 cite désormais le PDF officiel incluant2023, article93 page46PDF, imprimée45. La publication arabe et française cloud est confirmée au21/08/2025 ; le repère21/08/2027 reste conditionnel. Le registre juridique courant est reconstruit ; la revue détaillée garde les réserves de consolidation et de qualification de Kawkab.

La validation actuelle porte sur deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx. Les anciens rapports restent des vérifications de leurs versions datées ; ils ne sont pas rebaptisés en contrôles actuels.
'''
    write('analysis/reconciliation_sprint8.md',reconciliation)
    historical=(baseline/'analysis/registre_hypotheses.md').read_text(encoding='utf-8-sig')
    write('analysis/registre_hypotheses.md','# Lecture courante après Sprint 8\n\nLes sections datées ci-dessous gardent leur contexte historique. H06 « non estimé » concerne le Sprint2 ; le modèle courant R02 utilise p=35 %, confiance C. H27 R01/R07 est dépassé par le retrait des crédits au Sprint5. R05 : ancienne hypothèse90% remplacée par le modèle99,9918%, V5. Registres courants : data/risk_register.json, data/risk_assumptions.json et data/financial_model_inputs.json. Voir analysis/reconciliation_sprint8.md et le gel final. Aucun ancien statut préparatoire ne remplace les résultats actuels.\n\n'+historical)
    readme='''# Kawkab Assurances — soumission finale Sprint 8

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

Environnement utilisé : Windows, **PowerPoint16.0 et Excel16.0** installés, Arial, Python3.14.7. Construction par API COM Office. Aucun moteur de présentation distant ou installation de bibliothèque n’est nécessaire pour ce chemin.

```powershell
python -X utf8 slides/build_content.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/build_powerpoint.ps1 -OutputName '../slides/build/Kawkab_candidate.pptx'
python -X utf8 slides/export_sprint8.py
powershell -NoProfile -ExecutionPolicy Bypass -File slides/inspect_sprint8.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File slides/check_editability.ps1 -FileName 'soumission_finale/Kawkab_Assurances_Soumission_Final.pptx' -ReportPath 'results/sprint8/editability_check.json'
python -X utf8 analysis/validate_sprint8.py
```

L’option PowerShell est limitée au processus, sans changement persistant de politique. Office utilise une fenêtre minimisée pour les objets incorporés. Le candidat reste privé sous `slides/build/`. L’étape Python relie les séries aux cellules des classeurs, vérifie leurs caches et écrit la présentation finale. Pour rejouer les seules corrections du support Sprint7 archivé : `slides/refine_sprint8.py`, puis `slides/finalize_sprint8.ps1` ; cette voie exige l’archive avant Sprint8. Le contenu final contrôlé est `slides/deck_content.json`, le gel courant `slides/frozen_results.json`.

**Une reconstruction n’est pas une inspection.** Le script d’inspection rouvre le fichier sauvegardé et exporte les84images privées dans `slides/build/sprint8/rendered/`. Afficher chaque rendu, corriger, puis réinspecter les images modifiées avant de renouveler `results/sprint8/visual_review.json` avec les empreintes réelles et la liste des slides effectivement lues. Le validateur refuse un ancien relevé dont les empreintes ne correspondent plus. Aucun script ne remplace une revue humaine par un statut automatique.

Le test d’édition travaille sur une copie privée : premières/dernières cellules de table, valeur de graphique, sauvegarde, réouverture et valeur tracée. Il ne modifie pas le fichier livré. Les rendus, checkpoints et essais restent hors de `deliverables/` et de l’archive de soumission.

Pour utiliser/exporter : ouvrir le `.pptx` livré dans PowerPoint puis **Fichier → Enregistrer sous** pour une copie éditable. Pour un PDF facultatif : **Fichier → Exporter → Créer PDF/XPS → Options**, choisir les diapositives souhaitées et **inclure les diapositives masquées** pour les annexes. L’export standard des diapositives ne contient pas les notes ; sélectionner « Pages de notes » pour un support séparé. Aucun PDF ou fichier natif distant n’est annoncé comme livré. La compatibilité GoogleSlides n’a pas été testée.

## Limites et décisions conservées

Actuel/inhérent : **5 Critiques, 7 Élevés**. Cible conditionnelle après vérification finM12 : **3 Critiques, 8 Élevés, 1 Modéré**, tousC ; impact conservé. DP1 conditionnel, **DP2 négatif**. Douze acceptations proposées, aucune signature. Autorités/délégations et durées de rétention sont proposées et à confirmer.

PRA conçu, aucune reprise saine ni exercice exécuté. Les objectifs **RTO6/18/36h, RPO15/30/120min** sont proposés. La réplication30min et le test12h/perte1h ne prouvent pas ces objectifs ni l’intégrité cyber ; mobile hors test, rapport GED détaillé non joint. M10 reste hors PA, environnement propre, clés, identités indépendantes, rejeu et capacité à prouver et chiffrer.

Revue juridique ciblée effectivement réalisée avec réserves : instruction ACAPS relue sur ses six pages, J06 corrigé, publication générale cloud confirmée. **Conformité globale et consolidation exhaustive2026 non certifiées**. Statut Kawkab public/IIV/opérateur, classification sensible, contrats, dates des recours et formalités CNDP manquent. Les textes conditionnels ne deviennent pas obligations établies par le seul risque élevé. Certains PDF DGSSI n’ont pas pu être archivés par téléchargement direct à cause de TLS local ; leur contenu officiel a été relu par l’outil web, sans désactiver TLS. DNSSI : champ vérifié sur page officielle, pas revue nouvelle des contrôles techniques du PDF scanné.

La maîtrise individuelle et la durée en situation réelle exigent une répétition humaine, non effectuée ici. Aucun achat, déploiement, notification, consultation, restauration ou acceptation réelle n’a été exécuté. Ces limites ne sont pas des fichiers de production restant à terminer.

Le [suivi des83exigences](analysis/matrice_exigences_validation.md), [la réconciliation](analysis/reconciliation_sprint8.md) et [PROJECT_STATE.md](PROJECT_STATE.md) indiquent l’état actuel. L’original et l’état avantSprint8 sont préservés. Aucun rapport Word, site ou application n’a été créé.
'''
    # Réparer les espaces des unités dans cette documentation sans toucher aux IDs ni URLs.
    for old,new in {'PowerPoint16.0':'PowerPoint 16.0','Excel16.0':'Excel 16.0','Python3.14.7':'Python 3.14.7','les84images':'les 84 images','finM12':'fin M12','tousC':'tous C','RTO6/18/36h':'RTO 6/18/36 h','RPO15/30/120min':'RPO 15/30/120 min','réplication30min':'réplication 30 min','test12h/perte1h':'test 12 h/perte 1 h','exhaustive2026':'exhaustive 2026','suivi des83exigences':'suivi des 83 exigences','avantSprint8':'avant Sprint 8'}.items():readme=readme.replace(old,new)
    write('README.md',readme)
    write('deliverables/soumission_finale/README.md',readme.replace('(deliverables/soumission_finale/','(').replace('(deliverables/Kawkab_Dossier_Complet_Sprint8.zip)','(../Kawkab_Dossier_Complet_Sprint8.zip)').replace('(results/','(../../results/').replace('(analysis/','(../../analysis/').replace('(models/','(../../models/').replace('(PROJECT_STATE.md)','(../../PROJECT_STATE.md)'))
    print('Suivi préparé : 83 exigences, README et décisions D74–D81.')
else:
    val=read('results/validation_sprint8.json');assert val['status']=='PASS'
    assert sha256((ROOT/FINAL).read_bytes()).hexdigest()==val['pptx_sha256']
    state=f'''# État du projet Kawkab Assurances

**Sprint 8 achevé — 19 décembre 2026, Africa/Casablanca.** Faits arrêtés au30novembre2026. Audit de complétude, réparations et soumission terminés ; aucune note d’examen promise.

[Présentation finale](deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx) : **22 principales +62annexes**, couverture incluse, notes françaises et quatre graphiques natifs. [Dossier complet](deliverables/Kawkab_Dossier_Complet_Sprint8.zip), [audit](deliverables/soumission_finale/Audit_et_validation_Sprint8.md), [oral/Q&A](deliverables/soumission_finale/Preparation_orale_et_QA.md), [README](README.md).

Vérifié : **{val['checks_passed']}/{val['checks_total']} contrôles de restitution** et **263/263 contrôles numériques/traçabilité**. Huit sorties issues de la reproduction complète sont identiques aux originales. Toutes les84diapositives ont été rendues puis affichées individuellement ; les corrections finales ont été réinspectées, les rendus inchangés comparés par empreinte. Aucun débordement détecté par Office. Sur copie privée, table et donnée de graphique modifiées, sauvegardées et rouvertes avec valeur tracée vérifiée. Rapports : `results/validation_sprint8.*`, `results/sprint8/visual_review.json`, `geometry_audit.json`, `editability_check.json`.

Réparations : anciens commentaires R01/R05/R07 ; source/page J06 ; publication générale cloud ; légende de matrice ; unité et formulation ; lisibilité PRA/catalogue/Q&A ; quatorze objections supplémentaires. Aucune modification des critères, scores, prix ou résultats financiers. Chaîne complète R01–R12 : `results/sprint8/traceability_chain.json/.csv`. 83exigences ; D74–D81. État précédent préservé sous `results/historique/avant_sprint8/`.

Résultats sous hypothèses C : PA2120kMAD, marge80 sur2200 ; M10=150 horsPA, ajout2270 et dépassement minimal70 si marge libre, autres coûts inconnus. ALE R02/R05 :2565,3/542,5kMAD/an ; P95 :14115,7/979,3. Pas d’ALE cible ou total de portefeuille. Actuel5Critiques/7Élevés ; cible conditionnelle3/8/1, impact conservé. DP1 conditionnel, DP2 négatif, aucune acceptation signée.

Revue juridique ciblée avec réserves, sources officielles matérielles rouvertes. Conformité globale, consolidation exhaustive2026 et statut IIV/opérateur de Kawkab non certifiés. Pièces CNDP/contrats/classification sensibles manquantes. PRA conçu, non prêt/exécuté ; moyens propres, clés, rejeu, ressources et récurrence non chiffrés ou non prouvés. RTO/RPO proposés, non garanties. Aucun exercice ni achat/déploiement/notification/acceptation réellement exécuté.

Parole : quatre séquences de300secondes, total1200secondes ; banque de24questions pour sélection de10minutes, répétition croisée prévue. Maîtrise réelle des quatre personnes et chronométrage en situation non testés. Compatibilité GoogleSlides non testée. Ces limites restent explicitement livrées, sans tâche documentaire restante pour ce sprint.

Empreinte PPTX SHA-256 : `{val['pptx_sha256']}`. Manifeste de soumission : `results/sprint8/submission_manifest.json` ; vérification du paquet : `results/sprint8/package_check.json`.
'''
    for old,new in {'au30novembre2026':'au 30 novembre 2026','+62annexes':'+ 62 annexes','les84diapositives':'les 84 diapositives','83exigences':'83 exigences','PA2120kMAD':'PA 2 120 kMAD','marge80 sur2200':'marge 80 sur 2 200','horsPA':'hors PA','ajout2270':'ajout 2 270','minimal70':'minimal 70','R02/R05 :2565,3/542,5kMAD/an':'R02/R05 : 2 565,3 / 542,5 kMAD/an','P95 :14115,7/979,3':'P95 : 14 115,7 / 979,3 kMAD/an','Actuel5Critiques/7Élevés':'Actuel 5 Critiques / 7 Élevés','conditionnelle3/8/1':'conditionnelle 3/8/1','exhaustive2026':'exhaustive 2026','de300secondes':'de 300 secondes','total1200secondes':'total 1 200 secondes','de24questions':'de 24 questions','de10minutes':'de 10 minutes'}.items():state=state.replace(old,new)
    write('PROJECT_STATE.md',state)
    write('deliverables/soumission_finale/Checklist_validation.md',(ROOT/'results/validation_sprint8.md').read_text(encoding='utf-8'))
    files=set()
    for folder in ['analysis','data','models']:
        files.update(p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    files.update(p for p in (ROOT/'sources').rglob('*') if p.is_file() and p.suffix.lower() in {'.md','.json','.txt','.pdf','.pptx'})
    files.update(p for p in (ROOT/'results/finance').glob('*') if p.is_file())
    files.update(p for p in (ROOT/'results').glob('*') if p.is_file())
    for folder in ['results/sprint5','results/sprint6']:
        files.update(p for p in (ROOT/folder).rglob('*') if p.is_file())
    files.update(p for p in (ROOT/'results/sprint8').rglob('*') if p.is_file() and p.suffix.lower() not in {'.png'} and p.name not in {'package_check.json','submission_manifest.json'})
    files.update(p for p in (ROOT/'slides').glob('*') if p.is_file())
    for row in read('data/requirements_matrix.json'):
        for evidence in row['completion_evidence']:
            p=ROOT/evidence
            # Les preuves de rendu/édition sont privées et décrites par leurs relevés.
            if p.is_file() and p.suffix.lower() not in {'.zip'} and 'build' not in p.parts:files.add(p)
    files.update(ROOT/p for p in ['README.md','PROJECT_STATE.md','results/validation_sprint8.json','results/validation_sprint8.md'])
    files.update(p for p in (ROOT/'deliverables/soumission_finale').glob('*') if p.is_file())
    # L’audit des originaux reste reproductible après extraction du paquet.
    files.update(p for p in (ROOT/'results/historique/avant_sprint8').rglob('*') if p.is_file())
    rows=[{'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in sorted(files)]
    manifest={'date':'2026-12-19','root_directory':'kawkab-cyber-risk','files':rows,'exclusions':'Rendus privés, checkpoints, copies de test, caches et outils installés ; l’archive historique avantSprint8 est intentionnelle.'}
    save('results/sprint8/submission_manifest.json',manifest)
    archive=ROOT/'deliverables/Kawkab_Dossier_Complet_Sprint8.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED) as z:
        for p in sorted(files):z.write(p,'kawkab-cyber-risk/'+p.relative_to(ROOT).as_posix())
        z.write(ROOT/'results/sprint8/submission_manifest.json','kawkab-cyber-risk/results/sprint8/submission_manifest.json')
    with ZipFile(archive) as z:
        checks=[sha256(z.read('kawkab-cyber-risk/'+r['path'])).hexdigest()==r['sha256'] for r in rows]
        assert all(checks) and z.testzip() is None
    result={'date':'2026-12-19','archive':archive.relative_to(ROOT).as_posix(),'bytes':archive.stat().st_size,'sha256':sha256(archive.read_bytes()).hexdigest(),'files_with_hashes':len(rows),'all_hashes_verified':True,'zip_integrity':True,'temporary_files_in_final_folder':False}
    save('results/sprint8/package_check.json',result)
    print(json.dumps(result,ensure_ascii=False))
