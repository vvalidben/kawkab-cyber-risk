"""Acceptations proposées, communication, KRI et revues ; aucun message ni accord réel."""
import copy
import json
from datetime import date
from pathlib import Path
from french_text import french_text
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint6'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,o):(ROOT/p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def md(p,lines):(ROOT/p).write_text(french_text('\n'.join(lines)+'\n'),encoding='utf-8')
register=json.loads((H/'risk_register.json').read_text(encoding='utf-8-sig'));risks=register['risks'];byid={r['id']:r for r in risks}
objectives=read('data/recovery_service_objectives.json');pra=read('data/cyber_recovery_plan.json');legal=read('data/notification_legal_register.json')
special={
 'R01':'Preuve MFA et fin du partage, couverture des sessions et bornes ; postes agents et télémétrie M11/M01 non financés.',
 'R02':'Portes duPRA-R02, environnement/identité/copies propres et preuve de retour métier ; RTO6 h/RPO15 min de déclaration non démontrés, I5 subsiste.',
 'R03':'Accès éditeur nominatifs/temporels, PAM et tests d’abus, droits d’écriture réels et contrôle des changements.',
 'R04':'Qualification puis preuves des8 correctifs cœur et gestion des41 retards ; sécuriser les images de reprise, pas correction déclarative seule.',
 'R05':'Double validation et vérification bénéficiaire sur tous canaux/montants ; rattacher les3 voies inconnues deI02, calibrer taux futur sans confondre14 cas et campagnes.',
 'R06':'Retest d’autorisation objet pour les3 banques et tous rôles ; preuve de refus des lectures croisées avant clôture.',
 'R07':'Tous espaces GED et exceptions, blocage public effectif, personnes distinctes et sensibilité ; consultation deI04 non établie.',
 'R08':'Conformité établit pays, flux, destinataires, voie légale et contrats ; décision de la pratique suspendue si licéité non établie, sans infraction déduite deP10 seul.',
 'R09':'ProtectionDDoS M08 non financée, tolérances de canal et mode alternatif non prouvés ;3 h/45 kMAD restent l’historique, pas capacité future.',
 'R10':'M06 non retenu, fraudes images effectivement payées àqualifier ;1 900 déclarations suspectes ne valent pas1 900 fraudes ni pertes.',
 'R11':'Rapport hébergeurGED complet et test mobile, dépendancesDNS/identités ; aucun délai de12 h transposé du cœur au cloud.',
 'R12':'Identité séparée, copies immuables et clés récupérables, test de suppression sûr, restauration propre et dépendances ; pas simple réplication30 min.'}
records=[]
for r in risks:
    rid=r['id'];cur=r['assessment']['current'];t=r['target_residual'];upper=t['results']['high']['decision_band'];critical=upper=='Critique'
    decider='Conseil ; procédure de décision urgente et suppléance àformaliser' if critical else 'DG/directoire sous délégation écrite duConseil ; àdéfaut saisir leConseil'
    rec={'id':'ACC-'+rid,'risk_id':rid,'title':r['title'],'business_owner_proposed':r['business_risk_owner']['proposed_function'],
      'authorized_decision_maker_proposed':decider,'committee_role':'Comité des risques examine/recommande ; aucun pouvoir de signature présumé.',
      'current_exposure':{'likelihood':cur['likelihood']['levels']['central'],'impact':cur['results']['central']['impact'],'score':cur['results']['central']['score'],
       'central_band':cur['results']['central']['decision_band'],'upper_band':cur['results']['high']['decision_band'],'confidence':cur['confidence']},
      'target_residual_exposure':{'likelihood':t['likelihood']['levels']['central'],'impact':t['results']['central']['impact'],'score':t['results']['central']['score'],
       'central_band':t['results']['central']['decision_band'],'upper_band':upper,'confidence':'C','horizon':t['horizon'],'status':t['status']},
      'proposed_decision':('Suspendre la décision de la pratique juridiquement non établie ; refuser toute acceptation ordinaire et demander instruction immédiate.' if rid=='R08' else
        'Pas d’acceptation ordinaire. Soumettre seulement, si nécessaire et licite, une demande d’exposition exceptionnelle/temporaire àl’autorité compétente.'),
      'justification':'Borne haute '+upper+' et confianceC ; ni score central plus bas, budget ni achat prévu ne rend l’exposition acceptée. '+special[rid],
      'conditions':['Propriétaire/titulaire et délégation réellement identifiés','Avis risques/RSSI/conformité, licéité et absence de manquement impératif non régularisé',
        'Périmètre, bornes, hypothèses et capacité d’exploitation justifiés','Plan et moyens financés, alternatives/compensations et limites connues',
        'Preuves des mesures et tests avant crédit de cible ; sinon conserver l’actuel',special[rid]],
      'linked_measures':t['selected_measure_ids'],'effectiveness_test_ids':t['required_test_ids'],'legal_obligation_ids':r['legal_obligation_ids'],
      'maximum_temporary_days':30 if critical else 90,'first_review_max_calendar_days_after_D':7 if critical else 30,
      'proposed_dossier_review_date':'2026-12-23','dossier_date_note':'Revue du dossier proposée, non programmée ; ne vaut ni signature ni permission d’attendre. Escalades et notifications obligatoires restent immédiates selon leur règle.',
      'review_date_rule':'D+7 jours maximum' if critical else 'D+30 jours maximum',
      'expiry_rule':'Plus proche de D+plafond, échéance de traitement, autorisation/preuve ou événement imposant revue ; jamais renouvellement tacite.',
      'escalation':('Alerte DG/RSSI immédiate et saisineConseil sous24 h selon cadre proposé, suivi au moins quotidien ; pas déclaration externe automatique à24 h.' if critical else
        'DG sous2 jours ouvrés, comité/Conseil informé sous10 jours ouvrés ; réexamen si aggravation, aucun maintien permanent.'),
      'review_triggers':['Incident ou nouveau fait','Échec/détérioration de contrôle','SeuilKRI dépassé ou mesure indisponible','Changement système/prestataire/flux/texte','Expiration ou jalon manqué'],
      'status':'PROPOSITION_NON_APPROUVEE','accepted':False,'signatory':None,'delegation_reference':None,'actual_decision_date':None,
      'actual_expiry_date':None,'actual_next_review_date':None,'effective_acceptance':False}
    records.append(rec)
