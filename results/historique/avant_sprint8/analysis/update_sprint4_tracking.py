"""Ajoute la finance exécutée au registre, sans modifier les cotations ordinales Sprint3."""
import copy
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint4'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def save(p,o):write(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def f(x,n=0):return f'{x:,.{n}f}'.replace(',',' ').replace('.',',')
inputs=read('data/financial_model_inputs.json');results=read('results/finance/model_results.json');risks=results['risks']
overlay={}
for rid in ['R02','R05']:
    d=risks[rid];a=d['analytical'];s=d['simulated']
    overlay[rid]={'status':'Exécuté au Sprint4 ; estimation financière actuelle, confianceC',
      'state':'current','horizon':inputs['horizon'],'event_definition':inputs[rid]['event'],'event_unit':a['event_unit'],
      'unit':'kMAD ; ARO en événements/an','sle_kmad_per_event':a['sle_kmad_per_event'],
      'aro_events_per_year':a['aro_events_per_year'],'ale_kmad_per_year':a['ale_kmad_per_year'],
      'ale_mad_per_year':a['ale_mad_per_year'],'annual_probability_at_least_one':a['annual_probability_at_least_one'],
      'annual_distribution':{k:s[k] for k in ['mean','median','p90','p95','p99','zero_loss_probability']},
      'cases':d['cases'],'confidence':'C','trials':s['trials'],'seed':s['seed'],
      'results_file':'results/finance/'+rid+'_results.json','input_file':'data/financial_model_inputs.json',
      'report_file':'analysis/quantification_financiere.md','target_residual_ale':None,
      'portfolio_sum_allowed':False,'percentile_warning':s['percentile_warning'],
      'reconciliation_with_ordinal_assessment':{
         'previous_probability_central':.35 if rid=='R02' else .90,'model_probability':a['annual_probability_at_least_one'],
         'previous_likelihood_level':3 if rid=='R02' else 5,'model_implied_likelihood_level':3 if rid=='R02' else 5,
         'note':('Probabilité35 % conservée ; moyenne de durée47 h et support168 h via brancheR12 précisent le repère48 h du Sprint3.' if rid=='R02' else
          'Le modèle Gamma-Poisson donne environ99,9918 %, au-delà de la borne99 % du jugement AR05 initial. Modèle génératif sous stationnarité, pas preuve empirique nouvelle ; V5 inchangé. Cotations ordinales Sprint3 conservées, qualité financièreC distincte duB ordinal.')}}
overlay['R12']={'status':'Branche de gravité du modèle R02 ; aucune ALE indépendante',
 'parent_model_risk_id':'R02','conditional_degraded_probability_mean':.25,
 'conditional_note':'P(branche dégradée|épisodeR02), pas P annuelle deR12 tous déclencheurs confondus',
 'standalone_ale_kmad_per_year':None,'portfolio_sum_allowed':False,'confidence':'C'}
save('data/financial_risk_fields.json',{'version':'1.0-sprint4','modeled_risk_ids':['R02','R05'],'fields':overlay})
register=json.loads((H/'risk_register.json').read_text(encoding='utf-8-sig'))
register['scoring_warning_sprint3']=register['scoring_warning']
register['scoring_warning']='Cotations ordinales Sprint3 préliminaires conservées ; champs financiers Sprint4 séparés, aucune conversion V×I→argent, aucun résiduel cible évalué.'
register['financial_assessment_sprint4']={'date':'2026-12-18','risk_ids':['R02','R05'],
 'state':'Actuel sous hypothèses','confidence':'C','results':'results/finance/model_results.json','portfolio_total':None}
for r in register['risks']:
    if r['id'] in overlay:r['financial_risk']=overlay[r['id']]
save('data/risk_register.json',register)
assumptions=json.loads((H/'risk_assumptions.json').read_text(encoding='utf-8-sig'))
for item in assumptions['items']:
    if item['risk_id'] in ['R02','R05']:
        item['sprint4_financial_update']={'fields':'data/financial_risk_fields.json','financial_confidence':'C',
          'note':overlay[item['risk_id']]['reconciliation_with_ordinal_assessment']['note'],
          'financial_model_inputs':'data/financial_model_inputs.json','ordinal_ranges_retained_as_sprint3_judgments':True}
