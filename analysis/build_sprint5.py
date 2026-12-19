"""Évaluation, arbitrage et cible conditionnelle ; aucun contrôle n'est déployé par ce script."""
import copy
import hashlib
import json
import re
import shutil
from collections import Counter
from pathlib import Path
from risk_criteria import assess,likelihood_level,DIMENSIONS,BANDS
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint5';OUT=ROOT/'results/sprint5'
H.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,o):(ROOT/p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def md(p,lines):
    text='\n'.join(lines)+'\n'
    text=re.sub(r'(?<=[a-zà-ÿ])(?=(?:AR|TR|R|P|I|M|G|J)\d{2}|[ABCVI]\b|[ÉÀ])',' ',text)
    text=re.sub(r'\b(Sprint|année|route|total|marge|dont|des|les|sur|de|au|soit|contre|dépassement)(?=\d)',r'\1 ',text)
    text=text.replace('àfin','à fin').replace('selonT0','selon T0').replace('décision2','décision 2')
    text=re.sub(r'(?<=\d)(?=(?:Critiques|Élevés|Modéré|lots|mesures|risques|cas|heures|jours|kMAD|MAD|mois))',' ',text)
    (ROOT/p).write_text(text,encoding='utf-8')
DNAME=dict(zip(DIMENSIONS,['Opérationnel','Financier','Confidentialité/vie privée','Intégrité/fraude','Juridique','Réputation']))
def pct(p):return (f'{100*p:.4f} %' if .9999<p<1 else f'{100*p:g} %').replace('.',',')
snapshot=['PROJECT_STATE.md','README.md','analysis/registre_risques.md','analysis/registre_hypotheses.md','analysis/journal_decisions.md',
 'analysis/matrice_exigences_validation.md','analysis/synthese_appreciation.md','analysis/matrices_risques.md','analysis/registre_controles_existants.md',
 'data/risk_register.json','data/risk_assumptions.json','data/existing_controls.json','data/financial_risk_fields.json','data/requirements_matrix.json',
 'data/scoring_framework.json','data/acceptance_framework.json','results/risk_matrices.json','results/matrices_visual_review.json',
 'results/matrice_inherent.png','results/matrice_current.png','results/matrice_inherent.svg','results/matrice_current.svg']
for p in snapshot:
    dest=H/Path(p).name
    if not dest.exists():shutil.copy2(ROOT/p,dest)
def prior(name):return json.loads((H/name).read_text(encoding='utf-8-sig'))
manifest_path=OUT/'preserved_inputs.json'
if not manifest_path.exists():
    files=['sources/Kawkab_Assurances_Enonce_EMSI.pptx','data/audit_evidence.json','data/incidents.json','data/candidate_measures.json',
      'data/financial_inputs.json','data/financial_model_inputs.json','data/legal_register.json','data/service_asset_inventory.json',
      'data/scoring_framework.json','data/acceptance_framework.json','analysis/risk_criteria.py']
    files += [p.relative_to(ROOT).as_posix() for p in (ROOT/'results/finance').glob('*') if p.is_file()]
    save('results/sprint5/preserved_inputs.json',{'date':'2026-12-18','files':[{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in files]})

register=prior('risk_register.json');rs=register['risks'];byid={r['id']:r for r in rs}
catalog={m['id']:m for m in read('data/candidate_measures.json')};legal=read('data/legal_register.json')
selected=['M02','M03','M04','M05','M07','M09','M12']
repairs=[]
for rid,control in [('R01','C03'),('R07','C05')]:
    r=byid[rid];a=r['assessment']['current'];before=copy.deepcopy(a)
    a['likelihood']['probability_working_range']=copy.deepcopy(r['assessment']['inherent']['likelihood']['probability_working_range'])
    a['likelihood']['rationale']='Révision Sprint5 : contrôle constaté mais aucune ampleur de réduction annuelle démontrée. Retrait du crédit numérique de jugement ; valeurs de travail de l’inhérent conservées par prudence, non preuve d’absence d’effet. '+('Le mot de passe existe, sans efficacité mesurée contre secrets volés et comptes partagés.' if rid=='R01' else 'La correction ferme le seul espace connu ; elle ne mesure pas la récurrence des erreurs sur l’ensemble de la GED.')
    a['likelihood']['confidence']='C'
    repairs.append({'id':'IR01' if rid=='R01' else 'IR02','risk_id':rid,'control_id':control,'issue':'Crédit de probabilité non calibré au Sprint3',
      'before_probability':before['likelihood']['probability_working_range'],'after_probability':a['likelihood']['probability_working_range'],
      'before_score':before['results']['central']['score'],'rationale':a['likelihood']['rationale'],'source':['P02','I05'] if rid=='R01' else ['P04','I04']})
a=byid['R05']['assessment']['current'];before=copy.deepcopy(a);pmodel=read('results/finance/R05_results.json')['analytical']['annual_probability_at_least_one']
a['likelihood']['probability_working_range']={'low':.60,'central':pmodel,'high':.999999}
a['likelihood']['rationale']='Révision Sprint5 : point central aligné sur le Gamma-Poisson du Sprint4, sous stationnarité et prior subjectif. Ce n’est pas une mesure empirique de99,9918 %. Bas60 % conservé comme scénario de rupture de régime ; haut99,9999 % de précaution. Plage non statistique, V5 central inchangé.'
a['likelihood']['confidence']='C'
byid['R05']['assessment']['inherent']['likelihood']['probability_working_range']=copy.deepcopy(a['likelihood']['probability_working_range'])
byid['R05']['assessment']['inherent']['likelihood']['rationale']='Révision Sprint5 : même calibration prospective de travail que l’actuel, en absence de mesure du bénéfice des contrôles retirés. Ne pas conserver un ancien point90 % inférieur àla projection actuelle99,9918 % ; contre-factuel toujours de confianceC.'
repairs.append({'id':'IR03','risk_id':'R05','issue':'P annuel du registre90 % incompatible avec le point de modèle financier99,9918 %',
 'before_probability':before['likelihood']['probability_working_range'],'after_probability':a['likelihood']['probability_working_range'],
 'before_score':15,'rationale':a['likelihood']['rationale'],'source':['I02','results/finance/R05_results.json'],
 'confidence_change':'V deB àC : p chiffré dépend d’hypothèses de modèle ; ne pas requalifier les14 cas eux-mêmes.'})
repairs += [
 {'id':'IR04','issue':'Horizon cible après déploiement confondu avec horizon actuel','rationale':'Actuel :01/12/2026–30/11/2027. Cible : douze mois après vérification de la configuration finM12, date dépendant deT0 non fixé. Même échelle annuelle, pas le même calendrier ni une réduction de l’exposition pendant toute l’année1.'},
 {'id':'IR05','risk_id':'R12','issue':'Niveau réputation5 exige plus qu’une durée>90 jours','rationale':'La borne haute n’est retenue que sous hypothèse de défiance>90 jours ET départs/ruptures menaçant structurellement les services ; aucun tel fait établi.'},
 {'id':'IR06','issue':'Audit de tiers M12 confondu avec audit cyber indépendant J12','rationale':'M12 n’inclut pas automatiquement l’audit indépendant triennal. Dates/accord éventuel et devis à obtenir, coût non renseigné ; aucune échéance inventée.'}]
byid['R12']['assessment']['current']['impact']['dimensions']['reputation']['rationale']=repairs[-2]['rationale']

def refresh(r,state):
    a=r['assessment'][state];confidence=max(a['likelihood']['confidence'],a['impact']['confidence'])
    a['confidence']=confidence
    a['likelihood']['levels']={k:likelihood_level(v) for k,v in a['likelihood']['probability_working_range'].items()}
    a['results']={k:assess(a['likelihood']['levels'][k],{d:a['impact']['dimensions'][d][k] for d in DIMENSIONS},confidence,r['legal_assessment']['state']) for k in ['low','central','high']}
    c=a['results']['central'];a['score_rationale']=f"V{a['likelihood']['levels']['central']} × max des six dimensions I{c['impact']} = {c['score']} ; brut {c['raw_band']}, décision {c['decision_band']}. PlanchersI4/I5 et confiance distincte appliqués."
    a['confidence_rationale']='Une hypothèse déterminante de fréquence, population, durée ou efficacité reste non validée ; aucune acceptation ordinaire en confianceC.' if confidence=='C' else a['confidence_rationale']
for r in rs:
    if r['id']=='R05':refresh(r,'inherent')
    refresh(r,'current')
    c=r['assessment']['current']['results']['central'];inh=r['assessment']['inherent']['results']['central']
    change=r['change_inherent_to_current'];change['likelihood_delta']=r['assessment']['current']['likelihood']['levels']['central']-r['assessment']['inherent']['likelihood']['levels']['central']
    change.update(score_delta=c['score']-inh['score'],impact_delta=c['impact']-inh['impact'],measured_reduction=False)
    if r['id'] in ['R01','R07']:change['rationale']='Révision Sprint5 : crédit numérique retiré, aucun écart de V/I établi ; contrôle existant reconnu avec limites de preuve.'
    if r['id']=='R05':change['rationale']='V5 et I3 inchangés ; p actuel chiffré affiné par le modèle du Sprint4 et confiance V portée àC, sans effet de contrôle nouvellement mesuré.'
    for rep in repairs:
        if rep.get('risk_id')==r['id'] and 'after_probability' in rep:rep['after_score']=c['score']

controls=prior('existing_controls.json')
for c in controls['controls']:
    if c['id'] in ['C03','C05']:
        c['scoring_credit_sprint3']=c['scoring_credit'];c['scoring_credit']='Sprint5 : aucun crédit numérique actuel. Présence/correction locale reconnue ; ampleur d’effet annuel non démontrée. Voir IR01/IR02.'
save('data/existing_controls.json',controls)
cl=['# Contrôles existants — actualisation Sprint5','', 'Aucune mesure catalogue n’est déployée. C03/C05 existent ; leurs crédits numériques antérieurs sont retirés. Source et portée des observations restent inchangées.','']
for c in controls['controls']:
    cl += ['## '+c['id']+' — '+c['name'],'','**Périmètre :** '+c['scope']+'. Sources : '+', '.join(c['evidence_ids'])+' ; slides '+', '.join(map(str,c['source_slides']))+'.',
      '**Opération :** '+c['evidence_of_operation'],'**Efficacité démontrée :** '+c['demonstrated_effectiveness'],
      '**Limites :** '+c['coverage_limitations'],'**Incertitude :** '+c['remaining_gaps_and_uncertainty'],'**Crédit :** '+c['scoring_credit'],'']
md('analysis/registre_controles_existants.md',cl)
save('data/sprint5_repairs.json',{'date':'2026-12-18','criteria_changed':False,'repairs':repairs})

# Les correspondances décrivent un effet possible, pas une conformité certifiée.
maps={
 'M01':(['R01','R02','R03','R04','R07','R09','R11','R12'],['J01','J08','J10']),
 'M02':(['R01','R02','R03','R05','R07','R12'],['J01','J05','J08','J11']),
 'M03':(['R05'],['J01','J05','J06','J08']),
 'M04':(['R02','R03','R04','R12'],['J01','J08','J11']),
 'M05':(['R06'],['J01','J08']),
 'M06':(['R10'],['J05','J06','J08']),
 'M07':(['R07','R12'],['J01','J02','J08']),
 'M08':(['R09'],['J08','J09']),
 'M09':(['R02','R04','R11','R12'],['J01','J08','J09','J11']),
 'M10':(['R02','R04','R07','R08','R09','R11','R12'],['J05','J06','J07','J09','J10']),
 'M11':(['R01','R02'],['J01','J02','J08']),
 'M12':(['R03','R05','R07','R08','R11','R12'],['J02','J03','J04','J07','J11'])}
details={
 'M01':('Détection et réponse : réduire la durée d’une activité non détectée ; prévention EDR dans son périmètre.','Inventaire des sources, santé agents, couverture cloud/portail et processus SOC ; n’assure ni MFA ni autorisation métier.','Tests d’alerte de bout en bout, sources manquantes visibles, attribution et temps de confinement mesurés.','Différé : SOC24/7 existant mais couverture incomplète reste un risque explicite ; aucun gain attribué au portefeuille retenu.'),
 'M02':('Réduire V des identités usurpées, accès privilégiés partagés et suppression de copies via un même compte.','Comptes nominatifs, suppression du partage, MFA portail, PAM éditeur/cloud, compte de secours isolé ; dépend des contrats, du support et des fenêtres approuvées.','Refus mot de passe seul, accès de secours contrôlé, révocation jeton, compte éditeur partagé désactivé, sessions privilégiées attribuées ; couverture exhaustive du périmètre.','Retenu : P02/P05/P12 relient plusieurs chemins ; ne gère pas les postes des420 intermédiaires.'),
 'M03':('Réduire le succès d’un changement de RIB/paiement par séparation de deux personnes et vérification indépendante du bénéficiaire.','Tous montants et canaux, identité des deux validateurs, indépendance réelle, traçabilité des overrides ; droits techniques protégés.','Cas centre/mobile/autres routes, auto-approbation et double session du même opérateur refusées, modification après accord invalidant la validation ; rapprochement des14 cas.','Retenu :14 pertes prouvées ; aucun crédit contre un faux sinistre à image trompeuse R10 ni baisse automatique de V annuelle.'),
 'M04':('Réduire V de l’exploitation d’un correctif et des images de restauration vulnérables.','Qualifier les41 retards dont8 cœur, compatibilité éditeur, exposition, tests de régression et retour arrière ; absence de preuve de correction ne vaut pas CVE exploitable certaine.','Inventaire complet, rescans et version applicative, fermeture des8 cœur, non-régression métier ; exceptions explicites sans leur donner le statut de correction.','Retenu : condition technique directement observée et dépendance des restaurations ; ne promet pas une reprise totale<=8 h.'),
 'M05':('Réduire V de lecture inter-banques par autorisation serveur à chaque objet et chaque requête.','Matrice des droits des3 banques, cas négatifs, gestion des jetons et versions ; le WAF ne remplace pas cette autorisation.','Retest indépendant de tous les accès croisés et rôles, preuves de refus et droits légitimes conservés ; pas un test positif unique.','Retenu : P06 démontré, aucun retest actuel ; aucune réduction de population d’un épisode réussi créditée.'),
 'M06':('Réduire l’acceptation de faux sinistres via analyse des images et contrôle métier.','Corpus qualifié et licite, cas payés avérés, faux positifs, expertise et voie de recours ; dépendance aux données et au processus antifraude.','Échantillon représentatif en aveugle, performance et coût des erreurs, preuve de fraude payée évitée.','Exclu du portefeuille année1 :600 kMAD et conversion des1 900 signaux en pertes inconnue ; besoin d’analyse maintenu, pas risque accepté.'),
 'M07':('Réduire V d’une exposition publique par garde-fous préventifs et revue continue des permissions.','Inventaire de tous espaces GED, politique de blocage public, exceptions approuvées, responsabilités cloud ; alertes locales à opérer sans présumer SOC étendu M01.','Tentative de publication interdite, dérive injectée détectée et traitée, inventaire complet et revues signées ; toutes les exceptions vérifiées.','Retenu : P04/I04 et absence de revue prouvée ; simple rapport CSPM sans blocage/traitement ne donne aucun crédit.'),
 'M08':('Réduire V et/ou durée d’un déni de service selon capacité prouvée.','Protection du chemin complet, DNS, débit, hébergeur et mécanisme de bascule ; niveau de service et tests de charge.','Tests maîtrisés d’absorption et retour de service, métriques et capacité ; pas d’essai risquant une interruption en ouverture.','Différé : incident mobile3 h/45 kMAD réel, mais dépendances cœur/données privilégiées ; R09 reste Élevé, escalade requise.'),
 'M09':('Réduire la probabilité de copies inutilisables/supprimées, et vérifier une restauration intègre.','Périmètres cœur/GED, rétention et volumes, stockage et identité séparés, compatibilité PAM, images corrigées, dépendances IAM/DNS ; pas redondance mobile achetée implicitement.','Suppression par compte AD/admin production refusée, copie propre restaurée en environnement isolé, intégrité métier contrôlée, temps/RPO mesurés et comparés àP14.','Retenu : branche R12 et gravité du cœur ; aucune baisse d’impact ou RTO métier garanti sans preuve de reprise complète.'),
 'M10':('Améliorer coordination, communication et reprise de bout en bout ; effet sur I seulement si durée/conséquence démontrée.','Services, prestataires, autorités et intermédiaires, critères métier et exercice compatible avec ouverture.','Exercice cyber avec décisions, restauration et validation métier, délais réels et actions corrigées ; ne pas confondre avec seul test de copie.','Différé :150 kMAD, ajout au portefeuille ferait2 270 ; ni J09 ni J10 ne sont dispensés, procédure et calendrier à instruire.'),
 'M11':('Réduire V de compromission des postes et pratiques des intermédiaires dans le périmètre négocié.','Contrats, propriétaires des postes, capacités de déploiement, support et droits ;420 intermédiaires ne signifie pas420 postes gérés par Kawkab.','Population couverte, conformité et tests d’accès, clauses appliquées et exceptions suivies.','Différé :220 kMAD ; MFA portail ne remplace pas cette protection, menace de vol de session conservée.'),
 'M12':('Établir licéité et obligations contractuelles, réduire les zones non maîtrisées si remédiations exécutées ; audit seul sans gain V/I.','Contrats complets, pays/destinataires, flux et sous-traitants, CNDP, rôles, SLA/réversibilité ; issue juridique peut imposer restriction.','Pièces opposables et voie applicable validées, clauses signées, auditabilité et actions suivies ; pas simple liste de documents manquants.','Retenu : P08/P10/P11 et obligations ; ce lot ne prouve pas la conformité et n’inclut pas automatiquement J12 audit cyber indépendant.')}
measures=[]
for mid,m in catalog.items():
    effect,dep,proof,reason=details[mid];riskids,oblig=maps[mid]
    measures.append({'id':mid,'label':m['label_verbatim'],'source_slide':10,'cost_year_one_kmad':m['cost_year_one_kmad'],
      'risk_ids':riskids,'legal_obligation_ids':oblig,'decision':'Sélection recommandée, non achetée, non mise en œuvre' if mid in selected else ('Exclu de l’arbitrage année1 ; réexaminer après données' if mid=='M06' else 'Différé et non financé dans ce portefeuille année1'),
      'selected':mid in selected,'expected_effect':effect,'dependencies_and_feasibility':dep,'effectiveness_evidence':proof,'rationale':reason,
      'price_scope':'Prix catalogue intégral CAPEX+OPEX année1 ; ventilation et récurrence année2 non fournies',
      'implementation_status':'Non exécuté ; livrable de conseil uniquement'})

alternatives=[
 {'id':'PA','name':'Prévention ciblée, données et reprise','measure_ids':selected,'selected':True,
  'rationale':'Traite autorisation API non retestée, exposition GED et revue, privilèges, correctifs cœur, fraude confirmée, copies et tiers. Couverture causale et obligations, pas nombre de contrôles ni somme de scores.',
  'remaining':'Détection cloud/portail et EDR, DDoS, images, postes agents, crise complète ; reprises longues encore possibles.'},
 {'id':'PB','name':'Exercice cyber à la place de CSPM','measure_ids':['M02','M03','M04','M05','M09','M10','M12'],'selected':False,
  'rationale':'Alternative plausible privilégiant coordination/reprise de bout en bout ; coût inférieur. Non retenue car P04/I04 et absence de revue restent une exposition directe des données sans garde-fou systématique.',
  'remaining':'M07 absent, publication GED toujours possible ; M10 ne remplace pas les permissions cloud. À reconsidérer si contrôle équivalent de posture est prouvé et financé.'},
 {'id':'PC','name':'Détection renforcée plutôt que correctifs/CSPM','measure_ids':['M01','M02','M03','M05','M09','M10','M12'],'selected':False,
  'rationale':'Alternative plausible orientée détection/réponse ; non retenue avec les41 correctifs critiques dont8 cœur non démontrés corrigés et revue cloud non prouvée.',
  'remaining':'M04/M07 absents ; admissible à réexaminer seulement après preuve de correction et de contrôle cloud équivalent sous financement confirmé.'}]
for alt in alternatives:
    alt['cost_year_one_kmad']=sum(catalog[m]['cost_year_one_kmad'] for m in alt['measure_ids'])
    alt['headroom_kmad']=2200-alt['cost_year_one_kmad'];alt['partial_scopes_or_discounts']=False
cost=sum(catalog[m]['cost_year_one_kmad'] for m in selected)
unpriced=[
 {'id':'U01','item':'Capacité interne, pilotage, traitement des alertes locales, validation métier et juridique','amount_kmad':None,'owner':'DG/DSI/métiers/conformité','action':'Confirmer charge et budget existant au jalon G00 ; pas assimilation à une ressource gratuite.'},
 {'id':'U02','item':'Audit cyber indépendant J12 si échéance dans la période','amount_kmad':None,'owner':'Conseil/audit interne','action':'G02 : dates, cycle, accord éventuel et devis indépendant ; M12 audit tiers ne le couvre pas par défaut.'},
 {'id':'U03','item':'Régularisations, éventuels frais et remédiations au-delà de la revue M12','amount_kmad':None,'owner':'Conformité/juridique/achats','action':'Chiffrer selon voie CNDP/contrats et exigences applicables ; JC01–JC04 restent conditionnelles.'},
 {'id':'U04','item':'Renouvellements et croissance après année1 : licences MFA/PAM/CSPM, stockage immuable, support','amount_kmad':None,'owner':'Finance/DSI/achats','action':'Obtenir engagements récurrents et clauses de sortie ; aucun montant année2 inventé.'},
 {'id':'U05','item':'Écarts de périmètre/devise/fiscalité/volumétrie des devis face au catalogue','amount_kmad':None,'owner':'Finance/achats','action':'Vérifier que le devis couvre intégralement les périmètres et tests demandés au prix all-in ; ne pas ajouter une TVA spéculative ni cacher un supplément.'}]
budget={'unit':'kMAD','mad_per_kmad':1000,'cap_year_one_kmad':2200,'selected_measure_ids':selected,'selected_total_kmad':cost,
 'selected_total_mad':1000*cost,'headroom_kmad':2200-cost,'headroom_mad':1000*(2200-cost),
 'headroom_status':'Marge non affectée ; pas un contrôle ni un coût estimé des obligations non chiffrées.',
 'cost_lines':[{'measure_id':m,'cost_year_one_kmad':catalog[m]['cost_year_one_kmad'],'source_slide':10,'charged_once':True} for m in selected],
 'catalogue_total_kmad':sum(m['cost_year_one_kmad'] for m in catalog.values()),
 'unselected_catalogue_kmad':sum(m['cost_year_one_kmad'] for mid,m in catalog.items() if mid not in selected),
 'full_catalogue_shortfall_kmad':1470,'discounts':[],'unpriced_commitments':unpriced,
 'budget_completeness':'Total des lots catalogue retenus complet ; coût total de toutes obligations/capacités non certifié tant que U01–U05 ne sont pas résolus.',
 'release_gate':'Avant engagement : devis comparables, capacité et obligations à échéance financées. Si besoins additionnels année1>80 kMAD sans budget existant prouvé, nouvel arbitrage/escalade ; aucune obligation supprimée.',
 'alternatives':alternatives,'not_computed':['ROI garanti','ALE résiduelle','somme de réductions ordinales','optimisation par nombre de mesures']}
save('data/treatment_portfolio.json',{'date':'2026-12-18','status':'Portefeuille recommandé aux autorités, sans achat/déploiement','measures':measures,'alternatives':alternatives})
save('data/treatment_budget.json',budget)

# Jalons forment un DAG ; les dépendances portent sur des jalons, pas sur la fin de tous les lots.
milestones=[]
def milestone(id,month,title,deps=()):milestones.append({'id':id,'due_month':month,'description':title,'depends_on':list(deps),'status':'Planifié, non réalisé'})
milestone('G00',1,'Visa T0, périmètres, ressources, devis all-in, autorités et fenêtres hors ouverture')
milestone('G02',1,'Vérifier dates d’audit J12, calendrier légal et devis si besoin',['G00'])
milestone('M12-01',1,'Qualifier pays, flux, rôle des tiers, pièces CNDP et contrats ; alerter si pratique ne peut être démontrée licite',['G00'])
milestone('G03',2,'Faire approuver destinataires/procédure de communication et besoins de crise ; charge à confirmer, sans prétendre réaliser M10',['G00','M12-01'])
milestone('M02-01',1,'Inventorier comptes partagés, accès portail/éditeur/cloud et comptes de secours',['G00'])
milestone('M02-02',2,'Rôles et comptes nominatifs validés ; pilote sans interruption',['M02-01'])
milestone('M02-03',4,'MFA portail généralisée, partage supprimé, secours et rôles de coffre isolés',['M02-02'])
milestone('M02-04',5,'PAM éditeur/cloud en production contrôlée et tests de contournement',['M02-03','M12-02'])
milestone('M03-01',2,'Définir tous canaux, droits nominatifs, deux validateurs et vérification RIB indépendante',['G00','M12-01'])
milestone('M03-02',3,'Piloter les workflows et tests adverses, y compris petits/gros montants et overrides',['M03-01'])
milestone('M03-03',4,'Déployer après validation Sinistres et tests, rapprocher routes des14 cas',['M03-02'])
milestone('M04-01',1,'Qualifier exposition/CVE et priorité des8 cœur ; compensations immédiates proposées si correction attend fenêtre',['G00'])
milestone('M04-02',2,'Corriger et rescanner les8 cœur sous compatibilité éditeur et fenêtre approuvée',['M04-01'])
milestone('M04-03',6,'Traiter les41 retards ou exceptions documentées, corriger images de reprise et pérenniser le suivi',['M04-02'])
milestone('M05-01',2,'Matrice d’autorisation et correctif pilote desAPI après accord partenaires',['G00','M12-01'])
milestone('M05-02',3,'Corriger le périmètre3 banques et tester droits légitimes et interdits',['M05-01'])
milestone('M05-03',4,'Retest indépendant satisfaisant, pas seule déclaration de correction',['M05-02'])
milestone('M07-01',2,'Inventaire complet des espaces et politique public par défaut interdit',['G00','M12-01'])
milestone('M07-02',4,'Pilote des garde-fous, exceptions approuvées et traitement local des alertes',['M07-01'])
milestone('M07-03',6,'Couverture et dérives testées, revues effectives avec preuve',['M07-02','M02-04'])
milestone('M09-01',3,'Périmètre données/volumes/rétention et architecture de copie isolée contractualisés',['G00','M12-01'])
milestone('M09-02',6,'Copie immuable administrée séparément et suppression adverse testée',['M09-01','M02-04'])
milestone('M09-03',8,'Restauration isolée et validation d’intégrité ; temps/RPO mesurés et écartsP14 escaladés',['M09-02','M04-03'])
milestone('M12-02',3,'Clauses, voie légale des flux et plan de régularisation justifiés ; sinon restriction soumise',['M12-01'])
milestone('M12-03',4,'Pièces et actions vérifiées, tiers auditables, besoins non couverts chiffrés/escaladés',['M12-02'])
milestone('GTRIM1',3,'Revue trimestrielle des risques et retards, même si un lot n’est pas achevé',['G00'])
milestone('GTRIM2',6,'Revue trimestrielle des preuves, périmètres, dépenses et risques non traités',['G00'])
milestone('GREV',9,'Challenge trimestriel du portefeuille et données d’exploitation, même si une mise en service a glissé',['G00'])
milestone('GCIBLE',12,'Revue des12 scénarios et demandes de décision ; pas de crédit cible si preuve/dépendance non vérifiée',['G00'])
for j in milestones:
    if j['id'] in ['GTRIM1','GTRIM2','GREV','GCIBLE']:
        j['review_occurs_even_if_inputs_missing']=True
        j['missing_evidence_blocks_credit_not_meeting']=True
        j['evidence_expected_from']=['M03-03','M05-03','M07-03','M09-03','M12-03','G03'] if j['due_month']>=9 else []
ms={m['id']:m for m in milestones}
specs={
 'M02':('DSI/RSSI','Distribution ; métiers des comptes privilégiés',['M02-01','M02-02','M02-03','M02-04']),
 'M03':('Direction Sinistres','Contrôle interne/RSSI',['M03-01','M03-02','M03-03']),
 'M04':('DSI avec éditeur','Sinistres/Distribution et RSSI',['M04-01','M04-02','M04-03']),
 'M05':('DSI/API','Distribution, banques partenaires et RSSI',['M05-01','M05-02','M05-03']),
 'M07':('DSI/cloud et RSSI','Sinistres, responsable des données et hébergeur',['M07-01','M07-02','M07-03']),
 'M09':('DSI/PRA','Sinistres/Distribution/RSSI et hébergeur',['M09-01','M09-02','M09-03']),
 'M12':('Conformité/juridique/achats','DSI et métiers contractants',['M12-01','M12-02','M12-03'])}
actions=[]
for mid,(owner,co,jalons) in specs.items():
    info=next(m for m in measures if m['id']==mid)
    actions.append({'id':mid,'measure':info['label'],'risk_ids':maps[mid][0],'legal_obligation_ids':maps[mid][1],
      'responsible_owner_proposed':owner,'coowners':co,'cost_year_one_kmad':catalog[mid]['cost_year_one_kmad'],
      'start_month':min(ms[j]['due_month'] for j in jalons),'end_month':max(ms[j]['due_month'] for j in jalons),
      'milestone_ids':jalons,'dependencies':sorted({d for j in jalons for d in ms[j]['depends_on'] if d not in jalons}),
      'implementation_window':'Analyse/configuration sans effet sur disponibilité possible en exploitation. Toute bascule, redémarrage, test perturbant ou retour arrière dans une fenêtre approuvée hors ouverture des agences ET centre d’appels ; horaires inconnus à confirmer. Sans fenêtre compatible, ne pas provoquer l’arrêt : replanifier/escalader.',
      'completion_evidence':info['effectiveness_evidence'],'effectiveness_test_id':'T-'+mid,
      'effectiveness_test':{'criteria':info['effectiveness_evidence'],'scope':info['dependencies_and_feasibility'],
        'pass_requires':'Couverture complète du périmètre approuvé, tests positifs/négatifs sans écart bloquant, traces conservées et visa métier/RSSI ; exceptions limitent tout crédit.',
        'limitation':'Un test technique réussi ne prouve pas à lui seul une probabilité annuelle ; recoter les hypothèses avec données métier.',
        'status':'Non exécuté ; futur critère de réception'},
      'ongoing_review_months':[3,6,9,12],
      'year_one_cost_scope':'CAPEX+OPEX année1 inclus agrégés au catalogue ; ventilation non fournie ; charge interne, devis et récurrence à confirmer avant engagement.'})
gates=[{'id':g,'measure_id':None,'cost_year_one_kmad':None,'funding_status':'Charge/éventuel achat non chiffré, capacité ou budget existant à démontrer ; pas coût zéro',
  'milestone_id':g,'owner':{'G00':'DG/Finance/DSI/métiers','G02':'Conseil/audit interne/conformité','G03':'DG/crise/conformité/communication','GTRIM1':'Risques/RSSI/propriétaires','GTRIM2':'Risques/RSSI/propriétaires','GREV':'Risques/RSSI/propriétaires','GCIBLE':'Risques/autorités habilitées'}[g]} for g in ['G00','G02','G03','GTRIM1','GTRIM2','GREV','GCIBLE']]
roadmap={'start':'T0 à approuver, aucune date d’exécution réelle inventée','duration_months':12,'milestones':milestones,'funded_actions':actions,
 'governance_and_unpriced_gates':gates,'cost_policy':'Seuls7 lots catalogue sont chiffrés et comptés une fois ; jalons/revues ne répètent pas ces coûts.',
 'no_planned_outage_during_opening':True,'schedule_assumption':'Capacité des responsables et parallélisme à faire confirmer àG00 ; le DAG n’est pas une preuve de disponibilité humaine.',
 'urgent_action_rule':'Les escalades actuelles démarrent dès décisionD, sans attendre la fin du plan. BornesCritiques : saisine Conseil sous24 h proposée, revue<=7 jours et plafond30 jours si exposition licite autorisée ; plan12 mois ne vaut jamais dérogation12 mois.'}
save('data/treatment_roadmap.json',roadmap)

# Cibles de conception : effet sur V uniquement. Aucune limitation crédible de gravité d’un épisode réussi n’est prouvée.
targets={
 'R01':([.05,.30,.75],['M02'],'MFA portail, fin du partage et PAM réduiraient les accès usurpés. Vol de session et postes agents non gérés persistent ; M11/M01 non financés.', 'Collecter essais de contournement, couverture et incidents/volumes ; la plage reste hypothèse TR01, pas effet mesuré.'),
 'R02':([.04,.15,.40],['M02','M04','M09'],'Réduction des entrées par privilèges/patchs et des échecs de copie ; M09 ne supprime pas l’infection. EDR/SOC étendus et exerciceM10 absents.', 'T-M02/T-M04/T-M09 ; aucune baisse I5 car retour métier propre total dans tolérances non démontré, ni mode dégradé financé.'),
 'R03':([.04,.15,.60],['M02','M04','M12'],'Accès éditeur nominatifs, temporaires, contrôlés et trace des changements ; clauses seules ne valent pas contrôle technique.', 'T-M02/T-M04, autorisations d’écriture réelles et tests d’abus ; lot altérable toujours potentiellement2 000, I4 conservé.'),
 'R04':([.04,.15,.40],['M04','M09'],'Fermeture des retards et gestion durable réduiraient le succès d’exploitation ; ni tous les nouveaux défauts ni la récidive ne sont éliminés.', 'Rescans et non-régression sur production/secours, preuves de restauration ; I5 conservé faute de délai métier vérifié.'),
 'R05':([.60,pmodel,.999999],['M03','M02','M12'],'Double validation et vérification du bénéficiaire réduiraient le taux de succès, mais la probabilité d’au moins un cas peut rester>=80 % ; aucun crédit numérique de V sans calibration.', 'T-M03 tous canaux, rapprochement des14 cas, overrides et dépendance des validateurs ; taux futur à établir avant franchissement d’un seuil V.'),
 'R06':([.02,.12,.55],['M05'],'Autorisation objet serveur correctement appliquée et retestée bloquerait le chemin démontré ; vulnérabilités futures et autres identités restent possibles.', 'T-M05 complet3 banques/rôles, nouveau test après chaque version ; aucune hypothèse de plafond de personnes, I4 conservé.'),
 'R07':([.03,.15,.70],['M07','M02','M12'],'Blocage préventif des accès publics, revues effectives et moindre privilège cloud réduiraient la récurrence ; un outil seulement installé ne suffit pas.', 'T-M07/T-M02, couverture de tous espaces et preuve de traitement des dérives ; volume/sensibilité exposable non limité, I4 central/I5 haut conservés.'),
 'R08':([.10,.35,.75],['M12'],'M12 établit pièces et remédiations ; M03 réduit le détournement RIB, pas la réutilisation de données. Pas de DLP ou supervision des copies démontrée.', 'Pas de baisse V/I. Pièces pays/flux/contrats et base juridique impératives ; audit seul ne prouve pas moindre fuite.'),
 'R09':([.20,.60,.90],[],'M08 non financé ; ni PAM, correctif ni CSPM ne prouve capacité anti-saturation de bout en bout.', 'V/I inchangés. Proposer financement M08 ou alternative d’évitement limitée après validation de la capacité métier ; aucun mode dégradé efficace inventé.'),
 'R10':([.05,.60,.90],[],'M06 non retenu ; le second valideur RIB M03 peut être trompé par un faux sinistre au bon bénéficiaire.', 'V/I inchangés. Qualifier faux dossiers payés, corpus et performance des sondages avant arbitrage M06.'),
 'R11':([.10,.30,.65],['M09','M12'],'Sauvegarde et clauses aident la reprise, mais aucune redondance indépendante GED/mobile ni tolérance de canal testée n’est achetée.', 'V/I inchangés ; obtenir SLA/rapport GED, dépendancesDNS et test mobile. M09 n’est pas un site alternatif mobile.'),
 'R12':([.02,.10,.35],['M02','M07','M09'],'Copies immuables administrées séparément, PAM et garde-fous réduiraient la probabilité de l’événement conjoint compromission+besoin de restauration sans copie fiable.', 'T-M02/T-M09, suppression adverse et restauration intègre ; I5 conservé si l’échec survient, IAM/DNS et retour métier complet restent des dépendances.')}
residuals=[]
for r in rs:
    rid=r['id'];p,measureids,cause,verification=targets[rid];current=r['assessment']['current']
    dims=copy.deepcopy(current['impact']['dimensions'])
    for d,q in dims.items():
        q['confidence']='C';q['rationale']='Gravité conditionnelle conservée : '+q['rationale']+' Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée.'
    target={'state_definition':'Estimation conditionnelle à finM12 vérifiée, annualisée sur les12 mois suivants ; aucune mesure déjà réalisée.',
      'horizon':'12 mois après validation de la configuration cible àfinM12 ; date dépend deT0, pas l’exposition moyenne de l’année de déploiement',
      'likelihood':{'probability_working_range':dict(zip(['low','central','high'],p)),'levels':{k:likelihood_level(v) for k,v in zip(['low','central','high'],p)},
        'rationale':cause,'confidence':'C','assumption_id':'TR'+rid[1:]},
      'impact':{'aggregation':'Maximum des six dimensions ; épisode identique au courant','dimensions':dims,'confidence':'C'},
      'confidence':'C','confidence_rationale':'Efficacité et périmètre non vérifiés ; nombres de cible sont hypothèses de conception, jamais une acceptation anticipée.',
      'selected_measure_ids':measureids,'required_test_ids':['T-'+m for m in measureids],
      'verification_required':verification,'annual_probability_is_measured':False,
      'all_prerequisites_required':['G00','G02','G03','GCIBLE']}
    target['results']={k:assess(target['likelihood']['levels'][k],{d:dims[d][k] for d in DIMENSIONS},'C',r['legal_assessment']['state']) for k in ['low','central','high']}
    c=target['results']['central'];high=target['results']['high']
    target['likelihood']=copy.deepcopy(target['likelihood'])
    target['score']=c['score'];target['impact_level']=c['impact']
    target['status']='Cible estimée, non mise en œuvre, non testée, non acceptée'
    target['score_rationale']=f"V{target['likelihood']['levels']['central']} × I{c['impact']} = {c['score']}, brut {c['raw_band']}, décision {c['decision_band']} après planchers ; confianceC et borne haute {high['decision_band']} interdisent l’acceptation ordinaire ici."
    target['effect_on_likelihood']=target['likelihood']['levels']['central']-current['likelihood']['levels']['central']
    target['effect_on_impact']=0
    target['failure_rule']='Si test/couverture/dépendance échoue, aucun crédit cible : utiliser la cotation actuelle et réévaluer ; aucune baisse de l’état actuel sur promesse.'
    r['target_residual']=target
    residuals.append({'risk_id':rid,'title':r['title'],'owner':r['business_risk_owner'],'current':copy.deepcopy(current),
      'target':target,'legal_obligation_ids':r['legal_obligation_ids'],'ordinary_acceptance_now':False,'central_moderate_eligibility_only':c['decision_band']=='Modéré'})

ranked=sorted(rs,key=lambda r:(-BANDS.index(r['assessment']['current']['results']['central']['decision_band']),-r['assessment']['current']['results']['central']['score'],-r['rank_tiebreak']['legal_verification_priority'],-r['rank_tiebreak']['shared_dependency_priority'],r['id']))
avoidance={
 'R01':'Suspendre un compte compromis ou partagé sans identité fiable, sous décision Distribution et solution d’accès nominatif validée.',
 'R02':'Arrêt du cœur ne supprime pas les obligations de service ; comparer continuité et isolement en crise, pas abandon de l’assurance.',
 'R03':'Suspendre les sessions éditeur non nominatives/non supervisées ; organiser une maintenance compatible, après validation du métier.',
 'R04':'Restreindre le chemin exposé non corrigeable jusqu’à fenêtre sûre ; compatibilité et effets métier à approuver.',
 'R05':'Suspendre les changements RIB non vérifiables ou route défaillante, sans imposer un arrêt complet des règlements ; capacité manuelle à établir.',
 'R06':'Suspendre la fonction API vulnérable ou son accès croisé jusqu’au retest si correction indisponible ; accord partenaires/métier et coût d’interruption à instruire.',
 'R07':'Interdire toute publication GED publique et révoquer une exception non justifiée ; ne pas présumer que toute GED est déjà privée.',
 'R08':'Restreindre les flux/écritures dont la licéité et les garanties ne peuvent être établies après instruction conformité ; absence de pièce seule ne prouve pas l’illégalité.',
 'R09':'Suspendre temporairement une fonction attaquée si cela réduit les dommages et qu’une capacité alternative est démontrée ; pas déviation gratuite présumée.',
 'R10':'Refuser l’approbation automatique d’un dossier non étayé après avis métier/juridique ; charge d’expertise et droits de l’assuré à chiffrer.',
 'R11':'Réversibilité ou autre fournisseur seulement après devis et preuve de capacité ; aucune migration de remplacement financée implicitement.',
 'R12':'Empêcher toute réplication d’une corruption et tout usage d’une copie non fiable en crise ; dépend du diagnostic et d’une décision autorisée.'}
evaluations=[]
for i,r in enumerate(ranked,1):
    r['preliminary_rank']=i;rid=r['id'];c=r['assessment']['current']['results']['central'];h=r['assessment']['current']['results']['high']
    iscrit=h['decision_band']=='Critique';authority='Conseil' if iscrit else 'DG sous délégation Conseil'
    route={'central_band':c['decision_band'],'upper_working_band':h['decision_band'],'authority':authority,
      'ordinary_acceptance_allowed':False,'temporary_max_days':30 if iscrit else 90,'first_review_max_days':7 if iscrit else 30,
      'escalation_due':'Alerte DG/RSSI immédiate, saisine Conseil sous24 h' if iscrit else 'DG sous2 jours ouvrés ; comité/Conseil informé sous10 jours ouvrés',
      'quality_gate':'ConfianceC ; pas acceptation ordinaire. Décision provisoire seulement sous autorité, bornes et conditions.',
      'legal_gate':'Pratique juridiquement non résolue : acceptation suspendue jusqu’à avis conformité.' if rid=='R08' else 'Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.',
      'legal_restrictions':'Les délais sont plafonds proposés à compter d’une vraie signatureD, pas accord donné ni autorisation de pratiquer un acte illicite.',
      'implementation_horizon_is_not_acceptance_duration':True}
    r['decision_route']=route
    funded=[m for m in selected if rid in maps[m][0]];unfunded=[m for m in catalog if m not in selected and rid in maps[m][0]]
    options={
      'reduction':{'funded_measures':funded,'unfunded_candidates':unfunded,'status':'Recommandée ; limites et cible conditionnelle documentées'},
      'avoidance':{'option':avoidance[rid],'status':'Option sélective à arbitrer ; coûts/capacité et effets métier à établir, non mise en œuvre'},
      'sharing':{'option':'Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement.',
        'status':'Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.'},
      'retention':{'option':'Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan.',
        'status':'Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.'}}
    ev={'risk_id':rid,'priority_rank':i,'title':r['title'],'current_central':c,'current_upper':h,'route':route,
      'acceptable_ordinary':False,'requires_treatment':True,'requires_escalation':True,'proposed_disposition':'Réduction financée et exposition restante à escalader' if funded else 'Réduction différée non financée ; maintien temporaire à demander ou évitement ciblé à instruire',
      'legal_obligation_ids':r['legal_obligation_ids'],'options':options,'target_central':r['target_residual']['results']['central'],
      'target_upper':r['target_residual']['results']['high'],'target_ordinary_acceptable_now':False,
      'additional_treatment_need':', '.join(unfunded) or 'Compléter les preuves/périmètres et limiter la gravité avant toute acceptation',
      'risk_owner':r['business_risk_owner']['proposed_function']}
    r['evaluation_sprint5']=ev;evaluations.append(ev)
    if rid=='R05':
        r['financial_risk']['ordinal_assessment_updated_at_sprint5']=True
        r['financial_risk']['sprint5_reconciliation']='Probabilité actuelle alignée au modèle financier, V5 conservé et confiance V=C ; ancienne divergence du Sprint4 conservée comme historique.'
register.update(version='1.2-sprint5',status='Évaluation et traitement recommandés ; aucune approbation, achat, mise en œuvre ou acceptation.',
  scoring_warning='Révisions IR01–IR06 tracées ; critères v1 inchangés ; actuel distinct de cible conditionnelle, aucun effet des mesures proposées compté comme déjà opérationnel.',
  ranked_current_risk_ids=[r['id'] for r in ranked],target_assessment_horizon='12 mois après vérification finM12, T0 et date de cible à fixer',
  evaluation_reference='data/risk_evaluation.json',treatment_reference='data/treatment_portfolio.json',matrix_results='results/risk_matrices.json')
save('data/risk_register.json',register)
res_register={'date':'2026-12-18','state':'Cibles de conception non établies, confianceC','horizon':register['target_assessment_horizon'],
  'portfolio_id':'PA','risk_count':12,'risks':residuals,'annual_residual_ale_computed':False,
  'not_a_deployment_year_forecast':True,'confidence_upgrade_requires':'Tests et observations représentatifs, validation métier des hypothèses et bornes ; aucun B automatique après installation.'}
save('data/target_residual_register.json',res_register)
save('data/target_residual_assumptions.json',{'assumptions':[{'id':r['target_residual']['likelihood']['assumption_id'],'risk_id':r['id'],
 'probability_working_range':r['target_residual']['likelihood']['probability_working_range'],'rationale':r['target_residual']['likelihood']['rationale'],
 'source':'Mesures catalogue proposées, mécanisme causal ; pas de taux d’efficacité fourni par l’énoncé',
 'confidence':'C','sensitivity':'Borne haute large maintenue ; si preuve ne soutient pas l’hypothèse, reprendre l’actuel sans crédit.',
 'verification':r['target_residual']['verification_required']} for r in rs]})
save('data/risk_evaluation.json',{'date':'2026-12-18','criteria_version':'1.0 conservée','acceptable_current_risk_ids':[],
 'treatment_required_risk_ids':[r['id'] for r in rs],'escalation_required_risk_ids':[r['id'] for r in rs],
 'priority_order':[r['id'] for r in ranked],'ranking_rule':register['ranking_rule'],'evaluations':evaluations})

ars=prior('risk_assumptions.json')
for item in ars['items']:
    if item['risk_id'] in ['R01','R05','R07']:
        item['sprint5_previous_current_range']=copy.deepcopy(item['probability_working_ranges']['current'])
        item['probability_working_ranges']['current']=copy.deepcopy(byid[item['risk_id']]['assessment']['current']['likelihood']['probability_working_range'])
        if item['risk_id']=='R05':
            item['sprint5_previous_inherent_range']=copy.deepcopy(item['probability_working_ranges']['inherent'])
            item['probability_working_ranges']['inherent']=copy.deepcopy(byid['R05']['assessment']['inherent']['likelihood']['probability_working_range'])
        item['sprint5_update']='Réparation tracée dans data/sprint5_repairs.json ; aucun fait source modifié.'
save('data/risk_assumptions.json',ars)
ff=prior('financial_risk_fields.json');ff['fields']['R05']=byid['R05']['financial_risk'];save('data/financial_risk_fields.json',ff)

missing=[
 ('E01',['P01','P02','I05'],'RSSI/Distribution','Couverture réelle, sessions, MFA et comptes partagés ; tests T-M02','M02-02','Bloque crédit cible/acceptation, pas la conception du lot'),
 ('E02',['P05'],'DSI/éditeur','CVE/exposition, preuves des8 correctifs cœur et droits éditeur','M04-01','Bloque choix de changement précis et contrôle de sécurité, urgence à qualifier'),
 ('E03',['P06'],'DSI/API/banques','Rapport de test et retest de toutes autorisations, population exposable','M05-03','Bloque clôture R06 et tout crédit cible'),
 ('E04',['P04','I04','P09'],'DSI/cloud/Sinistres','Tous espaces, personnes distinctes, sensibilité, journaux et revues ; consultation non établie','M07-01','Bloque confiance sur impact et crédit de couverture'),
 ('E05',['P08','P10'],'Conformité/juridique','Pays, flux, récépissés/voies CNDP, contrats et champ exact SI du centre','M12-01','Bloque acceptation de la pratique dépendante, pas constat automatique d’illégalité'),
 ('E06',['P11','P12','P13','P14'],'DSI/PRA et métiers','Suppression adverse, copie propre, identité isolée, temps/RPO, IAM/DNS et mobile ; pas seulement bascule','M09-03','Bloque baisse d’impact, acceptation et preuve de reprise métier'),
 ('E07',['I02','P03','P07'],'Sinistres/antifraude/Finance','Dates/montants et regroupements des14 cas, voies inconnues, opportunités, fraude image payée','M03-01','Bloque rendement financier/efficacité et baisse V deR05/R10'),
 ('E08',['P09','P13','P15'],'Audit interne/Conseil','Date/cycle audit indépendant, transmission et devis si besoin ; ressources et engagements récurrents','G02','Bloque déclaration de budget complet et engagement si obligations à échéance non financées'),
 ('E09',['P15'],'DG/crise/conformité','Procédure communication, contacts, autorités, modalités/délais applicables ; exerciceM10 non financé','G03','Bloque déclaration de préparation crise complète et éventuelle baisse I'),
 ('E10',['P09','I03'],'DSI/achats/métiers','Capacité SOC hors lots, disponibilité cloud/mobile, SLA, profils de coût et fenêtres d’ouverture','G00','Bloque garantie de capacité, RTO et respect effectif des fenêtres')]
dp1={'id':'DP1','decision':'OUI CONDITIONNEL pour prioriser et recommander le portefeuille ; NON pour certifier l’exposition ou accepter les risques.',
 'repairs_completed':['IR01','IR02','IR03','IR04','IR05','IR06'],
 'fragile_assumptions':['p cœur35 % non observé ; incidentI01 limité à un agent','Prior/dispersion/gravité de fraude fondés sur une année agrégée','Volumes/personnes, taux d’effet des contrôles et tolérancesGED/mobile non validés','Indépendances et supports de queue des modèles, coûts linéaires et ventilation F02/F03 inconnue','Capacité des responsables, périmètre all-in et récurrence non chiffrés'],
 'missing_evidence':[{'id':i,'source_ids':p,'owner':o,'required':req,'due_milestone':due,'blocking':block,'status':'Non obtenu ; demande proposée'} for i,p,o,req,due,block in missing],
 'can_proceed':['Recommandation et comparaison de lots catalogue sans réduction arbitraire de prix','Collecte des pièces et conception des contrôles ciblant des conditions directement observées','Préparation du phasage, critères de réception et demandes de ressources, sous visas G00/G02'],
 'cannot_proceed_without_gate':['Engagement contractuel si capacité, scope, coûts légaux et obligations à échéance non financés','Acceptation ordinaire, déclaration de conformité ou baisse effective de l’actuel','Réduction financière garantie, promesse deRTO ou remise à zéro des risques après achat','Maintien d’une pratique dont la licéité demeure non établie sans instruction et décision de l’autorité'],
 'follow_up_analysis':['Requalifier toutes les bornes avec propriétaires et rapports détaillés','Recalibrer fréquence/gravité de fraude, campagnes et taux de succès après contrôle ; pas zéro incident⇒risque nul','Évaluer les scénarios de panne longue et les dépendances de reprise avant baisse I','Chiffrer U01–U05 et dater les obligations à échéance avant achats'],
 'consultants_decision_only':True}
dp2={'id':'DP2','decision':'NON : le portefeuille ne démontre pas l’acceptabilité globale des cibles.',
 'accepted_risk_ids':[],'central_critical_ids':[r['risk_id'] for r in residuals if r['target']['results']['central']['decision_band']=='Critique'],
 'central_high_ids':[r['risk_id'] for r in residuals if r['target']['results']['central']['decision_band']=='Élevé'],
 'central_moderate_ids':[r['risk_id'] for r in residuals if r['target']['results']['central']['decision_band']=='Modéré'],
 'all_target_confidence':'C','upper_band_route_required':True,
 'reason':'Planchers I4/I5 inchangés ; cibleC et bornes hautes interdisent l’acceptation ordinaire, y compris R01 central Modéré. Les points centraux seuls ne suffisent pas.',
 'additional_needs':['R02/R04/R12 : limiter la gravité par reprise métier complète vérifiée ; M10 et besoins d’architecture/capacité à chiffrer, pas garantie de réduction deI5','R01 : télémétrie et protection des intermédiaires M01/M11, vol de session et bornes à qualifier','R07/R08 : prouver périmètre cloud, flux licites et contrôles sur copies/tiers ; formalités obligatoires indépendantes des scores','R09 : protection DDoS M08 ou évitement ciblé sous capacité de secours prouvée','R10 : qualifier pertes et arbitrer M06 ou contrôles métier chiffrés','R11 : dépendances/redondance et délaisGED/mobile à établir, au-delà d’un seul test de copie'],
 'escalation_requests':['Conseil : exposition critique actuelle/cible de borne haute, financement manquant, nécessité d’évitement et limitations temporaires licites','DG : maintien temporaire des bandesÉlevées, moyens de preuve et capacités internes, jalons et expirations','Conformité : pièces et licéité des flux avant toute décision sur la pratique ; tout écart obligatoire confirmé doit être régularisé','Risques : requalifier àfinM12 ; si une borne ne peut être défendue, laisser indéterminé et suspendre acceptation plutôt que forcer un score'],
 'conditional_moderate_path':'Pour R01 seulement au point central : DG<=180 jours, revue<=90 jours si preuvesA/B, périmètre licite et borne haute ramenée àModéré ; ces conditions ne sont pas satisfaites ici.',
 'no_automatic_renewal':True,'no_waiver_for_budget_or_catalogue_exclusion':True,'approval_status':'Aucune décision signée ; propositions des consultants.'}
save('data/assessment_decision_points.json',{'DP1':dp1,'DP2':dp2})

legal_map={
 'J01':(['M02','M04','M05','M07','M09'],['M01','M11'],'Mesures proportionnées à démontrer ; détection et postes agents non couverts restent des limites, pas conformité globale déclarée.'),
 'J02':(['M12','M07'],[],'Contrats/instructions/garanties et surveillance réelle des sous-traitants ; facturation des remédiations à vérifier.'),
 'J03':(['M12'],[],'Qualifier formalités par traitement/canal/données, notamment santé ; ne pas conclure que siège couvre tous flux.'),
 'J04':(['M12'],[],'Pays/destinataires et voie43/44 à justifier ; acceptation de la pratique suspendue si non établie, sans infraction inventée.'),
 'J05':(['M03','M12'],[],'G00 : gouvernance, contrôle interne et moyens ; fonctions proposées, pas signatures réelles.'),
 'J06':(['M03','M12'],['M10'],'Procédures métier/crise à compléter viaG03 ; charge interne à confirmer, exerciceM10 non acheté.'),
 'J07':(['M12'],[],'G00 : politique, responsabilités, reporting et délégations à approuver par les organes habilités.'),
 'J08':(['M02','M03','M04','M05','M07','M09'],['M01','M06','M08','M11'],'Contrôles/test et surveillance restent à prouver, particulièrement journaux cloud/portail ; exclusions catalogue ne valent pas dispense.'),
 'J09':(['M09'],['M10'],'M09 teste la copie/restauration ; ne prouve pas un exercice completPCA/crise. Vérifier couverture et date du cycle annuel ; combler tout besoin obligatoire avec ressources et devis.'),
 'J10':([],['M10'],'G03 : communication appropriée et opportune à formaliser ; pas délai universel72 h, pas notification réellement réalisée ici.'),
 'J11':(['M12'],[],'Qualifer prestationSI et clauses obligatoires, auditabilité, continuité et réversibilité ; pas contrat complet fourni.'),
 'J12':([],[],'G02 : audit cyber indépendant distinct deM12 ; calendrier, accord éventuel, coût et transmission à vérifier ; pas échéance triennale inventée.')}
obligations=[]
for j in legal['retained_obligations']:
    funded,gaps,action=legal_map[j['id']]
    obligations.append({'id':j['id'],'title':j['title'],'exact_provision':j['exact_provision'],'official_url':j['official_url'],
      'funded_measure_ids':funded,'unfunded_relevant_measures':gaps,'remaining_required_action':action,
      'responsible_function':j['responsible_function'],'original_applicability':j['applicability'],'case_evidence':j['case_evidence'],
      'compliance_status':'Non certifiée ; preuves et remédiations à établir, aucune obligation levée par exclusion budgétaire',
      'mandatory_if_gap_confirmed':'Régulariser/restrictre la pratique selon avis conformité ; aucune autorité de risque ne dispense d’un droit impératif.'})
save('data/treatment_legal_traceability.json',{'retained_obligations':obligations,'conditional_rule_ids':['JC01','JC02','JC03','JC04'],
 'conditional_owner':'Conformité/juridique viaM12/G00','conditional_status':'Statut public/IIV/opérateur, classification et dates opposables à établir ; aucun achat cloud qualifié présumé obligatoire pour ce cas sans champ établi.',
 'new_legal_research_performed':False,'source_register':'data/legal_register.json, versions et réserves du Sprint2 conservées'})

# Registres lisibles et matrices sont reconstruits à partir des données actuelles réparées.
def scoretext(a):
    c=a['results']['central'];return f"V{a['likelihood']['levels']['central']}/I{c['impact']}/S{c['score']} — {c['decision_band']}"
el=['# Évaluation et décision de qualité — Sprint5','',
 '**DP1 : assez étayé pour recommander un portefeuille conditionnel ; insuffisant pour accepter les risques ou certifier leurs fréquences/impacts.** Réparations effectuées avant sélection, sans changer les critères v1. Aucune consultation effective ou signature n’est prétendue.','',
 '## Réparations avant arbitrage','', '| ID | Sujet | Réparation / effet |','|---|---|---|']
for rep in repairs:el.append('| '+rep['id']+' | '+rep['issue']+' | '+rep['rationale']+(f" Score {rep['before_score']}→{rep['after_score']}." if 'after_score' in rep else '')+' |')
el += ['','R01 : V5/I3/S15 ; R07 : V4/I4/S16. Cinq risques actuels Critiques et septÉlevés après correction, contre quatre/huit auparavant. Les douze sont désormais de confiance globaleC ; le fait des14 fraudes ne perd pas sa qualité de fait, seule la projection annuelle chiffrée est requalifiée.','',
 '## Évaluation de chaque risque','', '| Priorité | Risque | Actuel central | Borne haute | Disposition | Autorité provisoire |','|---:|---|---|---|---|---|']
for e in evaluations:el.append('| '+str(e['priority_rank'])+' | '+e['risk_id']+' — '+e['title']+' | '+scoretext(byid[e['risk_id']]['assessment']['current'])+' | '+e['current_upper']['decision_band']+' | '+e['proposed_disposition']+' | '+e['route']['authority']+' |')
el += ['','**Acceptables ordinairement : aucun. Traitement et escalade : les douze.** Le circuit suit la borne haute et le droit, pas le seul score central. La priorité numérique conserve bande/score/urgence de vérification juridique/dépendance/ID. Les actions rapides comme M03 peuvent démarrer en parallèle ; ce classement n’est pas un ordre de dépenses ni une ALE.',
 '', 'BornesCritiques : DG/RSSI immédiatement, saisine Conseil sous24 h, exception temporaire licite<=30 jours, revue<=7 jours et suivi quotidien selon cadre proposé. BornesÉlevées R05/R10 : DG sous2 jours ouvrés, maintien<=90 jours, revue<=30 jours, comité/Conseil informé sous10 jours ouvrés. D est une vraie signature à obtenir ; pas d’accord implicite ou de dérogation12 mois par ce plan.',
 '', '## Preuves manquantes et suite d’analyse','', '| ID | Sources | Responsable proposé | Pièce / analyse | Jalon | Effet bloquant |','|---|---|---|---|---|---|']
for e in dp1['missing_evidence']:el.append('| '+' | '.join([e['id'],', '.join(e['source_ids']),e['owner'],e['required'],e['due_milestone'],e['blocking']])+' |')
el += ['','## Décisions pouvant avancer','']+['- '+v for v in dp1['can_proceed']]
el += ['','## Décisions suspendues / à escalader','']+['- '+v for v in dp1['cannot_proceed_without_gate']]
el += ['','Les plages TR de cible sont des hypothèses de conception, sans preuve de taux d’efficacité. Si elles ne peuvent être bornées par les propriétaires, laisser indéterminé lors de la décision réelle. L’achat seul ne prouve jamais la baisse de risque.']
md('analysis/evaluation_risques.md',el)

pl=['# Portefeuille et comparaison des options — Sprint5','',
 '**PA recommandé : M02/M03/M04/M05/M07/M09/M12, total2 120 kMAD, marge80 kMAD sur2 200.** Coûts catalogue complets, aucun rabais ni périmètre partiel utilisé pour faire entrer un lot. Les autorités approuvent les engagements ; aucun achat ou déploiement effectué.','',
 '## Choix entre portefeuilles','', '| Portefeuille | Lots | Coût année1 kMAD | Marge kMAD | Motif / limites |','|---|---|---:|---:|---|']
for alt in alternatives:pl.append('| '+alt['id']+' — '+alt['name']+' | '+', '.join(alt['measure_ids'])+' | '+str(alt['cost_year_one_kmad'])+' | '+str(alt['headroom_kmad'])+' | '+alt['rationale']+' '+alt['remaining']+' |')
pl += ['','L’arbitrage privilégie les conditions directement observées : API inter-banques non retestée, GED publique et revue absente, privilèges partagés, correctifs du cœur, paiements détournés, copies supprimables et tiers. La quantification du cœur souligne sa matérialité, sans prétendre à un ROI garanti. Aucun total de points ordinaux « économisés » ou de contrôles achetés n’est utilisé comme objectif.',
 '', '## Décision par mesure et effet attendu','', '| ID | Mesure | Coût kMAD | Risques | Obligations | Décision et motif |','|---|---|---:|---|---|---|']
for m in measures:pl.append('| '+' | '.join([m['id'],m['label'],str(m['cost_year_one_kmad']),', '.join(m['risk_ids']),', '.join(m['legal_obligation_ids']),m['decision']+'. '+m['rationale']])+' |')
for m in measures:
    pl += ['','### '+m['id']+' — mécanisme, faisabilité et preuve','', '**Effet :** '+m['expected_effect'],
      '**Dépendances :** '+m['dependencies_and_feasibility'],'**Preuve requise :** '+m['effectiveness_evidence']]
pl += ['','## Comparaison réduction / évitement / partage / rétention','']
for e in evaluations:
    pl += ['### '+e['risk_id'],'', '**Réduction :** '+(', '.join(e['options']['reduction']['funded_measures']) or 'Pas de lot financé spécifique')+' ; candidats non financés : '+(', '.join(e['options']['reduction']['unfunded_candidates']) or 'aucun de plus au catalogue')+'.',
      '**Évitement :** '+e['options']['avoidance']['option'], '**Partage :** '+e['options']['sharing']['option']+' '+e['options']['sharing']['status'],
      '**Rétention :** '+e['options']['retention']['option']+' '+e['options']['retention']['status'],'']
pl += ['## Coût d’opportunité et exposition restante','',
 'M01 différé380, M06 exclu de ce budget600, M08 différé200, M10 différé150, M11 différé220 : total1 550 kMAD. Tous les12 lots coûtent3 670, soit1 470 au-dessus du plafond. Ajouter M10 seul porterait PA à2 270, dépassement70 ; M08 à2 320, dépassement120. Ces prix ne sont pas réduits arbitrairement.',
 '', 'M01 absent : pas de correction déclarée de tous les journaux cloud/portail ou couverture EDR ; M06 absent : fraude image non résolue ; M08 absent : saturation mobile non réduite ; M10 absent : pas d’exercice complet de crise financé ; M11 absent : agents hors gestion conservés. Les obligations J09/J10/J12 et les autres obligations applicables restent à traiter même si un produit n’est pas acheté. La réserve80 ne constitue pas le prix de ces travaux.']
md('analysis/portefeuille_traitement.md',pl)

bl=['# Budget année1 — Sprint5','', '**Plafond :2 200 kMAD =2 200 000 MAD. Sélection :2 120 kMAD =2 120 000 MAD. Marge :80 kMAD =80 000 MAD.**','',
 '| Lot partagé compté une fois | Coût catalogue année1 kMAD | Source |','|---|---:|---|']
for line in budget['cost_lines']:bl.append('| '+line['measure_id']+' — '+catalog[line['measure_id']]['label_verbatim']+' | '+str(line['cost_year_one_kmad'])+' | Slide10 |')
bl += ['| **Total recommandé** | **2 120** | Somme des7 lots uniques |','| **Marge non affectée** | **80** | 2 200−2 120 |','',
 'Les prix sont CAPEX+OPEX année1 agrégés dans le cas. La ventilation comptable, la TVA déjà incluse ou non et les engagements après année1 ne sont pas fournis ; aucun partage ou supplément fiscal inventé. Le prix est compté au niveau du lot, jamais par scénario, jalon, test ou service. Pas de mensualisation fictive des décaissements.',
 '', '## Besoins non chiffrés et conditions de financement','', '| ID | Besoin | Responsable | Suite / garde-fou |','|---|---|---|']
for u in unpriced:bl.append('| '+' | '.join([u['id'],u['item'],u['owner'],u['action']])+' |')
bl += ['','**Aucun montant inconnu n’est traité comme zéro.** Le budget est complet pour les lots catalogue retenus, pas une certification du coût total de toutes les obligations. G00/G02 bloquent l’engagement si un besoin légal à échéance ou une capacité essentielle n’est pas financé. Un devis additionnel peut utiliser la marge après autorisation, sans lui attribuer d’avance80 ; au-delà, replanifier/arbitrer ou demander financement distinct, sans déroger au droit. Aucun prix catalogue ne devient rabais pour absorber un surcoût.',
 '', 'Contrôle indépendant prévu dans `validate_sprint5.py` : relire les coûts du tableau de la slide10 du PPTX, les rapprocher par libellé, puis recalculer le total/marge des identifiants uniques. Ce contrôle ne remplace pas un devis fournisseur réel.']
md('analysis/budget_traitement.md',bl)

rl=['# Feuille de route12 mois — Sprint5','',
 '**M1 à M12 après T0 approuvé, date non fournie.** Tous les jalons sont proposés, non réalisés. Aucun arrêt planifié pendant l’ouverture des agences ou du centre d’appels. Prévoir fenêtre compatible et retour arrière ; sans créneau sûr, replanifier ou escalader, pas inventer une exception.',
 '', '| Lot | Responsable proposé | Coût kMAD | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 |','|---|---|---:|'+ '|'.join(['---']*12)+'|']
for a in actions:
    months=[('●/Revue' if m in [3,6,9,12] else '●') if a['start_month']<=m<=a['end_month'] else ('Revue' if m in [3,6,9,12] else '—') for m in range(1,13)]
    rl.append('| '+' | '.join([a['id'],a['responsible_owner_proposed'],str(a['cost_year_one_kmad']),*months])+' |')
rl += ['','Le parallélisme suppose des ressources à confirmer àG00 ; un graphe sans cycle n’est pas une preuve de capacité humaine. Les coûts des jalons et revues ne répètent pas les lots. G02 audit indépendant et G03 communication/crise ont des charges non chiffrées, pas des lots gratuits. M10 exercice complet reste non financé.',
 '', '## Jalons et dépendances','', '| ID | Échéance | Jalon | Prérequis |','|---|---:|---|---|']
for j in sorted(milestones,key=lambda x:x['due_month']):rl.append('| '+j['id']+' | M'+str(j['due_month'])+' | '+j['description']+' | '+(', '.join(j['depends_on']) or 'Aucun')+' |')
for a in actions:
    rl += ['','## '+a['id']+' — '+a['measure'],'', '**Risques :** '+', '.join(a['risk_ids'])+' ; obligations '+', '.join(a['legal_obligation_ids'])+'.',
      '**Responsable :** '+a['responsible_owner_proposed']+' ; associés '+a['coowners']+'.',
      '**Dépendances de phase :** '+', '.join(a['dependencies'])+'.', '**Fenêtre :** '+a['implementation_window'],
      '**Achèvement et test '+a['effectiveness_test_id']+' :** '+a['completion_evidence'],
      '**Réception :** '+a['effectiveness_test']['pass_requires'], '**Limite du test :** '+a['effectiveness_test']['limitation']]
rl += ['','## Contrôle des échéances et risques pendant déploiement','',
 roadmap['urgent_action_rule'],
 'La revue G02 doit rapprocher le plan des vraies échéances juridiques ; M4/M8 n’autorise jamais à reporter une obligation déjà exigible. M09 teste restauration de copie et intégrité, pas l’ensemble de la cellule de crise, de la bascule des canaux ou des délais métier. Toute extension de périmètre doit être devisée, pas dissimulée dans le lot.',
 'La cible finM12 est annualisée sur les12 mois après validation, non l’exposition moyenne de la première année. Avant chaque mise en service, la cotation actuelle reste celle de référence ; seuls contrôles vérifiés et recotation ultérieure pourront la modifier.']
md('analysis/feuille_route_12_mois.md',rl)

resl=['# Registre résiduel cible et point de décision2 — Sprint5','',
 '**DP2 : NON, acceptabilité globale non démontrée.** Cibles de conception, après portefeuille PA mis en œuvre et testé ; aucune baisse effective de l’actuel. Horizon normalisé :12 mois après configuration vérifiée àfinM12, date à fixer selonT0. ConfianceC partout ; aucune acceptation signée.',
 '', '| Risque | Actuel V/I/S, décision | Cible V/I/S, décision | Haut cible | Lots retenus | Confiance | Acceptation |','|---|---|---|---|---|---|---|']
for e in residuals:
    r=byid[e['risk_id']];target=e['target'];resl.append('| '+e['risk_id']+' | '+scoretext(r['assessment']['current'])+' | '+scoretext(target)+' | '+target['results']['high']['decision_band']+' | '+(', '.join(target['selected_measure_ids']) or 'Aucun lot spécifique')+' | C | Non établie |')
resl += ['','Au central : troisCritiques R02/R04/R12, huitÉlevés, unModéré R01. I4 impose Élevé et I5Critique même avec faible V. Les dix bornes hautesCritiques et deuxÉlevées commandent encore le circuit. R01 centralModéré reste non acceptable ordinairement tant que sa borne hauteCritique et sa confianceC persistent.',
 '', '**Gravités conservées pour les six dimensions de tous les risques.** Aucune limite robuste de volume divulgué, de corruption ou de reprise métier totale n’est établie ; on ne transforme pas un contrôle préventif en réduction de conséquence d’un épisode réussi. Les baisses de V sont hypothèses spécifiques au chemin, pas gains mesurés ou pourcentages uniformes.',
 '', '## Justifications et preuves de chaque cible','']
for e in residuals:
    r=byid[e['risk_id']];t=e['target'];p=t['likelihood']['probability_working_range']
    resl += ['### '+e['risk_id']+' — '+e['title'],'',
      '**V cible :** '+str(t['likelihood']['levels']['central'])+' ; cas de travail bas/central/haut '+('/'.join(pct(p[k]) for k in ['low','central','high']))+'. '+t['likelihood']['rationale'],
      '**Impacts :** '+', '.join(DNAME[d]+'='+str(t['impact']['dimensions'][d]['central']) for d in DIMENSIONS)+'. Maximum '+str(t['results']['central']['impact'])+' ; aucune dimension abaissée.',
      '**Calcul et décision :** '+t['score_rationale'], '**Preuves :** '+t['verification_required'],
      '**Prérequis de réception :** '+(', '.join(t['required_test_ids']) or 'Pas de test de mesure financée propre àce risque')+' ; G00/G02/G03/GCIBLE.',
      '**Si échec :** '+t['failure_rule'],'']
resl += ['## R05 : pourquoi conserver V5 malgré M03','',
 'Le modèle de fréquence du Sprint4 donne une occurrence annuelle très élevée. Sous son seul modèle Gamma-Poisson et un amincissement constant hypothétique des succès, passer sous80 % requiert un taux de cas résiduels inférieur à [(0,2)^(-1/16)−1]/0,8, soit environ13 % du taux initial : plus de86 % de succès empêchés. Ce seuil n’est pas une efficacité démontrée de la double validation. Les essais de workflow ne prouvent pas une telle réduction annuelle tous canaux ; V5 reste donc inchangé. Aucune ALE résiduelle ni ROI n’est fabriqué.',
 '', '## Besoins supplémentaires et escalades','']+['- '+v for v in dp2['additional_needs']]
resl += ['']+['- '+v for v in dp2['escalation_requests']]
resl += ['','R01 n’aurait un circuitModéré DG<=180 jours/revue<=90 jours que si bornes réduites àModéré, qualitéA/B et licéité confirmées. Ce n’est pas le résultat du présent dossier. Les bandesÉlevées/Critiques ne deviennent pas des rétentions permanentes faute de budget ; l’autorité doit décider d’un financement supplémentaire, d’une limitation/évitement ou d’un maintien temporaire licite avec échéance. Les tests, incidents, retards, changements de flux ou devis déclenchent une recotation.']
md('analysis/registre_residuel_cible.md',resl)

ll=['# Obligations et traitements — Sprint5','',
 'Reprise du registre juridique vérifié au Sprint2, droit àl’arrêté30/11/2026, versions et réserves conservées. Aucune nouvelle recherche ni certification juridique. Une correspondance de mesure n’est pas preuve de conformité. Exclusion d’un lot ne dispense jamais d’une obligation applicable.',
 '', '| ID | Source officielle et disposition | Lots financés | Lots liés non financés | Action encore requise | Responsable |','|---|---|---|---|---|---|']
for j in obligations:ll.append('| '+j['id']+' | ['+j['exact_provision']+']('+j['official_url']+') | '+(', '.join(j['funded_measure_ids']) or 'Gouvernance/devis àinstruire')+' | '+(', '.join(j['unfunded_relevant_measures']) or '—')+' | '+j['remaining_required_action']+' | '+j['responsible_function']+' |')
ll += ['','JC01–JC04 restent conditionnelles : public/IIV/opérateur, classifications et dates opposables à établir avec conformité ; pas de RGPD automatique pour cloudEurope. P10 autorisation non retrouvée n’est pas une violation démontrée. Pas de délai universel72 h ni de pénalité inventée.',
 '', 'J12 est un audit cyber indépendant distinct de M12 audit de tiers ; son coût est U02 inconnu. J09 test annuel et reprise sûre, J10 communication ne disparaissent pas avec le report de M10. G02/G03 doivent définir et financer les actions manquantes ; ni la marge80 ni une signature de risque ne prouvent leur conformité.']
md('analysis/traitement_obligations.md',ll)

regl=['# Registre de risques Kawkab — état courant Sprint5','',
 'Réparations IR01–IR06, évaluation et cibles conditionnelles documentées. Les anciens registres sont archivés ; sourceP/I et critères v1 inchangés. Aucune mesure catalogue réellement mise en œuvre.','',
 '[Évaluation et DP1](evaluation_risques.md) · [Portefeuille](portefeuille_traitement.md) · [Budget](budget_traitement.md) · [Cibles et DP2](registre_residuel_cible.md) · [Finance exécutée Sprint4](quantification_financiere.md)','']
for r in rs:
    regl += ['## '+r['id']+' — '+r['title'],'', '**Processus :** '+r['business_process'],
      '**Actifs métier :** '+', '.join(r['business_asset_ids'])+' ; supports '+', '.join(r['supporting_asset_ids'])+' ; dépendances '+', '.join(r['provider_ids'])+'.',
      '**Propriétaire proposé :** '+r['business_risk_owner']['proposed_function']+'.',
      '**Menace/événement :** '+r['threat_source']+' ; '+r['threat_event']+'.', '**Condition :** '+r['enabling_condition'],
      '**Chemin :** '+' → '.join(r['attack_failure_path'])+'.', '**Conséquence :** '+r['business_consequence'],
      '**Preuves :** '+', '.join(r['evidence_ids'])+' ; incidents '+(', '.join(r['incident_ids']) or 'aucun direct')+' ; slides '+', '.join(map(str,r['source_slides']))+'.',
      '**Contrôles existants :** '+', '.join(r['control_ids'])+' ; catalogue futur distinct.',
      '**Droit :** '+', '.join(r['legal_obligation_ids'])+' ; détails et URL dans [traitement obligations](traitement_obligations.md).']
    for state,label in [('inherent','Inhérent'),('current','Actuel'),('target','Cible')]:
        a=r['target_residual'] if state=='target' else r['assessment'][state]
        regl += ['', '**'+label+' :** '+scoretext(a)+' ; confiance '+a['confidence']+'.', '**V :** '+a['likelihood']['rationale'],
          '**Probabilité annuelle de travail bas/central/haut :** '+' / '.join(pct(a['likelihood']['probability_working_range'][k]) for k in ['low','central','high'])+' ; hypothèses, pas intervalle statistique.',
          '| Dimension | Bas / central / haut | Justification |','|---|---|---|']
        for d,q in a['impact']['dimensions'].items():regl.append('| '+DNAME[d]+' | '+str(q['low'])+' / '+str(q['central'])+' / '+str(q['high'])+' | '+q['rationale']+' |')
        regl += [a['score_rationale']]
    regl += ['', '**Écart inhérent/actuel :** '+r['change_inherent_to_current']['rationale'],
      '**Cible conditionnelle :** '+r['target_residual']['verification_required'],
      '**Disposition et circuit :** '+r['evaluation_sprint5']['proposed_disposition']+' ; '+r['decision_route']['authority']+'. '+r['decision_route']['legal_gate'],'']
    if r['id'] in ['R02','R05']:
        fi=r['financial_risk'];regl += ['**Finance actuelle (Sprint4 inchangé) :** SLE '+str(round(fi['sle_kmad_per_event'],2))+' kMAD/événement, ARO '+str(round(fi['aro_events_per_year'],4))+'/an, ALE '+str(round(fi['ale_kmad_per_year'],2))+' kMAD/an. Pas de cible financière calculée.','']
md('analysis/registre_risques.md',regl)

matrices={};ml=['# Matrices de risques — actualisation Sprint5','', 'Points centraux ; même grille v1, planchersI4/I5 conservés. La cible est conditionnelle, la borne haute et la confiance restent visibles dans les registres.','']
colors={'Faible':'#d9ead3','Modéré':'#fff2cc','Élevé':'#f9cb9c','Critique':'#ea9999'}
for state,label in [('inherent','Inhérente'),('current','Actuelle'),('target','Cible conditionnelle')]:
    cells=[]
    for v in range(1,6):
        for i in range(1,6):
            a=assess(v,{d:i for d in DIMENSIONS})
            ids=[r['id'] for r in rs if (r['target_residual'] if state=='target' else r['assessment'][state])['likelihood']['levels']['central']==v and (r['target_residual'] if state=='target' else r['assessment'][state])['results']['central']['impact']==i]
            cells.append({'likelihood':v,'impact':i,'score':v*i,'raw_band':a['raw_band'],'decision_band':a['decision_band'],'risk_ids':ids})
    matrices[state]={'state':state,'cells':cells,'total_risks':12,'version':'sprint5'}
    ml += ['## '+label,'','| V ↓ / I → | 1 | 2 | 3 | 4 | 5 |','|---|---|---|---|---|---|']
    for v in range(5,0,-1):ml.append('| '+str(v)+' | '+' | '.join(', '.join(next(c for c in cells if c['likelihood']==v and c['impact']==i)['risk_ids']) or '—' for i in range(1,6))+' |')
    ml+=['']
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="840"><rect width="1100" height="840" fill="white"/>',
      f'<text x="75" y="42" font-family="Arial" font-size="26" font-weight="bold">Kawkab — matrice {label.lower()} · Sprint5</text>',
      '<text x="75" y="75" font-family="Arial" font-size="15">Indices ordinaux centraux ; critères v1. La cible reste non réalisée et non acceptée.</text>']
    for c in cells:
        x=100+(c['impact']-1)*190;y=110+(5-c['likelihood'])*112
        svg += [f'<rect x="{x}" y="{y}" width="188" height="110" fill="{colors[c["decision_band"]]}"/>',f'<text x="{x+10}" y="{y+24}" font-family="Arial" font-size="15">S{c["score"]} · {c["decision_band"]}</text>']
        for j in range(0,len(c['risk_ids']),3):svg.append(f'<text x="{x+10}" y="{y+57+j//3*24}" font-family="Arial" font-size="20" font-weight="bold">'+', '.join(c['risk_ids'][j:j+3])+'</text>')
    for v in range(1,6):svg.append(f'<text x="60" y="{170+(5-v)*112}" font-family="Arial" font-size="22">{v}</text>')
    for i in range(1,6):svg.append(f'<text x="{180+(i-1)*190}" y="704" font-family="Arial" font-size="22">{i}</text>')
    svg += ['<text x="75" y="758" font-family="Arial" font-size="17">V = probabilité annuelle ; I = maximum des six impacts ; S = V × I.</text>',
      '<text x="75" y="790" font-family="Arial" font-size="17">Couleur = décision : I4 ≥ Élevé, I5 = Critique ; haut et confiance à considérer.</text></svg>']
    (ROOT/f'results/matrice_{state}.svg').write_text('\n'.join(svg),encoding='utf-8')
save('results/risk_matrices.json',matrices);md('analysis/matrices_risques.md',ml)
save('results/sprint5/summary.json',{'current_counts':dict(Counter(r['assessment']['current']['results']['central']['decision_band'] for r in rs)),
 'target_counts':dict(Counter(r['target_residual']['results']['central']['decision_band'] for r in rs)),
 'selected_total_kmad':cost,'headroom_kmad':2200-cost,'current_accepted':[],'target_accepted':[],'DP1':'Conditionnel pour planifier, pas accepter','DP2':'Non, acceptabilité non démontrée'})
print('Sprint5 produit :7 lots,2 120 kMAD, marge80 ; actuel5 Critiques/7 Élevés ; cible3 Critiques/8 Élevés/1 Modéré, tousC.')
