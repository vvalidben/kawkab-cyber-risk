"""Sprint 3 : scénarios et hypothèses explicites ; applique les critères v1 inchangés."""
import json
import re
from pathlib import Path
from risk_criteria import DIMENSIONS, BANDS, likelihood_level, assess

ROOT=Path(__file__).resolve().parents[1]
def read(name): return json.loads((ROOT/name).read_text(encoding='utf-8-sig'))
def save(name,obj): (ROOT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def markdown(name,lines):
    # Ces textes ne contiennent pas de chemins numériques ; les IDs restent intacts.
    text='\n'.join(lines)+'\n'
    text=re.sub(r'\b((?:AR|R|P|I)\d{2})(?=\d)',r'\1 ',text)
    text=re.sub(r'(?<=[a-zà-ÿ])(?=\d)|(?<=\d)(?=[A-Za-zÀ-ÿ])',' ',text)
    text=re.sub(r'(?<=[a-zà-ÿ])(?=(?:AR|R|P|I)\d{2}|[ABCVI]\b)',' ',text)
    text=text.replace('deCritique','de Critique').replace('àÉlevé','à Élevé').replace('bandeÉlevé','bande Élevé')
    text=text.replace('acceptatable','acceptable').replace('confianceC','confiance C').replace('confianceB','confiance B')
    (ROOT/name).write_text(text,encoding='utf-8')
evidence={x['id']:x for x in read('data/audit_evidence.json')+read('data/incidents.json')}
controls=read('data/existing_controls.json')['controls']

# Les nombres ci-dessous sont des hypothèses de travail, jamais des taux observés.
R=[]
def scenario(id,title,services,business,support,providers,owner,threat,event,condition,path,consequence,ps,incidents,legal,unit,boundary,prob,vrationale,dimensions,impact_basis,assumptions,verification,**kw):
    R.append(dict(id=id,title=title,business_process=services,service_ids=services,business_asset_ids=business,
      supporting_asset_ids=support,provider_ids=providers,business_risk_owner={'proposed_function':owner,'approval_status':'Proposé ; titulaire et délégation à confirmer','technical_support':'DSI/RSSI ; ne vaut pas acceptation métier'},
      threat_source=threat,threat_event=event,enabling_condition=condition,attack_failure_path=path,business_consequence=consequence,
      evidence_ids=ps,incident_links=incidents,incident_ids=list(incidents),legal_obligation_ids=legal,
      loss_unit=unit,scenario_boundary=boundary,probabilities=prob,likelihood_rationale=vrationale,
      impact_dimensions=dimensions,impact_basis=impact_basis,assumptions=assumptions,validation_required=verification,**kw))

scenario('R01','Consultation illicite par un compte intermédiaire compromis',
 ['SV03','SV04'],['B01','B02'],['T04','T07','T16','T18'],['PR07','PR05'],'Distribution',
 'Cybercriminel obtenant les secrets d’un agent général ou courtier',
 'Ouverture d’une session usurpée et lecture non autorisée de contrats',
 'Mot de passe seul sur portail ; 140 comptes partagés ; journalisation portail hors SOC. Le poste agent n’est pas géré par Kawkab.',
 ['Vol ou réutilisation d’un secret sur poste agent (voie hypothétique)','Authentification au portail sous identité d’un intermédiaire','Consultation d’un lot de contrats accessible à ce compte','Atteinte à la confidentialité et aux droits des assurés'],
 'Divulgation de données contractuelles et réponse aux personnes ; la modification de RIB et l’API bancaire relèvent d’autres scénarios.',
 ['P01','P02','P09'],{'I05':'Direct : un compte confirmé compromis, 300 contrats consultés ; quatre signalements ne sont pas quatre compromissions.'},['J01','J08','J10'],
 'Une session malveillante ou campagne liée, personnes distinctes dédupliquées',
 'R01 = authentification intermédiaire usurpée. R06 = utilisateur bancaire authentifié outrepassant son périmètre. Si un même accès détourne aussi un paiement, un seul dossier de perte lié à R05.',
 {'inherent':[.50,.85,.99],'current':[.20,.60,.95]},
 {'inherent':'Sans barrière d’authentification créditée, hypothèse élevée 85 % sur un an dans ce réseau de 420 intermédiaires ; I05 motive le scénario, pas ce taux.',
  'current':'Un secret reste nécessaire : crédit limité et hypothétique de cette barrière, ramenant le point central à 60 %. Comptes partagés, absence de MFA portail et I05 empêchent un crédit fort. Borne haute 95 % conserve V5.'},
 [(1,1,2),(1,3,3),(2,3,4),(1,1,1),(2,3,3),(2,3,4)],
 ['Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut2).',
  'Coût par épisode supposé 300–800 kMAD de réponse F03, central500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur.',
  'Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes.',
  'Lecture seule dans cette frontière, pas modification de droits.',
  'De l’écart interne à une atteinte substantielle aux droits, niveau3 conditionnel ; aucune amende présumée.',
  'Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés.'],
 ['AR01 : taille future du lot et nombre de personnes inconnus ; 100/300/3 000 sont des cas de travail.',
  'AR01 : probabilités proposées par jugement, sans mesure de taux ; réduction du point central par mot de passe à valider.'],
 ['Personnes distinctes et contenu des 300 contrats I05','Droits et journaux des comptes partagés','Tests d’authentification et couverture réelle des agents'])

scenario('R02','Rançongiciel sur le cœur métier à Casablanca',
 ['SV01','SV02','SV03'],['B02','B03','B04'],['T01','T02','T07','T09','T10','T11','T12','T15','T18','T20','T21'],['PR01','PR02','PR05'],'Sinistres ; coordination DG des services partagés',
 'Groupe criminel de rançongiciel', 'Chiffrement des systèmes de production supportant le cœur métier',
 'Couverture EDR partielle, accès et correctifs à qualifier ; copies et identité d’administration peuvent partager la compromission.',
 ['Compromission d’un poste ou identifiant (vecteur non établi)','Accès et propagation hypothétiques vers le cœur','Chiffrement/arrêt du cœur et des traitements dépendants','Reprise de confiance lente ou impossible si branche R12 activée'],
 'Arrêt des déclarations, paiements et émission, pertes d’exploitation et reconstruction. L’exfiltration n’est pas ajoutée automatiquement.',
 ['P01','P02','P05','P09','P11','P12','P13','P14','P15'],{'I01':'Analogie limitée : rançongiciel chez un agent, agence trois jours ; portail non atteint, aucune panne centrale ni fréquence centrale démontrée.'},['J01','J05','J07','J08','J09','J10'],
 'Un épisode central de chiffrement et sa reprise, incluant éventuelle défaillance de récupération R12',
 'Déclencheur chiffrement R02 ; crash non chiffrant lié à correctif R04 ; panne fournisseur R11. Une seule perte de cœur par épisode, même si plusieurs causes ou R12.',
 {'inherent':[.10,.35,.70],'current':[.10,.35,.70]},
 {'inherent':'35 % de travail ; vecteurs plausibles mais aucune fréquence centrale disponible. I01 ne permet pas d’extrapoler une attaque centrale annuelle.',
  'current':'EDR, MFA VPN et SOC sont reconnus, mais couverture et efficacité sur cette chaîne non démontrées. Même V3 central et bornes ; aucune remise numérique automatique.'},
 [(4,5,5),(3,5,5),(1,1,2),(2,3,4),(2,3,4),(2,3,4)],
 ['Durée centrale48 h, tolérance déclarations8 h P14 : ratio6 →5 ; bas12 h →4, haut96 h →5. Le test12 h P13 n’est pas un engagement de reprise cyber.',
  'Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade.',
  'Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne2.',
  'Reconstruction et transactions en attente, central3 ; lot non réconciliable au haut4. Perte irrécouvrable systémique non présumée.',
  'Conséquence réglementaire conditionnelle jusqu’au contrôle matériel4 ; pas de sanction certaine.',
  'Communauté régionale au central, publicité nationale au haut ; durées hypothétiques.'],
 ['AR02 : durées12/48/96 h sont des cas de gravité, pas PV de reprise ni RTO validés.',
  'AR02 : probabilités de travail10/35/70 % ; absence de preuve d’effet ne signifie pas absence de tout effet.'],
 ['Chemins de propagation, efficacité EDR et comptes privilégiés','Test de restauration propre sous identité isolée','Durées, modes dégradés et pertes nettes sans chevauchement'])

scenario('R03','Altération de garanties via un accès privilégié éditeur',
 ['SV03'],['B02'],['T01','T02','T07','T14','T18'],['PR02','PR01','PR05'],'Distribution',
 'Prestataire malveillant ou attaquant contrôlant son compte partagé', 'Modification clandestine de contrats ou garanties par l’accès éditeur',
 'Compte éditeur partagé P05, traçabilité individuelle insuffisante ; privilèges d’écriture effectifs à confirmer.',
 ['Compromission ou abus de l’accès éditeur','Session privilégiée partagée supposée capable d’écrire','Modification d’un lot de garanties sans attribution fiable','Droits erronés, litiges et travail de rapprochement'],
 'Erreurs de couverture et droits contractuels ; atteinte à l’intégrité indépendante d’un chiffrement ou d’un détournement de RIB.',
 ['P05','P09'],{},['J01','J05','J06','J08','J11'],
 'Une campagne d’altération liée et son lot de contrats',
 'R03 = abus de privilège avec altération non chiffrante. Un rançongiciel lancé par le même compte est R02, pas une seconde perte R03.',
 {'inherent':[.10,.35,.70],'current':[.10,.35,.70]},
 {'inherent':'35 % de travail, faute de fréquence d’abus ou de cartographie des droits ; scénario suppose l’écriture possible.',
  'current':'Scan des correctifs, SOC et séparation de directions ne prouvent ni PAM ni double contrôle des écritures. Valeurs inchangées ; risque à reconfigurer si l’éditeur ne peut pas écrire.'},
 [(1,2,3),(2,3,4),(1,2,3),(3,4,4),(2,3,4),(2,3,4)],
 ['Interruption de l’émission hypothétique8 h sur48 h →2 ; haut48 h sur48 h →3.',
  'Réponse et correction supposées500 kMAD →3 ; bas100, haut1 500. Aucun tarif de fraude RIB transposé.',
  'Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut.',
  'Lot hypothétique101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté.',
  'Atteinte substantielle aux obligations et droits au central ; conséquence4 seulement conditionnelle.',
  'Litiges limités au central communauté30 jours, haut national ; hypothèses à valider.'],
 ['AR03 : accès éditeur capable d’écriture supposé ; 2 000 enregistrements centraux, non observés.',
  'AR03 : probabilités et coût de rapprochement non calibrés.'],
 ['Matrice des privilèges éditeur et sessions nominatives','Rapprochements détectant les modifications de garanties','Volumes de contrats modifiables par session'])

scenario('R04','Panne du cœur par exploitation d’un correctif critique en retard',
 ['SV01','SV02','SV03'],['B02','B03','B04'],['T01','T02','T09','T10','T11','T18','T21'],['PR01','PR02','PR05'],'Sinistres ; coordination DG des services partagés',
 'Attaquant exploitant une vulnérabilité logicielle critique', 'Déni de service logiciel ou crash du cœur sans chiffrement',
 '41 correctifs critiques en retard dont huit cœur ; CVE, exposition et exploitabilité non fournies ; responsabilité éditeur ne prouve pas résolution.',
 ['Atteinte d’une interface vulnérable supposée accessible','Exploitation d’un défaut critique non corrigé','Crash/dégradation du cœur ; même défaut possible sur secours','Interruption des traitements métier au-delà des tolérances'],
 'Indisponibilité des traitements centraux et réconciliation des opérations interrompues.',
 ['P01','P05','P09','P11','P13','P14'],{},['J01','J08','J09','J11'],
 'Un épisode de crash central attribuable à une exploitation non chiffrante',
 'Si l’exploitation sert un rançongiciel, attribuer l’épisode final à R02 et R04 devient facteur causal ; aucune addition des heures du même cœur.',
 {'inherent':[.10,.35,.70],'current':[.10,.35,.70]},
 {'inherent':'35 % de travail ; criticité et retard ne prouvent pas atteignabilité ni exploit connu. Fourchette large, requalification nécessaire après inventaire CVE.',
  'current':'La découverte des retards n’est pas leur correction. EDR/SOC et réplication ne démontrent pas blocage du défaut ou secours exempt. Aucun gain chiffré.'},
 [(3,5,5),(2,4,5),(1,1,1),(1,2,3),(2,3,4),(2,3,4)],
 ['Hypothèses8/24/72 h ; sur déclaration8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule12 h à une vulnérabilité commune.',
  'Repère F02 : 24×120=2 880 kMAD →4 ; bas8×120=960 →3 ; haut72×120=8 640 →5.',
  'Déni de service borné : aucune lecture de données dans cette chaîne.',
  'Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée.',
  'Conséquence de continuité et droits conditionnelle3, pas d’illégalité déjà constatée.',
  'Atteinte à la confiance supposée communauté au central, nationale au haut.'],
 ['AR04 : CVE et exposition inconnues ; retenir l’exploitation comme scénario conditionnel, non comme faille exploitable démontrée.',
  'AR04 : durées8/24/72 h et probabilités10/35/70 % à valider.'],
 ['Liste CVE, preuve de patch et tests de régression','Exposition réelle du cœur et chemins réseau','Défaut commun au secours et capacité de correction en urgence'])
R[-1]['impact_dimensions'][1]=(3,4,5)

scenario('R05','Détournement d’un paiement par changement frauduleux de RIB',
 ['SV02'],['B01','B03','B04'],['T01','T03','T07','T17','T20'],['PR04','PR01','PR11'],'Sinistres',
 'Fraudeur externe, employé ou opérateur de centre d’appels complice/compromis', 'Validation et exécution d’un règlement légitime vers un RIB substitué',
 'Un gestionnaire crée le bénéficiaire et valide seul <=50 kMAD ; centre étranger modifie les RIB ; vérification indépendante non établie.',
 ['Obtention d’une modification de RIB via centre, mobile ou autre canal','Enregistrement du bénéficiaire frauduleux','Validation insuffisamment indépendante','Un paiement légitime part au fraudeur, reste à indemniser/récupérer'],
 'Perte nette sur un paiement détourné et contestation de l’assuré ; le dossier assuré peut être légitime.',
 ['P03','P08'],{'I02':'Direct : 14 détournements confirmés, total net520 kMAD ; six centre, cinq mobile, trois inconnus. Une seule population.'},['J01','J05','J06','J08','J11'],
 'Un paiement détourné ; occurrence annuelle = au moins un paiement, non nombre annuel de cas',
 'I02 entier affecté à R05. R10 = faux sinistre payé, non RIB substitué d’un sinistre légitime. Un même versement multi-technique reste une seule perte.',
 {'inherent':[.60,.90,.99],'current':[.60,.90,.99]},
 {'inherent':'Hypothèse90 % de répétition d’au moins un paiement sur l’horizon ; 14 cas historiques motivent V5 sans convertir14 en probabilité ou ARO future.',
  'current':'Répétition historique malgré les contrôles ; seuil50 et directions séparées ne démontrent pas séparation effective. V5 conservé, borne basse V4 ; pas de fréquence Poisson imposée.'},
 [(1,1,2),(1,1,1),(1,2,3),(3,3,3),(2,3,3),(1,2,3)],
 ['Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée.',
  'Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de14 cas, jamais perte unique. Le seuil50 n’est pas plafond universel.',
  'Données d’identité/RIB d’une victime, gravité élevée supposée : niveau2 ; haut plusieurs personnes <=100 de gravité élevée →3.',
  'Un paiement non autorisé suffit au niveau3 de la grille, indépendamment de son montant.',
  'Paiement indu et atteinte substantielle aux droits : conséquence3 conditionnelle, non constat juridique d’une infraction de Kawkab.',
  'Litige individuel au central ; campagne liée médiatisée au haut3 sans national présumé.'],
 ['AR05 : unité un paiement ; intervalle15–80 kMAD fourni, pertes annexes non ajoutées.',
  'AR05 : 90 % annuel prospectif proposé ; stabilité du processus et absence de changement post-arrêté supposées.'],
 ['Montants et dates des14 cas, rattachements pour éviter doublons','Flux et habilitations RIB/validation par canal','Vérification indépendante et récupération nette'],current_v_confidence='B',current_i_confidence='B',inherent_i_confidence='B')

scenario('R06','Lecture inter-banques via l’autorisation défaillante des API',
 ['SV03','SV04'],['B01','B02'],['T01','T05','T18'],['PR06','PR01','PR05'],'Distribution',
 'Utilisateur bancaire autorisé dans son périmètre ou détenteur de son jeton', 'Lecture de contrats d’une autre banque par référence d’objet',
 'Test juin2026 : contrôle d’autorisation inter-banques défaillant ; aucun retest de correction fourni.',
 ['Authentification légitime d’un partenaire bancaire','Changement d’identifiant de contrat dans une requête (hypothèse de chemin)','Autorisation de périmètre insuffisante','Lecture hors portefeuille et divulgation à un tiers bancaire'],
 'Exposition de données contractuelles entre partenaires ; aucune modification de paiement présumée.',
 ['P06','P09'],{},['J01','J08','J10'],
 'Une campagne d’accès API liée ; personnes distinctes exposées dédupliquées',
 'Utilisateur API bancaire et défaut d’autorisation objet, distinct du secret portail R01. Le test n’est pas un incident d’exploitation observé.',
 {'inherent':[.20,.60,.90],'current':[.20,.60,.90]},
 {'inherent':'Probabilité centrale60 % proposée : défaut démontré en test, exposition active et utilisateurs effectifs inconnus. Aucun incident réel extrapolé du test.',
  'current':'Test et WAF sont reconnus ; le WAF ne prouve pas l’autorisation métier et aucun retest ne démontre correction. Même V4, forte incertitude sur exploitation annuelle.'},
 [(1,1,2),(1,3,4),(3,4,4),(1,1,1),(2,3,4),(2,3,4)],
 ['Lecture seule, pas interruption au central ; investigation peut perturber au haut2.',
  'Réponse supposée500 kMAD (F03), haut1 500 si extension ; estimation de travail, sans tarif par contrat.',
  '300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue.',
  'Pas écriture dans le scénario borné.',
  'Atteinte aux droits et obligations de sécurité conditionnelle ; portée4 à instruire, sans amende inventée.',
  'Communauté des banques/assurés au central, partenaire perdu ou national au haut4.'],
 ['AR06 : aucune donnée sur volumétrie ni exploitation après test ; cas300/5 000/50 000 distincts proposés.',
  'AR06 : défaut présumé non démontré corrigé, sans prétendre encore exploitable au30/11.'],
 ['Retest complet autorisation et segmentation des portefeuilles','Journaux API et usages réels depuis juin','Nombre de personnes et champs accessibles'])

scenario('R07','Nouvelle exposition publique d’un espace GED cloud',
 ['SV05','SV01'],['B02','B03','B06'],['T06','T13','T18','T12'],['PR03','PR01','PR05'],'Sinistres',
 'Erreur de configuration administrative, puis tiers pouvant accéder publiquement', 'Ouverture accidentelle d’un espace GED sans authentification',
 'Un espace corrigé ; revue trimestrielle prévue mais non prouvée ; journaux cloud non intégrés au SOC.',
 ['Modification erronée d’une permission cloud','Publication d’un espace contenant des pièces','Détection tardive possible','Données personnelles exposées même sans preuve de consultation'],
 'Perte de maîtrise de la confidentialité, vérifications et communication conditionnelle ; consultation effective non affirmée.',
 ['P04','P09','P11','P13','P15'],{'I04':'Direct : même événement que P04, 8 200 documents, environ2 500 assurés,19 jours ; consultation non établie.'},['J01','J02','J03','J08','J10','J11'],
 'Une configuration publique et sa période d’exposition ; personnes distinctes, pas documents',
 'P04 et I04 ne sont pas deux événements. R07 = publication involontaire ; R08 = réutilisation par prestataire étranger. Même document/personne dédupliqué dans un épisode lié.',
 {'inherent':[.35,.65,.90],'current':[.15,.40,.75]},
 {'inherent':'65 % de travail en l’absence des contrôles crédités, motivé par l’épisode observé mais non mesuré par celui-ci.',
  'current':'Crédit étroit de la fermeture prouvée du seul espace : ce chemin connu est fermé ; point de travail40 %, non réduction systémique mesurée. Revue trimestrielle et CSPM non crédités. Haut75 % maintient V4.'},
 [(1,1,2),(1,3,4),(3,4,5),(1,1,1),(2,3,4),(2,3,4)],
 ['Exposition sans panne au central ; investigation/restriction limitée possible.',
  'Réponse centrale500 kMAD de travail, haut1 500. F05 par dossier non appliqué aux8 200 documents ou2 500 personnes faute de dénominateur.',
  'Bas300 ordinaires →3 ; central2 500 personnes de gravité élevée supposée →4 ; haut20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis.',
  'Exposition en lecture ; aucune altération présumée.',
  'Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit.',
  'Réaction communauté au central, nationale au haut ; durées non observées.'],
 ['AR07 : magnitude centrale représentative de I04, non identité document/personne ; sensibilité santé à confirmer.',
  'AR07 : crédit V4→V3 provisoire de la correction localisée, confianceC ; borne haute sans bénéfice de classe V.'],
 ['Preuve de correction et inventaire complet des espaces','Logs d’accès aux19 jours et personnes distinctes','Rapports de revue cloud et nature santé des pièces'])

scenario('R08','Réutilisation indue de données par le centre d’appels étranger',
 ['SV04','SV02'],['B01','B04'],['T17','T07'],['PR04','PR01'],'Distribution ; Sinistres associé pour les données RIB',
 'Opérateur du centre étranger ou sous-traitant ultérieur non autorisé', 'Copie puis réutilisation/divulgation de coordonnées et RIB hors instructions',
 'Accès RIB au centre et absence de clause d’audit sécurité rapportés ; pays, flux et preuve d’autorisation du transfert manquants.',
 ['Accès de travail légitime à des données d’assurés','Extraction ou copie non autorisée','Réutilisation ou communication à un autre destinataire','Atteinte aux personnes et contrôle contractuel/juridique du traitement international'],
 'Divulgation et perte de maîtrise des données traitées hors du pays, indépendamment d’un paiement frauduleux.',
 ['P08','P10','P15'],{},['J01','J02','J03','J04','J10','J11'],
 'Une campagne de réutilisation liée et ses personnes distinctes',
 'La localisation étrangère n’est pas à elle seule une illégalité. I02 appartient à R05 et ne prouve pas une fuite chez le centre. Un même abus RIB/fuite donne des composantes d’un épisode, pas deux totaux.',
 {'inherent':[.10,.35,.75],'current':[.10,.35,.75]},
 {'inherent':'35 % de travail faute de données sur habilitations, instructions et abus de données ; ne pas assimiler tout accès étranger à une fuite.',
  'current':'Relation contractuelle et déclarations siège existent, sans preuve de leur couverture des flux. Aucun crédit numérique de clause ou d’audit absent ; V3 inchangé.'},
 [(1,2,3),(1,3,4),(3,4,5),(1,1,2),(2,3,4),(2,3,4)],
 ['Mesures de confinement du centre peuvent perturber le service : cas de travail4 h, repli sans tolérance formelle →2 ; haut8 h →3.',
  'Réponse500 kMAD supposée ; haut1 500. Aucun coût juridique ou sanction chiffrée présumé.',
  '11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté.',
  'Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05.',
  'Conséquence juridique3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis.',
  'Réaction des assurés/partenaires au central, nationale au haut.'],
 ['AR08 : contenu et volume accessibles au centre inconnus ; central500 personnes proposé.',
  'AR08 : garanties, pays et voie légale non établis ; risque opérationnel coté, licéité de la pratique suspendue à vérification.'],
 ['Pays, destinataires, flux et sous-traitants ultérieurs','Autorisation/voie CNDP et formalités couvrant les traitements','Contrats complets, instructions et droit d’audit effectif'],legal_state='unresolved')

scenario('R09','Saturation malveillante du service mobile',
 ['SV04'],['B01','B02','B05'],['T03','T05','T08','T18','T20'],['PR03','PR09','PR05'],'Distribution',
 'Attaquant externe de déni de service', 'Saturation du mobile empêchant l’accès des assurés',
 'Capacité de protection WAF/anti-DDoS non démontrée ; mobile non testé en reprise et signaux cloud hors SOC.',
 ['Afflux malveillant de requêtes','Saturation d’une ressource du canal mobile','Service mobile indisponible malgré un cœur potentiellement disponible','Perte de service digital et pertes nettes non différées'],
 'Indisponibilité d’un canal, sans supposer l’arrêt total des déclarations ou du cœur.',
 ['P09','P13','P14','P15'],{'I03':'Direct : saturation malveillante mobile3 h,45 kMAD observés. Ni panne fournisseur ni preuve de perte30 kMAD/h réalisée.'},['J08','J09','J10'],
 'Un épisode de saturation du canal mobile',
 'R09 = cause malveillante de saturation ; R11 = panne non malveillante du fournisseur. Ne pas ajouter30/h au120/h cœur pour les mêmes opérations.',
 {'inherent':[.20,.60,.90],'current':[.20,.60,.90]},
 {'inherent':'60 % de travail proposé : un événement historique et la dépendance digitale motivent V4, sans fréquence statistique fiable.',
  'current':'WAF nominal et SOC existent, efficacité anti-saturation inconnue. Pas de baisse V ni de durée garantie ; l’incident3 h n’est pas la durée maximale future.'},
 [(2,3,4),(1,2,3),(1,1,1),(1,1,2),(1,2,3),(1,2,3)],
 ['Durées de travail3/6/24 h sur canal sans tolérance dédiée : repli v1 →2/3/4, confianceC. P14 déclaration8 h ne vaut pas RTO mobile.',
  'Repère futur F01 : 6×30=180 kMAD →2 ; bas3×30=90 →1 ; haut24×30=720 →3. Conserver I03 à45 kMAD pour3 h.',
  'Saturation bornée sans divulgation.',
  'Pas altération au central ; possibles soumissions à réconcilier au haut2.',
  'Perturbation limitée au central, conséquence3 éventuelle selon atteinte aux droits.',
  'Réaction limitée <=7 jours au central, élargissement possible au haut3.'],
 ['AR09 : 3/6/24 h sont des durées prospectives ; le futur repère30/h ne réécrit pas la perte45 historique.',
  'AR09 : tolérance du canal et effet des protections inconnus, donc impactC.'],
 ['Capacité anti-DDoS testée et métriques WAF','Modes dégradés et tolérance métier du canal','Composantes réelles des45 kMAD I03'],current_v_confidence='B')

scenario('R10','Indemnisation d’un faux sinistre à partir d’images manipulées',
 ['SV06','SV01','SV02'],['B03','B04','B05'],['T01','T03','T06'],['PR01','PR08'],'Antifraude ; Sinistres responsable du paiement',
 'Déclarant fraudeur utilisant images réemployées ou générées/modifiées', 'Acceptation d’un sinistre auto fictif ou surévalué et paiement indu',
 'Hausse des déclarations suspectes à photos réutilisées/IA ; contrôle par sondage sans taux de couverture ou d’efficacité fourni.',
 ['Soumission d’une image trompeuse','Échantillonnage ne sélectionnant pas le dossier ou examen trompé','Validation métier de la matérialité du faux sinistre','Paiement au bénéficiaire non éligible'],
 'Perte nette sur un faux sinistre accepté ; aucune preuve que les1 900 signalements aient tous été payés ou frauduleux.',
 ['P07'],{},['J05','J06','J08'],
 'Un faux sinistre payé à tort, paiements fractionnés regroupés par dossier',
 'R10 = défaut de preuve du sinistre ; R05 = destination RIB d’une dette légitime. I02 ne calibre pas la fréquence d’images frauduleuses.',
 {'inherent':[.05,.60,.90],'current':[.05,.60,.90]},
 {'inherent':'60 % de travail pour au moins un faux dossier payé dans l’année, hypothèse plausible mais non calibrée face au volume de signalements. Bas5 % révèle l’incertitude sur conversion en paiements.',
  'current':'Contrôle par sondage reconnu ; aucun taux de détection ou paiement empêché n’est fourni. Même V4 central et bornes, sans assimiler1 900 suspects à1 900 pertes.'},
 [(1,1,2),(1,1,3),(1,1,2),(3,3,3),(1,2,3),(1,2,3)],
 ['Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut2.',
  '15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central50 →1. Haut500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type.',
  'Image trompeuse pas nécessairement donnée de victime ; bas/central1, identité réutilisée d’une personne au haut2.',
  'Paiement indu isolé →3, même pour montant<100 kMAD.',
  'Écart et litige2 au central, obligation substantielle3 si conséquences établies.',
  'Litige limité2 au central, médiatisation communautaire3 au haut.'],
 ['AR10 : conversion suspect→fraude→paiement inconnue ; ne pas diviser1 900 par1 350 pour en tirer V.',
  'AR10 : montant central50 kMAD est proxy non spécifique, haut500 pour sensibilité ; quantification différée faute de données.'],
 ['Échantillon de dossiers payés réellement frauduleux','Performance et couverture du contrôle photo','Distribution des montants propres aux faux sinistres'])

scenario('R11','Panne du fournisseur cloud ou d’une dépendance d’accès',
 ['SV04','SV05','SV01'],['B02','B03','B05','B06'],['T03','T06','T08','T12','T18','T20'],['PR03','PR09','PR05'],'Sinistres ; Distribution associée et coordination DG',
 'Défaillance non malveillante du fournisseur cloud ou du DNS/réseau d’accès', 'Indisponibilité du mobile et/ou de la GED malgré un cœur disponible',
 'Dépendance cloud commune à confirmer ; garanties de sauvegarde GED non vérifiées, rapport détaillé de test non joint, mobile non testé.',
 ['Panne du service hébergé ou dépendance d’accès','Indisponibilité des pièces GED et/ou du canal mobile','Repli local impossible ou limité (hypothèse à vérifier)','Retards d’instruction et perte d’accès digital'],
 'Interruption de service hébergé et retards sans supposer une destruction du cœur ou une perte permanente de toutes pièces.',
 ['P09','P11','P13','P14','P15'],{},['J02','J08','J09','J11'],
 'Un épisode fournisseur/dépendance ; GED et mobile impactés ensemble regroupés',
 'La co-panne GED/mobile est une hypothèse de dépendance, pas une topologie vérifiée. Cause distincte de DDoS R09. Pas appliquer120/h cœur à un cœur fonctionnel.',
 {'inherent':[.10,.30,.65],'current':[.10,.30,.65]},
 {'inherent':'30 % de travail faute de SLA, historique fournisseur et diversité des dépendances. Pas d’incident cloud déduit de I03.',
  'current':'Sauvegarde et test GED reconnus sans durée vérifiable ; pas de test mobile. Le test cœur12 h ne borne pas ce fournisseur ; aucune remise V/I automatique.'},
 [(2,4,5),(1,3,4),(1,1,1),(1,2,3),(1,2,3),(1,3,4)],
 ['Cas4/12/48 h ; tolérances GED/mobile absentes : repli v1 →2/4/5, confianceC. Les délais P14 d’autres services restent distincts.',
  'Coût net d’épisode supposé100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au30/h faute de ventilation.',
  'Panne bornée, pas fuite présumée.',
  'Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée.',
  'Perturbation contractuelle2, conséquence substantielle3 si atteinte aux droits démontrée.',
  'Réaction communauté au central, partenaire/national au haut.'],
 ['AR11 : dépendance commune et mode dégradé inconnus ; durées4/12/48 h proposées.',
  'AR11 :500 kMAD central est proxy net sans ventilation, aucun SLA cloud déduit du secours Rabat.'],
 ['SLA, architecture zones, DNS et indépendance GED/mobile','Rapport GED et test mobile de bout en bout','Mode dégradé, pièces locales et effets sur instruction'])
R[-1]['impact_dimensions'][1]=(2,3,4)

scenario('R12','Compromission des copies et de l’identité de reprise',
 ['SV01','SV02','SV03','SV05'],['B02','B03','B04','B06'],['T01','T02','T07','T10','T11','T12','T13','T18','T20'],['PR01','PR03','PR05'],'Sinistres ; coordination DG des services partagés',
 'Attaquant ayant compromis un administrateur AD ou cloud', 'Suppression/empoisonnement des points de reprise puis échec d’une restauration nécessaire',
 'Sauvegardes gérées via AD ; administrateurs cloud peuvent supprimer des copies ; immutabilité non démontrée et réplication susceptible de propager la corruption.',
 ['Compromission d’une identité d’administration','Accès aux sauvegardes/répliques puis suppression ou corruption','Survenance d’un besoin de reprise pendant la même période','Absence de copie propre ou identité de restauration fiable, prolongation de l’arrêt'],
 'Dépassement majeur des tolérances et rapprochement incertain ; disponibilité technique d’une réplique ne prouve pas confiance métier.',
 ['P02','P09','P11','P12','P13','P14','P15'],{},['J01','J08','J09','J10','J11'],
 'Épisode conjoint sur douze mois : reprise compromise ET besoin réel de restauration ; pas probabilité conditionnelle de seul échec',
 'R12 est une branche aggravante de récupération dans R02/R04/R11 ou autre déclencheur. Le registre la distingue pour le propriétaire et les dépendances ; aucune ALE indépendante à ajouter.',
 {'inherent':[.10,.35,.65],'current':[.10,.35,.65]},
 {'inherent':'35 % proposé pour l’événement conjoint compromission+besoin ; la probabilité conditionnelle d’échec seul n’est pas substituée à V annuelle. Aucune indépendance des deux événements supposée.',
  'current':'Réplication30 min, sauvegardes et test cœur12 h sont réels mais ne démontrent pas une copie propre isolée ni un test cyber. MFA VPN/SOC partiels ne suffisent pas à chiffrer un bénéfice ; V3 inchangé.'},
 [(4,5,5),(3,5,5),(1,2,3),(3,4,5),(2,3,4),(2,4,5)],
 ['Cas16/96/168 h ; déclaration8 h →4/5/5, sans garantie tirée du test cœur ordinaire.',
  'Repère F02 central96×120=11 520 kMAD →5 ; bas16×120=1 920 →4 ; haut20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent.',
  'Accès à secrets de reprise au central2 ; pas exfiltration massive présumée.',
  'Lot non fiable et rapprochement4 ; haut perte systémique irrécupérable5 est hypothèse de gravité, non fait observé.',
  'Obligation de reprise et maîtrise des risques, conséquence3 conditionnelle, pas sanction certaine.',
  'Perte de confiance nationale au central, durable>90 jours au haut hypothétique.'],
 ['AR12 : probabilité jointe non calibrée ; pas somme ou produit indépendant de probabilités inconnues.',
  'AR12 :16/96/168 h sont gravités de branche ; immutabilité non démontrée ne veut pas dire absence certaine.'],
 ['Suppression contrôlée et restauration isolée avec identité de secours','Preuves d’immutabilité/retention et indépendance AD/cloud','Temps de retour métier, données perdues et réconciliation'])
R[-1]['impact_dimensions'][1]=(4,5,5)

dimension_names=dict(zip(DIMENSIONS,['Opérationnel','Financier','Confidentialité/vie privée','Intégrité/fraude','Juridique','Réputation']))
for r in R:
    r['source_slides']=sorted({3,4}|{evidence[e]['source_slide'] for e in r['evidence_ids']+r['incident_ids']})
    r['control_ids']=[c['id'] for c in controls if r['id'] in c['risk_ids']]
    r['assumption_ids']=['AR'+r['id'][1:]]
    r['business_process']=' ; '.join(s['name'] for s in read('data/service_asset_inventory.json')['services'] if s['id'] in r['service_ids'])
    legal_state=r.pop('legal_state','no_known_gap')
    r['legal_assessment']={'state':legal_state,'conclusion':'Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v1. Une violation confirmée imposerait régularisation, quel que soit S.',
       'conditional_rules':['JC01','JC02','JC03','JC04'],'conditional_note':'Non retenues comme contraintes certaines : champ public/IIV/opérateur et classifications à établir. Aucune amende ni règle étrangère ajoutée.'}
    impacts=r.pop('impact_dimensions'); bases=r.pop('impact_basis'); probabilities=r.pop('probabilities'); vtext=r.pop('likelihood_rationale')
    r['assessment']={}
    for state in ['inherent','current']:
        cv=r.pop(state+'_v_confidence','C'); ci=r.pop(state+'_i_confidence','C'); confidence=max(cv,ci)
        dims={d:{'low':vals[0],'central':vals[1],'high':vals[2],'rationale':basis,'confidence':ci} for d,vals,basis in zip(DIMENSIONS,impacts,bases)}
        p=probabilities[state]; vs=[likelihood_level(x) for x in p]
        bounds={key:assess(vs[n],{d:dims[d][key] for d in DIMENSIONS},confidence,legal_state) for n,key in enumerate(['low','central','high'])}
        r['assessment'][state]={'state_definition':('Même activité et architecture, barrières préventives/détectives/correctives créditées retirées, sans activité fictive ajoutée.' if state=='inherent' else 'Contrôles existants à l’arrêté seulement ; aucune mesure candidate créditée.'),
          'likelihood':{'probability_working_range':dict(zip(['low','central','high'],p)),'levels':dict(zip(['low','central','high'],vs)),
           'meaning':'Au moins un épisode avec conséquence métier dans l’horizon01/12/2026–30/11/2027 ; non ARO, non taux d’alertes.','rationale':vtext[state],'confidence':cv,'assumption_id':r['assumption_ids'][0]},
          'impact':{'aggregation':'Maximum des six dimensions, par épisode borné','dimensions':dims,'confidence':ci,'assumption_id':r['assumption_ids'][0]},
          'results':bounds,'score_rationale':f"S central = V{vs[1]} × max des six impacts I{bounds['central']['impact']} = {bounds['central']['score']}. Bande brute {bounds['central']['raw_band']}, bande de décision {bounds['central']['decision_band']} après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.",
          'confidence':confidence,'confidence_rationale':('Preuves répétées I02 et unité de perte bornée ; projection de répétition reste un jugement de confianceB.' if confidence=='B' else 'Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. ConfianceC bloque acceptation ordinaire ; aucun multiplicateur de V.'),
          'bounds_interpretation':'Cas de travail bas/central/haut, pas intervalle statistique ; haut combine prudence V et I, sans probabilité jointe affirmée.'}
    a=r['assessment']['inherent']['results']['central']; b=r['assessment']['current']['results']['central']
    r['change_inherent_to_current']={'likelihood_delta':r['assessment']['current']['likelihood']['levels']['central']-r['assessment']['inherent']['likelihood']['levels']['central'],
       'impact_delta':b['impact']-a['impact'],'score_delta':b['score']-a['score'],
       'rationale':('R01 : seule barrière mot de passe reçoit un crédit de jugement V5→V4, C ; absence de MFA/partage maintient une borneV5. I inchangé, aucune réduction du lot prouvée.' if r['id']=='R01' else
        'R07 : correction du seul espace public documentée ; réduction de jugement V4→V3, C, limitée au chemin connu. Haut actuelV4 et I inchangé ; pas preuve de gouvernance cloud générale.' if r['id']=='R07' else
        'V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.'),
       'impact_dimension_deltas':{d:0 for d in DIMENSIONS},'measured_reduction':False}
    high=r['assessment']['current']['results']['high']; c=r['assessment']['current']['results']['central']
    r['decision_route']={'central_band':c['decision_band'],'upper_working_band':high['decision_band'],
      'authority':'Conseil pour exception temporaire licite <=30 jours, revue<=7 jours' if high['decision_band']=='Critique' else 'DG avec propriétaire, sous délégation, maintien temporaire<=90 jours, revue<=30 jours',
      'quality_gate':'Pas d’acceptation ordinaire en confianceC ; confirmer les hypothèses avant décision.' if r['assessment']['current']['confidence']=='C' else 'ConfianceB ne vaut pas acceptation ; décision écrite du propriétaire et autorité sous délégation.',
      'legal_gate':'Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.',
      'review_triggers':['Nouvel incident ou fait technique déterminant','Preuve de correction/test ou invalidation d’une hypothèse AR','Évolution du périmètre, des prestataires ou de l’applicabilité juridique'],
      'proposed_initial_validation_date':'2027-01-31','date_note':'Date proposée cohérente avec revue initiale du cadre Sprint2 ; aucune réunion ou validation réalisée prétendue.'}
    r['target_residual']={'status':'Non évalué : traitement, mise en œuvre et tests non exécutés','likelihood':None,'impact':None,'score':None}
    r['can_sum_financial_loss_with_other_risks']=False

# Classement ordinal déterministe ; critères de départage explicites sans pondération financière.
legal_priority={'R08':3,'R07':2,'R06':2,'R01':1,'R05':1}
dependency_priority={'R12':4,'R02':3,'R04':2,'R03':3,'R11':3,'R01':2,'R07':2,'R08':1,'R09':1,'R10':1,'R05':1,'R06':2}
ranked=sorted(R,key=lambda r:(-BANDS.index(r['assessment']['current']['results']['central']['decision_band']),-r['assessment']['current']['results']['central']['score'],-legal_priority.get(r['id'],0),-dependency_priority[r['id']],r['id']))
for i,r in enumerate(ranked,1):
    r['preliminary_rank']=i
    r['rank_tiebreak']={'legal_verification_priority':legal_priority.get(r['id'],0),'shared_dependency_priority':dependency_priority[r['id']],
      'meaning':'Ordres de départage analystes, pas poids ajoutés à S ni preuve de manquement. Droit3=flux étranger à qualifier,2=exposition/test cloud/API,1=autre droit direct ; dépendance4=reprise commune,3=cœur/tiers commun,2=partagée,1=locale.'}

register={'version':'1.0-sprint3','date':'2026-12-18','case_cutoff':'2026-11-30','horizon':{'start':'2026-12-01','end':'2027-11-30'},
 'status':'Appréciation préliminaire proposée par consultants ; hypothèses non validées ; aucune acceptation signée.',
 'criteria_reference':'data/scoring_framework.json v1 ; analysis/risk_criteria.py inchangés depuis Sprint2',
 'scoring_warning':'Probabilités et gravités futures sont hypothèses explicites AR01–AR12, non données observées. Indices ordinaux, non exposition monétaire annuelle. Aucun score cible ni ALE/SLE/ARO calculé.',
 'ranking_rule':['Bande de décision centrale décroissante (planchers I4/I5 inclus)','S actuel central décroissant','Urgence de vérification juridique de départage décroissante','Dépendance métier partagée décroissante','ID croissant'],
 'ranking_limit':'Classement central de travail ; le circuit d’acceptation suit la borne haute et les portes qualité/juridiques, sans remplacer silencieusement le point central.',
 'risks':R,'ranked_current_risk_ids':[r['id'] for r in ranked]}
save('data/risk_register.json',register)
save('data/risk_assumptions.json',{'status':'Hypothèses analystes, non validées par les propriétaires',
 'items':[{'id':r['assumption_ids'][0],'risk_id':r['id'],'assumptions':r['assumptions'],
 'probability_working_ranges':{s:r['assessment'][s]['likelihood']['probability_working_range'] for s in ['inherent','current']},
 'impact_working_ranges':{d:{k:r['assessment']['current']['impact']['dimensions'][d][k] for k in ['low','central','high']} for d in DIMENSIONS},
 'verification_required':r['validation_required'],'proposed_owner':r['business_risk_owner']['proposed_function'],
 'status':'Ouvert ; cotation conditionnelle de travail, aucune acceptation'} for r in R]})

lines=['# Registre de risques Kawkab — Sprint3','',
 'Arrêté30/11/2026 ; horizon01/12/2026–30/11/2027 ; critères v1 du Sprint2 conservés. **Douze scénarios proposés, pas décisions approuvées.**',
 '', '## Lecture et limites','',
 'V mesure la probabilité d’au moins un épisode avec conséquence sur douze mois. Les nombres prospectifs AR01–AR12 sont des cas de travail non calibrés ; les faits P/I les motivent sans prouver leur valeur. Les bornes ne sont pas des intervalles de confiance. La confiance A/B/C décrit la preuve, sans modifier V.',
 '', 'I=max(opérationnel, financier, confidentialité, intégrité, juridique, réputation) ; S=V×I ordinal. I4 impose au moins Élevé, I5 Critique. Le coût illustratif par épisode sert seulement à classer une gravité financière ; aucune SLE complète, ARO ou ALE calculée ici.',
 '', 'Inhérent : mêmes activités et architecture sans crédit des barrières existantes. Actuel : barrières à l’arrêté seulement. Deux crédits limités de jugement (mot de passe R01, fermeture de l’espace R07) ; aucun effet mesuré revendiqué. Les autres contrôles sont décrits sans remise numérique automatique. **Aucune cotation résiduelle cible.**',
 '', '## Classement préliminaire actuel','',
 '| Rang | Risque | V | I | S brut | Bande brute → décision | Confiance V/I | Haut V/I/S, décision |',
 '|---:|---|---:|---:|---:|---|---|---|']
for r in ranked:
    a=r['assessment']['current']; c=a['results']['central']; h=a['results']['high']
    lines.append(f"| {r['preliminary_rank']} | {r['id']} — {r['title']} | {a['likelihood']['levels']['central']} | {c['impact']} | {c['score']} | {c['raw_band']} → {c['decision_band']} | {a['likelihood']['confidence']}/{a['impact']['confidence']} | {a['likelihood']['levels']['high']}/{h['impact']}/{h['score']}, {h['decision_band']} |")
lines+=['','Départage : bande centrale, S central, urgence de vérification juridique, dépendance partagée, ID. Ce départage ne crée ni points de score ni valeur financière. Les bornes hautes gouvernent le circuit de décision. L’exposition R08 exige une vérification juridique avant décision sur la pratique ; un manquement confirmé ne serait jamais acceptatable par simple signature.',
 '','## Fiches complètes','']
for r in R:
    lines += [f"### {r['id']} — {r['title']}",'',
      '**Processus :** '+r['business_process']+' ('+', '.join(r['service_ids'])+').',
      '**Actifs métier :** '+', '.join(r['business_asset_ids'])+' ; **supports :** '+', '.join(r['supporting_asset_ids'])+' ; **dépendances :** '+', '.join(r['provider_ids'])+'.',
      '**Propriétaire métier proposé :** '+r['business_risk_owner']['proposed_function']+'. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.',
      '**Menace :** '+r['threat_source']+'. **Événement :** '+r['threat_event']+'.',
      '**Condition :** '+r['enabling_condition'],
      '**Chaîne cause→événement→conséquence :** '+' → '.join(r['attack_failure_path'])+'.',
      '**Conséquence métier :** '+r['business_consequence'],
      '**Preuves :** '+', '.join(r['evidence_ids'])+' ; slides sources '+', '.join(map(str,r['source_slides']))+'.',
      '**Incidents :** '+(' ; '.join(k+' — '+v for k,v in r['incident_links'].items()) or 'Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.') ,
      '**Contrôles existants :** '+', '.join(r['control_ids'])+' ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).',
      '**Droit :** '+', '.join(r['legal_obligation_ids'])+' ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). '+r['legal_assessment']['conclusion'],
      '**Unité :** '+r['loss_unit']+'. **Frontière :** '+r['scenario_boundary'],'',
      '**Hypothèses '+r['assumption_ids'][0]+' :** '+' ; '.join(r['assumptions']),'']
    for state,label in [('inherent','Inhérent'),('current','Actuel')]:
        a=r['assessment'][state]; c=a['results']['central']; p=a['likelihood']['probability_working_range']; v=a['likelihood']['levels']
        lines += [f"**{label} — V{v['central']} / I{c['impact']} / S{c['score']} ; brut {c['raw_band']}, décision {c['decision_band']} ; confiance {a['confidence']}.**",'',
          f"V bas/central/haut={v['low']}/{v['central']}/{v['high']} pour {p['low']:.0%}/{p['central']:.0%}/{p['high']:.0%} de travail. {a['likelihood']['rationale']} ConfianceV={a['likelihood']['confidence']}.",'',
          '| Dimension | Bas / central / haut | Justification propre à cet état |','|---|---|---|']
        for d in DIMENSIONS:
            q=a['impact']['dimensions'][d]
            lines.append(f"| {dimension_names[d]} | {q['low']} / {q['central']} / {q['high']} | {q['rationale']} "+('Aucune barrière actuelle créditée dans cet état.' if state=='inherent' else 'Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé.')+' |')
        lines+=['',f"I central={c['impact']} par maximum, donc V×I={v['central']}×{c['impact']}={c['score']}. "+('Plancher I5 : Critique même si S<=15.' if c['impact']==5 else 'Plancher I4 : au moins Élevé.' if c['impact']==4 else 'Bande brute conservée.')+' '+a['confidence_rationale'],'']
    lines += ['**Écart inhérent→actuel :** '+r['change_inherent_to_current']['rationale'],
      '**Circuit proposé selon borne haute :** '+r['decision_route']['authority']+'. '+r['decision_route']['quality_gate']+' '+r['decision_route']['legal_gate'],
      '**À vérifier :** '+' ; '.join(r['validation_required'])+'.',
      '**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.','']
markdown('analysis/registre_risques.md',lines)

matrices={}
ml=['# Matrices inhérente et actuelle — Sprint3','',
 'Coordonnées centrales V/I ; cellules affichent les scénarios, pas leur montant de perte. Même échelle v1 et mêmes planchers de décision dans les deux états. Les bornes et confiance restent dans le registre.','']
colors={'Faible':'#d9ead3','Modéré':'#fff2cc','Élevé':'#f9cb9c','Critique':'#ea9999'}
for state,label in [('inherent','Inhérente'),('current','Actuelle')]:
    cells=[]
    for v in range(1,6):
        for i in range(1,6):
            a=assess(v,{d:i for d in DIMENSIONS})
            ids=[r['id'] for r in R if r['assessment'][state]['likelihood']['levels']['central']==v and r['assessment'][state]['results']['central']['impact']==i]
            cells.append({'likelihood':v,'impact':i,'score':v*i,'raw_band':a['raw_band'],'decision_band':a['decision_band'],'risk_ids':ids})
    matrices[state]={'state':state,'cells':cells,'total_risks':12}
    ml += ['## '+label,'','| V ↓ / I → | 1 | 2 | 3 | 4 | 5 |','|---|---|---|---|---|---|']
    for v in range(5,0,-1):
        ml.append('| '+str(v)+' | '+' | '.join(', '.join(next(c for c in cells if c['likelihood']==v and c['impact']==i)['risk_ids']) or '—' for i in range(1,6))+' |')
    ml += ['','Cellules vides ≠ risque nul. I4 et I5 peuvent être surclassés indépendamment de V.','']
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="840" viewBox="0 0 1100 840">',
      '<rect width="1100" height="840" fill="#ffffff"/>',f'<text x="75" y="42" font-family="Arial" font-size="27" font-weight="bold">Kawkab — matrice {label.lower()}</text>',
      '<text x="75" y="72" font-family="Arial" font-size="16">Points centraux · horizon 01/12/2026–30/11/2027 · appréciation préliminaire</text>']
    for c in cells:
        x=100+(c['impact']-1)*190;y=110+(5-c['likelihood'])*112
        svg += [f'<rect x="{x}" y="{y}" width="190" height="112" fill="{colors[c["decision_band"]]}" stroke="white" stroke-width="3"/>',
          f'<text x="{x+10}" y="{y+25}" font-family="Arial" font-size="15">S{c["score"]} · {c["decision_band"]}</text>']
        for j in range(0,len(c['risk_ids']),3):
            svg.append(f'<text x="{x+10}" y="{y+57+j//3*24}" font-family="Arial" font-size="20" font-weight="bold">'+', '.join(c['risk_ids'][j:j+3])+'</text>')
    for v in range(1,6):svg.append(f'<text x="60" y="{110+(5-v)*112+60}" font-family="Arial" font-size="22">{v}</text>')
    for i in range(1,6):svg.append(f'<text x="{180+(i-1)*190}" y="704" font-family="Arial" font-size="22">{i}</text>')
    svg += ['<text x="440" y="738" font-family="Arial" font-size="18">Impact I = maximum des 6 dimensions</text>',
      '<text x="75" y="780" font-family="Arial" font-size="16">Couleur = bande de décision ; I4 ≥ Élevé, I5 = Critique. S = V × I, indice ordinal.</text>',
      '<text x="75" y="808" font-family="Arial" font-size="16">Aucune valeur annuelle en MAD ; bornes hautes, confiance et droit gouvernent aussi la décision.</text>',
      '<text x="22" y="110" font-family="Arial" font-size="15">V</text></svg>']
    (ROOT/f'results/matrice_{state}.svg').write_text('\n'.join(svg),encoding='utf-8')
