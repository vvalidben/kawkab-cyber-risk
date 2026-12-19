"""Contrôles indépendants du budget source, du phasage et des décisions ; pas attestation d'efficacité."""
import copy
import hashlib
import json
import math
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint5'
checks=[]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,ok,detail):checks.append({'check':name,'passed':bool(ok),'evidence':detail})
def prior(p):return json.loads((H/p).read_text(encoding='utf-8-sig'))
manifest=read('results/sprint5/preserved_inputs.json');source=ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx'
check('Original21 slides conservé',sha(source)=='ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a' and len(read('data/source_extraction.json')['slides'])==21,'Empreinte initiale et extraction complète')
check('Entrées et finance préservées',all(sha(ROOT/p['path'])==p['sha256'] for p in manifest['files']),str(len(manifest['files']))+' fichiers sources/critères/finance ; pas de simulation inchangée relancée')
check('Instantané Sprint4 présent',all((H/p).is_file() for p in ['PROJECT_STATE.md','README.md','risk_register.json','existing_controls.json','scoring_framework.json','acceptance_framework.json','requirements_matrix.json','registre_hypotheses.md','journal_decisions.md','matrices_visual_review.json']),'Aucun état antérieur effacé')
check('Critères et acceptation inchangés',all((ROOT/'data'/p).read_bytes()==(H/p).read_bytes() for p in ['scoring_framework.json','acceptance_framework.json']),'Seuils et planchers fixés avant cotation, pas adaptés au budget')

cat={m['id']:m for m in read('data/candidate_measures.json')};budget=read('data/treatment_budget.json');portfolio=read('data/treatment_portfolio.json');road=read('data/treatment_roadmap.json')
# Relecture indépendante de la slide10 : texte de forme et coordonnées, prix àdroite sur la même ligne.
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
with ZipFile(source) as z:slide=ET.fromstring(z.read('ppt/slides/slide10.xml'))
shapes=[]
for shape in slide.findall('.//p:sp',ns):
    text=' '.join(t.text or '' for t in shape.findall('.//a:t',ns));off=shape.find('.//a:xfrm/a:off',ns)
    if text and off is not None:shapes.append({'text':text,'x':int(off.get('x')),'y':int(off.get('y'))})
costs={};source_detail=[]
for mid,item in cat.items():
    label=next(s for s in shapes if s['text']==item['label_verbatim'])
    candidates=[s for s in shapes if s['text'].isdigit() and s['y']==label['y'] and s['x']>label['x']]
    price=min(candidates,key=lambda s:s['x']-label['x'])
    costs[mid]=int(price['text']);source_detail.append({'id':mid,'label':label['text'],'source_price_kmad':costs[mid],
      'label_xy':[label['x'],label['y']],'price_xy':[price['x'],price['y']]})
