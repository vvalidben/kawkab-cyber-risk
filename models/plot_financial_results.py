"""Graphiques scientifiques Matplotlib à partir des simulations effectivement sauvegardées."""
import gzip
import hashlib
import importlib.metadata
import json
import os
import sys
import textwrap
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOCAL=ROOT/'.tools/sprint4_plot'
if LOCAL.exists():sys.path.insert(0,str(LOCAL))
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'.tools/sprint4_matplotlib_config'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter,PercentFormatter

OUT=ROOT/'results/finance';CHARTS=OUT/'charts';CHARTS.mkdir(parents=True,exist_ok=True)
def read(p):return json.loads((OUT/p).read_text(encoding='utf-8'))
results=read('model_results.json')['risks'];sensitivity=read('sensitivity_ale.json');tails=read('sensitivity_tail.json')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
 'axes.titlesize':13,'axes.titleweight':'bold','figure.facecolor':'white','svg.hashsalt':'Kawkab-Sprint4-20261218'})
colors={'R02':'#235789','R05':'#168577'}
labels={'R02':'R02 · Rançongiciel du cœur','R05':'R05 · Détournement de paiement'}
fmt=FuncFormatter(lambda x,pos:f'{x:,.0f}'.replace(',',' '))
def percent_label(x):
    digits=4 if 0<x<.0001 or .9999<x<1 else 1
    return (f'{100*x:.{digits}f} %').replace('.',',')
manifest=[]
def finish(fig,name,title):
    for ext in ['png','svg']:
        path=CHARTS/f'{name}.{ext}'
        kwargs={'dpi':170,'bbox_inches':'tight','facecolor':'white'}
        kwargs['metadata']=({'Software':'Kawkab Sprint4 · Matplotlib'} if ext=='png' else {'Date':None,'Title':title,'Creator':'Kawkab Sprint4 · Matplotlib'})
        fig.savefig(path,**kwargs)
        manifest.append({'file':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'title':title})
    plt.close(fig)

samples={r:json.loads(gzip.decompress((OUT/f'annual_samples_{r}.json.gz').read_bytes()))['annual_loss_kmad'] for r in ['R02','R05']}
fig,axes=plt.subplots(1,2,figsize=(14,5.5))
for ax,r in zip(axes,['R02','R05']):
    vals=np.asarray(samples[r]);s=results[r]['simulated']
    ax.hist(vals,bins=65,weights=np.full(vals.size,1/vals.size),color=colors[r],alpha=.85,edgecolor='white',linewidth=.4)
    ax.set_yscale('log');ax.set_ylim(bottom=1/(len(vals)*1.5))
    ax.axvline(s['mean'],color='#6f3474',linestyle='--',label=f"Moyenne {s['mean']:,.0f} kMAD".replace(',',' '))
    ax.axvline(s['p95'],color='#bb442d',linestyle=':',linewidth=2,label=f"P95 {s['p95']:,.0f} kMAD".replace(',',' '))
    ax.set_title(labels[r]);ax.set_xlabel('Perte annuelle (kMAD)');ax.set_ylabel('Part des années par classe · échelle log')
    ax.xaxis.set_major_formatter(fmt);ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:(f'{100*x:.4f} %' if x<.001 else f'{100*x:.1f} %').replace('.',',')))
    ax.text(.97,.95,'Années sans perte : '+percent_label(s['zero_loss_probability'])+f"\nMédiane : {s['median']:,.0f} kMAD".replace(',',' '),
       transform=ax.transAxes,ha='right',va='top',bbox={'facecolor':'white','edgecolor':'#ddd','alpha':.93})
    ax.legend(loc='upper right',bbox_to_anchor=(1,.77),fontsize=9);ax.grid(axis='y',alpha=.18)
fig.suptitle('Distribution des pertes annuelles · 200 000 années fictives par risque',fontsize=16,fontweight='bold')
fig.text(.5,.015,'Toute la plage simulée est affichée, zéros inclus. P95 : percentile du modèle, sans plafond de perte réelle.',ha='center',fontsize=10)
fig.tight_layout(rect=(0,.05,1,.92));finish(fig,'distribution_pertes_annuelles','Distribution des pertes annuelles')

data=read('chart_data.json');fig,axes=plt.subplots(1,2,figsize=(14,5.5))
for ax,r in zip(axes,['R02','R05']):
    points=data[r]['cdf_points'];x=[p['loss_kmad'] for p in points];y=[1-p['cdf'] for p in points]
    ax.step(x,y,where='post',color=colors[r],linewidth=2,label='P(perte annuelle > x)')
    ax.axhline(.05,color='#bb442d',linestyle=':',label='Dépassement de 5 %')
    ax.axvline(results[r]['simulated']['p95'],color='#bb442d',linestyle=':',linewidth=1)
    ax.set_title(labels[r]);ax.set_xlabel('Seuil de perte annuelle x (kMAD)');ax.set_ylabel('Probabilité de dépassement')
    ax.set_ylim(-.015,1.015);ax.set_xlim(left=0);ax.yaxis.set_major_formatter(PercentFormatter(1));ax.xaxis.set_major_formatter(fmt)
    ax.grid(alpha=.2);ax.legend(fontsize=9,loc='upper right')
    ax.text(.97,.68,'P(perte > 0) = '+percent_label(1-data[r]['zero_mass']),ha='right',transform=ax.transAxes,bbox={'facecolor':'white','edgecolor':'#ddd'})
