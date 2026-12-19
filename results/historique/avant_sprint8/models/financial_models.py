"""Modèles annuels actuels R02/R05. Bibliothèque standard ; exécutable sans Matplotlib."""
import argparse
import bisect
import copy
import gzip
import hashlib
import json
import math
import platform
import random
import statistics
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def load_inputs():return json.loads((ROOT/'data/financial_model_inputs.json').read_text(encoding='utf-8'))
def canonical(obj):return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')
def digest(obj):return hashlib.sha256(canonical(obj)).hexdigest()
def save(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def tri_spec(v):return dict(distribution='triangular',low=float(v[0]),mode=float(v[1]),high=float(v[2]))
def tri_mean(t):return (t['low']+t['mode']+t['high'])/3
def tri_variance(t):
    a,m,b=t['low'],t['mode'],t['high']
    return (a*a+m*m+b*b-a*m-a*b-m*b)/18
def tri_draw(rng,t):return t['low'] if t['low']==t['high'] else rng.triangular(t['low'],t['high'],t['mode'])
def quantile(sorted_values,p):
    h=(len(sorted_values)-1)*p;j=math.floor(h);f=h-j
    return sorted_values[j]*(1-f)+sorted_values[min(j+1,len(sorted_values)-1)]*f
def poisson(rng,lam):
    # Somme de Poisson de taux<=20 : aucun sous-flux/overflow de exp(-lambda).
    if not math.isfinite(lam) or lam<0:raise ValueError('Taux Poisson fini positif requis.')
    n=0
    while lam>0:
        rate=min(lam,20.0);threshold=math.exp(-rate);product=1.0;k=0
        while product>threshold:product*=rng.random();k+=1
        n+=k-1;lam-=rate
    return n
def geometric(rng,mean):
    if mean==1:return 1
    return 1+int(math.log1p(-rng.random())/math.log1p(-1/mean))
def gamma_parameters_core(config):
    f=config['frequency'];k=f['gamma_shape'];mean=k*math.expm1(-math.log1p(-f['p_at_least_one'])/k)
    return k,mean/k
def case_config(inputs,risk_id,case='central'):
    c=copy.deepcopy(inputs[risk_id]);override=inputs['cases'][risk_id][case]
    if risk_id=='R02':
        for key,val in override.items():
            if key=='p_at_least_one':c['frequency'][key]=val
            elif key=='q_mean':c['recovery_degraded_probability']['mean']=val
            elif isinstance(val,list):c[key]=tri_spec(val)
            else:c[key]=val
    else:
        for key,val in override.items():
            if key=='annual_case_rate_mean':c['frequency']['posterior_rate_years']=c['frequency']['posterior_shape']/val
            elif isinstance(val,list):c[key]=tri_spec(val)
            else:c[key]=val
    return c
def validate_config(c,risk):
    def valid_tri(t):return 0<=t['low']<=t['mode']<=t['high']
    if risk=='R02':
        assert 0<c['frequency']['p_at_least_one']<1 and c['frequency']['gamma_shape']>0
        assert all(valid_tri(c[k]) for k in ['hourly_cost_kmad','normal_duration_hours','degraded_duration_hours','response_cost_kmad'])
        assert 0<=c['incremental_response_fraction']<=1
        q=c['recovery_degraded_probability'];assert 0<q['mean']<1 and q['concentration']>0
    else:
        f=c['frequency'];assert f['posterior_shape']>0 and f['posterior_rate_years']>0
        t=c['annual_mean_severity_kmad'];b=c['case_loss_bounds_kmad']
        assert valid_tri(t) and b['low']<t['low']<=t['high']<b['high']
        assert c['conditional_severity']['concentration']>0

def analytical_core(c,positive_dependence=False):
    validate_config(c,'R02');k,theta=gamma_parameters_core(c);el=k*theta;el2=el*el+k*theta*theta
    cm=tri_mean(c['hourly_cost_kmad']);c2=cm*cm+tri_variance(c['hourly_cost_kmad'])
    dn=tri_mean(c['normal_duration_hours']);dg=tri_mean(c['degraded_duration_hours'])
    dn2=dn*dn+tri_variance(c['normal_duration_hours']);dg2=dg*dg+tri_variance(c['degraded_duration_hours'])
    rm=tri_mean(c['response_cost_kmad']);r2=rm*rm+tri_variance(c['response_cost_kmad']);a=c['incremental_response_fraction']
    qspec=c['recovery_degraded_probability'];z=[(1,1,qspec['mean'])]
    if positive_dependence:z=[(.75,2/3,.10),(.25,2,.70)]
    ale=second=event_duration_sum=pzero=0.0
    for weight,rate_multiplier,q in z:
        eqvar=q*(1-q)/(qspec['concentration']+1)
        dm=dn+q*(dg-dn);d2=(1-q)*dn2+q*dg2
        y=cm*dm+a*rm;y2=c2*d2+2*a*cm*dm*rm+a*a*r2
        conditional_m2=c2*(dm*dm+eqvar*(dg-dn)**2)+2*a*cm*dm*rm+a*a*rm*rm
        ale+=weight*el*rate_multiplier*y
        second+=weight*(el*rate_multiplier*y2+el2*rate_multiplier**2*conditional_m2)
        event_duration_sum+=weight*el*rate_multiplier*dm
        pzero+=weight*(1+theta*rate_multiplier)**(-k)
    return {'risk_id':'R02','unit':'kMAD','event_unit':'épisode central','sle_kmad_per_event':ale/el,
      'aro_events_per_year':el,'ale_kmad_per_year':ale,'ale_mad_per_year':ale*1000,
      'annual_variance_kmad2':second-ale*ale,'annual_probability_at_least_one':1-pzero,
      'mean_duration_event_weighted_hours':event_duration_sum/el,'frequency_gamma_shape':k,'frequency_gamma_scale':theta,
      'additional_response_expected_kmad_per_event':a*rm,'annual_response_increment_kmad':el*a*rm,
      'formula':'E[sum(Y_i)] ; indépendance centrale lambda/(q,coût). Variante dépendante : somme conditionnelle par environnement ; SLE pondérée par fréquence.',
      'confidence':'C'}
def analytical_fraud(c,grouped=False):
    validate_config(c,'R05');f=c['frequency'];alpha=f['posterior_shape'];beta=f['posterior_rate_years']
    rate=alpha/beta;rate2=rate*rate+alpha/(beta*beta)
    mt=c['annual_mean_severity_kmad'];mu=tri_mean(mt);mu2=mu*mu+tri_variance(mt)
    a,b=c['case_loss_bounds_kmad']['low'],c['case_loss_bounds_kmad']['high'];k=c['conditional_severity']['concentration']
    ey2=mu2+((a+b)*mu-mu2-a*b)/(k+1)
    g=c['campaign_alternative']['mean_cases_per_campaign'] if grouped else 1.0
    event_rate=rate/g;event_rate2=rate2/(g*g)
    campaign_y2=g*ey2+2*g*(g-1)*mu2
    ale=rate*mu;second=event_rate*campaign_y2+event_rate2*g*g*mu2
    p0=(beta*g/(beta*g+1))**alpha
    return {'risk_id':'R05','unit':'kMAD','event_unit':('campagne hypothétique' if grouped else 'cas individuel'),
      'sle_kmad_per_event':mu*g,'sle_kmad_per_case':mu,'aro_events_per_year':event_rate,'aro_cases_per_year':rate,
      'ale_kmad_per_year':ale,'ale_mad_per_year':ale*1000,'annual_variance_kmad2':second-ale*ale,
      'annual_probability_at_least_one':1-p0,'frequency_gamma_shape':alpha,'frequency_gamma_rate_years':beta,
      'mean_cases_per_event':g,'formula':'ALE=E[taux cas]×E[perte nette/cas] ; campagnes : AROcampagnes×SLEcampagne à même espérance de cas.',
      'confidence':'C'}

def simulate_core(c,trials,seed,positive_dependence=False):
    validate_config(c,'R02');k,theta=gamma_parameters_core(c)
    rate_rng=random.Random(seed);count_rng=random.Random(seed+1);q_rng=random.Random(seed+2)
    cost_rng=random.Random(seed+3);branch_rng=random.Random(seed+4);duration_rng=random.Random(seed+5)
    response_rng=random.Random(seed+6);environment_rng=random.Random(seed+7)
    losses=[];counts=[];hours=[];degraded_counts=[];no_incremental_sum=0.0
    qspec=c['recovery_degraded_probability'];conc=qspec['concentration'];response_fraction=c['incremental_response_fraction']
    for _ in range(trials):
        lam=rate_rng.gammavariate(k,theta);qmean=qspec['mean']
        if positive_dependence:
            stressed=environment_rng.random()<.25;lam*=2 if stressed else 2/3;qmean=.70 if stressed else .10
        q=q_rng.betavariate(qmean*conc,(1-qmean)*conc)
        cost=tri_draw(cost_rng,c['hourly_cost_kmad']);n=poisson(count_rng,lam)
        total=duration_sum=0.0;bad=0
        for _ in range(n):
            degraded=branch_rng.random()<q;bad+=int(degraded)
            d=tri_draw(duration_rng,c['degraded_duration_hours' if degraded else 'normal_duration_hours'])
            # D est la durée totale de l’épisode : jamais durée normale + durée dégradée.
            duration_sum+=d;total+=d*cost
            if response_fraction:total+=response_fraction*tri_draw(response_rng,c['response_cost_kmad'])
        losses.append(total);counts.append(n);hours.append(duration_sum);degraded_counts.append(bad)
    return {'annual_loss_kmad':losses,'annual_events':counts,'annual_core_hours':hours,'annual_degraded_events':degraded_counts}
def simulate_fraud(c,trials,seed,grouped=False):
    validate_config(c,'R05');f=c['frequency'];alpha=f['posterior_shape'];beta=f['posterior_rate_years']
    rate_rng=random.Random(seed);count_rng=random.Random(seed+1);mu_rng=random.Random(seed+2)
    loss_rng=random.Random(seed+3);group_rng=random.Random(seed+4)
    g=c['campaign_alternative']['mean_cases_per_campaign'] if grouped else 1.0
    lo=c['case_loss_bounds_kmad']['low'];hi=c['case_loss_bounds_kmad']['high'];k=c['conditional_severity']['concentration']
    losses=[];counts=[];events=[]
    for _ in range(trials):
        rate=rate_rng.gammavariate(alpha,1/beta);event_count=poisson(count_rng,rate/g)
        cases=sum(geometric(group_rng,g) for _ in range(event_count)) if grouped else event_count
        mu=tri_draw(mu_rng,c['annual_mean_severity_kmad']);proportion=(mu-lo)/(hi-lo)
        ba=k*proportion;bb=k*(1-proportion);total=0.0
        for _ in range(cases):total+=lo+(hi-lo)*loss_rng.betavariate(ba,bb)
        losses.append(total);counts.append(cases);events.append(event_count)
    return {'annual_loss_kmad':losses,'annual_cases':counts,'annual_events':events}
def summarize(samples,analytic,trials,seed):
    values=samples['annual_loss_kmad'];s=sorted(values);mean=statistics.fmean(values);sd=statistics.stdev(values)
    events=sum(samples['annual_events']);cases=sum(samples.get('annual_cases',samples['annual_events']))
    standard_error=sd/math.sqrt(trials);err=mean-analytic['ale_kmad_per_year']
    return {'trials':trials,'seed':seed,'unit':'kMAD de perte annuelle','mean':mean,'median':quantile(s,.5),
      'p90':quantile(s,.90),'p95':quantile(s,.95),'p99':quantile(s,.99),'max_observed_not_ceiling':s[-1],
      'zero_loss_probability':sum(x==0 for x in values)/trials,'standard_deviation':sd,
      'mean_monte_carlo_standard_error':standard_error,'analytical_ale_kmad':analytic['ale_kmad_per_year'],
      'mean_minus_analytical_kmad':err,'relative_mean_difference':err/analytic['ale_kmad_per_year'],
      'difference_in_standard_errors':err/standard_error if standard_error else 0,
      'simulated_aro_events':events/trials,'simulated_aro_cases':cases/trials,
      'simulated_sle_per_event':sum(values)/events if events else None,
      'percentile_warning':'P95 est un percentile de perte annuelle du modèle, pas pire cas, plafond, intervalle de confiance ni garantie empirique.',
      'sample_sha256':digest(samples),
      'exceedance_probabilities':{str(t):sum(x>t for x in values)/trials for t in [0,100,500,1000,2200,5000,10000,20000,50000]}}

def oat_sensitivity(inputs):
    output=[]
    def row(risk,label,parameter,low,high,source,change):
        base=case_config(inputs,risk);lo=copy.deepcopy(base);hi=copy.deepcopy(base);change(lo,low);change(hi,high)
        fn=analytical_core if risk=='R02' else analytical_fraud
        vals=[fn(c)['ale_kmad_per_year'] for c in [lo,base,hi]]
        output.append({'risk_id':risk,'driver':label,'parameter':parameter,'low_input':low,'high_input':high,
          'source':source,'confidence':'C','low_ale_kmad':vals[0],'central_ale_kmad':vals[1],'high_ale_kmad':vals[2],
          'ale_span_kmad':max(vals)-min(vals),'method':'Un facteur à la fois, autres paramètres inchangés ; variantes pas probabilités de scénarios.'})
    row('R02','Probabilité annuelle du cœur','p_at_least_one',.10,.70,'AF02',lambda c,v:c['frequency'].update(p_at_least_one=v))
    row('R02','Taux effectif du cœur','hourly_cost_kmad',90,150,'AF06',lambda c,v:c.update(hourly_cost_kmad=tri_spec([v,v,v])))
    row('R02','Probabilité de reprise dégradée','q_mean',.10,.50,'AF04',lambda c,v:c['recovery_degraded_probability'].update(mean=v))
    row('R02','Durée normale','normal_duration_hours',[12,18,36],[24,48,72],'AF03',lambda c,v:c.update(normal_duration_hours=tri_spec(v)))
    row('R02','Durée totale si reprise dégradée','degraded_duration_hours',[36,60,96],[72,120,168],'AF05',lambda c,v:c.update(degraded_duration_hours=tri_spec(v)))
    row('R02','F03 réellement supplémentaire','incremental_response_fraction',0,1,'AF07, conditionnel',lambda c,v:c.update(incremental_response_fraction=v))
    row('R02','Profil de charge économique','hourly_cost_factor',.5,1,'AF15',lambda c,v:c.update(hourly_cost_kmad=tri_spec([c['hourly_cost_kmad'][k]*v for k in ['low','mode','high']])))
    row('R05','Taux annuel des cas','annual_case_rate_mean',8,21,'AF08',lambda c,v:c['frequency'].update(posterior_rate_years=c['frequency']['posterior_shape']/v))
    row('R05','Moyenne annuelle de gravité','annual_mean_severity_kmad',[20,25,35],[40,55,70],'AF10',lambda c,v:c.update(annual_mean_severity_kmad=tri_spec(v)))
    row('R05','Poids du prior de fréquence','prior_exposure_years',0,.5,'AF08 : prior moyen8, poids0/0,5 an',lambda c,v:c['frequency'].update(posterior_shape=14+8*v,posterior_rate_years=1+v))
    return output

def tail_variants(inputs):
    # Tous ont50k tirages, même base50k par risque pour comparer les queues à précision égale.
    variants=[];n=inputs['simulation']['sensitivity_trials'];seed=inputs['simulation']['seed_sensitivity_base']
    specs=[('R02','Référence50k','base',None),('R02','Fréquence plus dispersée','shape',1),('R02','Fréquence moins dispersée','shape',16),
      ('R02','Fréquence/reprise corrélées','correlated',True),('R02','q annuel presque fixe','q_fixed',True),
      ('R05','Référence50k','base',None),('R05','Campagnes de3 cas en moyenne','grouped',True),
      ('R05','Taux plus dispersé','fraud_shape',4),('R05','Taux moins dispersé','fraud_shape',64),
      ('R05','Gravité annuelle moyenne fixe','mu_fixed',True),('R05','Pertes individuelles plus dispersées','kappa',2),
      ('R05','Pertes individuelles moins dispersées','kappa',20),('R05','Support individuel jusqu’à160','upper',160)]
    for risk,label,kind,val in specs:
        c=case_config(inputs,risk);positive=False;grouped=False
        if kind=='shape':
            # Conserver ARO, donc p peut changer avec la dispersion ; pas recalage caché de l’espérance.
            el=analytical_core(c)['aro_events_per_year'];c['frequency']['gamma_shape']=val;c['frequency']['p_at_least_one']=1-(1+el/val)**(-val)
        if kind=='correlated':positive=True
        if kind=='q_fixed':c['recovery_degraded_probability']['concentration']=1e9
        if kind=='grouped':grouped=True
        if kind=='fraud_shape':
            rate=c['frequency']['posterior_shape']/c['frequency']['posterior_rate_years'];c['frequency'].update(posterior_shape=val,posterior_rate_years=val/rate)
        if kind=='mu_fixed':
            m=tri_mean(c['annual_mean_severity_kmad']);c['annual_mean_severity_kmad']=tri_spec([m,m,m])
        if kind=='kappa':c['conditional_severity']['concentration']=val
        if kind=='upper':c['case_loss_bounds_kmad']['high']=val
        if risk=='R02':a=analytical_core(c,positive);s=simulate_core(c,n,seed,positive)
        else:a=analytical_fraud(c,grouped);s=simulate_fraud(c,n,seed,grouped)
        variants.append({'risk_id':risk,'label':label,'kind':kind,'changed_value':val,'trials':n,'seed':seed,
          'analytical':a,'simulated':summarize(s,a,n,seed),'config':c,
          'note':'Les variations de queue à quelques kMAD peuvent être bruit Monte-Carlo ; pas d’intervalle de confiance du risque.'})
        print(f'Sensibilité {risk} : {label}',flush=True)
    return variants

def run(inputs,out_dir):
    out_dir.mkdir(parents=True,exist_ok=True)
    n=inputs['simulation']['trials'];results={};samples_by_risk={}
    for risk,afn,sfn in [('R02',analytical_core,simulate_core),('R05',analytical_fraud,simulate_fraud)]:
        cfg=case_config(inputs,risk);a=afn(cfg);seed=inputs['simulation']['seed_'+risk]
        samples=sfn(cfg,n,seed);summary=summarize(samples,a,n,seed);samples_by_risk[risk]=samples
        compressed=gzip.compress(canonical(samples),mtime=0)
        (out_dir/f'annual_samples_{risk}.json.gz').write_bytes(compressed)
        cases={name:afn(case_config(inputs,risk,name)) for name in ['low','central','high']}
        results[risk]={'analytical':a,'simulated':summary,'cases':cases,'model_confidence':'C',
          'samples_file':f'annual_samples_{risk}.json.gz','gzip_sha256':hashlib.sha256(compressed).hexdigest()}
        save(out_dir/f'{risk}_results.json',results[risk])
        print(f'{risk} : ALE={a["ale_kmad_per_year"]:.2f} kMAD ; moyenne simulée={summary["mean"]:.2f}',flush=True)
    save(out_dir/'sensitivity_ale.json',oat_sensitivity(inputs))
    variants=tail_variants(inputs);save(out_dir/'sensitivity_tail.json',variants)
    metadata={'input_sha256':hashlib.sha256((ROOT/'data/financial_model_inputs.json').read_bytes()).hexdigest(),
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python_version':sys.version,
      'platform':platform.platform(),'numeric_dependencies':'Python standard library only','horizon':inputs['horizon'],
      'unit':'kMAD ;1 kMAD=1 000 MAD','percentile_method':inputs['simulation']['percentile_method'],
      'portfolio_total':None,'portfolio_note':'Pas de somme de queues ou ALE de portefeuille : dépendances et chevauchements R02/R05 non établis.'}
    save(out_dir/'model_results.json',{'metadata':metadata,'risks':results})
    # Données de graphiques compactes, sans tronquer la masse nulle ou supprimer la queue.
    chart_data={}
    for risk,samples in samples_by_risk.items():
        vals=sorted(samples['annual_loss_kmad']);count=len(vals)
        indexes=sorted({0,count-1,*[int(i*(count-1)/2000) for i in range(2001)]})
        chart_data[risk]={'cdf_points':[{'loss_kmad':v,'cdf':bisect.bisect_right(vals,v)/count} for v in sorted({vals[j] for j in indexes}|{0.0})],
          'zero_mass':sum(x==0 for x in vals)/count,'maximum_kmad':vals[-1],
          'mean':results[risk]['simulated']['mean'],'p95':results[risk]['simulated']['p95']}
    save(out_dir/'chart_data.json',chart_data)
    print('Modèles annuels, jeux bas/central/haut, échantillons et sensibilités enregistrés.',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'results/finance')
    args=parser.parse_args();run(load_inputs(),args.output.resolve())