budget_text=next(s['text'] for s in shapes if s['text'].startswith('Budget :'))
cap=int(re.search(r'Budget\s*:\s*([\d ]+)\s*kMAD',budget_text).group(1).replace(' ',''))
selected=budget['selected_measure_ids'];selected_set=set(selected)
independent_total=sum(Decimal(costs[m]) for m in selected_set);independent_margin=Decimal(cap)-independent_total
check('12 prix relus dans le PPTX',len(costs)==12 and all(costs[k]==cat[k]['cost_year_one_kmad'] for k in cat),'Association par libellé exact et prix le plus proche àdroite, même ligne ; pas simple somme du registre')
check('Catalogue source3 670 kMAD',sum(costs.values())==3670==budget['catalogue_total_kmad'],'Toutes les12 mesures, pas seulement les retenues')
check('Plafond source2 200 kMAD',cap==2200==budget['cap_year_one_kmad'],'Montant du texte de la slide10, rapprochement avec mission')
check('Sélection unique et traçable',selected==['M02','M03','M04','M05','M07','M09','M12'] and len(selected)==len(selected_set)==7,'Un seul poste de coût par lot partagé ; tous les IDs appartiennent au catalogue')
check('Total indépendant2 120 kMAD',independent_total==2120==budget['selected_total_kmad'],'Somme Decimal des prix source, indépendante du script constructeur')
check('Marge indépendante80 kMAD',independent_margin==80==budget['headroom_kmad'] and independent_total<=Decimal(cap),'80 non affecté, pas prix attribué àun besoin inconnu')
check('Conversion MAD exacte',budget['mad_per_kmad']==1000 and budget['selected_total_mad']==2120000 and budget['headroom_mad']==80000,'2 120 kMAD=2 120 000 MAD, marge80 000 MAD')
check('Lignes de coût sans double compte',len(budget['cost_lines'])==7 and {x['measure_id'] for x in budget['cost_lines']}==selected_set and all(x['charged_once'] and x['cost_year_one_kmad']==costs[x['measure_id']] for x in budget['cost_lines']),'Pas de multiplication par risques, services, tests ou jalons')
check('Pas de rabais ou portée partielle forcée',budget['discounts']==[] and all(not a['partial_scopes_or_discounts'] for a in budget['alternatives']),'Prix catalogue intégraux ; aucun surcoût caché absorbé en réduction de prix')
check('Alternatives chiffrées indépendamment',len(portfolio['alternatives'])==3 and all(len(a['measure_ids'])==len(set(a['measure_ids'])) and sum(costs[m] for m in a['measure_ids'])==a['cost_year_one_kmad']<=cap and cap-a['cost_year_one_kmad']==a['headroom_kmad'] for a in portfolio['alternatives']),'PA2120/80 ; PB2020/180 ; PC2140/60')
check('Coût du différé et dépassement complets',sum(costs[m] for m in cat if m not in selected_set)==1550==budget['unselected_catalogue_kmad'] and sum(costs.values())-cap==1470==budget['full_catalogue_shortfall_kmad'],'Ajouter M10 àPA dépasserait70 ; aucune économie inventée')
check('Coûts inconnus non nuls par défaut',len(budget['unpriced_commitments'])==5 and all(x['amount_kmad'] is None and x['owner'] and x['action'] for x in budget['unpriced_commitments']),'U01–U05 ressources, audit, régularisation, récurrence et devis, pas zéros')
check('Engagement conditionné au financement','Avant engagement' in budget['release_gate'] and '>80' in budget['release_gate'] and 'non certifié' in budget['budget_completeness'],'En cas d’obligation/capacité non financée, réarbitrage ; pas conformité prétendue par coût catalogue')
check('Catalogue source non transformé en déploiement',all(m['status']=='Mesure candidate, non sélectionnée, non mise en œuvre' for m in cat.values()) and all(m['implementation_status'].startswith('Non exécuté') for m in portfolio['measures']),'Catalogue historique inchangé, recommandation dans registre de traitement distinct')
check('12 décisions de mesure motivées',len(portfolio['measures'])==12 and all(m['rationale'] and m['expected_effect'] and m['dependencies_and_feasibility'] and m['effectiveness_evidence'] for m in portfolio['measures']),'Retenues, exclueM06 et différées explicitement justifiées')

