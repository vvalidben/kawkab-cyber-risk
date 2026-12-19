"""Restitution Sprint 7 : données figées, contenu français, notes et préparation orale.

Génère une spécification de présentation éditable pour l'API PowerPoint locale.
Aucun chiffre de résultat n'est recalculé ou remplacé dans les anciens registres.
"""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json
import math
import re
import gzip
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'analysis'))
from french_text import french_text

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'slides/build'
OUT = ROOT / 'deliverables'
BUILD.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)


def read(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8-sig'))


def save(p, value):
    (ROOT / p).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def fr(x, decimals=0):
    return f'{x:,.{decimals}f}'.replace(',', ' ').replace('.', ',')


def clean(s):
    return french_text(str(s)).replace(' · ', ', ').replace('⇒', ' : ').replace('→', ' puis ').replace('restrictre','restreindre')


risk_doc = read('data/risk_register.json')
risks = {r['id']: r for r in risk_doc['risks']}
order = risk_doc['ranked_current_risk_ids']
finance = read('results/finance/model_results.json')
fin = finance['risks']
budget = read('data/treatment_budget.json')
portfolio = read('data/treatment_portfolio.json')
measures = {m['id']: m for m in portfolio['measures']}
legal = read('data/legal_register.json')
law = {j['id']: j for j in legal['retained_obligations']}
lsources = {j['id']: j for j in legal['sources']}
notifications = read('data/notification_legal_register.json')
evidence = read('data/audit_evidence.json')
incidents = read('data/incidents.json')
controls = read('data/existing_controls.json')['controls']
inventory = read('data/service_asset_inventory.json')
roadmap = read('data/treatment_roadmap.json')
objectives = read('data/recovery_service_objectives.json')
pra = read('data/cyber_recovery_plan.json')
exercise = read('data/recovery_exercise_plan.json')
acceptance = read('data/proposed_acceptance_records.json')['records']
kri = read('data/kri_register.json')['indicators']
com = read('data/communication_consultation_plan.json')
criteria = read('data/scoring_framework.json')
inputs = read('data/financial_model_inputs.json')
sensitivity = read('results/finance/sensitivity_ale.json')
decisions = read('data/assessment_decision_points.json')

# Réconciliation indépendante des champs effectivement présentés.
assert set(risks) == {f'R{i:02}' for i in range(1, 13)}
assert sum(m['cost_year_one_kmad'] for m in measures.values()) == 3670
assert sum(m['cost_year_one_kmad'] for m in measures.values() if m['selected']) == 2120
assert budget['headroom_kmad'] == 80
assert len(evidence) == 15 and len(incidents) == 5
for r in risks.values():
    for a in [*r['assessment'].values(), r['target_residual']]:
        if not isinstance(a, dict) or 'results' not in a:
            continue
        for point, result in a['results'].items():
            assert result['score'] == a['likelihood']['levels'][point] * result['impact']
for f in fin.values():
    a = f['analytical']; s = f['simulated']
    assert math.isclose(a['sle_kmad_per_event'] * a['aro_events_per_year'], a['ale_kmad_per_year'])
    assert s['median'] <= s['p90'] <= s['p95'] <= s['p99']
    assert abs(s['difference_in_standard_errors']) < 2

paths = []
for folder in ['data', 'analysis', 'models', 'sources', 'results/finance']:
    paths += [p for p in (ROOT / folder).rglob('*') if p.is_file()
              and '__pycache__' not in p.parts and p.suffix not in ['.pyc']]
manifest = {'date': '2026-12-18', 'case_cutoff': '2026-11-30',
            'purpose': 'Gel des sources utilisées avant restitution Sprint 7',
            'files': [{'path': p.relative_to(ROOT).as_posix(), 'sha256': sha256(p.read_bytes()).hexdigest()}
                      for p in sorted(paths)]}
if not (BUILD / 'input_manifest.json').exists():
    save('slides/build/input_manifest.json', manifest)
save('slides/frozen_results.json', {'date': '2026-12-18', 'case_cutoff': '2026-11-30',
    'risk_register': risk_doc, 'financial_results': finance, 'budget': budget,
    'criteria': criteria, 'legal_register': legal, 'notification_register': notifications,
    'treatment_portfolio': portfolio, 'recovery_objectives': objectives,
    'acceptance_records': acceptance, 'assumptions_inputs': inputs})

NAVY = '173448'; TEAL = '007F86'; INK = '253B49'; MUTED = '586D79'
COLORS = {'Faible': 'DDEBDD', 'Modéré': 'FFF0BC', 'Élevé': 'FFD1A4', 'Critique': 'EBA5A0'}
slides = []


def slide(title, topic, subtitle='', cues=None, sources=None, main=False):
    s = {'title': title, 'topic': topic, 'subtitle': subtitle, 'main': main,
         'elements': [], 'cues': cues or [], 'sources': sources or [], 'source_footer': ''}
    slides.append(s)
    return s


def text(s, value, x, y, w, h, size=18, bold=False, color=INK, role='Body', align='left', fill=None):
    e = {'kind': 'text', 'text': clean(value), 'x': x, 'y': y, 'w': w, 'h': h,
         'size': size, 'bold': bold, 'color': color, 'role': role, 'align': align}
    if fill: e['fill'] = fill
    s['elements'].append(e)
    return e


def table(s, headers, rows, x=48, y=137, w=864, h=320, widths=None, size=16, bands=None):
    s['elements'].append({'kind': 'table', 'headers': headers,
        'rows': [[clean(c) for c in row] for row in rows], 'x': x, 'y': y, 'w': w, 'h': h,
        'widths': widths, 'size': size, 'bands': bands or []})


def panel(s, title, body, x, w, y=142, size=18, h=285):
    text(s, title, x, y, w, 33, 20, True, NAVY, 'Panel heading')
    text(s, body, x, y + 46, w, h - 46, size)


def note(s, message, color=TEAL):
    text(s, message, 48, 469, 864, 30, 13, True, color)


def footer(s, message):
    s['source_footer'] = clean(message)


def score(rid, state):
    a = risks[rid]['target_residual'] if state == 'target' else risks[rid]['assessment'][state]
    c = a['results']['central']
    return a['likelihood']['levels']['central'], c['impact'], c['score'], c['decision_band']


def band_counts(state):
    return dict(Counter(score(r, state)[3] for r in risks))


def chart(s, title, categories, series, x=48, y=157, w=540, h=290, kind='column',
          unit='kMAD/an', source='', percent=False, numeric_x=None, show_labels=True):
    s['elements'].append({'kind': 'chart', 'chart_type': kind, 'title': title,
        'categories': categories, 'series': series, 'x': x, 'y': y, 'w': w, 'h': h,
        'unit': unit, 'source': source, 'percent': percent, 'numeric_x': numeric_x,
        'show_labels': show_labels})


def case_source(ids, slides_text):
    return f'Énoncé Kawkab Assurances, diapositives {slides_text}. Éléments : {ids}.'


short = {'R01': 'Compte intermédiaire usurpé', 'R02': 'Rançongiciel du cœur',
 'R03': 'Altération par accès éditeur', 'R04': 'Exploitation d’un correctif en retard',
 'R05': 'Paiement détourné par RIB', 'R06': 'Lecture interbanques via API',
 'R07': 'Exposition publique GED', 'R08': 'Réutilisation par un tiers étranger',
 'R09': 'Saturation mobile', 'R10': 'Sinistre avec images manipulées',
 'R11': 'Panne cloud ou dépendance', 'R12': 'Copies et identités compromises'}

durations = [20,75,40,80,85,45,55,65,65,70,60,65,45,40,40,50,70,45,55,40,40,50]
assert sum(durations) == 1200

# Les 22 diapositives principales, couverture comprise.
s = slide('Kawkab Assurances\nDécisions sur le risque cyber', 'Couverture',
          'Comité des risques, mission de conseil académique EMSI', main=True,
          cues=['Nous proposons un programme de douze mois et des décisions de gouvernance. Le dossier distingue les faits du cas, les hypothèses de l’analyste et les autorisations qui restent à donner.',
                'Les quatre consultants présentent une seule démarche ISO/IEC 27005:2022, avec NIST SP 800-30 pour l’identification et l’analyse. La structure de réponse est proposée, aucun modèle officiel de 22 diapositives n’a été fourni.'],
          sources=[case_source('mandat, format et budget', '1–3,18–21'), 'sources/instructions_utilisateur.txt'])
s['layout'] = 'cover'
text(s, 'Arrêté des faits : 30 novembre 2026', 58, 355, 830, 32, 19)
text(s, 'Horizon actuel : 1er décembre 2026 au 30 novembre 2027', 58, 399, 830, 27, 16)
text(s, '18 décembre 2026', 58, 456, 600, 28, 15, role='Date')

s=slide('Traiter les causes, garder les réserves', 'Synthèse exécutive',
 'Le portefeuille réduit certains chemins d’attaque. L’acceptabilité globale reste à démontrer', main=True,
 cues=['Les douze scénarios sont actuellement Élevés ou Critiques selon les critères proposés. Les cinq Critiques comprennent trois scénarios à impact 5, qui restent Critiques même si leur produit V×I vaut 15.',
       'La recommandation porte sur sept lots complets du catalogue. La marge ne prouve pas que tous les besoins hors catalogue sont couverts. Aucune mesure proposée n’est comptée dans l’état actuel.',
       'DP1 permet de préparer les actions sous conditions de preuve et de financement. DP2 demeure négatif, y compris après traitement : les cibles restent de confiance C.'],
 sources=['data/risk_register.json, états actuels et cibles', 'data/assessment_decision_points.json, DP1 et DP2', 'data/treatment_budget.json'])
panel(s,'12 scénarios à traiter','5 Critiques\n7 Élevés\n\nAucune acceptation ordinaire proposée',48,390,size=22)
panel(s,'2 120 kMAD proposés','Budget disponible : 2 200 kMAD\nMarge : 80 kMAD\n\nCible : 3 Critiques, 8 Élevés, 1 Modéré',510,402,size=21)
note(s,'Décision demandée : arbitrer le programme, les moyens manquants et les pouvoirs de décision')
footer(s,'Énoncé, diapositive 10, catalogue. Registres réconciliés R01–R12, DP1/DP2')

s=slide('Un périmètre métier et des propriétaires', 'Périmètre et parties prenantes',
 'Assurance marocaine multicanal, 1,1 million d’assurés et 420 intermédiaires',main=True,
 cues=['La compagnie compte 900 salariés et 300 000 utilisateurs de l’application. Elle traite environ 1 200 déclarations par jour. Ces volumes éclairent la matérialité sans devenir automatiquement une population exposée.',
 'Les propriétaires métier proposent et portent les décisions. La DSI et le RSSI apportent la preuve technique. Le comité recommande, les autorités mandatées approuvent.',
 'Les risques de souscription et de placement restent exclus. La fraude qui exploite le SI entre dans le périmètre.'],sources=[case_source('mandat et contexte', '2–4'), 'data/service_asset_inventory.json'])
panel(s,'Périmètre','Cœur contrats et sinistres, mobile, portail, API\nGED cloud, identité et privilèges\nCopies, Rabat et fournisseurs\nFraude exploitant le SI',48,410,size=18)
panel(s,'Responsabilités proposées','Sinistres : prestations et paiements\nDistribution : contrats et canaux\nAntifraude : authenticité des dossiers\nDG, Conseil : arbitrages et décisions\nConformité, risques, DSI/RSSI : instruction',514,398,size=18)
note(s,'Exclusions : souscription et placements. Aucun titulaire ou mandat individuel n’est présumé')
footer(s,'Énoncé, diapositives 2–4. Inventaire des services et propriétaires proposés')

s=slide('Des obligations directes, des champs à qualifier','Obligations légales',
 'Le droit n’est pas déduit du score de risque. Les conditions d’applicabilité restent explicites',main=True,
 cues=['Les quatre obligations de la loi 09-08 sont distinctes : sécurité, sous-traitance, formalités de traitement et transferts internationaux. L’absence de pièce retrouvée ne prouve pas à elle seule une infraction.',
 'Le code des assurances et les dispositions ACAPS fondent la gouvernance, la reprise et les relations avec les prestataires. L’instruction cyber prend effet le 1er janvier 2024, selon son article 22.',
 'La loi 05-20 a plusieurs branches. Le statut public ou IIV de Kawkab n’est pas établi. Les rôles d’opérateur ou prestataire numérique doivent aussi être qualifiés. Ni une assurance en ligne ni un hébergement européen ne suffisent à conclure.',
 'La DNSSI et le décret cloud restent conditionnels. Aucun délai général de notification de violation de 72 h n’a été identifié dans la loi 09-08 consultée. Les textes, dates et réserves figurent dans les annexes juridiques.'],
 sources=[law[k]['official_text_title']+', '+law[k]['exact_provision']+' : '+law[k]['official_url'] for k in ['J01','J02','J03','J04','J05','J09','J10','J12']])
table(s,['Champ retenu','Exigence','Provision officielle'],[
 ['09-08','Sécurité proportionnée','Art.23 §1'],['09-08','Sous-traitance écrite et surveillée','Art.23 §2–4'],
 ['09-08','Formalités et actualisation','Art.12,14–15,21–22'],['09-08','Transferts vers l’étranger encadrés','Art.43–44'],
 ['Assurances','Contrôle interne et audit','Code 17-99, art.239-2'],
 ['ACAPS','Reprise sûre et test annuel','P.IN.05/2023, art.16']],h=282,widths=[.16,.49,.35],size=17)
text(s,'05-20, DNSSI et cloud : qualifier le statut, les rôles et les données avant d’imposer leur champ',48,432,864,31,16,True,TEAL)
note(s,'Les notes et annexes juridiques relient chaque affirmation aux textes officiels et aux preuves du cas',MUTED)
footer(s,'CNDP, loi 09-08. ACAPS, code 17-99 et instruction P.IN.05/2023. Articles ci-dessus, URLs dans les notes')

s=slide('Des critères explicites avant la cotation','Cotation et acceptation',
 'Conventions d’analyste à faire adopter, horizon annuel pour la vraisemblance',main=True,
 cues=['V estime la probabilité d’au moins une réalisation avec la conséquence définie, entre le 1er décembre 2026 et le 30 novembre 2027. V ne représente ni un nombre de cas ni une ARO.',
 'L’impact est le maximum de six dimensions. Le plancher I4 impose au moins Élevé, I5 impose Critique. Il faut donc lire la bande de décision en plus du produit.',
 'A signifie preuves récentes et représentatives, B preuves partielles corroborées, C hypothèse déterminante non validée. La confiance ne modifie pas silencieusement V. Le circuit d’acceptation suit la borne haute crédible.',
 'La démarche suit ISO/IEC 27005:2022. NIST SP 800-30 soutient la construction cause/événement/conséquence. Nous n’avons pas eu accès au texte payant ISO et n’en inventons aucune clause.'],
 sources=['data/scoring_framework.json v1, H17–H21', 'analysis/methodologie_criteres.md',
 'ISO, fiche de la norme : https://www.iso.org/standard/80585.html', 'NIST SP 800-30 Rev.1 : https://csrc.nist.gov/pubs/sp/800/30/r1/final'])
table(s,['V','Probabilité annuelle','Impact financier par épisode'],[
 ['1','< 5 %','< 100 kMAD'],['2','5 à < 20 %','100 à < 500 kMAD'],['3','20 à < 50 %','500 à < 1 500 kMAD'],
 ['4','50 à < 80 %','1 500 à < 5 000 kMAD'],['5','80 à 100 %','≥ 5 000 kMAD']],w=550,h=246,widths=[.1,.42,.48],size=17)
panel(s,'S = V × I maximal','Dimensions : opérations, finance, vie privée, intégrité, droit et réputation\n\nI4 : au moins Élevé\nI5 : Critique',641,271,y=137,size=17,h=250)
text(s,'Bandes brutes : 1–4 Faible, 5–9 Modéré, 10–15 Élevé, 16–25 Critique',48,407,864,29,17)
note(s,'Confiance A/B/C séparée du score. Une obligation impérative applicable ne se négocie pas par acceptation')
footer(s,'Critères v1 et hypothèses H17–H21. ISO/IEC 27005:2022 et NIST SP 800-30 Rev.1, références en notes')

s=slide('Les prestations reposent sur des actifs communs','Services et actifs critiques',
 'Les besoins de confidentialité, intégrité et disponibilité utilisent ici une échelle distincte de 1 à 3',main=True,
 cues=['Les actifs métier sont les contrats, dossiers de sinistres, bénéficiaires et documents. Le progiciel, l’IAM et la GED sont des supports techniques. Cette séparation permet de garder un propriétaire métier.',
 'Une déclaration doit être distinguée de l’instruction complète. Les maxima 8/24/48 h ne sont pas les objectifs de tous les canaux, ni ceux d’une modification de RIB.',
 'Les dépendances partagées créent des défaillances communes : identité, DNS, réseau, éditeur, clés et copies. Les exigences proposées d’actifs restent à valider avec les métiers.'],sources=[case_source('services et tolérances P14', '3–4,7'), 'data/service_asset_inventory.json'])
table(s,['Service','Actif métier','Supports et dépendances','C/I/D'],[
 ['Déclaration','Dossier et pièces','Cœur, GED, IAM, canaux, DNS','3/3/3'],
 ['Paiement','Bénéficiaire, RIB, ordre','Cœur, habilitations, banques exécutantes','2/3/3'],
 ['Émission','Contrats et garanties','Cœur, portail, API, IAM, éditeur','2/3/2'],
 ['Relation et consultation','Identité et documents','Mobile, portail, centre d’appels, cloud','Selon données']],h=270,widths=[.17,.24,.46,.13],size=17)
text(s,'Casablanca et Rabat partagent des dépendances. La GED et le mobile ont aussi leur propre chaîne cloud',48,430,864,42,18,True,TEAL)
footer(s,'Énoncé, diapositives 3–4 et 7, P14. Besoins C/I/D proposés à valider, inventaire détaillé en annexe')

s=slide('Les contrôles existent, leur couverture varie','Dépendances et contrôles existants',
 'La présence d’un composant ne démontre pas son efficacité sur chaque scénario',main=True,
 cues=['L’EDR couvre 88 % des postes compagnie et 65 % des serveurs selon l’inventaire. Nous ne concluons pas que tous les agents sont sains ni que les agents externes sont sans protection.',
 'La MFA VPN protège ce chemin salarié, pas automatiquement le portail, les consoles cloud ou l’éditeur. Le WAF et la passerelle API ne démontrent pas une séparation d’autorisation interbanques.',
 'Le SOC opère 24/7 mais n’intègre pas les journaux cloud et portail. Sa qualification moyenne de 4 h ne constitue ni un maximum ni une mesure de confinement.',
 'Le test de bascule du cœur en 12 h est reconnu. Il ne prouve pas la propreté de la reprise après compromission, ni celle du mobile exclu du test.'],sources=[case_source('P01–P02, P05–P06, P09, P11–P13','4–7'), 'data/existing_controls.json, C01–C17'])
table(s,['Contrôle établi dans le cas','Couverture ou résultat','Limite déterminante'],[
 ['EDR','88 % postes, 65 % serveurs','Santé et efficacité non mesurées'],
 ['MFA VPN','Salariés','Portail et privilèges non couverts implicitement'],
 ['SOC 24/7','Qualification moyenne 4 h','Cloud et portail hors intégration'],
 ['Réplication Rabat','Cadence 30 min','Corruption et identité communes possibles'],
 ['Bascule mars 2026','12 h, perte 1 h','Mobile exclu, reprise cyber saine non prouvée']],h=300,widths=[.23,.29,.48],size=17)
note(s,'Les sept mesures du portefeuille restent proposées. Aucun déploiement n’est présumé')
footer(s,'Énoncé, diapositives 4–7, P01–P02, P05–P06, P09, P11–P13. Contrôles C01–C17')

s=slide('Douze scénarios avec des frontières explicites','Scénarios R01–R12',
 'Chaque chaîne relie une cause, un événement et une conséquence métier',main=True,
 cues=['R01 concerne la lecture sous un compte intermédiaire. R03 traite l’altération par privilège éditeur. R05 délimite le paiement détourné, R06 la consultation interbanques et R08 l’usage indu par un tiers étranger.',
 'R02 porte un épisode de rançongiciel central. Sa branche de récupération compromise R12 n’ajoute pas une seconde perte autonome au modèle financier. R04 couvre une panne par exploitation sans reproduire le même épisode de chiffrement.',
 'R10 concerne le faux sinistre ou la majoration par image manipulée, distinct du changement de bénéficiaire d’un dossier légitime. Un cas hybride exige une allocation unique des pertes.',
 'Le manque de détection contribue à plusieurs scénarios. En faire un treizième scénario de perte autonome créerait du double comptage.'],sources=['data/risk_register.json, frontières R01–R12', 'data/risk_traceability.json',case_source('P01–P15 et I01–I05','5–8')])
left='\n\n'.join(f'{rid}  {short[rid]}' for rid in list(risks)[:6])
right='\n\n'.join(f'{rid}  {short[rid]}' for rid in list(risks)[6:])
text(s,left,48,145,415,306,18)
text(s,right,505,145,407,306,18)
note(s,'R12 peut prolonger R02. Les scénarios et les pertes ne sont pas additionnables par défaut')
footer(s,'Énoncé, diapositives 5–8. Chaque scénario et sa chaîne complète figurent dans les annexes R01–R12')

s=slide('L’exposition inhérente atteint cinq Critiques','Analyse du risque inhérent',
 'Sans crédit aux contrôles existants, points centraux de travail en confiance C',main=True,
 cues=['L’inhérent exclut les contrôles existants pour isoler l’exposition structurelle. Il conserve les conditions métier et les frontières du scénario.',
 'Les impacts 5 de R02, R04 et R12 donnent une bande Critique malgré un produit de 15. Les impacts 4 des autres scénarios imposent au moins Élevé.',
 'Les probabilités et populations futures sont des hypothèses. Le tableau est un classement ordinal de décision, sans montant annuel déduit des scores. Les justifications de V et I sont séparées dans les fiches.'],sources=['data/risk_register.json, assessment.inherent', 'data/scoring_framework.json, planchers I4/I5'])
table(s,['Risque','V','I','S','Bande de décision'],[[rid,*score(rid,'inherent')[:3],score(rid,'inherent')[3]] for rid in risks],
 h=320,widths=[.18,.1,.1,.1,.52],size=16,bands=[score(rid,'inherent')[3] for rid in risks])
note(s,'Les scores n’expriment ni kMAD, ni espérance de perte. Les bornes sont des cas de travail')
footer(s,'Registre R01–R12, état inhérent. Critères v1 et hypothèses AR01–AR12')

s=slide('L’actuel reste à cinq Critiques et sept Élevés','Analyse du risque actuel',
 'Les preuves ne soutiennent aucun écart central de V ou I par rapport à l’inhérent',main=True,
 cues=['Les contrôles existants sont cartographiés, mais leur effet sur l’occurrence annuelle ou le dommage futur n’est pas quantifié de façon défendable. Nous ne leur attribuons donc pas de réduction numérique centrale.',
 'Cette absence de crédit chiffré ne dit pas que les contrôles sont inutiles. Elle évite d’inventer un taux d’efficacité. Les premiers crédits de jugement sur le mot de passe R01 et la correction ponctuelle GED R07 ont été retirés lors de la réconciliation du Sprint 5.',
 'R06 et R07 sont en tête par exposition directement observée et besoin de preuve de clôture. R12 vient ensuite en raison de la dépendance commune de reprise, puis R02 et R04.',
 'Le rang reflète bande, impact et départages juridiques/dépendances. Il ne classe pas les ALE, dont deux risques seulement sont modélisés.'],sources=['data/risk_register.json, assessment.current et ranked_current_risk_ids', 'data/sprint5_repairs.json, IR01–IR06',case_source('P04,P06,P12 et I04','5–8')])
table(s,['Rang','Risque','V / I / S','Bande'],[[i,rid,' / '.join(map(str,score(rid,'current')[:3])),score(rid,'current')[3]] for i,rid in enumerate(order,1)],
 w=542,h=320,widths=[.13,.2,.27,.4],size=16,bands=[score(rid,'current')[3] for rid in order])
panel(s,'Preuves à obtenir','Retest API\nInventaire et revues GED\nCopies et identités indépendantes\n\nContrôles reconnus, efficacité future non établie',636,276,y=142,size=18,h=290)
footer(s,'Énoncé, diapositives 5–8. Registre actuel réconcilié, critères v1, DP1')

s=slide('Deux risques chiffrés, deux unités d’événement','Quantification financière',
 'État actuel sous hypothèses, 1 kMAD = 1 000 MAD',main=True,
 cues=['R02 est un épisode central avec retour métier, incluant sa branche de reprise dégradée. SLE 5 640 kMAD multipliée par ARO 0,455 donne ALE 2 565 kMAD/an.',
 'R05 est un cas individuel de paiement détourné. Les 14 cas et 520 kMAD historiques calibrent, sans fixer la future fréquence à 14. SLE 42,4 kMAD et ARO 12,8 donnent ALE 542,5 kMAD/an.',
 'F02 inclut des coûts IT. Au central, ni F01 appli/portail ni F03 réponse ne s’ajoutent faute de preuve d’incrémentalité. Aucune rançon, amende ou exfiltration n’est supposée.',
 'Nous ne sommons pas les ALE des deux risques en une exposition globale. Les dépendances et chevauchements ne sont pas établis. Aucune ALE résiduelle n’est calculée.'],sources=[case_source('F01–F05 et I02','8–9'), 'results/finance/model_results.json, analytical', 'data/financial_model_inputs.json, AF01–AF19'])
chart(s,'ALE analytique, kMAD/an',['R02 cœur','R05 paiement'],[{'name':'État actuel modélisé','values':[fin[r]['analytical']['ale_kmad_per_year'] for r in ['R02','R05']],'color':TEAL}],w=450,h=280,
 source='Énoncé Kawkab, diapositives 8–9, F02/F04 et I02. Modèles financiers actuels, résultats centraux.')
table(s,['Mesure','R02','R05'],[
 ['Événement','Épisode cœur','Cas individuel'],['SLE, kMAD','5 640','42,4'],['ARO, /an','0,455','12,8'],['ALE, kMAD/an','2 565,3','542,5']],x=538,y=157,w=374,h=278,widths=[.43,.29,.28],size=16)
note(s,'SLE × ARO = ALE. Les deux modèles restent de confiance C, sans ROI ni perte cible garantie')
footer(s,'Énoncé, diapositives 8–9, I02 et F02/F04. Modèles exécutés, graines et hypothèses en annexes financières')

s=slide('R02 présente une queue de perte importante','Monte-Carlo annuel',
 '200 000 années fictives par risque, fréquence et gravité aléatoires',main=True,
 cues=['La perte annuelle peut être nulle dans environ 65 % des années simulées de R02, d’où une médiane nulle. Lorsqu’un épisode se produit, sa gravité peut être importante.',
 'La moyenne simulée 2 571,7 est proche de l’ALE analytique 2 565,3 : écart 0,25 %, compatible avec le bruit numérique. Pour R05, l’écart est de moins 0,10 %. Cela vérifie le calcul sous hypothèses, sans valider les hypothèses.',
 'Le P95 R02 de 14 115,7 kMAD/an est un percentile modélisé. Il subsiste des pertes au-delà. Il ne représente ni un plafond, ni le pire cas, ni un intervalle de confiance.',
 'La fréquence centrale non observée du cœur et la branche de reprise dégradée expliquent une grande partie de la sensibilité. Les campagnes de fraude changent la queue sans changer nécessairement l’ALE.'],sources=['results/finance/model_results.json, simulated', 'results/finance/chart_data.json', 'models/financial_models.py, graines 20261218/20261219'])
points=read('results/finance/chart_data.json')['R02']['cdf_points']
points=points[::40]+[points[-1]]
chart(s,'P(perte annuelle > x), R02',[],[{'name':'R02','values':[1-p['cdf'] for p in points],'color':TEAL}],
 x=48,y=155,w=480,h=292,kind='scatter',unit='Probabilité',percent=True,numeric_x=[p['loss_kmad'] for p in points],show_labels=False,
 source='200 000 années fictives R02. CDF enregistrée, points espacés pour lisibilité. Axe x : kMAD de perte annuelle.')
table(s,['kMAD/an','R02','R05'],[[label,fr(fin['R02']['simulated'][key],1),fr(fin['R05']['simulated'][key],1)] for label,key in
 [('Moyenne','mean'),('Médiane','median'),('P90','p90'),('P95','p95')]],x=570,y=158,w=342,h=244,widths=[.34,.35,.31],size=16)
text(s,'P95 : percentile du modèle, sans garantie sur le pire cas',570,418,342,40,16,True,TEAL)
footer(s,'Modèles actuels R02/R05. 200 000 tirages chacun, confiance C. Hypothèses et sensibilité détaillées en annexes')

s=slide('Lire les matrices avec les planchers d’impact','Matrices et acceptabilité',
 'Points centraux inhérents et actuels identiques. La borne haute gouverne le circuit de décision',main=True,
 cues=['La couleur est la bande de décision, pas uniquement une coloration du produit. Toute la colonne I5 reste Critique, même en V1 ou V2.',
 'Les deux matrices identiques découlent de l’absence de réduction centrale démontrée. Elles n’effacent pas la présence des contrôles existants.',
 'Aucun des douze risques n’est acceptable ordinairement dans le dossier courant. La confiance C et les bornes hautes conduisent à l’escalade et à la collecte de preuve.'],sources=['results/risk_matrices.json, inherent/current', 'data/scoring_framework.json', 'data/risk_evaluation.json'])
s['elements'].append({'kind':'matrices','states':['inherent','current'],'titles':['Inhérent','Actuel'],
 'x':48,'y':144,'w':864,'h':290,'risks':{rid:{state:score(rid,state) for state in ['inherent','current']} for rid in risks}})
note(s,'I4 impose au moins Élevé. I5 impose Critique. S = V × I reste un indice ordinal')
footer(s,'Critères v1, matrices réconciliées et registre R01–R12. Aucun seuil monétaire d’acceptation déduit du budget')

s=slide('DP1 permet de préparer, sous conditions','Priorités et qualité de l’appréciation',
 'L’information suffit pour recommander des lots, sans certifier l’exposition ni accepter les risques',main=True,
 cues=['DP1 est une décision d’analyste sur l’usage du dossier. La décision d’engagement appartient à l’entreprise. Les premières actions visent les causes directement observées et les dépendances communes.',
 'Avant chaque engagement, confirmer périmètre, ressources et prix complet. Les échéances juridiques doivent être datées sans les faire glisser au calendrier du projet.',
 'Les probabilités du cœur, les tailles de population et les taux d’efficacité restent fragiles. Les données de fraude individuelles, les rapports de test et les pièces CNDP amélioreraient les décisions.'],sources=['data/assessment_decision_points.json, DP1', 'data/risk_evaluation.json','data/treatment_budget.json, U01–U05'])
panel(s,'Actions préparables','1. R06 : autorisations API et retest\n2. R07 : périmètre GED et revues\n3. R12/R02/R04 : identité, correctifs, copies\n4. R05 : séparation et rappel RIB',48,422,size=18)
panel(s,'Décisions encore bloquées','Crédit d’efficacité et baisse de l’actuel\nAcceptation ordinaire\nPromesse de RTO ou de gain financier\nEngagement sans coûts complets ni ressources\nPratique dépendante d’une licéité non établie',520,392,size=18)
note(s,'DP1 : oui conditionnel pour préparer. Éléments E01–E10 à obtenir sous responsabilité identifiée')
footer(s,'Registre actuel, DP1 et pièces manquantes E01–E10. Obligations J01–J12 et champs JC01–JC04')

s=slide('PA privilégie les causes et la reprise','Choix de traitement',
 'Sept lots complets, sans remise arbitraire ni somme de réductions ordinales',main=True,
 cues=['La réduction traite des chemins causaux précis : MFA et PAM, séparation RIB, patchs, autorisations API, posture cloud, copies et tiers. Une mesure partagée est payée une fois.',
 'L’évitement peut suspendre un compte, un flux ou un canal ciblé, avec solution métier validée. Le partage nécessiterait une police ou un contrat précis. Ni assurance ni clauses ne transfèrent les obligations légales.',
 'PB remplace M07 par M10 et coûte 2 020. Il améliore l’exercice mais laisse le garde-fou systématique GED hors portefeuille. PC renforce la détection à 2 140, sans M04/M07. PA reste recommandé face aux constats P04/P05/P06.',
 'La rétention est temporaire, explicite et licite seulement après décision. Elle n’est pas donnée par le budget ni par le calendrier annuel.'],sources=['data/treatment_portfolio.json','data/treatment_budget.json, PA/PB/PC',case_source('P04–P06','5–6,10')])
table(s,['Option','Coût kMAD','Arbitrage principal'],[
 ['PA recommandé','2 120','M02/M03/M04/M05/M07/M09/M12'],['PB alternatif','2 020','M10 remplace M07, exposition GED persistante'],
 ['PC alternatif','2 140','M01 et M10, mais M04/M07 absents']],h=182,widths=[.23,.16,.61],size=17)
text(s,'Réduction : sept lots. Évitement ciblé : à arbitrer. Partage : aucune police prouvée. Rétention : aucune acceptation signée',48,351,864,79,19)
note(s,'Différés : M01, M06, M08, M10 et M11. Les obligations restent à traiter indépendamment du catalogue')
footer(s,'Énoncé, diapositive 10, prix catalogue CAPEX + OPEX année 1. Comparaison PA/PB/PC')

s=slide('2 120 kMAD engagés seulement après les visas','Budget et feuille de route',
 'Marge de 80 kMAD, T0 à approuver et aucune interruption planifiée pendant l’ouverture',main=True,
 cues=['Les coûts couvrent CAPEX et OPEX de la première année selon le catalogue. La ventilation et les renouvellements ne sont pas fournis. Le besoin total hors catalogue reste à chiffrer.',
 'Les accès précèdent la séparation d’administration des copies. Les images corrigées et la copie immuable précèdent le test de restauration. Les retards ne suppriment pas les revues trimestrielles.',
 'Les actions urgentes et les obligations ne patientent pas jusqu’à leur jalon indicatif. Toute bascule ou test perturbant doit trouver une fenêtre hors ouverture des agences et du centre d’appels.',
 'L’ajout de M10 à PA donne 2 270, soit au moins 70 supplémentaires si toute la marge est disponible. Il faut encore qualifier la capacité du laboratoire, le rejeu et les autres coûts non chiffrés.'],sources=['data/treatment_budget.json','data/treatment_roadmap.json',case_source('budget et catalogue','2,10')])
s['elements'].append({'kind':'timeline','x':48,'y':143,'w':864,'h':290,'actions':roadmap['funded_actions']})
text(s,'Total 2 120 kMAD  /  plafond 2 200  /  marge 80',48,443,864,26,20,True,TEAL)
footer(s,'Énoncé, diapositives 2 et 10. Planning indicatif après T0. Ressources, audit indépendant et récurrence à chiffrer')

s=slide('La reprise doit restaurer la confiance','PRA cyber R02',
 'P11 : réplication 30 min. P13 : test cœur 12 h et perte 1 h. Mobile hors test',main=True,
 cues=['La déclaration a un maximum de 8 h et une perte tolérée de 30 min. Le test manque ces limites de 4 h et de 30 min. Pour le paiement, 1 h de perte atteint le seuil, sans marge.',
 'Nous proposons RTO 6/18/36 h et RPO 15/30/120 min. Les réserves sont des choix d’analyste à faire approuver, financer et tester. La cadence 30 min ne démontre pas un point cohérent toutes les 30 min.',
 'Isoler, reconstruire les accès hors domaine compromis, choisir une copie saine et vérifier la neutralisation avant le retour. Le rapprochement métier et les banques exécutantes participent au visa, avec contrôle des doublons de paiement.',
 'Le laboratoire propre, la récupération fine à 15 min et les preuves fournisseurs restent non démontrés. M09 prévoit un test technique, sans financer par défaut M10 ni une capacité complète de reprise.'],sources=[case_source('P11–P15','7'), 'data/cyber_recovery_plan.json','data/recovery_service_objectives.json','data/recovery_exercise_plan.json'])
table(s,['Fonction','Maximum / perte tolérée','RTO / RPO proposés'],[
 ['Déclaration','8 h / 30 min','6 h / 15 min'],['Paiements','24 h / 1 h','18 h / 30 min'],['Émission','48 h / 4 h','36 h / 2 h']],h=165,widths=[.28,.36,.36],size=18)
for i,(a,b) in enumerate([('1  Contenir','Préserver les traces'),('2  Reconstruire','Identités et copies saines'),('3  Valider','Intégrité et rapprochement'),('4  Rouvrir','Visa et retour progressif')]):
 x=48+i*222
 text(s,a,x,338,204,32,17,True,NAVY,'Panel heading')
 text(s,b,x,381,204,52,16)
note(s,'Sans preuve de propreté : arrêt de la reconnexion et escalade. GED et mobile exigent leurs propres preuves')
footer(s,'Énoncé, diapositive 7, P11–P15. RTO/RPO proposés H50–H51. PRA conçu, aucun exercice exécuté')

s=slide('Trois risques restent Critiques en cible','Exposition résiduelle cible',
 'Estimation conditionnelle après vérification fin M12, annualisée sur les douze mois suivants',main=True,
 cues=['Les réductions portent sur V lorsque la mesure réduit le chemin d’entrée ou la répétition. Aucune baisse d’impact ne bénéficie d’une preuve suffisante : les impacts sont conservés.',
 'M09 peut rendre les copies plus résistantes mais ne démontre pas à lui seul une reprise métier complète dans les tolérances. R02, R04 et R12 conservent donc I5 et la bande Critique.',
 'R05 conserve V5 au centre malgré le traitement : la probabilité annuelle d’au moins un cas peut rester supérieure à 80 %. L’absence de baisse de niveau n’implique pas une absence d’effet possible sur le nombre de cas.',
 'Toute cible exige les tests et la couverture prévus. Si une condition échoue, reprendre l’actuel. DP2 est négatif : la cible ne prouve pas l’acceptabilité globale.'],sources=['data/target_residual_register.json','data/target_residual_assumptions.json','data/assessment_decision_points.json, DP2'])
table(s,['Risque','Actuel V/I/S','Cible V/I/S','Bande cible'],[[rid,'/'.join(map(str,score(rid,'current')[:3])),
 '/'.join(map(str,score(rid,'target')[:3])),score(rid,'target')[3]] for rid in risks],h=320,widths=[.17,.25,.25,.33],size=16,bands=[score(rid,'target')[3] for rid in risks])
note(s,'3 Critiques, 8 Élevés, 1 Modéré, tous en confiance C. DP2 : acceptabilité globale non démontrée')
footer(s,'Cibles TR01–TR12 et tests T-M02/T-M03/T-M04/T-M05/T-M07/T-M09/T-M12. Aucun effet déjà réalisé')

s=slide('Douze propositions, aucune acceptation signée','Décisions d’acceptation proposées',
 'L’autorité suit la borne haute crédible, les conditions de preuve et les obligations applicables',main=True,
 cues=['Dix risques ont une borne haute Critique, même lorsque leur point central est Élevé ou Modéré. La proposition les soumet au Conseil pour toute exception temporaire licite.',
 'R05 et R10 relèvent du circuit Élevé, sous délégation écrite du Conseil à la DG. Le comité des risques conseille, sans pouvoir de signature présumé.',
 'Après une vraie date D, le plafond Critique est de 30 jours et la première revue de 7 jours. Élevé : 90 et 30 jours. Une échéance juridique ou un événement plus proche prime.',
 'La revue de dossier proposée au 23 décembre 2026 n’est ni une réunion créée ni une permission d’attendre. R08 exige l’instruction de licéité avant la décision sur la pratique dépendante.'],sources=['data/proposed_acceptance_records.json','data/acceptance_framework.json','data/risk_evaluation.json'])
table(s,['Circuit proposé','Risques','Plafond après signature / revue'],[
 ['Conseil, exception licite','R01–R04, R06–R09, R11–R12','30 jours / 7 jours'],
 ['DG avec délégation écrite','R05, R10','90 jours / 30 jours'],
 ['Acceptation ordinaire','Aucun dossier éligible actuellement','Preuves et bornes à réévaluer']],h=208,widths=[.31,.34,.35],size=17)
text(s,'Conditions : propriétaire et mandat identifiés, avis conformité, ressources, preuve des contrôles, date d’expiration et suivi',48,380,864,64,20)
note(s,'Les consultants proposent. Une décision interne ne peut dispenser d’une obligation impérative applicable')
footer(s,'Cadre d’acceptation proposé v1. Fiches ACC-R01–ACC-R12, dates et signataires effectifs non renseignés')

s=slide('Séparer l’escalade et la notification externe','Communication et consultation',
 'Des cibles internes proposées, des délais externes dictés par leur base applicable',main=True,
 cues=['Les cibles d’organisation sont une alerte sous 15 minutes et une cellule sous 30 minutes. Elles restent à éprouver avec le SOC qui déclare une qualification moyenne de 4 h.',
 'Conformité qualifie les destinataires et la base légale avant la crise. ACAPS article 17 demande une communication appropriée et opportune. La loi 05-20 contient des obligations conditionnelles dès connaissance ou sans délai, selon le rôle.',
 'La loi 09-08 article 15 vise les changements d’informations déclarées. Aucune règle générale de violation à 72 h n’a été identifiée dans ce texte. Il faut examiner les autres obligations et les contrats, sans inventer un délai universel.',
 'Les consultations proposées concernent métiers, équipes techniques, prestataires, conformité, Conseil, intermédiaires et service clients. Aucun message ni consultation n’a réellement été exécuté.'],sources=[notifications['sources'][0]['url']+' art.17–18,20', notifications['sources'][1]['url']+' art.8/14,27,30,33',notifications['sources'][2]['url']+' art.15,19,23','data/communication_consultation_plan.json'])
panel(s,'Circuit interne proposé','SOC/RSSI : alerte 15 min\nDG : cellule sous 30 min\nMétiers : état du service et rapprochements\nConseil : exposition et arbitrages\n\nContacts et suppléants à compléter',48,410,size=18)
panel(s,'Circuit externe à qualifier','Assurés et intermédiaires : faits utiles\nPrestataires : coordination et preuves\nACAPS : information appropriée/opportune\nDGSSI : champ et rôle 05-20\nCNDP : fondement précis et formalités\n\nLe visa interne ne retarde pas le devoir applicable',514,398,size=17)
footer(s,'ACAPS P.IN.05/2023, art.17–18,20. Loi 05-20, art.8/14,27,30,33 conditionnels. Loi 09-08, art.15. URLs en notes')

s=slide('Suivre l’exposition et agir sur les écarts','KRI et revues',
 'Dix indicateurs définis. Une donnée absente reste non mesurée, sans signal vert par défaut',main=True,
 cues=['Le comité doit pouvoir demander une action à partir de chaque seuil. Ces indicateurs concernent l’exposition et l’efficacité, pas le pourcentage d’avancement du projet.',
 'K05 mesure l’âge du dernier point transactionnel propre vérifié, pas la date du dernier job. Pour la déclaration, alerte au-delà de 15 min et critique au-delà de 30 min. Un point non prouvé reste non mesuré.',
 'K08 mesure l’âge d’un constat d’autorisation sans preuve de clôture. La borne minimale de 153 jours au 30 novembre ne prouve pas que la faille reste exploitable.',
 'Revue mensuelle des KRI et trimestrielle des risques, sans attendre la fin des lots. Incident, changement, échec, détérioration, évolution juridique ou seuil dépassé déclenchent une revue anticipée.'],sources=['data/kri_register.json, K01–K10','data/review_monitoring_framework.json',case_source('P05–P06,P09,P11–P14','5–7')])
table(s,['Signal','Alerte / critique proposés','Responsable et réponse'],[
 ['K01 correctifs cœur échus','≥ 1 / ≥ 5','DSI, qualifier et corriger/restrictre'],
 ['K03 fraudes payées, 30 j','≥ 1 / ≥ 2 par type','Antifraude, bloquer le chemin et enquêter'],
 ['K05 point propre déclaration','> 15 / > 30 min','DSI/PRA, restaurabilité et escalade'],
 ['K06 RTO sûr / maximum','> 0,75 / > 1','Métiers/DSI, corriger et retester'],
 ['K08 constat API sans clôture','> 7 / > 30 j','DSI/API, preuve et restriction ciblée']],h=294,widths=[.31,.29,.4],size=16)
note(s,'Seuils d’analyste à valider. Incident, perte de confiance ou dépassement prévisible : escalade immédiate')
footer(s,'K01–K10 et revues REV01–REV05. Sources existantes ou prévues à qualifier, aucune collecte déployée')

s=slide('Arbitrer les moyens et les décisions ouvertes','Décisions demandées et limites',
 'DP1 conditionnel pour préparer le programme. DP2 négatif sur l’acceptabilité globale',main=True,
 cues=['Demander l’accord de principe sur PA, sous visas de périmètre, capacité, devis complets et obligations à échéance. Cette décision de programme ne constitue pas une acceptation de douze mois.',
 'Chiffrer les capacités propres de reprise et arbitrer M10. Son ajout seul demande au moins 70 kMAD au-delà de l’enveloppe, sans préjuger des autres coûts inconnus. PB reste une option si les conditions de remplacement de M07 sont défendues.',
 'Confirmer les autorités, propriétaires, délégations et les échéances de dossiers. Demander les preuves E01–E10 et GR01–GR10 avant tout crédit de cible.',
 'Le dossier ne certifie ni conformité exhaustive ni fréquence empirique du cœur. Nous n’affirmons aucune exfiltration, réduction financière garantie ou contrôle effectivement déployé. Les annexes rendent chaque chiffre et décision contrôlable.'],sources=['data/assessment_decision_points.json','data/treatment_budget.json','data/proposed_acceptance_records.json','data/cyber_recovery_plan.json, GR01–GR10'])
panel(s,'Décisions du comité à instruire','1. Recommander PA sous visas de lancement\n2. Faire chiffrer reprise propre et exercice M10\n3. Confirmer propriétaires, pouvoirs et dates\n4. Exiger preuves et réévaluation avant acceptation',48,480,size=19)
panel(s,'Limites déterminantes','Fréquence du cœur non observée\nEfficacité et périmètres à prouver\nFlux étrangers et statuts à qualifier\nCoûts récurrents et capacité non chiffrés\nAucun déploiement ou accord réel présumé',573,339,size=18)
note(s,'Programme proposé, décisions non autorisées. Questions : 10 minutes, annexes disponibles pour chaque thème')
footer(s,'Dossier réconcilié au 18 décembre 2026, arrêté au 30 novembre 2026. 22 diapositives principales, couverture comprise')

assert len(slides) == 22
for i,s in enumerate(slides):
    s['main_number'] = i+1
    s['speaker'] = 'Consultant '+str(1 if i<5 else 2 if i<10 else 3 if i<16 else 4)
    s['duration_seconds'] = durations[i]

# Annexes de lecture, hors des 20 minutes de restitution.
def appendix(title, subtitle='', cues=None, sources=None):
    a=slide(title,'Annexes techniques',subtitle,cues=cues,sources=sources)
    a['appendix_id']=f'A{len(slides)-22:02}'
    a['duration_seconds']=0
    a['speaker']='Les quatre consultants'
    return a


s=appendix('Repères des annexes','Registres complets, sources et méthode accessibles dans le même fichier',
 cues=['Les diapositives principales s’arrêtent à 22. Les annexes servent à la discussion et aux vérifications, sans prolonger le temps de parole prévu.'],sources=['slides/frozen_results.json','data/requirements_matrix.json'])
index_slide=s

s=appendix('Quatre personnes, vingt minutes','Chaque consultant prépare et défend l’ensemble du dossier',
 cues=['La répartition est une proposition par rôle, sans inventer le nom des membres. Chacun doit connaître les critères, les deux modèles, le budget, les risques et les réserves juridiques.',
 'Avant la soutenance, faire quatre passages où chacun répond d’abord à une question hors de sa séquence. L’équipe relit les fiches R01–R12 et recalcule les deux ALE. Aucun entraînement réel n’est affirmé.'],sources=['Répartition proposée par les consultants, Sprint 7'])
table(s,['Intervenant','Diapositives','Séquence','Durée'],[
 ['Consultant 1','01–05','Mandat, synthèse, périmètre, droit, critères','5 min'],
 ['Consultant 2','06–10','Actifs, contrôles, scénarios, inhérent et actuel','5 min'],
 ['Consultant 3','11–16','Finance, simulation, priorités, traitement, budget','5 min'],
 ['Consultant 4','17–22','PRA, cibles, acceptations, communication, KRI, décisions','5 min']],h=252,widths=[.18,.16,.52,.14],size=17)
text(s,'Les notes des 22 diapositives indiquent le temps de parole et le passage de relais. Total : 1 200 secondes',48,421,864,46,18,True,TEAL)

s=appendix('Échelle complète de vraisemblance','Probabilité annuelle d’au moins une réalisation avec conséquence définie',
 cues=['Les bornes inférieures sont incluses. Les bornes supérieures sont exclues sauf 100 %. Un nombre d’alertes ne détermine pas V. Une ARO nécessite un modèle de comptage pour obtenir une probabilité.',
 'L’inhérent retire les contrôles. L’actuel retient uniquement les contrôles existants au 30 novembre 2026. La cible exige mise en œuvre et vérification après M12.'],sources=['data/scoring_framework.json','analysis/methodologie_criteres.md'])
table(s,['Niveau','Probabilité annuelle','Interprétation'],[['1','0 à < 5 %','Très peu probable'],['2','5 à < 20 %','Peu probable'],['3','20 à < 50 %','Possible'],['4','50 à < 80 %','Probable'],['5','80 à 100 %','Très probable']],h=252,widths=[.15,.33,.52],size=18)
text(s,'Confiance A : preuves représentatives et récentes. B : preuves partielles corroborées. C : hypothèse déterminante non validée',48,421,864,47,18)

# Les règles qualitatives complètes des impacts sont gardées dans les notes.
method_text=(ROOT/'analysis/methodologie_criteres.md').read_text(encoding='utf-8-sig')
s=appendix('Échelles d’impact et agrégation','Maximum des six dimensions, seuils choisis par l’analyste',
 cues=[method_text],sources=['data/scoring_framework.json v1','analysis/methodologie_criteres.md, échelles détaillées H17–H21'])
table(s,['Dimension','Échelle 1 à 5 / règle'],[
 ['Financière, kMAD/épisode','<100 / <500 / <1 500 / <5 000 / ≥5 000'],
 ['Opérations','Ratio interruption / maximum : ≤0,1 / ≤0,5 / ≤1 / ≤2 / >2'],
 ['Vie privée, personnes ordinaires','≤10 / ≤100 / ≤1 000 / ≤100 000 / au-delà'],
 ['Vie privée, gravité élevée','0 / ≤10 / ≤100 / ≤10 000 / au-delà'],
 ['Intégrité, droit, réputation','Critères qualitatifs complets dans les notes de cette diapositive']],h=278,widths=[.36,.64],size=17)
text(s,'Aucune moyenne des impacts. Planchers I4 : Élevé et I5 : Critique. La confiance reste séparée du calcul',48,435,864,45,18,True,TEAL)

# Fiches de risque : chaîne visible, justifications complètes et contrôles en notes.
dimfr={'operations':'Opérations','financial':'Finance','privacy':'Vie privée','integrity':'Intégrité','legal':'Droit','reputation':'Réputation'}
risk_annex={}
for rid,r in risks.items():
    cues=[f"Propriétaire proposé : {r['business_risk_owner']['proposed_function']}. Processus : {r['business_process']}.",
          f"Menace : {r['threat_source']}. Événement : {r['threat_event']}. Condition : {r['enabling_condition']}.",
          'Chemin : '+' ; '.join(r['attack_failure_path']), 'Conséquence : '+r['business_consequence'],
          'Frontière de perte : '+str(r['scenario_boundary']), 'Hypothèses : '+' ; '.join(r['assumptions'])]
    for state,label in [('inherent','Inhérent'),('current','Actuel'),('target','Cible conditionnelle')]:
        a=r['target_residual'] if state=='target' else r['assessment'][state]
        cues += [f"{label} : V{a['likelihood']['levels']['central']}. "+a['likelihood']['rationale']]
        cues += [label+', '+dimfr[k]+f", I{v['central']} : "+v['rationale'] for k,v in a['impact']['dimensions'].items()]
        cues += [label+', score : '+a['score_rationale'], label+', confiance : '+a['confidence_rationale']]
    cues += ['Écart inhérent/actuel : '+r['change_inherent_to_current']['rationale'],
             'Vérification cible : '+str(r['target_residual']['verification_required']),
             'Tests requis : '+', '.join(r['target_residual']['required_test_ids'])]
    for cid in r['control_ids']:
        c=next(c for c in controls if c['id']==cid)
        cues += [f"{cid} {c['name']}. Périmètre : {c['scope']}. Opération : {c['evidence_of_operation']}. Efficacité démontrée : {c['demonstrated_effectiveness']}. Limites : {c['coverage_limitations']}. Incertitude : {c['remaining_gaps_and_uncertainty']}."]
    s=appendix(rid+' : '+short[rid],r['title'],cues=cues,
        sources=[case_source(', '.join(r['evidence_ids']+r['incident_ids']), ','.join(map(str,r['source_slides']))),
                 'data/risk_register.json, fiche '+rid, 'data/existing_controls.json, '+', '.join(r['control_ids'])])
    risk_annex[rid]=s['appendix_id']
    v=score(rid,'current');t=score(rid,'target')
    text(s,'Cause et événement',48,139,410,29,19,True,NAVY,'Panel heading')
    text(s,r['enabling_condition']+'\n\n'+r['threat_event'],48,180,410,150,16)
    text(s,'Conséquence et périmètre',515,139,397,29,19,True,NAVY,'Panel heading')
    text(s,r['business_consequence'],515,180,397,116,16)
    table(s,['État','V','I','S','Bande'],[[lab,*score(rid,st)[:3],score(rid,st)[3]] for st,lab in [('inherent','Inhérent'),('current','Actuel'),('target','Cible')]],
          x=48,y=350,w=542,h=103,widths=[.28,.1,.1,.1,.42],size=14,bands=[score(rid,x)[3] for x in ['inherent','current','target']])
    text(s,'Mesures proposées : '+(', '.join(r['target_residual']['selected_measure_ids']) or 'aucune retenue')+'\nTests : '+(', '.join(r['target_residual']['required_test_ids']) or 'besoin complémentaire')+'\nConfiance C, cible non réalisée',625,348,287,105,15)
    footer(s,case_source(', '.join(r['evidence_ids']+r['incident_ids']),','.join(map(str,r['source_slides'])))+' Raisons V et I, bornes et contrôles dans les notes')

# Les quinze observations et leurs limites, sans les réduire à un inventaire d'IDs.
for start in range(0,15,3):
    group=evidence[start:start+3]
    s=appendix('Preuves '+group[0]['id']+' à '+group[-1]['id'],'Faits du cas, date de source et limites de preuve',
       cues=[f"{p['id']} : {p['finding_verbatim']}. Source : {p['source']}, {p['source_date']}, slide {p['source_slide']}. Soutient : {p['supports']}. Ne démontre pas : {p['does_not_establish']}. Questions : {p['open_questions']}" for p in group],
       sources=[case_source(', '.join(p['id'] for p in group),','.join(str(p['source_slide']) for p in group))])
    table(s,['Preuve / source','Observation','Ce qu’elle ne prouve pas'],[[p['id']+'\n'+p['source_date']+'\nSlide '+str(p['source_slide']),p['finding_verbatim'],p['does_not_establish']] for p in group],
      h=326,widths=[.16,.47,.37],size=15)

for group in [incidents[:3],incidents[3:]]:
    s=appendix('Incidents '+group[0]['id']+' à '+group[-1]['id'],'Douze derniers mois relatifs à l’arrêté, dates exactes non fournies',
       cues=[f"{p['id']} : {p['observation_verbatim']}. {p['consequence_verbatim']}. Limite : {p['interpretation_limit']}. Questions : {p.get('open_questions','Non précisées')}" for p in group],
       sources=[case_source(', '.join(p['id'] for p in group),'8')])
    table(s,['ID','Événement / signal','Conséquence','Limite'],[[p['id'],p['observation_verbatim'],p['consequence_verbatim'],p['interpretation_limit']] for p in group],h=320,widths=[.08,.25,.35,.32],size=15)

# Traçabilité complète de chaque preuve/incident à ses scénarios.
s=appendix('Toutes les preuves ont un usage explicite','P01–P15 et I01–I05, plusieurs contributions possibles sans sommer les pertes',
 sources=['data/risk_register.json, evidence_ids et incident_ids','data/risk_traceability.json'])
mapping=[]
for p in evidence+incidents:
    ids=[rid for rid,r in risks.items() if p['id'] in r['evidence_ids']+r['incident_ids']]
    mapping.append([p['id'],', '.join(ids)])
table(s,['Preuve','Scénarios','Preuve','Scénarios'],[mapping[i]+mapping[i+10] for i in range(10)],h=319,widths=[.1,.4,.1,.4],size=15)

# Chaque obligation conserve ses champs complets dans les notes, source attachée à la fiche.
legal_annex={}
for i in range(0,12,2):
    js=list(law.values())[i:i+2]
    cues=[];sources=[]
    for j in js:
        cues.append(f"{j['id']} : {j['requirement_paraphrase']} Champ : {j['applicability_rationale']}. Preuves : {', '.join(j['case_evidence'])}. Action : {j['required_action']}. Responsable : {j['responsible_function']}. Incertitude : {j['uncertainty']}. Statut : {j['legal_status']}. Dates : {j['date_status']}.")
        sources.append(j['official_text_title']+', '+j['exact_provision']+' : '+j['official_url'])
    s=appendix('Obligations '+js[0]['id']+' et '+js[1]['id'],'Applicabilité retenue, conformité de fait à instruire',cues=cues,sources=sources)
    for j in js:legal_annex[j['id']]=s['appendix_id']
    table(s,['Référence officielle','Exigence et action','Preuve / incertitude'],[[j['id']+'\n'+j['title']+'\n'+j['exact_provision'],j['requirement_paraphrase']+'\n\n'+j['required_action'],', '.join(j['case_evidence'])+'\n\n'+j['uncertainty']] for j in js],h=325,widths=[.3,.4,.3],size=14)
    footer(s,'Textes officiels CNDP/ACAPS, dispositions ci-dessus. Liens, dates et responsables dans les notes natives')

for jc in legal['conditional_rules']:
    s=appendix(jc['id']+' : '+jc['topic'],'Applicabilité conditionnelle, aucune désignation IIV établie dans le cas',
        cues=[f"Déclencheur : {jc['trigger']}. Cas : {jc['case']}. Règle : {jc['requirement']}. Dates : {jc['dates']}. Incertitude : {jc['uncertainty']}. Action : {jc['action']}"],
        sources=[lsources[sid]['title']+', '+jc['provisions']+' : '+lsources[sid]['url'] for sid in jc['sources']])
    panel(s,'Règle et déclencheur',jc['provisions']+'\n\n'+jc['trigger']+'\n\n'+jc['requirement'],48,422,size=16)
    panel(s,'Décision à instruire',jc['case']+'\n\n'+jc['action']+'\n\n'+jc['uncertainty'],520,392,size=16)
    footer(s,'DGSSI, textes officiels et dispositions en notes. Dates de promulgation, publication et effet distinguées')

for start in range(0,8,4):
    group=notifications['rules'][start:start+4]
    s=appendix('Notifications '+group[0]['id']+' à '+group[-1]['id'],'Les délais internes du plan ne deviennent pas des délais légaux',
        cues=[f"{n['id']} {n['requirement']}. Champ : {n['applicability']}. Déclencheur : {n['trigger']}. Délai : {n['legal_timing']}. Action : {n['action']}. Responsable : {n['owner']}." for n in group],
        sources=[n['article']+' : '+n['official_url'] for n in group])
    table(s,['Réf. et article','Destinataire / déclencheur','Délai / champ'],[[n['id']+'\n'+n['article'],n['recipient']+'\n'+n['trigger'],n['legal_timing']+'\n'+n['applicability']] for n in group],h=326,widths=[.22,.36,.42],size=14)
    footer(s,'Sources officielles ACAPS, DGSSI et CNDP en notes. Aucun délai numérique universel ajouté')

s=appendix('Données financières et unités du cas','F01–F05 et historique I02, sans pénalité ou vol supposé',
 cues=['F02 inclut les coûts métiers et IT. Au central, l’allocation de réponse F03 supplémentaire est zéro faute de ventilation. F01 ne s’ajoute pas au cœur sans incrément démontré.',
       'Les 14 cas I02 totalisent 520 kMAD nets. La moyenne historique est 520/14 = 37,14 kMAD par cas. Leur répartition 6/5/3 ne crée pas trois populations. Les montants individuels et campagnes manquent.'],
 sources=[case_source('F01–F05,I02','8–9'),'data/financial_inputs.json'])
table(s,['Entrée','Valeur','Portée et limite'],[
 ['F01 appli/portail','30 kMAD/h','Indicatif, déclarations simplement différées exclues'],
 ['F02 cœur','120 kMAD/h','Métier et IT, ne pas doubler canaux/réponse'],
 ['F03 réponse','300–800 kMAD/événement','Incrémentalité non démontrée, zéro ajout au central'],
 ['F04 fraude','15–80 kMAD/cas','Net, plage indicative sans plafond réel garanti'],
 ['F05 données','50–150 MAD/dossier','Information/gestion, aucune sanction présumée'],
 ['I02 historique','14 cas, 520 kMAD nets','37,14 kMAD/cas, campagnes inconnues']],h=318,widths=[.22,.25,.53],size=16)

s=appendix('R02 : calcul et distributions','Épisode cœur, incluant sa branche de récupération compromise',
 cues=['Fréquence Gamma-Poisson : forme 4, échelle (1−0,35)^(−1/4)−1 = 0,1137088246. ARO = 4×échelle = 0,4548352982, et P(N≥1)=35 %. La probabilité 35 % est une hypothèse AR02/AF02, pas une fréquence observée.',
 'Taux économique annuel commun triangulaire 90/120/150 kMAD/h. La branche dégradée a une probabilité annuelle commune Beta(2,6), moyenne 25 %. Chaque épisode tire sa branche.',
 'Durée normale triangulaire 12/24/48 h, moyenne 28. Durée totale dégradée 48/96/168 h, moyenne 104. E[D]=0,75×28+0,25×104=47 h. SLE=47×120=5 640. ALE=5 640×0,454835=2 565,271 kMAD/an.',
 'Dans le modèle central, fréquence et environnement de gravité sont indépendants. Les paramètres annuels partagés créent une dépendance entre événements d’une même année. Aucun plafond annuel de fréquence, aucun paiement de rançon, exfiltration ou amende supposé.'],
 sources=['data/financial_model_inputs.json, R02 et AF01–AF09', 'models/financial_models.py','results/finance/R02_results.json'])
table(s,['Paramètre','Valeur centrale','Origine / réserve'],[
 ['p annuel, au moins un épisode','35 %','AR02/AF02, jugement C'],['ARO','0,454835 épisode/an','Gamma-Poisson, différent de p'],
 ['Durée moyenne','47 h','28 h / 104 h, branche dégradée moyenne 25 %'],['Coût horaire moyen','120 kMAD/h','F02, bornes ±25 % analyste'],
 ['SLE / ALE','5 640 / 2 565,3 kMAD','Par épisode / par an']],h=294,widths=[.33,.29,.38],size=16)
note(s,'R12 prolonge l’épisode R02. Aucune ALE R12 autonome n’est ajoutée')

s=appendix('R05 : cas individuels et campagnes','Calibration historique, évolution future et variance non identifiées empiriquement',
 cues=['Prior de taux Gamma(forme 2, taux 0,25 an), moyenne préalable 8 cas/an, convention faible d’analyste. Avec 14 cas sur une année relative, le posterior est Gamma(16, taux 1,25 an), moyenne 12,8 cas/an.',
 'La moyenne annuelle de gravité μ est triangulaire 25/37,142857/65 kMAD, espérance 42,380952. La gravité individuelle conditionnelle est Beta affine 15–80, concentration 6, paramétrée pour E[Y|μ]=μ. Le support est une hypothèse, pas une limite économique réelle.',
 'SLE=42,380952 kMAD/cas. ALE=12,8×42,380952=542,476190 kMAD/an. La probabilité générative d’au moins un cas vaut environ 99,9918 %, niveau ordinal V5 inchangé. Le rapprochement Sprint 5 a remplacé l’hypothèse d’occurrence ancienne, sans crédit B dans le dossier courant.',
 'Variante campagnes : taille géométrique moyenne 3 cas, taux de campagne=taux de cas/3. ARO campagnes 4,266667 et SLE campagne 127,142857 maintiennent l’ALE. Aucun nombre de campagnes observé n’est inventé.'],
 sources=[case_source('I02,F04','8–9'),'data/financial_model_inputs.json, R05/AF10–AF19','results/finance/R05_results.json','data/sprint5_repairs.json'])
table(s,['Mesure','Historique','Modèle futur central'],[
 ['Unité','Cas individuel confirmé','Cas individuel détourné'],['Nombre / ARO','14 cas sur 12 mois relatifs','12,8 cas/an'],
 ['Perte / SLE','520 kMAD nets au total','42,4 kMAD/cas'],['Moyenne historique','37,14 kMAD/cas','Mode de μ, sans répétition imposée'],
 ['ALE','Aucune ALE historique projetée','542,5 kMAD/an']],h=294,widths=[.25,.36,.39],size=17)

s=appendix('Simulation : paramètres et reproductibilité','200 000 tirages annuels par risque, calcul Python standard',
 cues=['Le modèle tire des paramètres annuels, puis un nombre d’événements conditionnel et les gravités par événement. Les pertes annuelles somment les épisodes/cas sans ajouter de postes qui se chevauchent.',
 'Les générateurs ont des flux distincts par famille. Graines principales R02=20261218 et R05=20261219. Les sensibilités utilisent 50 000 années par variante et les graines enregistrées. La méthode des quantiles est l’interpolation linéaire type 7.',
 'Reproduction binaire vérifiée au Sprint 4 dans Python 3.14.7. La même graine ne garantit pas des octets identiques entre implémentations/version différentes. Les échantillons et empreintes sont conservés.',
 'Le P95 est un percentile annuel du modèle. Les supports bornés de durée et de gravité sont des conventions, pas des plafonds réels. La fréquence annuelle ne possède pas de plafond fixé.'],
 sources=['models/financial_models.py','models/README.md','results/finance/reproduction_check.json','results/finance/model_results.json, metadata'])
table(s,['Risque','Graine','Essais','ALE analytique','Moyenne simulée','Écart'],[
 ['R02','20261218','200 000','2 565,3','2 571,7','+0,252 %'],['R05','20261219','200 000','542,5','541,9','−0,102 %']],h=160,widths=[.12,.18,.15,.2,.2,.15],size=16)
text(s,'Unités : kMAD/an. Écarts de moyenne : +0,58 et −1,05 erreur standard numérique. Ils ne valident pas les paramètres',48,340,864,64,20)

# Distribution native à partir des échantillons sauvés, masse à zéro conservée.
for rid,bounds in [('R02',[0,2500,5000,10000,15000,25000,50000]),('R05',[0,250,500,750,1000,1500,2000])]:
    with gzip.open(ROOT/'results/finance'/fin[rid]['samples_file'],'rt',encoding='utf-8') as f: raw=json.load(f)
    values=raw if isinstance(raw,list) else raw['annual_loss_kmad']
    assert len(values)==200000
    zero=sum(v==0 for v in values)
    counts=[zero];cats=['0']
    for i,lo in enumerate(bounds):
        hi=bounds[i+1] if i+1<len(bounds) else float('inf')
        counts.append(sum(v>lo and v<=hi for v in values))
        cats.append((']'+fr(lo)+' ; '+fr(hi)+']') if math.isfinite(hi) else '>'+fr(lo))
    assert sum(counts)==len(values)
    s=appendix(rid+' : distribution annuelle','Classes de perte en kMAD, proportions des 200 000 années fictives',
        cues=['Toutes les années, y compris la masse à zéro et la classe supérieure ouverte, figurent dans le graphique. Les classes sont de largeur différente : la hauteur exprime une proportion, pas une densité.',
        'Le graphique est un objet de données éditable et contient sa source dans le classeur incorporé. Les supports de calcul ne bornent pas les pertes réelles.'],sources=[fin[rid]['samples_file'],'results/finance/model_results.json, '+rid])
    chart(s,'Part des années fictives par classe',cats,[{'name':rid,'values':[n/len(values) for n in counts],'color':TEAL}],w=864,h=310,
          percent=True,unit='Part des années',source=f'Échantillons sauvés {rid}, 200 000 années fictives, graine {fin[rid]["simulated"]["seed"]}. Classes calculées par slides/build_content.py.')
    footer(s,f'{rid}, modèle actuel en confiance C. Classes de largeur différente, proportions et non densité. Masse à zéro incluse')

s=appendix('La fréquence du cœur domine la sensibilité','Un facteur à la fois, plages choisies par l’analyste',
 cues=['Les écarts dépendent des plages de test, pas d’une part universelle de variance expliquée. La probabilité du cœur passe de 10 à 70 %, donnant ALE 602 à 7 923 kMAD/an.',
 'Le stress de dépendance couple fréquence et reprise dégradée : 25 % d’années stressées avec fréquence×2 et q=70 %, sinon fréquence×2/3 et q=10 %. Les moyennes marginales sont maintenues mais l’ALE monte à environ 3 187 kMAD/an.',
 'Dans les variantes à 50 000 essais, le P95 R02 monte de 14 144 à 17 402 sous cette dépendance. Le regroupement en campagnes R05 porte le P95 de 982 à 1 281 kMAD à même ALE analytique. Ces variantes ne remplacent pas le central de 200 000 essais.'],
 sources=['results/finance/sensitivity_ale.json','results/finance/sensitivity_tail.json','analysis/quantification_financiere.md, sensibilités'])
rows=[[x['risk_id']+' '+x['driver'],fr(x['low_ale_kmad']),fr(x['central_ale_kmad']),fr(x['high_ale_kmad'])] for x in sensitivity[:6]]
table(s,['Facteur','ALE bas','Central','ALE haut'],rows,h=315,widths=[.49,.17,.17,.17],size=16)

s=appendix('Hypothèses financières et scénarios alternatifs','Jeux bas/central/haut, sans interprétation en quantiles ou limites réelles',
 cues=[(ROOT/'analysis/hypotheses_financieres.md').read_text(encoding='utf-8-sig')],
 sources=['data/financial_model_inputs.json, assumptions/cases','analysis/hypotheses_financieres.md'])
rows=[]
for rid in ['R02','R05']:
    for key,label in [('low','Bas'),('central','Central'),('high','Haut')]:
        a=fin[rid]['cases'][key]
        rows.append([rid,label,fr(a['sle_kmad_per_event'],1),fr(a['aro_events_per_year'],3),fr(a['ale_kmad_per_year'],1)])
table(s,['Risque','Jeu','SLE, kMAD','ARO, /an','ALE, kMAD/an'],rows,h=295,widths=[.15,.16,.23,.2,.26],size=17)
note(s,'R02 haut : F03 supplémentaire seulement si sa ventilation démontre l’absence de double comptage')

s=appendix('Catalogue complet et statut de portefeuille','Prix pédagogiques intégraux CAPEX + OPEX année 1, total 3 670 kMAD',
 cues=[f"{m['id']} {m['label']}. Décision : {m['decision']}. Motif : {m['rationale']}. Effet : {m['expected_effect']}. Dépendances : {m['dependencies_and_feasibility']}. Preuve : {m['effectiveness_evidence']}." for m in measures.values()],
 sources=[case_source('M01–M12','10'),'data/treatment_portfolio.json'])
table(s,['ID','Mesure','kMAD','Décision année 1'],[[m['id'],m['label'],m['cost_year_one_kmad'],'Retenu proposé' if m['selected'] else 'Différé, non financé'] for m in measures.values()],h=324,widths=[.09,.53,.12,.26],size=14)

for group in [roadmap['funded_actions'][:4],roadmap['funded_actions'][4:]]:
    s=appendix('Réception des lots '+group[0]['id']+' à '+group[-1]['id'],'Chaque réduction exige une couverture et un test d’efficacité satisfaisants',
        cues=[json.dumps(a,ensure_ascii=False) for a in group],sources=['data/treatment_roadmap.json, funded_actions','data/treatment_portfolio.json'])
    table(s,['Lot / risques / période','Responsable / dépendances','Preuve et test'],[[a['id']+'\n'+', '.join(a['risk_ids'])+'\nM'+str(a['start_month'])+'–M'+str(a['end_month']),a['responsible_owner_proposed']+'\n'+', '.join(a['dependencies']),a['completion_evidence']+'\n'+a['effectiveness_test_id']] for a in group],h=325,widths=[.22,.24,.54],size=14)

s=appendix('Reste à financer et à prouver','Une marge de 80 kMAD ne chiffre pas les engagements inconnus',
 cues=[f"{x['id']} {x['item']}. Montant non fourni. Responsable : {x['owner']}. Action : {x['action']}" for x in budget['unpriced_commitments']],
 sources=['data/treatment_budget.json, U01–U05','data/recovery_exercise_plan.json, EX02'])
table(s,['Besoin','Statut','Décision'],[
 ['M10 exercice complet','150 kMAD hors PA','PA + M10 = 2 270, au moins 70 au-delà du plafond'],
 ['Laboratoire propre, capacité et rejeu','Non chiffré, non prouvé','Devis et preuves avant exercice / crédit de reprise'],
 ['Charge interne et exploitation','U01, inconnue','Ressources identifiées et disponibles'],
 ['Audit indépendant, régularisations','U02/U03, inconnus','Dater obligations et financer ce qui arrive à échéance'],
 ['Renouvellements, volumes et devis','U04/U05, inconnus','Pas de coût année 2 inventé']],h=316,widths=[.35,.24,.41],size=16)

for ids,title in [(['RC00','RC01','RC02','RC03','RC04','RC05'],'Confinement, identités et copie propre'),
                  (['RC06','RC07','RC08','RC09','RC10','RC11'],'Restauration, validation et retour métier')]:
    group=[a for a in pra['steps'] if a['id'] in ids]
    s=appendix(title,'PRA R02, portes de confiance et preuves avant reconnexion',
        cues=[f"{a['id']} {a['phase']}. Responsable : {a['owner']}. Prérequis : {a['depends_on']}. Actions : {' ; '.join(a['actions'])}. Porte de sortie : {a['exit_gate']}. Preuve : {a['evidence_to_keep']}. Capacités : {a['required_capability_ids']}." for a in group],
        sources=['data/cyber_recovery_plan.json, '+', '.join(ids),case_source('P11–P15','7')])
    table(s,['Phase','Actions et porte','Responsable / preuve'],[[a['id']+'\n'+a['phase'],a['exit_gate'],a['owner']+'\n'+a['evidence_to_keep']] for a in group],h=326,widths=[.24,.43,.33],size=13.5)

s=appendix('Capacités et lacunes de reprise','Dix lacunes ouvertes, treize capacités sans preuve complète de reprise saine',
 cues=[f"{c['id']} {c['capability']}. Statut : {c['status']}. Source : {c['source']}. Mesures : {c['linked_selected_measures']}. Limite : {c['limitation']}. Responsable : {c['owner']}." for c in pra['capabilities']],
 sources=['data/cyber_recovery_plan.json, CP01–CP13 et GR01–GR10'])
table(s,['Lacune','Responsable','Preuve de clôture'],[[g['id']+' '+g['gap'],g['owner'],g['closure_evidence']] for g in pra['gaps']],h=325,widths=[.39,.22,.39],size=13.5)

s=appendix('Exercice technique et exercice intégré','Conçus, non exécutés, sans interruption pendant les heures d’ouverture',
 cues=[f"{m['id']} {m['type']}. Périmètre : {m['scope']}. Financement : {m['funding_status']}. Limites : {m['limitations']}." for m in exercise['modules']]
     + ['Participants : '+', '.join(exercise['participants']), 'Prérequis : '+' ; '.join(exercise['preconditions']),
        'Mesure : '+str(exercise['measurement']), 'Critères : '+' ; '.join(exercise['success_criteria']),
        'Échec : '+exercise['failure_handling'], 'Retest : '+exercise['retest'], 'Fenêtres : '+exercise['operating_hours']],
 sources=['data/recovery_exercise_plan.json','ACAPS P.IN.05/2023, art.16 : '+lsources['SJ04']['url']])
table(s,['Injection','Décision ou preuve attendue'],[[x['id']+' '+x['phase'],x['inject']] for x in exercise['injects']],h=324,widths=[.27,.73],size=15)

for start in [0,6]:
    group=acceptance[start:start+6]
    s=appendix('Fiches de décision '+group[0]['risk_id']+' à '+group[-1]['risk_id'],'Propositions non approuvées, date D et signatures absentes',
        cues=[f"{a['id']} propriétaire : {a['business_owner_proposed']}. Autorité : {a['authorized_decision_maker_proposed']}. Cible : {a['target_residual_exposure']}. Décision : {a['proposed_decision']}. Motif : {a['justification']}. Conditions : {' ; '.join(a['conditions'])}. Revue dossier : {a['proposed_dossier_review_date']} proposée. Échéance : {a['expiry_rule']}. Escalade : {a['escalation']}" for a in group],
        sources=['data/proposed_acceptance_records.json','data/acceptance_framework.json'])
    table(s,['Risque / propriétaire','Autorité / haut cible','Proposition et durée'],[[a['risk_id']+'\n'+a['business_owner_proposed'],a['authorized_decision_maker_proposed']+'\n'+a['target_residual_exposure']['upper_band'],
       ('Instruction de licéité préalable' if a['risk_id']=='R08' else 'Exception temporaire licite seulement')+'\n'+str(a['maximum_temporary_days'])+' j max, revue '+str(a['first_review_max_calendar_days_after_D'])+' j max'] for a in group],h=324,widths=[.32,.38,.3],size=14)

for start in [0,5]:
    group=kri[start:start+5]
    s=appendix('Indicateurs '+group[0]['id']+' à '+group[-1]['id'],'Formule, source, fréquence, responsable, seuils et action',
        cues=[f"{k['id']} {k['indicator']}. Risques : {k['risk_ids']}. Formule : {k['formula']}. Unité : {k['unit']}. Source : {k['data_source']}. Fréquence : {k['frequency']}. Propriétaire : {k['owner']}. Seuils : {k['warning_threshold']} / {k['critical_threshold']}. Facettes : {k['faceted_thresholds']}. Forçage critique : {k['critical_overrides']}. Réponse : {k['required_response']}. Baseline : {k['baseline_at_cutoff']}. Qualité : {k['data_quality_rule']}." for k in group],
        sources=['data/kri_register.json, '+', '.join(k['id'] for k in group)])
    rows=[]
    for k in group:
        thresholds=f"{k['warning_threshold']['operator']}{k['warning_threshold']['value']} / {k['critical_threshold']['operator']}{k['critical_threshold']['value']}"
        if k['faceted_thresholds']:
            thresholds=' ; '.join(x['scope']+': '+str(x['warning_minutes'])+'/'+str(x['critical_minutes'])+' min' for x in k['faceted_thresholds'])
        rows.append([k['id']+' '+k['indicator']+'\n'+', '.join(k['risk_ids']),k['formula']+'\n['+k['unit']+']',k['owner']+'\n'+k['frequency'],thresholds+'\n'+k['required_response']['critical']])
    table(s,['Indicateur / risques','Formule','Propriétaire / fréquence','Seuils / réponse critique'],rows,h=326,widths=[.24,.29,.2,.27],size=12.5)
    footer(s,'Sources, qualité, baselines et réponses alerte/critique complètes dans les notes. Seuils proposés, aucune collecte réelle')

s=appendix('Consultation et revue du dispositif','Coordination proposée, sans réunion ou notification réellement créée',
 cues=[f"{c['id']} participants : {c['participants']}. Quand : {c['when']}. Décision : {c['decision']}" for c in com['consultations']]
     +[(ROOT/'analysis/revues_declencheurs.md').read_text(encoding='utf-8-sig')],
 sources=['data/communication_consultation_plan.json','data/review_monitoring_framework.json'])
table(s,['Consultation','Quand','Décision à préparer'],[[c['participants'],c['when'],c['decision']] for c in com['consultations']],h=326,widths=[.3,.23,.47],size=14)

# Registres d'hypothèses complets répartis en notes, avec repères lisibles.
assumptions_text=(ROOT/'analysis/registre_hypotheses.md').read_text(encoding='utf-8-sig')
split=assumptions_text.split('## ')
for part in range(2):
    chunks=split[part::2]
    s=appendix('Hypothèses : registre '+str(part+1)+' sur 2','Registre intégral dans les notes, aucune hypothèse transformée en fait',
        cues=chunks,sources=['analysis/registre_hypotheses.md','data/risk_register.json, AR01–AR12','data/target_residual_assumptions.json, TR01–TR12'])
    panel(s,'Points déterminants','Probabilité annuelle du cœur\nDurées et coûts économiques\nTaux de cas, gravité et campagnes\nPopulations réellement exposées\nDépendances et indépendances de calcul',48,420,size=19)
    panel(s,'Conditions de validation','Rapports détaillés et données individuelles\nTests et couverture effective des mesures\nBIA métier et fournisseurs\nStatuts, pièces et voies légales\nRessources et coûts complets',520,392,size=19)

s=appendix('Préparer dix minutes de questions','Dix questions, une minute indicative chacune, réponse collective possible',
 sources=['Préparation orale proposée, aucune répétition réelle affirmée'])
qa=[
 ('Pourquoi aucun risque acceptable ?','Les douze actuels sont Élevés/Critiques. Confiance C et bornes hautes empêchent une acceptation ordinaire. Le portefeuille n’est pas un acte de rétention.','05,13,19'),
 ('Pourquoi ne pas créditer les contrôles ?','Nous reconnaissons leur couverture et leurs résultats, mais aucune efficacité annuelle suffisamment démontrée ne justifie une baisse centrale. Les fiches séparent présence, efficacité et limites.','07,09–10'),
 ('Pourquoi PA plutôt que PB ?','PA maintient un garde-fou cloud face à P04/I04 et aux revues non prouvées. PB coûte 2 020 et inclut M10, mais retirer M07 demande une preuve de contrôle équivalent.','15–16'),
 ('Pourquoi ARO 0,455 pour p=35 % ?','p décrit au moins un épisode. Le mélange Gamma-Poisson impose P(N=0)=(1+θ)^−4. Avec p=0,35, ARO=4θ=0,454835, sans conversion d’un score en argent.','11–12'),
 ('Pourquoi ALE fraude différente de 520 ?','520 kMAD est un total net historique de 14 cas. Le futur utilise un taux incertain moyen 12,8 et une gravité moyenne 42,38, sans imposer leur répétition.','11'),
 ('Que signifie P95 et la médiane zéro ?','Le P95 R02 est un percentile annuel modélisé, pas un plafond ni une confiance statistique. Environ 65 % des années fictives sont sans épisode, ce qui rend la médiane nulle.','12'),
 ('Les pertes sont-elles comptées deux fois ?','F01 est exclu du cœur, F03 n’est pas ajouté au central, R12 prolonge R02. Les 14 fraudes constituent une population unique. Aucun total de portefeuille n’est revendiqué.','08,11'),
 ('Pourquoi 12 h ne valide pas la reprise ?','C’est une bascule technique. Elle dépasse les 8 h de déclaration, avec 1 h de perte contre 30 min tolérées. Mobile exclu et confiance de reconstruction non prouvée.','17'),
 ('Faut-il notifier en 72 heures ?','Aucun délai universel de violation à 72 h n’est identifié dans la loi 09-08 consultée. Conformité applique le texte et le rôle précis, notamment ACAPS17 et les branches conditionnelles de 05-20.','04,20'),
 ('Que signer aujourd’hui ?','Un accord de programme sous visas, des responsabilités et des demandes de preuve/financement. Pas une acceptation globale, une déclaration de conformité ni une garantie de gains.','19,22')]
table(s,['Question','Réponse à défendre','Repères principaux'],[[q,a,ref] for q,a,ref in qa[:5]],h=326,widths=[.26,.61,.13],size=14)
s['cues']=[q+' Réponse : '+a+' Repères : '+ref+'.' for q,a,ref in qa]
s=appendix('Questions : reprise, droit et décision','Les quatre membres doivent pouvoir répondre sur ces sujets',
 cues=[q+' Réponse : '+a+' Repères : '+ref+'.' for q,a,ref in qa[5:]],sources=['Préparation orale proposée, textes et calculs référencés dans les diapositives citées'])
table(s,['Question','Réponse à défendre','Repères principaux'],[[q,a,ref] for q,a,ref in qa[5:]],h=326,widths=[.26,.61,.13],size=14)

# L'inventaire de sources n'est pas l'unique support des citations : chaque slide est sourcée.
s=appendix('Sources et limites de vérification','Sources précises également dans les notes de chaque diapositive concernée',
 cues=[lsources[s]['title']+' : '+lsources[s]['url']+' Statut : '+lsources[s]['effective_status_at_cutoff'] for s in lsources]
     +['Sources de notification complémentaires : '+str(notifications['sources']),
       'Le paquet original comporte 21 diapositives et aucun modèle officiel de réponse de 22 slides. Les schémas source ont été inspectés aux sprints antérieurs. Le dossier est académique, pas un audit de terrain.'],
 sources=['sources/Kawkab_Assurances_Enonce_EMSI.pptx','sources/inventaire_sources.md','sources/recherche_notifications_sprint6.md'])
panel(s,'Énoncé et données','21 diapositives originales préservées\nP01–P15, I01–I05\nF01–F05 et M01–M12\nRapports détaillés non joints\n\nArrêté du cas : 30 novembre 2026',48,412,size=19)
panel(s,'Références vérifiées','CNDP, lois 09-08 et procédures\nACAPS, assurances et instruction cyber\nDGSSI, 05-20, DNSSI et cloud\nISO, fiche publique 27005:2022\nNIST SP 800-30 Rev.1\n\nRecherche : 18 décembre 2026',520,392,size=18)

# Index des annexes construit après stabilisation de l'ordre.
groups=[('Parole et méthode','A02–A04'),('Risques R01–R12',risk_annex['R01']+'–'+risk_annex['R12']),
        ('Preuves, incidents et traçabilité','A17–A24'),('Obligations et notification','A25–A36'),
        ('Finance et simulation','A37–A44'),('Catalogue et réception','A45–A48'),
        ('PRA, exercices et gouvernance','A49–A57'),('Hypothèses, questions et sources','A58 et suivantes')]
# Les repères exacts sont recalculés depuis les titres, pas supposés par le lecteur.
sections=[]
for i,a in enumerate(slides[22:]):
    if i in [0,1,2,3,4,16,21,23,24,30,34,36,40,43,44,45,48,51,53,55,56,58,60]:
        sections.append([a['appendix_id'],a['title']])
table(index_slide,['Contenu','Repères'],groups,h=326,widths=[.74,.26],size=17)
index_slide['cues'] += ['Index intégral : '+' ; '.join(a['appendix_id']+' '+a['title'] for a in slides[22:])]

from refine_content import refine
refine(slides)
from refine_sprint8 import refine as refine8
refine8(slides)

for i,s in enumerate(slides,1):
    s['physical_number']=i
    if not s['source_footer']:
        s['source_footer']='Sources et justifications détaillées dans les notes de cette diapositive'
    if s['main']:
        s['cues'].insert(0,f"{s['speaker']}, temps cible {s['duration_seconds']} secondes. Position {s['main_number']}/22.")
    else:
        s['subtitle']=s['appendix_id']+'  '+s['subtitle']
    s['cues']=[clean(x) for x in s['cues']]
    s['sources']=[str(x) for x in s['sources']]
    assert not s['title'].endswith('.') and not s['subtitle'].endswith('.')

spec={'title':'Kawkab Assurances, décisions sur le risque cyber', 'date':'2026-12-18',
      'width_pt':960,'height_pt':540,'font':'Arial','colors':{'navy':NAVY,'teal':TEAL,'ink':INK,'muted':MUTED,'bands':COLORS},
      'main_slide_count':22,'main_duration_seconds':1200,'slides':slides,
      'risk_annex_map':risk_annex,'legal_annex_map':legal_annex,
      'canonical_rule':'Registre courant pour scores, résultats finance pour chiffres monétaires, budget PA pour prix. Documents historiques explicitement historiques.'}
save('slides/deck_content.json',spec)

reconcile='''# Réconciliation et gel Sprint 7

Date : 18 décembre 2026. Arrêté : 30 novembre 2026. Le gel ne déclare ni mise en œuvre, ni acceptation.

| Sujet | Référence courante / résolution |
|---|---|
| Identifiants | R01–R12, P01–P15, I01–I05 inchangés |
| Cotations | Registre courant Sprint 5/6. Inhérent et actuel : cinq Critiques, sept Élevés. Aucun crédit central numérique aux contrôles existants, dont les faits et limites restent reconnus |
| Anciens crédits R01/R07 | Retirés au Sprint 5. Les textes historiques et les mentions de réduction « à valider » n’ajoutent aucun crédit au gel courant |
| Ancienne confiance B R05 | Historique Sprint 3/4. Le registre courant utilise C. Le modèle financier reste C et sa probabilité annuelle générative remplace l’ancienne hypothèse, sans changer V5 |
| Finance | Résultats centraux sauvegardés, 200 000 années par risque. ALE 2 565,271 et 542,476 kMAD/an. Pas d’ALE cible ou de total de portefeuille |
| Unités | SLE par épisode central R02 / cas individuel R05. ARO par an. P95 annuel. 1 kMAD=1 000 MAD |
| Recouvrements | R12 branche de R02, F01 exclu du cœur et F03 sans supplément central. R05/R10 dédupliqués en cas hybride |
| Statuts catalogue | Le catalogue originel est une liste de candidats. Les décisions courantes sont celles de treatment_portfolio.json : PA proposé, aucun achat présumé |
| Budget | Sept lots à prix intégraux : 2 120 kMAD, marge 80. M10 non retenu, ajout 150 donne 2 270. Les coûts inconnus restent inconnus |
| Cibles | 3 Critiques, 8 Élevés, 1 Modéré, tous C. Impact inchangé. Après validation fin M12, horizon distinct de l’année de déploiement |
| Décisions | DP1 conditionnel pour préparation/recommandation. DP2 négatif. Douze fiches non approuvées, aucun signataire réel |
| Reprise | Réplication 30 min, test 12 h/perte 1 h, tolérances métier distinctes. RTO/RPO proposés non démontrés. Mobile hors test, rapport détaillé GED non joint |
| Droit | J01–J12 fondés sur sources officielles. JC01–JC04 et branches NL02–NL05 conditionnelles. Aucune IIV inventée. Orientations SBR non comptées comme loi. Aucun délai universel 72 h |
| Statut des anciennes validations | Résultats propres aux sprints à leur date. Le gel et la validation Sprint 7 portent sur la restitution courante sans réécrire l’histoire |

Les sources officielles 09-08, 05-20 et décret cloud ont été rouvertes via web au Sprint 7. L’URL ACAPS sans www a renvoyé une erreur temporaire. La variante officielle www a ouvert le PDF, sans texte extractible ; la copie officielle locale vérifiée et les lectures visuelles des sprints 2/6 restent la base détaillée. Aucune modification juridique future n’a été appliquée rétroactivement.

Le moteur @oai/artifact-tool et les outils create/connect Spaces sont absents de la session. PowerPoint 16.0 est disponible via son API COM. La construction et le rendu locaux utilisent cette API, sans installation de dépendance ou usage de python-pptx.

Empreintes : slides/build/input_manifest.json. Résultats figés : slides/frozen_results.json. Contenu : slides/deck_content.json.
'''
(ROOT/'analysis/reconciliation_sprint7.md').write_text(reconcile,encoding='utf-8')

oral=['# Préparation orale — Kawkab Assurances','',
 'Répartition proposée, sans noms inventés. Présentation : **20 minutes**. Questions : **10 minutes**. Aucun entraînement réalisé n’est affirmé.','',
 '| Diapositive | Thème | Intervenant | Secondes | Cumul |','|---|---|---|---:|---|']
total=0
for s in slides[:22]:
    total+=s['duration_seconds']
    oral.append(f"| {s['main_number']:02} | {s['topic']} | {s['speaker']} | {s['duration_seconds']} | {total//60:02}:{total%60:02} |")
oral+=['','Chaque consultant dispose de 300 secondes. Les annexes ne s’ajoutent pas au temps principal.','',
       '## Préparer les quatre membres','',
       '- Lire les douze fiches et vérifier V, I, bande, propriétaire, preuves et frontière de perte.',
       '- Recalculer les deux ALE, expliquer ARO distinct de p, P95, masse à zéro et sensibilité.',
       '- Défendre PA/PB/PC, le prix intégral des lots, la marge et les coûts non chiffrés.',
       '- Retrouver les articles officiels, les conditions de champ et les échéances sans règle générique.',
       '- Expliquer les portes de confiance du PRA et les limites du test de mars.',
       '- Faire une répétition croisée : chaque membre répond hors de son bloc, puis un autre vérifie la preuve.',
       '', '## Questions, une minute indicative chacune','']
for i,(q,a,ref) in enumerate(qa,1):
    oral += [f'### {i:02}. {q}', '',a+' Repères : diapositives '+ref+'.','']
(OUT/'Preparation_orale_Kawkab.md').write_text('\n'.join(oral)+'\n',encoding='utf-8')

outline=['# Plan final, 22 diapositives principales et annexes','',
         'Structure proposée, aucun modèle officiel de réponse fourni. Les annexes sont hors des 20 minutes.','']
for s in slides:
    ident=f"{s['main_number']:02}" if s['main'] else s['appendix_id']
    outline.append(ident+' — '+s['title'].replace('\n',' : '))
(ROOT/'slides/plan_final.md').write_text('\n'.join(outline)+'\n',encoding='utf-8')
print(f'Contenu figé : 22 principales + {len(slides)-22} annexes, 1 200 secondes, données réconciliées.')
