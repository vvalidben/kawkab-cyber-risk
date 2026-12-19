"""Validation du calcul, des supports et du rejeu ; ne certifie pas les hypothèses de risque."""
import copy
import gzip
import hashlib
import json
import math
import re
import statistics
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/finance';H=ROOT/'results/historique/avant_sprint4'
sys.path.insert(0,str(ROOT/'models'))
from financial_models import analytical_core,analytical_fraud,case_config,canonical
checks=[]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def near(a,b,rtol=1e-10,atol=1e-9):return math.isclose(a,b,rel_tol=rtol,abs_tol=atol)
def check(name,ok,evidence):checks.append({'check':name,'passed':bool(ok),'evidence':evidence})

inputs=read('data/financial_model_inputs.json');res=read('results/finance/model_results.json');rr=res['risks']
check('Original inchangé',sha(ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx')=='ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a','SHA-256 conservé depuis Sprint1')
check('Sources financières/P/I et critères préservés',all(sha(ROOT/p['path'])==p['sha256'] for p in inputs['input_provenance']['source_files']),'Empreintes au début du Sprint4 ; aucune estimation substituée aux faits')
check('Historique Sprint3 archivé',all((H/p).is_file() for p in ['PROJECT_STATE.md','README.md','registre_hypotheses.md','journal_decisions.md','risk_register.json','risk_assumptions.json','scoring_framework.json','requirements_matrix.json']),'État et registres avant ajout financier')
check('Critères figés conservés',(ROOT/'data/scoring_framework.json').read_bytes()==(H/'scoring_framework.json').read_bytes(),'Aucun changement de seuil après calculs financiers')
check('Horizon annuel explicite',inputs['horizon']=={'start':'2026-12-01','end':'2027-11-30','years':1.0} and inputs['case_cutoff']=='2026-11-30','Historique12 mois relatif séparé de la prévision')
check('Unités explicites',inputs['mad_per_kmad']==1000 and res['metadata']['unit'].startswith('kMAD'),'1 kMAD=1 000 MAD ; ARO en événements/an')
check('Deux modèles actuels exécutés',set(rr)=={'R02','R05'} and all(x['model_confidence']=='C' for x in rr.values()),'Pas une troisième ALE autonome R12 ni résiduel cible')
check('Entrées et script identifiés',res['metadata']['input_sha256']==sha(ROOT/'data/financial_model_inputs.json') and res['metadata']['script_sha256']==sha(ROOT/'models/financial_models.py'),'Résultats liés à la version réellement exécutée')
check('16 fiches paramétrées',len(inputs['assumptions'])==16 and [x['id'] for x in inputs['assumptions']]==[f'AF{i:02}' for i in range(1,17)] and all(all(a.get(k) for k in ['parameter','value_or_range','unit','source','rationale','confidence','sensitivity']) for a in inputs['assumptions']),'Chaque entrée matérielle a source, valeur/plage, rationale, qualité et sensibilité')
check('Événements et dépendances documentés',all(inputs[r]['event'] and inputs[r]['event_unit'] and inputs[r]['dependence'] and inputs[r]['exclusions'] for r in ['R02','R05']),'Cas, campagnes, cœur, branche de récupération séparés')
history=inputs['R05']['history']
check('Historique I02 conservé',history['cases']==14 and history['net_loss_kmad']==520 and sum(history['channels'].values())==14 and history['campaign_count'] is None,'6 centre/5 mobile/3 inconnus ; une population, nombre de campagnes inconnu')
check('Moyenne historique par cas',near(history['mean_net_loss_kmad_per_case'],520/14),'37,142857 kMAD/cas ; pas SLE520')
core=rr['R02']['analytical'];fraud=rr['R05']['analytical']
core_rate=4*((1-.35)**(-1/4)-1);core_sle=120*((1-.25)*(12+24+48)/3+.25*(48+96+168)/3)
fraud_rate=(14+2)/(1+.25);fraud_sle=(25+520/14+65)/3
check('SLE R02 recomputée',near(core['sle_kmad_per_event'],core_sle) and near(core_sle,5640),'Durée totale attendue47 h ×120 ; pas de durée R12 additionnée')
check('ARO R02 distincte de p',near(core['aro_events_per_year'],core_rate) and near(core['annual_probability_at_least_one'],.35) and not near(core_rate,.35),'Gamma-Poisson, ARO0,454835 épisodes/an, p35 %')
check('SLE R05 recomputée',near(fraud['sle_kmad_per_event'],fraud_sle) and not near(fraud_sle,520/14),'Espérance future42,38095 différente du mode historique37,142857')
check('ARO R05 calibrée et incertaine',near(fraud['aro_events_per_year'],fraud_rate) and near(fraud_rate,12.8),'Prior subjectif2/0,25 +14/1 ; pas14 futurs cas imposés')
check('ALE analytiques recomputées',near(core['ale_kmad_per_year'],core_rate*core_sle) and near(fraud['ale_kmad_per_year'],fraud_rate*fraud_sle),'SLE×ARO avec unité d’événement cohérente')
check('Conversion MAD/kMAD exacte',all(near(x['analytical']['ale_mad_per_year'],1000*x['analytical']['ale_kmad_per_year']) for x in rr.values()),'Pas d’échelle×1 000 omise ou appliquée deux fois')
check('F03 non ajouté au central',inputs['R02']['incremental_response_fraction']==0 and core['annual_response_increment_kmad']==0,'F02 inclut IT : faute de ventilation, aucun supplément F03 ; F01 exclu')
allocation=read('results/finance/response_allocation_sensitivity.json')
check('Allocation F03 conditionnelle calculée',[x['incremental_fraction'] for x in allocation]==[0,.5,1] and all(near(x['analytical']['ale_kmad_per_year'],core['ale_kmad_per_year']+x['incremental_fraction']*((300+500+800)/3)*core_rate) for x in allocation),'0/50/100 % réellement supplémentaires, autres paramètres centraux constants')
check('Paramètres sources sans plafond50',inputs['R05']['case_loss_bounds_kmad']['low']==15 and inputs['R05']['case_loss_bounds_kmad']['high']==80,'Fourchette F04 ; seuil P03 n’est pas plafond général')

samples={}
for risk in ['R02','R05']:
    s=rr[risk]['simulated'];a=rr[risk]['analytical'];path=OUT/rr[risk]['samples_file']
    sample=json.loads(gzip.decompress(path.read_bytes()));samples[risk]=sample;vals=sample['annual_loss_kmad'];n=len(vals)
    ordered=sorted(vals);mean=math.fsum(vals)/n
    check(risk+' :200 000 années à graine fixée',n==200000==s['trials'] and s['seed']==inputs['simulation']['seed_'+risk] and all(len(v)==n for v in sample.values()),'Vecteurs complets, tirages annuels, zéro événement possible')
    check(risk+' :échantillons intacts',hashlib.sha256(canonical(sample)).hexdigest()==s['sample_sha256'] and sha(path)==rr[risk]['gzip_sha256'],'Empreintes JSON et gzip des valeurs sauvegardées')
    check(risk+' :valeurs finies non négatives',all(math.isfinite(v) and v>=0 for v in vals) and all(type(v) is int and v>=0 for v in sample['annual_events']),'Pas de NaN, perte négative ou fréquence non entière')
    check(risk+' :statistiques recomputées',near(mean,s['mean']) and near(statistics.median(vals),s['median']) and near(statistics.stdev(vals),s['standard_deviation']),'Relecture des échantillons ; moyenne, médiane et écart type')
    # statistics.quantiles inclusif correspond au type7 ; contrôle indépendant de la fonction du moteur.
    hundred=statistics.quantiles(vals,n=100,method='inclusive')
    check(risk+' :percentiles ordonnés et corrects',near(hundred[89],s['p90']) and near(hundred[94],s['p95']) and s['median']<=s['p90']<=s['p95']<=s['p99']<=ordered[-1],'Interpolation type7 et ordre médiane/P90/P95/P99/max observé')
    delta=abs(mean-a['ale_kmad_per_year']);se=s['standard_deviation']/math.sqrt(n)
    check(risk+' :moyenne cohérente avec ALE',delta<=max(.01*a['ale_kmad_per_year'],5*se) and delta/a['ale_kmad_per_year']<.03,f'Écart relatif {100*delta/a["ale_kmad_per_year"]:.3f} %, tolérance max(1 % ALE,5 erreurs standards) et<3 %')
    check(risk+' :variance cohérente',abs(statistics.variance(vals)/a['annual_variance_kmad2']-1)<.05,'Second moment analytique incluant les paramètres annuels partagés ; tolérance5 %')
    nzero=sum(x==0 for x in vals)
    check(risk+' :années nulles reconnues',near(nzero/n,s['zero_loss_probability']) and all((x==0)==(c==0) for x,c in zip(vals,sample['annual_events'])),'Aucune perte d’un événement facturée à une année sans événement')
    check(risk+' :espérance fréquence cohérente',abs(statistics.fmean(sample['annual_events'])/a['aro_events_per_year']-1)<.03,'ARO simulée et ARO analytique<3 %')
    check(risk+' :queue non plafonnée au P95',s['p95']<max(vals) and 'pas pire cas' in s['percentile_warning'],'Le maximum simulé est lui-même seulement une observation synthétique')
    cases=rr[risk]['cases'];check(risk+' :jeux cohérents ordonnés',cases['low']['ale_kmad_per_year']<cases['central']['ale_kmad_per_year']<cases['high']['ale_kmad_per_year'],'Bas/central/haut distincts des percentiles ; haut R02 F03 conditionnel')

cs=samples['R02'];fs=samples['R05']
check('Bornes de coût R02 respectées',all(near(loss/hours,loss/hours) and 90*hours-1e-7<=loss<=150*hours+1e-7 if hours else loss==0 for loss,hours in zip(cs['annual_loss_kmad'],cs['annual_core_hours'])),'Seul coût horaire effectif90–150 ×durée totale, pas supplément caché')
check('Durées et branches R02 cohérentes',all(12*n-1e-7<=h<=168*n+1e-7 and 0<=bad<=n for h,n,bad in zip(cs['annual_core_hours'],cs['annual_events'],cs['annual_degraded_events'])),'Support total12–168 h/épisode ; branche jamais comptée comme épisode supplémentaire')
check('Pas de dépassement calendaire dans tirages livrés',max(cs['annual_core_hours'])<8760,'Sans dates simulées : ce contrôle ne prouve pas absence de chevauchement réel, hypothèse documentée')
check('Bornes nettes par cas R05 respectées',all(15*n-1e-7<=loss<=80*n+1e-7 and n==event for loss,n,event in zip(fs['annual_loss_kmad'],fs['annual_cases'],fs['annual_events'])),'15–80 kMAD/cas ; aucun ajout de réponse majeur/campagne au paiement central')
check('Répétition exacte de14/520 non imposée',len(set(fs['annual_cases']))>20 and len(set(fs['annual_loss_kmad']))>100000 and not near(fraud['ale_kmad_per_year'],520),'Fréquence et gravité aléatoires ;520 est calibration historique')
tails=read('results/finance/sensitivity_tail.json');oat=read('results/finance/sensitivity_ale.json')
check('Dix facteurs et13 variantes exécutés',len(oat)==10 and len(tails)==13 and all(v['trials']==50000 and v['seed']==20261300 for v in tails),'Espérance OAT et queues : dispersions, gravité partagée, dépendance, campagnes, support')
check('Espérances des variantes cohérentes',all(abs(v['simulated']['mean']-v['analytical']['ale_kmad_per_year'])<=max(.02*v['analytical']['ale_kmad_per_year'],5*v['simulated']['mean_monte_carlo_standard_error']) for v in tails),'Écarts comparés à la précision Monte-Carlo ; aucune différence matérielle inexpliquée')
group=next(v for v in tails if v['kind']=='grouped');corr=next(v for v in tails if v['kind']=='correlated')
check('Campagnes et cas ont même ALE',near(group['analytical']['ale_kmad_per_year'],fraud['ale_kmad_per_year']) and near(group['analytical']['mean_cases_per_event'],3) and near(group['analytical']['aro_events_per_year']*3,fraud['aro_events_per_year']),'4,2667 campagnes/an ×127,1429 kMAD/campagne ; pas14 campagnes historiques')
check('Queue campagnes augmente',group['simulated']['p95']>next(v['simulated']['p95'] for v in tails if v['risk_id']=='R05' and v['kind']=='base'),'Comparaison à même espérance et50k tirages ; effet structurel visible')
check('Dépendance R02 intégrée analytiquement',near(corr['analytical']['aro_events_per_year'],core_rate) and corr['analytical']['ale_kmad_per_year']>core['ale_kmad_per_year'] and near(corr['analytical']['ale_kmad_per_year'],core_rate*120*(.75*(2/3)*(28+.1*76)+.25*2*(28+.7*76))),'Moyennes marginales conservées ; E[lambda×gravité] augmente par covariance')
check('Quantiles variantes cohérents',all(v['simulated']['median']<=v['simulated']['p90']<=v['simulated']['p95']<=v['simulated']['p99'] for v in tails),'Tous les modèles alternatifs, pas seulement les deux centraux')

print('Rejeu complet du moteur dans results/finance/reproduction/…',flush=True)
command=[sys.executable,'-X','utf8',str(ROOT/'models/financial_models.py'),'--output',str(OUT/'reproduction')]
completed=subprocess.run(command,cwd=ROOT,check=False)
check('Script exécuté à nouveau avec succès',completed.returncode==0,'Même Python et graines, nouvelle exécution réelle complète')
names=['R02_results.json','R05_results.json','model_results.json','sensitivity_ale.json','sensitivity_tail.json','chart_data.json','annual_samples_R02.json.gz','annual_samples_R05.json.gz']
replay=[]
for name in names:
    original=OUT/name;reproduced=OUT/'reproduction'/name
    ok=reproduced.is_file() and original.read_bytes()==reproduced.read_bytes()
    replay.append({'file':name,'original_sha256':sha(original),'reproduced_sha256':sha(reproduced) if reproduced.exists() else None,'byte_identical':ok})
check('Huit sorties numériques reproduites à l’identique',all(x['byte_identical'] for x in replay),'Deux200k +treize50k, résultats et échantillons ; comparaison binaire, pas simple réemploi du fichier')
(OUT/'reproduction_check.json').write_text(json.dumps({'command':command,'files':replay,'success':all(x['byte_identical'] for x in replay)},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

chartdata=read('results/finance/chart_data.json')
check('CDF exactes aux abscisses sélectionnées',all(v['cdf_points'][0]['loss_kmad']==0 and near(v['cdf_points'][0]['cdf'],v['zero_mass']) and near(v['cdf_points'][-1]['cdf'],1) and all(x['loss_kmad']<=y['loss_kmad'] and x['cdf']<=y['cdf'] for x,y in zip(v['cdf_points'],v['cdf_points'][1:])) for v in chartdata.values()),'Valeurs répétées à zéro traitées au bord droit, aucune masse omise')
cm=read('results/finance/charts_manifest.json');review=read('results/finance/chart_visual_review.json')
check('Quatre graphiques PNG/SVG livrés',len(cm['charts'])==8 and all(sha(ROOT/x['file'])==x['sha256'] for x in cm['charts']),'Distribution, dépassement, sensibilité ALE et P95, fichiers réels')
check('Quatre PNG réellement inspectés',len(review['images'])==4 and all(x['inspected'] and sha(ROOT/x['file'])==x['sha256'] for x in review['images']),'Revue consignée après affichage, pas créée par génération')
pe=read('results/finance/plot_environment.json')
check('Dépendances et versions documentées',pe['matplotlib'] and pe['numpy'] and pe['plot_script_sha256']==sha(ROOT/'models/plot_financial_results.py') and all(x['name']+'=='+x['version'] in (ROOT/'models/requirements-plots.txt').read_text(encoding='utf-8') for x in pe['packages']),'Moteur standard Python séparé des dépendances graphiques locales')
register=read('data/risk_register.json');baseline=json.loads((H/'risk_register.json').read_text(encoding='utf-8-sig'))
stripped=copy.deepcopy(register);stripped['scoring_warning']=stripped.pop('scoring_warning_sprint3');stripped.pop('financial_assessment_sprint4')
for risk in stripped['risks']:risk.pop('financial_risk',None)
check('Cotations ordinales conservées sans altération',stripped==baseline,'Seuls champs financiers et avertissement courant ajoutés ; aucun score/rang/critère changé')
field=read('data/financial_risk_fields.json')
check('Champs financiers reliés aux résultats',field['modeled_risk_ids']==['R02','R05'] and all(next(x for x in register['risks'] if x['id']==rid)['financial_risk']==field['fields'][rid] and near(field['fields'][rid]['ale_kmad_per_year'],rr[rid]['analytical']['ale_kmad_per_year']) for rid in ['R02','R05']),'Une seule valeur ALE par modèle dans JSON central, overlay et registre')
check('R12 sans ALE autonome',field['fields']['R12']['standalone_ale_kmad_per_year'] is None and field['fields']['R12']['parent_model_risk_id']=='R02','Branche conditionnelle25 %, pas le p annuel global du scénarioR12')
check('Aucune cible financière ou agrégation',res['metadata']['portfolio_total'] is None and all(field['fields'][rid]['target_residual_ale'] is None and field['fields'][rid]['portfolio_sum_allowed'] is False for rid in ['R02','R05']),'Ni portefeuille de risques ni retour sur traitement prématuré')
check('Écart de probabilité R05 explicitement rapproché',field['fields']['R05']['reconciliation_with_ordinal_assessment']['model_probability']>.99 and field['fields']['R05']['reconciliation_with_ordinal_assessment']['previous_probability_central']==.9 and field['fields']['R05']['reconciliation_with_ordinal_assessment']['model_implied_likelihood_level']==5,'Divergence au-delà du hautAR05 antérieur documentée ; V5 inchangé, confiance financièreC')
check('Hypothèses et décisions antérieures préservées',all((ROOT/'analysis'/p).read_text(encoding='utf-8').startswith((H/p).read_text(encoding='utf-8-sig')) for p in ['registre_hypotheses.md','journal_decisions.md']),'Ajouts H32–H40, AF01–AF16 etD36–D44 après l’historique')
req=read('data/requirements_matrix.json')
check('52 exigences suivies',[r['id'] for r in req]==[f'EX{i:02}' for i in range(1,53)] and all(r['completion_evidence'] and r['planned_response_slides'] for r in req if r['id']>='EX48'),'Finance terminée, traitements/cibles/deck encore à venir')
check('Manuel et rapport réellement présents',all((ROOT/p).is_file() for p in ['models/README.md','analysis/quantification_financiere.md','analysis/hypotheses_financieres.md','models/requirements-plots.txt']),'Équations, hypothèses, paramètres, distributions, dépendances, supports, graines, instructions')
report=(ROOT/'analysis/quantification_financiere.md').read_text(encoding='utf-8')
check('Unités, limites et percentile expliqués','ni pire cas, ni plafond, ni intervalle de confiance' in report and '520 n’est pas une SLE' in report and 'aucun supplément' in report,'Vérité du modèle et précision de calcul séparées')
check('État courant et prochaine limite explicites','Sprint4 achevé' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8') and 'attendre la consigne' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8'),'Pas de choix de traitement, résiduel cible ou présentation commencé')
summary={'date':'2026-12-18','case_cutoff':'2026-11-30','checks_passed':sum(x['passed'] for x in checks),'checks_total':len(checks),
 'scope':'Contrôles de données, calculs, supports et rejeu numérique ; aucune validation empirique des paramètres, décision d’acceptation ou certification juridique.',
 'reproduction_success':all(x['byte_identical'] for x in replay),'checks':checks,
 'material_limits':['Fréquence centrale, prior fraude, formes de gravité et dépendances sont hypothèsesC','Une année de fraude agrégée, aucun regroupement ni montant individuel observé','Coûts horaires linéaires et supports de queue synthétiques, pas plafonds réels','Aucune cible résiduelle ni somme de portefeuille']}
(ROOT/'results/validation_sprint4.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Validation Sprint4','',f"**{summary['checks_passed']}/{summary['checks_total']} contrôles réussis** —18 décembre2026.",'',summary['scope'],'',
 '| Contrôle | Résultat | Preuve / portée |','|---|---|---|']
lines+=['| '+x['check']+' | '+('OK' if x['passed'] else 'ÉCHEC')+' | '+x['evidence']+' |' for x in checks]
lines+=['','## Reproduction','', 'Le modèle complet a été réellement relancé. Les huit sorties numériques sont comparées octet par octet ; voir `results/finance/reproduction_check.json`. Aucun rejeu de graphique n’est confondu avec une inspection visuelle.','',
 '## Limites matérielles','']+['- '+x for x in summary['material_limits']]
(ROOT/'results/validation_sprint4.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"{summary['checks_passed']}/{summary['checks_total']} contrôles réussis.",flush=True)
for x in checks:
    if not x['passed']:print('ÉCHEC : '+x['check'],flush=True)
if summary['checks_passed']!=summary['checks_total']:raise SystemExit(1)