reg=read('data/risk_register.json');risks=reg['risks'];byid={r['id']:r for r in risks};old={r['id']:r for r in prior('risk_register.json')['risks']}
ev=read('data/risk_evaluation.json');resid=read('data/target_residual_register.json');dp=read('data/assessment_decision_points.json');reps=read('data/sprint5_repairs.json')['repairs']
check('12 scénarios conservés',[r['id'] for r in risks]==[f'R{i:02}' for i in range(1,13)],'R01–R12 uniques, aucune fusion ou disparition pour réduire le risque')
identity_keys=['business_process','business_asset_ids','supporting_asset_ids','provider_ids','threat_source','threat_event','enabling_condition','attack_failure_path','business_consequence','evidence_ids','incident_ids','loss_unit','scenario_boundary']
check('Frontières, causes et preuves intactes',all(all(r[k]==old[r['id']][k] for k in identity_keys) for r in risks),'Même unité d’épisode, population et conséquences ; pas changement de scénario pour abaisser I')
check('15 P et5 I tous présents',set().union(*(set(r['evidence_ids']) for r in risks))=={f'P{i:02}' for i in range(1,16)} and set().union(*(set(r['incident_ids']) for r in risks))=={f'I{i:02}' for i in range(1,6)},'Les données sources restent exactes et entièrement prises en compte')
check('Six réparations avant sélection documentées',[x['id'] for x in reps]==[f'IR{i:02}' for i in range(1,7)] and dp['DP1']['repairs_completed']==[x['id'] for x in reps],'Crédits, fréquence, horizon, réputation et audit indépendant')
check('R01/R07 crédits actuels retirés',all(r['assessment']['current']['likelihood']['probability_working_range']==r['assessment']['inherent']['likelihood']['probability_working_range'] for r in [byid['R01'],byid['R07']]),'Existence des barrières reconnue, pas effet annuel mesuré')
controls=read('data/existing_controls.json')['controls']
check('Présence des17 contrôles conservée',len(controls)==17 and all(c['catalogue_measure_implemented'] is False for c in controls) and all('aucun crédit numérique' in c['scoring_credit'] for c in controls if c['id'] in ['C03','C05']),'Pas négation de la fermeture GED ou du mot de passe ; pas mesure future devenue actuelle')
pmodel=read('results/finance/R05_results.json')['analytical']['annual_probability_at_least_one']
check('R05 probabilité alignée dans deux états',all(byid['R05']['assessment'][s]['likelihood']['probability_working_range']['central']==pmodel for s in ['inherent','current']) and byid['R05']['assessment']['current']['likelihood']['confidence']=='C','99,9918 % sous modèle et confianceC ; pas observation empirique de cette valeur')
check('R05 contre-factuel non inférieur par artefact',byid['R05']['assessment']['inherent']['likelihood']['probability_working_range']==byid['R05']['assessment']['current']['likelihood']['probability_working_range'],'Ancien90 % inhérent ne subsiste pas face au nouveau99,9918 % actuel')
check('Actuel modifié seulement par réparations',{r['id'] for r in risks if r['assessment']['current']['results']['central']['score']!=old[r['id']]['assessment']['current']['results']['central']['score']}=={'R01','R07'},'R01 score12→15, R07 12→16 ; aucune réduction actuelle par mesure non déployée')
check('Fréquences et impacts conservés ailleurs',all(r['assessment']['current']['likelihood']['probability_working_range']==old[r['id']]['assessment']['current']['likelihood']['probability_working_range'] for r in risks if r['id'] not in ['R01','R05','R07']) and all(all(r['assessment']['current']['impact']['dimensions'][d][k]==old[r['id']]['assessment']['current']['impact']['dimensions'][d][k] for d in r['assessment']['current']['impact']['dimensions'] for k in ['low','central','high']) for r in risks),'Pas recotation opportuniste pour rendre le budget suffisant')
check('Tous risques évalués, aucun accepté',len(ev['evaluations'])==12 and set(ev['treatment_required_risk_ids'])==set(byid)==set(ev['escalation_required_risk_ids']) and ev['acceptable_current_risk_ids']==[],'Aucune rétention tacite d’un risque exclu des achats')
check('Quatre modes comparés par risque',all(set(x['options'])=={'reduction','avoidance','sharing','retention'} and all(x['options'][o] for o in x['options']) for x in ev['evaluations']),'Évitement ciblé, assurance/clauses sans gain présumé, rétention temporaire seulement')
check('Ordre de priorité reproductible',reg['ranked_current_risk_ids']==[r['id'] for r in sorted(risks,key=lambda r:(-['Faible','Modéré','Élevé','Critique'].index(r['assessment']['current']['results']['central']['decision_band']),-r['assessment']['current']['results']['central']['score'],-r['rank_tiebreak']['legal_verification_priority'],-r['rank_tiebreak']['shared_dependency_priority'],r['id']))]==ev['priority_order'],'Bande, score, urgence juridique, dépendances, ID ; pas montant ni somme d’indices')
check('DP1 conditionnel et précis','CONDITIONNEL' in dp['DP1']['decision'] and len(dp['DP1']['missing_evidence'])==10 and dp['DP1']['fragile_assumptions'] and dp['DP1']['can_proceed'] and dp['DP1']['cannot_proceed_without_gate'] and dp['DP1']['follow_up_analysis'],'Préparation possible, acceptation/conformité/engagement sans moyens bloqués')

