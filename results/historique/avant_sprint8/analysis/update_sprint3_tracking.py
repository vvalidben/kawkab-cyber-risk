"""Continuité Sprint3 à partir de la copie figée du suivi Sprint2."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HISTORY=ROOT/'results/historique/avant_sprint3'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def save(p,d):write(p,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
req=json.loads((HISTORY/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
updates={
 'EX05':('Démarche unique appliquée aux douze scénarios',['analysis/registre_risques.md'],'Poursuivre quantification et traitement dans la même démarche.'),
 'EX10':('12 scénarios complets et distincts proposés',['analysis/registre_risques.md','data/risk_register.json'],'Valider hypothèses, droits et propriétaires avec la compagnie.'),
 'EX11':('15 P et5 I reliés, rôles et limites explicites',['analysis/tracabilite_risques.md','data/risk_traceability.json'],'Enrichir après réception de preuves techniques ; aucune assimilation alerte/incident.'),
 'EX13':('Inhérent et actuel cotés ; cible non évaluée',['data/risk_register.json','analysis/registre_risques.md'],'Coter la cible seulement après choix de traitement autorisé, avec conditions/tests.'),
 'EX14':('V, six impacts et S justifiés par état inhérent/actuel',['analysis/registre_risques.md'],'Confirmer les cas de travail ; traiter séparément les futurs scores cibles.'),
 'EX15':('Confiance V/I et bornes visibles ; porte de qualité explicite',['analysis/synthese_appreciation.md','data/risk_assumptions.json'],'Onze C à confirmer ; aucune acceptation ordinaire en C.'),
 'EX16':('Deux risques sélectionnés seulement : R02/R05',['analysis/selection_quantification.md','data/financial_risk_selection.json'],'Construire SLE/ARO/ALE au prochain sprint demandé ; aucun modèle ici.'),
 'EX18':('Unités et règles de chevauchement posées',['analysis/tracabilite_risques.md','data/risk_traceability.json'],'Appliquer les déduplications aux futurs calculs et au budget.'),
 'EX19':('Matrices, classement actuel et décision de qualité préliminaire produits',['analysis/matrices_risques.md','analysis/synthese_appreciation.md','results/risk_matrices.json'],'Valider hypothèses avec propriétaires ; intégrer ensuite les résultats financiers distincts.'),
 'EX31':('Vérifications Sprint3 consignées sans prétendre validation métier',['results/validation_sprint3.md','results/matrices_visual_review.json'],'Conserver les limites des contrôles documentaires/calculatoires.'),
 'EX32':('Sprint3 exécuté dans son périmètre',['PROJECT_STATE.md'],'Attendre la consigne du Sprint4 avant quantification ou traitement.')}
for item in req:
    if item['id'] in updates:
        status,proof,remaining=updates[item['id']]
        item.update(status=status,completion_evidence=proof,remaining_work=remaining)
        item['planned_artifact']=' ; '.join(proof)
extra=[
 ('EX42','Décrire chaînes cause/événement/conséquence, actifs, propriétaire et hypothèses',[3,4,14],[8],['data/risk_register.json','analysis/registre_risques.md'],'R01–R12, champs complets et frontières distinctes'),
 ('EX43','Qualifier couverture, opération, efficacité et limites des contrôles existants',[5,6,7],[7,10],['data/existing_controls.json','analysis/registre_controles_existants.md'],'Aucune mesure catalogue créditée comme mise en œuvre'),
 ('EX44','Coter les deux états, justifier séparément V/I/S et tout écart',[15],[9,10],['data/risk_register.json','data/risk_assumptions.json'],'Critères v1 figés ; bornes et confiance ; aucune cible'),
 ('EX45','Produire deux matrices, classement ordinal et priorités droit/dépendances',[16],[13,14],['results/risk_matrices.json','analysis/synthese_appreciation.md'],'12 placements uniques par état ; ordres de départage explicites'),
 ('EX46','Sélectionner deux risques majeurs pour quantification future',[9,15],[11],['data/financial_risk_selection.json','analysis/selection_quantification.md'],'Matérialité, données, limites et rejet des alternatives justifiés'),
 ('EX47','Livrer registres lisibles et machine, puis maintenir état et registres',[],[8,9,10,14],['analysis/registre_risques.md','data/risk_register.json','PROJECT_STATE.md'],'Preuves et limites traçables ; aucun modèle ou deck prématuré')]
for ident,work,source,slides,proof,criterion in extra:
    req.append({'id':ident,'source_reference':'Sprint3 ; U'+(' ; E'+', E'.join(map(str,source)) if source else ''),'source_slides':source,
      'required_work':work,'planned_artifact':' ; '.join(proof),'planned_response_slides':slides,
      'planned_appendix':'Registres complets, hypothèses, justifications et contrôles en annexes',
      'acceptance_criterion':criterion,'completion_evidence':proof,'status':'Sprint3 produit ; appréciation proposée, non approuvée',
      'remaining_work':'Confirmer les hypothèses et preuves listées ; ne pas confondre production et validation métier.'})
save('data/requirements_matrix.json',req)
lines=['# Matrice des exigences, sorties et validation','',
 'État après Sprint3, 18 décembre 2026. E = slide source ; U = master prompt. EX01–EX41 conservées et mises à jour ; EX42–EX47 détaillent le Sprint3. La cotation actuelle ne vaut pas acceptation et la cible reste à produire.','',
 '| ID | Source | Travail requis | Artefact prévu | Réponse prévue | Critère | Preuve disponible | Statut | Reste à faire |',
 '|---|---|---|---|---|---|---|---|---|']
for r in req:
    lines.append('| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],', '.join(f'{x:02}' for x in r['planned_response_slides']) or 'Dossier / annexe',r['acceptance_criterion'],' ; '.join(r['completion_evidence']),r['status'],r['remaining_work']])+' |')
write('analysis/matrice_exigences_validation.md','\n'.join(lines)+'\n')

risk=read('data/risk_register.json')['risks']
h=(HISTORY/'registre_hypotheses.md').read_text(encoding='utf-8-sig')
h+='\n## Sprint3 — hypothèses de cotation, non faits établis\n\n'
h+='| ID | Hypothèse / convention | Justification et limite | Action / statut |\n|---|---|---|---|\n'
for row in [
 ('H26','Probabilités et gravités AR01–AR12 en cas bas/central/haut','Jugements explicites non calibrés ; les incidents motivent les scénarios, pas les pourcentages','Ouvert ; validation propriétaires et preuves. Si impossible à borner, rendre la cotation indéterminée'),
 ('H27','Deux crédits numériques de jugement seulement : R01 etR07','Mot de passe exigé et espace connu fermé ; taille des réductions non mesurée ; bornes hautes conservent la classeV inhérente centrale','Ouvert ; retirer/revoir les crédits sans preuve suffisante ; aucune efficacité générale affirmée'),
 ('H28','Repères financiers par épisode pour la seule dimension de gravité','F02×durée ou proxy F03 ; montants supplémentaires spéculatifs marqués hypothèses ; pas SLE complète/ARO/ALE','Ouvert ; coûts nets et chevauchements à préciser avant Sprint4'),
 ('H29','R12 est branche de reprise compromise d’un événement parent','V annuelle de l’événement conjoint, pas P(échec seul sachant reprise) ; pas indépendance présumée','Fixé comme règle anti-double-compte ; paramètres à confirmer'),
 ('H30','Aucun manquement impératif confirmé sur la seule absence de pièces','Obligations Sprint2 maintenues ; flux étrangerR08 juridiquement non résolu','Obtenir preuves, pays, contrats et voie CNDP ; un écart confirmé imposera régularisation'),
 ('H31','Départage ordinal : bande, S, vérification juridique, dépendances, ID','Critères de départage annoncés ; ne modifient ni S ni les seuils v1','Proposé, sans poids financier ni approbation entreprise')]:
    h+='| '+' | '.join(row)+' |\n'
h+='\nLes fiches AR suivantes relient les hypothèses numériques à leur propriétaire et aux données manquantes. Le détail de chaque dimension et des deux états figure dans `data/risk_assumptions.json` et `data/risk_register.json`. Aucun nombre prospectif ci-dessous n’est une fréquence observée.\n\n'
h+='| ID | Risque | P annuel actuel bas / central / haut | Vérification déterminante | Propriétaire proposé |\n|---|---|---|---|---|\n'
for r in risk:
    p=r['assessment']['current']['likelihood']['probability_working_range']
    h+='| '+r['assumption_ids'][0]+' | '+r['id']+' | '+' / '.join(f'{p[k]:.0%}' for k in ['low','central','high'])+' | '+' ; '.join(r['validation_required'])+' | '+r['business_risk_owner']['proposed_function']+' |\n'
write('analysis/registre_hypotheses.md',h)
d=(HISTORY/'journal_decisions.md').read_text(encoding='utf-8-sig')
d+='\n## Décisions de travail Sprint3 — 18 décembre 2026\n\n| ID | Décision | Motif / conséquence | Statut |\n|---|---|---|---|\n'
for row in [
 ('D28','Préserver le suivi Sprint2 avant modification','Copies dans results/historique/avant_sprint3 ; critères et preuves primaires conservés','Exécuté'),
 ('D29','Retenir12 chaînes métier R01–R12, pas une liste de faiblesses','Détection transverse ; image frauduleuse distincte de RIB et API distincte de compte portail','Produit'),
 ('D30','Conserver séparément contrôles existants et catalogue candidat','17 contrôles/activités décrits, avec efficacité démontrée limitée et incertitudes','Produit'),
 ('D31','Appliquer les seuils v1 sans les adapter aux résultats','V/I séparés, six dimensions, max et planchers ; confiance séparée ; bornes pour circuit','Exécuté'),
 ('D32','Limiter les baisses centrales à deux crédits de jugement révisables','R01 V5→V4, R07 V4→V3 ; aucun I réduit ni efficacité mesurée revendiquée','Proposé, confianceC'),
 ('D33','Distinguer appréciation de travail et décision d’acceptation','Onze confiancesC ; preuves et hypothèses à valider ; aucun consultant ne signe une acceptation','Porte de qualité proposée'),
 ('D34','ChoisirR02/R05 pour future quantification','Cœur matériel et données unitaires de fraude ; R12 intégré comme branche deR02','Sélection seule, modèles non exécutés'),
 ('D35','Arrêter le Sprint3 avant modèles, traitements et deck','Respect de la consigne de sprint ; cibles non cotées','En attente de la consigne suivante')]:
    d+='| '+' | '.join(row)+' |\n'
write('analysis/journal_decisions.md',d)

immutable=['sources/Kawkab_Assurances_Enonce_EMSI.pptx','sources/instructions_utilisateur.txt','data/source_extraction.json',
 'data/audit_evidence.json','data/incidents.json','data/financial_inputs.json','data/financial_ledger.json','data/candidate_measures.json',
 'data/service_asset_inventory.json','data/scoring_framework.json','data/acceptance_framework.json','data/legal_register.json','analysis/risk_criteria.py']
mp=ROOT/'results/sprint3_input_manifest.json'
if not mp.exists():
    save('results/sprint3_input_manifest.json',{'date':'2026-12-18','purpose':'Empreintes des entrées conservées pour reproductibilité Sprint3 ; ne constitue pas une validation externe.',
       'files':[{'path':f,'sha256':hashlib.sha256((ROOT/f).read_bytes()).hexdigest()} for f in immutable]})

report=ROOT/'results/validation_sprint3.json'
validation=(f"**{read('results/validation_sprint3.json')['checks_passed']}/{read('results/validation_sprint3.json')['checks_total']} contrôles réussis.**" if report.exists() else '**Vérification finale en cours ; lire results/validation_sprint3.* après exécution.**')
state='''# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté des faits/droit : **30 novembre 2026**. Horizon : **01/12/2026–30/11/2027**.

## Statut courant

**Sprint3 achevé : 12 scénarios R01–R12, inhérent et actuel cotés, registres lisibles et machine, contrôles, matrices et sélection financière produits.** VALIDATION_PLACEHOLDER

Il s’agit d’une appréciation préliminaire proposée par les consultants : probabilités et gravités futures sous hypothèses explicites, non d’une validation par Kawkab. Aucune acceptation signée, aucun résiduel cible coté, aucun modèle SLE/ARO/ALE ou Monte-Carlo exécuté, aucun traitement sélectionné/budgété et aucune présentation finale produite.

Les Sprints1/2 sont préservés : 21 slides,15 constatsP,5 incidents/signauxI,12 mesures candidates (3 670 kMAD), budget2 200 kMAD ; six services, actifs/dépendances, douze obligations et quatre branches conditionnelles, critères et acceptation v1. Les contrôles historiques étaient36/36 puis38/38. Les copies antérieures se trouvent dans `results/historique/avant_sprint1/`, `avant_sprint2/` et `avant_sprint3/`. Les anciens validateurs gardent leurs hypothèses de sprint et ne sont pas le contrôle courant.

## Livrables Sprint3

| Fichier | Contenu |
|---|---|
| analysis/registre_risques.md | Douze fiches complètes, chaînes causales, actifs, propriétaires proposés, preuves, V/I/S distincts et écarts |
| data/risk_register.json | Source structurée des12 scénarios et24 états ; bornes, six impacts, confiance, circuit, cible vide |
| analysis/registre_controles_existants.md ; data/existing_controls.json | 17 contrôles/activités, portée, preuve d’opération, efficacité démontrée, limites et crédit |
| analysis/tracabilite_risques.md ; data/risk_traceability.json | Toutes les15 P et5 I reliées ; couverture des thèmes et règles anti-double-compte |
| analysis/matrices_risques.md ; results/risk_matrices.json | Deux matrices centrales5×5 aux mêmes critères |
| results/matrice_inherent.svg/.png ; matrice_current.svg/.png | Versions visuelles des matrices, modifiables enSVG |
| results/matrices_visual_review.json | Empreintes des deux PNG réellement inspectés ; la génération seule ne vaut pas inspection |
| analysis/synthese_appreciation.md | Classement ordinal, priorités droit/dépendances, porte de qualité et collecte à demander |
| analysis/selection_quantification.md ; data/financial_risk_selection.json | SélectionR02/R05, motifs, données/manques et alternatives ; pas les modèles |
| data/risk_assumptions.json ; analysis/registre_hypotheses.md | AR01–AR12 etH26–H31, cas de travail non validés |
| analysis/journal_decisions.md | D28–D35 ajoutées sans effacer les décisions antérieures |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md | 47 exigences, états partiels conservés pour finance/cible/traitement/deck |
| results/validation_sprint3.json/.md | Vérification documentaire et calculatoire, sans certification de probabilités ni conformité |
| results/sprint3_input_manifest.json | Empreintes des entrées immuables utilisées |

## Résultats et décisions importantes

1. **Critères figés avant cotation.** Échelles1–5, six dimensions et maximum, indiceV×I ; bandes brutes1–4/5–9/10–15/16–25. I4 impose au moinsÉlevé ; I5Critique. Confiance sans multiplicateur ; borne haute pour le circuit. Paramètres comparés à la copie Sprint2, sans modification opportuniste.
2. **Actuel central : quatre Critiques, huit Élevés.** CritiquesR06/R12/R02/R04 ; ordre par bande, score, urgence de vérification juridique, dépendance, ID. Ce classement ordinal n’est ni une ALE ni un ordre monétaire. Dix bornes hautes sontCritiques ; R05/R10 restentÉlevées.
3. **Contrôles reconnus avec leurs limites.** EDR partiel, MFA VPN, SOC24/7, correction d’espace GED, tests et réplication décrits. Deux crédits de jugement révisables seulement : mot de passeR01V5→V4 ; espace corrigéR07V4→V3. Aucun effet mesuré ou gouvernance générale cloud affirmé ; I inchangé. Tous les autres écarts nuls sont justifiés par absence de preuve d’effet sur la chaîne.
4. **Qualité : onzeC, unB (R05).** Les plages prospectives AR ne sont pas des intervalles statistiques ; aucuneA. Valider avec propriétaires avant usage décisionnel. EnC, pas d’acceptation ordinaire. Si une hypothèse déterminante ne peut être validée ou bornée, rendre le score concerné indéterminé et suspendre la décision.
5. **Frontières.** DétectionP09 transverse, pas une perte autonome ; R12 branche de reprise deR02/R04/R11, pas exposition financière additionnable. R05RIB distinct deR10 faux sinistre ; un paiement ne peut donner deux pertes. Dédupliquer personnes/frais et ne pas additionner canal30/h et cœur120/h pour les mêmes opérations.
6. **Finance future : R02 etR05.** Cœur matériel + coûts disponibles ;14 paiements confirmés + plage de pertes unitaires. I01 n’est pas incident central ; I02520 kMAD est total de14cas, pas SLE ; I0345 kMAD reste l’observé pour3h. Pas de fréquence fraude issue des1 900 signalements.
7. **Droit maintenu.** Obligation applicable impérative confirmée non satisfaite = régularisation, jamais acceptation par score. R08 flux étranger juridiquement non résolu ; absence de pièceP10 n’est pas violation démontrée. JC01–JC04 restent conditionnelles ; pas de RGPD automatique pour cloudEU, pas de règle72h ou amende inventée. Sources officielles précises du Sprint2 conservées, aucune nouvelle recherche ou certification juridique prétendue au Sprint3.
8. **Autorités proposées seulement.** Propriétaire métier/DSI/RSSI séparés, DG/Conseil sous délégation selon cadre v1 et borne haute ; consultants proposent. Pas de signatures ni consultation effectivement réalisées.

## Sources et limites maintenues

PowerPoint conservé : `sources/Kawkab_Assurances_Enonce_EMSI.pptx`, SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`.

Les schémas04/12 ont été inspectés au Sprint1 dans des vues de formesOOXML ; aucun rendu natifPowerPoint certifié. Les six pages de l’instructionACAPS avaient été affichées au Sprint2, avec empreintes. SixPDF juridiques archivés ; trois téléchargementsDGSSI avaient échoué à la validationTLS, textes néanmoins lus via web officiel. Les limites de consolidation/version/dates opposables du registre juridique restent valables.

Les rapports techniques détaillés, logs et contrats ne sont pas joints. À obtenir : CVE/exposition, droits éditeur, retestAPI, personnes distinctes et données santé, pays/flux et voieCNDP, preuves d’immutabilité et restauration propre isolée, performance des sondages photo, dates/montants des14 paiements, tolérancesGED/mobile et modes dégradés. Aucun nom de fournisseur, titulaire de fonction, horaire d’ouverture ou mode dégradé efficace n’est inventé. Les besoinsP14 et C/I/D1–3 ne sont pas des contrôles.

## Vérification et reproduction

Contrôle courant : `python -X utf8 analysis/validate_sprint3.py`. Lire `results/validation_sprint3.md` pour le détail et les limites. Les formules, frontières, transcriptions, liens, placements et seuils sont vérifiés ; pas la vérité empirique des probabilités ni une décision juridique indépendante. Les matrices PNG sont inspectées séparément et leur revue est liée aux empreintes ; une régénération modifiée invalide cette revue.

Séquence Sprint3 depuis l’état Sprint2 préservé : `build_existing_controls.py`, `build_risk_register.py`, `render_risk_matrices.ps1` (facultatif pour recalculs mais nécessaire aux PNG), inspection si images changées, `update_sprint3_tracking.py`, `validate_sprint3.py`. Le README contient les commandes. Ne pas rejouer un ancien validateur comme s’il couvrait le suivi courant augmenté.

## Prochain sprint — attendre la consigne

**Sprint4 proposé : quantification financière deR02/R05**, SLE/ARO/ALE reproductibles puis simulation selon la demande suivante. Clarifier les unités, hypothèses et dépendances avant calcul ; brancherR12 dans la gravité deR02 et éviter les pertes partagées. Ne pas commencer modèles, traitements, cibles ou présentation sur la seule base du Sprint3.
'''
write('PROJECT_STATE.md',state.replace('VALIDATION_PLACEHOLDER',validation))

rd=(HISTORY/'README.md').read_text(encoding='utf-8-sig')
rd=rd.replace('Les Sprints 1 et 2 couvrent la fondation puis le contexte, l’inventaire, le droit et les critères proposés avant cotation.','Les Sprints 1 et 2 couvrent la fondation puis le contexte, l’inventaire, le droit et les critères. Le Sprint3 ajoute les douze scénarios et leur appréciation inhérente/actuelle préliminaire, sans cible ni modèle financier.')
rd=rd.replace('`avant_sprint2/`.','`avant_sprint2/` et `avant_sprint3/`.')
rd=rd.replace('Le contrôle courant est **`validate_sprint2.py`**, résultat **`results/validation_sprint2.*`**.','Le contrôle historique Sprint2 est **`validate_sprint2.py`**, résultat **`results/validation_sprint2.*`**. Après ajout des scénarios, utiliser le validateur Sprint3 ci-dessous ; celui du Sprint2 vérifiait expressément leur absence.')
rd+='''
## Livrables et vérification Sprint3

Lire [le registre lisible](analysis/registre_risques.md), [le JSON complet](data/risk_register.json), [les contrôles existants](analysis/registre_controles_existants.md), [la traçabilité P/I](analysis/tracabilite_risques.md), [la synthèse et la porte de qualité](analysis/synthese_appreciation.md), [les deux matrices](analysis/matrices_risques.md) et [la sélection R02/R05](analysis/selection_quantification.md). Les visuels sont dans `results/matrice_inherent.svg/.png` et `results/matrice_current.svg/.png`.

**Douze scénarios, quatre risques actuels Critiques au point central, huit Élevés.** Onze confiancesC et unB ; cas de travail AR explicites. Les seuils v1 sont conservés. Aucun résiduel cible, calcul annuel de perte, simulation, portefeuille de traitement ou présentation finale à ce stade.

Depuis la fondation Sprint2, reconstruction Sprint3 :

```powershell
python -X utf8 analysis/build_existing_controls.py
python -X utf8 analysis/build_risk_register.py
& ([scriptblock]::Create((Get-Content -LiteralPath 'analysis/render_risk_matrices.ps1' -Raw -Encoding UTF8)))
python -X utf8 analysis/update_sprint3_tracking.py
python -X utf8 analysis/validate_sprint3.py
```

Le rendu Windows utilise System.Drawing. Les JSON, Markdown etSVG sont produits sans bibliothèque externe. Les PNG livrés ont été réellement inspectés ; toute image modifiée doit être revue, avec nouvelle empreinte dans `results/matrices_visual_review.json`. Le rendu ne crée jamais cette attestation automatiquement. Le script de suivi préserve les versions antérieures et lit le résultat de validation quand il existe.

Le contrôle courant est **`analysis/validate_sprint3.py`**, résultat [validation Sprint3](results/validation_sprint3.md). La vérification porte sur le dossier et les calculs, sans certifier les hypothèses prospectives ni une conformité juridique. Attendre la consigne du Sprint4 pour les modèles R02/R05.
'''
write('README.md',rd)
print('Suivi Sprint3 actualisé : 47 exigences, H26–H31, AR01–AR12, D28–D35 et état courant.')
