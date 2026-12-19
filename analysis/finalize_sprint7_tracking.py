"""Finalise le suivi seulement après validation de la présentation réellement livrée."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
import json
import shutil

ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def save(p,d):write(p,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
val=read('results/validation_sprint7.json')
if val['status']!='PASS':raise SystemExit('La validation finale doit réussir avant clôture.')
ppt=ROOT/'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx'
assert sha256(ppt.read_bytes()).hexdigest()==val['pptx_sha256']
history=ROOT/'results/historique/avant_sprint7';history.mkdir(exist_ok=True)
for name in ['README.md','PROJECT_STATE.md','data/requirements_matrix.json','analysis/matrice_exigences_validation.md',
             'analysis/registre_hypotheses.md','analysis/journal_decisions.md']:
    dest=history/Path(name).name
    if not dest.exists():shutil.copy2(ROOT/name,dest)
req=json.loads((history/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
for r in req:
    main=[n for n in r['planned_response_slides'] if 1<=n<=22]
    if main:
        r['presentation_evidence']={'file':'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx',
            'main_slides':main,'notes_and_appendices':'Notes natives sourcées et annexes A01–A62'}
    if r['id'] in ['EX28','EX29','EX30','EX31']:
        r['completion_evidence']=list(dict.fromkeys(r['completion_evidence']+[
            'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx','deliverables/Preparation_orale_Kawkab.md','results/validation_sprint7.md']))
        r['status']='Restitution finale livrée et inspectée, sans exécution opérationnelle ni acceptation réelle'
    if r['id']=='EX32':r['status']='Sprint 7 demandé exécuté ; aucune nouvelle phase opérationnelle engagée'
for ident,work,main,files in [
 ('EX68','Réconcilier et figer les résultats courants',[],['analysis/reconciliation_sprint7.md','slides/frozen_results.json']),
 ('EX69','Créer le vrai support avec 22 diapositives principales et annexes',list(range(1,23)),['deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx']),
 ('EX70','Appliquer un système visuel et conserver des objets éditables',list(range(1,23)),['slides/build/editability_check.json','slides/build/chart_audit.json']),
 ('EX71','Rédiger des notes françaises substantielles et sourcées',list(range(1,23)),['slides/deck_content.json','deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx']),
 ('EX72','Répartir quatre voix, 20 minutes, puis préparer 10 minutes de questions',list(range(1,23)),['deliverables/Preparation_orale_Kawkab.md']),
 ('EX73','Relier chaque affirmation juridique/cas aux preuves précises',[4,7,20],['deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx','data/legal_register.json']),
 ('EX74','Ouvrir, rendre et inspecter le fichier final sauvegardé',[],['results/sprint7_visual_review.json','results/validation_sprint7.md']),
 ('EX75','Finaliser README, étapes de reproduction et état du projet',[],['README.md','PROJECT_STATE.md'])]:
    req.append({'id':ident,'required_work':work,'source_reference':'Demande utilisateur Sprint 7',
      'source_slides':[],'planned_artifact':' ; '.join(files),'planned_response_slides':main,
      'planned_appendix':'A01–A62 selon sujet','acceptance_criterion':'Support réel, cohérent, traçable et inspecté',
      'completion_evidence':files,'status':'Réalisé et vérifié Sprint 7',
      'remaining_work':'Les décisions opérationnelles, ressources et validations métier restent à l’entreprise.'})
save('data/requirements_matrix.json',req)
lines=['# Matrice des exigences finale','',f'{len(req)} exigences suivies. Les preuves de restitution ne sont pas des preuves de contrôles de sécurité mis en œuvre.','',
       '| ID | Source | Travail | Diapositives principales | Preuve | Statut |','|---|---|---|---|---|---|']
for r in req:lines.append('| '+' | '.join([r['id'],r['source_reference'],r['required_work'],', '.join(map(str,r['planned_response_slides'])),
                                          ' ; '.join(r['completion_evidence']),r['status']])+' |')
write('analysis/matrice_exigences_validation.md','\n'.join(lines)+'\n')
write('analysis/journal_decisions.md',(history/'journal_decisions.md').read_text(encoding='utf-8-sig')+'''
## Sprint 7 — restitution finale du 19 décembre 2026

| ID | Décision | Motif / preuve |
|---|---|---|
| D67 | Figer les registres courants et qualifier les textes historiques | Réconciliation Sprint 7, pas de changement de score ni de résultat financier |
| D68 | Livrer un PPTX local éditable | Outils Spaces et moteur Artifact Tool absents ; PowerPoint 16.0 disponible par API COM |
| D69 | Conserver 22 principales et 62 annexes dans un fichier | Couverture comprise, annexes masquées pendant le diaporama principal |
| D70 | Garder les graphiques natifs avec données et sources incorporées | Quatre graphiques, tableaux natifs et édition testée sur copie jetable |
| D71 | Préparer quatre voix de cinq minutes et dix questions | 1 200 secondes, aucun entraînement ou réunion réellement réalisé |
| D72 | Distinguer inspection de restitution et preuve de contrôle cyber | Rendus du fichier sauvé affichés, pas restauration ni efficacité ou conformité certifiée |
| D73 | Clore le support, laisser les décisions à l’entreprise | DP1 conditionnel, DP2 négatif, aucune acceptation ou dépense autorisée par les consultants |
''')
readme='''# Kawkab Assurances — restitution finale EMSI Bac+5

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
'''
write('README.md',readme)
state=f'''# État du projet Kawkab Assurances

Mise à jour : **19 décembre 2026**, Africa/Casablanca. Arrêté : **30 novembre 2026**.

## État courant

**Sprint 7 achevé.** Présentation finale réelle sauvegardée : [PowerPoint éditable](deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx), **22 diapositives principales et 62 annexes**, couverture comprise dans les 22. Notes substantielles françaises et sources précises. Annexes masquées pendant le parcours principal, accessibles dans PowerPoint.

[Préparation orale](deliverables/Preparation_orale_Kawkab.md) : quatre consultants, **300 secondes chacun**, total **1 200 secondes / 20 minutes**, dix questions pour dix minutes. Chaque membre prépare l’ensemble du dossier. Aucun entraînement réel n’est prétendu.

## Vérification réellement effectuée

- **{val['checks_passed']}/{val['checks_total']} contrôles de restitution réussis**, [rapport](results/validation_sprint7.md).
- Fichier sauvegardé rouvert dans **PowerPoint 16.0**, toutes les diapositives rendues et affichées pour inspection visuelle. Relevé avec empreintes : `results/sprint7_visual_review.json`.
- Tableaux, diagrammes et quatre graphiques natifs, avec classeurs incorporés et sources. Sur une copie privée : modification des première/dernière cellules d’une table et d’une valeur de graphique, sauvegarde et réouverture vérifiées via API Office.
- Contrôle des notes de chaque diapositive, des sources, des chiffres et du total de temps. Aucun fichier aplati en images.
- Source originale, finance, critères, budget et scores préservés. Les écarts des anciens documents sont explicitement résolus par [la réconciliation](analysis/reconciliation_sprint7.md).
- La compatibilité Google Slides n’a pas été testée. Cette inspection de présentation ne prouve aucun contrôle de sécurité ni aucune capacité de reprise.

## Résultats et décisions conservés

Actuel/inhérent : **5 Critiques, 7 Élevés**. Cible conditionnelle : **3 Critiques, 8 Élevés, 1 Modéré**, confiance C. DP1 conditionnel, DP2 négatif. Aucune acceptation autorisée. Aucune baisse effective due à la rédaction de la restitution.

PA : **2 120 kMAD**, marge **80** sur **2 200**. M02/M03/M04/M05/M07/M09/M12 proposés. M10=150 reste non financé : ajout à PA donne **2 270**, besoin minimal supplémentaire **70** si toute marge disponible, sans couvrir les autres coûts inconnus.

R02 actuel : ALE **2 565,3 kMAD/an**, P95 **14 115,7**. R05 : **542,5**, P95 **979,3**. Deux simulations de 200 000 années sauvegardées, graines inchangées. Ni total de portefeuille, ni ALE cible, ni ROI garanti.

PRA R02 conçu, pas exécuté. Réplication 30 min, test 12 h/perte 1 h reconnus. Tolérances déclaration/paiement/émission 8/24/48 h et 30/60/240 min. Objectifs proposés RTO 6/18/36 h, RPO 15/30/120 min. Environnement propre, identités/clés/copies, rejeu et dépendances fournisseurs à prouver. Mobile hors test et rapport GED détaillé non joint.

Droit : J01–J12 retenus avec sources officielles et provisions. JC01–JC04 et notifications de rôle 05-20 restent conditionnels. Pas d’IIV présumée, pas de délai universel 72 h. Incertitudes de consolidation et dates opposables restent consignées, sans rétroactivité.

## Artefacts et reproduction

[README final](README.md), [plan](slides/plan_final.md), `slides/deck_content.json`, `slides/frozen_results.json`, `slides/build/input_manifest.json`, `slides/build_powerpoint.ps1`, `analysis/validate_sprint7.py` et [sources/calculs](deliverables/Kawkab_Sources_Calculs.zip).

Les anciens états ont été archivés avant modification dans `results/historique/avant_sprint7/`. Matrice finale : **75 exigences**. Décisions D67–D73 ajoutées. Les modèles et leur reproduction sont décrits dans `models/README.md`. Les générateurs antérieurs ne doivent pas écraser le suivi final sans réapplication des sprints suivants.

## Vérification de la consigne détaillée Sprint 7

La consigne détaillée a été rapprochée des livrables le **19 décembre 2026**. Le fichier final a été rouvert dans PowerPoint et ses **84 rendus régénérés** : leurs empreintes sont identiques aux images déjà inspectées. Les **709 contrôles** ont été rejoués avec succès. Critères, droit, notifications, portefeuille, objectifs de reprise, propositions de décision et hypothèses financières ont également été comparés aux données gelées, sans écart.

Les 22 principales incluent la couverture. R01–R12, preuves, références juridiques précises, hypothèses, simulations et reprise technique sont accessibles dans les notes et annexes. Le parcours prévu reste de 1 200 secondes, quatre séquences de 300 secondes, avec dix questions préparées. Le README contient les procédures de reproduction, de construction et les limites. Aucun nouveau calibrage ni changement de décision n’a été nécessaire pour cette vérification.

## Suite

Restitution et dossier académique terminés. Attendre une demande de correction ou de répétition. Les achats, notifications, consultations, exercices, restaurations et décisions d’acceptation restent à autoriser et exécuter par les responsables de Kawkab ; aucun n’a été réalisé par ces scripts.
'''
write('PROJECT_STATE.md',state)

# Archive de sources et calculs, sans rendus/copies privées de test ni autre présentation.
include=[]
for folder in ['sources','data','analysis','models']:
    include += [p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc']
include += [p for p in (ROOT/'results/finance').rglob('*') if p.is_file() and 'reproduction' not in p.parts]
include += [ROOT/p for p in ['README.md','PROJECT_STATE.md','slides/build_content.py','slides/build_powerpoint.ps1',
 'slides/inspect_powerpoint.ps1','slides/check_editability.ps1','slides/link_chart_workbooks.py','slides/refine_content.py','slides/deck_content.json','slides/frozen_results.json',
 'slides/build/input_manifest.json','slides/build/chart_audit.json','slides/build/chart_link_validation.json',
 'slides/build/geometry_audit.json','slides/build/editability_check.json',
 'slides/plan_final.md','results/validation_sprint7.json','results/validation_sprint7.md','results/sprint7_visual_review.json']]
archive=ROOT/'deliverables/Kawkab_Sources_Calculs.zip'
with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=6) as z:
    records=[]
    for p in sorted(set(include)):
        rel=p.relative_to(ROOT).as_posix();z.write(p,rel)
        records.append({'path':rel,'sha256':sha256(p.read_bytes()).hexdigest()})
    z.writestr('CONTENU_ET_EMPREINTES.json',json.dumps({'files':records,'note':'Les rendus et tests privés de présentation sont exclus. Une reconstruction exige une nouvelle inspection visuelle.'},ensure_ascii=False,indent=2))
save('results/sprint7_deliverables.json',{'files':[{'path':str(p.relative_to(ROOT)),'size_bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()}
 for p in [ppt,ROOT/'deliverables/Preparation_orale_Kawkab.md',archive]]})
print('README, état, 75 exigences, décisions et archive de sources finalisés.')