save('results/risk_matrices.json',matrices)
markdown('analysis/matrices_risques.md',ml)

trace={'evidence':[],'incidents':[], 'coverage':{
 'Identité et intermédiaires':['R01'],'Rançongiciel':['R02'],'Privilèges et fournisseurs':['R03'],
 'Correctifs critiques':['R04'],'Fraude RIB et paiement':['R05'],'Autorisation API bancaire':['R06'],
 'Exposition cloud':['R07'],'Prestataire étranger':['R08'],'Disponibilité digitale':['R09','R11'],
 'Images manipulées':['R10'],'Lacunes de détection':['R01','R02','R03','R04','R06','R07','R09','R11','R12'],
 'Reprise compromise et dépendances':['R12','R02','R04','R11']},
 'overlap_rules':[
  {'risks':['R02','R04','R11','R12'],'rule':'Un seul épisode de panne, une chronologie et un coût cœur ; R12 branche de récupération, non ALE autonome.'},
  {'risks':['R05','R10'],'rule':'Un versement unique ne donne qu’une perte nette ; distinguer sinistre légitime/RIB et sinistre fictif, marquer multi-technique si nécessaire.'},
  {'risks':['R01','R06','R07','R08'],'rule':'Un épisode de divulgation multi-vecteurs : personnes et frais de réponse dédupliqués ; documents, contrats et personnes ne sont pas interchangeables.'},
  {'risks':['R09','R11','R02','R04'],'rule':'F01 canal et F02 cœur ne se cumulent pas pour les mêmes transactions/durée ; défaut fournisseur et DDoS sont causes distinctes.'},
  {'risks':['R03','R02','R04'],'rule':'Classer selon conséquence finale ; privilège ou correctif peuvent être vecteurs du rançongiciel sans seconde perte.'}],
 'detection_rule':'P09 est facteur transverse de détection/qualification, pas scénario de perte autonome en double. Moyenne4 h ≠ containment, restauration, maximum ni durée supplémentaire à ajouter systématiquement.'}