funded=road['funded_actions'];milestones=road['milestones'];ms={m['id']:m for m in milestones};test_ids={a['effectiveness_test_id'] for a in funded}
check('Sept actions, coûts réconciliés',{a['id'] for a in funded}==selected_set and sum(a['cost_year_one_kmad'] for a in funded)==int(independent_total) and all(a['cost_year_one_kmad']==costs[a['id']] for a in funded),'Coût des actions=budget unique, pas somme des jalons')
check('Chaque action complète',all(all(a.get(k) for k in ['measure','risk_ids','responsible_owner_proposed','coowners','milestone_ids','completion_evidence','effectiveness_test','implementation_window','year_one_cost_scope']) for a in funded),'Responsable, coûts, risques, jalons, dépendances, fenêtre, preuve et test')
check('Période de12 mois et T0 explicites',road['duration_months']==12 and 'T0' in road['start'] and all(1<=a['start_month']<=a['end_month']<=12 for a in funded),'Pas date réelle d’exécution inventée ; dates relatives proposées')
check('Jalons uniques et dépendances connues',len(ms)==len(milestones) and all(1<=m['due_month']<=12 and set(m['depends_on'])<=set(ms) for m in milestones),'Pas ID ou prérequis introuvable')
visiting=set();visited=set()
def dfs(k):
    if k in visiting:raise ValueError('Cycle'+k)
    if k in visited:return
    visiting.add(k)
    for dep in ms[k]['depends_on']:dfs(dep)
    visiting.remove(k);visited.add(k)
try:
    for k in ms:dfs(k)
    acyclic=True
except ValueError:acyclic=False
check('DAG de jalons sans cycle',acyclic,'Relations de phase, pas attente de fin de tous les lots parallèles')
check('Dépendances temporelles faisables',all(ms[d]['due_month']<=m['due_month'] for m in milestones for d in m['depends_on']),'Prérequis àla même date ou avant, sous séquence de visa ; capacité non présumée')
check('PAM avant copie isolée, images avant test',ms['M02-04']['due_month']<ms['M09-02']['due_month']<ms['M09-03']['due_month'] and 'M04-03' in ms['M09-03']['depends_on'],'PAM M5, copieM6, restaurationM8, images corrigées avant test')
check('Revues trimestrielles non annulées par retard',all(ms[k]['review_occurs_even_if_inputs_missing'] and ms[k]['missing_evidence_blocks_credit_not_meeting'] for k in ['GTRIM1','GTRIM2','GREV','GCIBLE']) and [ms[k]['due_month'] for k in ['GTRIM1','GTRIM2','GREV','GCIBLE']]==[3,6,9,12],'Manque de preuve bloque crédit cible, pas tenue de la revue')
check('Pas arrêt planifié pendant ouverture',road['no_planned_outage_during_opening'] is True and all('hors ouverture des agences ET centre d’appels' in a['implementation_window'] and 'replanifier/escalader' in a['implementation_window'] for a in funded),'Les horaires/fenêtres doivent être approuvés, aucune exception déduite de l’acceptation')
check('Portes non chiffrées visibles',all(g['cost_year_one_kmad'] is None and 'pas coût zéro' in g['funding_status'] for g in road['governance_and_unpriced_gates']),'Pilotage/communication/audit : capacité ou budget existant à établir, pas travail gratuit implicite')
check('Tests futurs et couverture définis',len(test_ids)==7 and all(a['effectiveness_test']['status'].startswith('Non exécuté') and a['effectiveness_test']['criteria'] and a['effectiveness_test']['pass_requires'] and a['effectiveness_test']['limitation'] for a in funded),'Pas test déjà réussi ni pourcentage annuel validé par simple installation')
check('Échéances légales instruites tôt',ms['G02']['due_month']==1 and ms['M12-01']['due_month']==1 and 'attendre' not in ms['G02']['description'].lower(),'Audit/flux vérifiés au début ; le plan ne reporte pas une obligation exigible')