save('data/proposed_acceptance_records.json',{'date':'2026-12-18','authority_policy':'data/acceptance_framework.json v1 inchangée',
 'records':records,'approved_count':0,'target_intention_is_not_current_operation_acceptance':True,
 'R01_note':'Central cibleModéré, mais borne hauteCritique etC : pas circuitModéré180 jours applicable maintenant.'})
al=['# Fiches d’acceptation proposées — Sprint6','',
 '**Douze propositions, zéro décision autorisée.** D=la vraie signature future ; les dates d’expiration/revue ne sont pas remplies artificiellement. La revue des dossiers du23/12/2026 est proposée, sans réunion créée ; elle ne reporte jamais une escalade ou une obligation légale.',
 '', 'La cible ne vaut pas acceptation d’exploitation actuelle. Le circuit suit la borne haute et la qualité des preuves. R01 centralModéré reste au circuitCritique ; aucun consultant, fournisseur ou comité sans délégation ne signe àla place des autorités.',
 '', '| Réf. | Propriétaire proposé | Décideur proposé | Cible V/I/S, bande | Haut | Proposition | Première revue / plafond si vraiD |','|---|---|---|---|---|---|---|']
for a in records:
    t=a['target_residual_exposure'];al.append('| '+a['id']+' | '+a['business_owner_proposed']+' | '+a['authorized_decision_maker_proposed']+' | '+f"{t['likelihood']}/{t['impact']}/{t['score']}, {t['central_band']}"+' | '+t['upper_band']+' | '+a['proposed_decision']+' | '+a['review_date_rule']+' ; '+str(a['maximum_temporary_days'])+' jours maximum |')
for a in records:
    al += ['','## '+a['id']+' — '+a['title'],'', '**Justification :** '+a['justification'],
      '**Lots/tests :** '+(', '.join(a['linked_measures']) or 'Aucun lot spécifique financé')+' ; '+(', '.join(a['effectiveness_test_ids']) or 'preuves complémentaires requises')+'.',
      '**Obligations :** '+', '.join(a['legal_obligation_ids'])+'.','**Conditions :**']+['- '+c for c in a['conditions']]
    al += ['','**Revue :** dossier proposée23/12/2026 ; après signature '+a['review_date_rule']+'. '+a['expiry_rule'],
      '**Escalade :** '+a['escalation'],'**Signature/délégation/dateD/expiration/revue effective : non renseignées. Statut PROPOSITION_NON_APPROUVEE.**']
al += ['','Si le risque ou une pratique est illicite, aucune dérogation ne peut le rendre licite. Si une borne n’est pas défendable, la décision reste suspendue au lieu de fabriquer un niveau acceptable. Une dérogationCritique<=30 jours n’autorise pas douze mois d’exploitation par le seul calendrier du programme.']
md('analysis/acceptations_proposees.md',al)

contacts={'status':'Annuaire àconstituer, aucun contact compagnie inventé',
 'cards':[{'role':r['role'],'function':r['function'],'named_person':None,'alternate':None,'out_of_band_phone':None,'secure_channel':None,
  'mandate_reference':None,'verified_at':None,'collection_owner':'DG/DSI/conformité ou propriétaire de contrat selon rôle'} for r in pra['roles']],
 'authority_channel_reference':'https://www.dgssi.gov.ma/fr/declaration-dincidents/','reference_note':'Page actuelle consultée, vérifier au moment d’utiliser ; pas preuve de coordonnées historiques ou de champ applicable.'}
save('data/crisis_contacts_template.json',contacts)