for eid,e in evidence.items():
    key='evidence' if eid.startswith('P') else 'incidents'
    links=[{'risk_id':r['id'],'role':('Facteur/condition ou besoin ; voir fiche et registre P.' if key=='evidence' else r['incident_links'][eid])} for r in R if eid in (r['evidence_ids'] if key=='evidence' else r['incident_ids'])]
    trace[key].append({'id':eid,'source_slide':e['source_slide'],'risk_links':links,'accounted_for':bool(links)})
save('data/risk_traceability.json',trace)
tl=['# Traçabilité et frontières — Sprint3','','## Toutes les observations et tous les incidents','','| ID | Slide source | Risques et rôle |','|---|---:|---|']
for key in ['evidence','incidents']:
    for e in trace[key]:tl.append(f"| {e['id']} | {e['source_slide']} | "+' ; '.join(x['risk_id']+' : '+x['role'] for x in e['risk_links'])+' |')
tl+=['','P14 est une exigence de continuité, pas un contrôle. I01 est une analogie externe limitée, I02 une seule population de14 paiements, I03 seulement saturation mobile, I04 le même épisode queP04, I05 une compromission confirmée et300 contrats (personnes à dédupliquer).','','## Couverture demandée','','| Thème | Scénarios |','|---|---|']
tl += ['| '+k+' | '+', '.join(v)+' |' for k,v in trace['coverage'].items()]
tl += ['','## Éviter les doubles comptes','',trace['detection_rule'],'']
tl += ['- '+', '.join(x['risks'])+' : '+x['rule'] for x in trace['overlap_rules']]
markdown('analysis/tracabilite_risques.md',tl)