check('Douze cibles et hypothèses traçables',len(resid['risks'])==12 and len(read('data/target_residual_assumptions.json')['assumptions'])==12 and all(r['target_residual']['likelihood']['assumption_id']=='TR'+r['id'][1:] for r in risks),'TR01–TR12, pas effet uniforme sur tous les risques')
dimensions={'operations','financial','privacy','integrity','legal','reputation'};bands=['Faible','Modéré','Élevé','Critique']
numeric_ok=ranges_ok=confidence_ok=True
for r in risks:
    for a in [r['assessment']['inherent'],r['assessment']['current'],r['target_residual']]:
        p=a['likelihood']['probability_working_range'];dims=a['impact']['dimensions']
        ranges_ok &= set(dims)==dimensions and 0<=p['low']<=p['central']<=p['high']<=1 and all(1<=q['low']<=q['central']<=q['high']<=5 for q in dims.values())
        confidence_ok &= a['confidence']==max(a['likelihood']['confidence'],a['impact']['confidence'])
        for k in ['low','central','high']:
            v=1+sum(p[k]>=b for b in [.05,.20,.50,.80]);impact=max(q[k] for q in dims.values());score=v*impact
            raw=bands[sum(score>b for b in [4,9,15])];bi=max(bands.index(raw),2 if impact==4 else 3 if impact==5 else 0);c=a['results'][k]
            numeric_ok &= a['likelihood']['levels'][k]==v and c['impact']==impact and c['score']==score and c['raw_band']==raw and c['decision_band']==bands[bi]