communications=[
 {'id':'COM01','audience':'RSSI, DSI, SOC, directeur de crise/suppléant','type':'Escalade interne','trigger':'Signal sérieux de compromission ou service critique menacé',
  'timing':'Cible interne15 min pour alerte, cellule sous30 min ; pas performance actuellement démontrée','legal_rule_ids':[],
  'sender':'SOC/RSSI','validator':'Préautorisation d’alerte interne àformaliser, pas attente du comité','channel':'Canal de crise indépendant du domaine àconstituer',
  'content':'Faits/heure/périmètre, impact connu, niveau de confiance, décision d’isolement demandée ; inconnues explicites.'},
 {'id':'COM02','audience':'DG, Sinistres, Distribution, Finance, conformité et communication','type':'Pilotage interne','trigger':'Activation et chaque changement d’impact/objectif',
  'timing':'Point de situation cible sous1 h puis au plus toutes les2 h tant que crise active, et àchaque fait majeur ; objectifs internes',
  'legal_rule_ids':[],'sender':'Directeur de crise','validator':'DG/suppléant habilité','channel':'Réunion/canal sûr et journal versionné hors SI compromis',
  'content':'Services ouverts/fermés, temps consommé versusRTO/MTD, pertes de données, décisions, ressources et prochaine mise àjour.'},
 {'id':'COM03','audience':'Conseil et comité des risques','type':'Escalade de risque interne','trigger':'BorneCritique, maintien temporaire ou financement manquant',
  'timing':'SaisineConseil sous24 h proposée par cadre ; pas délai légal de déclaration de cyberincident',
  'legal_rule_ids':[],'sender':'DG/Risques','validator':'Conseil décide dans son mandat, comité recommande','channel':'Circuit d’urgence sécurisé àformaliser',
  'content':'Exposition actuelle/cible, bornesC, alternatives et coûts connus/inconnus, besoin de décision licite et expiration.'},
 {'id':'COM04','audience':'Éditeur, cloudGED/mobile, SOC, DNS, banques exécutantes et API, centre d’appels','type':'Coordination prestataires/partenaires',
  'trigger':'Service/données/identités tiers affectés ou dépendance de reprise',
  'timing':'Prise de contact cible sous30 min de besoin identifié ; réponse fournisseur selon vrai contrat, SLA manquant àobtenir',
  'legal_rule_ids':['NL03','NL04','NL05','NL08'],'sender':'DSI et propriétaire de contrat','validator':'RSSI/conformité pour données partagées',
  'channel':'Contact authentifié hors domaine et canal chiffré selon contrat','content':'Périmètre, preuve de confiance, clés/accès, point de reprise, contraintes, relevés et décisions ; pas copie massive de données de santé.'},
 {'id':'COM05','audience':'Agents, courtiers et personnel du centre d’appels','type':'Consignes externes opérationnelles','trigger':'Canal/accès perturbé ou compromission àprévenir',
  'timing':'Information utile dès consigne approuvée ; cible interne premier message sous1 h d’impact confirmé, mise àjour au fait majeur',
  'legal_rule_ids':['NL01'],'sender':'Distribution/communication','validator':'DG/RSSI/conformité','channel':'Canal de diffusion authentifié àvérifier, pas portail compromis par défaut',
  'content':'Fonctions indisponibles, actions autorisées/interdites, prévention hameçonnage, point de contact validé ; aucun mode de paiement alternatif improvisé.'},
 {'id':'COM06','audience':'Assurés concernés et représentants du service clients','type':'Information externe adaptée','trigger':'Impact de service ou risque pour les personnes nécessitant information',
  'timing':'Selon faits, urgence et règlesNL01/NL06 ; cible interne premier statut de service sous2 h après qualification, sans attendre le rapport final et sans retarder devoir applicable',
  'legal_rule_ids':['NL01','NL06'],'sender':'Communication et métiers','validator':'DG/conformité, suppléance àprévoir','channel':'Support sûr/accessibilité et groupe de destinataires qualifié, pas annonce àtous1,1 million par défaut',
  'content':'Faits établis et incertitudes, impact, consignes de protection et contact authentifié ; consultation/vol de données non affirmés sans preuve.'},
 {'id':'COM07','audience':'ACAPS et autres autorités compétentes selon faits','type':'Qualification/communication sectorielle externe',
  'trigger':'Incident cyber et information appropriée requise dans le cadre sectoriel',
  'timing':'Communication appropriée/opportune selonNL01 ; aucune échéance chiffrée uniforme identifiée dans art.17',
  'legal_rule_ids':['NL01'],'sender':'Conformité/DG ou délégataire habilité','validator':'Mandat de notification avec suppléance, pas visa tardif bloquant une obligation',
  'channel':'Canal officiel vérifié et accusé de réception','content':'Chronologie, services touchés, mesures, faits connus/inconnus, prochaine mise àjour et interlocuteur.'},
 {'id':'COM08','audience':'DGSSI/autorité nationale','type':'Déclaration légale conditionnelle externe','trigger':'NL02/NL04/NL05 si champ et événement pertinents établis',
  'timing':'Selon texte : dès connaissance ou sans délai ; une cible interne ne crée pas une période de grâce',
  'legal_rule_ids':['NL02','NL04','NL05'],'sender':'RSSI/conformité selon mandat préétabli','validator':'Conformité qualifie le champ en amont, signal initial complété ensuite',
  'channel':'Canal officielDGSSI authentifié, référenceSN04 àrevérifier','content':'Éléments initiaux disponibles, impact, périmètre, mesures et compléments ; pas attendre forensic final ni réunionConseil.'},
 {'id':'COM09','audience':'CNDP/personnes selon obligation ou demande applicable','type':'Qualification externe protection des données',
  'trigger':'Base spécifique, demande/condition opposable, ou changement des informations d’un traitement déclaré',
  'timing':'NL06 : pas délai général72 h identifié ; NL07 art.15 sans délai pour changements concernés ; vérifier autres obligations',
  'legal_rule_ids':['NL06','NL07'],'sender':'Conformité/responsable du traitement','validator':'Avis juridique et mandat ; instruction ne retarde pas un délai opposable',
  'channel':'Canal officiel et dossier de formalités avec preuve de transmission','content':'Identifier la base, le destinataire et le déclencheur ; tenir faits/impact/mesures et traçabilité de toute décision.'}]