save('data/risk_assumptions.json',assumptions)
base=(H/'registre_risques.md').read_text(encoding='utf-8-sig')
base=base.replace('# Registre de risques Kawkab — Sprint 3','# Registre de risques Kawkab — cotations Sprint 3, finance Sprint 4',1)
note='\n**Actualisation Sprint4 :** modèles financiers actuels R02/R05 exécutés ; [résultats, hypothèses et sensibilités](quantification_financiere.md). Les fiches ordinales ci-dessous conservent leurs justifications Sprint3. La cible reste non évaluée.\n'
base=base.replace('\n\n','\n'+note+'\n',1)
base=base.replace('aucune SLE complète, ARO ou ALE calculée ici','les modèles SLE/ARO/ALE du Sprint4 sont désormais documentés dans la section financière finale')
base+='\n## Champs financiers exécutés au Sprint4\n\nValeurs annuelles en kMAD ;1 kMAD=1 000 MAD. Modèles actuels sous hypothèses, confianceC ; aucun score ordinal n’est transformé en montant.\n\n'
base+='| Risque | Unité événement | SLE | ARO/an | ALE analytique/an | Moyenne simulée/an | Médiane/an | P90/an | P95/an |\n|---|---|---:|---:|---:|---:|---:|---:|---:|\n'
for rid in ['R02','R05']:
    a=risks[rid]['analytical'];s=risks[rid]['simulated']
    base+='| '+rid+' | '+a['event_unit']+' | '+f(a['sle_kmad_per_event'],1)+' | '+f(a['aro_events_per_year'],3)+' | '+f(a['ale_kmad_per_year'],1)+' | '+' | '.join(f(s[k],1) for k in ['mean','median','p90','p95'])+' |\n'
base+='\nR12 est inclus comme branche de reprise dans R02, sans ALE indépendante. R05 : probabilité d’au moins un cas modélisée≈99,9918 %, supérieure au jugement initial90 %/haut99 % d’AR05, mais V5 inchangé. Le modèle est conditionnel à ses hypothèses ; leB ordinal ne certifie pas les paramètres financiersC. P95 est un percentile annuel modélisé, pas plafond ou intervalle de confiance. Aucun total de portefeuille ni effet de traitement calculé.\n'
write('analysis/registre_risques.md',base)
synthesis=(H/'synthese_appreciation.md').read_text(encoding='utf-8-sig')
synthesis=synthesis.replace('\n\n','\n\n**Actualisation Sprint4 :** les cotations ordinales de ce document sont conservées ; [la quantification R02/R05](quantification_financiere.md) est désormais exécutée, avec confiance financièreC et dépendances testées. Aucune cible ni acceptation.\n\n',1)
write('analysis/synthese_appreciation.md',synthesis)