check('108 calculs de trois états vérifiés',numeric_ok,'12 risques×3 états×3 bornes ; max des six impacts, V×I, bande brute et planchers recomputés')
check('Plages bornées et monotones',ranges_ok,'Pas intervalle statistique prétendu ; chaque dimension et p reste dans son échelle')
check('Confiance distincte des points',confidence_ok and all(r['target_residual']['confidence']=='C' for r in risks),'Qualité séparée de V, aucun B automatique promis')
check('Cible et registre principal identiques',all(x['target']==byid[x['risk_id']]['target_residual'] and x['current']==byid[x['risk_id']]['assessment']['current'] for x in resid['risks']),'Pas de cible orpheline ou résultat divergent entre JSON')
reduced=[r for r in risks if r['target_residual']['effect_on_likelihood']<0]
check('Sept baisses de V causales',[r['id'] for r in reduced]==['R01','R02','R03','R04','R06','R07','R12'] and all(r['target_residual']['likelihood']['rationale'] and r['target_residual']['verification_required'] and r['target_residual']['required_test_ids'] for r in reduced),'Chaque baisse liée àun chemin et àdes tests, pas somme de points optimisée')
check('Crédits cibles sur seuls lots retenus',all(set(r['target_residual']['selected_measure_ids'])<=selected_set and set(r['target_residual']['required_test_ids'])<=test_ids and all(r['id'] in next(m['risk_ids'] for m in portfolio['measures'] if m['id']==mid) for mid in r['target_residual']['selected_measure_ids']) for r in risks),'Aucun M01/M06/M08/M10/M11 différé ne baisse une cote')
check('Gravités non artificiellement réduites',all(r['target_residual']['effect_on_impact']==0 and all(r['target_residual']['impact']['dimensions'][d][k]==r['assessment']['current']['impact']['dimensions'][d][k] for d in dimensions for k in ['low','central','high']) for r in risks),'Même épisode réussi, pas limite de volume/durée prouvée, six dimensions conservées')
check('R05/R08/R09/R10/R11 sans gain numérique inventé',all(byid[k]['target_residual']['likelihood']['probability_working_range']==byid[k]['assessment']['current']['likelihood']['probability_working_range'] for k in ['R05','R08','R09','R10','R11']),'WorkflowRIB ne vérifie pas image ; audit seul ne supprime pas fuite ; lots DDoS/image/crise non achetés')
check('R05 seuil de fréquence expliqué',((.2**(-1/16)-1)/.8)<.133 and byid['R05']['target_residual']['likelihood']['levels']['central']==5,'Sous modèle S4, taux résiduel<13,23 % pour p<80 % ; effet annuel non démontré, V5 maintenu')
check('Cible distincte du déploiement',resid['not_a_deployment_year_forecast'] is True and 'après' in resid['horizon'] and 'T0' in next(x['rationale'] for x in reps if x['id']=='IR04'),'Même durée12 mois, cible annualisée après validation finM12 ; pas moyenne année1')
check('Retour au courant si test échoue',all('utiliser la cotation actuelle' in r['target_residual']['failure_rule'] and r['target_residual']['annual_probability_is_measured'] is False for r in risks),'Achat/pilote ne clôture pas le risque ; pas d’efficacité présentée comme établie')
check('Aucun financier résiduel ou ROI fabriqué',resid['annual_residual_ale_computed'] is False and all(r['financial_risk']['target_residual_ale'] is None for r in risks if r['id'] in ['R02','R05']) and 'somme de réductions ordinales' in budget['not_computed'],'Finance actuelle S4 conservée, aucun gain monétaire dérivé de V×I')
current_counts=Counter(r['assessment']['current']['results']['central']['decision_band'] for r in risks)
target_counts=Counter(r['target_residual']['results']['central']['decision_band'] for r in risks)
check('Comptes actuels5 Critiques/7 Élevés',current_counts=={'Critique':5,'Élevé':7},'Après réparation, pas ancien compte4/8 repris')
check('Comptes cibles3/8/1',target_counts=={'Critique':3,'Élevé':8,'Modéré':1},'Cible conservatrice, pas acceptabilité forcée par le budget')
check('DP2 négatif et risques restants complets',dp['DP2']['accepted_risk_ids']==[] and set(dp['DP2']['central_critical_ids'])=={'R02','R04','R12'} and dp['DP2']['central_moderate_ids']==['R01'] and dp['DP2']['additional_needs'] and dp['DP2']['escalation_requests'],'Aucun risque abandonné sans disposition/escalade')
check('R01 modéré central non accepté',byid['R01']['target_residual']['results']['central']['decision_band']=='Modéré' and byid['R01']['target_residual']['results']['high']['decision_band']=='Critique' and byid['R01']['evaluation_sprint5']['target_ordinary_acceptable_now'] is False,'Borne haute et confianceC priment, pas couleur du seul point central')
check('Circuit suit la borne haute',all((r['decision_route']['authority']=='Conseil')==(r['assessment']['current']['results']['high']['decision_band']=='Critique') and r['decision_route']['temporary_max_days']==(30 if r['assessment']['current']['results']['high']['decision_band']=='Critique' else 90) and r['decision_route']['first_review_max_days']==(7 if r['assessment']['current']['results']['high']['decision_band']=='Critique' else 30) for r in risks),'D vraie signature àobtenir ; critique30/7, élevé90/30 sous délégation')
check('Pas dérogation tacite12 mois',all(r['decision_route']['implementation_horizon_is_not_acceptance_duration'] and not r['decision_route']['ordinary_acceptance_allowed'] for r in risks) and dp['DP2']['no_automatic_renewal'],'Plan annuel séparé des durées maximales et du droit impératif')