consultations=[
 {'id':'CONS01','participants':'Sinistres/Finance/Distribution','when':'G00 avant adoption des objectifs, puis revue après essais','decision':'Valider6/18/36 h,15/30/120 min, sous-fonctionsP14, minimum de service et modes alternatifs réellement possibles.'},
 {'id':'CONS02','participants':'DSI/RSSI/SOC, éditeur et hébergeur','when':'Avant devis/déploiement et avantEX01/EX02','decision':'Prouver capacité, clés et identités de secours, copie propre, journaux et dépendancesGED/mobile ; consigner limites.'},
 {'id':'CONS03','participants':'Conformité/juridique/achats et prestataires','when':'M12/G00 avant flux nouveaux, puis dès incident/changement','decision':'Qualifier rôles05-20 ycompris art.33, pays/voiesCNDP, contrats, responsables et vraies modalités de notification.'},
 {'id':'CONS04','participants':'DG/Conseil/Finance/Risques','when':'Avant engagements/exception, revues trimestrielles et chaque écart critique','decision':'Financer lacunes et éventuelM10, nommer mandats/suppléants ; ne pas confondre plan annuel et acceptation temporaire.'},
 {'id':'CONS05','participants':'Agents/courtiers, centre d’appels et service clients','when':'Préparation des consignes avant exercice, puis retours opérationnels','decision':'Tester compréhension, contacts authentifiés et capacité de continuité sans modifier les paiements de manière non contrôlée.'},
 {'id':'CONS06','participants':'Représentants du service assurés/usagers selon dispositif approuvé','when':'Conception puis retour d’expérience, sans campagne réellement lancée ici','decision':'Évaluer clarté, accessibilité, besoins urgents et conséquences des fermetures de canal ; pas consultation effective prétendue.'}]
templates=[
 {'id':'MSG01','type':'Point interne','text':'[INC-ID] À[heure/fuseau], [faits vérifiés]. Services [ouverts/fermés], depuis[heure début connue ou intervalle]. Confiance[...], inconnues[...]. Mesures[...]. Décision attendue[...], responsable[...]. Prochaine mise àjour[...].'},
 {'id':'MSG02','type':'Statut pour assurés/intermédiaires','text':'Un incident perturbe actuellement[service]. Nous vérifions son périmètre et appliquons les mesures de sécurité nécessaires. Utilisez uniquement[canal authentifié validé]. Ne modifiez pas vos coordonnées de paiement sur demande non vérifiée. Prochaine information[...]. Les faits concernant les données seront précisés après qualification.'},
 {'id':'MSG03','type':'Dossier initial autorité, àadapter','text':'Émetteur/mandat[...], base et champ[NL...], première connaissance[...], faits établis/inconnus[...], périmètre/impact[...], mesures[...], point de contact vérifié[...], compléments[...]. Transmission[canal/heure/référence] àrenseigner seulement après envoi réel.'}]
comm={'date':'2026-12-18','status':'Plan et modèles, aucun envoi/consultation réalisé','communications':communications,'consultations':consultations,
 'templates':templates,'contacts_file':'data/crisis_contacts_template.json','notification_rules_file':'data/notification_legal_register.json',
 'routing_rule':'L’escalade interne ne remplace ni ne retarde la notification externe applicable ; type/déclencheur/base/délai/mandat vérifiés par conformité.',
 'message_controls':['Faits et hypothèses distingués, version/date/auteur/visa conservés','Minimisation, confidentialité et canal authentifié ; pas de liste publique de données santé/RIB',
  'Délégataire de notification nommé avant incident pour éviter attenteDG/Conseil','Messages d’exercice marquésEXERCICE, aucun envoi réel sans mandat','Accusé/référence et compléments horodatés après transmission réelle seulement'],
 'actual_messages_sent':[],'actual_consultations':[]}
save('data/communication_consultation_plan.json',comm)
co=['# Communication et consultation — Sprint6','',
 '**Plan proposé, aucun message envoyé et aucune consultation effective revendiquée.** [Règles légales et sources](notifications_obligations.md). Les cibles internes ci-dessous ne sont pas des délais légaux, ni desSLA fournisseur établis.',
 '', '| ID | Public et type | Déclencheur / rythme | Responsable / visa | Canal et contenu |','|---|---|---|---|---|']
for c in communications:co.append('| '+c['id']+' | '+c['audience']+' — '+c['type']+' | '+c['trigger']+'. '+c['timing']+' | '+c['sender']+' / '+c['validator']+' | '+c['channel']+'. '+c['content']+' |')
co+=['','## Consultations préparatoires et retour d’expérience','', '| ID | Participants | Quand | Décision àpréparer |','|---|---|---|---|']
co+=['| '+c['id']+' | '+c['participants']+' | '+c['when']+' | '+c['decision']+' |' for c in consultations]
co+=['','## Annuaire et règles','',
 'Titulaire/suppléant, téléphone hors domaine, canal, mandat, vérification et dernier test doivent être renseignés par rôle dans `crisis_contacts_template.json`. Les champs vides sont une lacune, pas des contacts prêts. Le canal publicDGSSI est àrevérifier, les interlocuteurs compagnie/prestataires ne sont pas inventés.','']+['- '+x for x in comm['message_controls']]
co+=['','## Modèles àadapter, pas messages envoyés','']
for t in templates:co+=['### '+t['id']+' — '+t['type'],'',t['text'],'']
co+=['Le nombre de documents/contrats n’est pas le nombre de personnes concernées. Une exposition publique ou un chiffrement ne prouve pas une exfiltration. La communication de service ne doit pas attendre une preuve finale de vol ; elle décrit précisément ce qui est connu et ce qui ne l’est pas.']
md('analysis/communication_consultation.md',co)

