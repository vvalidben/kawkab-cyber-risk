"""Normalise uniquement les données de l'énoncé, sans cotation ni estimation."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raw = json.loads((ROOT / 'data/source_extraction.json').read_text(encoding='utf-8'))
slides = {s['number']: [p for p in s['paragraphs'] if p.strip()] for s in raw['slides']}

def save(name, data):
    (ROOT / 'data' / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

limits = [
    'La couverture déclarée ne démontre ni bon fonctionnement ni efficacité. L’absence de gestion par la compagnie n’établit pas l’absence de protection déployée par les agents eux-mêmes.',
    'MFA VPN salariés uniquement ; aucune MFA généralisée établie.',
    'Possibilité de cumul de fonctions ; ne démontre pas un détournement par ce gestionnaire.',
    'Exposition corrigée ; aucune exécution prouvée de la revue ; pas de vol établi.',
    'Ne pas interpréter « patchés par l’éditeur » comme preuve de correction des huit retards.',
    'Défaut d’autorisation interbanque constaté au test ; exploitation réelle non établie.',
    'Déclarations suspectes, et non fraudes prouvées ; échantillonnage d’efficacité inconnue.',
    'Habilitation et lacune contractuelle établies ; clauses non fournies intégralement.',
    'SOC 24/7 existant ; couverture partielle ; moyenne de qualification, pas délai maximal.',
    'Autorisation non retrouvée, et non absence juridiquement démontrée ; pays non précisé.',
    'Réplication différente d’une sauvegarde ; contrat de sauvegarde GED non vérifié.',
    'Immutabilité non démontrée ; ne pas affirmer que toutes les copies ont été supprimées.',
    'Test de bascule, sans preuve de reprise sûre après compromission ; mobile hors test.',
    'Tolérances déclarées par les métiers ; ne pas les confondre avec une capacité testée.',
    'Cellule définie ; exercice ancien ; procédure d’information manquante, pas absence totale de gestion de crise.'
]
evidence = []
for slide in (5, 6, 7):
    for i, text in enumerate(slides[slide]):
        if re.fullmatch(r'P\d{2}', text):
            evidence.append({'id': text, 'source_slide': slide,
                             'source_date_verbatim': slides[slide][i+1],
                             'finding_verbatim': slides[slide][i+2],
                             'nature': 'Fait du cas fictif, non audit indépendant',
                             'interpretation_limit': limits[int(text[1:])-1]})
save('audit_evidence.json', evidence)

incident_limits = [
    'Incident chez un agent ; pas de compromission du portail démontrée ; perte compagnie inconnue.',
    '14 détournements avérés ; 6 + 5 + 3 = 14 ; ne pas compter trois fois les canaux.',
    '45 kMAD observés pour cet incident ; le taux indicatif de 30 kMAD/h ne remplace pas cette perte.',
    '8 200 documents et environ 2 500 assurés sont deux dénominateurs ; consultation non établie.',
    '4 signalements, 1 compte compromis confirmé ; 300 contrats consultés ; enquête ouverte.'
]
incidents = []
for i, text in enumerate(slides[8]):
    if re.fullmatch(r'I\d{2}', text):
        incidents.append({'id': text, 'source_slide': 8,
                          'observation_verbatim': slides[8][i+1],
                          'consequence_verbatim': slides[8][i+2],
                          'interpretation_limit': incident_limits[int(text[1:])-1]})
save('incidents.json', incidents)

financial_specs = [
    ('F01', 'Indisponibilité appli / portail', 30, 30, 'kMAD/heure'),
    ('F02', 'Interruption du progiciel central', 120, 120, 'kMAD/heure'),
    ('F03', 'Réponse à incident majeur', 300, 800, 'kMAD/événement'),
    ('F04', 'Fraude au règlement de sinistre', 15, 80, 'kMAD/cas'),
    ('F05', 'Exposition de données', 50, 150, 'MAD/dossier concerné'),
]
financial = []
for ident, label, low, high, unit in financial_specs:
    i = slides[9].index(label)
    financial.append({'id': ident, 'source_slide': 9, 'item_verbatim': label,
                      'value_verbatim': slides[9][i+1], 'caution_verbatim': slides[9][i+2],
                      'low': low, 'high': high, 'unit': unit,
                      'nature': 'Estimation indicative fournie par l’énoncé, pas perte observée'})
save('financial_inputs.json', {'mad_per_kmad': 1000, 'budget_year_one_kmad': 2200,
                               'budget_source_slide': 2, 'inputs': financial})

p = slides[10]
start = p.index('EDR et SOC étendus (cloud, portail)')
controls = []
for j in range(12):
    i = start + 2*j
    controls.append({'id': f'M{j+1:02}', 'source_slide': 10,
                     'label_verbatim': p[i], 'cost_year_one_kmad': int(p[i+1]),
                     'status': 'Mesure candidate, non sélectionnée, non mise en œuvre',
                     'cost_scope': 'CAPEX + OPEX année 1 ; coût pédagogique'})
save('candidate_measures.json', controls)

save('recovery_source_inputs.json', {
    'source_slide': 7,
    'business_tolerances': [
        {'service': 'Déclaration de sinistre', 'maximum_interruption_hours': 8, 'tolerated_data_loss_minutes': 30},
        {'service': 'Règlements', 'maximum_interruption_hours': 24, 'tolerated_data_loss_minutes': 60},
        {'service': 'Émission de contrats', 'maximum_interruption_hours': 48, 'tolerated_data_loss_minutes': 240}],
    'test_march_2026': {'core_failover_hours': 12, 'core_measured_loss_minutes': 60,
                        'ged_host_test_report_provided': True, 'mobile_tested': False},
    'replication_core_minutes': 30,
    'caution': 'Ces tolérances métier ne sont pas des RTO/RPO approuvés. La bascule ne démontre pas une restauration sûre après compromission.'})

lines = ['# Registre des éléments d’audit et incidents', '',
         'Reprise exacte des constats de l’énoncé. Les limites sont des annotations de l’analyste.', '',
         '## Éléments d’audit', '']
for e in evidence:
    lines += [f"### {e['id']} — diapositive {e['source_slide']}", '',
              f"**Source du cas :** {e['source_date_verbatim']}", '',
              e['finding_verbatim'], '', '**Limite de lecture :** ' + e['interpretation_limit'], '']
lines += ['## Incidents et signaux', '']
for e in incidents:
    lines += [f"### {e['id']} — diapositive 8", '', e['observation_verbatim'], '',
              e['consequence_verbatim'], '', '**Limite de lecture :** ' + e['interpretation_limit'], '']
(ROOT / 'analysis/registre_preuves.md').write_text('\n'.join(lines), encoding='utf-8')
print(f'{len(evidence)} preuves ; {len(incidents)} incidents/signaux ; {len(financial)} entrées financières ; {len(controls)} mesures candidates.')