ar={a['risk_id']:a for a in read('data/risk_assumptions.json')['items']}
check('Registre AR cohérent après réparations',all(ar[r['id']]['probability_working_ranges'][s]==r['assessment'][s]['likelihood']['probability_working_range'] for r in risks for s in ['inherent','current']),'Pas ancien90 % inhérent AR05 masqué par le point99,9918 % du registre')
lt=read('data/treatment_legal_traceability.json');jl={j['id']:j for j in read('data/legal_register.json')['retained_obligations']}
check('Douze obligations avec sources exactes',{j['id'] for j in lt['retained_obligations']}==set(jl) and all(j['exact_provision']==jl[j['id']]['exact_provision'] and j['official_url']==jl[j['id']]['official_url'] for j in lt['retained_obligations']),'Articles et URL du registre vérifiéS2, aucune nouvelle source inventée')
check('Obligations non levées par exclusions',all(j['compliance_status'].startswith('Non certifiée') and j['remaining_required_action'] and j['mandatory_if_gap_confirmed'] for j in lt['retained_obligations']) and dp['DP2']['no_waiver_for_budget_or_catalogue_exclusion'],'J09/J10 restent àcouvrir malgré M10 ; aucun budget ne dispense du droit')
check('J12 distinct de M12 et coût inconnu',next(j for j in lt['retained_obligations'] if j['id']=='J12')['funded_measure_ids']==[] and next(u for u in budget['unpriced_commitments'] if u['id']=='U02')['amount_kmad'] is None,'Audit cyber indépendant pas facturé dans audit de tiers par assimilation')
check('Droit conditionnel conservé',lt['conditional_rule_ids']==['JC01','JC02','JC03','JC04'] and byid['R08']['legal_assessment']['state']=='unresolved' and all(r['legal_assessment']['state']!='confirmed_mandatory_gap' for r in risks),'Pas désignationIIV ni infraction par absence de pièce affirmée')
check('Liens mesure-risque-droit valides',all(set(m['risk_ids'])<=set(byid) and set(m['legal_obligation_ids'])<=set(jl) for m in portfolio['measures']),'Chaque effet est raccordé aux scénarios et obligations retenus')