kri=[]
def add(id,name,risks,formula,unit,source,freq,owner,warn,crit,response,baseline=None,baseline_note='',facets=None,overrides=None):
    kri.append({'id':id,'indicator':name,'risk_ids':risks,'formula':formula,'unit':unit,'data_source':source,'frequency':freq,'owner':owner,
      'warning_threshold':{'operator':warn[0],'value':warn[1]},'critical_threshold':{'operator':crit[0],'value':crit[1]},
      'faceted_thresholds':facets or [],'critical_overrides':overrides or [],'required_response':response,
      'threshold_origin':'Choix analyste àvalider avec propriétaire, pas seuil légal ou preuve d’appétence adoptée',
      'baseline_at_cutoff':{'value':baseline,'note':baseline_note,'date':'2026-11-30','live_measurement':False},
      'data_quality_rule':'Absence de donnée/dénominateur ou point propre non démontré⇒NON_MESURE, pas0/vert. Propriétaire reconstitue la mesure ; en incident ou source critique perdue, escalade immédiate ; sinon traiter le jour ouvré même et escalader si non résolu sous24 h, cible interne.',
      'measurement_deployed_by_this_sprint':False,'collection_status':'Source existante ou prévue àqualifier ; aucun collecteur/dashboard installé par ce dossier'})
add('K01','Correctifs critiques cœur échus',['R02','R04','R12'],
 'Nombre de correctifs critiques du cœur arrivés àéchéance et sans preuve de correction, dédupliqués par vulnérabilité/actif selon registre.',
 'nombre','Scan interne P05, inventaire et confirmations éditeur ; M04 prévu','Quotidienne et après changement','DSI/gestion vulnérabilités',('>=',1),('>=',5),
 {'warning':'Qualifier exposition/priorité, fixer fenêtre hors ouverture et compensation avecRSSI.','critical':'AlerterDG/RSSI, traiter/restrictre le chemin exposé selon avis métier, rescanner et revoir le risque ; ne pas attendreM6.'},
 8,'Huit cœur en retard parmi41 P05, état rapporté11/2026 ; exploitabilité/exposition non établies, pas nouvelle mesure en direct.',overrides=['Toute exploitation active confirmée ou chemin critique exploitable non compensé'])
add('K02','Comptes partagés àhaut risque sans propriétaire nominatif',['R01','R02','R03','R05','R12'],
 'Nombre de comptes partagés encore utilisables sur portail/accès privilégiés, inventaire par système+compte ; ne pas additionner identités en double.',
 'nombre','ExportsIAM P02 et droits éditeurP05 ; contrôle manuel, puis PAM M02 si déployé','Quotidienne privilégiés ; hebdomadaire portail','DSI/IAM avecDistribution',('>=',1),('>=',10),
 {'warning':'Identifier titulaire/usage, supprimer partage ou proposer exception compensée àdurée limitée.','critical':'DG/RSSI et propriétaire, restreindre accès non attribuable, exiger compte nominatif/MFA/PAM ; préserver service nécessaire sous décision licite.'},
 None,'140 comptes partagés agents signalésP02, statut encore utilisable et déduplication àvérifier ; pas140 sessions compromises.',overrides=['Tout accès privilégié éditeur/admin partagé sans attribution ou contrôle compensatoire vérifié'])
add('K03','Fraudes confirmées payées par type',['R05','R10'],
 'Nombre de paiements/dossiers avérés payés àtort dans les30 jours glissants, stratifiésRIB/images ; un événement hybride reçoit une catégorie principale et n’est pas additionné deux fois.',
 'cas/30 jours par type','RapprochementsFinance/Sinistres, relevés et investigations antifraude ; canal et montant net justifiés','Quotidienne, revue hebdomadaire','Sinistres/Finance etAntifraude',('>=',1),('>=',2),
 {'warning':'Bloquer la route/le lot suspect sous décision métier, confirmer bénéficiaire, contrôler doublons et récupérer selon procédure.','critical':'EscaladeDG/RSSI/antifraude, analyser campagne et étendue, suspendre fonction non vérifiable si nécessaire, revoirM03 ou traitementR10.'},
 None,'I02 fournit14 cas/520 kMAD sur12 mois, pas30 jours ; P07 donne1 900 suspects, pas fraudes payées.',overrides=['Campagne liée ou défaillance de double contrôle confirmée'])
add('K04','Espaces GED publics non autorisés',['R07'],
 'Nombre d’espaces GED accessibles publiquement sans exception légitime approuvée ; vérification des permissions et de l’accès réel sans divulguer le contenu.',
 'espaces','Inventaire/console cloud et revues P04 ; CSPM M07 prévu, pas intégrationSOC présumée','Quotidienne et après changement de permission','DSI/cloud avecRSSI etSinistres',('>=',1),('>=',2),
 {'warning':'Vérifier et fermer la permission erronée sous procédure, préserver logs et qualifier les données/personnes.','critical':'RSSI/DG/conformité immédiatement, contenir et évaluer les communications requises ; ne pas déclarer vol sans preuve.'},
 None,'Une exposition corrigée P04/I04 ne prouve pas zéro autre espace public.',overrides=['Au moins un espace public non autorisé contenant des données personnelles ou sensibles'])
