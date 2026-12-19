"""Vérification documentaire et limites de critères, sans scénario coté."""
import hashlib
import json
from datetime import date,timedelta
from pathlib import Path
from urllib.parse import urlparse
from risk_criteria import assess,financial_level,likelihood_level,operational_level,privacy_level,raw_band,DIMENSIONS,BANDS

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def read(name):return json.loads((ROOT/'data'/name).read_text(encoding='utf-8-sig'))
def check(name,passed,evidence):checks.append({'check':name,'passed':bool(passed),'evidence':evidence})
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def rejects(fn,*args):
    try:fn(*args)
    except ValueError:return True
    return False

raw=read('source_extraction.json');source=ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx'
check('Original source préservé',sha(source)==raw['sha256']=='ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a','Empreinte identique à Sprint1')
check('21 slides et registres P/I conservés',len(raw['slides'])==21 and len(read('audit_evidence.json'))==15 and len(read('incidents.json'))==5,'Aucune donnée source remplacée par une estimation')
check('Transcriptions P/I inchangées',all(e['finding_verbatim'] in raw['slides'][e['source_slide']-1]['paragraphs'] for e in read('audit_evidence.json')) and all(e['consequence_verbatim'] in raw['slides'][7]['paragraphs'] for e in read('incidents.json')),'Comparaison à l’extraction d’origine')
check('État et registres Sprint1 archivés',all((ROOT/'results/historique/avant_sprint2'/f).is_file() for f in ['PROJECT_STATE.md','README.md','requirements_matrix.json','matrice_exigences_validation.md','registre_hypotheses.md','journal_decisions.md']),'Copies antérieures conservées')
cfg=read('scoring_framework.json');policy=read('acceptance_framework.json')
check('Arrêté et horizon séparés',cfg['case_cutoff']=='2026-11-30' and cfg['likelihood_horizon_start']=='2026-12-01' and cfg['likelihood_horizon_end']=='2027-11-30','Fenêtre de douze mois fixe ; lancement M1 distinct')
check('Critères explicitement antérieurs aux cotations',not cfg['scenario_scores_created'] and not (ROOT/'data/risk_register.json').exists(),'Aucun R01–R12 coté dans ce sprint')
inventory=read('service_asset_inventory.json')
check('Six services avec propriétaires et chaînes',len(inventory['services'])==6 and all(s['owner'] and s['business_assets'] and s['support_assets'] and s['providers'] for s in inventory['services']),'Service → information → systèmes → dépendances')
bids={a['id'] for a in inventory['business_assets']};tids={a['id'] for a in inventory['support_assets']};pids={p['id'] for p in inventory['providers']}
check('Actifs métier et supports séparés',len(bids)==6 and len(tids)==21 and not bids&tids and all(a['type'] for a in inventory['support_assets']),'Six ensembles métier ; 21 supports dont un organisationnel')
check('Références de l’inventaire valides',all(set(s['business_assets'])<=bids and set(s['support_assets'])<=tids and set(s['providers'])<=pids for s in inventory['services']),'Aucun ID de service-support/fournisseur orphelin')
check('Besoins C/I/D distincts de la cotation',all(len(s['cia'])==3 and all(n in (1,2,3) for n in s['cia']) for s in inventory['services']) and all(set(a['cia_needs'])==set('CID') and all(n in (1,2,3) for n in a['cia_needs'].values()) for a in inventory['business_assets']+inventory['support_assets']),'Échelle de besoin1–3, justification et statut proposés')
check('Liens inférés identifiés',all(len(s['support_links'])==len(s['support_assets']) and all(l['evidence_status'] and not l['critical_path_validated'] for l in s['support_links']) for s in inventory['services']),'Pas de topologie technique déclarée auditée')
check('Tolérances métier conservées',[(s['maximum_interruption_hours'],s['tolerated_data_loss_minutes']) for s in inventory['services'][:3]]==[(8,30),(24,60),(48,240)] and all(s['maximum_interruption_hours'] is None for s in inventory['services'][3:]),'P14 conservé ; pas de RTO inventé pour les autres services')
check('Tous les supports critiques du périmètre représentés',{'T01','T03','T04','T05','T06','T07','T10','T12','T14','T16','T17','T18','T19'}<=tids,'Cœur, mobile, portail, API, GED, IAM, secours, sauvegardes et tiers')