h=(H/'registre_hypotheses.md').read_text(encoding='utf-8-sig')
h+='\n## Sprint4 — finance exécutée, hypothèses non validées\n\n'
h+='Les tableaux précédents sont historiques. H06 est maintenant modélisé, toujours non calibré empiriquement ; H08 reste ouvert, fraction supplémentaire F03=0 au central ; H12 retient12 mois relatifs pour I02 sans dates individuelles ; H28 est complété par les SLE/ARO/ALE. AR02 etAR05 reçoivent une actualisation financière explicite dans le JSON, sans effacer leurs jugements ordinaux Sprint3.\n\n'
h+='| ID | Choix / réserve | Source et justification | Statut / sensibilité |\n|---|---|---|---|\n'
for row in [
 ('H32','Deux modèles annuels actuels R02/R05','AF01–AF16 ; données canoniques financial_model_inputs.json','Exécutés, qualité financièreC ; aucune cible'),
 ('H33','Fréquence centrale cœur Gamma-Poisson, p35 %, ARO0,454835','AR02 reste un jugement, aucune fréquence centrale tirée de I01','C ; tester p10/70 %, dispersion1/16'),
 ('H34','Durée totale en mélange normal/dégradé, moyenne47 h','Branche R12 intégrée ;168 h n’est pas une garantie de reprise ni une borne réelle','C ; q et durées en sensibilité'),
 ('H35','F03 entièrement exclu du supplément central','F02 inclut IT et ventilation absente ; fractions50/100 % uniquement conditionnelles','Ouvert ; calculs analytiques distincts, pas double compte'),
 ('H36','Prior de comptage fraude subjectif et pertes individuelles synthétiques','14 cas/520 kMAD calibrent des moments, pas une fréquence future certaine ni une variance observée','C ; ARO12,8, moyenne perte42,38 ; aucun montant individuel inventé'),
 ('H37','Campagnes inconnues : géométrique moyenne3 en variante seulement','Comparaison à espérance de cas inchangée ; pas14 campagnes déduites de14 paiements','C ; P95 change, ALE inchangée'),
 ('H38','Dépendances annuelles et indépendances centrales explicites','q/coût ou gravité moyenne communs par année ; stress fréquence/reprise corrélé exécuté','C ; aucune somme de risques ou P95 portefeuille'),
 ('H39','Probabilité fraude financière≈99,9918 % vs AR05 initial90 %','Affinement par modèle génératif sous stationnarité ; hors ancienne plage haute99 %, divergence documentée','V5 inchangé ; C financier distinct duB ordinal'),
 ('H40','P95 modélisé et supports synthétiques','Pas pire cas, plafond, intervalle de confiance ni garantie empirique','Jeux bas/haut pas quantiles ; confirmer queues et sous-détection')]:h+='| '+' | '.join(row)+' |\n'
h+='\n### Fiches AF01–AF16\n\nChaque fiche complète contient valeur/plage, unité, source, rationale, confiance et sensibilité dans [hypotheses_financieres.md](hypotheses_financieres.md). Le JSON canonique reste la seule entrée des calculs.\n\n| ID | Paramètre | Confiance | Référence |\n|---|---|---|---|\n'
for a in inputs['assumptions']:h+='| '+a['id']+' | '+a['parameter']+' | '+a['confidence']+' | analysis/hypotheses_financieres.md ; data/financial_model_inputs.json |\n'
write('analysis/registre_hypotheses.md',h)
d=(H/'journal_decisions.md').read_text(encoding='utf-8-sig')
d+='\n## Décisions Sprint4 —18 décembre2026\n\n| ID | Décision | Motif et portée | Statut |\n|---|---|---|---|\n'
for row in [
 ('D36','Préserver Sprint3 puis exécuter finance seulement','Instantané dans historique/avant_sprint4 ; aucun traitement ou deck','Exécuté'),
 ('D37','Modéliser deux agrégats annuels avec paramètres incertains','200 000 années par risque, graines fixes, bibliothèque standard ;13 variantes50k','Exécuté'),
 ('D38','Calibrer ARO cœur distinct de sa probabilité annuelle','Gamma-Poisson donne p35 % et E[N]0,454835 ; ni V3 ni I01 convertis en fréquence','HypothèseC calculée'),
 ('D39','Régulariser les14 cas et conserver l’unité paiement','Prior faible analyste explicite, modèle gravité asymétrique ;520 ne devient pas SLE','HypothèseC calculée'),
 ('D40','Ne pas ajouter F03 au central sans preuve d’incrémentalité','F01 exclu, R12 inclus comme branche totale ; variantes F03 conditionnelles séparées','Exécuté'),
 ('D41','Tester regroupements et dépendance positive','Même espérance de cas pour campagnes ; fréquence/reprise couplées peuvent accroître la perte annuelle','Variantes exécutées, pas faits établis'),
 ('D42','Conserver cotations ordinales et ajouter champs financiers séparés','Probabilité fraude générative au-delà de AR05 initial, V5 inchangé ; confiance financièreC','Rapprochement explicite'),
 ('D43','Vérifier par rejeu du moteur et inspection de graphiques','Comparaison binaire des fichiers numériques, formules et percentiles ; revue visuelle séparée','Voir validation_sprint4 et chart_visual_review'),
 ('D44','Attendre le prochain sprint pour traitements et cible','Pas de ROI, budget sélectionné, réduction résiduelle ou présentation','En attente de consigne')]:d+='| '+' | '.join(row)+' |\n'
