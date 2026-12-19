"""Vérifie la fondation livrée contre les sources, sans coter de risque."""
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def read(name):
    return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def check(name,condition,evidence):
    checks.append({'check':name,'passed':bool(condition),'evidence':evidence})
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

source=ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx'
original=Path('C:/Users/us/Downloads/Kawkab_Assurances_Enonce_EMSI.pptx')
raw=read('source_extraction.json'); layout=read('source_layout.json')
check('Original et copie identiques',original.exists() and sha(original)==sha(source),'Comparaison SHA-256 aux deux chemins réels')
check('Extraction et disposition liées à la source',sha(source)==raw['sha256']==layout['source_sha256'],sha(source))
with ZipFile(source) as z:
    check('Paquet PowerPoint intègre',z.testzip() is None,'CRC de toutes les entrées ZIP')
    native_notes=[p for p in z.namelist() if p.startswith('ppt/notesSlides/notesSlide') and p.endswith('.xml')]
check('21 slides sources dans l’ordre réel',[s['number'] for s in raw['slides']]==list(range(1,22)),'presentation.xml et relations')
coverage=read('source_slide_inventory.json')
check('Inventaire complet et titres exacts',[s['source_slide'] for s in coverage]==list(range(1,22)) and all(s['title'] in raw['slides'][s['source_slide']-1]['paragraphs'] for s in coverage),'21 entrées numérotées, titres confrontés à l’OOXML')
check('Texte conservé dans l’ordre de lecture',all(all(p in '\n'.join(s['reading_order']) for p in raw['slides'][s['number']-1]['paragraphs'] if p.strip()) for s in layout['slides']),'Aucun paragraphe source non vide absent de la version de lecture')
check('Notes substantielles inventoriées',len(native_notes)==len(layout['notes_parts'])==11 and all(not s['notes'] for s in raw['slides']),'11 parties de notes ; aucun contenu substantiel détecté')
check('Aucun objet visuel embarqué omis',raw['embedded_parts']==[],'Pas de média, SmartArt ni graphique ; géométrie des formes conservée')
tables=read('source_tables.json')
check('Sept tableaux documentaires',[t['source_slide'] for t in tables]==[5,6,7,8,9,10,21] and [len(t['rows']) for t in tables]==[5,5,5,5,5,6,8],'Trois audits, incidents, finances, catalogue, barème')

audit=read('audit_evidence.json'); incidents=read('incidents.json')
required=['source','source_date','source_date_precision','source_slide','supports','does_not_establish','open_questions']
check('15 observations P uniques',[e['id'] for e in audit]==[f'P{i:02}' for i in range(1,16)],'P01–P15')
check('5 incidents/signaux I uniques',[e['id'] for e in incidents]==[f'I{i:02}' for i in range(1,6)],'I01–I05')
check('Champs complets des vingt entrées',all(all(k in e and e[k] for k in required) for e in audit+incidents),'Source/date, observation, slide, étaye, limites et questions')
check('Constats P transcrits exactement',all(e['finding_verbatim'] in raw['slides'][e['source_slide']-1]['paragraphs'] and e['source_date_verbatim'] in raw['slides'][e['source_slide']-1]['paragraphs'] for e in audit),'Comparaison au texte brut, sans reformuler les observations')
check('Faits I et conséquences transcrits exactement',all(e['observation_verbatim'] in raw['slides'][7]['paragraphs'] and e['consequence_verbatim'] in raw['slides'][7]['paragraphs'] for e in incidents),'Comparaison des deux champs à la source 08')
check('Dates inconnues conservées',all(e['source_date_precision']=='inconnue' for e in incidents) and all(e['source_date']=='Non indiquée' for e in audit if e['id'] in ['P11','P12','P14','P15']),'Aucune date individuelle d’incident ni de rapport non daté inventée')
check('Aucune cotation dans les registres P/I',all(not any(re.search(r'score|likelihood|impact_score|risk_rating',k,re.I) for k in e) for e in audit+incidents),'Les registres contiennent des preuves et questions, aucun score')

