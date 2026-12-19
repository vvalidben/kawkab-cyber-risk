"""Suivi Sprint6, sans réécrire les hypothèses/scénarios déjà achevés."""
import json
from pathlib import Path
from french_text import french_text
ROOT=Path(__file__).resolve().parents[1];H=ROOT/'results/historique/avant_sprint6'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def save(p,o):write(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
req=json.loads((H/'requirements_matrix.json').read_text(encoding='utf-8-sig'))
updates={
 'EX23':('PRA cyber R02 conçu, portes de confiance et lacunes explicites',['analysis/pra_cyber_R02.md','data/cyber_recovery_plan.json','analysis/exercice_restauration_crise.md'],'Capacités non prouvées, exercices non réalisés ; ne pas confondre rédaction et aptitude opérationnelle.'),
 'EX25':('Douze fiches proposées, zéro autorisation réelle',['analysis/acceptations_proposees.md','data/proposed_acceptance_records.json'],'Nommer signataires/délégations et renseigner D/revue/expiration après vraie décision seulement.'),
 'EX26':('Communication et six consultations conçues ; notifications sourcées',['analysis/communication_consultation.md','analysis/notifications_obligations.md'],'Aucun envoi/consultation effectif ; confirmer champ, mandats et annuaire.'),
 'EX27':('Dix KRI et revues/déclencheurs définis',['analysis/kri_surveillance.md','analysis/revues_declencheurs.md','data/kri_register.json'],'Instrumenter/valider sources et seuils ; absence de mesure jamais zéro.'),
 'EX31':('Vérifications de conception/calcul/règles Sprint6 documentées',['results/validation_sprint6.md','results/sprint6/notification_reading_record.json'],'Pas preuve d’une restauration, d’un exercice, d’une notification ou d’un contrôle effectivement exécuté.'),
 'EX32':('Sprint6 achevé, présentation finale en attente',['PROJECT_STATE.md'],'Attendre la prochaine consigne avant production du deck final ou action opérationnelle.')}
for r in req:
    if r['id'] in updates:
        status,proof,rest=updates[r['id']];r.update(status=status,completion_evidence=proof,planned_artifact=' ; '.join(proof),remaining_work=rest)
for ident,work,slides,proof in [
 ('EX60','Relier PRA au scénario majeur, capacités et financements réels/proposés',[17],['analysis/pra_cyber_R02.md','data/cyber_recovery_plan.json']),
 ('EX61','Rapprocher cadence30 min, test12 h/perte1 h, tolérances et objectifs',[17],['analysis/objectifs_reprise.md','data/recovery_service_objectives.json']),
 ('EX62','Définir restauration sûre, identités, copie propre et retour métier contrôlé',[17],['data/cyber_recovery_plan.json','analysis/pra_cyber_R02.md']),
 ('EX63','Concevoir tests/restauration et crise avec mesures, échecs et rejeu',[17,21],['analysis/exercice_restauration_crise.md','data/recovery_exercise_plan.json']),
 ('EX64','Proposer acceptation/décision pour chacun des12 risques, dates et escalades',[19],['data/proposed_acceptance_records.json','analysis/acceptations_proposees.md']),
 ('EX65','Distinguer escalade, consultation et notifications légales sourcées',[20],['data/communication_consultation_plan.json','data/notification_legal_register.json']),
 ('EX66','KRI compacts avec formule, source, propriétaire, seuils et réponse',[21],['data/kri_register.json','analysis/kri_surveillance.md']),
 ('EX67','Périodicités et déclencheurs de revue du dispositif',[21,22],['data/review_monitoring_framework.json','analysis/revues_declencheurs.md'])]:
    req.append({'id':ident,'required_work':work,'source_reference':'Sprint6 ; U ; E7/18/19','source_slides':[7,18,19],
      'planned_artifact':' ; '.join(proof),'planned_response_slides':slides,'planned_appendix':'PRA, exercices, fiches, règles et sources détaillées',
      'acceptance_criterion':'Conception complète et cohérente, capacités/autorités inconnues visibles ; aucune exécution/approbation prétendue',
      'completion_evidence':proof,'status':'Sprint6 conçu et sauvegardé ; non exécuté/non approuvé',
      'remaining_work':'Valider capacités/mandats/sources, financer les lacunes et exercer avant toute preuve d’efficacité.'})
save('data/requirements_matrix.json',req)
lines=['# Matrice des exigences — après Sprint6','',
 '67 exigences suivies. Gouvernance et reprise conçues, pas mises en œuvre ; aucune cible/acceptation devenue effective. E=slide source, U=master prompt.','',
 '| ID | Source | Travail | Artefact | Slides réponse | Preuve | Statut | Reste |','|---|---|---|---|---|---|---|---|']
for r in req:lines.append('| '+' | '.join([r['id'],r['source_reference'],r['required_work'],r['planned_artifact'],', '.join(f'{s:02}' for s in r['planned_response_slides']) or 'Dossier/annexe',' ; '.join(r['completion_evidence']),r['status'],r['remaining_work']])+' |')
write('analysis/matrice_exigences_validation.md','\n'.join(lines)+'\n')

new_h=['','## Sprint6 — hypothèses de reprise et gouvernance','',
 'Le budget et les trois états de risque du Sprint5 sont conservés. Les objectifs et procédures ci-dessous ne deviennent pas des capacités, des accords ou des notifications par leur rédaction.','',
 '| ID | Hypothèse / choix | Source / limite | Validation |','|---|---|---|---|']
for row in [
 ('H50','RTO6/18/36 h, distincts des maxima8/24/48 h','Réserve25 % analyste avant tolérance déclarée ; test12 h technique ne vaut pasRTO cyber métier','Faire approuver par Sinistres/Distribution et tester, pas garantie'),
 ('H51','RPO15/30/120 min, réserve par rapport à30/60/240 min','Objectif de perte moindre ; point cohérent/rejeu15 min non démontré par réplication30 min/perte60 min','Prouver copie propre, journaux/rejeu et cohérence des données partagées'),
 ('H52','Plan de restauration arrêté si confiance non établie','Identités/cleanroom/clé/copie sûrs non démontrés ; siteRabat pas automatiquement propre','Clore GR01–GR10 avec preuves, capacité et devis sans coûts zéro'),
 ('H53','EX01 technique liéM09, EX02 complet liéM10 distinct','M09 test de copie/restauration ne prouve pasPCA complet ; M10=150 non retenu, PA+M10=2 270','Au minimum70 supplémentaires si toute marge80 disponible, plus besoins non chiffrés possibles'),
 ('H54','Douze fiches non approuvées ; revue dossier23/12/2026 proposée','Date de suivi demandée, pas réunion créée ni dateD ; expirations/revues effectives nulles','D réel déclenche30/7 ou90/30 selon borne haute et droit'),
 ('H55','Délais internes15/30/60/120 min sont des cibles d’organisation','Pas délais légaux ni SLA fournisseur ; aucune règle générale72 h importée','Conformité qualifie art.17ACAPS, art.8/14/27/30/33 conditionnels05-20, changements art.15 de09-08'),
 ('H56','Dix KRI, seuils analystes et source manquante non verte','Sources existantes/planned àvalider ;140 comptes signalés pas140 compromissions ;1 900 suspects pasfraudes payées','Dénominateurs/périmètres et fraîcheur àprouver avant mesure'),
 ('H57','Horloges avec fuseau et chronologieUTC','RTO depuis perte de fonction, pas activation ; RPO depuis dernier point transactionnel propre','Conserver durées techniques, métier, virtuelles et inconnues séparées'),
 ('H58','Périodicités internes distinctes des cycles légaux','TestP13 mars2026 de portée limitée ; dernier cycle cyber complet/audit indépendant inconnu','Conformité vérifie échéances, pas report automatique àM8 ou au prochain calendrier'),
 ('H59','Canaux officiels actuels, contacts compagnie inconnus','SN04 consulté18/12/2026, pas annuaire historique ; pagesACAPS5/6 réellement relues','Vérifier destinataires/canaux et remplir titulaires/suppléants/mandats'),
 ('H60','Aucun mode manuel ni rejeu bancaire crédité sans preuve','Pas de capacité ou flux détaillé dans le cas ; PR11 banques exécutantes distinctes dePR06 banquesAPI','Établir données indépendantes, ressources, contrôles et validation avant compter une reprise')]:new_h.append('| '+' | '.join(row)+' |')
h=(H/'registre_hypotheses.md').read_text(encoding='utf-8-sig')+french_text('\n'.join(new_h)+'\n')
write('analysis/registre_hypotheses.md',h)
dec=['','## Décisions Sprint6 —18 décembre2026','', '| ID | Décision | Motif / statut |','|---|---|---|']
for row in [
 ('D56','Préserver Sprint5 et ne pas recoter sur rédaction dePRA','Budget2120/marge80, finance et scores inchangés ; références opérationnelles ajoutées seulement'),
 ('D57','ChoisirR02 et brancheR12 pour lePRA','Séquence sûre, dépendances et rapprochements explicites, aucune attaque cœur historique inventée'),
 ('D58','Séparer test, tolérance, objectif et horloge métier','Réplication30 min≠RPO garanti ; test12 h/perte1 h insuffisant pour déclaration ; RTO/RPO proposés non prouvés'),
 ('D59','Ne pas reconnecter sur copie/identité/environnement douteux','Cout ou tolérance dépassée ne vaut pas sécurité ni dispense juridique ; lacunes et autorité àinstruire'),
 ('D60','Concevoir deux exercices sans les exécuter ni financerM10 par défaut','EX01 partielM09 versusEX02 complet150, horsPA ; horaires respectés et mesures virtuelles séparées'),
 ('D61','Douze propositions, zéro acceptation autorisée','Conseil sur dix bornesCritiques, DG déléguée surR05/R10 ; dateD/signature/expiration laissées nulles'),
 ('D62','Vérifier notifications officielles, ycompris art.33','Complément conditionnel àJC04 ; pasRGPD depuis rapportCNDP ni24 h récépissé transformé en délaiincident'),
 ('D63','Dix KRI continus, pas jalons de livraison','Sources/facettes et seuils interprétables ; absence de donnée jamais zéro'),
 ('D64','Revues et déclencheurs sans calendrier réel créé','Mensuel/trimestriel/annuel et événements ; aucune reconduction tacite ni source manquante masquée'),
 ('D65','Aucune restauration, notification ou surveillance réellement activée','Scripts produisent les documents et contrôlent leur cohérence seulement'),
 ('D66','Attendre le sprint suivant avant présentation finale','Structure22 slides conservée ; pasPowerPoint final ni mise en œuvre réelle')]:dec.append('| '+' | '.join(row)+' |')
write('analysis/journal_decisions.md',(H/'journal_decisions.md').read_text(encoding='utf-8-sig')+french_text('\n'.join(dec)+'\n'))

si=json.loads((H/'source_inventory.json').read_text(encoding='utf-8-sig'))
si['sprint6_notification_research']={'research_date':'2026-12-18','cutoff':'2026-11-30','register':'data/notification_legal_register.json',
 'reading_log':'sources/recherche_notifications_sprint6.md','reading_record':'results/sprint6/notification_reading_record.json',
 'sources':[{'id':s['id'],'title':s['title'],'url':s['url']} for s in read('data/notification_legal_register.json')['sources']],
 'official_reading_not_company_compliance':True,'new_notifications_sent':False}
save('data/source_inventory.json',si)
source_text=(H/'inventaire_sources.md').read_text(encoding='utf-8-sig')
source_text+='\n## Actualisation Sprint6 — notifications\n\nRecherche officielle ciblée du18/12/2026, droit au30/11/2026. SN01–SN04 dans `data/notification_legal_register.json` ; journal `sources/recherche_notifications_sprint6.md`. Pages5/6 de l’instructionACAPS réellement réaffichées ; art.33 de05-20 ajoute la branche conditionnelle prestataires numériques au suiviJC04. Les dates et champs restent qualifiés ; aucune notification envoyée, aucun contact interne inventé. Pas de nouvelle copie locale05-20 prétendue ; ancien registre juridique préservé.\n'
write('sources/inventaire_sources.md',source_text)

vpath=ROOT/'results/validation_sprint6.json';val='Vérification finale en cours ; lire results/validation_sprint6.* après exécution.'
if vpath.exists():
    v=read('results/validation_sprint6.json');val=f"**{v['checks_passed']}/{v['checks_total']} contrôles de conception/calcul réussis.** Aucun de ces contrôles n’est un exercice de restauration réelle."
state=f'''# État du projet Kawkab Assurances

Mise à jour : **18 décembre2026**, Africa/Casablanca. Arrêté du cas : **30 novembre2026**, horizon actuel01/12/2026–30/11/2027.

## Statut courant

**Sprint6 achevé : PRA cyberR02, objectifs de reprise, exercices conçus, douze fiches de décision proposées, communication/consultation, notifications sourcées, dixKRI et revues produits.** {val}

Le PRA n’est pas prêt àune exécution sûre démontrée : environnement propre, identités/clés/copies, récupération fine, fournisseurs et capacités restent àprouver. Aucune restauration, bascule, reconnexion, notification, consultation, collecteKRI, réunion ou acceptation réellement exécutée/autorisée.

Le portefeuillePA reste **2 120 kMAD**, marge **80 kMAD** sur2 200 ; M02/M03/M04/M05/M07/M09/M12 chiffrés proposés, pas contrôles disponibles présumés. M10=150 non retenu : ajout porterait à2 270, dépassement minimal70 si toute marge80 disponible ; capacité et autres besoins non chiffrés peuvent ajouter un besoin. Aucun coût inconnu traité comme zéro.

Les états de risque du Sprint5 restent : actuel5 Critiques/7 Élevés, cible conditionnelle3 Critiques/8 Élevés/1 Modéré, confianceC. DP1 conditionnel etDP2 négatif inchangés. Aucune baisse I/V ou ALE résiduelle due àla rédaction dePRA. Modèles financiers actuels, sources21 slides/15P/5I, catalogue et critères v1 préservés. Contrôles historiques :36/36,38/38,68/68,70/70,79/79 ; copies avant chaque sprint dans `results/historique/`.

## Rapprochement des faits et objectifs

| Sous-fonction | Maximum interruptionP14 | Perte toléréeP14 | RTO proposé | RPO proposé |
|---|---:|---:|---:|---:|
| DéclarationSV01 seulement |8 h |30 min |6 h |15 min |
| PaiementsSV02 seulement |24 h |1 h |18 h |30 min |
| ÉmissionSV03 seulement |48 h |4 h |36 h |120 min |

RTO proposé laisse25 % de réserve avant interruption maximale ; RPO proposé la moitié de la perte tolérée. Choix d’analyste àfaire approuver/financer/tester, pas engagements acquis. Pas de tolérance inventée pour instruction, modificationRIB, mobile, portail ouGED.

P11 : réplication30 min. P13 : bascule progiciel12 h et perte1 h en mars2026. Sous même périmètre,12 h dépasse les8 h de déclaration de4 h ;60 min dépasse30 min de30 min. Paiement : perte au seuil exact, pas marge ; émission : perte en deçà4 h, sous réserve de portée. LeRTO métier cyber de chaque service demeure inconnu : test ordinaire, pas restauration saine ni reprise mobile. Cadence30 min ne garantit pas point cohérent ouRPO30, encore moins15 min. Aucun motif du décalage1 h n’est inventé sansPV détaillé.

## Livrables

| Fichier | Contenu |
|---|---|
| analysis/pra_cyber_R02.md ; data/cyber_recovery_plan.json |12 phasesRC00–RC11,13 capacités,10 lacunesGR, rôles, portes de confiance, dépendances et retour au service |
| analysis/objectifs_reprise.md ; data/recovery_service_objectives.json |Faits30 min/12 h/1 h, trois tolérances et objectifs, portée, marges et horloges |
| analysis/exercice_restauration_crise.md ; data/recovery_exercise_plan.json |EX01 techniqueM09/EX02 completM10, sixinjections, participants, mesures, succès, échecs et rejeu ; résultatsnull |
| analysis/acceptations_proposees.md ; data/proposed_acceptance_records.json |12 décisions non approuvées, propriétaires/autorités, conditions, revue et échéances ; aucunD/signataire réel |
| analysis/communication_consultation.md ; data/communication_consultation_plan.json |9 circuits,6 consultations et3 modèles, escalade interne distincte de notification externe |
| data/crisis_contacts_template.json |Annuaire par rôle àcompléter : personne/suppléant/canal/mandat inconnus, pas faux contact |
| analysis/notifications_obligations.md ; data/notification_legal_register.json |SN01–SN04, huit règles, sources/articles, champs conditionnels et délais sans règle générique |
| sources/recherche_notifications_sprint6.md ; results/sprint6/notification_reading_record.json |Journal officiel et empreintes des pagesACAPS5/6 réellement relues ; dates/limites |
| analysis/kri_surveillance.md ; data/kri_register.json |10 indicateurs, formules/unités/sources/fréquences/propriétaires, seuils et réponses, qualité/facettes |
| analysis/revues_declencheurs.md ; data/review_monitoring_framework.json |5 périodicités et8 déclencheurs, avis/délais internes et obligations séparés |
| analysis/governance_rules.py |Calculs d’horloges et délais, taux/facettes/valeur inconnue ; aucun accord ou contrôle duSI |
| data/risk_register.json ; data/treatment_roadmap.json |Références de gouvernance/reprise ajoutées seulement, cotes/choix/coûts inchangés |
| analysis/registre_hypotheses.md ; journal_decisions.md |H50–H60 etD56–D66 après historique |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md |67 exigences suivies |
| results/validation_sprint6.* ; results/sprint6/preserved_inputs.json |Vérifications de conception et empreintes, pas mesure opérationnelle |

## Décisions et lacunes importantes

1. **Sécurité de restauration.** Ne pas déclarerRabat propre parce qu’il est distant. Isoler/préserver, utiliser accès et environnement propres hors domaine compromis, choisir copie saine cohérente, restaurer images corrigées, rapprocher transactions, vérifier fournisseurs et obtenir les visas avant ouverture progressive. Empreinte correcte ne signifie pas absence de malware. Sans confiance suffisante, STOP et escalade/alternatives sûres.
2. **Identité et données.** Clés, privilèges et services récupérables sansAD compromis ; pas réutilisation de secrets/fédérations suspects. Données partagées restaurées àun point cohérent, pas trois dates contradictoires. Rapprocher paiements et relevés indépendants pour éviter doublons/RIBdétournés ; les3 banquesAPI ne sont pas présumées banques exécutantes.
3. **Horloges.** RTO depuis interruption jusqu’au minimum métier validé, détection/activation/rapprochement inclus ; RPO depuis dernier point propre récupérable, avant/après rejeu prouvé séparés. Horodatages avec fuseau,UTC/Africa-Casablanca ; inconnu pas0. Un scénario accéléré ne prouve pas36 h de reprise réelle.
4. **Fournisseurs/mobile.** PVGED détaillé non joint malgré test déclaré, contrat non vérifié ; mobile horsP13. Pas délai de12 h transposé au cloud. DNS, certificats, clés, OTP si requis et dépendances réelles àqualifier ; canal non testé reste isolé. Aucun déplacement de données/pays improvisé sans conformité.
5. **Exercices.** EX01 relève du testM09 sous devis/périmètre, pasPCA complet ; EX02 nécessiteM10 et ressources. Aucune interruption planifiée en ouverture agences/centre d’appels. Laboratoire isolé sans impact àprouver, sinon fenêtre hors ouverture ; échec bloque crédit cible et déclenche correction/retest. Cycle annuelACAPS art.16 et dates réelles àvérifier, pas report automatique àM8.
6. **Acceptations.** Dix bornesCritiques suiventConseil, R05/R10ÉlevéesDG sous délégation. Tous restent non approuvés. Revue dossiers23/12/2026 proposée, non programmée ; D réel absent, dates effectives nulles. Après signature licite : plafonds30/revue7 ou90/revue30 jours calendaires, événement/échéance plus proche prime ; pas prolongation12 mois par le programme.
7. **Notifications.** ACAPS art.17 communication appropriée/opportune, pas délai numérique universel. 05-20 art.8/14,27,30 et33 conditionnels aux statuts/rôles ; art.33 complèteJC04 pour prestataires numériques significatifs sans imposerIIV àtout opérateur. 09-08 art.15 concerne changements de traitement déclarés ; aucune règle générale72 h de violation identifiée dans ce texte. Récépissé24 h art.19, délai15 jours du rapport d’audit etRGPD reproduit dans un rapportCNDP ne sont pas délais d’incidentKawkab.
8. **KRI.** P05 huitretards cœur est une baseline source, pas nouveau scan ; données30 jours fraude inconnues malgré14 cas annuels ;1 900 suspects pasfraudes avérées. K05 âge point propre, K06RTO cyber et pourcentageK07 sont non mesurables sans preuve/périmètre ; pas vert. K09 seuils de canal sont alarmes internes, pasMTDP14. Sources locales/PAM/CSPM non automatiquement intégrées auSOC ; M01 reste exclu.
9. **Budget et gouvernance.** Cleanroom/capacité, rejeu fin, contrats/contacts, ressources et journaux restent àprouver/chiffrer. Le plan ne les achète pas. Conformité qualifie champ/destinataires et mandats avant incident ; un visa interne ne retarde jamais obligation externe applicable. Pas de notification envoyée.

## Vérification et reproduction

Depuis `kawkab-cyber-risk/` : `python -X utf8 analysis/build_sprint6_recovery.py`, puis `build_sprint6_governance.py`, `update_sprint6_tracking.py` et `validate_sprint6.py` dans ce même dossieranalysis. Bibliothèque standard Python seulement. Les contrôles portent sur conservation des sources, budget/cotes inchangés, calculs et règles, références et conception ; ils n’exécutent ni test de restauration ni transmission externe.

Les pages officielles déjà archivéesACAPS5/6 ont été réellement réaffichées et lues ; nouvelle recherche ciblée sur sources officielles consignée. Aucune certification exhaustive de droit/contrat, date opposable supplémentaire, nom/téléphone interne ou capacité non fournie inventés. Les réserves des sprints précédents demeurent.

## Prochain sprint — attendre la consigne

**Sprint7 proposé : restitution finale en22 slides et annexes**, avec réconciliation des sources, limites, budget, décisions et préparation des quatre intervenants selon votre prochaine demande. Le présent sprint ne produit pas encore le deck et n’autorise aucune mise en œuvre, invitation ou notification réelle.
'''
write('PROJECT_STATE.md',french_text(state))
rd=(H/'README.md').read_text(encoding='utf-8-sig').replace('**État courant : Sprint5 achevé.**','**État historique : Sprint5 achevé.**')
intro='''
**État courant : Sprint6 achevé.** [PRA cyberR02](analysis/pra_cyber_R02.md), [objectifs de reprise](analysis/objectifs_reprise.md), [exercices conçus](analysis/exercice_restauration_crise.md), [acceptations proposées](analysis/acceptations_proposees.md), [communication](analysis/communication_consultation.md), [KRI/revues](analysis/kri_surveillance.md) et [notifications sourcées](analysis/notifications_obligations.md).

BudgetPA2120/marge80 et scores du Sprint5 conservés. Objectifs proposésRTO6/18/36 h etRPO15/30/120 min, pas capacités acquises. Aucun exercice, contrôle, acceptation ou envoi réellement exécuté. Les sections Sprint1–5 ci-dessous sont historiques ; le statut courant est dans PROJECT_STATE.

Contrôle courant : `python -X utf8 analysis/validate_sprint6.py`, [rapport de validation](results/validation_sprint6.md). Il contrôle la conception et des calculs synthétiques, pas une reprise réelle.
'''
rd=rd.replace('\n\n','\n'+french_text(intro)+'\n',1)
rd=rd.replace('**Contrôle courant : `python -X utf8 analysis/validate_sprint5.py`.**','**Contrôle historique Sprint5 : `python -X utf8 analysis/validate_sprint5.py`.**')
rd+='''
## Reproduction Sprint6

```powershell
python -X utf8 analysis/build_sprint6_recovery.py
python -X utf8 analysis/build_sprint6_governance.py
python -X utf8 analysis/update_sprint6_tracking.py
python -X utf8 analysis/validate_sprint6.py
```

Ces scripts n’activent aucun PRA, n’envoient aucun message, ne créent aucune réunion et ne collectent aucune donnéeKRI en production. Les sources/finances et choix de traitement sont préservés ; la revue des pages officielles est consignée séparément de toute génération. Après reconstruction d’un sprint antérieur, réappliquer Sprint6 pour restaurer l’index courant. Attendre la consigne suivante avant le deck final.
'''
write('README.md',rd)
print('Suivi Sprint6 actualisé :67 exigences, H50–H60, D56–D66, inventaire des sources et état courant.')
