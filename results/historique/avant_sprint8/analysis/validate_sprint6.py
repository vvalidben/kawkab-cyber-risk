"""Contrôles documentaires et calculs synthétiques, sans action sur le SI.

Les assertions ne démontrent ni restauration, ni efficacité des contrôles,
ni validation juridique exhaustive, ni décision d'acceptation effective.
"""
from pathlib import Path
from datetime import date
from hashlib import sha256
from urllib.parse import urlparse, unquote
from copy import deepcopy
import json
import re
import sys
from governance_rules import (
    elapsed_minutes, acceptance_dates, indicator_state, safe_percentage,
    evaluate_indicator,
)

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / 'results/historique/avant_sprint6'
checks = []


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8-sig'))


def text(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def check(label, condition, detail=''):
    checks.append({'check': label, 'passed': bool(condition), 'detail': detail})


def rejects(fn):
    try:
        fn()
    except (ValueError, TypeError):
        return True
    return False


def has_fields(rows, fields):
    return all(all(k in row and row[k] not in (None, '', []) for k in fields) for row in rows)


def digest(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


manifest = read('results/sprint6/preserved_inputs.json')
for item in manifest['files']:
    check('Conservation : ' + item['path'],
          (ROOT / item['path']).is_file() and digest(item['path']) == item['sha256'])

risks_doc = read('data/risk_register.json')
risks = {x['id']: x for x in risks_doc['risks']}
old_risks = json.loads((HISTORY / 'risk_register.json').read_text(encoding='utf-8-sig'))
stripped = deepcopy(risks_doc)
stripped.pop('governance_sprint6', None)
for row in stripped['risks']:
    row.pop('governance_sprint6', None)
check('Scénarios, scores, classement, finance et traitements inchangés', stripped == old_risks)
roadmap = read('data/treatment_roadmap.json')
roadmap.pop('operationalisation_sprint6', None)
check('Feuille de route historique préservée hors références Sprint 6',
      roadmap == json.loads((HISTORY / 'treatment_roadmap.json').read_text(encoding='utf-8-sig')))

budget = read('data/treatment_budget.json')
lines = budget['cost_lines']
check('Budget recalculé indépendamment : 2 120 kMAD, marge 80',
      sum(x['cost_year_one_kmad'] for x in lines) == 2120
      and len({x['measure_id'] for x in lines}) == len(lines)
      and 2200 - sum(x['cost_year_one_kmad'] for x in lines) == 80
      and budget['selected_total_mad'] == 2120 * 1000)

obj_doc = read('data/recovery_service_objectives.json')
obj = {x['service_id']: x for x in obj_doc['objectives']}
check('Faits P11/P13 conservés : 30 min, 12 h, 60 min',
      [obj_doc['source_facts'][k] for k in
       ['replication_interval_minutes', 'tested_core_failover_hours', 'tested_data_loss_minutes']]
      == [30, 12, 60])
expected = {'SV01': (8, 30, 6, 15), 'SV02': (24, 60, 18, 30), 'SV03': (48, 240, 36, 120)}
for sid, (mtd, loss, rto, rpo) in expected.items():
    row = obj[sid]
    check(sid + ' : tolérances P14 et objectifs distincts',
          [row[k] for k in ['maximum_tolerable_interruption_hours', 'tolerated_data_loss_minutes',
                           'proposed_RTO_hours', 'proposed_RPO_minutes']] == [mtd, loss, rto, rpo]
          and 0 < rto < mtd and 0 < rpo < loss)
    check(sid + ' : réserves et écarts arithmétiques corrects',
          row['RTO_headroom_hours'] == mtd - rto
          and row['RPO_headroom_minutes'] == loss - rpo
          and row['conditional_test_vs_max_interruption_hours'] == 12 - mtd
          and row['conditional_test_vs_tolerated_loss_minutes'] == 60 - loss
          and row['test_vs_proposed_RTO_hours'] == 12 - rto
          and row['test_vs_proposed_RPO_minutes'] == 60 - rpo)
    check(sid + ' : actifs, dépendances, limites et RTO métier inconnu',
          all(row[k] for k in ['business_asset_ids', 'supporting_asset_ids', 'provider_ids',
                               'comparison_limit', 'minimum_service'])
          and row['observed_safe_business_RTO_hours'] is None)
check('Services sans BIA chiffrée : aucune tolérance inventée',
      len(obj_doc['other_services']) == 3
      and all(x['RTO_hours'] is None and x['RPO_minutes'] is None for x in obj_doc['other_services']))
check('Point cohérent partagé et journalisation 15 min non démontrée',
      obj_doc['replication_is_not_backup_or_RPO_guarantee'] is True
      and 'cohérent' in obj_doc['shared_data_rule'] and 'non démontré' in obj_doc['shared_data_rule'])

pra = read('data/cyber_recovery_plan.json')
caps = {x['id']: x for x in pra['capabilities']}
gaps = pra['gaps']
steps = {x['id']: x for x in pra['steps']}
check('PRA R02 et dépendance R12, sans exécution ni aptitude présumée',
      pra['scenario_id'] == 'R02' and 'R12' in pra['related_risk_ids']
      and pra['ready_for_safe_execution'] is False
      and all(v is False for v in pra['actual_execution'].values()))
check('Treize capacités : statut, preuve/limite et aucune efficacité présumée',
      len(caps) == 13 and has_fields(caps.values(), ['capability', 'status', 'source', 'limitation', 'owner'])
      and all(x['safe_recovery_verified'] is False for x in caps.values()))
check('Dix lacunes ouvertes : responsable, clôture et coûts inconnus visibles',
      len(gaps) == 10 and has_fields(gaps, ['id', 'gap', 'owner', 'closure_evidence', 'status'])
      and all(x['capability_id'] in caps for x in gaps)
      and all(x['additional_price_if_unknown'] is None for x in gaps))
check('Douze phases avec portes et preuves',
      set(steps) == {f'RC{i:02d}' for i in range(12)}
      and has_fields(steps.values(), ['phase', 'owner', 'actions', 'exit_gate', 'evidence_to_keep',
                                    'required_capability_ids', 'execution_status']))
seen = set()
for step in pra['steps']:
    check(step['id'] + ' : dépendances acycliques et capacités valides',
          set(step['depends_on']) <= seen and set(step['required_capability_ids']) <= set(caps))
    seen.add(step['id'])
check('Identité puis copie puis cœur puis rapprochement puis visa puis ouverture',
      'RC04' in steps['RC05']['depends_on'] and 'RC05' in steps['RC06']['depends_on']
      and {'RC06', 'RC07'} <= set(steps['RC08']['depends_on'])
      and steps['RC09']['depends_on'] == ['RC08'] and steps['RC10']['depends_on'] == ['RC09'])
check('Reconnexion bloquée sans propreté prouvée et mandats distincts',
      'pas de reconnexion' in pra['go_no_go_rule']
      and 'Conseil' in ' '.join(steps['RC09']['actions'])
      and 'GR09' in ' '.join(steps['RC09']['actions']))
check('GED, mobile, banques exécutantes et API distingués',
      all(s in ' '.join(steps['RC07']['actions']) for s in ['GED', 'Mobile reste fermé', 'PR11', 'PR06']))
check('Interdiction des interruptions planifiées pendant les deux ouvertures',
      'agences ET centre d’appels' in pra['planned_outages'])
check('Crise : dix rôles fonctionnels sans annuaire inventé', len(pra['roles']) == 10)

ex = read('data/recovery_exercise_plan.json')
modules = {x['id']: x for x in ex['modules']}
check('EX01 technique partiel et EX02 complet distincts',
      set(modules) == {'EX01', 'EX02'}
      and 'M09' in modules['EX01']['catalogue_scope'] and modules['EX01']['additional_cost_kmad'] is None
      and modules['EX02']['catalogue_measure'] == 'M10' and modules['EX02']['selected_in_PA'] is False)
check('M10 non financé : ajout 150, total 2 270, besoin minimal 70',
      modules['EX02']['catalogue_cost_kmad'] == 150
      and modules['EX02']['portfolio_if_added_kmad'] == budget['selected_total_kmad'] + 150 == 2270
      and modules['EX02']['minimum_shortfall_if_headroom_available_kmad'] == 2270 - 2200 == 70)
check('Exercice conçu : participants, prérequis, six injections, critères et aucun résultat réel',
      len(ex['participants']) >= 10 and len(ex['preconditions']) >= 5 and len(ex['injects']) == 6
      and len(ex['success_criteria']) >= 5 and ex['actual_results'] is None and ex['passed'] is None)
check('Mesures techniques réelles séparées du temps virtuel',
      'ne démontre pas' in ex['measurement']['virtual_clock_limit']
      and all(k in ex['measurement'] for k in ['start', 'RTO', 'RPO', 'support']))
check('Échec bloquant, correction/retest, annualité qualifiée et ouverture protégée',
      'Pas de crédit' in ex['failure_handling'] and '10 jours ouvrés' in ex['retest']
      and 'au moins annuellement' in ex['periodic_requirement']
      and 'art.16' in ex['periodic_requirement'] and 'centre d’appels' in ex['operating_hours'])

acc_doc = read('data/proposed_acceptance_records.json')
acc = {x['risk_id']: x for x in acc_doc['records']}
check('Douze fiches uniques, tous les risques couverts', set(acc) == set(risks) and len(acc_doc['records']) == 12)
check('Aucune acceptation ni date/signature/délégation réelle',
      acc_doc['approved_count'] == 0
      and all(x['status'] == 'PROPOSITION_NON_APPROUVEE' and x['accepted'] is False
              and x['effective_acceptance'] is False and all(x[k] is None for k in
              ['signatory', 'delegation_reference', 'actual_decision_date', 'actual_expiry_date',
               'actual_next_review_date']) for x in acc.values()))
for rid, row in acc.items():
    risk = risks[rid]
    tar = risk['target_residual']
    cur = risk['assessment']['current']
    actual = row['target_residual_exposure']
    check(rid + ' : exposition cible et propriétaire fidèles au Sprint 5',
          actual['likelihood'] == tar['likelihood']['levels']['central']
          and actual['impact'] == tar['results']['central']['impact']
          and actual['score'] == tar['results']['central']['score']
          and actual['central_band'] == tar['results']['central']['decision_band']
          and actual['upper_band'] == tar['results']['high']['decision_band']
          and actual['confidence'] == 'C'
          and row['business_owner_proposed'] == risk['business_risk_owner']['proposed_function']
          and row['current_exposure']['score'] == cur['results']['central']['score'])
    critical = rid not in ['R05', 'R10']
    check(rid + ' : autorité, délai et revue selon borne haute, sous conditions',
          ('Conseil' in row['authorized_decision_maker_proposed'] if critical else
           'DG' in row['authorized_decision_maker_proposed'] and 'délégation' in row['authorized_decision_maker_proposed'])
          and row['maximum_temporary_days'] == (30 if critical else 90)
          and row['first_review_max_calendar_days_after_D'] == (7 if critical else 30)
          and row['proposed_dossier_review_date'] == '2026-12-23'
          and len(row['conditions']) >= 6 and len(row['review_triggers']) >= 5
          and row['justification'] and row['escalation'])
check('R08 : suspendre la pratique conditionnelle sans faux constat d’infraction',
      'suspend' in acc['R08']['proposed_decision'].lower())
check('R01 : cible modérée ne permet pas acceptation ordinaire',
      acc['R01']['target_residual_exposure']['central_band'] == 'Modéré'
      and acc['R01']['maximum_temporary_days'] == 30
      and 'Pas d’acceptation ordinaire' in acc['R01']['proposed_decision'])

legal = read('data/notification_legal_register.json')
sources = {x['id']: x for x in legal['sources']}
rules = {x['id']: x for x in legal['rules']}
official_hosts = {'acaps.ma', 'www.acaps.ma', 'www.dgssi.gov.ma', 'www.cndp.ma'}
check('Quatre sources officielles précises',
      len(sources) == 4 and all(urlparse(x['url']).hostname in official_hosts for x in sources.values())
      and has_fields(sources.values(), ['title', 'url', 'status', 'verification'])
      and has_fields([sources[k] for k in ['SN01', 'SN02', 'SN03']], ['provisions_read']))
check('Huit règles sourcées avec déclencheur, champ, action, responsable et délai textuel',
      len(rules) == 8 and has_fields(rules.values(), ['article', 'type', 'requirement', 'recipient',
          'trigger', 'legal_timing', 'applicability', 'action', 'official_url', 'owner'])
      and all(x['source_id'] in sources and x['official_url'] == sources[x['source_id']]['url'] for x in rules.values()))
check('Aucun délai numérique universel inventé', all(x['deadline_hours'] is None for x in rules.values()))
check('05-20 art.8/14,27,30,33 : branches explicitement conditionnelles',
      all(rules[k]['conditional'] is True for k in ['NL02', 'NL03', 'NL04', 'NL05'])
      and '33' in rules['NL05']['article'] and 'significatif' in rules['NL05']['trigger'])
check('09-08 art.15 : changements déclaratifs séparés de violation',
      '15' in rules['NL07']['article'] and 'déclar' in json.dumps(rules['NL07'], ensure_ascii=False).lower())
check('Trois exclusions documentées et aucune notification envoyée',
      len(legal['exclusions']) == 3 and legal['actual_notifications_sent'] == []
      and all(s in json.dumps(legal['exclusions'], ensure_ascii=False) for s in ['72', '24', '15']))
record = read('results/sprint6/notification_reading_record.json')
check('Empreinte PDF ACAPS et deux pages réellement relues conservées',
      digest(record['source_pdf']) == record['source_pdf_sha256']
      and {x['page'] for x in record['images_seen']} == {5, 6}
      and all(x['inspected'] is True and digest(x['file']) == x['sha256'] for x in record['images_seen'])
      and {x['source_id'] for x in record['official_web_reading']} == set(sources))

com = read('data/communication_consultation_plan.json')
check('Neuf circuits, six consultations, trois modèles, aucune action réelle',
      len(com['communications']) == 9 and len(com['consultations']) == 6 and len(com['templates']) == 3
      and com['actual_messages_sent'] == [] and com['actual_consultations'] == [])
check('Chaque circuit précise audience, déclencheur, délai, émetteur, visa et canal',
      has_fields(com['communications'], ['audience', 'type', 'trigger', 'timing', 'sender', 'validator', 'channel', 'content'])
      and all(set(x['legal_rule_ids']) <= set(rules) for x in com['communications']))
audiences = ' '.join(x['audience'] for x in com['communications']).lower()
check('Gestion, équipes, prestataires, intermédiaires, assurés et autorités couverts',
      all(s in audiences for s in ['dg', 'soc', 'éditeur', 'cloud', 'agents', 'courtiers', 'assur', 'acaps', 'cndp']))
check('Escalade interne ne retarde pas la notification applicable', 'ni ne retarde' in com['routing_rule'])
contacts = read('data/crisis_contacts_template.json')['cards']
check('Annuaire fonctionnel : noms, canaux et mandats inconnus explicites',
      len(contacts) == 10 and all(x['collection_owner'] and all(x[k] is None for k in
          ['named_person', 'alternate', 'out_of_band_phone', 'secure_channel', 'mandate_reference', 'verified_at']) for x in contacts))

kdoc = read('data/kri_register.json')
kri = {x['id']: x for x in kdoc['indicators']}
check('Dix KRI couvrent les douze risques, sans collecte présumée',
      len(kri) == 10 and set().union(*(set(x['risk_ids']) for x in kri.values())) == set(risks)
      and kdoc['actual_monitoring_started'] is False
      and all(x['measurement_deployed_by_this_sprint'] is False for x in kri.values()))
check('Chaque KRI est mesurable, attribué, périodique et actionnable',
      has_fields(kri.values(), ['formula', 'unit', 'data_source', 'frequency', 'owner', 'warning_threshold',
           'critical_threshold', 'required_response', 'threshold_origin', 'data_quality_rule'])
      and all(set(x['required_response']) == {'warning', 'critical'} and
              all(x['required_response'].values()) for x in kri.values()))
check('Source manquante jamais assimilée à zéro ; seuils analystes',
      all('NON_MESURE' in x['data_quality_rule'] and 'analyste' in x['threshold_origin']
          and x['baseline_at_cutoff']['live_measurement'] is False for x in kri.values())
      and len(kdoc['not_project_milestones']) >= 4)
check('Baselines historiques non extrapolées en mesures actuelles',
      kri['K01']['baseline_at_cutoff']['value'] == 8
      and all(kri[k]['baseline_at_cutoff']['value'] is None for k in ['K02', 'K03', 'K04', 'K05', 'K06', 'K07', 'K09', 'K10'])
      and kri['K08']['baseline_at_cutoff']['value'] == (date(2026, 11, 30) - date(2026, 6, 30)).days == 153)
check('K05 : âge du point propre, seuils par tolérance et objectif de service',
      {x['scope']: (x['warning_minutes'], x['critical_minutes']) for x in kri['K05']['faceted_thresholds']}
      == {sid: (v[3], v[1]) for sid, v in expected.items()})
check('K09 : alarme de canal distincte des objectifs métier',
      {x['scope']: (x['warning_minutes'], x['critical_minutes']) for x in kri['K09']['faceted_thresholds']}
      == {'mobile/portail/GED': (30, 120), 'SV01': (180, 360), 'SV02': (540, 1080), 'SV03': (1080, 2160)})
check('Références KRI de chaque risque bidirectionnelles',
      all(set(r['governance_sprint6']['kri_ids']) == {k for k, v in kri.items() if r['id'] in v['risk_ids']}
          and r['governance_sprint6']['acceptance_record_id'] == acc[r['id']]['id'] for r in risks.values()))
reviews = read('data/review_monitoring_framework.json')
check('Cinq périodicités et huit déclencheurs attribués',
      len(reviews['periodic_reviews']) == 5 and len(reviews['triggers']) == 8
      and has_fields(reviews['periodic_reviews'], ['id', 'frequency', 'owner', 'evidence'])
      and has_fields(reviews['triggers'], ['id', 'trigger', 'owner', 'response']))

# Jeux synthétiques seulement : aucun horodatage d'incident ou accord réel.
fixtures = {'kind': 'JEUX_SYNTHETIQUES_SANS_EXECUTION_SI', 'actual_operations': False}
fixtures['rto_minutes'] = elapsed_minutes('2026-12-01T00:00:00+01:00', '2026-12-01T05:00:00+00:00')
check('Horloges : conversion des fuseaux et durée totale de 6 h', fixtures['rto_minutes'] == 360)
check('Horloges : valeur inconnue reste inconnue', elapsed_minutes(None, '2026-12-01T00:00:00+00:00') is None)
check('Horloges : dates naïves et chronologie inversée rejetées',
      rejects(lambda: elapsed_minutes('2026-12-01T00:00:00', '2026-12-01T01:00:00'))
      and rejects(lambda: elapsed_minutes('2026-12-01T02:00:00+00:00', '2026-12-01T01:00:00+00:00')))
check('Date D absente : aucune expiration ou revue effective fabriquée',
      acceptance_dates(None, 'Critique') == {'expires_on': None, 'review_on': None})
fixtures['critical_dates'] = acceptance_dates('2026-12-18', 'Critique')
fixtures['high_dates'] = acceptance_dates('2026-12-18', 'Élevé')
check('Signature fictive : plafonds calendaires Critique et Élevé corrects',
      fixtures['critical_dates'] == {'expires_on': '2027-01-17', 'review_on': '2026-12-25'}
      and fixtures['high_dates'] == {'expires_on': '2027-03-18', 'review_on': '2027-01-17'})
check('Échéance antérieure prime et condition déjà expirée rejetée',
      acceptance_dates('2026-12-18', 'Critique', ['2026-12-21'])
      == {'expires_on': '2026-12-21', 'review_on': '2026-12-21'}
      and rejects(lambda: acceptance_dates('2026-12-18', 'Critique', ['2026-12-17'])))
check('Taux : périmètre absent ou vide reste non mesuré, taux valable exact',
      safe_percentage(0, None) is None and safe_percentage(0, 0) is None
      and safe_percentage(2, 20) == 10 and rejects(lambda: safe_percentage(3, 2)))
w = {'operator': '>=', 'value': 1}
c = {'operator': '>=', 'value': 2}
check('KRI : inconnu, zéro, alerte, critique et signal bloquant distingués',
      [indicator_state(x, w, c) for x in [None, 0, 1, 2]]
      == ['NON_MESURE', 'SOUS_SEUIL', 'ALERTE', 'CRITIQUE']
      and indicator_state(None, w, c, True) == 'CRITIQUE')
check('KRI : valeurs négatives, non finies et booléennes rejetées',
      all(rejects(lambda v=v: indicator_state(v, w, c)) for v in [-1, float('nan'), float('inf'), True]))
check('KRI : paramètres de seuil incohérents rejetés',
      rejects(lambda: indicator_state(1, {'operator': '??', 'value': 1}, c))
      and rejects(lambda: indicator_state(1, c, w)))
fixtures['K05_age_60_minutes'] = {sid: evaluate_indicator(kri['K05'], 60, sid) for sid in expected}
check('K05 : 60 min est critique déclaration, alerte paiement, sous seuil émission',
      fixtures['K05_age_60_minutes'] == {'SV01': 'CRITIQUE', 'SV02': 'ALERTE', 'SV03': 'SOUS_SEUIL'})
check('K09 : canal et service utilisent bien des seuils différents',
      evaluate_indicator(kri['K09'], 180, 'mobile') == 'CRITIQUE'
      and evaluate_indicator(kri['K09'], 180, 'SV01') == 'ALERTE'
      and evaluate_indicator(kri['K09'], 360, 'SV01') == 'CRITIQUE'
      and rejects(lambda: evaluate_indicator(kri['K09'], 180))
      and rejects(lambda: evaluate_indicator(kri['K05'], 60, 'inconnu')))

reqs = read('data/requirements_matrix.json')
check('67 exigences uniques et huit exigences Sprint 6 rattachées aux artefacts',
      len(reqs) == len({x['id'] for x in reqs}) == 67
      and all(any(x['id'] == f'EX{i}' and x['completion_evidence'] for x in reqs) for i in range(60, 68)))
for current, archived in [('analysis/registre_hypotheses.md', 'registre_hypotheses.md'),
                          ('analysis/journal_decisions.md', 'journal_decisions.md'),
                          ('sources/inventaire_sources.md', 'inventaire_sources.md')]:
    check('Historique conservé : ' + current,
          text(current).startswith((HISTORY / archived).read_text(encoding='utf-8-sig')))
source_inv = read('data/source_inventory.json')
new_source = source_inv.pop('sprint6_notification_research')
check('Ancien inventaire intact, recherche officielle ajoutée séparément',
      source_inv == json.loads((HISTORY / 'source_inventory.json').read_text(encoding='utf-8-sig'))
      and {x['id'] for x in new_source['sources']} == set(sources))
readables = ['analysis/pra_cyber_R02.md', 'analysis/objectifs_reprise.md',
             'analysis/exercice_restauration_crise.md', 'analysis/acceptations_proposees.md',
             'analysis/communication_consultation.md', 'analysis/notifications_obligations.md',
             'analysis/kri_surveillance.md', 'analysis/revues_declencheurs.md',
             'sources/recherche_notifications_sprint6.md', 'README.md']
check('Neuf restitutions lisibles et README présents en UTF-8',
      all(len(text(p)) > 500 and '\ufffd' not in text(p) for p in readables))
broken = []
for filename in readables:
    for link in re.findall(r'\]\(([^)]+)\)', text(filename)):
        link = unquote(link.split('#')[0].strip('<>'))
        if not link or urlparse(link).scheme:
            continue
        # Rapport produit à la fin de cette exécution, y compris au premier lancement.
        if link == 'results/validation_sprint6.md':
            continue
        if not (ROOT / filename).parent.joinpath(link).exists() and not (ROOT / link).exists():
            broken.append((filename, link))
check('Liens Markdown locaux résolus', not broken, repr(broken))
table_errors = []
for filename in [p for p in readables if p != 'README.md'] + ['PROJECT_STATE.md']:
    columns = None
    for number, line in enumerate(text(filename).splitlines(), 1):
        if not line.startswith('|'):
            columns = None
            continue
        count = len(re.split(r'(?<!\\)\|', line)) - 2
        if columns is None:
            columns = count
        elif columns != count:
            table_errors.append((filename, number, columns, count))
check('Tableaux des nouveaux livrables : colonnes et séparateurs cohérents',
      not table_errors, repr(table_errors))

out = ROOT / 'results'
(out / 'sprint6/design_rule_checks.json').write_text(
    json.dumps(fixtures, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
passed = sum(x['passed'] for x in checks)
report = {'date': '2026-12-18', 'sprint': 6, 'checks_passed': passed,
          'checks_total': len(checks), 'status': 'PASS' if passed == len(checks) else 'FAIL',
          'scope': 'Conservation, cohérence documentaire, arithmétique et jeux synthétiques.',
          'limitations': ['Aucun test de restauration, exercice de crise ou mesure KRI réel.',
              'Aucune acceptation, signature, notification ou consultation réalisée.',
              'Aucune certification juridique exhaustive ni preuve de capacité technique.',
              'Les empreintes prouvent la conservation des fichiers, pas la véracité du cas.'],
          'checks': checks}
(out / 'validation_sprint6.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
md = ['# Validation Sprint 6', '', f"**{passed}/{len(checks)} contrôles réussis — {report['status']}.**", '',
      report['scope'], '', 'Ces vérifications ne constituent pas un exercice de reprise ni une autorisation.', '',
      '| Contrôle | Résultat | Détail |', '|---|---|---|']
md += ['| ' + x['check'].replace('|', '/') + ' | ' + ('OK' if x['passed'] else 'ÉCHEC')
       + ' | ' + x['detail'].replace('|', '/') + ' |' for x in checks]
md += ['', 'Limites :', ''] + ['- ' + s for s in report['limitations']]
md += ['', 'Reproduction : `python -X utf8 analysis/validate_sprint6.py` depuis la racine du projet.',
       'Jeux synthétiques : `results/sprint6/design_rule_checks.json` ; aucun résultat opérationnel.']
(out / 'validation_sprint6.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
for x in checks:
    if not x['passed']:
        print('ECHEC:', x['check'], x['detail'])
print(f'{passed}/{len(checks)} contrôles Sprint 6 ; aucun exercice ou accord réel.')
sys.exit(0 if passed == len(checks) else 1)