review=read('visual_review.json')
check('Inspection des schémas et du catalogue tracée',{r['source_slide'] for r in review}=={4,10,12} and all(r['inspected'] and r['source_sha256']==sha(source) and sha(ROOT/r['image_path'])==r['image_sha256'] for r in review),'Revues réellement effectuées, images et source reliées par empreintes ; pas rendu natif')
source4=layout['slides'][3]
lines=[s for s in source4['shapes'] if s['geometry']=='line']
check('Six flèches du schéma conservées',len(lines)==6 and all(s['tail_arrow']=='triangle' and s['head_arrow'] is None and s['w']>0 and s['h']==0 for s in lines),'Source 04 : six flèches horizontales vers la droite, sans liaison verticale inventée')
refs=read('references_extraites.json')
check('Références transcrites sans vérification inventée',len(refs)==4 and all(r['description_verbatim'] in raw['slides'][10]['paragraphs'] and 'non vérifiés' in r['verification_status'] for r in refs),'Quatre blocs de références source 11 ; aucun article juridique validé dans ce sprint')

finance=read('financial_inputs.json'); ledger=read('financial_ledger.json')
expected=[(30,30,'kMAD/heure'),(120,120,'kMAD/heure'),(300,800,'kMAD/événement'),(15,80,'kMAD/cas'),(50,150,'MAD/dossier concerné')]
check('Cinq coûts indicatifs et unités exactes',[(f['low'],f['high'],f['unit']) for f in finance['inputs']]==expected and all(f['value_verbatim'] in raw['slides'][8]['paragraphs'] and f['caution_verbatim'] in raw['slides'][8]['paragraphs'] for f in finance['inputs']),'MAD pour exposition ; kMAD pour autres taux/coûts ; source 09')
check('Montants complémentaires conservés',[e['id'] for e in ledger]==[f'F{i:02}' for i in range(1,10)] and [(e['value'],e['source_slide']) for e in ledger[5:]]==[(2200,2),(50,5),(520,8),(45,8)],'Budget, seuil P03, pertes I02 et coût I03 ; aucun zéro attribué à I01')
check('Conversion explicite du budget',finance['budget_year_one_kmad']==2200 and finance['mad_per_kmad']==1000 and finance['budget_year_one_kmad']*finance['mad_per_kmad']==2200000,'2 200 kMAD = 2 200 000 MAD')
measures=read('candidate_measures.json'); reconciliation=read('catalogue_reconciliation.json')
check('Douze mesures, coûts et unités présents',len(measures)==12 and [m['id'] for m in measures]==[f'M{i:02}' for i in range(1,13)] and all(m['unit']=='kMAD' and m['year']==1 and m['source_slide']==10 for m in measures),'Année 1, CAPEX + OPEX')
source10=layout['slides'][9]
cost_shapes=[s for s in source10['shapes'] if re.fullmatch(r'\d+',s['text']) and .24*layout['height_emu']<s['y']<.86*layout['height_emu']]
check('Recalcul direct des cellules sources',len(cost_shapes)==12 and sum(int(s['text']) for s in cost_shapes)==3670,'Douze cellules numériques du source, sans utiliser le total attendu comme entrée')
check('Deux méthodes de somme concordantes',sum(m['cost_year_one_kmad'] for m in measures)==reconciliation['independent_catalogue_total_kmad']==reconciliation['normalized_catalogue_total_kmad']==3670 and reconciliation['left_subtotal_kmad']==1830 and reconciliation['right_subtotal_kmad']==1840,'1 830 + 1 840 = 3 670 kMAD ; écart au total attendu nul')
check('Écart au budget documenté',reconciliation['catalogue_minus_budget_kmad']==3670-2200==1470 and reconciliation['difference_vs_expected_kmad']==0,'Catalogue supérieur de 1 470 kMAD ; pas de prix forcé')
check('Aucune mesure sélectionnée',reconciliation['selected_measures'] is None and all(m['status']=='Mesure candidate, non sélectionnée, non mise en œuvre' for m in measures),'Catalogue séparé du futur plan')
rubric=read('grading_rubric.json')
check('Barème de 20 points exact',len(rubric['criteria'])==8 and sum(c['points'] for c in rubric['criteria'])==rubric['recomputed_total']==20,'2 + 3 + 4 + 3 + 4 + 1 + 1 + 2')

