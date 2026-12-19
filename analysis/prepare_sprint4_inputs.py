"""Préserve Sprint3 et crée les entrées initiales du modèle sans écraser des choix ultérieurs."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
H=ROOT/'results/historique/avant_sprint4'
H.mkdir(parents=True,exist_ok=True)
preserve=['PROJECT_STATE.md','README.md','analysis/registre_hypotheses.md','analysis/journal_decisions.md',
 'analysis/matrice_exigences_validation.md','analysis/registre_risques.md','analysis/synthese_appreciation.md',
 'data/requirements_matrix.json','data/risk_register.json','data/risk_assumptions.json','data/scoring_framework.json']
for f in preserve:
    dest=H/Path(f).name
    if not dest.exists():shutil.copy2(ROOT/f,dest)
input_path=ROOT/'data/financial_model_inputs.json'
if input_path.exists():
    print('Entrées déjà présentes : conservées, aucune réinitialisation.');raise SystemExit(0)
ledger={f['id']:f for f in json.loads((ROOT/'data/financial_ledger.json').read_text(encoding='utf-8'))}
audit=json.loads((ROOT/'data/incidents.json').read_text(encoding='utf-8'))
assert '14 règlements' in next(x for x in audit if x['id']=='I02')['observation_verbatim']
hist_count=14;hist_loss=ledger['F08']['value'];hist_mean=hist_loss/hist_count
def a(id,parameter,value,unit,source,rationale,sensitivity,confidence='C'):
    return dict(id=id,parameter=parameter,value_or_range=value,unit=unit,source=source,rationale=rationale,
       confidence=confidence,sensitivity=sensitivity,status='Hypothèse de modèle à confirmer ; aucune acceptation')
inputs={
 'version':'1.0-sprint4','prepared_date':'2026-12-18','case_cutoff':'2026-11-30',
 'horizon':{'start':'2026-12-01','end':'2027-11-30','years':1.0},'mad_per_kmad':1000,
 'state_modeled':'Actuel sous hypothèses ; ni inhérent financier distinct ni résiduel cible.',
 'simulation':{'trials':200000,'sensitivity_trials':50000,'seed_R02':20261218,'seed_R05':20261219,
    'seed_sensitivity_base':20261300,'percentile_method':'Interpolation linéaire type7, h=(n-1)p',
    'core_engine':'Bibliothèque standard Python ; random.Random avec flux distincts par famille de tirages',
    'seed_limit':'Reproduction exacte vérifiée dans le même environnement Python ; figer la version pour une reproduction binaire.'},
 'R02':{
    'event':'Un épisode de chiffrement central et son retour métier, y compris branche de récupération compromise R12 ; pas exfiltration présumée.',
    'event_unit':'épisode central','frequency':{'distribution':'Gamma-Poisson','p_at_least_one':.35,'gamma_shape':4.0,
      'calibration':'lambda_moyen=k*((1-p)^(-1/k)-1) ; E[N]=lambda_moyen sur un an ; p n’est pas ARO.'},
    'hourly_cost_kmad':{'distribution':'triangular','low':90.0,'mode':ledger['F02']['low'],'high':150.0,'draw_scope':'Une valeur annuelle commune à tous les épisodes'},
    'normal_duration_hours':{'distribution':'triangular','low':12.0,'mode':24.0,'high':48.0},
    'degraded_duration_hours':{'distribution':'triangular','low':48.0,'mode':96.0,'high':168.0},
    'recovery_degraded_probability':{'distribution':'beta','mean':.25,'concentration':8.0,'draw_scope':'Une probabilité annuelle commune, puis Bernoulli par épisode'},
    'response_cost_kmad':{'distribution':'triangular','low':ledger['F03']['low'],'mode':500.0,'high':ledger['F03']['high']},
    'incremental_response_fraction':0.0,
    'exclusions':['F01 appli/portail : inclus dans les mêmes effets du cœur, aucun supplément démontré',
       'F03 au central : non ajouté tant que son incrémentalité face aux coûts IT de F02 n’est pas démontrée',
       'F05 exposition, rançon, pénalités, perte d’investissement : non modélisées faute de base, aucune exfiltration présumée'],
    'dependence':'Lambda indépendante du coût horaire et de la probabilité de dégradation au central ; q et coût communs aux événements d’une même année ; variante de dépendance positive exécutée.'},
 'R05':{
    'event':'Un paiement détourné par changement de RIB sur un sinistre légitime ; paiements dupliqués dédupliqués.',
    'event_unit':'cas individuel / paiement détourné','history':{'source_id':'I02','financial_id':'F08','source_slide':8,
       'observation_years':1.0,'cases':hist_count,'net_loss_kmad':hist_loss,'mean_net_loss_kmad_per_case':hist_mean,
       'channels':{'centre_appels':6,'mobile':5,'inconnu':3},'campaign_count':None},
    'frequency':{'distribution':'Gamma-Poisson prédictif','prior_shape':2.0,'prior_rate_years':.25,
       'posterior_shape':2.0+hist_count,'posterior_rate_years':.25+1.0,
       'interpretation':'A priori analyste : moyenne8 cas/an, poids0,25 année ; après14 cas sur un an : Gamma(16,taux1,25), moyenne12,8. Non estimation empirique du prior.'},
    'case_loss_bounds_kmad':{'low':ledger['F04']['low'],'high':ledger['F04']['high'],'status':'Bornes de modèle, pas limites contractuelles ni maximum réel'},
    'annual_mean_severity_kmad':{'distribution':'triangular','low':25.0,'mode':hist_mean,'high':65.0,
       'draw_scope':'Une moyenne annuelle commune à tous les cas ; mode historique, moyenne future différente'},
    'conditional_severity':{'distribution':'beta_affine','concentration':6.0,
       'formula':'Y=15+65*Beta(k*(mu-15)/65,k*(80-mu)/65) ; E[Y|mu]=mu'},
    'campaign_alternative':{'status':'Sensibilité seulement, regroupements inconnus','mean_cases_per_campaign':3.0,
       'size_distribution':'Géométrique sur1,2,…,p=1/3','frequency':'Taux campagnes=taux cas/3 ; nombre campagnes Poisson ; aucune requalification des14 cas historiques en14 campagnes'},
    'dependence':'Taux annuel et moyenne annuelle de gravité indépendants au central ; cas conditionnellement indépendants mais gravités corrélées par leur moyenne annuelle commune ; campagne alternative testée.',
    'exclusions':['F03 majeur non ajouté à chaque paiement : pertes nettes F04/I02, coûts annexes non ventilés',
       'P03 seuil50 n’est pas plafond ; pas de perte fraude image R10 ajoutée','Pas de pénalités ni réapplication d’une récupération déjà nette']},
 'cases':{
    'definition':'Bas/central/haut sont des jeux cohérents alternatifs, pas P5/P50/P95 ni intervalles de confiance.',
    'R02':{
      'low':{'p_at_least_one':.10,'hourly_cost_kmad':[90,90,90],'q_mean':.10,'normal_duration_hours':[12,18,36],'degraded_duration_hours':[36,60,96],'incremental_response_fraction':0.0},
      'central':{},
      'high':{'p_at_least_one':.70,'hourly_cost_kmad':[150,150,150],'q_mean':.50,'normal_duration_hours':[24,48,72],'degraded_duration_hours':[72,120,168],'incremental_response_fraction':1.0}},
    'R05':{
      'low':{'annual_case_rate_mean':8.0,'annual_mean_severity_kmad':[20,25,35]},'central':{},
      'high':{'annual_case_rate_mean':21.0,'annual_mean_severity_kmad':[40,55,70]}},
    'high_R02_caveat':'Ajout de F03 seulement si entièrement supplémentaire à F02 : variante conditionnelle, pas fait démontré ni montant à réserver automatiquement.'},
 'assumptions':[
 a('AF01','Unité et horizon','1 an ;1 kMAD=1 000 MAD','année ; MAD/kMAD','H15 ; F01–F09 ; arrêté30/11/2026','Pertes nettes annuelles du01/12/2026 au30/11/2027 ; historique relatif12 mois, dates exactes absentes.','Données historiques tronquées ou horizon modifié imposent recalibration.','B'),
 a('AF02','Fréquence R02',{'p_low':.10,'p_central':.35,'p_high':.70,'shape':4},'probabilité annuelle ; forme Gamma','AR02 ; I01 analogie limitée, aucune fréquence cœur observée','Conserver35 % annuel central du Sprint3 ; taux moyen dérivé exactement pour Gamma-Poisson. Shape4=CV50 % de croyance, non donnée.','OAT probabilité10/70 % ; dispersion shape1/16 à moyenne constante.'),
 a('AF03','Durée normale R02',[12,24,48],'heures/épisode','P13 test ordinaire12 h ; P14 ; AR02','Triangulaire synthétique, moyenne28 h ;12 h ne vaut pas garantie de retour cyber.','OAT durée normale jeux12/18/36 et24/48/72.'),
 a('AF04','Reprise dégradée conditionnelle',{'mean':.25,'beta_shape':[2,6],'low':.10,'high':.50},'probabilité par épisode R02','P11–P13 ; AR12','Branche R12 conditionnelle au R02, sans égaler sa probabilité annuelle globale ; Beta exprime ignorance partagée dans l’année.','OAT q10/50 % ; dépendance positive fréquence/reprise testée.'),
 a('AF05','Durée totale dégradée R02',[48,96,168],'heures/épisode','P12/P13 ; AR02 et AR12','Durée totale, jamais ajoutée à la durée normale ; extension du cas haut96 h Sprint3 vers branche168 h déjà documentée R12.','OAT jeux36/60/96 et72/120/168 ; aucune borne réelle garantie.'),
 a('AF06','Taux de coût effectif du cœur',[90,120,150],'kMAD/heure','F02 slide9 =120 kMAD/h','Mode fourni ; marge analyste±25 % pour coût et charge, tirage annuel commun ; aucune perte canal ajoutée.','OAT90/150 ; stress profil de charge50 % du taux central.'),
 a('AF07','Frais de réponse et allocation',{'F03':[300,500,800],'fraction_incremental_central':0,'fraction_range':[0,1]},'kMAD/épisode ; fraction','F03 ; F02 inclut IT ; H08','Tout F03 est exclu du supplément central sans ventilation ; variantes50/100 % ne deviennent additives que si réellement supplémentaires.','OAT fraction0/1 ; haut conditionnel explicitement séparé.'),
 a('AF08','Fréquence de cas fraude',{'prior':[2,.25],'observed':[14,1],'posterior':[16,1.25],'mean':12.8,'case_low_high':[8,21]},'cas/an ; paramètre taux en années','I02/F08 slide8 ; prior et scénarios analystes','Une année ne fixe pas fréquence future ; faible prior équivalent0,25 année ; hypothèse de comptage Poisson conditionnel, campagnes inconnues.','OAT taux8/21 ; prior sans régularisation14 ; dispersion et regroupement testés.'),
 a('AF09','Bornes de perte nette individuelle',[15,80],'kMAD/cas','F04 slide9 ; P03 seuil50 distinct','Bornes supposées du modèle central, pas maximum réel ;15–80 ne permet pas de déduire la forme des pertes.','Variante borne haute160, moyenne annuelle maintenue, effet de queue.'),
 a('AF10','Moyenne annuelle de gravité fraude',[25,hist_mean,65],'kMAD/cas','I02 :520/14 ; fourchette F04 ; bornes annuelles analystes','Mode historique37,14 ; distribution asymétrique autorise dérive, moyenne future42,38 ; pas de tendance observée affirmée.','OAT triangle20/25/35 et40/55/70 ; variante sans variabilité annuelle.'),
 a('AF11','Dispersion conditionnelle des cas',6,'concentration Beta','AF09/AF10 ; choix analyste','Aucun montant individuel fourni ; impossible de déduire la variance des seuls14 et520.','Sensibilité concentration2/20 ; moyenne inchangée, P95 variable.'),
 a('AF12','Dépendances annuelles','Paramètres communs par an ; taux/gravité indépendants au central','structure','Absence de séries détaillées ; hypothèse analyste','Définit précisément ce qui est indépendant ; ne présume pas indépendance des R02/R05 au niveau portefeuille.','R02 stress25 % des années : fréquence×2 et q70 %, sinon fréquence×2/3 et q10 %, moyennes marginales conservées.'),
 a('AF13','Campagnes fraude alternatives',{'mean_cases':3,'geometric_p':1/3},'cas/campagne','Regroupements absents de I02 ; choix analyste','Sensibilité de regroupement, pas estimation du nombre historique de campagnes ; même espérance de cas et de perte annuelle.','Comparer P95 cas indépendants/campagnes ; ARO et SLE doivent utiliser la même unité.'),
 a('AF14','Simulation',{'annual_trials':200000,'variant_trials':50000,'seeds':[20261218,20261219]},'années fictives ; graine','Choix reproductible analyste','Assez de tirages pour comparer espérance analytique et simulation ; pas200 000 années réelles observées.','Rejeu exact des deux simulations centrales ; erreur standard de Monte-Carlo affichée.','B'),
 a('AF15','Temps et extrapolation de coût','Coût horaire constant sur les heures modélisées ; pas de profil horaire fourni','convention','F02 ; horaires manquants H02','Coûts nets linéaires simplifiés ;12 h de test ne calibre pas la distribution ni la charge nocturne.','Profil50 % en OAT ; amplitude vraie, saisonnalité et longue panne restent ouvertes.'),
 a('AF16','Exclusions et plafonds','Aucune pénalité/exfiltration ; aucune somme portefeuille','règle','Brief ; frontières Sprint3','Bornes sur gravité individuelle synthétique ; fréquence annuelle non plafonnée, pas maximum annuel garanti.','P95 n’est ni pire cas, ni plafond, ni intervalle de confiance ; longue queue hors support peut exister.')],
 'input_provenance':{'source_files':[]}}
for p in ['sources/Kawkab_Assurances_Enonce_EMSI.pptx','data/financial_inputs.json','data/financial_ledger.json','data/incidents.json','data/audit_evidence.json','data/scoring_framework.json']:
    inputs['input_provenance']['source_files'].append({'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()})
input_path.write_text(json.dumps(inputs,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Historique Sprint3 conservé ; entrées financières et16 hypothèses AF créées.')