selection={'selected_risk_ids':['R02','R05'],'status':'Sélection seulement ; modèles financiers à réaliser au sprint autorisé suivant',
 'selection':[
  {'risk_id':'R02','materiality':'Cœur commun, tolérance déclaration8 h, paiement24 h et émission48 h ; gravitéI5 et dépendance de reprise. Risque systémique, même si R06 a un S central supérieur.',
   'usable_inputs':['F02 :120 kMAD/h cœur','F03 :300–800 kMAD incident majeur, chevauchements à lever','P13 :test12 h, perte1 h, non test cyber','P14 :tolérances métier'],
   'missing':['Fréquence centrale non calibrée ; I01 n’est pas observation du cœur','Durée cyber et probabilité conditionnelle de la branche R12','Ventilation pertes/réponse, différé vs perdu'],
   'model_boundary':'Un épisode central incluant branche R12. Ne pas ajouter ALE R12 ou canaux F01 pour même interruption.'},
  {'risk_id':'R05','materiality':'14 paiements confirmés et520 kMAD nets observés ; processus cœur de règlement et répétition, malgré perte unitaire inférieure à la panne centrale.',
   'usable_inputs':['I02 :14 cas, total520 kMAD,6 centre/5 mobile/3 inconnus','F04 :15–80 kMAD nets par cas','P03 :seuil de validation seule50 kMAD, pas plafond général'],
   'missing':['Dates et montants individuels, dépendance des cas/campagnes','Récupération nette et pertes annexes sans doublon','Volumes d’opportunités et changements de processus'],
   'model_boundary':'SLE future par paiement détourné, fréquence future en cas/an ;520 kMAD n’est pas SLE. Pas de fréquence de fraude image déduite de I02.'}],
 'not_selected_now':{'R06':'Prioritaire ordinal et juridique mais personnes, exploitation réelle et pertes par dossier inconnues ; sélection financière ne vaut pas déclassement.',
 'R07':'Épisode factuel utile mais consultation non établie et dénominateur du tarif par dossier non résolu.',
 'R10':'Signalements suspects sans nombre de faux dossiers effectivement payés ni montants spécifiques.',
 'R09':'Incident mobile45 kMAD matériel à conserver, portée plus circonscrite que cœur ; ne pas recalculer son historique avec30/h.',
 'R12':'Conservé comme branche de gravité du modèle R02, pas troisième modèle ou perte autonome.'}}