legal=read('legal_register.json');obligations=legal['retained_obligations'];sources={s['id']:s for s in legal['sources']}
required=['requirement_paraphrase','exact_provision','official_url','legal_status','date_status','applicability_rationale','case_evidence','required_action','responsible_function','uncertainty']
check('Au moins quatre obligations distinctes précisément sourcées',len(obligations)==12 and len({o['id'] for o in obligations})==12 and all(all(o.get(k) for k in required) for o in obligations),'Douze fiches J01–J12 complètes, contre minimum quatre')
check('Sources officielles exclusivement',all(urlparse(s['url']).hostname in ['www.cndp.ma','www.acaps.ma','acaps.ma','www.dgssi.gov.ma'] for s in sources.values()),'CNDP, ACAPS, DGSSI ; aucune piste non officielle retenue comme norme')
check('Dates de recherche et de droit distinctes',legal['research_date']=='2026-12-18' and legal['cutoff']=='2026-11-30' and all(o['research_date']=='2026-12-18' and o['cutoff']=='2026-11-30' for o in obligations),'Pas d’application rétroactive d’une nouveauté postérieure à l’arrêté')
check('Obligations retenues avec dates publiées ou effet explicite',all(sources[o['source_id']].get('publication_date') or sources[o['source_id']].get('effective_date') for o in obligations) and all(date.fromisoformat(sources[o['source_id']].get('effective_date') or sources[o['source_id']]['publication_date'])<=date(2026,11,30) for o in obligations),'Dates certaines antérieures à l’arrêté ; réserves de consolidation explicites')
check('Instruction cyber distincte des orientations',sources['SJ04']['effective_date']=='2024-01-01' and len([o for o in obligations if o['source_id']=='SJ04'])==6 and not any(o['source_id']=='SJ09' for o in obligations),'Art.1 et22 vérifiés ; orientations non comptées')
check('Quatre branches conditionnelles maintenues',len(legal['conditional_rules'])==4 and all(c['trigger'] and c['uncertainty'] and c['provisions'] for c in legal['conditional_rules']),'IIV/public, DNSSI, cloud et opérateurs ; aucune applicabilité universelle présumée')
check('Champ cloud et transition non confondus',all(term in legal['conditional_rules'][2]['dates'] for term in ['21/08/2025','21/08/2027','24']) and 'JC03' not in {o['id'] for o in obligations},'Repère de transition calculé et date opposable à confirmer ; non retenu comme manquement')
valid_evidence={f'P{i:02}' for i in range(1,16)}|{f'I{i:02}' for i in range(1,6)}
check('Liens juridiques vers preuves existantes',all(set(o['case_evidence'])<=valid_evidence for o in obligations),'Aucun P/I inventé dans le registre juridique')
manifest=json.loads((ROOT/'sources/juridique/download_manifest.json').read_text(encoding='utf-8'))
downloaded=[m for m in manifest if m['status']=='downloaded']
check('Six PDF archivés avec empreintes vérifiées',len(downloaded)==6 and all(sha(ROOT/'sources/juridique'/m['file'])==m['sha256'] for m in downloaded),'CNDP/ACAPS ; trois échecs DGSSI conservés sans copie prétendue')
review=read('legal_visual_review.json')
check('Six pages de l’instruction inspectées et tracées',len(review['pages'])==6 and all(p['inspected'] and sha(ROOT/p['file'])==p['sha256'] for p in review['pages']) and sha(ROOT/review['source_file'])==review['source_sha256'],'Rendu PDF local, affichage réel des pages1–6 ; journal de lecture')

check('Bornes de vraisemblance sans trou',[(p,likelihood_level(p)) for p in (0,.049999,.05,.199999,.2,.499999,.5,.799999,.8,1)]==[(0,1),(.049999,1),(.05,2),(.199999,2),(.2,3),(.499999,3),(.5,4),(.799999,4),(.8,5),(1,5)],'0/5/20/50/80/100 %, bornes supérieures cohérentes')
check('Bornes financières et unités',[(n,financial_level(n)) for n in (0,99.99,100,499.99,500,1499.99,1500,4999.99,5000)]==[(0,1),(99.99,1),(100,2),(499.99,2),(500,3),(1499.99,3),(1500,4),(4999.99,4),(5000,5)],'Par épisode et avant arrondi, en kMAD')
check('Rapports d’interruption cohérents',[operational_level(h,8) for h in (0,.8,.80001,4,4.0001,8,8.0001,16,16.0001)]==[1,1,2,2,3,3,4,4,5] and operational_level(0,8,True)==5,'Tolérance8 h : niveaux et plancher de dommage grave')
check('Repli opérationnel documenté',[operational_level(h) for h in (0,1,1.01,4,4.01,8,8.01,24,24.01)]==[1,1,2,2,3,3,4,4,5],'1/4/8/24 h seulement si tolérance inconnue, confiance C prescrite au texte')
check('Population confidentialité distincte des documents',[privacy_level(n,0) for n in (10,11,100,101,1000,1001,100000,100001)]==[1,2,2,3,3,4,4,5] and [privacy_level(0,n) for n in (0,1,10,11,100,101,10000,10001)]==[1,2,2,3,3,4,4,5],'Deux catégories de personnes, critère grave5 et dénominateur explicite')
check('Entrées invalides non cotées en silence',rejects(likelihood_level,-.01) and rejects(likelihood_level,1.01) and rejects(financial_level,None) and rejects(financial_level,-1) and rejects(operational_level,1,0) and rejects(privacy_level,-1,0),'Inconnues/valeurs invalides ne deviennent pas un niveau1')
combo=[]
for v in range(1,6):
    for i in range(1,6):
        result=assess(v,{d:i for d in DIMENSIONS},'A')
        combo.append({'test_v':v,'test_i':i,**result})
