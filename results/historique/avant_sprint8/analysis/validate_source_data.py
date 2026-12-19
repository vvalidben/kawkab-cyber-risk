"""Contrôles documentaires ; n'atteste pas la validation de l'étude future."""
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
checks = []

def read(name):
    return json.loads((ROOT / 'data' / name).read_text(encoding='utf-8'))

def check(label, condition, detail):
    checks.append({'check': label, 'passed': bool(condition), 'detail': detail})

source = ROOT / 'sources/Kawkab_Assurances_Enonce_EMSI.pptx'
original = Path('C:/Users/us/Downloads/Kawkab_Assurances_Enonce_EMSI.pptx')
raw = read('source_extraction.json')
digest = hashlib.sha256(source.read_bytes()).hexdigest()
check('Copie inchangée', original.exists() and digest == hashlib.sha256(original.read_bytes()).hexdigest(), digest)
check('Empreinte du manifeste', raw['sha256'] == digest, digest)
with ZipFile(source) as z:
    check('Intégrité du paquet OOXML', z.testzip() is None, 'Contrôle CRC de toutes les entrées ZIP')
check('21 diapositives ordonnées', [s['number'] for s in raw['slides']] == list(range(1,22)), 'Ordre provenant de presentation.xml et de ses relations')
check('Absence de notes substantielles détectées', all(not s['notes'] for s in raw['slides']), 'Extraction des 21 relations de slides ; placeholders exclus')
check('Inventaire des médias', raw['embedded_parts'] == [], 'Aucun média, graphique ou SmartArt embarqué ; schémas en formes, non validés visuellement')

audit = read('audit_evidence.json')
incidents = read('incidents.json')
check('P01 à P15 uniques et complets', [e['id'] for e in audit] == [f'P{i:02}' for i in range(1,16)], f'{len(audit)} constats')
check('I01 à I05 uniques et complets', [e['id'] for e in incidents] == [f'I{i:02}' for i in range(1,6)], f'{len(incidents)} incidents/signaux')
check('Transcription des constats', all(e['finding_verbatim'] in raw['slides'][e['source_slide']-1]['paragraphs'] for e in audit), 'Comparaison au texte OOXML')
check('Transcription des conséquences', all(e['consequence_verbatim'] in raw['slides'][7]['paragraphs'] for e in incidents), 'Comparaison au texte OOXML')

financial = read('financial_inputs.json')
check('Budget MAD/kMAD', financial['budget_year_one_kmad'] * financial['mad_per_kmad'] == 2200000, '2 200 kMAD × 1 000 = 2 200 000 MAD')
check('Unités financières conservées', [(e['low'],e['high'],e['unit']) for e in financial['inputs']] == [(30,30,'kMAD/heure'),(120,120,'kMAD/heure'),(300,800,'kMAD/événement'),(15,80,'kMAD/cas'),(50,150,'MAD/dossier concerné')], 'F05 reste en MAD ; pas de conversion tacite en kMAD')
check('Entrées financières sourcées', all(e['value_verbatim'] in raw['slides'][8]['paragraphs'] and e['caution_verbatim'] in raw['slides'][8]['paragraphs'] for e in financial['inputs']), 'Valeurs et précautions exactes de la diapositive 9')

measures = read('candidate_measures.json')
expected = [380,450,160,260,300,600,250,200,520,150,220,180]
check('12 mesures et coûts du catalogue', len(measures)==12 and [m['cost_year_one_kmad'] for m in measures] == expected, f'Total catalogue = {sum(m["cost_year_one_kmad"] for m in measures)} kMAD ; aucune sélection effectuée')
check('Mesures non présumées mises en œuvre', all(m['status']=='Mesure candidate, non sélectionnée, non mise en œuvre' for m in measures), 'Le catalogue est distinct des contrôles existants')

structure = (ROOT / 'slides/structure_proposee_22_slides.md').read_text(encoding='utf-8')
rows = re.findall(r'^\| (\d{2}) \|.*?\| ([ABCD]) \| (\d+) \|$', structure, re.M)
check('22 slides principales proposées', [int(r[0]) for r in rows] == list(range(1,23)), 'Structure explicitement proposée ; aucune présentation finale créée')
check('20 minutes et quatre voix', sum(int(r[2]) for r in rows)==1200 and all(sum(int(r[2]) for r in rows if r[1]==v)==300 for v in 'ABCD'), '1 200 secondes ; 300 secondes par voix')

matrix = (ROOT / 'analysis/matrice_exigences_validation.md').read_text(encoding='utf-8')
check('Exigences identifiées', re.findall(r'^\| (EX\d{2}) \|', matrix, re.M) == [f'EX{i:02}' for i in range(1,33)], '32 exigences ; états différenciés')
summary = {'date': '2026-12-18', 'case_cutoff': '2026-11-30',
           'scope': 'Collecte documentaire uniquement ; pas validation de l’analyse finale',
           'checks_passed': sum(c['passed'] for c in checks), 'checks_total': len(checks),
           'open_validation': 'Lecture visuelle des schémas et slides non accomplie ; essais PowerPoint infructueux',
           'checks': checks}
(ROOT / 'results/validation_collecte.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines = ['# Validation du lot documentaire', '', f"Date : {summary['date']} ; arrêté du cas : {summary['case_cutoff']}.", '',
         summary['scope'] + '.', '', f"Résultat : {summary['checks_passed']}/{len(checks)} contrôles documentaires réussis.", '',
         '| Contrôle | Résultat | Détail |', '|---|---|---|']
lines += [f"| {c['check']} | {'OK' if c['passed'] else 'ÉCHEC'} | {c['detail']} |" for c in checks]
lines += ['', '## Réserve de visualisation', '',
          'La tentative de rendu par COM PowerPoint a échoué avec 0x80070520. PowerPoint a ensuite été lancé via l’interface Windows, mais sa fenêtre a disparu pendant la tentative d’ouverture. Aucun rendu de l’énoncé n’a été produit. Aucune lecture visuelle réussie du fichier n’est revendiquée.', '',
          'Les contrôles ci-dessus ne prouvent ni la qualité des futures cotations, ni l’exactitude juridique, ni l’efficacité de mesures futures. La lecture visuelle doit être terminée avant l’analyse substantielle.']
(ROOT / 'results/validation_collecte.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"{summary['checks_passed']}/{len(checks)} contrôles documentaires réussis. Réserve visuelle ouverte.")
if not all(c['passed'] for c in checks):
    raise SystemExit(1)
