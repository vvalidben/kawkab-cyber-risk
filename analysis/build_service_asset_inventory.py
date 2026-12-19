"""Inventaire métier/support et besoins C/I/D proposés, sans score de scénario."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

business=[
 ('B01','Identité et coordonnées des assurés','Distribution',[2,3,3],'Coordonnées privées, identification et continuité des prestations.','03 ; P08 ; I02'),
 ('B02','Contrats, garanties et droits associés','Distribution',[2,3,2],'Exactitude des droits ; consultation interbanque et contrats consultés.','02–04 ; P06 ; I05'),
 ('B03','Dossiers sinistres et pièces, dont contenu santé à confirmer','Sinistres',[3,3,3],'Urgence des prestations ; confidentialité accrue si les pièces contiennent des informations médicales.','03 ; P14'),
 ('B04','Bénéficiaires, RIB et instructions de règlement','Sinistres',[2,3,3],'Détournements avérés ; intégrité déterminante du bénéficiaire.','P03 ; P08 ; I02'),
 ('B05','Déclarations, photos et résultats des contrôles antifraude','Antifraude',[3,3,2],'Préserver les pièces et éviter les conclusions erronées ; sensibilité de certaines pièces à confirmer.','P07 ; I02'),
 ('B06','Corpus documentaire GED : pièces contrats et sinistres','Sinistres, Distribution pour contrats',[3,3,3],'Documents exposés ; disponibilité héritée des services utilisateurs à valider.','P04 ; P11–P13 ; I04')]
support=[
 ('T01','Progiciel contrats/sinistres','logiciel','DSI',[3,3,3],'02–04 ; P05 ; P11–P14'),
 ('T02','Bases assurés et données opérationnelles','stockage technique','DSI',[3,3,3],'04 ; P06'),
 ('T03','Application mobile hébergée dans le cloud','canal technique','DSI',[3,3,3],'03 ; P13 ; I02–I03'),
 ('T04','Portail intermédiaires','canal technique','DSI',[2,3,2],'P02 ; P09 ; I05'),
 ('T05','API bancassurance, passerelle et WAF','interfaces techniques','DSI',[2,3,2],'04 ; P06'),
 ('T06','Plateforme GED cloud','service cloud','DSI',[3,3,3],'03–04 ; P04 ; P11–P13'),
 ('T07','IAM, annuaire et authentification','identité technique','DSI',[3,3,3],'04 ; P02 ; P12'),
 ('T08','DNS, réseau et interconnexion des sites/services','infrastructure','DSI',[2,3,3],'04'),
 ('T09','Site de production de Casablanca','site','DSI',[3,3,3],'03'),
 ('T10','Site de secours de Rabat','site','DSI',[3,3,3],'03 ; P11 ; P13'),
 ('T11','Chaîne de réplication du progiciel','mécanisme de support','DSI',[3,3,3],'P11'),
 ('T12','Copies et outils de sauvegarde/restauration','mécanisme de support','DSI',[3,3,3],'P11–P13'),
 ('T13','Administration cloud et privilèges','accès privilégiés','DSI',[3,3,3],'P12'),
 ('T14','Accès éditeur et prestataires','accès distant','DSI',[3,3,3],'04 ; P05'),
 ('T15','Postes compagnie et serveurs','parc technique','DSI',[3,3,3],'P01 ; P05'),
 ('T16','Postes agents hors domaine','parc externe','Distribution, agent pour exploitation',[2,3,2],'P01–P02 ; I01'),
 ('T17','Outils et accès du centre d’appels','support externalisé','DSI, Distribution pour contrat',[2,3,3],'P08 ; I02'),
 ('T18','SOC, journaux et traces de sécurité','supervision','RSSI',[2,3,3],'04 ; P09'),
 ('T19','Service SMS OTP','dépendance d’authentification','DSI',[3,3,3],'04'),
 ('T20','Procédures de crise et de reprise, contacts','support organisationnel','Risques, DSI et RSSI',[2,3,3],'P15'),
 ('T21','EDR et moyens de gestion des correctifs','contrôles techniques','RSSI, DSI pour exploitation',[2,3,3],'P01 ; P05')]
providers=[
 ('PR01','DSI/exploitation compagnie','interne','Établi, périmètre à détailler','03'),
 ('PR02','Éditeur du progiciel','externe','Établi, identité/contrat non fournis','03 ; P05'),
 ('PR03','Hébergeur cloud en Europe','externe','Établi ; pays, sous-traitants et localisation des copies inconnus','03 ; P04 ; P11–P13'),
 ('PR04','Centre d’appels à l’étranger','externe','Établi ; pays et sous-traitants inconnus','P08 ; P10'),
 ('PR05','SOC externalisé','externe','Établi ; journaux cloud/portail hors intégration','03 ; P09'),
 ('PR06','Trois banques partenaires','partenaires','Établi ; noms et contrats inconnus','03 ; P06'),
 ('PR07','Agents et courtiers','partenaires','420 intermédiaires ; postes non gérés par la compagnie','03 ; P01–P02'),
 ('PR08','Experts','externe','Bloc du schéma ; responsabilités et flux non détaillés','04'),
 ('PR09','Fournisseurs de connectivité/DNS','dépendance à identifier','Dépendance réseau/DNS citée ; prestataires exacts non fournis','04'),
 ('PR10','Fournisseur SMS OTP','dépendance à identifier','Service cité ; fournisseur et périmètre inconnus','04')]
providers.append(('PR11','Banques exécutant les virements','dépendance à identifier','Règlements par virement établis ; établissements exécutants inconnus, pas présumés identiques aux trois partenaires bancassurance','03 ; I02'))
services=[
 {'id':'SV01','name':'Déclarer et instruire les sinistres','owner':'Direction sinistres','business_assets':['B01','B02','B03','B06'],'support_assets':['T01','T02','T03','T06','T07','T08','T09','T10','T11','T12','T15','T17','T18','T20','T21'],'providers':['PR01','PR02','PR03','PR04','PR05','PR07','PR08','PR09'],'cia':[3,3,3],'maximum_interruption_hours':8,'tolerated_data_loss_minutes':30,'tolerance_status':'Déclarée P14, validation formelle non fournie','source':'03 ; P11–P15','rationale':'Prestations urgentes et pièces ; niveau C3 conditionné notamment au contenu santé. Les canaux exacts de déclaration et modes dégradés restent à confirmer.'},
 {'id':'SV02','name':'Modifier les coordonnées de paiement et régler les sinistres','owner':'Direction sinistres','business_assets':['B01','B03','B04'],'support_assets':['T01','T02','T03','T07','T08','T09','T10','T11','T12','T13','T15','T17','T18','T19','T20','T21'],'providers':['PR01','PR02','PR03','PR04','PR05','PR09','PR10'],'cia':[2,3,3],'maximum_interruption_hours':24,'tolerated_data_loss_minutes':60,'tolerance_status':'Déclarée P14, validation formelle non fournie','source':'P03 ; P08 ; P14 ; I02','rationale':'Perte nette et détournements avérés ; intégrité du RIB et du bénéficiaire déterminante. L’intervention précise des banques et de SMS OTP dans ce processus n’est pas établie ; dépendance à confirmer, sans crédit de contrôle.'},
 {'id':'SV03','name':'Émettre, gérer et consulter les contrats','owner':'Direction distribution','business_assets':['B01','B02','B06'],'support_assets':['T01','T02','T03','T04','T05','T06','T07','T08','T09','T10','T11','T12','T14','T15','T16','T18','T21'],'providers':['PR01','PR02','PR03','PR05','PR06','PR07','PR09'],'cia':[2,3,2],'maximum_interruption_hours':48,'tolerated_data_loss_minutes':240,'tolerance_status':'P14 couvre émission ; tolérances gestion/consultation à confirmer','source':'02–04 ; P02 ; P06 ; P14 ; I05','rationale':'Exactitude des droits et cloisonnement des partenaires. La borne de 48 h n’est pas étendue comme fait à chaque fonction du canal.'},
 {'id':'SV04','name':'Servir la relation assurés et intermédiaires par les canaux','owner':'Direction distribution','business_assets':['B01','B02','B03','B04'],'support_assets':['T03','T04','T05','T07','T08','T16','T17','T18','T19','T20'],'providers':['PR03','PR04','PR05','PR06','PR07','PR08','PR09','PR10'],'cia':[3,3,3],'maximum_interruption_hours':None,'tolerated_data_loss_minutes':None,'tolerance_status':'Aucune tolérance spécifique ; besoin D3 proposé par dépendance aux services urgents','source':'03–04 ; P08 ; P09 ; I02–I03','rationale':'Point d’entrée et mises à jour ; criticité variable par fonction. Les modifications RIB restent rattachées à SV02 pour éviter de compter deux dommages.'},
 {'id':'SV05','name':'Mettre à disposition les pièces des dossiers et contrats','owner':'Direction sinistres ; distribution pour les pièces contractuelles','business_assets':['B03','B06'],'support_assets':['T02','T06','T07','T08','T12','T13','T18','T20'],'providers':['PR01','PR03','PR05','PR09'],'cia':[3,3,3],'maximum_interruption_hours':None,'tolerated_data_loss_minutes':None,'tolerance_status':'Héritage des besoins des services utilisateurs à valider, pas de nouveau RTO/RPO factuel','source':'P04 ; P11–P13 ; I04','rationale':'Pièces probantes et exposition de documents ; dépendance exacte des chaînes de règlement à confirmer.'},
 {'id':'SV06','name':'Contrôler et investiguer la fraude exploitant le SI','owner':'Direction antifraude','business_assets':['B03','B04','B05'],'support_assets':['T01','T02','T06','T07','T15','T18','T20'],'providers':['PR01','PR02','PR03','PR05','PR07','PR08'],'cia':[3,3,2],'maximum_interruption_hours':None,'tolerated_data_loss_minutes':None,'tolerance_status':'Non chiffrée ; délai du contrôle avant paiement à faire préciser','source':'P03 ; P07 ; I02','rationale':'Fiabilité du contrôle et des pièces ; données potentiellement sensibles, confirmations de fraude séparées des soupçons.'}]
data={'version':'1.0','date':'2026-12-18','case_cutoff':'2026-11-30',
      'status':'Besoins, regroupements et propriétaires proposés par les analystes, à valider ; pas de cotation de scénario.',
      'business_assets':[{'id':i,'name':n,'business_owner':o,'cia_needs':dict(zip('CID',cia)),'rationale':r,'source':s} for i,n,o,cia,r,s in business],
      'support_assets':[{'id':i,'name':n,'type':typ,'technical_or_support_owner':o,'cia_needs':dict(zip('CID',cia)),'source':s,'basis':'Besoin proposé par héritage maximal et sensibilité du support ; ne décrit pas un contrôle déjà efficace.'} for i,n,typ,o,cia,s in support],
      'providers':[{'id':i,'name':n,'type':t,'status':st,'source':s} for i,n,t,st,s in providers],
      'services':services,
      'mapping_limit':'Cartographie fonctionnelle H22, pas inventaire de configuration ni preuve de chaque flux. Les supports listés sont des dépendances établies ou à confirmer selon la justification ; aucune liaison fine n’est déclarée auditée.'}
# A mixed information corpus is classified conservatively until narrower views
# and permissions are confirmed. This is a proposed need, never a claim of access.
for service in services:
    if service['id']=='SV01':
        service['tolerance_status']='P14 couvre la déclaration ; instruction à confirmer, validation formelle non fournie'
    if service['id']=='SV02':
        service['tolerance_status']='P14 couvre les règlements ; délai propre aux modifications RIB à confirmer'
    if service['id'] in ('SV02','SV03'):
        service['cia'][0]=3
        service['rationale'] += ' C3 proposé par prudence pour les pièces/corpus associés ; C2 ne serait retenu pour une vue limitée qu’après confirmation de la séparation et du contenu effectivement accessible.'
    if service['id']=='SV02':service['providers'].append('PR11')
for asset in data['support_assets']:
    if asset['id'] in ('T04','T05','T16','T17'):
        asset['cia_needs']['C']=3
        asset['basis'] += ' C3 prudent sur le périmètre informationnel candidat ; affiner si la vue limitée sans contenu sensible est prouvée.'
documented={('SV01','T01'),('SV02','T01'),('SV02','T03'),('SV02','T17'),('SV03','T01'),('SV03','T04'),('SV03','T05'),('SV05','T06')}
for service in services:
    service['support_links']=[{'asset_id':ident,
       'evidence_status':'documenté fonctionnellement' if (service['id'],ident) in documented else 'inférence fonctionnelle à confirmer',
       'basis':service['source'],'critical_path_validated':False} for ident in service['support_assets']]
    service['cia_status']='Besoin proposé, pas capacité technique mesurée ni score de risque'
(ROOT/'data/service_asset_inventory.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Inventaire des services et actifs — version 1.0','',
       '18 décembre 2026, état du cas au 30 novembre 2026. Regroupements et besoins proposés H22 ; inventaire métier fonctionnel, pas CMDB auditée. Les noms de fournisseurs restent génériques, conformément à l’énoncé. Aucun score R01–R12.','',
       '## Besoins C/I/D, échelle distincte des impacts de risque','',
       '| Niveau de besoin | Confidentialité C | Intégrité I | Disponibilité D |','|---|---|---|---|',
       '| 1, standard | Information destinée à une diffusion maîtrisée peu sensible | Correction simple avant effet métier | Interruption tolérable au-delà de 72 h, à valider |',
       '| 2, élevé | Données personnelles/contractuelles à accès restreint | Exactitude requise, rapprochement/correction encadrés | Besoin de reprise entre plus de 24 h et 72 h, ou support non urgent |',
       '| 3, critique | Santé, secrets ou corpus dont exposition causerait un dommage grave | Droits, paiement, preuve ou administration dont altération est déterminante | Service à tolérance déclarée ≤24 h, ou dépendance nécessaire à sa reprise |','',
       'Ces niveaux 1–3 représentent des **besoins de protection**. Ils ne sont ni les impacts I1–I5 de la méthode, ni des scores de risque, ni une preuve d’efficacité. Les notes sont proposées, avec justification ; aucune disponibilité mesurée n’en découle. Les services sans durée chiffrée restent sans RTO/RPO inventé.','',
       '## Chaînes métier → information → supports → dépendances','',
       '| Service / propriétaire proposé | Actifs informationnels métier | Supports | Fournisseurs/dépendances | C/I/D proposé | Tolérance connue |','|---|---|---|---|---|---|']
for s in services:
    tol=f"{s['maximum_interruption_hours']} h / perte {s['tolerated_data_loss_minutes']} min" if s['maximum_interruption_hours'] is not None else 'Non chiffrée'
    lines += [f"| {s['id']} {s['name']} — {s['owner']} | {', '.join(s['business_assets'])} | {', '.join(s['support_assets'])} | {', '.join(s['providers'])} | {'/'.join(map(str,s['cia']))} | {tol} ; {s['tolerance_status']} |"]
lines += ['', 'Les services se recouvrent fonctionnellement : SV04 est un canal, SV05 un service documentaire transversal et SV06 un contrôle métier. Un même événement peut toucher plusieurs services ; cela ne crée pas plusieurs pertes à additionner. Le propriétaire principal du scénario sera choisi selon la conséquence métier dominante.','', '### Justifications et limites par service','']
for s in services:
    lines += [f"- **{s['id']}**, source {s['source']} : {s['rationale']}"]
lines += ['', '## Actifs métier et informationnels','',
          '| ID | Actif | Propriétaire proposé | C/I/D | Justification | Source |','|---|---|---|---|---|---|']
for a in data['business_assets']:
    lines += [f"| {a['id']} | {a['name']} | {a['business_owner']} | {'/'.join(map(str,a['cia_needs'].values()))} | {a['rationale']} | {a['source']} |"]
lines += ['', 'B06 peut contenir des exemplaires des informations B02/B03 ; ce découpage logique ne permet pas de sommer des populations. La présence de pièces médicales précises n’est pas établie ; la classification C3 est prudente et devra être confirmée sur le contenu réel.','',
          '## Supports techniques et organisationnels, séparés des actifs métier','',
          '| ID | Support / type | Propriétaire de support proposé | C/I/D | Source |','|---|---|---|---|---|']
for a in data['support_assets']:
    lines += [f"| {a['id']} | {a['name']} — {a['type']} | {a['technical_or_support_owner']} | {'/'.join(map(str,a['cia_needs'].values()))} | {a['source']} |"]
lines += ['', 'T20 est explicitement organisationnel ; les autres T sont techniques. Les notes de parc sont des besoins maximaux pour les sous-ensembles critiques, pas une classification identique de chaque poste. Les notes de support doivent être affinées lorsque les flux et segments réels sont connus. T19 est une dépendance mentionnée dans le schéma : aucune MFA généralisée n’est déduite de sa présence.', '',
          '**Règle d’héritage :** un support nécessaire à plusieurs services reçoit au moins le besoin maximal de ceux qu’il supporte effectivement. Vérifier l’accès aux informations pour C, la capacité d’altération pour I, et la dépendance de service pour D ; ne pas propager un niveau par simple proximité graphique. Les listes de correspondance incluent des liens à confirmer et ne suffisent pas seules à prouver cette nécessité. Pour un support partagé, conserver les besoins détaillés par service et le maximum critique, sans moyenne.', '',
          '## Fournisseurs et dépendances','', '| ID | Acteur | Nature | Établi / incertitude | Source |','|---|---|---|---|---|']
for p in data['providers']:
    lines += [f"| {p['id']} | {p['name']} | {p['type']} | {p['status']} | {p['source']} |"]
lines += ['', '## Validation à obtenir','',
          '- Métiers : tolérances, modes dégradés, priorités urgentes et validation des besoins.',
          '- DSI : systèmes, flux, sites, copies, comptes et rôle précis des banques/OTP ; qualifier chaque lien comme établi ou confirmé.',
          '- RSSI/SOC : couverture effective des contrôles et traces ; aucune note C/I/D ne vaut preuve de contrôle.',
          '- Conformité : catégories de données, pays, sous-traitants, formalités et classification légale conditionnelle.',
          '- Risques et DG : validation des propriétaires et de la couverture, puis arbitrage des dépendances partagées.']
(ROOT/'analysis/inventaire_services_actifs.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"Inventaire : {len(services)} services, {len(business)} actifs métier, {len(support)} supports et {len(providers)} acteurs/dépendances.")
