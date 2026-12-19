"""Maintient l’historique et le suivi de l’évaluation/traitement Sprint5."""
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint5'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def save(p,o):write(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def pct(p):return (f'{100*p:.4f} %' if .9999<p<1 else f'{100*p:g} %').replace('.',',')
budget=read('data/treatment_budget.json');dp=read('data/assessment_decision_points.json');summary=read('results/sprint5/summary.json')
repairs=read('data/sprint5_repairs.json')['repairs'];targets=read('data/target_residual_assumptions.json')['assumptions']
req=json.loads((H/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
updates={
 'EX10':('12 chaînes conservées, actuel réparé et cible conditionnelle ajoutée',['data/risk_register.json','analysis/registre_risques.md'],'Valider hypothèses et preuves techniques ; aucune implementation prétendue.'),
 'EX13':('Trois états cotés ; cible estimée après portefeuille non exécuté',['data/target_residual_register.json','analysis/registre_residuel_cible.md'],'Vérifier les mesures, bornes et horizon cible avant acceptation ; pas résultat établi.'),
 'EX14':('V/I/S actuels et cibles séparés ; six impacts et écarts explicites',['analysis/registre_risques.md','data/target_residual_register.json'],'Pas de baisse d’impact sans preuve de limitation de conséquence.'),
 'EX15':('Toutes projections actuelles et cibles de confianceC après révision',['data/sprint5_repairs.json','data/target_residual_assumptions.json'],'Recueillir preuves et borner les hypothèses ; pas multiplication du score par confiance.'),
 'EX19':('Évaluation courante, trois matrices et DP1/DP2 produits',['analysis/evaluation_risques.md','analysis/matrices_risques.md','data/assessment_decision_points.json'],'Aucune acceptation ordinaire ; actualiser après faits nouveaux.'),
 'EX20':('Quatre modes comparés par risque, trois portefeuilles comparés',['analysis/portefeuille_traitement.md','data/treatment_portfolio.json'],'Exécuter seulement après décision autorisée ; alternatives non achetées.'),
 'EX21':('PA recommandé :2 120 kMAD, marge80 sans rabais',['analysis/budget_traitement.md','data/treatment_budget.json','results/validation_sprint5.md'],'Chiffrer U01–U05 avant engagement ; total de toutes obligations non certifié.'),
 'EX22':('Feuille12 mois, responsables, dépendances et fenêtres définis',['analysis/feuille_route_12_mois.md','data/treatment_roadmap.json'],'Fixer T0/capacité/fenêtres ; aucun arrêt en ouverture autorisé.'),
 'EX24':('Réductions cibles causales et critères de vérification définis',['data/target_residual_register.json','analysis/registre_residuel_cible.md'],'Efficacité non établie : vérifier puis recoter ; pas de baisse de l’actuel sur promesse.'),
 'EX25':('Dispositions et circuits temporaires proposés pour12 risques',['data/risk_evaluation.json','analysis/registre_residuel_cible.md'],'Dossiers signés avec vraie dateD à réaliser au sprint approprié ; aucune signature fictive.'),
 'EX31':('Vérification Sprint5 et revue visuelle tracées',['results/validation_sprint5.md','results/matrices_visual_review.json'],'Contrôles de cohérence distincts de validation organisationnelle.'),
 'EX32':('Sprint5 exécuté, suites en attente',['PROJECT_STATE.md'],'Attendre la prochaine consigne avant PRA détaillé, communication/KRI complets ou deck.')}
for r in req:
    if r['id'] in updates:
        status,proof,remaining=updates[r['id']];r.update(status=status,completion_evidence=proof,planned_artifact=' ; '.join(proof),remaining_work=remaining)
extra=[
 ('EX53','Évaluer acceptabilité, traitement, escalade et ordre de priorité',[13,14,19],['analysis/evaluation_risques.md','data/risk_evaluation.json']),
 ('EX54','Compléter DP1 et réparer les incohérences avant sélection',[14,22],['data/sprint5_repairs.json','data/assessment_decision_points.json']),
 ('EX55','Comparer réduction, évitement, partage et rétention par scénario',[15],['analysis/portefeuille_traitement.md','data/treatment_portfolio.json']),
 ('EX56','Choisir catalogue, coûts partagés uniques et alternative plausible',[16],['data/treatment_budget.json','analysis/budget_traitement.md']),
 ('EX57','Planifier12 mois avec propriétaires, jalons, coûts, dépendances et tests',[16],['data/treatment_roadmap.json','analysis/feuille_route_12_mois.md']),
 ('EX58','Estimer V/I/S/confiance cibles pourR01–R12 sans résultat présumé',[18],['data/target_residual_register.json','data/target_residual_assumptions.json']),
 ('EX59','Compléter DP2 et escalader obligations/risques non acceptables',[19,22],['analysis/registre_residuel_cible.md','analysis/traitement_obligations.md','data/assessment_decision_points.json'])]
for ident,work,slides,proof in extra:
    req.append({'id':ident,'source_reference':'Sprint5 ; U ; E10/16/17/18','source_slides':[10,16,17,18],'required_work':work,
      'planned_artifact':' ; '.join(proof),'planned_response_slides':slides,'planned_appendix':'Évaluation, budget, options, justifications et registres complets',
      'acceptance_criterion':'Produits traçables et chiffrés sans invention de coûts/efficacité ; cibles conditionnelles et obligations conservées',
      'completion_evidence':proof,'status':'Sprint5 produit, proposition non approuvée/non mise en œuvre',
      'remaining_work':'Valider pièces, moyens et décisions des autorités ; requalifier après tests.'})
save('data/requirements_matrix.json',req)
rl=['# Matrice des exigences — après Sprint5','',
 '59 exigences. Évaluation/traitement recommandés et cibles conditionnelles produits ; aucune acceptation, achat ou mise en œuvre. E=slide source ; U=master prompt.','',
 '| ID | Source | Travail | Artefact | Slides réponse | Preuve | Statut | Reste |','|---|---|---|---|---|---|---|---|']
for r in req:rl.append('| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],', '.join(f'{x:02}' for x in r['planned_response_slides']) or 'Annexe/dossier',' ; '.join(r['completion_evidence']),r['status'],r['remaining_work']])+' |')
write('analysis/matrice_exigences_validation.md','\n'.join(rl)+'\n')

h=(H/'registre_hypotheses.md').read_text(encoding='utf-8-sig')
h+='\n## Sprint5 — évaluation, arbitrage et cibles de conception\n\nLes sections précédentes sont historiques. H27/D32 (crédits de jugement sur mot de passe et fermeture locale) sont explicitement révisés par IR01/IR02 : crédits numériques retirés. IR03 aligne p fraude dans les états inhérent/actuel sur la calibration courante et élargit la plage, sans changer V5. Aucune observationP/I n’est réécrite.\n\n'
h+='| ID | Choix / incertitude | Fondement et limite | Validation requise |\n|---|---|---|---|\n'
for row in [
 ('H41','Retrait des deux crédits actuels insuffisamment étayés','R01 actuelV5/S15 ; R07V4/S16 ; existence des contrôles toujours reconnue','Effet annuel à prouver ; ne pas confondre absence de crédit et inefficacité certaine'),
 ('H42','Alignement p fraude≈99,9918 %, confianceV=C','ModèleGamma-Poisson stationnaire, pas probabilité mesurée ; bas60 %/haut99,9999 % non statistiques','Recalibrer cas/campagnes et régime ; niveauxV5 inhérent/actuel restent égaux'),
 ('H43','Sélection intégrale7 lots à2 120 kMAD, marge80','M02/M03/M04/M05/M07/M09/M12 ; CAPEX+OPEX année1 agrégés','Devis all-in, charge interne, fiscalité et récurrence à confirmer ; pas rabais fictif'),
 ('H44','Cibles TR01–TR12 annualisées après finM12 vérifiée','Même durée12 mois, T0 et date cible non fixés ; pas exposition moyenne pendant déploiement','Fixer dates, config et preuves avant décision ; état actuel demeure jusqu’à recotation'),
 ('H45','Baisses de V spécifiques, aucune baisse de six impacts','Mesures préventives sans plafond robuste de conséquence d’un épisode réussi ; confianceC','Tests T-Mxx et hypothèses métier ; sinon aucun crédit cible'),
 ('H46','M03 peut réduire taux de cas sans franchir seuilV5','Sous modèleS4, >86,7 % de succès empêchés environ seraient nécessaires pour p<80 %','Aucun tel effet annuel démontré ; conserverV5 cible, pas ALE résiduelle fabriquée'),
 ('H47','DAG de jalons faisable sous capacité confirmée','Parallélisme et périmètres catalogue proposés ; pas preuve des effectifs disponibles','G00 et fenêtres hors ouverture des deux réseaux ; pas exception inventée'),
 ('H48','Obligations et audit indépendant restent à financer si besoin','M12 audit tiers distinct deJ12 ; U01–U05 inconnus, pas coût zéro','G02 dates/devis ; si surcoût>80 sans budget existant prouvé, réarbitrer/escalader sans dispense'),
 ('H49','DP1 conditionnel, DP2 négatif','Aucun risque accepté ; troisCritiques/huitÉlevés/unModéré en ciblecentraleC, haut gouverne le circuit','Autorités réelles doivent décider ; plan12 mois ne vaut pas dérogation12 mois')]:h+='| '+' | '.join(row)+' |\n'
h+='\n### Hypothèses TR de cible\n\n| ID | Risque | Probabilités de travail bas/central/haut | Confiance | Vérification |\n|---|---|---|---|---|\n'
for a in targets:
    p=a['probability_working_range'];h+='| '+a['id']+' | '+a['risk_id']+' | '+' / '.join(pct(p[k]) for k in ['low','central','high'])+' | C | '+a['verification']+' |\n'
h+='\nValeurs de conception, pas efficacités mesurées. L’incertitude est explicite et ne réduit pas artificiellement la vraisemblance. Pour les impacts, les bornes des six dimensions restent celles du courant ; justification et tests complets dans le registre cible.\n'
write('analysis/registre_hypotheses.md',h)
d=(H/'journal_decisions.md').read_text(encoding='utf-8-sig')
d+='\n## Décisions Sprint5 —18 décembre2026\n\n| ID | Décision | Motif / effet | Statut |\n|---|---|---|---|\n'
for row in [
 ('D45','Préserver Sprint4 et ses résultats financiers','Instantané avant_sprint5 et empreintes ; aucun recalcul financier inutile','Exécuté'),
 ('D46','Retirer crédits de V sur mot de passe/fermeture locale','IR01/IR02 ; D32 remplacée ; pas efficacité annuelle quantifiée sur ces seules preuves','Réparation appliquée'),
 ('D47','Aligner occurrence fraude et distinguer horizons de cible','IR03/IR04 ; V5 demeure, qualitéC ; cible annualisée après finM12 non début du plan','Réparation appliquée'),
 ('D48','DP1 autorise la planification conditionnelle seulement','Preuves, capacités, devis et licéité restent des verrous d’engagement/acceptation','Proposition'),
 ('D49','Recommander PA à2 120 kMAD, marge80','Prévention des chemins observés et obligations ; trois portefeuilles comparés sans objectif somme de scores','Sélection proposée, aucun achat'),
 ('D50','Conserver coûts inconnus comme inconnus','Audit indépendantJ12 distinct deM12, récurrence/capacités à qualifier avant engagement','ConditionG00/G02'),
 ('D51','Ne pas créditer baisse I ni baisse V5 fraude','Pas plafond robuste de conséquence ni taux annuel prouvé malgré double validation','Cible conservatrice'),
 ('D52','Lier les baisses cibles aux tests et jalons','TR et T-Mxx ; si test échoue revenir au courant, aucun B automatique','Hypothèses conditionnelles'),
 ('D53','DP2 négatif, aucune acceptation ordinaire','PlanchersI4/I5, bornes hautes et confianceC ; obligations jamais dispensées par budget','Escalades proposées'),
 ('D54','Séparer jalons12 mois et durées d’autorisation','Critique<=30 jours/revue7 ; Élevé<=90/revue30 sous délégation ; pas dérogation annuelle tacite','Cadre v1 conservé'),
 ('D55','Arrêter avant PRA détaillé et production finale','Prochain sprint à confirmer ; communication/KRI et dossiers de décision restent à développer','En attente de consigne')]:d+='| '+' | '.join(row)+' |\n'
write('analysis/journal_decisions.md',d)

q=ROOT/'analysis/quantification_financiere.md';arch=H/q.name
if not arch.exists():shutil.copy2(q,arch)
finance=arch.read_text(encoding='utf-8-sig')
finance=finance.replace('\n\n','\n\n**Actualisation Sprint5 :** chiffres financiers et graines inchangés. Les cotations ordinales actuelles R01/R07 et l’hypothèse d’occurrence R05 sont révisées dans [l’évaluation courante](evaluation_risques.md). Les mentions de cotations conservées ci-dessous décrivent l’état historique Sprint4. Aucune ALE résiduelle ou ROI réalisé.\n\n',1)
write('analysis/quantification_financiere.md',finance)
s=(H/'synthese_appreciation.md').read_text(encoding='utf-8-sig')
s=s.replace('\n\n','\n\n**État courant Sprint5 :** ce document conserve la synthèse historique Sprint3/4 ; lire [l’évaluation réparée et DP1](evaluation_risques.md) et [la cible et DP2](registre_residuel_cible.md). L’actuel est désormais5 Critiques/7 Élevés, confianceC ; les anciennes deux baisses de V ont été retirées.\n\n',1)
write('analysis/synthese_appreciation.md',s)

vpath=ROOT/'results/validation_sprint5.json'
val='Vérification finale en cours ; lire results/validation_sprint5.* après exécution.'
if vpath.exists():
    v=read('results/validation_sprint5.json');val=f"**{v['checks_passed']}/{v['checks_total']} contrôles réussis**, dont budget relu directement dans la slide10 duPPTX et DAG des jalons."
state=f'''# État du projet Kawkab Assurances

Mise à jour : **18 décembre2026**, Africa/Casablanca. Arrêté : **30 novembre2026**. Horizon actuel : **01/12/2026–30/11/2027**.

## Statut courant

**Sprint5 achevé : évaluation, DP1, comparaison des quatre modes, portefeuille et budget, feuille de route12 mois, douze cibles conditionnelles et DP2 produits.** {val}

**Portefeuille PA recommandé : M02/M03/M04/M05/M07/M09/M12, total2 120 kMAD (2 120 000 MAD), marge80 kMAD sur2 200.** Prix catalogue entiers, lots partagés comptés une fois. Aucun contrôle acheté/déployé, aucune acceptation signée. La capacité interne, les devis all-in, obligations à échéance et engagements récurrents doivent être résolus avant engagement. Montants inconnus U01–U05 restent inconnus, pas coûts zéro.

Les Sprints1–4 sont préservés dans l’historique ; résultat des contrôles successifs36/36,38/38,68/68 puis70/70. Sources21 slides,15P/5I,12 mesures3 670 kMAD ; registre juridique, inventaire et critères v1 inchangés. Les deux modèles financiers, graines et échantillons restent identiques aux sorties validées du Sprint4 (ALE actuelle R02≈2 565 kMAD/an, R05≈542). Pas d’ALE résiduelle, ROI ni total de portefeuille fabriqué.

## Réparations et décisions

1. **IR01/IR02 : crédits numériques retirés.** Mot de passe seul et fermeture d’un espace GED sont réels mais ne quantifient pas une réduction annuelle. R01 actuel passeV4/S12→V5/S15 ; R07V3/S12→V4/S16. Contrôles existants conservés, aucun gain mesuré revendiqué. Actuel : **5 Critiques/7 Élevés**, tous de confiance globaleC.
2. **IR03 : occurrence fraude alignée.** p central du modèle≈99,9918 %, bas60 % et haut99,9999 % de travail non statistiques ; V5 demeure. Même projection de travail pour inhérent/actuel faute de gain de contrôle mesuré ; confianceV=C distincte des14 cas établis. Aucune baisse sur promesse.
3. **IR04/IR05/IR06.** Cible annualisée sur12 mois après configuration vérifiée finM12, date liée àT0 non fixé ; pas exposition moyenne de l’année de déploiement. Réputation5 exige dommage structurel avec durée. M12 audit tiers ne couvre pas automatiquement J12 audit cyber indépendant.
4. **DP1 : conditionnel.** Assez pour recommander et concevoir les lots fondés sur les conditions observées ; pas assez pour accepter, certifier conformité/fréquences, promettreRTO ou engager sans moyens/obligations financés. Dix demandesE01–E10, hypothèses fragiles et suite d’analyse documentées.
5. **PA retenu pour recommandation.** Identités, fraudeRIB, correctifs cœur, API non retestée, expositionGED, copies immuables et tiers/CNDP. AlternativePB à2 020 remplaceCSPM par exercice ; PC à2 140 privilégieEDR/SOC et exercice au détriment correctifs/CSPM. Aucun objectif nombre de contrôles ou somme de scores.
6. **Exclusions/différés.** M01=380, M06=600, M08=200, M10=150, M11=220 non financés ;1 550 kMAD restants au catalogue. AjouterM10 dépasse70 kMAD ; une marge80 n’en paie pas150. Détection, images, DDoS, crise complète et postes agents restent exposés.
7. **Cibles non établies.** Sept baisses de V proposées sous tests, aucune baisse d’impact des six dimensions ; R05V5 conservé malgréM03 car occurrence annuelle peut rester élevée. **3 Critiques/8 Élevés/1 Modéré** au central, confianceC ; dix bornes hautesCritiques, deuxÉlevées. Aucun B automatique après installation ni crédit d’une mesure différée.
8. **DP2 : NON.** Acceptabilité globale non démontrée. R02/R04/R12 restentCritiques au central ; I4 imposeÉlevé. R01 centralModéré ne suffit pas : borne hauteCritique/confianceC. Besoins supplémentaires, financement, évitement limité ou maintien temporaire licite à arbitrer par autorités.
9. **Droit maintenu.** TousJ01–J12 mappés, JC01–JC04 conditionnels ; rien n’est dispensé faute de catalogue. R08 : licéité à établir, absence de pièce pas infraction démontrée. J09/J10 restent à couvrir malgréM10 différé. J12 dates et devis si échéance viaG02, coût U02 inconnu ; si besoins année1>80 sans budget existant prouvé, réarbitrage obligatoire.
10. **Temps et autorité.** Les consultants proposent. BornesCritiques : Conseil, exposition licite exceptionnelle<=30 jours/revue<=7, saisine proposée24 h ; bornesÉlevées : DG sous délégation,<=90 jours/revue<=30. Une vraie dateD et délégation restent à obtenir ; plan12 mois n’autorise pas douze mois de risque tacite.

## Livrables Sprint5

| Fichier | Contenu |
|---|---|
| analysis/evaluation_risques.md ; data/risk_evaluation.json | Douze dispositions, ordre, traitement/escalade, aucune acceptation ordinaire |
| data/sprint5_repairs.json | Six réparations, historique et justifications |
| data/assessment_decision_points.json | DP1 conditionnel et DP2 négatif, preuves manquantes, suites et demandes d’escalade |
| analysis/portefeuille_traitement.md ; data/treatment_portfolio.json | Quatre modes par scénario,12 mesures, effets, dépendances, preuves et trois portefeuilles |
| analysis/budget_traitement.md ; data/treatment_budget.json |2 120 kMAD uniques, marge80, coût source et besoins non chiffrés |
| analysis/feuille_route_12_mois.md ; data/treatment_roadmap.json | Sept lots, responsabilités, jalons/DAG, fenêtres, critères de réception, revues et portes non chiffrées |
| analysis/registre_residuel_cible.md ; data/target_residual_register.json | Douze V/I/S et six impacts, bornes, mécanismes, tests et refus d’acceptation anticipée |
| data/target_residual_assumptions.json | TR01–TR12, valeurs de travail non mesurées, confianceC |
| analysis/traitement_obligations.md ; data/treatment_legal_traceability.json | Chaque obligation retenue avec source précise et action restante, exclusions sans dispense |
| data/risk_register.json ; analysis/registre_risques.md | Registre courant réparé et cibles, finance actuelle conservée |
| data/existing_controls.json ; analysis/registre_controles_existants.md |17 contrôles existants, crédits C03/C05 retirés, présence non niée |
| results/risk_matrices.json ; analysis/matrices_risques.md | Trois matrices5×5, état corrigé et cible conditionnelle |
| results/matrice_inherent/current/target.svg et .png | Matrices régénérées ; PNG réellement inspectés, preuve distincte dans matrices_visual_review.json |
| analysis/registre_hypotheses.md ; journal_decisions.md | H41–H49, TR01–TR12, D45–D55 après historique |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md |59 exigences, état et preuves mis à jour |
| results/sprint5/preserved_inputs.json ; results/validation_sprint5.* | Empreintes, vérification et limites |

## Feuille de route et limites de coût

M1 :G00 devis/capacité/T0/fenêtres, G02 audit/échéances, M12 instruction des flux etM04 exposition/CVE. M2–M4 : pilotes et mise en service progressive double validation/API, MFA et garde-fous cloud ; M5 PAM ; M6 posture/patchs/copie immuable ; M8 restauration isolée ; M9 challenge ; M12 recotation. Les obligations exigibles et escalades ne sont jamais reportées automatiquement à ces jalons.

Les dépendances sont par jalon, sans cycle ; le parallélisme exige disponibilité humaine àG00. Toute intervention qui risque d’interrompre doit utiliser une fenêtre validée **hors ouverture des agences ET du centre d’appels**, horaires non fournis. Pas d’exception créée par la signature de risque.

Les prix catalogue incluent CAPEX+OPEX année1 agrégés ; aucune ventilation inventée. Charge interne, éventuel audit indépendant et régularisations au-delà du lotM12, renouvellements/volumes et clauses après année1 restent à chiffrer. M09 teste copie/restauration et intégrité, sans acheter une redondance mobile ou prétendre exécuterM10. Aucun PRA cyber détaillé ou exercice réel n’est produit ici.

## Vérification et reproduction

Contrôle courant : `python -X utf8 analysis/validate_sprint5.py`. Il relit la slide10 du PPTX, associe les prix aux libellés par position, recalcule les coûts de chaque portefeuille, contrôle les identifiants uniques, le DAG, les trois états, preuves et cibles, routes d’acceptation et obligations. Les fichiers financiers préservés sont vérifiés par empreintes, sans relancer une simulation inchangée.

Reconstruction depuis l’état archivé : `build_sprint5.py`, `render_sprint5_matrices.ps1`, inspection si PNG modifiés, `update_sprint5_tracking.py`, `validate_sprint5.py`. Le script ne crée pas une attestation visuelle. Les anciens validateurs sont historiques et ne couvrent pas les réparations/cibles du Sprint5. README donne les commandes.

Original intact : SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`. Les réserves des versions juridiques, de la lecture de formesOOXML et des rapports non joints restent valides ; aucune nouvelle recherche juridique ni validation de propriétaire n’est revendiquée.

## Prochain sprint — attendre la consigne

**Sprint6 proposé : PRA cyber détaillé, décisions d’acceptation proposées, communication/consultation et KRI selon votre prochaine consigne.** Le budget, les cibles et les portes de preuve ci-dessus en seront les contraintes. Aucune production de présentation finale ni exécution des mesures sur la seule base du Sprint5.
'''
write('PROJECT_STATE.md',state)
rd=(H/'README.md').read_text(encoding='utf-8-sig')
rd=rd.replace('**État courant : Sprint4 achevé.**','**État historique : Sprint4 achevé.**')
intro='''
**État courant : Sprint5 achevé.** [Évaluation et DP1](analysis/evaluation_risques.md), [portefeuille](analysis/portefeuille_traitement.md), [budget](analysis/budget_traitement.md), [feuille12 mois](analysis/feuille_route_12_mois.md), [cibles et DP2](analysis/registre_residuel_cible.md).

PA recommandé : **2 120 kMAD, marge80**, sept lots catalogue entiers. Aucun achat/déploiement, aucune acceptation. Actuel réparé :5 Critiques/7 Élevés ; cible conditionnelle :3 Critiques/8 Élevés/1 Modéré, tousC. DP1 permet la planification conditionnelle ; DP2 ne démontre pas l’acceptabilité globale. Lire PROJECT_STATE pour les risques, dépenses inconnues et portes d’engagement.

**Contrôle courant : `python -X utf8 analysis/validate_sprint5.py`.** Les sections Sprint1–4 ci-dessous sont historiques ; leurs mentions de modèles/cibles absents ou d’anciens comptes de niveaux ne sont pas le statut courant. Le JSON catalogue conserve l’état initial de la source ; la recommandation actuelle est dans `data/treatment_portfolio.json`.
'''
rd=rd.replace('\n\n','\n'+intro+'\n',1)
rd=rd.replace('Le contrôle courant est `python -X utf8 analysis/validate_sprint4.py`','Le contrôle historique Sprint4 est `python -X utf8 analysis/validate_sprint4.py`')
rd+='''
## Reproduction Sprint5

Depuis `kawkab-cyber-risk/` :

```powershell
python -X utf8 analysis/build_sprint5.py
& ([scriptblock]::Create((Get-Content -LiteralPath 'analysis/render_sprint5_matrices.ps1' -Raw -Encoding UTF8)))
python -X utf8 analysis/update_sprint5_tracking.py
python -X utf8 analysis/validate_sprint5.py
```

Les scripts utilisent Python standard et System.Drawing sur Windows pour les PNG. Les JSON/Markdown/SVG n’exigent pas de paquet tiers. Après modification d’un PNG, le revoir et actualiser sa preuve d’inspection avec empreinte ; la génération seule ne certifie jamais une revue.

Le calcul financier validé Sprint4 reste inchangé ; pas de simulation résiduelle ou de ROI garanti. Le suivi repart de l’instantané `results/historique/avant_sprint5/` pour préserver les états antérieurs sans effacer les décisions. Après reconstruction d’un ancien sprint, réappliquer Sprint5 pour restaurer l’état courant.

Résultat de contrôle dans [validation Sprint5](results/validation_sprint5.md). Les étapes techniques et juridiques futures restent proposées, non exécutées ; attendre la prochaine consigne.
'''
write('README.md',rd)
print('Suivi Sprint5 :59 exigences ; H41–H49/TR01–TR12 ; D45–D55 ; état et index actualisés.')
