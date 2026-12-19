"""Augmente la matrice initiale en conservant les IDs EX01–EX32."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
baseline=ROOT/'results/historique/avant_sprint1/matrice_exigences_validation.md'
records=[]
for line in baseline.read_text(encoding='utf-8').splitlines():
    if line.startswith('| EX'):
        cells=[c.strip() for c in line.strip('|').split('|')]
        ident,work,source,artifact,criterion,status=cells
        records.append({'id':ident,'required_work':work,'source_reference':source,
                         'planned_artifact':artifact,'acceptance_criterion':criterion,
                         'status':status})
source_map={
 1:[],2:list(range(1,22)),3:[],4:[2,3,4,13],5:[11,12],6:[11,13],7:[11],8:[13],9:[13,18],
 10:[14,20],11:[5,6,7,8,14],12:[14],13:[15,17],14:[15],15:[15],16:[9,15],17:[15],
 18:[9],19:[16],20:[10,17],21:[2,10],22:[2,17],23:[7,17],24:[17,18],25:[18],26:[12,19],
 27:[19],28:[20],29:[20],30:[20],31:[],32:[]}
response_map={1:[],2:[],3:[],4:[3,6,7],5:[5],6:[4],7:[4],8:[5],9:[5,19],10:[8],11:[7,8],
 12:[6],13:[9,10,18],14:[9,10],15:[9,10,12,14],16:[11],17:[12],18:[11,12,16],
 19:[13,14],20:[15],21:[16],22:[16],23:[17],24:[18],25:[19],26:[20],27:[21],
 28:list(range(1,23)),29:list(range(1,23)),30:list(range(1,23)),31:[22],32:[]}
evidence_map={
 1:['data/source_inventory.json','results/validation_sprint1.md'],
 2:['sources/enonce_ordre_lecture.md','data/source_tables.json','data/visual_review.json','analysis/architecture_dependances.md'],
 3:['README.md','PROJECT_STATE.md','analysis/registre_hypotheses.md','analysis/journal_decisions.md'],
 4:['analysis/comprehension_projet.md','analysis/architecture_dependances.md'],
 5:['analysis/architecture_dependances.md'],6:['data/references_extraites.json'],7:['analysis/registre_hypotheses.md'],
 11:['data/audit_evidence.json','data/incidents.json','analysis/registre_preuves.md'],
 16:['data/financial_inputs.json','data/financial_ledger.json'],18:['analysis/points_attention_source.md','analysis/donnees_financieres_catalogue.md'],
 20:['data/candidate_measures.json'],21:['data/catalogue_reconciliation.json'],23:['data/recovery_source_inputs.json'],
 28:['slides/structure_proposee_22_slides.md'],29:['slides/structure_proposee_22_slides.md'],
 31:['results/validation_sprint1.md'],32:['PROJECT_STATE.md']}
remaining={
 1:'Aucun pour la conservation documentaire.',2:'Aucun pour la compréhension documentaire ; rendu natif PowerPoint non certifié.',
 3:'Maintenir les registres à chaque sprint.',4:'Approuver contexte détaillé, besoins C/I/D et propriétaires dans le sprint d’analyse.',
 5:'Définir et appliquer les critères, sans séparer les deux référentiels en deux études.',
 6:'Rechercher textes officiels, articles, dates, champ et actions ; aucune obligation vérifiée ici.',
 7:'Vérifier champ et statut au 30/11/2026 ; ne pas présumer une désignation IIV.',
 11:'Créer les liens causaux aux R01–R12 lors de l’identification.',16:'Construire et exécuter deux modèles SLE/ARO/ALE.',
 18:'Contrôler effectivement le non-recouvrement lors de la modélisation et du budget.',
 20:'Évaluer et sélectionner les options ; justifier les exclusions.',21:'Construire le budget des seules mesures retenues et dépendances.',
 23:'Choisir le scénario majeur et rédiger/tester le plan proposé.',
 28:'Rédiger puis produire la présentation dans un sprint ultérieur.',
 29:'Préparer les notes et questions ; répéter à quatre ; vérifier la maîtrise individuelle.',
 31:'Continuer à ne revendiquer que des actions réellement réalisées.',32:'Attendre l’instruction de sprint suivante.'}
for r in records:
    n=int(r['id'][2:]); r['source_slides']=source_map[n]
    r['planned_response_slides']=response_map[n]
    r['planned_appendix']='Registre ou preuve détaillée en annexe' if response_map[n] else 'Dossier de travail, hors présentation'
    r['completion_evidence']=evidence_map.get(n,[])
    r['remaining_work']=remaining.get(n,'Travail d’analyse ou de restitution à réaliser dans un sprint ultérieur.')
    # Repair old allocations now that source-control/dependency material is on 07.
    if n==4:r['planned_artifact']='analysis/contexte_criteres.md ; futur inventaire des actifs ; schéma des dépendances'
    if n==10:r['planned_artifact']='data/risk_register.json ; annexe du registre complet ; synthèse slide 08'
    if n==1:r['status']='Conservation vérifiée'
    if n==2:r['source_reference']='E1–21 ; U'
    if n==2:r['status']='Fondation accomplie : texte, tableaux et sens des schémas inspectés'
    if n==4:r['status']='Compréhension de fondation achevée ; analyse C/I/D à venir'
    if n==5:r['status']='Démarche comprise ; critères et application à venir'
    if n==11:r['status']='Registres P/I complets ; liens aux risques à venir'
    if n==21:r['status']='Plafond et catalogue vérifiés ; plan à venir'
    if n==28:r['status']='Structure conforme à la consigne Sprint 1 ; support à venir'

extras=[
 ('EX33','Inventorier les sources, références et 21 slides',[1,11,20,21],'sources/inventaire_sources.md ; data/source_slide_inventory.json',[],['sources/inventaire_sources.md','data/source_inventory.json','data/source_slide_inventory.json','data/references_extraites.json'],'21 entrées, provenance et lacunes explicites','Fondation achevée'),
 ('EX34','Écrire la compréhension complète du mandat',[2,3,4,11,12,13,14,15,16,17,18,19,20,21],'analysis/comprehension_projet.md',[3,6,7,22],['analysis/comprehension_projet.md'],'Mandat, contexte, périmètre, acteurs, contraintes, travaux, livrables, format et barème','Fondation achevée'),
 ('EX35','Compléter tous les champs des registres P/I',[5,6,7,8],'data/audit_evidence.json ; data/incidents.json ; analysis/registre_preuves.md',[7,8],['data/audit_evidence.json','data/incidents.json','analysis/registre_preuves.md'],'20 entrées : observation, source/date, slide, étaye/ne démontre pas, questions ; aucun score','Fondation achevée'),
 ('EX36','Recalculer indépendamment les 12 coûts du catalogue',[9,10],'analysis/donnees_financieres_catalogue.md ; data/catalogue_reconciliation.json',[16],['analysis/donnees_financieres_catalogue.md','data/catalogue_reconciliation.json'],'Unités année 1 ; deux voies de somme ; comparaison attendue et budget ; écart investigué','Fondation achevée')]
for ident,work,sources,artifact,slides,evidence,criterion,status in extras:
    records.append({'id':ident,'required_work':work,'source_reference':'Sprint 1 ; E'+', E'.join(map(str,sources)),
                    'source_slides':sources,'planned_artifact':artifact,'planned_response_slides':slides,
                    'planned_appendix':'Détails documentaires et registres complets en annexe',
                    'acceptance_criterion':criterion,'completion_evidence':evidence,'status':status,
                    'remaining_work':'Maintenir la traçabilité ; pas de cotation ni présentation produite au Sprint 1.'})
(ROOT/'data/requirements_matrix.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Matrice des exigences, sorties et validation','',
       'Mise à jour Sprint 1, 18 décembre 2026. E = slide source de l’énoncé ; U = master prompt. Les exigences du projet final restent distinctes de l’achèvement de la fondation. Une preuve de collecte ne vaut pas preuve d’analyse finale. EX01–EX32 sont conservés ; EX33–EX36 précisent les compléments du Sprint 1.','',
       'Chaque ligne contient une destination de réponse principale ou un renvoi hors slides. Les détails et registres complets iront dans les annexes. La version JSON contient aussi le travail restant et les numéros sources sous forme de listes.','',
       '| ID | Slide source / consigne | Travail requis | Artefact prévu | Slide de réponse prévue | Critère d’achèvement | Preuve disponible | Statut |',
       '|---|---|---|---|---|---|---|---|']
for r in records:
    response=', '.join(f'{n:02}' for n in r['planned_response_slides']) or 'Hors slides ; dossier de travail'
    proof=' ; '.join(r['completion_evidence']) or 'Aucune réalisation à ce stade'
    lines += ['| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],response,r['acceptance_criterion'],proof,r['status']])+' |']
lines += ['', 'La production de scores, des analyses juridiques et du support final ne fait pas partie de ce Sprint 1. Le champ « preuve disponible » désigne un fichier effectivement créé ; son contenu peut n’établir que la collecte nécessaire à un travail futur.']
(ROOT/'analysis/matrice_exigences_validation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'{len(records)} exigences : sources, travail, artefacts, réponses, preuves et statuts.')