matrix=read('requirements_matrix.json')
check('36 exigences et champs de traçabilité',[r['id'] for r in matrix]==[f'EX{i:02}' for i in range(1,37)] and all(all(k in r for k in ['source_slides','required_work','planned_artifact','planned_response_slides','completion_evidence','status']) for r in matrix),'EX01–EX32 conservés ; EX33–EX36 ajoutés')
check('Numéros source/réponse valides',all(all(1<=s<=21 for s in r['source_slides']) and all(1<=s<=22 for s in r['planned_response_slides']) for r in matrix),'Sources 01–21, réponses 01–22 ; hors-slides explicite si liste vide')
self_report='results/validation_sprint1.md'
check('Preuves disponibles effectivement présentes',all((ROOT/p).is_file() for r in matrix for p in r['completion_evidence'] if p!=self_report),'Fichiers de preuve existants ; ce rapport est écrit à la fin du contrôle')
structure=(ROOT/'slides/structure_proposee_22_slides.md').read_text(encoding='utf-8')
rows=re.findall(r'^\| (\d{2}) \| (.*?) \|.*?\| ([ABCD]) \| (\d+) \|$',structure,re.M)
check('Structure de 22 slides et sujets 07/08',[int(r[0]) for r in rows]==list(range(1,23)) and rows[6][1]=='Dépendances et contrôles existants' and rows[7][1]=='Scénarios de risque' and rows[21][1]=='Décisions demandées et limites','Structure explicite du Sprint 1 ; registres complets en annexe')
check('20 minutes et quatre voix',sum(int(r[3]) for r in rows)==1200 and all(sum(int(r[3]) for r in rows if r[2]==v)==300 for v in 'ABCD'),'1 200 secondes ; 300 par voix ; 10 minutes de questions prévues')
check('Fondation et lacunes documentées',all((ROOT/p).is_file() for p in ['README.md','PROJECT_STATE.md','analysis/comprehension_projet.md','analysis/registre_hypotheses.md','analysis/journal_decisions.md','sources/inventaire_sources.md']),'Mandat, exigences, sources et incertitudes maintenus')
check('Travaux antérieurs préservés',all((ROOT/'results/historique/avant_sprint1'/p).is_file() for p in ['PROJECT_STATE.md','validation_collecte.md','validation_collecte.json','matrice_exigences_validation.md','structure_proposee_22_slides.md']),'Historique avant augmentation du Sprint 1')
check('Aucune présentation finale ni modèle de risque produit',not list((ROOT/'deliverables').rglob('*.*')) and not list((ROOT/'models').rglob('*.*')),'Le Sprint 1 ne produit que la fondation documentaire et les vues de lecture source')

result={'date':'2026-12-18','sprint':1,'scope':'Fondation documentaire uniquement',
        'checks_total':len(checks),'checks_passed':sum(c['passed'] for c in checks),
        'limitations':['Vues de lecture OOXML, pas ouverture ni rendu natif PowerPoint.',
                       'Textes juridiques externes et pièces techniques détaillées non vérifiés.',
                       'Aucun score, fréquence, ALE, sélection de mesure ou acceptation de risque produit.'],
        'checks':checks}
(ROOT/'results/validation_sprint1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Vérification du Sprint 1','',
       f"18 décembre 2026 — **{result['checks_passed']}/{len(checks)} contrôles réussis**.",'',
       'Portée : fondation documentaire, sans validation d’une analyse de risque finale.','',
       '| Contrôle | Résultat | Éléments vérifiés |','|---|---|---|']
lines += [f"| {c['check']} | {'OK' if c['passed'] else 'ÉCHEC'} | {c['evidence']} |" for c in checks]
lines += ['', '## Limites et suites','']+['- '+l for l in result['limitations']]+['',
          'Le sens des diagrammes 04 et 12 a été inspecté dans les vues OOXML affichées. La source reste conservée ; les échecs natifs antérieurs ne sont pas effacés. La réserve sur la fidélité du rendu natif est distincte de la compréhension documentaire désormais obtenue.', '',
          'Les informations manquantes sont recensées dans le registre des hypothèses et les questions P/I. Elles ne sont pas remplacées par des faits supposés. Le prochain sprint n’est pas lancé automatiquement.']
(ROOT/self_report).write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"Sprint 1 : {result['checks_passed']}/{len(checks)} contrôles réussis.")
for c in checks:
    if not c['passed']:print('ÉCHEC : '+c['check'])
raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