save('data/financial_risk_selection.json',selection)
fl=['# Sélection des deux risques à quantifier — Sprint3','',
 '**R02 cœur rançongiciel et R05 détournement de paiement.** Sélection par matérialité et disponibilité relative des données ; pas par score ordinal seul. Aucun modèle SLE/ARO/ALE ou Monte-Carlo exécuté ici.','']
for s in selection['selection']:
    fl += ['## '+s['risk_id'],'',s['materiality'],'','**Données utilisables :** '+' ; '.join(s['usable_inputs'])+'.','**Manques :** '+' ; '.join(s['missing'])+'.','**Frontière future :** '+s['model_boundary'],'']
fl += ['## Autres candidats','']+['- '+k+' : '+v for k,v in selection['not_selected_now'].items()]
markdown('analysis/selection_quantification.md',fl)

summary=['# Appréciation préliminaire et qualité — Sprint3','',
 '**12 scénarios identifiés et cotés dans les états inhérent et actuel ; aucune cible cotée.** Registres complets en JSON et Markdown, matrices aux mêmes seuils, contrôles existants séparés des mesures candidates.','',
 '## Lecture du résultat','',
 'Au point central, l’actuel comporte quatre risques Critiques (R02, R04, R06, R12) et huit Élevés. L’inhérent comporte cinq Critiques (ajout deR07) et sept Élevés. R01 reste Élevé malgré V5→V4 ; R07 passe deCritique àÉlevé par V4→V3. Ces deux crédits sont hypothétiques et ne sont pas des efficacités mesurées.',
 '', 'R06 arrive en tête centrale (16), puis R12/R02/R04 (15 mais Critiques par I5). R05 a aussi15 mais I3 et bandeÉlevé ; les points ne remplacent pas le plancher de gravité. Les bornes hautes conduisent dix scénarios au circuit Critique ; R05 etR10 restent Élevés. Ce circuit prudent ne transforme pas leurs scores centraux.',
 '', 'Le risque de reprise R12 est transversal : identité, copies, fournisseur et retour métier. Son rang ne crée pas une perte indépendante. Le retard de patch R04 et la menace rançongiciel R02 ne deviennent pas deux sinistres lorsque la vulnérabilité sert le même chiffrement.',
 '', '## Droit et priorités hors classement mécanique','',
 'Priorité de vérification des flux étrangers R08 : pays, destinataires, voie CNDP, contrats/instructions et audit (J02/J04/J11). P10 signifie pièce non retrouvée, pas infraction démontrée. Les obligations sectorielles ACAPS retenues au Sprint2 s’appliquent selon leur champ ; la désignation IIV n’est pas une condition de cette instruction. JC01–JC04 restent conditionnelles.',
 '', 'R06 et R07 demandent de vérifier autorisations et exposition des données (J01/J08), sans présumer une exploitation API ni la consultation des documents publics. La qualité de preuve peut imposer collecte/escalade avant une décision de risque ; aucun score ne permet de déroger à une obligation impérative.',
 '', '## Porte de qualité proposée','',
 'Onze scénarios restent en confiance globaleC, seulR05 estB. AucunA : preuves pédagogiques synthétiques, rapports techniques non joints, probabilités prospectives non calibrées. Le tableau est une appréciation de travail explicite, à confirmer avec propriétaires ; il n’autorise aucune acceptation ordinaire avecC. Si les cas de travail ne peuvent être validés ou bornés lors de cette consultation, remplacer la cotation concernée par indéterminée et suspendre la décision, sans fabriquer une valeur basse.',
 '', 'Les critères et seuils n’ont pas été modifiés après observation des scores. Le manque de preuve ne diminue pas V ; la confiance ne le multiplie pas. Les supports connus (EDR, SOC, tests, réplication, procédure) sont consignés avec limites ; leur existence ne prouve ni prévention de bout en bout ni restauration propre.',
 '', '## Collecte prioritaire proposée, non consultation réalisée','',
 '1. Sinistres/Distribution/DSI : valider scénarios, propriétaires, tolérances et modes dégradés ; confirmer le contenu et la population des actifs.',
 '2. RSSI/DSI/fournisseurs : obtenir tests autorisation API, accès privilégiés, correctifs, journaux cloud/portail et restauration isolée ; valider ou retirer les deux crédits de jugement.',
 '3. Juridique/conformité/achats : obtenir formalités, flux étrangers, contrats et preuves de clauses ; traiter toute non-conformité applicable confirmée indépendamment du score.',
 '4. Finance/Sinistres/antifraude : dédupliquer les14 paiements et leurs pertes ; mesurer conversion des signalements images ; préciser les unités de coûts avant quantification.',
 '', 'Ces actions sont des demandes de preuve et de validation, pas une sélection budgétaire des12 mesures. R02 etR05 sont sélectionnés pour la prochaine quantification, incluant R12 comme branche deR02. Aucune présentation produite.']
markdown('analysis/synthese_appreciation.md',summary)
print('12 scénarios ; 24 états ; matrices, traçabilité et sélection R02/R05 produits.')
