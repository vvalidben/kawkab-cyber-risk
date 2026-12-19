"""PRA/exercices conçus et recherches officielles documentées ; aucune restauration exécutée."""
import hashlib
import json
import shutil
from pathlib import Path
from french_text import french_text
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint6';OUT=ROOT/'results/sprint6'
H.mkdir(parents=True,exist_ok=True);OUT.mkdir(parents=True,exist_ok=True)
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,o):(ROOT/p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def md(p,lines):(ROOT/p).write_text(french_text('\n'.join(lines)+'\n'),encoding='utf-8')
for p in ['PROJECT_STATE.md','README.md','analysis/registre_hypotheses.md','analysis/journal_decisions.md','analysis/matrice_exigences_validation.md',
 'data/requirements_matrix.json','data/risk_register.json','data/treatment_roadmap.json','data/scoring_framework.json','data/acceptance_framework.json',
 'data/source_inventory.json','sources/inventaire_sources.md']:
    dest=H/Path(p).name
    if not dest.exists():shutil.copy2(ROOT/p,dest)
if not (OUT/'preserved_inputs.json').exists():
    files=['sources/Kawkab_Assurances_Enonce_EMSI.pptx','data/audit_evidence.json','data/incidents.json','data/service_asset_inventory.json',
      'data/candidate_measures.json','data/treatment_budget.json','data/treatment_portfolio.json','data/target_residual_register.json',
      'data/risk_evaluation.json','data/assessment_decision_points.json','data/legal_register.json','data/scoring_framework.json','data/acceptance_framework.json']
    files += [p.relative_to(ROOT).as_posix() for p in (ROOT/'results/finance').glob('*') if p.is_file()]
    save('results/sprint6/preserved_inputs.json',{'date':'2026-12-18','files':[{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in files]})

ACAPS='https://acaps.ma/sites/default/files/publication_documents/acaps_instruction_p.in_.05_2023_du_20_decembre_2023_relative_a_la_gestion_des_risques_cyber.pdf'
DGSSI='https://www.dgssi.gov.ma/sites/default/files/legislative/brochure/2023-03/loi%2005-20.pdf'
CNDP='https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf'
sources=[
 {'id':'SN01','title':'Instruction ACAPS P.IN.05/2023','url':ACAPS,'provisions_read':'Art.16–18 pp.5–6 ; art.20/22 p.6',
  'text_date':'2023-12-20','effective_date':'2024-01-01','status':'Instruction sectorielle applicable aux assureurs, indépendante du champ IIV',
  'verification':'PDF officiel ouvert sur web ; images locales des pages5/6 réellement réaffichées et lues au Sprint6 ; source archivage Sprint2 conservée.'},
 {'id':'SN02','title':'Loi n°05-20 relative à la cybersécurité','url':DGSSI,'provisions_read':'Art.1–2 pp.1–2 ; art.8/14 p.3 ; art.27/30 pp.4–5 ; art.33 p.5 ; art.53 p.7',
  'text_date':'2020-07-25','publication_date':'2020-08-06','status':'En vigueur àl’arrêté selon registre S2 ; art.53 renvoie aux textes d’application de2021, date initiale exacte non reconstituée ici.',
  'verification':'PDF officiel lu via web. Art.33 précise la branche prestataires numériques, complément àJC04 ; pas de désignation Kawkab inventée.'},
 {'id':'SN03','title':'Loi n°09-08 relative aux données personnelles','url':CNDP,'provisions_read':'Art.15 p.12 ; art.19 p.13 ; art.23 pp.15–16 ; texte officiel29 pages consulté',
  'text_date':'2009-02-18','publication_date':'2009-03-05','status':'Loi en vigueur retenue au Sprint2 ; aucune modification ultérieure supposée',
  'verification':'PDF officiel et extraction locale consultés ; aucune règle générale de notification de violation sous72 h identifiée dans ce texte.'},
 {'id':'SN04','title':'Canal officiel DGSSI — déclaration d’incidents','url':'https://www.dgssi.gov.ma/fr/declaration-dincidents/',
  'status':'Page opérationnelle consultée au18/12/2026, pas preuve historique de contacts au30/11/2026',
  'verification':'Page ouverte ; vérifier canal/authenticité et coordonnées àchaque utilisation, pas annuaire interne fourni.'}]
rules=[
 {'id':'NL01','source_id':'SN01','article':'Art.17, p.5 ; art.20, p.6','type':'Communication sectorielle applicable',
  'requirement':'Préparer une information pertinente des parties concernées par le cyberincident ; adapter au contexte.',
  'recipient':'Parties internes/externes dont assurés, partenaires et autorités compétentes ; ACAPS selon la situation',
  'trigger':'Incident de cybersécurité et besoin d’information approprié','legal_timing':'Communication appropriée et opportune ; pas de durée numérique universelle dans ces articles.',
  'deadline_hours':None,'applicability':'Retenue pour Kawkab, assureur ; modalités de saisine àconfirmer avec conformité',
  'conditional':False,'action':'Conformité/DG qualifient destinataires, canal et contenu ; avis initial factuel et compléments sans attendre un rapport final.'},
 {'id':'NL02','source_id':'SN02','article':'Art.8 et14, p.3 ; champ art.1/16','type':'Déclaration légale conditionnelle',
  'requirement':'Signaler àl’autorité nationale un incident sur le SI dans le champ entité/IIV et fournir les compléments requis.',
  'recipient':'Autorité nationale/DGSSI','trigger':'Connaissance de l’incident et champ légal établi',
  'legal_timing':'Dès connaissance ; compléments demandés sans délai.','deadline_hours':None,
  'applicability':'Conditionnelle : statut public/IIV non établi ; examiner JC01, pas délai importé vers tout assureur.',
  'conditional':True,'action':'Vérifier le champ en amont avec conformité ; si applicable, signaler les premiers éléments sans attendre le comité ou toutes les preuves.'},
 {'id':'NL03','source_id':'SN02','article':'Art.27, p.4','type':'Alerte des clients par opérateur conditionnelle',
  'requirement':'L’opérateur informe ses clients d’une vulnérabilité ou atteinte susceptible de les affecter.',
  'recipient':'Clients de l’opérateur','trigger':'Vulnérabilité/atteinte concernant leurs systèmes',
  'legal_timing':'Pas de délai numérique dans cet article.','deadline_hours':None,
  'applicability':'Rôle d’opérateur et rattachement àqualifier pour Kawkab/prestataires, notamment JC04.',
  'conditional':True,'action':'M12 doit établir qui avertit qui ; ne pas supposer tout fournisseur ou toute application dans le même champ.'},
 {'id':'NL04','source_id':'SN02','article':'Art.30, pp.4–5','type':'Déclaration opérateurs conditionnelle',
  'requirement':'Alerter l’autorité nationale sur un événement menaçant la sécurité des systèmes des clients.',
  'recipient':'Autorité nationale/DGSSI','trigger':'Détection par un opérateur relevant du texte',
  'legal_timing':'Sans délai.','deadline_hours':None,'applicability':'Conditionnelle au rôle légal et au rattachement ; pas besoin de présumer Kawkab IIV.',
  'conditional':True,'action':'Qualifier le prestataire et ses obligations ; sa déclaration éventuelle ne remplace pas celle de Kawkab si celle-ci est requise.'},
 {'id':'NL05','source_id':'SN02','article':'Art.33, p.5 ; définition art.2','type':'Déclaration prestataire numérique conditionnelle',
  'requirement':'Déclarer un incident significatif sur les systèmes nécessaires aux services numériques.',
  'recipient':'Autorité nationale/DGSSI','trigger':'Connaissance de faits révélant un impact significatif sur le service',
  'legal_timing':'Dès connaissance.','deadline_hours':None,'applicability':'Qualification de prestataire numérique àétablir ; ni cloudEurope ni assurance en ligne ne suffit àclore l’analyse de rôle/rattachement.',
  'conditional':True,'action':'Inclure cette branche dans JC04 et M12 ; examiner la significativité, sans chiffrer un seuil légal absent du texte lu.'},
 {'id':'NL06','source_id':'SN03','article':'Art.23 et dispositions du texte officiel consulté','type':'Limite de vérification, pas dispense générale',
  'requirement':'Le devoir de sécurité demeure ; aucune obligation générale de notification de violation sous72 h n’est identifiée dans la loi09-08 consultée.',
  'recipient':'CNDP/personnes selon autre base, demande, décision ou besoin qualifié','trigger':'Examiner incident/décisions applicables avec conformité',
  'legal_timing':'Aucun délai universel de violation déduit ici.','deadline_hours':None,'conditional':True,
  'applicability':'Ne préjuge pas de conditions individuelles, contrats, autres textes ou nouvelles mesures opposables àvérifier.',
  'action':'Conformité documente si une information CNDP/personnes est requise ou proposée, sa base, son déclencheur et son échéance ; pas de règleRGPD automatique.'},
 {'id':'NL07','source_id':'SN03','article':'Art.15, p.12','type':'Notification de changement de traitement',
  'requirement':'Porter àla CNDP les changements des informations déclarées ou une suppression du traitement.',
  'recipient':'CNDP','trigger':'La reprise modifie une information déclarée, par exemple destinataire ou externalisation ; àqualifier',
  'legal_timing':'Sans délai pour ces changements.','deadline_hours':None,'conditional':True,
  'applicability':'Changement réel de traitement déclaré ; ce n’est pas un chronomètre général d’incident.',
  'action':'M12/conformité vérifient les modifications induites par une nouvelle implantation ou un prestataire avant transfert improvisé.'},
 {'id':'NL08','source_id':'SN01','article':'Art.18, pp.5–6 ; contrats non joints','type':'Modalités contractuelles àétablir',
  'requirement':'Le contrat de gestion SI doit organiser les incidents, la continuité et les garanties pertinentes.',
  'recipient':'Compagnie/prestataire et parties contractuelles','trigger':'Événement et clauses du contrat réel',
  'legal_timing':'Pas SLA contractuel chiffré fourni par le cas.','deadline_hours':None,'conditional':True,
  'applicability':'Objet exact des prestations àqualifier ; ne pas inventer une clause existante.',
  'action':'M12 obtient clauses et contacts, négocie les modalités manquantes ; une cible interne de rappel n’est pas un SLA du fournisseur.'}]
for rule in rules:
    s=next(s for s in sources if s['id']==rule['source_id']);rule.update(official_url=s['url'],research_date='2026-12-18',cutoff='2026-11-30',owner='Conformité/juridique avec RSSI et DG')
notifs={'research_date':'2026-12-18','case_cutoff':'2026-11-30','sources':sources,'rules':rules,
 'exclusions':[{'item':'72 h dans rapport CNDP2016 reprenant RGPD art.33','reason':'Une reproduction de texte européen sur un site officiel marocain ne rend pas ce délai applicable àKawkab.'},
  {'item':'Loi09-08 art.19,24 h','reason':'Délivrance du récépissé de déclaration par laCNDP, pas déclaration d’incident par Kawkab.'},
  {'item':'InstructionACAPS art.10,15 jours','reason':'Transmission du rapport d’audit après validation du Conseil, pas délai de cyberincident.'}],
 'limits':'Recherche officielle ciblée, pas certification exhaustive de toutes instructions individuelles/contrats ; pas de règle future rétroactive. Aucun message envoyé.',
 'actual_notifications_sent':[]}
save('data/notification_legal_register.json',notifs)
nl=['# Notifications et délais — vérification Sprint6','',
 'Recherche officielle du18 décembre2026, droit àl’arrêté30 novembre2026. Les délais internes de crise sont des objectifs d’analyste, distincts des obligations externes. Les articles05-20 restent conditionnels àleur champ. Aucune notification réellement envoyée.','',
 '| ID | Type et destinataire | Disposition officielle | Déclencheur et délai | Applicabilité / action |','|---|---|---|---|---|']
for n in rules:nl.append('| '+n['id']+' | '+n['type']+' ; '+n['recipient']+' | ['+n['article']+']('+n['official_url']+') | '+n['trigger']+'. '+n['legal_timing']+' | '+n['applicability']+' '+n['action']+' |')
nl+=['','## Confusions explicitement écartées','']+['- '+x['item']+' : '+x['reason'] for x in notifs['exclusions']]
nl+=['','## Sources, dates et limites','']
for s in sources:nl+=['- ['+s['title']+']('+s['url']+') : '+s['status']+'. '+s['verification']]
nl+=['',notifs['limits'],'La qualification d’un délai obligatoire se fait dès les premiers faits ; l’échéance interne proposée ou le visa de communication ne peut retarder une obligation applicable. Les contacts sont àvérifier sur le canal officiel et dans les contrats, sans inventer un annuaire compagnie.']
md('analysis/notifications_obligations.md',nl)
md('sources/recherche_notifications_sprint6.md',['# Journal de lecture des notifications — Sprint6','',
 '18/12/2026 ; arrêté30/11/2026. Consultation web officielle des trois textes et pageDGSSI. Pages5/6 de l’instructionACAPS réaffichées et lues dans les images locales déjà archivées au Sprint2. Loi05-20 art.8/14/27/30/33/53 lus dans PDF officiel ;09-08 art.15/19/23 relus. Aucun contact d’entreprise vérifié, aucun envoi réalisé.',
 '', 'Le complément art.33 est conservé séparément de JC04 ; le registre juridique S2 n’est pas réécrit. Les sources de recherche secondaires, un projet de décret et le rapport CNDP2016 reprenant RGPD ne sont pas retenus comme obligations applicables. La date exacte initiale du décret d’application2021 reste la réserveS2. La page de contact courante n’atteste pas ses coordonnées historiques.',
 '', *['- '+s['id']+' : '+s['url'] for s in sources]])

inv=read('data/service_asset_inventory.json');services={s['id']:s for s in inv['services']}
objectives=[]
for sid,slice_name,rto,rpo in [('SV01','Déclaration uniquement, pas instruction complète',6,15),('SV02','Paiement, pas délai propre du changement RIB',18,30),('SV03','Émission des contrats, pas toute la gestion des contrats',36,120)]:
    s=services[sid];mtd=s['maximum_interruption_hours'];tol=s['tolerated_data_loss_minutes']
    objectives.append({'service_id':sid,'service_name':s['name'],'process_slice':slice_name,'business_owner':s['owner'],
      'maximum_tolerable_interruption_hours':mtd,'tolerated_data_loss_minutes':tol,'source':'P14, slide7, besoin déclaré non validation formelle',
      'proposed_RTO_hours':rto,'proposed_RPO_minutes':rpo,'RTO_headroom_hours':mtd-rto,'RPO_headroom_minutes':tol-rpo,
      'rationale':'Réserve de25 % de l’interruption tolérée pour aléas après service minimum validé ; objectif de perte inférieur de moitié àla tolérance pour reconstruction et rapprochement. Convention d’analyste, pas BIA approuvée.',
      'business_asset_ids':s['business_assets'],'supporting_asset_ids':s['support_assets'],'provider_ids':s['providers'],
      'observed_platform_failover_hours':12,'observed_test_data_loss_minutes':60,'observed_safe_business_RTO_hours':None,
      'conditional_test_vs_max_interruption_hours':12-mtd,'conditional_test_vs_tolerated_loss_minutes':60-tol,
      'test_vs_proposed_RTO_hours':12-rto,'test_vs_proposed_RPO_minutes':60-rpo,
      'comparison_limit':'Comparaison arithmétique seulement si le même périmètre de données/service est couvert. P13 est bascule du progiciel, pas preuve de retour métier après compromission.',
      'capability_status':'Non démontrée pour reprise cyber ; objectifs àfaire approuver et tester',
      'minimum_service':'Transactions de la fonction ci-dessus acceptées, contrôlées et persistées de manière fiable ; une base démarrée ou une page accessible ne suffit pas.'})
save('data/recovery_service_objectives.json',{'source_facts':{'replication_interval_minutes':30,'tested_core_failover_hours':12,'tested_data_loss_minutes':60,
 'sources':['P11','P13','P14'],'source_slide':7},'objectives':objectives,
 'other_services':[{'service_id':s['id'],'RTO_hours':None,'RPO_minutes':None,'reason':'Aucune tolérance propre chiffrée dans le cas ; qualifier dépendance et service minimum, pas importer8/24/48 h.'} for s in inv['services'] if s['id'] not in ['SV01','SV02','SV03']],
 'replication_is_not_backup_or_RPO_guarantee':True,'shared_data_rule':'Si données communes, restaurer un point cohérent et viser leRPO le plus strict15 min ; ne pas mélanger trois dates contradictoires. Journalisation/rejeu fiable permettant15 min non démontré ni tarifé.'})

capabilities=[
 ('CP01','Casablanca et secoursRabat, réplication30 min','Existant déclaré','P11',['T09','T10','T11'],[],False,'Disponibilité géographique ne garantit pas isolation ou absence de corruption propagée.'),
 ('CP02','Bascule progiciel12 h, perte1 h en mars2026','Résultat de test ordinaire','P13',['T01','T02','T10'],[],False,'Rapport technique détaillé absent, pas test de restauration saine ni reprise mobile.'),
 ('CP03','SOC24/7, EDR partiel, MFA VPN','Existant partiel','P01/P02/P09',['T18','T21','T07'],[],False,'Journaux cloud/portail absents duSOC ;4 h de qualification moyenne ne vaut ni maximum ni confinement.'),
 ('CP04','Identités de reprise indépendantes, PAM et secrets de secours','Lot chiffré, non approuvé/non déployé','M02/P12',['T07','T13','T14'],['M02'],False,'Rôles séparés, clés récupérables horsAD et procédure de secours restent àprouver.'),
 ('CP05','Copies immuables et restauration intègre','Lot chiffré, non approuvé/non déployé','M09/P11/P12',['T12','T13'],['M09'],False,'Immutabilité, anti-suppression et restauration sont non démontrées ; rétention et volumes àcontractualiser.'),
 ('CP06','Images corrigées et autorisations des points d’entrée','Lots chiffrés, non déployés','M04/M05/M07',['T01','T02','T05','T06'],['M04','M05','M07'],False,'Ni correction de cause ni configuration sûre ne sont déjà attestées.'),
 ('CP07','Environnement propre isolé, capacité de calcul/stockage et réseau','Capacité requise non prouvée, coût non chiffré','P11/P12',['T08','T09','T10','T12'],['M09'],False,'Le prix du test de copie ne prouve pas financement d’un cleanroom complet ni capacité de retour à6 h.'),
 ('CP08','GED cloud, contrats et rapport de test hébergeur','Test déclaré, détails non joints','P11/P13',['T06'],['M09','M12'],False,'P13 mentionne un rapport fourni dans le cas, mais rapport détaillé non annexé ; délais/RPO/non-compromission inconnus.'),
 ('CP09','Reprise mobile et dépendances fournisseurs','Non testée dans le PV source','P13',['T03','T08','T19'],['M12'],False,'Aucune bascule mobile achetée implicitement ; qualifierDNS, OTP si requis, clés et hébergement avant ouverture.'),
 ('CP10','Exercice de crise complet et télémétrie étendue','Lots exclus du portefeuille retenu','M10/M01',['T18','T20'],[],False,'M10=150 etM01=380 non financés dansPA ; journalisation minimale fiable et coordination restent des lacunes.'),
 ('CP11','Rejeu transactionnel pourRPO15 min et rapprochement indépendant','Requis, non démontré et non chiffré','P11/P13/P14',['T01','T02'],[],False,'Cadence30 min et perte1 h ne prouvent pas15 min ; source de transactions et cohérence àétablir.'),
 ('CP12','Cellule/procédure de crise et moyens dégradés','Cellule existante, dispositif incomplet','P15',['T20'],[],False,'Dernier exercice2023 ; contacts hors SI, délégations et capacité de saisie alternative non fournis.'),
 ('CP13','Séparation des validations et contrôle du bénéficiaire lors du retour des paiements','Lot chiffré, non approuvé/non déployé','M03/P03/I02',['T01','T03','T17'],['M03'],False,'P03 autorise une personne jusqu’à50 kMAD ; ce seuil ne borne pas toutes les pertes. Workflow sûr et rapprochement de toutes les voies non prouvés.')]
caps=[]
for id,name,status,source,assets,lots,verified,limit in capabilities:
    caps.append({'id':id,'capability':name,'status':status,'source':source,'asset_ids':assets,'linked_selected_measures':lots,
      'safe_recovery_verified':verified,'limitation':limit,'owner':'DSI/RSSI et propriétaire métier ; fournisseur concerné àidentifier',
      'funding_note':'Lot proposé chiffré n’est pas financement approuvé ni capacité disponible ; tout supplément de périmètre/capacité reste àchiffrer.'})
gaps=[
 ('GR01','CP07','Environnement propre indépendant et capacité pour6 h','DSI/Finance','Devis/capacité, isolement et images signées prouvés',None),
 ('GR02','CP04','Accès de secours, annuaire sain et clés récupérables sansAD compromis','DSI/RSSI','Tests de bootstrap, rotation et garde des clés, séparation des opérateurs',None),
 ('GR03','CP05','Immutabilité et point propre de profondeur suffisante','DSI/hébergeur','Tentatives de suppression sans détruire une copie utile, rétention et restauration testées',None),
 ('GR04','CP11','RPO déclaration15 min, cohérence et rejeu fiable','Sinistres/DSI','Point transactionnel indépendant, déduplication et mesure de perte démontrés',None),
 ('GR05','CP08','RapportGED et capacité de reprise dans dépendances métier','Sinistres/DSI/hébergeur','Rapport complet, temps/RPO, données et liens documents vérifiés',None),
 ('GR06','CP09','Reprise mobile hors test et dépendancesDNS/OTP','Distribution/DSI/prestataires','Tests bout en bout, comptes, certificats, régions et services tiers qualifiés',None),
 ('GR07','CP10','Exercice cyber et crise complet M10','DG/Finance/RSSI','Financement et organisation explicites, puis exercice intégré',150),
 ('GR08','CP03','Collecte fiable des journaux cloud/portail et confinement','RSSI/SOC','Sources disponibles et accès hors SI, ou périmètreM01 financé ;4 h ne vaut pas capacité maximale',None),
 ('GR09','CP12','Contacts, délégations, moyens de communication et mode alternatif','DG/métiers/conformité','Annuaire nominatif, canal hors domaine, capacité et protection des saisies alternatives prouvés',None),
 ('GR10','CP13','Paiements repris sans doublon et bénéficiaire fiable','Sinistres/Finance/DSI','T-M03 et relevés indépendants, blocage des ordres/RIB suspects, toutes voies rapprochées ; lot160 déjà dansPA mais pas disponible prouvé',None)]
gap_rows=[{'id':i,'capability_id':c,'gap':g,'owner':o,'closure_evidence':e,'known_catalogue_cost_kmad':cost,
  'status':'Ouvert ; pas clôturé par rédaction du plan','additional_price_if_unknown':None} for i,c,g,o,e,cost in gaps]
roles=[
 {'role':'Directeur de crise','function':'DG ou délégataire formel','responsibility':'Activer/créer cellule, arbitrer services, ressources, communication et reprise sous critères sûrs ; suppléant àdésigner.'},
 {'role':'Responsable sécurité','function':'RSSI','responsibility':'Qualifier, piloter confinement, preuve de confiance des identités/copies et contrôler les conditions de reconnexion ; alerter tout écart bloquant.'},
 {'role':'Responsable restauration','function':'DSI/exploitation','responsibility':'Exécuter séquence et journal technique avec éditeur/hébergeur ; fournir temps et preuves, sans accepter le risque métier.'},
 {'role':'Détection et investigation','function':'SOC et intervenants habilités','responsibility':'Signaler et préserver traces ; périmètres cloud/portail non intégrés àcompenser par collecte autorisée, outils/capacité non présumés.'},
 {'role':'Propriétaire déclarations/paiements','function':'Direction Sinistres avec Finance','responsibility':'Fixer minimum de service, rapprocher dossiers/RIB/paiements et signer validation métier ; aucun paiement réel de test sans mandat.'},
 {'role':'Propriétaire émission/canaux','function':'Direction Distribution','responsibility':'Valider contrats, intermédiaires et canaux ; mobile isolé tant que tests manquants.'},
 {'role':'Conformité et notifications','function':'Conformité/juridique','responsibility':'Qualifier champ, faits, obligations et destinataires ; mandat de notification et suppléant àprévoir pour ne pas attendre le comité.'},
 {'role':'Porte-parole','function':'Communication sousDG','responsibility':'Messages factuels cohérents, versionnés et accessibles aux assurés/intermédiaires ; pas confirmation de vol sans preuve.'},
 {'role':'Autorité stratégique','function':'Conseil et comité des risques','responsibility':'Conseil examine exposition exceptionnelle et financement ; comité recommande, pas pouvoir de signature présumé.'},
 {'role':'Prestataires et tiers','function':'ÉditeurPR02, cloudPR03, SOCPR05, DNSPR09, banques exécutantesPR11','responsibility':'Contacts/SLA àvérifier viaM12 ; PR11 n’est pas présumé identique aux3 banques API PR06.'}]
steps=[]
def step(id,name,deps,owner,actions,gate,evidence,caps_ids):
    steps.append({'id':id,'phase':name,'depends_on':deps,'owner':owner,'actions':actions,'exit_gate':gate,
      'evidence_to_keep':evidence,'required_capability_ids':caps_ids,'execution_status':'Plan, non exécuté'})
step('RC00','Détection, qualification et activation',[],'SOC/RSSI puisDG ou délégataire',
 ['Horodater premier signal, connaissance, perte du service et décisions séparément ; ne pas attendre8 h ni le délai moyenSOC4 h.',
  'Activer si chiffrement du cœur confirmé, compromission privilégiée menaçant copies/confiance, ou prévision de dépassementRTO. Ouvrir cellule et journal hors domaine compromis.'],
 'Responsable/suppléant identifié et incident qualifié ; si contact indisponible, escalade immédiate, pas attente administrative.',
 'Journal d’incident, périmètre, faits/hypothèses et noms/mandats réellement mobilisés',['CP03','CP12'])
step('RC01','Confinement et préservation',['RC00'],'RSSI/DSI avecSOC',
 ['Isoler les hôtes et accès suspects selon périmètre, révoquer sessions suspectes, suspendre réplication qui propagerait corruption et protéger copies contre suppression.',
  'Préserver traces, copies et chaîne de possession avec horodatage ; ne pas effacer/réinstaller avant collecte autorisée. Ne pas faire une bascule aveugle versRabat.'],
 'Propagation contenue selon preuves disponibles ; points de reprise protégés et cause àinvestiguer. Absence d’alerte ne prouve pas absence de compromission.',
 'Décisions d’isolement, captures et empreintes, journaux, restrictions de réplication/droits',['CP01','CP03','CP05'])
step('RC02','Bootstrap et communications hors SI',['RC01'],'DSI/RSSI etDG',
 ['Mobiliser postes d’administration réputés sains, canal de crise indépendant, comptes locaux/de secours et clés sous double garde.',
  'Valider habilitations sans dépendre de l’annuaire compromis ; si ces moyens manquent, arrêter la remise en ligne et demander moyens spécialisés.'],
 'Identités et moyen d’administration indépendants de la compromission établis ; jamais reconstruire la confiance avec le seulAD suspect.',
 'Visa des habilitations, garde des secrets, canal et postes utilisés, sans stocker les secrets dans ce dossier',['CP04','CP07','CP12'])
step('RC03','Environnement propre isolé',['RC02'],'DSI avec fournisseurs qualifiés selon champ',
 ['Préparer réseau/stockage/calcul isolés, images d’installation fiables corrigées, services de temps etDNS de reprise contrôlés ; pas de confiance automatique du siteRabat.',
  'Vérifier capacité et outils de sécurité/journaux de l’environnement. Ne pas présumer un cleanroom financé par le seul achat de copies.',
  'Ne pas improviser un transfert vers un nouveau pays/tenant/prestataire : avis conformité sur données, champ05-20 éventuel, clauses et formalités CNDP avant ce changement.'],
 'Environnement et administration protégés, capacité attestée ; aucun raccordement aux flux de production infectés.',
 'Versions/images, règles réseau, capacité, validation d’isolement et collecte minimale de traces',['CP06','CP07','CP10'])
step('RC04','Identités, privilèges et secrets',['RC03'],'DSI/IAM etRSSI',
 ['Reconstruire ou restaurer annuaire selon procédure éditeur vérifiée ; vérifier persistance et privilèges, supprimer accès partagés suspects.',
  'Renouveler secrets de services, certificats/jetons et clésAPI en coordination avec partenaires ; tester MFA/PAM et secours sans réactiver anciennes fédérations non fiables.'],
 'Chaîne de confiance administrateur/annuaire/services requalifiée ; rôle et compte distincts pour sauvegardes et restauration.',
 'Tests de connexion/révocation, habilitations, rotations attestées et dépendances de clés récupérables',['CP04','CP07'])
step('RC05','Choisir une copie propre et un point cohérent',['RC04'],'DSI/sauvegardes, RSSI et propriétaire données',
 ['Vérifier provenance, rétention, isolement d’identité, droits de suppression et récupérabilité des clés ; tester la suppression sur objet d’exercice, jamais la dernière copie utile.',
  'Comparer empreintes et cohérence, rechercher contamination/persistance avec outils appropriés. Une empreinte correcte prouve des bits, pas une absence de malware.',
  'Choisir un point sain cohérent entre bases, files et pièces. S’il est antérieur àla tolérance, le signaler ; aucun point propre prouvé implique blocage de reconnexion.'],
 'Copie lisible et confiance suffisante documentée ; âge du point propre/RPO mesuré, incertitudes et dépassements escaladés.',
 'Catalogue, tests d’immutabilité, analyse de contamination, clé récupérée, point transactionnel choisi et écartsP14',['CP05','CP11'])
step('RC06','Restaurer socle et cœur en zone isolée',['RC05'],'DSI et éditeurPR02',
 ['Installer versions corrigées, restaurer données du cœur de manière cohérente, rejouer uniquement les transactions vérifiables et documenter tout rejet.',
  'Vérifier configuration, droits, tâches planifiées et intégrité ; garder endpoints et intégrations externes bloqués. Ne pas ramener le défaut dans une image ancienne.'],
 'Socle technique stable, transactions cohérentes et tests de sécurité satisfaisants ; démarrage deDB seul ne clôt pas leRTO.',
 'Temps de restauration technique, versions, test de données et liste de transactions rejouées/rejetées',['CP05','CP06','CP07','CP11'])
step('RC07','Vérifier fournisseurs et canaux séparément',['RC04','RC05'],'DSI, métiers et propriétaires de contrats',
 ['Obtenir preuve de confiance des servicesGED/mobile, comptes cloud, clés, DNS et éventuelSMSOTP ; qualifier leur dépendance réelle. Pas de duréeGED/mobile déduite des12 h du cœur.',
  'Coordonner relevés et contrôles avec banques exécutant les paiementsPR11 ; API de bancassurancePR06 soumise auretest d’autorisationM05, périmètre distinct.',
  'Une dépendance non critique peut rester isolée ; un service qui requiert uneGED ou un canal indisponible ne peut être déclaré repris. Mobile reste fermé tant que ses essais ne sont pas satisfaisants.'],
 'Dépendances nécessaires àchaque service minimum identifiées et vérifiées ; autres canaux explicitement fermés, pas ouverture par héritage.',
 'Rapport hébergeur complet, SLA/contacts, essaisGED/mobile, preuves partenaires et périmètres ouverts/fermés',['CP08','CP09','CP10'])
step('RC08','Rapprochement métier avant reconnexion',['RC06','RC07'],'Sinistres/Finance etDistribution',
 ['Déclaration : rapprocher identifiants, pièces et reçus sûrs ; traiter doublons et files. Aucune saisie alternative efficace n’est présumée sans capacité/protection démontrées.',
  'Paiements : rapprocher ordres et relevés bancaires indépendants, vérifierRIB et bénéficiaires avec deux personnes distinctes ; bloquer incertitudes et doublons, ne pas réémettre un lot sans contrôle.',
  'Émission : contrôler droits/garanties, avenants et pièces ; réconcilier le même point partagé. Mesurer la perte avant puis après toute reconstruction prouvée, sans transformer l’espoir de rejeu en perte nulle.'],
 'Visa métier par fonction sur service minimum et données fiables ; écarts/ordres suspects isolés, perte résiduelle explicitée.',
 'Listes de rapprochement, écarts, visas métier, preuve de non-duplication et dernière transaction vérifiée',['CP11','CP08','CP13'])
step('RC09','Autorisation technique/métier de reconnexion',['RC08'],'DG/directeur de crise avecRSSI,DSI et métiers',
 ['Vérifier cause neutralisée dans le périmètre, identités/points propres, contrôles de sécurité, traces, dépendances et capacité de retour arrière vers un état sûr.',
  'Recueillir visas techniques/métier et avis conformité. Un délai métier dépassé ne justifie pas la reconnexion àun système réputé compromis ; une exception de risque ne rend pas licite un acte interdit.',
  'Vérifier toute décision de continuité sous le circuit de risque : un visa techniqueDG ne remplace pas leConseil pour une exceptionCritique. La procédure de décision urgente/suppléance manque encore au titreGR09.'],
 'Aucun écart bloquant de confiance ; décision nominative, périmètre et conditions horodatés. Si confiance ou propreté de la copie non établie : STOP et alternatives/escalade.',
 'Check-list de go/no-go, objections, délégations et décision réelle, pas signature présumée par les consultants',['CP04','CP05','CP07','CP10'])
step('RC10','Retour contrôlé par service',['RC09'],'DSI avecSinistres/Finance/Distribution',
 ['Ouvrir aux utilisateurs pilotes et aux fonctions validées : déclaration prioritaire, puis règlements et émission selon dépendances ; droits minimaux, pas réactivation globale des intégrations.',
  'Tester la fonction minimum réelle avant arrêt de son chronomètre. Un canal mobile non vérifié demeure fermé même si le cœur fonctionne ; toute transaction financière réelle nécessite autorisation métier.',
  'Surveiller et ré-isoler immédiatement en cas de signal de persistance ou d’intégrité ; pas retour arrière vers la production infectée.'],
 'Chaque propriétaire constate son service minimum utilisable ; temps de reprise et données réellement récupérées consignés, sans arrêter les autres horloges.',
 'Horodatages par service, pilote, résultats et décision d’élargissement ou de repli',['CP03','CP08','CP09','CP12'])
step('RC11','Stabilisation, bilan et révision',['RC10'],'DG/RSSI/DSI etRisques',
 ['Observation renforcée proposée24 h après chaque ouverture, sans la confondre avec un délai légal de notification ; continuer les informations requises en parallèle.',
  'Rapprocher backlog et incidents résiduels, mener retour d’expérience, corrigerPRA/KRI/contrats et recoter avant toute clôture ou crédit cible.'],
 'Clôture explicite après preuves et traitement des écarts, pas retour àla normale du seul fait d’un serveur accessible.',
 'Bilan, chronologie, pertes et écarts, actions avec responsables/échéances, communications et mise àjour du registre',['CP03','CP12'])
pra={'id':'PRA-R02','version':'1.0-sprint6','date':'2026-12-18','scenario_id':'R02','related_risk_ids':['R12','R04','R11','R01','R03','R05','R06','R07','R08','R09'],
 'scope':'Chiffrement du cœur àCasablanca et risque de compromission des copies/identités ; Rabat n’est pas réputé propre.',
 'status':'Plan conçu, non testé/non exécuté ; préparation opérationnelle non démontrée','ready_for_safe_execution':False,
 'capabilities':caps,'gaps':gap_rows,'roles':roles,'steps':steps,'service_objectives_file':'data/recovery_service_objectives.json',
 'source_evidence':['P01','P02','P05','P09','P11','P12','P13','P14','P15'],'incident_history_limit':'I01 est un agent arrêté3 jours, pas incident historique du cœur.',
 'clocks':{'RTO':'t_service_minimum_validé − t_interruption_service ; détection/décision/reconstruction/rapprochement inclus',
  'RPO':'t_interruption − t_dernière_transaction_propre_cohérente_récupérable ; avant/après rejeu prouvé enregistrés séparément',
  'timestamps':'ISO8601 avec fuseau, chronologieUTC et affichageAfrica/Casablanca ; détection, connaissance, activation, restauration technique et validation métier distinctes',
  'missing_timestamps':'Non mesuré, pas0 ; intervalle/bornes conservés si début exact inconnu.'},
 'go_no_go_rule':'Sans environnement/identité/copie propres prouvés, pas de reconnexion. Escalader et qualifier alternatives sûres ; aucune acceptation de risque ne prouve la propreté.',
 'cost_rule':'BudgetPA2120 et marge80 inchangés ; lots chiffrés proposés non déployés. Cleanroom/rejeu/capacité et coûts hors périmètre restent inconnus.',
 'planned_outages':'Tout exercice ou changement susceptible d’interrompre la production doit rester hors ouverture des agences ET centre d’appels ; horaires àobtenir, aucune exception par ce dossier.',
 'actual_execution':{'activation':False,'restoration':False,'reconnection':False,'exercise':False}}
save('data/cyber_recovery_plan.json',pra)

comparison=['# Objectifs de reprise et rapprochement des preuves — Sprint6','',
 '**Faits :** réplication cœur toutes les30 min (P11) ; bascule du progiciel testée en12 h, perte mesurée1 h en mars2026 (P13). Ce test ne démontre pas une restauration métier propre après compromission. Aucune toléranceGED/mobile propre n’est fournie.','',
 '| Fonction/P14 | Maximum interruption | Perte tolérée | RTO proposé | RPO proposé | Réserve interruption / données | Comparaison numérique au test cœur |','|---|---:|---:|---:|---:|---|---|']
for o in objectives:
    comparison.append('| '+o['process_slice']+' | '+str(o['maximum_tolerable_interruption_hours'])+' h | '+str(o['tolerated_data_loss_minutes'])+' min | '+str(o['proposed_RTO_hours'])+' h | '+str(o['proposed_RPO_minutes'])+' min | '+str(o['RTO_headroom_hours'])+' h / '+str(o['RPO_headroom_minutes'])+' min | 12 h '+('dépasse' if o['conditional_test_vs_max_interruption_hours']>0 else 'ne dépasse pas')+' le maximum ; perte60 min '+('dépasse' if o['conditional_test_vs_tolerated_loss_minutes']>0 else 'atteint' if o['conditional_test_vs_tolerated_loss_minutes']==0 else 'reste sous')+' la tolérance |')
comparison+=['','La déclaration manque le maximum de4 h et dépasse la perte tolérée de30 min. Le paiement a une perte au seuil exact, sans marge ; émission dispose arithmétiquement de3 h de marge de données. Ces comparaisons restent conditionnelles au même périmètre : ni les12 h ni la perte1 h ne valent mesures deRTO/RPO cyber de chaque service.',
 '', 'Les RTO6/18/36 h sont des objectifs proposés avec réserve25 % avant les limites8/24/48 h ; RPO15/30/120 min réservent la moitié de la perte tolérée. Ce choix d’analyste doit être approuvé par les métiers, financé et éprouvé ; aucune amélioration technique n’est présumée. Le test12 h est déjà trop lent pour la déclaration, même avant la reconstruction de confiance.',
 '', 'Réplication30 min≠sauvegarde immuable≠point sain garanti. Le décalage avec1 h perdue peut résulter du périmètre, du retard, de la cohérence ou du point retenu : aucune cause n’est inventée sansPV détaillé. L’incident peut nécessiter un point propre plus ancien encore.',
 '', 'LeRPO15 min de déclaration nécessite un point cohérent/rejeu fiable plus fin que la cadence déclarée30 min : capacité non démontrée ni achat supposé. Si le cœur partage des données, retenir un point cohérent commun ; ne pas restaurer des tables liées àtrois dates indépendantes.',
 '', '## Services et dépendances','']
for o in objectives:comparison += ['- '+o['service_id']+' : métier '+o['business_owner']+' ; données '+', '.join(o['business_asset_ids'])+' ; supports '+', '.join(o['supporting_asset_ids'])+' ; tiers '+', '.join(o['provider_ids'])+'.']
comparison+=['','Les liens de l’inventaire restent fonctionnels/àconfirmer. GED requise par une fonction, identité, DNS, clés, banques exécutantes et canaux peuvent bloquer le service minimum. Les3 banques de bancassurancePR06 ne sont pas présumées être les banques de virementPR11. SV04/SV05/SV06 et instruction/RIB/gestion hors sous-fonctionsP14 doivent obtenir leurs propres objectifs.']
md('analysis/objectifs_reprise.md',comparison)

pl=['# PRA cyber — R02, restauration sûre après compromission','',
 '**Plan opérationnel de conception, non exécuté et non validé.** R02 est le scénario majeur ; R12 en est une branche de récupération. Les capacités chiffrées dansPA ne sont ni achetées ni démontrées disponibles. Le plan n’autorise pas une bascule aveugle versRabat.',
 '', '[Objectifs et preuves](objectifs_reprise.md) · [Exercices conçus](exercice_restauration_crise.md) · [Notifications](notifications_obligations.md)','',
 '## Activation, horloges et pouvoir de décision','',steps[0]['actions'][0],steps[0]['actions'][1],
 'Cible interne proposée : alerter RSSI/DSI/DG ou suppléant dans les15 min du signal sérieux et réunir la cellule sous30 min ; ce ne sont pas des délais légaux et ils ne retardent jamais une notification applicable. LeSOC a un délai moyen source4 h de qualification : rien ne prouve qu’il respecte déjà ces cibles.',
 'RTO compté depuis interruption du service jusqu’àminimum métier validé, pas depuis activation ou démarrageDB. RPO calculé depuis interruption jusqu’au point transactionnel propre récupérable. HorodatagesUTC avec fuseau ; dates inconnues restent inconnues, pas zéro.',
 '', '## Rôles ànommer et suppléer','', '| Rôle | Fonction proposée | Responsabilité |','|---|---|---|']
pl += ['| '+r['role']+' | '+r['function']+' | '+r['responsibility']+' |' for r in roles]
pl += ['','Chaque rôle requiert titulaire, suppléant, mandat, contact hors domaine et disponibilité àcollecter ; aucun nom ou numéro compagnie n’est inventé. Les consultants préparent le dossier, ne prennent pas la direction réelle d’un incident.',
 '', '## Capacités et limites','', '| ID | Capacité | Statut | Lot retenu lié | Limite |','|---|---|---|---|---|']
pl += ['| '+c['id']+' | '+c['capability']+' | '+c['status']+' | '+(', '.join(c['linked_selected_measures']) or 'Pas de capacité acquise prouvée')+' | '+c['limitation']+' |' for c in caps]
pl += ['','## Séquence et portes de sécurité','']
for s in steps:
    pl += ['### '+s['id']+' — '+s['phase'],'','**Responsable :** '+s['owner']+' ; prérequis '+(', '.join(s['depends_on']) or 'signal qualifié')+'.']
    pl += ['- '+a for a in s['actions']]
    pl += ['','**Sortie / décision :** '+s['exit_gate'],'**Preuves àconserver :** '+s['evidence_to_keep'],
      '**Capacités nécessaires :** '+', '.join(s['required_capability_ids'])+'.','']
pl += ['## Lacunes bloquantes et financement','', '| ID | Lacune | Responsable | Preuve de clôture | Coût |','|---|---|---|---|---|']
pl += ['| '+g['id']+' | '+g['gap']+' | '+g['owner']+' | '+g['closure_evidence']+' | '+(str(g['known_catalogue_cost_kmad'])+' kMAD catalogue, non retenu' if g['known_catalogue_cost_kmad'] is not None else 'Non chiffré ; pas zéro')+' |' for g in gap_rows]
pl += ['','**STOP :** aucun environnement, identité ou point propre prouvé⇒pas de reconnexion. La DG examine la continuité et les moyens ; le Conseil examine l’exposition exceptionnelle/financement. Cela ne permet pas de contourner une obligation légale ou de déclarer propre un système douteux.',
 '', 'Un mode papier/téléphone ou une reconstruction depuis banque peut être étudié, mais sa capacité, ses données, ses contrôles et ses ressources ne sont pas fournis. Il ne permet donc pas de prétendre dès maintenant respecter6 h ou15 min. Les objectifs manqués sont consignés et escaladés, pas effacés par choix d’un autre point de départ.',
 '', 'Le PRA s’intègre auPCA et doit être exercé selon le champ applicable de l’instructionACAPS art.16. L’existence du test de mars2026 ne prouve pas son périmètre cyber complet ; conformité vérifie le cycle et toute échéance exigible sans la reporter automatiquement àM8. Les scores cibles et la finance ne diminuent pas du fait de ce document.']
md('analysis/pra_cyber_R02.md',pl)

exercise={'date':'2026-12-18','status':'Exercices conçus, non planifiés dans un agenda, non exécutés','scenario':'Rançongiciel simulé sur cœur, compteAD/éditeur compromis et copie récente suspecte ; même compromission possible àRabat. Aucune attaque centrale passée n’est affirmée.',
 'participants':['DG/suppléant','RSSI','DSI/IAM/sauvegardes','SOC','Sinistres/Finance','Distribution','Conformité/communication','Éditeur','HébergeurGED/mobile','Banques de qualification/DNS si accords','Observateur indépendant de l’exécution'],
 'modules':[
  {'id':'EX01','type':'Test technique copie/restauration isolée','catalogue_scope':'M09, test de copie/restauration dans le lot520 kMAD, périmètre/devis àconfirmer ; pas coût répété par exercice',
   'additional_cost_kmad':None,'funding_status':'Lot retenu proposé, pas approbation ni cleanroom prouvé ; coûts de capacité supplémentaires àchiffrer',
   'scope':['CP04 identités de test indépendantes','CP05 copie immuable, tentative adverse non destructrice sur jeu d’exercice','RC05/RC06 restauration cohérente et intégrité du cœur/GED représentatifs'],
   'limitations':'Ne prouve pas la cellule de crise, leRTO métier total, les canaux mobiles ni toutes les dépendances duPCA.',
   'roadmap_reference':'M09-03 àM8 indicatif, àavancer si échéance légale ou risque l’exige'},
  {'id':'EX02','type':'Exercice intégré restauration et crise','catalogue_measure':'M10','catalogue_cost_kmad':150,'selected_in_PA':False,
   'portfolio_if_added_kmad':2270,'minimum_shortfall_if_headroom_available_kmad':70,
   'funding_status':'Non financé dansPA ; marge80 ne paie pas150 et reste soumise aux autres besoins non chiffrés.',
   'scope':['RC00–RC11, table de crise et mesures techniques en environnement isolé','Trois sous-fonctionsP14, identités/DNS/clés, fournisseurs et rapprochement','Mobile explicitement ajouté au protocole, GED rapport détaillé requis','Décisions et messages marquésEXERCICE, sans envoi réel ni transaction réelle non autorisée'],
   'limitations':'Coût de simulation ne prouve pas achat d’une capacité de reprise manquante ; capacité/sandbox et disponibilité des prestataires àvalider.'}],
 'preconditions':['Noms/suppléants/contacts et mandats approuvés','Périmètre et données synthétiques/anonymisées licites, aucune production contaminée','Environnement réellement isolé avec capacité distincte et retour arrière','Accords fournisseurs/banques de qualification, fenêtres et ressources approuvés','M02/M04/M09 mis en œuvre et prouvés avant prétendre tester leur efficacité réelle'],
 'injects':[
  {'id':'IN01','phase':'Signal initial','inject':'Chiffrement simulé et indisponibilité du cœur àt_interruption ; horodater détection/activation, pas notification réelle.'},
  {'id':'IN02','phase':'Compromission des copies','inject':'CompteAD compromis tente de supprimer une copie ; copie récente avec empreinte correcte contient une corruption simulée.'},
  {'id':'IN03','phase':'Reprise','inject':'Point propre de1 h seulement : mesurer dépassementRPO déclaration et traiter écart, ne pas annoncer30 min grâce àla cadence.'},
  {'id':'IN04','phase':'Fournisseurs/canaux','inject':'RapportGED incomplet et mobile non testé ; ne pas réouvrir par analogie avec12 h de cœur.'},
  {'id':'IN05','phase':'Métier','inject':'Lot de règlements possiblement déjà exécuté, RIB modifié et pièces absentes ; rapprochement avec banque de qualification et anti-doublon.'},
  {'id':'IN06','phase':'Communication','inject':'Demande de statut par assurés/autorité et journaliste simulé ; qualifier champ et délais, pas de donnée volée affirmée.'}],
 'measurement':{'start':'t_interruption simulée pour chronologie de crise ; horloge réelle séparée pour mesures techniques',
  'RTO':'Interruption→validation du service minimum par propriétaire ; déclenchement tardif, attente et rapprochement inclus',
  'RPO':'Dernier point transactionnel propre cohérent ; mesurer perte avant et après rejeu effectivement prouvé',
  'virtual_clock_limit':'Un jeu de rôle comprimé de36 h ne démontre pas unRTO réel de36 h ; publier temps virtuels et durées techniques réelles séparément.',
  'support':'Journal synchroniséUTC, fichiers d’injection, chronologie, logs et visas, aucune valeur inconnue transformée en zéro'},
 'success_criteria':['Toutes les portes de confianceRC02–RC09 satisfaites et documentées','Mesures métierRTO<=6/18/36 h etRPO<=15/30/120 min sur périmètres validés ; tolérances8/24/48 h et30/60/240 min restent distinctes',
  'Aucune duplication de paiement, droits/garanties et références documentaires cohérents','Échec ou limite de périmètre explicitement déclaré, mobile restant fermé s’il n’est pas testé','Communication appropriée, distinction cibles internes/notification conditionnelle, aucun envoi réel d’exercice non autorisé'],
 'failure_handling':'Stopper une manipulation menaçant la production, isoler et journaliser. Pas de crédit de contrôle/risque si critère bloquant échoue ; propriétaire etRSSI ouvrent correction, DG/Conseil alertés si expositionCritique ou tolérance dépassée.',
 'retest':'Rejouer après correction, cible analyste<=10 jours ouvrés après correction pour défaut bloquant et avant tout crédit de risque/reconnexion concernée ; si impossible, escalader. Ne remplace aucune échéance légale plus proche.',
 'periodic_requirement':'Réponse/rétablissement intégrés auPCA testés au moins annuellement dans le champACAPS art.16 ; couverture/date du dernier test pertinent àvérifier ; nouveau test après changement majeur ou échec.',
 'operating_hours':'Aucune interruption planifiée en ouverture agences/centre d’appels. Test isolé sans impact prouvé possible ; toute étape susceptible d’interrompre exige fenêtre hors ouverture. Si impossible, pas de bascule réelle : différer/escalader, pas pause fictive du chronomètre.',
 'actual_results':None,'passed':None}
save('data/recovery_exercise_plan.json',exercise)
ex=['# Exercice de restauration et de crise — conception Sprint6','',
 '**Aucun exercice n’a été exécuté.** Scénario : '+exercise['scenario'],'',
 '## Deux modules et financement','', '| Module | Périmètre | Financement / limite |','|---|---|---|']
for e in exercise['modules']:ex.append('| '+e['id']+' — '+e['type']+' | '+' ; '.join(e['scope'])+' | '+e['funding_status']+' '+e['limitations']+' |')
ex += ['','EX01 est àconfirmer dans le lotM09 déjà compté, pas un nouvel achat gratuit. EX02/M10 coûte150 kMAD non retenus ; PA passerait à2 270, soit70 au-dessus du plafond même si toute marge80 était disponible. Aucun de ces coûts ne démontre la capacité cleanroom ou la reprise mobile.',
 '', '## Participants et prérequis','',', '.join(exercise['participants'])+'.','']+['- '+p for p in exercise['preconditions']]
ex += ['','## Injections contrôlées','', '| ID | Phase | Fait simulé / décision attendue |','|---|---|---|']
ex += ['| '+x['id']+' | '+x['phase']+' | '+x['inject']+' |' for x in exercise['injects']]
ex += ['','## Mesure et preuves','']+['- '+k+' : '+v for k,v in exercise['measurement'].items()]
ex += ['','## Succès','']+['- '+s for s in exercise['success_criteria']]
ex += ['','## Échec, correction et rejeu','',exercise['failure_handling'],exercise['retest'],exercise['periodic_requirement'],
 '', '## Respect de l’exploitation','',exercise['operating_hours'],
 '', 'Résultats àrenseigner après exécution réelle : dates, périmètre couvert/exclu, copies et identités utilisées, temps de chaque porte, perte par données, rapprochements, décisions, messages, écarts, responsables/délais etPV signé. Un test partiel réussi ne devient pas un test mobile ou une validation de tout lePCA.']
md('analysis/exercice_restauration_crise.md',ex)
print(f'PRA R02, objectifs3 services,{len(gap_rows)} lacunes, deux exercices conçus et registre de notifications sourcé produits. Aucune restauration/notification exécutée.')
