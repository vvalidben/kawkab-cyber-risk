"""Audit indépendant des liens, cotes, prix et sorties réellement reproduites."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import csv
import gzip
import json
import math
import statistics

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/sprint8'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,d):(ROOT/p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
checks=[]
def check(name,ok,detail=''):
    checks.append({'check':name,'passed':bool(ok),'detail':detail})
def near(a,b):return math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8)
def band(v,i):
    score=v*i
    raw='Faible' if score<=4 else 'Modéré' if score<=9 else 'Élevé' if score<=15 else 'Critique'
    return 'Critique' if i==5 else 'Élevé' if i==4 and score<16 else raw
def likelihood(p):return 1 if p<.05 else 2 if p<.2 else 3 if p<.5 else 4 if p<.8 else 5

register=read('data/risk_register.json');risks=register['risks']
evidence={e['id']:e for e in read('data/audit_evidence.json')}
incidents={e['id']:e for e in read('data/incidents.json')}
portfolio=read('data/treatment_portfolio.json');measures={m['id']:m for m in portfolio['measures']}
selected={k for k,m in measures.items() if m['selected']}
budget=read('data/treatment_budget.json')
road=read('data/treatment_roadmap.json');actions={a['id']:a for a in road['funded_actions']}
milestones={m['id']:m for m in road['milestones']}
target={t['risk_id']:t for t in read('data/target_residual_register.json')['risks']}
accept={a['risk_id']:a for a in read('data/proposed_acceptance_records.json')['records']}
indicators=read('data/kri_register.json')['indicators']
criteria=read('data/scoring_framework.json')
legal={j['id']:j for j in read('data/legal_register.json')['retained_obligations']}
check('Source originale inchangée',sha256((ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx').read_bytes()).hexdigest()=='ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a')
check('Barème de complétude : huit critères, total 20',len(read('data/grading_rubric.json')['criteria'])==8 and sum(c['points'] for c in read('data/grading_rubric.json')['criteria'])==20,'Aucune note de soutenance prédite.')
check('R01 à R12 uniques',len(risks)==12 and {r['id'] for r in risks}=={f'R{i:02}' for i in range(1,13)})
check('Événements et frontières distincts',len({r['threat_event'] for r in risks})==12 and all(r['scenario_boundary'] and r['business_consequence'] for r in risks),'L’unicité textuelle complète la revue humaine, sans la remplacer.')
check('Critères v1 préservés',criteria==read('results/historique/avant_sprint8/data/scoring_framework.json'))
check('Prix intégraux et IDs catalogue',len(measures)==12 and sum(m['cost_year_one_kmad'] for m in measures.values())==3670)
computed=sum(measures[mid]['cost_year_one_kmad'] for mid in selected)
check('Budget PA recomputé sans double charge',computed==2120==budget['selected_total_kmad'] and set(budget['selected_measure_ids'])==selected and len(budget['cost_lines'])==len(selected)==7)
check('Conversion MAD et marge',computed*1000==budget['selected_total_mad'] and 2200-computed==budget['headroom_kmad']==80 and budget['headroom_mad']==80000)
check('Coûts inconnus conservés inconnus',all(x['amount_kmad'] is None for x in budget['unpriced_commitments']))
check('M10 non financé et dépassement exact',not measures['M10']['selected'] and computed+measures['M10']['cost_year_one_kmad']==2270 and max(0,computed+150-2200)==70)
check('Feuille de route : mêmes sept lots et mêmes prix',set(actions)==selected and all(actions[k]['cost_year_one_kmad']==measures[k]['cost_year_one_kmad'] for k in selected))
for option in budget['alternatives']:
    check('Option '+option['id']+' : somme indépendante',sum(measures[k]['cost_year_one_kmad'] for k in set(option['measure_ids']))==option['cost_year_one_kmad'])
check('Fenêtres et T0 conditionnels',road['no_planned_outage_during_opening'] is True and all(a['implementation_window'] for a in actions.values()))
check('Références de dépendances existantes',all(d in milestones for m in milestones.values() for d in m['depends_on']) and all(d in milestones for a in actions.values() for d in a['dependencies']))
visiting=set();done=set()
def visit(node):
    if node in visiting:raise ValueError('Cycle '+node)
    if node in done:return
    visiting.add(node)
    for d in milestones[node]['depends_on']:visit(d)
    visiting.remove(node);done.add(node)
try:
    for key in milestones:visit(key)
    acyclic=True
except ValueError:
    acyclic=False
check('Dépendances sans cycle et jalons dans l’ordre',acyclic and all(milestones[d]['due_month']<=m['due_month'] for m in milestones.values() for d in m['depends_on']),'L’ordre intra-mois et les dates précises restent à planifier avant engagement.')
check('Horizon des travaux dans les douze mois',all(1<=a['start_month']<=a['end_month']<=12 for a in actions.values()))

trace=[]
for r in risks:
    rid=r['id'];evaluation=r['evaluation_sprint5'];acc=accept[rid]
    ev=[evidence[k] for k in r['evidence_ids']]
    inc=[incidents[k] for k in r['incident_ids']]
    source_slides=sorted({x['source_slide'] for x in ev+inc})
    check(rid+' : source / P / I / scénario',bool(ev) and all(1<=s<=21 and s in r['source_slides'] for s in source_slides))
    for state,a in [('inherent',r['assessment']['inherent']),('current',r['assessment']['current']),('target',r['target_residual'])]:
        for point in ['low','central','high']:
            p=a['likelihood']['probability_working_range'][point]
            v=a['likelihood']['levels'][point]
            impact=max(dim[point] for dim in a['impact']['dimensions'].values())
            result=a['results'][point]
            check(f'{rid} {state} {point} : V, max I, score et planchers',v==likelihood(p) and result['impact']==impact and result['score']==v*impact and result['decision_band']==band(v,impact))
    current=r['assessment']['current'];tar=r['target_residual']
    check(rid+' : états identiques entre registres',target[rid]['current']==current and target[rid]['target']==tar and evaluation['current_central']==current['results']['central'] and evaluation['target_central']==tar['results']['central'])
    rank=register['ranked_current_risk_ids'].index(rid)+1
    check(rid+' : rang cohérent',rank==evaluation['priority_rank'])
    funded=set(evaluation['options']['reduction']['funded_measures'])
    from_portfolio={mid for mid in selected if rid in measures[mid]['risk_ids']}
    credited=set(tar['selected_measure_ids'])
    check(rid+' : traitement / budget / feuille de route',funded==from_portfolio and funded<=set(actions) and credited<=funded,
          'R12 : M04/M12 restent des prérequis financés ; seuls M02/M07/M09 portent le crédit de vraisemblance, sans bénéfice chiffré des audits.' if rid=='R12' else '')
    check(rid+' : tests cibles référencés',set(tar['required_test_ids'])=={actions[mid]['effectiveness_test_id'] for mid in credited} and bool(tar['all_prerequisites_required']) and set(tar['all_prerequisites_required'])<=set(milestones) and tar['annual_probability_is_measured'] is False)
    check(rid+' : propriétaire et acceptation non signée',acc['business_owner_proposed']==r['business_risk_owner']['proposed_function'] and acc['status']=='PROPOSITION_NON_APPROUVEE' and acc['accepted'] is False and acc['signatory'] is None and acc['actual_decision_date'] is None)
    upper=current['results']['high']['decision_band']
    check(rid+' : autorité suit la borne haute',('Conseil' in acc['authorized_decision_maker_proposed'] if upper=='Critique' else 'DG' in acc['authorized_decision_maker_proposed']) and acc['maximum_temporary_days']==(30 if upper=='Critique' else 90))
    kris=[k['id'] for k in indicators if rid in k['risk_ids']]
    check(rid+' : KRI relié et documenté',bool(kris) and all(k['formula'] and k['owner'] and k['frequency'] and k['data_source'] for k in indicators if k['id'] in kris))
    check(rid+' : obligations identifiées',set(r['legal_obligation_ids'])<=set(legal))
    def compact(a):
        c=a['results']['central'];return f"V{a['likelihood']['levels']['central']}/I{c['impact']}/S{c['score']} {c['decision_band']}"
    trace.append({'risk_id':rid,'source_slides':source_slides,'evidence_ids':r['evidence_ids'],'incident_ids':r['incident_ids'],
                  'scenario':r['title'],'inherent':compact(r['assessment']['inherent']),'current':compact(current),
                  'priority':rank,'funded_treatments':sorted(funded),'unfunded_candidates':evaluation['options']['reduction']['unfunded_candidates'],
                  'budget_kmad_not_additive_across_risks':sum(measures[m]['cost_year_one_kmad'] for m in funded),
                  'roadmap':[{'measure':m,'months':[actions[m]['start_month'],actions[m]['end_month']],'dependencies':actions[m]['dependencies']} for m in sorted(funded)],
                  'target':compact(tar),'target_credit_measures':sorted(credited),'funded_without_numeric_credit':sorted(funded-credited),'required_target_gates':tar['all_prerequisites_required'],'owner':acc['business_owner_proposed'],'acceptance_record':acc['id'],
                  'authority_proposed':acc['authorized_decision_maker_proposed'],'acceptance_signed':False,'kri_ids':kris,
                  'risk_appendix':f'A{int(rid[1:])+4:02}','source_register':'data/risk_register.json'})
check('Bandes actuelles exactes',Counter(r['assessment']['current']['results']['central']['decision_band'] for r in risks)=={'Critique':5,'Élevé':7})
check('Bandes cibles exactes',Counter(r['target_residual']['results']['central']['decision_band'] for r in risks)=={'Critique':3,'Élevé':8,'Modéré':1})
check('Aucun KRI non mesuré réputé vert',all(k['measurement_deployed_by_this_sprint'] is False and k['data_quality_rule'] for k in indicators))
pra=read('data/cyber_recovery_plan.json')
check('PRA conçu et jamais réputé prêt ou exécuté',pra['ready_for_safe_execution'] is False and all(v is False for v in pra['actual_execution'].values()))
check('Aucune restauration sûre présumée',all(c['safe_recovery_verified'] is False for c in pra['capabilities']))
check('Capacités proposées seulement liées aux lots PA',all(set(c['linked_selected_measures'])<=selected for c in pra['capabilities']))
check('M10 et ressources inconnues explicites',len(pra['gaps'])==10 and any('M10' in json.dumps(c,ensure_ascii=False) and 'exclu' in json.dumps(c,ensure_ascii=False).lower() for c in pra['capabilities']))

inputs=read('data/financial_model_inputs.json')
financial=read('results/finance/model_results.json')
numerical=['R02_results.json','R05_results.json','model_results.json','sensitivity_ale.json','sensitivity_tail.json','chart_data.json','annual_samples_R02.json.gz','annual_samples_R05.json.gz']
replay=[]
for name in numerical:
    original=ROOT/'results/finance'/name;actual=OUT/'reproduction'/name
    same=actual.exists() and original.read_bytes()==actual.read_bytes()
    check('Reproduction réelle : '+name,same)
    replay.append({'file':name,'original_sha256':sha256(original.read_bytes()).hexdigest(),'reproduced_sha256':sha256(actual.read_bytes()).hexdigest() if actual.exists() else None,'byte_identical':same})
tri=lambda d:(d['low']+d['mode']+d['high'])/3
c=inputs['R02'];f=inputs['R05'];freq=c['frequency'];q=c['recovery_degraded_probability']['mean']
aro2=freq['gamma_shape']*((1-freq['p_at_least_one'])**(-1/freq['gamma_shape'])-1)
sle2=tri(c['hourly_cost_kmad'])*((1-q)*tri(c['normal_duration_hours'])+q*tri(c['degraded_duration_hours']))+c['incremental_response_fraction']*tri(c['response_cost_kmad'])
aro5=(f['frequency']['prior_shape']+f['history']['cases'])/(f['frequency']['prior_rate_years']+f['history']['observation_years'])
sle5=tri(f['annual_mean_severity_kmad'])
for rid,aro,sle in [('R02',aro2,sle2),('R05',aro5,sle5)]:
    a=financial['risks'][rid]['analytical'];s=financial['risks'][rid]['simulated']
    check(rid+' : ARO / SLE / ALE indépendantes',near(a['aro_events_per_year'],aro) and near(a['sle_kmad_per_event'],sle) and near(a['ale_kmad_per_year'],aro*sle) and near(a['ale_mad_per_year'],1000*aro*sle))
    sample=json.loads(gzip.decompress((OUT/'reproduction'/f'annual_samples_{rid}.json.gz').read_bytes()))
    values=sample['annual_loss_kmad'];ordered=sorted(values);n=len(values)
    mean=math.fsum(values)/n
    def percentile(p):
        pos=(n-1)*p;k=math.floor(pos);return ordered[k]+(ordered[min(k+1,n-1)]-ordered[k])*(pos-k)
    check(rid+' : 200 000 valeurs finies',n==200000 and all(math.isfinite(x) and x>=0 for x in values))
    check(rid+' : moyenne, médiane, P90, P95 et P99',near(mean,s['mean']) and near(statistics.median(values),s['median']) and all(near(percentile(p),s[key]) for p,key in [(.9,'p90'),(.95,'p95'),(.99,'p99')]))
    check(rid+' : écart de moyenne dans la précision MC',abs(mean-aro*sle)<=5*statistics.stdev(values)/math.sqrt(n))
    check(rid+' : P95 inférieur au maximum simulé',s['p95']<max(values),'Type 7 par interpolation, pas plafond ni intervalle de confiance.')
    check(rid+' : masse à zéro cohérente',near(sum(v==0 for v in values)/n,s['zero_loss_probability']) and all((v==0)==(count==0) for v,count in zip(values,sample['annual_events'])))
check('Double comptage explicitement évité',c['incremental_response_fraction']==0 and f['history']['cases']==sum(f['history']['channels'].values())==14 and financial['metadata']['portfolio_total'] is None)
check('Pas de baisse financière cible inventée',all(r['financial_risk']['target_residual_ale'] is None for r in risks if r['id'] in {'R02','R05'}))
save('results/sprint8/reproduction_check.json',{'command':'python -X utf8 models/financial_models.py --output results/sprint8/reproduction','python':'3.14.7','trials_central_per_risk':200000,'sensitivity_runs':13,'trials_per_sensitivity':50000,'files':replay,'success':all(x['byte_identical'] for x in replay)})
save('results/sprint8/traceability_chain.json',{'date':'2026-12-19','note':'Montants par risque non additionnables : lots partagés facturés une fois au portefeuille. Propriétaires et acceptations proposés.','risks':trace})
with (OUT/'traceability_chain.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    fields=['risk_id','source_slides','evidence_ids','incident_ids','inherent','current','priority','funded_treatments','unfunded_candidates','target','owner','acceptance_record','authority_proposed','acceptance_signed','kri_ids','risk_appendix']
    writer=csv.DictWriter(stream,fieldnames=fields,delimiter=';');writer.writeheader()
    for row in trace:
        writer.writerow({k:json.dumps(row[k],ensure_ascii=False) if isinstance(row[k],list) else row[k] for k in fields})
report={'date':'2026-12-19','scope':'Audit de calcul et de cohérence documentaire, pas validation empirique ni note d’examen.',
        'checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),'checks':checks}
save('results/sprint8/numerical_traceability_audit.json',report)
for c in checks:
    if not c['passed']:print('ÉCHEC',c['check'],c['detail'])
print(f"{report['checks_passed']}/{report['checks_total']} contrôles numériques et de traçabilité.")
raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