facets_backup=[{'scope':o['service_id'],'warning_minutes':o['proposed_RPO_minutes'],'critical_minutes':o['tolerated_data_loss_minutes'],'operators':'>'} for o in objectives['objectives']]
add('K05','Âge du dernier point propre vérifié',['R02','R04','R11','R12'],
 'minutes(heure courante−dernière transaction propre cohérente effectivement récupérable), par jeu de données critique ; job terminé ou cadence nominale ne suffit pas.',
 'minutes par données/service','Catalogue sauvegardes, restauration et intégrité vérifiées, clés/identités ; M09 prévu','Chaque cycle disponible, suivi quotidien ; continu en crise','DSI/sauvegardes et propriétaires données',('>',15),('>',30),
 {'warning':'Vérifier cause du vieillissement, intégrité et capacité de reprise ; corriger sans écraser la dernière copie fiable.','critical':'EscaladeRSSI/DG, protéger les copies et suspendre crédit de reprise ; qualifier perte métier et ressources immédiates.'},
 None,'P11 cadence30 min et P13 perte60 min ne sont pas l’âge actuel d’un point propre prouvé.',facets_backup,
 ['Échec de contrôle d’immutabilité, suppression autorisée par compte compromis ou clé non récupérable'])
add('K06','Ratio de reprise sûre mesurée au maximum tolérable',['R02','R04','R11','R12'],
 'RTO métier complet d’un test cyber représentatif / maximum d’interruption P14, par sous-fonction ; prendre le ratio le plus haut du périmètre validé.',
 'ratio','PV d’exercice représentatif et chronologie métier, pas simple test de bascule ; EX02 prévu non financé','Àchaque test et changement majeur ; revue mensuelle de disponibilité de la preuve','DSI/PRA avecSinistres/Distribution',('>',.75),('>',1),
 {'warning':'Analyser le chemin critique et la réserve consommée ; proposer capacité/correction, tester avant tout crédit.',
  'critical':'DG/Conseil, refuser la déclaration de capacité conforme, chiffrer et retester ; aucun abaissementI5 sur papier.'},
 None,'P13 mesure12 h techniques et nonRTO cyber métier ; aucune valeur de ceKRI prouvée.',overrides=['Test échoué avec corruption/paiement incohérent ou capacité de sécurité indispensable perdue'])
add('K07','Sources critiques sans traces fiables collectables',['R01','R02','R03','R04','R06','R07','R09','R11','R12'],
 '100×sources critiques attendues sans journal fiable/collectable au délai de contrôle / toutes sources critiques attendues ; inventaire nécessaire, pas périmètre réduit pour améliorer le taux.',
 '%','ÉtatSOC P09, inventaire de sources et collecte locale vérifiée ; M01 non retenu, sourcesM02/M07 non automatiquement intégrées','Quotidienne et contrôle àchaque incident','RSSI/SOC etDSI',('>',0),('>=',10),
 {'warning':'Rétablir collecte ou collecte manuelle sûre, identifier la couverture exclue et son responsable.',
  'critical':'EscaladeDG/RSSI, compenser/réduire accès et qualifier budgetM01 ; ne pas annoncer détection24/7 sur les sources absentes.'},
 None,'Cloud et portail non intégrésP09 ; total des sources critiques absent, pourcentage non calculable.',overrides=['Perte de traces IAM/cœur/sauvegardes pendant un incident'])
add('K08','Âge de défaut d’autorisation API sans preuve de clôture',['R06'],
 'Maximum des jours depuis constat d’un défaut d’autorisation inter-banques encore sans retest concluant ; zéro seulement avec inventaire complet et preuve de clôture.',
 'jours','RapportP06, registre des défauts, versions et retestsM05','Hebdomadaire et àchaque version/retest','DSI/API etDistribution',('>',7),('>',30),
 {'warning':'Prioriser correctif, définir matrice3 banques et retest indépendant, vérifier les journaux disponibles.',
  'critical':'DG/RSSI/partenaires, proposer restriction du chemin en attente de correction/retest ; qualifier exposition et communications, pas exploitation supposée.'},
 153,'Borne minimale àl’arrêté : constat daté06/2026, au plus tard30/06, puis30/11=153 jours ; manque de preuve de retest, pas preuve de faille toujours exploitable.',
 overrides=['Lecture inter-banques réelle ou nouvel échec de test critique confirmé'])
availability=[{'scope':'mobile/portail/GED','warning_minutes':30,'critical_minutes':120,'basis':'Alarmes internes proposées, pas tolérance métier source'}]
availability += [{'scope':o['service_id'],'warning_minutes':30*o['proposed_RTO_hours'],'critical_minutes':60*o['proposed_RTO_hours'],'basis':'MoitiéRTO proposé / RTO proposé ; pas remplacementMTD'} for o in objectives['objectives']]
add('K09','Durée d’indisponibilité de l’épisode en cours',['R02','R04','R09','R11'],
 'minutes(maintenant−début de perte de la fonction), par service/canal ; arrêter seulement àvalidation du minimum utilisable, pas àun ping réussi.',
 'minutes par épisode et service','Supervision fonctionnelle si disponible et signalement opérateur horodaté ; chronologie incident ; outils de mesure àqualifier','Continue en incident, synthèse quotidienne','DSI/exploitation avec propriétaires de service',('>=',30),('>=',120),
 {'warning':'Qualifier impact, prévenir métier/SOC et prévoir activation sans attendreMTD.',
  'critical':'DG/RSSI active la gestion de crise etPRA si pertinent, informer les personnes selon plan, maintenir sécurité des portes de reprise.'},
 None,'I03 est un épisode passé3 h/45 kMAD ; aucune indisponibilité courante ou mesure en direct fournie.',availability,
 ['Dépassement prévu du maximum tolérable ou incident compromettant confiance des identités/copies'])