write('analysis/journal_decisions.md',d)

req=json.loads((H/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
updates={
 'EX16':('Deux modèles SLE/ARO/ALE actuels exécutés',['analysis/quantification_financiere.md','results/finance/model_results.json','models/financial_models.py'],'Valider les paramètresC avant usage décisionnel ; aucune cible financière.'),
 'EX17':('Deux simulations annuelles centrales et13 variantes exécutées',['models/financial_models.py','results/finance/R02_results.json','results/finance/R05_results.json','results/finance/sensitivity_tail.json'],'Ne pas présenter P95 comme plafond ; confirmer dépendances et queues.'),
 'EX18':('Frontières et exclusions appliquées aux calculs',['analysis/quantification_financiere.md','data/financial_model_inputs.json'],'Coûts partagés du futur portefeuille de traitement encore à dédupliquer.'),
 'EX19':('Classement ordinal conservé, finance et sensibilité séparées',['analysis/synthese_appreciation.md','analysis/quantification_financiere.md'],'Valider qualité avant décisions ; aucun total portefeuille.'),
 'EX31':('Validation Sprint4 avec rejeu et inspection tracés',['results/validation_sprint4.md','results/finance/chart_visual_review.json'],'Contrôles numériques ne certifient pas les hypothèses ou la conformité.'),
 'EX32':('Sprint4 exécuté dans son périmètre',['PROJECT_STATE.md'],'Attendre la prochaine consigne pour traitements, cible et présentation.'),
 'EX46':('Sélection Sprint3 appliquée : R02/R05 modélisés',['analysis/selection_quantification.md','analysis/quantification_financiere.md'],'Collecter les données manquantes documentées.')}
for r in req:
    if r['id'] in updates:
        status,proof,remaining=updates[r['id']];r.update(status=status,completion_evidence=proof,remaining_work=remaining,planned_artifact=' ; '.join(proof))
for ident,work,slides,proof in [
 ('EX48','Définir événement, horizon, SLE/ARO/ALE et unités pour deux risques',[11],['analysis/quantification_financiere.md','data/financial_risk_fields.json']),
 ('EX49','Sourcer les paramètres matériels bas/central/haut, confiance et sensibilité',[11,12],['data/financial_model_inputs.json','analysis/hypotheses_financieres.md']),
 ('EX50','Exécuter Monte-Carlo annuel avec distributions, paramètres, dépendances et graines',[12],['models/financial_models.py','results/finance/model_results.json']),
 ('EX51','Restituer distribution, dépassement, sensibilité, percentiles et comparaison ALE',[11,12],['analysis/quantification_financiere.md','results/finance/charts_manifest.json','results/finance/sensitivity_ale.json']),
 ('EX52','Conserver scripts, dépendances, résultats et preuve de reproduction',[11,12],['models/README.md','models/requirements-plots.txt','results/validation_sprint4.md'])]:
    req.append({'id':ident,'source_reference':'Sprint4 ; U ; E9/15','source_slides':[9,15],'required_work':work,
      'planned_artifact':' ; '.join(proof),'planned_response_slides':slides,'planned_appendix':'Modèles, hypothèses, résultats et détails des simulations en annexe',
      'acceptance_criterion':'Calculs exécutés, unités et frontières cohérentes, résultats reproductibles ; aucune prétention de certitude',
      'completion_evidence':proof,'status':'Produit au Sprint4, hypothèses financièresC non validées par Kawkab',
      'remaining_work':'Confirmer les données ; ne pas convertir des percentiles en limites garanties.'})
save('data/requirements_matrix.json',req)
rl=['# Matrice des exigences — après Sprint4','',
 '52 exigences suivies ; historique conservé. Finance actuelle exécutée, traitements/cibles/deck à venir. E=slide source ; U=master prompt.','',
 '| ID | Source | Travail | Artefact | Slides réponse | Preuve | Statut | Reste à faire |','|---|---|---|---|---|---|---|---|']
for r in req:rl.append('| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],', '.join(f'{s:02}' for s in r['planned_response_slides']) or 'Annexe/dossier',' ; '.join(r['completion_evidence']),r['status'],r['remaining_work']])+' |')
write('analysis/matrice_exigences_validation.md','\n'.join(rl)+'\n')

validation_path=ROOT/'results/validation_sprint4.json'
validation='Validation numérique et reproduction en cours ; lire results/validation_sprint4.* après exécution.'
if validation_path.exists():
    v=read('results/validation_sprint4.json');validation=f"**{v['checks_passed']}/{v['checks_total']} contrôles réussis**, y compris rejeu des huit fichiers numériques."
state=f'''# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté : **30 novembre 2026** ; horizon financier et ordinal : **01/12/2026–30/11/2027**, un an.

## Statut

**Sprint4 achevé : modèles financiers actuels R02/R05 exécutés, Monte-Carlo annuel pour les deux, sensibilités et graphiques produits.** {validation}

Les résultats sont des estimations sous hypothèses, confiance financière **C** pour les deux risques. Aucun traitement choisi, budget de portefeuille, ROI, acceptation, score ou ALE résiduel cible, ni présentation finale. Attendre la prochaine consigne pour ces étapes.

Sprints1/2/3 préservés :21 slides sources,15 constatsP,5 incidents/signauxI,12 mesures candidates total3 670 kMAD pour budget2 200 kMAD ; contexte, inventaire, droit et critères v1 ;12 scénarios et17 contrôles/activités, deux matrices et classement. Résultats historiques :36/36,38/38 puis68/68 contrôles. Copies dans `results/historique/avant_sprint1/` à `avant_sprint4/`. Les anciens validateurs vérifiaient leurs propres états et ne sont pas le contrôle courant.

## Résultats centraux

| Risque | Unité événement | SLE kMAD/événement | ARO/an | ALE kMAD/an | Moyenne simulée | Médiane annuelle | P90 annuel | P95 annuel |
|---|---|---:|---:|---:|---:|---:|---:|---:|
'''
for rid in ['R02','R05']:
    a=risks[rid]['analytical'];s=risks[rid]['simulated']
    state+='| '+rid+' | '+a['event_unit']+' | '+f(a['sle_kmad_per_event'],1)+' | '+f(a['aro_events_per_year'],3)+' | '+f(a['ale_kmad_per_year'],1)+' | '+' | '.join(f(s[k],1) for k in ['mean','median','p90','p95'])+' |\n'
state+='''
Toutes les distributions sont annuelles en kMAD ;1 kMAD=1 000 MAD. 200 000 années fictives par risque ; graines20261218 et20261219. Treize variantes de50 000 années, graine20261300. P95 est un percentile du modèle, pas plafond, pire cas ou intervalle de confiance. Aucun total de portefeuille n’est calculé.

## Livrables

| Fichier | Contenu |
|---|---|
| analysis/quantification_financiere.md | Synthèse, équations, unités, historique, jeux bas/central/haut, écarts analytiques/MC, sensibilité et conclusions |
| analysis/hypotheses_financieres.md ; data/financial_model_inputs.json | Seize fiches AF01–AF16, distributions, paramètres, sources, justifications, confiance et tests |
| models/financial_models.py | Moteur exécutable standard Python, analytique et Monte-Carlo annuel, variantes, échantillons et empreintes |
| models/plot_financial_results.py | Matplotlib : distribution, dépassement, sensibilité ALE et P95 ; PNG etSVG |
| models/README.md ; models/requirements-plots.txt | Reproduction, environnement, équations et dépendances graphiques figées |
| results/finance/model_results.json ; R02_results.json ; R05_results.json | Résultats numériques complets, ARO/SLE/ALE, percentiles, erreur numérique et scénarios |
| results/finance/annual_samples_R02.json.gz ; annual_samples_R05.json.gz | Échantillons annuels complets, nombres de cas/événements et heures de cœur |
| results/finance/sensitivity_ale.json ; sensitivity_tail.json | Dix facteurs d’espérance, treize variantes de queue, paramètres et graines |
| results/finance/response_allocation_sensitivity.json | F03 conditionnellement supplémentaire à0/50/100 %, sans ajout central |
| results/finance/chart_data.json ; charts/ ; charts_manifest.json | Données de CDF et quatre graphiques PNG/SVG, toute plage simulée incluse |
| results/finance/chart_visual_review.json | Inspection réelle des quatre PNG liée aux empreintes, non créée par rendu seul |
| data/financial_risk_fields.json ; data/risk_register.json | Champs financiers actuels ajoutés à R02/R05 ; R12 branche sans ALE autonome |
| analysis/registre_risques.md ; data/risk_assumptions.json | Rapprochement explicite finance/Sprint3, sans changer les cotations ordinales |
| analysis/registre_hypotheses.md ; journal_decisions.md | H32–H40, AF01–AF16, D36–D44 ajoutés, historique conservé |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md | 52 exigences, étapes réalisées et limites restantes |
| results/validation_sprint4.json/.md ; results/finance/reproduction/ | Contrôles, rejeu réel du moteur et comparaison des huit fichiers numériques |

## Décisions et limites importantes

1. **Événements cohérents.** R02=un chiffrement central et toute sa reprise ; R12 est une branche, pas une ALE à ajouter. R05=un paiement détourné ;14 cas et520 kMAD historiques ne deviennent ni14 campagnes ni une SLE520.
2. **Fréquence n’est pas probabilité.** R02 conserve p35 % d’AR02 avec Gamma-Poisson, donnant ARO0,454835. I01 reste une analogie chez un agent et ne calibre pas le cœur. R05 utilise un prior faible analyste puis14 cas/1 an : Gamma(16,taux1,25), moyenne12,8 cas/an ; fréquence future aléatoire, campagnes inconnues.
3. **Gravité future variable.** Cœur : coût horaire moyen120, mélange de durées totales de moyenne47 h ; reprise dégradée conditionnelle25 %, sans l’assimiler à la probabilité annuelleR12. Fraude : moyenne annuelle triangulaire25/37,142857/65, donc SLE42,38 et non moyenne historique imposée37,14 ; Beta individuelle15–80, dispersion non identifiable dans les seuls agrégats.
4. **Doubles comptes évités.** F01 canal exclu du cœur ; F03 entièrement exclu du supplément central sans ventilation des coûtsIT deF02. Variantes50/100 % seulement si coûts réellement supplémentaires. Pas F03 par paiement, pas seconde récupération sur pertes déjà nettes, pas pénalité ou exfiltration présumée.
5. **Sensibilité structurante.** Probabilité annuelle du cœur, reprise et coût effectif dominentR02 ; taux des cas et moyenne de gravité dominentR05. Campagnes : même ALE mais P95 supérieur. Dépendance positive fréquence/reprise : ALE et P95 supérieurs malgré moyennes marginales conservées. Indépendance centrale non présentée comme fait établi.
6. **Rapprochement Sprint3.** QuatreCritiques/huitÉlevés et seuils v1 restent inchangés. Modèle fraude : p au moins un cas≈99,9918 %, au-delà du jugement initial90 %/haut99 % AR05 ; divergence explicitée, V5 inchangé. Qualité financièreC distincte duB ordinal deR05. Pas de conversion du scoreV×I en argent ni de recotation opportuniste.
7. **Supports de calcul.** Durées et pertes individuelles bornées par hypothèses, fréquences annuelles non plafonnées. Ces supports et le maximum simulé ne sont pas plafonds réels. Pas de dates d’incidents simulées ni de profil horaire détaillé ; hypothèse d’épisodes non chevauchants et coût linéaire à valider, notamment pour longue panne.
8. **Confiance limitée.** Fréquence cœur non observée, prior fraude subjectif, une année agrégée sans dates ni montants individuels, rapports de reprise et ventilation financière absents. Aucune validation des propriétaires, preuve de stationnarité, assurance de conformité ou acceptation n’est revendiquée. Droit et branches conditionnelles du Sprint2 conservés, aucune nouvelle conclusion juridique.

## Vérification et reproduction

Commande courante : `python -X utf8 analysis/validate_sprint4.py`. Elle relance `models/financial_models.py` dans `results/finance/reproduction/`, compare les huit sorties numériques, puis contrôle source, unités, formules, distributions, moyens, quantiles, supports, champs du registre, critères inchangés et inspection tracée.

Le moteur requiert la bibliothèque standard Python seulement. Version et environnement exacts dans `results/finance/model_results.json`. Matplotlib/NumPy et dépendances graphiques sont isolés sous `.tools/sprint4_plot`, versions dans `models/requirements-plots.txt`. Le manuel `models/README.md` donne la séquence complète. Une régénération de PNG exige inspection si les empreintes changent ; aucun script ne crée automatiquement une attestation visuelle.

Source intacte : `sources/Kawkab_Assurances_Enonce_EMSI.pptx`, SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`. Les limites de revue nativePowerPoint et d’archives juridiques des sprints précédents sont inchangées ; voir états historiques et registres dédiés.

## Prochain sprint — attendre la consigne

**Sprint5 proposé : traitement et arbitrage**, à préciser selon la prochaine demande : choix justifié des mesures, coûts partagés, budget2 200 kMAD, dépendances, plan12 mois et reprise cyber. Aucun de ces travaux ne commence sur la seule base du Sprint4. Les cibles et acceptations resteront proposées et conditionnelles aux preuves et autorités compétentes.
'''
write('PROJECT_STATE.md',state)
rd=(H/'README.md').read_text(encoding='utf-8-sig')
intro='''
**État courant : Sprint4 achevé.** Modèles actuels R02/R05, SLE/ARO/ALE, deux simulations annuelles, graphiques et sensibilités exécutés. Lire [la synthèse financière](analysis/quantification_financiere.md), [les hypothèses](analysis/hypotheses_financieres.md), [la reproduction](models/README.md) et [PROJECT_STATE](PROJECT_STATE.md).

Le contrôle courant est `python -X utf8 analysis/validate_sprint4.py`, avec [résultats de validation](results/validation_sprint4.md) et rejeu des huit fichiers numériques. Les sections Sprint1–3 ci-dessous décrivent les étapes historiques ; leurs mentions « pas encore de modèle » ne sont plus le statut courant. Les cotations ordinales restent préliminaires, les paramètres financiers sont en confianceC ; aucun traitement ou résiduel cible.
'''
rd=rd.replace('\n\n','\n'+intro+'\n',1)
rd=rd.replace('Le contrôle courant est **`analysis/validate_sprint3.py`**','Le contrôle historique Sprint3 est **`analysis/validate_sprint3.py`**')
rd+='\n## Livraison Sprint4\n\nLes résultats complets sont sous `results/finance/`, les quatre PNG/SVG sous `results/finance/charts/`. Le moteur numérique ne requiert aucune bibliothèque externe ; seules les figures utilisent les dépendances locales figées. Les scripts de mise à jour se rejouent depuis l’instantané avant_sprint4, sans effacer les hypothèses ou décisions précédentes. Après reconstruction des sprints antérieurs, rejouer la séquence du manuel modèles pour restaurer le suivi financier courant. Attendre la consigne Sprint5 pour les traitements et cibles.\n'
write('README.md',rd)
print('Registre financier, rapprochements, 52 exigences, hypothèses/décisions et état Sprint4 actualisés.')
