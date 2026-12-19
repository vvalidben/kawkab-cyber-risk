"""Actualise les index de suivi sans effacer la fondation Sprint1 archivée."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HISTORY=ROOT/'results/historique/avant_sprint2'
baseline=json.loads((HISTORY/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
updates={
 'EX04':('Contexte et inventaire proposés, validation métier à obtenir',['analysis/contexte_evaluation.md','analysis/inventaire_services_actifs.md','data/service_asset_inventory.json'],'analysis/contexte_evaluation.md ; analysis/inventaire_services_actifs.md','Confirmer tolérances, flux et propriétaires ; appliquer ensuite aux scénarios.'),
 'EX05':('Méthode unique et mode opératoire v1 définis',['analysis/methodologie_criteres.md'],'analysis/methodologie_criteres.md','Appliquer au registre dans un sprint ultérieur ; pas de deuxième appréciation séparée.'),
 'EX06':('Douze obligations retenues sur sources précises ; conformité des faits à instruire',['analysis/registre_juridique.md','data/legal_register.json','analysis/sources_juridiques_lecture.md'],'analysis/registre_juridique.md ; data/legal_register.json','Obtenir les pièces Kawkab et maintenir la veille ; ne pas confondre champ et manquement.'),
 'EX07':('Applicabilités conditionnelles et délais étudiés, sans présumer IIV',['analysis/registre_juridique.md','data/legal_register.json'],'Registre juridique, branches JC01–JC04','Confirmer statut et classification, édition opposable pour échéance cloud, et rôle opérateur.'),
 'EX08':('Échelles et agrégation v1 établies avant cotation',['analysis/methodologie_criteres.md','data/scoring_framework.json','analysis/risk_criteria.py'],'Méthodologie et critères v1','Valider organisationnellement ; appliquer les mêmes critères à tous les scénarios.'),
 'EX09':('Seuils, circuits et dérogations licites définis comme propositions',['analysis/cadre_acceptation.md','data/acceptance_framework.json'],'Cadre d’acceptation v1','Faire adopter les délégations et remplir les futures fiches, sans décision présumée.'),
 'EX12':('Besoins C/I/D des services/actifs proposés sur une échelle distincte',['analysis/inventaire_services_actifs.md','data/service_asset_inventory.json'],'Inventaire métier/support et besoins C/I/D','Valider les besoins et liens auprès des métiers/DSI ; pas de score de risque déduit du besoin.'),
 'EX15':('Confiance A/B/C et traitement des bornes définis',['analysis/methodologie_criteres.md','data/scoring_framework.json'],'Méthodologie et fiches futures','Attribuer V/I et confiances séparées lors de la cotation ; aucune substitution silencieuse.'),
 'EX25':('Cadre des acceptations proposé ; aucune acceptation de scénario',['analysis/cadre_acceptation.md','data/acceptance_framework.json'],'Cadre puis futures fiches Rxx','Relier chaque scénario, état actuel/cible, conditions, dates et signataire compétent.'),
 'EX33':('Inventaire Sprint1 conservé et sources juridiques ajoutées',['sources/inventaire_sources.md','data/legal_register.json','sources/juridique/download_manifest.json'],'Inventaire et manifeste juridique','Maintenir les dates/statuts ; ne pas prétendre les trois PDF DGSSI archivés.'),
 'EX34':('Compréhension Sprint1 complétée par le contexte v1',['analysis/comprehension_projet.md','analysis/contexte_evaluation.md'],'Compréhension puis contexte de référence','Validation organisationnelle proposée, pas effectuée.')}
for r in baseline:
    if r['id'] in updates:
        status,proof,artifact,remaining=updates[r['id']]
        r.update(status=status,planned_artifact=artifact,remaining_work=remaining)
        r['completion_evidence']=list(dict.fromkeys(r['completion_evidence']+proof))
extra=[
 ('EX37','Établir contexte, horizon, acteurs et autorités',[2,3,13,18],[3,5,19],['analysis/contexte_evaluation.md'],'Horizon fixe, arrêté séparé de recherche et lancement ; propriétaires et autorités proposés'),
 ('EX38','Mapper services → informations → supports → dépendances et besoins C/I/D',[3,4,7,14],[6,7],['analysis/inventaire_services_actifs.md','data/service_asset_inventory.json'],'Métiers et supports séparés ; sources, liens à confirmer, tolérances et besoins justifiés'),
 ('EX39','Vérifier au moins quatre obligations marocaines distinctes et leur statut',[11,13],[4],['analysis/registre_juridique.md','data/legal_register.json'],'Sources officielles, articles, dates, champ, preuves, actions, fonction et incertitude ; branches conditionnelles non comptées'),
 ('EX40','Fixer critères 1–5 et confiance avant scénarios',[13,15,16],[5,9,10,13,14],['analysis/methodologie_criteres.md','data/scoring_framework.json','analysis/risk_criteria.py'],'Bornes et agrégation réutilisables ; trois états ; confiance séparée ; tests abstraits sans cotation Rxx'),
 ('EX41','Fixer acceptation, conditions, durée, revue et restrictions légales',[13,18],[5,19],['analysis/cadre_acceptation.md','data/acceptance_framework.json'],'Délégations proposées, dates réelles à renseigner, aucune dispense illégale ni acceptation signée fictive')]
for ident,work,sources,slides,proof,criterion in extra:
    baseline.append({'id':ident,'source_reference':'Sprint2 ; E'+', E'.join(map(str,sources)),'source_slides':sources,
       'required_work':work,'planned_artifact':' ; '.join(proof),'planned_response_slides':slides,
       'planned_appendix':'Registre complet et explications techniques en annexe','acceptance_criterion':criterion,
       'completion_evidence':proof,'status':'Sprint2 accompli, cadre proposé v1','remaining_work':'Valider les hypothèses/délégations et appliquer au sprint suivant ; pas de score de scénario au Sprint2.'})
(ROOT/'data/requirements_matrix.json').write_text(json.dumps(baseline,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Matrice des exigences, sorties et validation','',
       'État après Sprint2, 18 décembre2026. E = slide source ; U = master prompt. EX01–EX36 préservées ; EX37–EX41 précisent ce sprint. Un cadre proposé ne prouve ni adoption par la compagnie ni conformité des pratiques ni réalisation de scénarios cotés.','',
       '| ID | Source | Travail requis | Artefact prévu | Réponse prévue | Critère d’achèvement | Preuve disponible | Statut |','|---|---|---|---|---|---|---|---|']
for r in baseline:
    slides=', '.join(f'{s:02}' for s in r['planned_response_slides']) or 'Dossier de travail / annexe'
    evidence=' ; '.join(r['completion_evidence']) or 'À produire'
    lines += ['| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],slides,r['acceptance_criterion'],evidence,r['status']])+' |']
(ROOT/'analysis/matrice_exigences_validation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

inventory_path=ROOT/'data/source_inventory.json'
inventory=json.loads(inventory_path.read_text(encoding='utf-8'))
inventory['sprint2_legal_update']={'research_date':'2026-12-18','cutoff':'2026-11-30',
      'register':'data/legal_register.json','archive_manifest':'sources/juridique/download_manifest.json',
      'reading_log':'analysis/sources_juridiques_lecture.md','retained_obligations':12,
      'conditional_branches':4,'legal_verified_does_not_mean_case_compliance':True}
inventory_path.write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

path=ROOT/'sources/inventaire_sources.md'
content=path.read_text(encoding='utf-8');marker='\n## Actualisation juridique — Sprint 2'
content=content.split(marker)[0]
content += marker+'\n\nRecherche officielle du 18 décembre 2026, droit au 30 novembre 2026. Le corps antérieur décrit la collecte Sprint 1 ; sa mention de références non vérifiées est historique. Le statut courant est dans `data/legal_register.json` et `analysis/registre_juridique.md`.\n\nDouze obligations retenues, quatre branches conditionnelles, onze sources officielles. Six PDF archivés avec empreintes ; trois échecs TLS DGSSI conservés au manifeste, textes néanmoins lus via outil web. Six pages de l’instruction cyber ACAPS réellement inspectées après rendu local. Voir `analysis/sources_juridiques_lecture.md` pour les passages et limites. Les pièces techniques Kawkab restent absentes.\n'
path.write_text(content,encoding='utf-8')

# Record the actual completed visual inspection. Fixed PDF hash identifies the
# document seen on18/12/2026; a different PDF is never silently certified.
pdf=ROOT/'sources/juridique/acaps_instruction_cyber_2023.pdf'
known='f322054cfdf528d3f4db58aedd0a2568a386c2dc0151bc0d18c16295d0d84f08'
if hashlib.sha256(pdf.read_bytes()).hexdigest()!=known:raise ValueError('Instruction différente du PDF réellement inspecté.')
review_path=ROOT/'data/legal_visual_review.json'
if not review_path.exists():
    pages=[]
    for n in range(1,7):
        image=ROOT/f'sources/juridique/lecture_instruction/page_{n}.png'
        pages.append({'page':n,'file':image.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(image.read_bytes()).hexdigest(),'inspected':True})
    review_path.write_text(json.dumps({'date':'2026-12-18','source_sha256':known,'source_file':pdf.relative_to(ROOT).as_posix(),
          'method':'PDF local rendu PyMuPDF puis six images réellement affichées et lues ; aucun nouvel examen prétendu lors d’une régénération.','pages':pages},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Suivi actualisé : 41 exigences ; sources juridiques et inspection tracées.')