add('K10','Flux externes àhaut risque sans preuves suffisantes',['R03','R07','R08','R11'],
 'Nombre de flux actifs àhaut risque dont voie légale, garanties ou clauses nécessaires ne sont pas établies par pièces ; dédupliquer par flux/finalité/destinataire.',
 'flux en attente de preuve','Conformité/contrats P08/P10/P11 et inventaire M12 prévu ; avis juridique documenté','Mensuelle, et avant tout changement/incident','Conformité/juridique et propriétaire de flux',('>=',1),('>=',3),
 {'warning':'Obtenir pièces, pays et rôles, examiner la base de transfert et clauses ; aucune infraction affirmée sur absence de pièce seule.',
  'critical':'DG/conformité, régulariser ou restreindre la pratique selon avis juridique, saisirConseil si continuité affectée ; pas dispense budgétaire.'},
 None,'P10 pièce non retrouvée pour centre étranger ; nombre exhaustif de flux et voies non fourni.',overrides=['Manquement impératif effectivement applicable confirmé ou échéance opposable dépassée'])
save('data/kri_register.json',{'date':'2026-12-18','indicators':kri,'count':10,
 'status':'Indicateurs conçus, non instrumentés ; baselines source ne sont pas mesures en direct',
 'not_project_milestones':['Pourcentage de déploiementM02','Date de livraisonM09','Budget consommé','Nombre de lots achetés'],
 'rate_data_rule':'Si dénominateur inconnu ou zéro/non pertinent, résultat NON_MESURE/NA motivé, jamais0 % de risque par défaut.',
 'facets_rule':'K05/K09 ont seuils par service ; ne pas utiliser30/120 du canal pour la déclaration ou le paiement. Jeux partagés utilisent la contrainte la plus stricte.',
 'actual_monitoring_started':False})
kl=['# KRI et surveillance — Sprint6','',
 '**Dix indicateurs d’exposition/efficacité, pas jalons de projet.** Formules et seuils proposés par l’analyste ; aucune collecte ou supervision créée par ce dossier. Les seuls nombres de baseline sont des faits/borne du cas, pas des mesures live.','',
 '| ID / indicateur | Risques | Formule et unité | Source plausible / fréquence / propriétaire | Alerte / critique |','|---|---|---|---|---|']
for k in kri:
    w=k['warning_threshold'];c=k['critical_threshold'];kl.append('| '+k['id']+' — '+k['indicator']+' | '+', '.join(k['risk_ids'])+' | '+k['formula']+' ['+k['unit']+'] | '+k['data_source']+' ; '+k['frequency']+' ; '+k['owner']+' | '+w['operator']+str(w['value'])+' / '+c['operator']+str(c['value'])+' ; variantes/forçages ci-dessous |')
for k in kri:
    kl+=['','## '+k['id'],'','**Alerte :** '+k['required_response']['warning'],'**Critique :** '+k['required_response']['critical'],
      '**Forçage critique :** '+('; '.join(k['critical_overrides']) or 'Aucun supplémentaire'),
      '**Qualité :** '+k['data_quality_rule'],'**Point source :** '+k['baseline_at_cutoff']['note']]
    if k['faceted_thresholds']:kl+=['**Seuils spécifiques :** `'+json.dumps(k['faceted_thresholds'],ensure_ascii=False)+'`.']
kl+=['','## Règles d’utilisation','',
 'La valeur inconnue ne devient pas verte : source/horloge/point propre manquant⇒NON_MESURE, responsable nommé et escalade. Dénominateur absent ou non pertinent ne devient pas0 %. La source doit pouvoir produire identifiants, date, périmètre et preuve de complétude.',
 'K03 conserve typologieRIB/images et identifiant de perte dédupliqué ; les signalementsP07 ne sont pas du numérateur avéré. K05 ne lit pas une fréquence de réplication comme âge garanti. K06 n’utilise pas les12 h du test ordinaire commeRTO cyber sûr. K07 ne prétend pas M01 installé. K08 suit absence de preuve de clôture, pas exploitation avérée.',
 'Les seuils opérationnelsK09 sur mobile/portail/GED sont des alarmes proposées, pas les tolérancesP14. K05 suit15/30/120 min d’objectif puis30/60/240 min de tolérance par service. Ces objectifs ne sont pas des capacités actuellement démontrées.',
 'Un lot installé ou un exercice tenu est un jalon ; la durée réelle de reprise, l’état d’une copie et les défauts encore ouverts sont des indicateurs de risque. Recalibrer seuils et charge après validation des données, sans les relever pour masquer un dépassement.']
md('analysis/kri_surveillance.md',kl)