matrix=read('results/risk_matrices.json')
check('Trois matrices complètes',set(matrix)=={'inherent','current','target'} and all(len(m['cells'])==25 and Counter(rid for c in m['cells'] for rid in c['risk_ids'])==Counter(byid.keys()) for m in matrix.values()),'25 cellules et12 placements uniques pour chaque état')
check('Placements conformes aux scores',all((byid[rid]['target_residual'] if state=='target' else byid[rid]['assessment'][state])['likelihood']['levels']['central']==c['likelihood'] and (byid[rid]['target_residual'] if state=='target' else byid[rid]['assessment'][state])['results']['central']['impact']==c['impact'] for state,m in matrix.items() for c in m['cells'] for rid in c['risk_ids']),'Matrices courantes mises àjour, pas figures Sprint3 laissées comme actuelles')
review=read('results/matrices_visual_review.json')
check('Trois PNG inspectés et intacts',len(review['images'])==3 and all(i['inspected'] and sha(ROOT/i['file'])==i['sha256'] for i in review['images']),'Revue après affichage réel, distincte de génération')
req=read('data/requirements_matrix.json')
check('59 exigences actualisées',[r['id'] for r in req]==[f'EX{i:02}' for i in range(1,60)] and all(r['completion_evidence'] and r['planned_response_slides'] for r in req if r['id']>='EX53'),'Travaux, sources, sorties et slides de réponse proposés reliés')
check('Hypothèses/décisions historiques préservées',all((ROOT/'analysis'/p).read_text(encoding='utf-8').startswith((H/p).read_text(encoding='utf-8-sig')) for p in ['registre_hypotheses.md','journal_decisions.md']),'H41–H49, TR et D45–D55 ajoutés ; D32 révisée explicitement sans effacer l’ancien choix')
expected=['analysis/evaluation_risques.md','analysis/portefeuille_traitement.md','analysis/budget_traitement.md','analysis/feuille_route_12_mois.md','analysis/registre_residuel_cible.md','analysis/traitement_obligations.md','data/risk_evaluation.json','data/treatment_portfolio.json','data/treatment_budget.json','data/treatment_roadmap.json','data/target_residual_register.json']
check('Livrables lisibles et machine présents',all((ROOT/p).is_file() and (ROOT/p).stat().st_size>500 for p in expected),'Pas simple plan, chaque registre et décision sont produits')
readable=(ROOT/'analysis/registre_residuel_cible.md').read_text(encoding='utf-8')
check('Douze fiches cibles lisibles',re.findall(r'^### (R\d{2}) —',readable,re.M)==list(byid),'Chaque scénario aV/I/S, justification, preuve, dépendances et échec')
check('État et périmètre d’arrêt explicites','Sprint5 achevé' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8') and 'attendre la consigne' in (ROOT/'PROJECT_STATE.md').read_text(encoding='utf-8'),'Pas de PRA détaillé, contrôle réellement implémenté ou présentation finale commencé')
links=[]
self_report_links=[]
for path in [ROOT/'README.md',*[ROOT/p for p in expected if p.endswith('.md')]]:
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
        if link.startswith(('http://','https://')):continue
        if (path.parent/link).resolve()==(ROOT/'results/validation_sprint5.md').resolve():self_report_links.append(path.parent/link)
        elif not (path.parent/link).exists():links.append([path.name,link])
check('Liens des livrables résolus',not links,str(links) if links else 'Références existantes ; lien au présent rapport vérifié après écriture, sans nouvelle vérification web prétendue')
result={'date':'2026-12-18','checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),'checks':checks,
 'scope':'Vérification documentaire et calculatoire ; aucune approbation de portefeuille, attestation de conformité ou mesure d’efficacité réelle.',
 'independent_budget':{'source':'PPTX slide10 ; géométrie des formes','lines':source_detail,'cap_kmad':cap,'selected_total_kmad':int(independent_total),'headroom_kmad':int(independent_margin)},
 'material_limits':['Cibles et taux d’effet de conception non vérifiés, confianceC','Coûts U01–U05 et capacité àconfirmer, audit indépendant pas inclus par défaut','T0 et fenêtres non fixés, aucune autorisation ou mesure réellement mise en œuvre','DP2 négatif : aucune acceptation ordinaire ni garantie de baisse financière']}
(ROOT/'results/validation_sprint5.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Validation Sprint5','',f"**{result['checks_passed']}/{result['checks_total']} contrôles réussis** —18 décembre2026.",'',result['scope'],'',
 '| Contrôle | Résultat | Portée / preuve |','|---|---|---|']
lines+=['| '+c['check']+' | '+('OK' if c['passed'] else 'ÉCHEC')+' | '+c['evidence']+' |' for c in checks]
lines+=['','## Budget relu indépendamment','',
 'Slide10 du PPTX : prix associé au libellé de forme sur la même ligne, àdroite. Somme Decimal des7 identifiants retenus :2 120 kMAD ; plafond source2 200 ; marge80. Les coordonnées et chaque prix source sont conservés dans le JSON de validation. Aucun test de budget ne prétend connaître le coût des engagements non chiffrés.','',
 '## Limites','']+['- '+v for v in result['material_limits']]
(ROOT/'results/validation_sprint5.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
assert all(p.is_file() for p in self_report_links),'Lien vers le rapport courant non créé'
print(f"{result['checks_passed']}/{result['checks_total']} contrôles réussis.")
for c in checks:
    if not c['passed']:print('ÉCHEC : '+c['check'])
if result['checks_passed']!=result['checks_total']:raise SystemExit(1)