check('25 combinaisons abstraites et calcul max',len(combo)==25 and all(r['score']==r['test_v']*r['test_i'] and r['impact']==r['test_i'] for r in combo) and assess(2,dict(zip(DIMENSIONS,[1,2,3,2,1,1])))['score']==6,'Essais de règles uniquement, aucun scénario de Kawkab')
check('Bandes exhaustives et planchers',all(raw_band(s) in BANDS for s in range(1,26)) and assess(1,{d:4 for d in DIMENSIONS})['decision_band']=='Élevé' and assess(1,{d:5 for d in DIMENSIONS})['decision_band']=='Critique','V1/I4 brut4→Élevé ; V1/I5 brut5→Critique')
a=assess(3,{d:3 for d in DIMENSIONS},'A');c=assess(3,{d:3 for d in DIMENSIONS},'C')
check('Confiance ne remplace pas V ni le score',a['score']==c['score']==9 and a['raw_band']==c['raw_band'] and 'Pas d’acceptation ordinaire' in c['acceptance'],'Même V/I donne même9 ; seul circuit de preuve/acceptation change')
gap=assess(1,{d:1 for d in DIMENSIONS},'A','confirmed_mandatory_gap')
unknown=assess(None,{d:None for d in DIMENSIONS})
check('Droit et inconnues traités séparément',gap['score']==1 and 'Non acceptable' in gap['acceptance'] and unknown['score'] is None and unknown['confidence']=='C','Écart impératif non accepté malgré score bas ; pas de score fabriqué')
check('Durées, revues et autorités cohérentes',[(b['max_days'],b['review_days']) for b in policy['bands']]==[(365,180),(180,90),(90,30),(30,7)] and all(b['review_days']<=b['max_days'] for b in policy['bands']) and not policy['consultants_can_accept'] and not policy['automatic_renewal_allowed'],'H23 : délégations proposées, dates réelles et expiration obligatoire')
check('Aucune acceptation ni réalisation cible présumée',policy['effective_decisions']==[] and 'conditionnelle' in policy['target_acceptance'],'La cible ne réduit pas l’actuel avant réalisation/tests')
matrix=read('requirements_matrix.json')
check('41 exigences et artefacts de preuve présents',[r['id'] for r in matrix]==[f'EX{i:02}' for i in range(1,42)] and all((ROOT/p).is_file() for r in matrix for p in r['completion_evidence']),'EX01–EX36 conservés, EX37–EX41 ajoutés')
check('Documents de gouvernance sauvegardés',all((ROOT/f).is_file() for f in ['analysis/contexte_evaluation.md','analysis/inventaire_services_actifs.md','analysis/registre_juridique.md','analysis/methodologie_criteres.md','analysis/cadre_acceptation.md','PROJECT_STATE.md']),'Contexte, inventaire, droit, critères et acceptation')
check('Aucun modèle financier ou deck commencé',not list((ROOT/'models').glob('*.*')) and not list((ROOT/'deliverables').glob('*.*')),'Pas de quantification ou de présentation hors sprint')

result={'sprint':2,'date':'2026-12-18','scope':'Contexte et critères avant cotation ; contrôles documentaires et essais abstraits',
        'checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),'checks':checks,
        'limitations':['Contexte, besoins et délégations proposés, pas adoptés par les organes fictifs.',
                      'Applicabilité conditionnelle et preuves de conformité du cas ouvertes ; réserves de consolidation et de date opposable cloud explicites.',
                      'La réussite des essais de calcul n’est pas une validation juridique ni une appréciation des scénarios à venir.']}
(ROOT/'results/validation_sprint2.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(ROOT/'results/criteria_boundary_checks.json').write_text(json.dumps({'scope':'25 essais abstraits de V/I, pas risques Kawkab','combinations':combo},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Vérification du Sprint 2','',f"18 décembre 2026 — **{result['checks_passed']}/{len(checks)} contrôles réussis**.",'',result['scope']+'.','',
       '| Contrôle | Résultat | Éléments vérifiés |','|---|---|---|']
lines += [f"| {c['check']} | {'OK' if c['passed'] else 'ÉCHEC'} | {c['evidence']} |" for c in checks]
lines += ['', '## Limites matérielles','']+['- '+l for l in result['limitations']]+['',
       'Les six pages numérisées ACAPS ont été lues visuellement ; les essais de frontières et les25 combinaisons vérifient la cohérence de la méthode uniquement. Aucun Rxx n’est coté, aucune acceptation d’entreprise n’est signée. Les informations encore nécessaires sont dans les registres et PROJECT_STATE.']
(ROOT/'results/validation_sprint2.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"Sprint 2 : {result['checks_passed']}/{len(checks)} contrôles réussis.")
for c in checks:
    if not c['passed']:print('ÉCHEC : '+c['check'])
raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