reviews={'periodic_reviews':[
 {'id':'REV01','frequency':'Au moins quotidienne pendant dérogationCritique ; revue formelle<=7 jours','owner':'DG/RSSI/propriétaire etConseil selon exception','evidence':'Incidents, bornes, KRI, échéance et décisions ; pas renouvellement tacite'},
 {'id':'REV02','frequency':'Mensuelle','owner':'Risques/RSSI, DSI et métiers','evidence':'KRI et qualité des sources, contrôles détériorés, actions et ressources'},
 {'id':'REV03','frequency':'Trimestrielle, M3/M6/M9/M12 aprèsT0','owner':'Comité des risques recommande, autorités décident','evidence':'Portefeuille, risques, coûts/gaps, contrats et acceptations ; réunion maintenue même si lot en retard'},
 {'id':'REV04','frequency':'Au moins annuelle pour réponse/rétablissement PCA dans le champ applicable ; vérifier date et couverture du dernier cycle','owner':'DSI/RSSI/DG/conformité','evidence':'EX02 ou dispositif équivalent financé et preuve de couverture, PV et corrections ; art.16ACAPS, pas simple présence d’un calendrier'},
 {'id':'REV05','frequency':'Audit indépendant au moins triennal selon texte et dates réelles àobtenir','owner':'Conseil/audit interne','evidence':'J12, coût et rapport/validation/transmission distincts deM12 ; aucune échéance calculée sans historique'}],
 'triggers':[
 {'id':'TG01','trigger':'Incident confirmé, signal matériel ou perte de confiance','owner':'RSSI/DSI','response':'Escalade immédiate, requalifier scénario, capacité et notifications ; pas attente d’unKRI ou du comité.'},
 {'id':'TG02','trigger':'Changement système, annuaire, clés, réseau ou version/API','owner':'DSI/RSSI/propriétaire','response':'Avant go-live : tests de sécurité/reprise affectés, dépendances et bornes revues ; pas ancienPV transposé.'},
 {'id':'TG03','trigger':'Nouveau fournisseur, pays, flux ou contrat','owner':'Achats/conformité/DSI','response':'Qualifier champ et clauses, formalitésNL07 et sources de données, devis et capacité avant migration.'},
 {'id':'TG04','trigger':'Nouveau texte, instruction individuelle ou changement de droit','owner':'Conformité/juridique','response':'Veille mensuelle et au signal officiel, comparer publication/effet/champ ; pas application rétroactive àl’arrêté ni délai générique.'},
 {'id':'TG05','trigger':'Test échoué ou critère de confiance/reprise non satisfait','owner':'DSI/RSSI/métier','response':'Bloquer crédit/reconnexion concernés, ouvrir correction et retest avant décision ; cible10 jours ouvrés après correction sans reporter une échéance plus proche.'},
 {'id':'TG06','trigger':'Contrôle détérioré : MFA/PAM, copie, logs, EDR, permission','owner':'Propriétaire technique etRSSI','response':'Mesure compensatoire justifiée, escalade suivant impact ; recoter si couverture/efficacité perdue.'},
 {'id':'TG07','trigger':'SeuilKRI franchi ou source critique non mesurable','owner':'PropriétaireKRI','response':'Appliquer réponse d’alerte le jour ouvré même, critique immédiatement ; absence de mesure pas0/vert.'},
 {'id':'TG08','trigger':'Expiration de décision, autorisation/preuve ou dérive de coût/jalon','owner':'Risques/propriétaire/Finance/conformité','response':'Revenir àl’autorité compétente avant maintien ; aucune prolongation automatique par silence ou plan12 mois.'}],
 'status':'Calendrier et règles proposés, aucune réunion ou automatisation créée','risk_reassessment':'Toute modification exige dossier versionné et preuve ; rédaction ou achat seul ne réduit pas l’actuel.'}
save('data/review_monitoring_framework.json',reviews)
rv=['# Revues périodiques et déclencheurs — Sprint6','',
 'Règles proposées àintégrer àla gouvernance ; aucune réunion, notification ou automatisation créée. Les périodicités internes sont distinctes des obligations légales et du calendrier des dérogations.','',
 '| Revue | Fréquence | Responsable | Preuves |','|---|---|---|---|']
rv+=['| '+r['id']+' | '+r['frequency']+' | '+r['owner']+' | '+r['evidence']+' |' for r in reviews['periodic_reviews']]
rv+=['','| Déclencheur | Événement | Responsable | Réponse |','|---|---|---|---|']
rv+=['| '+t['id']+' | '+t['trigger']+' | '+t['owner']+' | '+t['response']+' |' for t in reviews['triggers']]
rv+=['','La date du premier test cyber représentatif, du dernier audit indépendant et les échéances opposables doivent être vérifiées sans assimiler lePRA ordinaire de mars2026 àtoute la préparation cyber. Les revues trimestrielles restent tenues si les lots glissent ; les données manquantes empêchent crédit/acceptation, pas la revue.']
md('analysis/revues_declencheurs.md',rv)

for r in risks:
    rid=r['id'];r['governance_sprint6']={'acceptance_record_id':'ACC-'+rid,'ordinary_acceptance_approved':False,
      'kri_ids':[k['id'] for k in kri if rid in k['risk_ids']],'acceptance_records_file':'data/proposed_acceptance_records.json'}
    if rid in ['R02','R04','R11','R12']:r['governance_sprint6']['recovery_plan']='data/cyber_recovery_plan.json'
register['governance_sprint6']={'date':'2026-12-18','PRA':'data/cyber_recovery_plan.json','acceptance_records':'data/proposed_acceptance_records.json',
 'communication':'data/communication_consultation_plan.json','KRI':'data/kri_register.json','actual_operations_or_approvals':False}
save('data/risk_register.json',register)
road=json.loads((H/'treatment_roadmap.json').read_text(encoding='utf-8-sig'))
road['operationalisation_sprint6']={'PRA':'data/cyber_recovery_plan.json','exercises':'data/recovery_exercise_plan.json','M10_still_unfunded':True,
 'note':'EX01 peut relever du testM09 sous périmètre confirmé ; EX02 completM10 non acheté. Plan, datesT0, coûts et choixPA inchangés ; ni capacité ni succès démontrés.'}
save('data/treatment_roadmap.json',road)
print('Douze fiches non approuvées,9 circuits de communication,6 consultations,10 KRI et8 déclencheurs produits ; aucun envoi ni monitoring activé.')
