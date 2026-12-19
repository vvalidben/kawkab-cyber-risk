"""Contrôles de cohérence du dossier Sprint3 ; pas validation des jugements futurs."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from risk_criteria import DIMENSIONS,BANDS,financial_level,operational_level,privacy_level

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,ok,detail):checks.append({'check':name,'passed':bool(ok),'evidence':detail})
register=read('data/risk_register.json');risks=register['risks'];byid={r['id']:r for r in risks}
audit=read('data/audit_evidence.json');incidents=read('data/incidents.json')
evidence={x['id']:x for x in audit+incidents}
source=ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx';raw=read('data/source_extraction.json')
check('PowerPoint inchangé',sha(source)==raw['sha256']=='ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a','SHA-256 source connu depuis Sprint1')
with ZipFile(source) as z:check('Paquet OOXML intact',z.testzip() is None,'CRC du paquet original')
check('21 slides préservées',[s['number'] for s in raw['slides']]==list(range(1,22)),'Aucune slide source omise ou renumérotée')
check('15 P exacts conservés',[p['id'] for p in audit]==[f'P{i:02}' for i in range(1,16)] and all(p['finding_verbatim'] in raw['slides'][p['source_slide']-1]['paragraphs'] for p in audit),'Comparaison verbatim à extraction source')
check('5 I exacts conservés',[p['id'] for p in incidents]==[f'I{i:02}' for i in range(1,6)] and all(p['consequence_verbatim'] in raw['slides'][7]['paragraphs'] for p in incidents),'Comparaison des conséquences au slide8')
check('Historique Sprint2 préservé',all((ROOT/'results/historique/avant_sprint3'/p).is_file() for p in ['PROJECT_STATE.md','README.md','registre_hypotheses.md','journal_decisions.md','requirements_matrix.json','scoring_framework.json']),'Copie avant modification du suivi')
check('Critères v1 inchangés',(ROOT/'data/scoring_framework.json').read_bytes()==(ROOT/'results/historique/avant_sprint3/scoring_framework.json').read_bytes(),'Identité binaire avec copie Sprint2 ; aucune adaptation aux scores')
manifest=read('results/sprint3_input_manifest.json')
check('Entrées Sprint3 non modifiées',all(sha(ROOT/f['path'])==f['sha256'] for f in manifest['files']),str(len(manifest['files']))+' empreintes, incluant méthode, droit, actifs, P/I et finances')
check('Fonctions de critères conservées',sha(ROOT/'analysis/risk_criteria.py')=='5f756b183715715c6d4bf6354d96ab3d205d30d1dcd643b93d8c3bad07b2ecde','Empreinte du module Sprint2 lu avant génération')
check('Dates cohérentes',register['case_cutoff']=='2026-11-30' and register['horizon']=={'start':'2026-12-01','end':'2027-11-30'},'Douze mois prospectifs, aucun fait futur prétendu')
check('12 identifiants uniques',[r['id'] for r in risks]==[f'R{i:02}' for i in range(1,13)] and len(byid)==12,'R01–R12, sans identifiant dupliqué')
required=['business_process','service_ids','business_asset_ids','supporting_asset_ids','provider_ids','business_risk_owner','threat_source','threat_event','enabling_condition','attack_failure_path','business_consequence','evidence_ids','assumptions','scenario_boundary','loss_unit','validation_required']
check('Chaînes et champs complets',all(all(r.get(k) for k in required) and len(r['attack_failure_path'])>=4 for r in risks),'Processus, cause, événement, chemin, conséquence, frontières et validations')
check('12 frontières explicites et distinctes',len({r['scenario_boundary'] for r in risks})==12 and all(len(r['scenario_boundary'])>100 for r in risks),'Revue humaine complémentaire : pas douze reformulations d’un même événement')
inventory=read('data/service_asset_inventory.json')
for field,key,label in [('service_ids','services','services'),('business_asset_ids','business_assets','actifs métier'),('supporting_asset_ids','support_assets','supports'),('provider_ids','providers','dépendances')]:
    known={a['id'] for a in inventory[key]}
    check('Liens valides : '+label,all(set(r[field])<=known for r in risks),'Références à l’inventaire Sprint2, aucune CMDB vérifiée prétendue')
check('Six services couverts',set().union(*(set(r['service_ids']) for r in risks))=={x['id'] for x in inventory['services']},'Couverture déclaration, paiement, contrats, digital, GED et antifraude')
check('Propriétaires métier proposés',all(r['business_risk_owner']['proposed_function'] and 'confirmer' in r['business_risk_owner']['approval_status'] for r in risks),'Pas DSI seul, pas désignation ou signature fictive')
check('Références de preuves valides',all(set(r['evidence_ids']+r['incident_ids'])<=set(evidence) for r in risks),'Les observations et les incidents sont séparés')
check('Slides reliées aux preuves',all({evidence[e]['source_slide'] for e in r['evidence_ids']+r['incident_ids']}<=set(r['source_slides']) for r in risks),'Numéros originaux conservés')
trace=read('data/risk_traceability.json')
check('15 P tous mappés',set().union(*(set(r['evidence_ids']) for r in risks))=={x['id'] for x in audit},'Pas de constat ignoré ; P14 traité comme besoin')
check('5 I tous mappés',set().union(*(set(r['incident_ids']) for r in risks))=={x['id'] for x in incidents},'Rôles directs et analogie limitée I01 explicites')
check('Traçabilité inverse exacte',all(e['accounted_for'] and {l['risk_id'] for l in e['risk_links']}=={r['id'] for r in risks if e['id'] in r['evidence_ids']+r['incident_ids']} for e in trace['evidence']+trace['incidents']),'Deux sens, sans lien orphelin')
check('12 thèmes demandés couverts',len(trace['coverage'])==12 and all(ids and set(ids)<=set(byid) for ids in trace['coverage'].values()),'Identité, rançongiciel, privilèges, patchs, RIB, API, cloud, étrangers, disponibilité, images, détection, reprise')
check('I02 une seule population',[(r['id']) for r in risks if 'I02' in r['incident_ids']]==['R05'],'14 paiements, pas calibration de fraude image ou preuve de fuite au centre')
check('I03 uniquement saturation',[(r['id']) for r in risks if 'I03' in r['incident_ids']]==['R09'],'45 kMAD pour3 h maintenus, aucune panne cloud historique inventée')
check('I05 contrats non personnes','ne prouvent pas 300 personnes' in ' '.join(byid['R01']['assessment']['current']['impact']['dimensions'][d]['rationale'] for d in DIMENSIONS),'La conversion en personnes est AR01 explicite, pas un fait')
controls=read('data/existing_controls.json')['controls'];cid={c['id'] for c in controls}
check('17 contrôles/activités décrits',cid=={f'C{i:02}' for i in range(1,18)},'Existence n’est pas efficacité ; diagnostics et besoins distingués')
cf=['scope','evidence_of_operation','demonstrated_effectiveness','coverage_limitations','remaining_gaps_and_uncertainty','scoring_credit','source_slides']
check('Preuves et limites des contrôles',all(all(c.get(f) for f in cf) for c in controls),'Portée, opération, effet démontré, limites, écarts, incertitude et source')
check('Liens contrôles bidirectionnels',all(set(r['control_ids'])=={c['id'] for c in controls if r['id'] in c['risk_ids']} for r in risks),'Mêmes liens dans registre risques et registre contrôles')
check('Catalogue non crédité',all(c['catalogue_measure_implemented'] is False for c in controls) and not any(c.startswith('M') for r in risks for c in r['control_ids']),'Aucune mesure candidate utilisée comme contrôle réalisé')
measures=read('data/candidate_measures.json')
check('12 candidats et total préservés',len(measures)==12 and sum(m['cost_year_one_kmad'] for m in measures)==3670 and all('non mise en œuvre' in m['status'] for m in measures),'3 670 kMAD ; aucune sélection budgétaire')
check('Unités financières source intactes',[(f['low'],f['high'],f['unit']) for f in read('data/financial_inputs.json')['inputs']]==[(30,30,'kMAD/heure'),(120,120,'kMAD/heure'),(300,800,'kMAD/événement'),(15,80,'kMAD/cas'),(50,150,'MAD/dossier concerné')],'Pas MAD→kMAD tacite, ni tarif dossier appliqué aux documents')

states=[a for r in risks for a in r['assessment'].values()]
check('24 états séparés',len(states)==24 and all(set(r['assessment'])=={'inherent','current'} for r in risks),'Définitions distinctes et justification V propre à chaque état')
check('V justifiées séparément',all(a['likelihood']['rationale'] and a['likelihood']['assumption_id'] and a['likelihood']['confidence'] in 'ABC' for a in states),'Probabilité d’au moins un épisode métier annuel, jamais nombre d’alertes')
check('Six impacts justifiés par état',all(set(a['impact']['dimensions'])==set(DIMENSIONS) and all(q['rationale'] and q['confidence'] in 'ABC' for q in a['impact']['dimensions'].values()) for a in states),'Opérationnel, financier, confidentialité, intégrité, droit, réputation')
check('Hypothèses prospectives explicites',all(a['likelihood']['assumption_id'] in r['assumption_ids'] and 'pas intervalle statistique' in a['bounds_interpretation'] for r in risks for a in r['assessment'].values()),'Plages de travail, pas taux observés ou IC')
all_numeric=True;all_ranges=True;all_conf=True
for a in states:
    p=a['likelihood']['probability_working_range'];levels=a['likelihood']['levels'];dims=a['impact']['dimensions']
    all_ranges &= 0<=p['low']<=p['central']<=p['high']<=1 and all(1<=q['low']<=q['central']<=q['high']<=5 for q in dims.values())
    for k in ['low','central','high']:
        v=1+sum(p[k]>=b for b in [.05,.20,.50,.80]);impact=max(q[k] for q in dims.values());score=v*impact
        raw_band=['Faible','Modéré','Élevé','Critique'][sum(score>b for b in [4,9,15])]
        bi=max(BANDS.index(raw_band),2 if impact==4 else 3 if impact==5 else 0)
        c=a['results'][k]
        all_numeric &= levels[k]==v and c['impact']==impact and c['score']==score and c['raw_band']==raw_band and c['decision_band']==BANDS[bi]
    all_conf &= a['confidence']==max(a['likelihood']['confidence'],a['impact']['confidence']) and bool(a['score_rationale'])
check('Probabilités/classes et V×I recomputés',all_numeric,'72 calculs (24 états×3 bornes), recomposition indépendante des bandes et planchers')
check('Plages monotones et bornées',all_ranges,'V et chacune des six dimensions : bas<=central<=haut')
check('Confiance séparée des points',all_conf,'Agrégation de qualité V/I, pas ajout ou multiplicateur dans V×I')
check('Repères cœur correctement classés',all(financial_level(h*120)==level for h,level in [(12,3),(48,5),(8,3),(24,4),(72,5),(16,4),(96,5),(168,5)]),'Unités kMAD/h × heures, par épisode ; pas modèle annuel')
check('Ratios et replis cohérents',all(operational_level(h,t)==level for h,t,level in [(48,8,5),(12,8,4),(8,8,3),(24,8,5),(8,48,2),(48,48,3),(16,8,4),(96,8,5),(3,None,2),(6,None,3),(12,None,4),(48,None,5)]),'Tolérances P14 appliquées seulement aux services indiqués, fallback pour canaux/GED')
check('Exemples personnes correctement classés',privacy_level(100,0)==2 and privacy_level(300,0)==3 and privacy_level(5000,0)==4 and privacy_level(0,2500)==4 and privacy_level(0,20000)==5,'Personnes distinctes, catégories de gravité clairement hypothétiques')
changed=[r['id'] for r in risks if r['change_inherent_to_current']['score_delta']]
check('Écarts tous documentés',changed==['R01','R07'] and all(r['change_inherent_to_current']['rationale'] and r['change_inherent_to_current']['measured_reduction'] is False for r in risks),'Deux crédits de jugementC ; les dix écarts nuls sont aussi expliqués')
check('Deltas numériques exacts',all(r['change_inherent_to_current']['score_delta']==r['assessment']['current']['results']['central']['score']-r['assessment']['inherent']['results']['central']['score'] and r['change_inherent_to_current']['likelihood_delta']==r['assessment']['current']['likelihood']['levels']['central']-r['assessment']['inherent']['likelihood']['levels']['central'] and r['change_inherent_to_current']['impact_delta']==0 for r in risks),'Ni baisse silencieuse d’impact ni remise par confiance')
matrices=read('results/risk_matrices.json')
check('Deux matrices de25 cellules',set(matrices)=={'inherent','current'} and all(len(m['cells'])==25 and len({(c['likelihood'],c['impact']) for c in m['cells']})==25 for m in matrices.values()),'Échelle commune1–5')
check('12 placements uniques par matrice',all(Counter(x for c in m['cells'] for x in c['risk_ids'])==Counter(byid.keys()) for m in matrices.values()),'Aucun risque omis ou répété dans une matrice')
check('Placements conformes aux cotations',all(byid[rid]['assessment'][s]['likelihood']['levels']['central']==c['likelihood'] and byid[rid]['assessment'][s]['results']['central']['impact']==c['impact'] for s,m in matrices.items() for c in m['cells'] for rid in c['risk_ids']),'Coordonnées issues des points centraux ; bornes non cachées')
ranked=sorted(risks,key=lambda r:(-BANDS.index(r['assessment']['current']['results']['central']['decision_band']),-r['assessment']['current']['results']['central']['score'],-r['rank_tiebreak']['legal_verification_priority'],-r['rank_tiebreak']['shared_dependency_priority'],r['id']))
check('Classement reproductible',[r['id'] for r in ranked]==register['ranked_current_risk_ids'] and [r['preliminary_rank'] for r in ranked]==list(range(1,13)),'Bande, S, urgence documentaire juridique, dépendance, ID ; aucune pondération MAD')
counts=Counter(r['assessment']['current']['results']['central']['decision_band'] for r in risks)
check('Synthèse des niveaux actuelle',counts=={'Critique':4,'Élevé':8},'QuatreCritiques R02/R04/R06/R12, huitÉlevés')
check('Borne haute commande le circuit',all(r['decision_route']['upper_working_band']==r['assessment']['current']['results']['high']['decision_band'] and (('Conseil' in r['decision_route']['authority'])==(r['assessment']['current']['results']['high']['decision_band']=='Critique')) for r in risks),'Dix circuitsCritiques, R05/R10Élevés, sans remplacement du score central')
check('ConfianceC bloque acceptation',all('Pas d’acceptation ordinaire' in r['decision_route']['quality_gate'] for r in risks if r['assessment']['current']['confidence']=='C'),'OnzeC ; seulR05B, pas d’acceptation signée')
legal=read('data/legal_register.json');legalids={x['id'] for x in legal['retained_obligations']}
check('Liens juridiques précis conservés',all(set(r['legal_obligation_ids'])<=legalids for r in risks) and len(legalids)==12,'Sources/articles officiels restent dans registre Sprint2 non modifié')
check('Applicabilité conditionnelle maintenue',all(r['legal_assessment']['conditional_rules']==['JC01','JC02','JC03','JC04'] for r in risks) and byid['R08']['legal_assessment']['state']=='unresolved','Ni désignationIIV ni absence d’autorisation présumées')
check('Aucun manquement confirmé inventé',all(r['legal_assessment']['state']!='confirmed_mandatory_gap' for r in risks),'Le score ne dispense pas du droit ; pratiques dépendantes suspendues à preuve juridique')
check('Cibles réellement vides',all(r['target_residual']['score'] is None and r['target_residual']['impact'] is None and r['target_residual']['likelihood'] is None for r in risks),'Pas de résultats de traitement anticipés')
check('Règles anti-double-compte',len(trace['overlap_rules'])==5 and all(r['can_sum_financial_loss_with_other_risks'] is False for r in risks),'Pas de somme des indices, des heures partagées ou de R12 autonome')
selection=read('data/financial_risk_selection.json')
check('Deux risques sélectionnés et motivés',selection['selected_risk_ids']==['R02','R05'] and all(x['materiality'] and x['usable_inputs'] and x['missing'] and x['model_boundary'] for x in selection['selection']),'Matérialité et données, pas score seul ; modèles non commencés')
check('Pas de modèle financier exécuté',not any(p.suffix in ['.py','.xlsx','.ipynb'] for p in (ROOT/'models').rglob('*')),'Dossier modèles sans calculs ; repères de gravité dans le registre uniquement')
assumptions=read('data/risk_assumptions.json')['items']
check('12 hypothèses AR structurées',[x['id'] for x in assumptions]==[f'AR{i:02}' for i in range(1,13)] and all(x['verification_required'] and x['proposed_owner'] for x in assumptions),'Liens des plages vers questions et fonctions responsables')
md=(ROOT/'analysis/registre_risques.md').read_text(encoding='utf-8')
check('Registre lisible complet',re.findall(r'^### (R\d{2}) —',md,re.M)==list(byid) and md.count('**Inhérent —')==12 and md.count('**Actuel —')==12,'12 fiches,24 cotations, classements et liens')
check('Artefacts attendus présents',all((ROOT/f).is_file() for f in ['analysis/registre_controles_existants.md','analysis/tracabilite_risques.md','analysis/synthese_appreciation.md','analysis/selection_quantification.md','analysis/matrices_risques.md','results/matrice_inherent.svg','results/matrice_current.svg','results/matrice_inherent.png','results/matrice_current.png']),'Livrables consultables et modifiables, pas un simple plan')
review=read('results/matrices_visual_review.json')
check('Deux PNG réellement revus, empreintes valides',len(review['images'])==2 and all(x['inspected'] and sha(ROOT/x['file'])==x['sha256'] for x in review['images']),'Inspection consignée après affichage, indépendante du rendu')
req=read('data/requirements_matrix.json')
check('47 exigences suivies',[x['id'] for x in req]==[f'EX{i:02}' for i in range(1,48)] and all(x['planned_response_slides'] for x in req if x['id'] in ['EX42','EX43','EX44','EX45','EX46','EX47']),'Finances, cible, traitement et présentation restent partiels/non commencés')
check('Preuves de suivi résolues',all((ROOT/f).is_file() for x in req if x['id'].startswith('EX4') and x['id']>='EX42' for f in x['completion_evidence']),'Les liens de preuve Sprint3 sont des fichiers réels')
check('Anciennes hypothèses et décisions préservées',(ROOT/'analysis/registre_hypotheses.md').read_text(encoding='utf-8').startswith((ROOT/'results/historique/avant_sprint3/registre_hypotheses.md').read_text(encoding='utf-8-sig')) and (ROOT/'analysis/journal_decisions.md').read_text(encoding='utf-8').startswith((ROOT/'results/historique/avant_sprint3/journal_decisions.md').read_text(encoding='utf-8-sig')),'Ajout H26–H31, AR01–AR12, D28–D35 sans réécriture de l’historique')
check('État courant et prochaine limite explicites','Sprint3 achevé' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8') and 'attendre la consigne' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8'),'Sprint4 proposé, pas démarré ; aucune acceptation ou validation organisationnelle revendiquée')
result={'date':'2026-12-18','case_cutoff':'2026-11-30','scope':'Vérification documentaire, liens et calculs Sprint3 ; aucune validation empirique des probabilités, acceptation métier ou certification juridique.',
 'checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),'checks':checks,
 'material_limits':['Probabilités/gravités AR non calibrées et deux crédits de jugementC à confirmer','Rapports techniques/contrats absents, revue métier non réalisée','Critères et délégations proposés, droit conditionnel maintenu ; aucun score cible']}
(ROOT/'results/validation_sprint3.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Validation Sprint3','',f"**{result['checks_passed']}/{result['checks_total']} contrôles réussis** — 18 décembre2026 ; arrêté30/11/2026.",'',result['scope'],'',
 '| Contrôle | Résultat | Preuve / limite |','|---|---|---|']
lines+=['| '+c['check']+' | '+('OK' if c['passed'] else 'ÉCHEC')+' | '+c['evidence']+' |' for c in checks]
lines+=['','## Limites matérielles','']+['- '+s for s in result['material_limits']]
(ROOT/'results/validation_sprint3.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"{result['checks_passed']}/{result['checks_total']} contrôles réussis.")
for c in checks:
    if not c['passed']:print('ÉCHEC : '+c['check'])
if result['checks_passed']!=result['checks_total']:raise SystemExit(1)