fig.suptitle('Courbes de dépassement annuelles',fontsize=16,fontweight='bold')
fig.text(.5,.015,'Courbes empiriques, points comprimés ; masse à zéro conservée. Aucun percentile ne constitue une garantie.',ha='center',fontsize=10)
fig.tight_layout(rect=(0,.05,1,.92));finish(fig,'depassement_annuel','Probabilités de dépassement annuel')

fig,axes=plt.subplots(2,1,figsize=(12,10),gridspec_kw={'height_ratios':[7,4]})
for ax,r in zip(axes,['R02','R05']):
    rows=sorted([v for v in sensitivity if v['risk_id']==r],key=lambda v:v['ale_span_kmad'],reverse=True)
    base=results[r]['analytical']['ale_kmad_per_year']
    for j,v in enumerate(rows):
        lo=min(v['low_ale_kmad'],v['high_ale_kmad'])-base;hi=max(v['low_ale_kmad'],v['high_ale_kmad'])-base
        ax.hlines(j,lo,hi,color=colors[r],linewidth=12,alpha=.8)
        ax.plot([lo,hi],[j,j],'o',color=colors[r],markersize=4)
    ax.set_yticks(range(len(rows)),[textwrap.fill(v['driver'],33) for v in rows]);ax.invert_yaxis()
    ax.axvline(0,color='#444',linestyle='--',linewidth=1);ax.xaxis.set_major_formatter(fmt)
    ax.set_title(labels[r]+f' · ALE centrale {base:,.0f} kMAD/an'.replace(',',' '),loc='left')
    ax.set_xlabel('Écart à l’ALE centrale (kMAD/an)');ax.grid(axis='x',alpha=.2)
fig.suptitle('Sensibilité de l’espérance · un facteur à la fois',fontsize=16,fontweight='bold')
fig.text(.5,.015,'Plages analystes, pas intervalles statistiques. F03 supplémentaire : variante conditionnelle de ventilation des coûts.',ha='center',fontsize=10)
fig.subplots_adjust(left=.34,right=.97,top=.91,bottom=.09,hspace=.55)
finish(fig,'sensibilite_ale','Sensibilité des espérances annuelles')

fig,axes=plt.subplots(1,2,figsize=(15,7))
for ax,r in zip(axes,['R02','R05']):
    rows=[v for v in tails if v['risk_id']==r];ys=list(range(len(rows)))
    ax.barh(ys,[v['simulated']['p95'] for v in rows],color=[colors[r] if v['kind']=='base' else '#8ba7ac' for v in rows])
    ax.set_yticks(ys,[textwrap.fill(v['label'].replace('Référence50k','Référence (50 000 tirages)').replace('de3','de 3').replace('à160','à 160'),24) for v in rows]);ax.invert_yaxis();ax.set_title(labels[r])
    ax.xaxis.set_major_formatter(fmt);ax.set_xlabel('P95 annuel modélisé (kMAD)');ax.grid(axis='x',alpha=.2)
fig.suptitle('Sensibilité de la queue · 50 000 années par variante',fontsize=16,fontweight='bold')
fig.text(.5,.015,'Campagnes et dépendance fréquence/reprise : hypothèses alternatives. Les petits écarts peuvent relever du bruit Monte-Carlo.',ha='center',fontsize=10)
fig.tight_layout(rect=(0,.05,1,.92),w_pad=3);finish(fig,'sensibilite_p95','Sensibilité du percentile95 annuel')

environment={'python':sys.version,'matplotlib':matplotlib.__version__,'numpy':np.__version__,'plot_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'local_dependency_directory':'.tools/sprint4_plot','numeric_engine_requires_these_packages':False,
 'packages':sorted([{'name':d.metadata['Name'],'version':d.version} for d in importlib.metadata.distributions(path=[str(LOCAL)])],key=lambda d:d['name'].lower())}
(ROOT/'models/requirements-plots.txt').write_text('\n'.join(d['name']+'=='+d['version'] for d in environment['packages'])+'\n',encoding='utf-8')
(OUT/'plot_environment.json').write_text(json.dumps(environment,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(OUT/'charts_manifest.json').write_text(json.dumps({'charts':manifest,'visual_inspection':'À consigner après affichage réel, pas créée par ce script'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Quatre graphiques PNG/SVG et dépendances figées enregistrés.')
