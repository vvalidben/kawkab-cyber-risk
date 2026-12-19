"""Vérifie le PPTX effectivement sauvé et les références de restitution.

L'inspection visuelle est consignée séparément après affichage des rendus réels.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from zipfile import ZipFile
import json
import re
import sys
import math
import xml.etree.ElementTree as ET
from datetime import date

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'slides'))
from link_chart_workbooks import refs, cell_values
PPT=ROOT/'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx'
NS={'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
    'c':'http://schemas.openxmlformats.org/drawingml/2006/chart',
    'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'pkg':'http://schemas.openxmlformats.org/package/2006/relationships'}
checks=[]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def check(label,passed,detail=''):checks.append({'check':label,'passed':bool(passed),'detail':detail})
def all_text(root):return '\n'.join(x.text or '' for x in root.findall('.//a:t',NS))
spec=read('slides/deck_content.json')
freeze=read('slides/frozen_results.json')
check('Le fichier PowerPoint final existe et dépasse 100 ko',PPT.is_file() and PPT.stat().st_size>100000)
with ZipFile(PPT) as z:
    check('Archive PPTX intègre',z.testzip() is None)
    presentation=ET.fromstring(z.read('ppt/presentation.xml'))
    rels=ET.fromstring(z.read('ppt/_rels/presentation.xml.rels'))
    targets={r.attrib['Id']:r.attrib['Target'] for r in rels}
    ids=presentation.findall('p:sldIdLst/p:sldId',NS)
    parts=['ppt/'+targets[r.attrib['{'+NS['r']+'}id']].lstrip('/') for r in ids]
    parts=[p.replace('ppt/ppt/','ppt/') for p in parts]
    check('Ordre et nombre : 22 principales et 62 annexes',len(parts)==len(spec['slides'])==84 and sum(s['main'] for s in spec['slides'])==22)
    size=presentation.find('p:sldSz',NS)
    check('Format 16:9, 960 par 540 points',int(size.attrib['cx'])==960*12700 and int(size.attrib['cy'])==540*12700)
    texts=[];note_texts=[];tables_by_slide={};charts_by_slide={};font_names=set();bad_sizes=[]
    for i,(part,s) in enumerate(zip(parts,spec['slides']),1):
        tree=ET.fromstring(z.read(part));st=all_text(tree);texts.append(st)
        check(f'{i:02} : titre et contenu présents',s['title'].replace('\n','\n') in st or all(t in st for t in s['title'].split('\n')))
        check(f'{i:02} : statut principale / annexe correct',(tree.attrib.get('show','1')!='0')==s['main'])
        check(f'{i:02} : tableau éditable requis présent',len(tree.findall('.//a:tbl',NS))==sum(e['kind']=='table' for e in s['elements']))
        tables_by_slide[i]=len(tree.findall('.//a:tbl',NS));charts_by_slide[i]=len(tree.findall('.//c:chart',NS))
        check(f'{i:02} : graphique natif requis présent',charts_by_slide[i]==sum(e['kind']=='chart' for e in s['elements']))
        chart_specs=[e for e in s['elements'] if e['kind']=='chart']
        if chart_specs:
            slide_rels=refs(z,part)
            for node,e in zip(tree.findall('.//c:chart',NS),chart_specs):
                chart_part=slide_rels[node.attrib['{'+NS['r']+'}id']]
                chart_tree=ET.fromstring(z.read(chart_part))
                ext=chart_tree.find('c:externalData',NS)
                workbook_part=refs(z,chart_part)[ext.attrib['{'+NS['r']+'}id']]
                _,cells=cell_values(z.read(workbook_part))
                series_nodes=chart_tree.findall('.//c:ser',NS)
                faithful=len(series_nodes)==len(e['series'])
                for k,(node,series) in enumerate(zip(series_nodes,e['series']),2):
                    yt='yVal' if e['chart_type']=='scatter' else 'val'
                    ref=node.find(f'c:{yt}/c:numRef',NS)
                    values=[] if ref is None else [float(v.text) for v in ref.findall('c:numCache/c:pt/c:v',NS)]
                    faithful=faithful and len(values)==len(series['values']) and all(
                        math.isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-12)
                        and math.isclose(cells[f'{chr(64+k)}{j}'],expected,rel_tol=1e-12,abs_tol=1e-12)
                        for j,(actual,expected) in enumerate(zip(values,series['values']),2))
                    xt='xVal' if e['chart_type']=='scatter' else 'cat'
                    cache=node.find(f'c:{xt}/c:numRef/c:numCache',NS) if e['numeric_x'] else node.find(f'c:{xt}/c:strRef/c:strCache',NS)
                    xs=[] if cache is None else [v.text for v in cache.findall('c:pt/c:v',NS)]
                    expected_x=e['numeric_x'] or e['categories']
                    faithful=faithful and len(xs)==len(expected_x) and all(
                        math.isclose(float(actual),expected,rel_tol=1e-12,abs_tol=1e-12) if e['numeric_x'] else actual==expected
                        for actual,expected in zip(xs,expected_x))
                check(f'{i:02} : valeurs tracées, catégories et cellules sources concordantes',faithful)
        # Le contenu est natif : aucune image plein écran remplaçant l'analyse.
        check(f'{i:02} : diapositive non aplatie',len(tree.findall('.//p:sp',NS))+len(tree.findall('.//p:graphicFrame',NS))>=2)
        note_part=f'ppt/notesSlides/notesSlide{i}.xml'
        nt=ET.fromstring(z.read(note_part))
        body=next(n for n in nt.findall('.//p:sp',NS) if n.find('p:nvSpPr/p:nvPr/p:ph',NS) is not None
                  and n.find('p:nvSpPr/p:nvPr/p:ph',NS).attrib.get('type')=='body')
        notes=all_text(body);note_texts.append(notes)
        check(f'{i:02} : notes substantielles et sources conservées',len(notes)>300 and 'Notes' in notes and 'Sources' in notes
              and all(src in notes for src in s['sources']))
        paras=body.findall('p:txBody/a:p',NS)
        headings=[];bullets=0
        for p in paras:
            pt=''.join(n.text or '' for n in p.findall('.//a:t',NS))
            if pt in ['Notes','Sources']:
                headings.append((pt,any(x.attrib.get('b')=='1' for x in p.findall('.//a:rPr',NS))))
            if p.find('a:pPr/a:buChar',NS) is not None:bullets+=1
        check(f'{i:02} : titres de notes gras et puces natives',len(headings)==2 and all(x[1] for x in headings) and bullets>=2)
        if s['main']:
            check(f'{i:02} : intervenant et durée dans les notes',s['speaker'] in notes and f"{s['duration_seconds']} secondes" in notes)
        for rpr in tree.findall('.//a:rPr',NS):
            if rpr.get('sz') and int(rpr.get('sz'))%50:bad_sizes.append((i,rpr.get('sz')))
        for latin in tree.findall('.//a:latin',NS):
            font_names.add(latin.attrib.get('typeface'))
    full='\n'.join(texts+note_texts)
    check('Aucun texte de substitution non résolu',not re.search(r'\bTODO\b|\bTBD\b|Lorem ipsum|\[X\]|Click to add|Cliquez pour ajouter',full,re.I))
    check('Tailles de texte en points entiers ou demi-points',not bad_sizes,repr(bad_sizes[:8]))
    check('Famille éditable cohérente Arial',font_names<= {'Arial','+mj-lt','+mn-lt'} and 'Arial' in font_names,repr(font_names))
    check('Douze fiches de risque accessibles dans les annexes',all(any(f'{rid} :' in t for t in texts[22:]) for rid in spec['risk_annex_map']))
    check('P01–P15 et I01–I05 couverts dans les annexes',all(x in '\n'.join(texts[22:]) for x in [*[f'P{i:02}' for i in range(1,16)],*[f'I{i:02}' for i in range(1,6)]]))
    check('Chaque obligation J01–J12 possède sa source précise dans les notes',
          all(any(j['official_url'] in n and j['exact_provision'] in n for n in note_texts)
              for j in freeze['legal_register']['retained_obligations']))
    check('Les champs conditionnels 05-20/DNSSI/cloud restent visibles',all(any(x in t for t in texts[22:]) for x in ['JC01','JC02','JC03','JC04'])
          and 'conditionnel' in '\n'.join(texts[22:]).lower())
    check('Décisions non autorisées et cibles conditionnelles visibles',
          'aucune acceptation signée' in texts[18].lower() and 'conditionnelle' in texts[17].lower()
          and 'DP2' in texts[21])
    check('Budget, marge et non-financement M10 visibles',all(x in '\n'.join(texts) for x in ['2 120','2 200','80','2 270','150']))
    for rid in ['R02','R05']:
        f=freeze['financial_results']['risks'][rid]
        check(rid+' : statistiques principales conformes aux résultats sauvegardés',
              all(f"{f['simulated'][k]:,.1f}".replace(',',' ').replace('.',',') in texts[11] for k in ['mean','median','p90','p95']))
    chart_parts=[p for p in z.namelist() if re.fullmatch(r'ppt/charts/chart\d+\.xml',p)]
    check('Quatre graphiques natifs livrés',len(chart_parts)==4 and sum(charts_by_slide.values())==4)
    embedded=[p for p in z.namelist() if p.startswith('ppt/embeddings/') and p.endswith('.xlsx')]
    check('Chaque graphique dispose d’un classeur incorporé',len(embedded)==len(chart_parts))
    from io import BytesIO
    for p in embedded:
        with ZipFile(BytesIO(z.read(p))) as wb:
            xml='\n'.join(wb.read(n).decode('utf-8') for n in wb.namelist() if n.endswith('.xml'))
            check('Données et source incorporées : '+p,'Source' in xml and 'Arial' in xml)
    # Chaque valeur chiffrée des tableaux correspond à la spécification figée.
    for i,s in enumerate(spec['slides'],1):
        for e in s['elements']:
            if e['kind']=='table':
                check(f'{i:02} : cellules du tableau fidèles au contenu figé',all(str(c) in texts[i-1] for row in e['rows'] for c in row))

check('Vingt minutes exactes, couverture comprise',sum(s['duration_seconds'] for s in spec['slides'][:22])==1200)
check('Quatre personnes, cinq minutes chacune',all(sum(s['duration_seconds'] for s in spec['slides'] if s['speaker']==f'Consultant {i}')==300 for i in range(1,5)))
oral=(ROOT/'deliverables/Preparation_orale_Kawkab.md').read_text(encoding='utf-8')
check('Dix questions et préparation croisée du groupe',len(re.findall(r'^### \d\d\.',oral,re.M))==10 and 'répétition croisée' in oral)
geometry=read('slides/build/geometry_audit.json')
overflow=[x for x in geometry if x['overflow']]
check('Aucun débordement détecté par PowerPoint',not overflow,repr([(x['slide'],x['name']) for x in overflow]))
check('Scores et résultats gelés égaux aux registres courants',freeze['risk_register']==read('data/risk_register.json')
      and freeze['financial_results']==read('results/finance/model_results.json') and freeze['budget']==read('data/treatment_budget.json'))
manifest=read('slides/build/input_manifest.json')
changed=[]
for f in manifest['files']:
    if f['path'] in {'data/requirements_matrix.json','analysis/matrice_exigences_validation.md','analysis/journal_decisions.md'}:
        # Le suivi final peut changer uniquement si son original est conservé.
        archived=ROOT/'results/historique/avant_sprint7'/Path(f['path']).name
        if archived.exists() and sha256(archived.read_bytes()).hexdigest()==f['sha256']:
            continue
    if sha256((ROOT/f['path']).read_bytes()).hexdigest()!=f['sha256']:
        changed.append(f['path'])
check('Sources, analyses, modèles et résultats préservés hors suivi déclaré',not changed,repr(changed))
review_path=ROOT/'results/sprint7_visual_review.json'
if review_path.exists():
    review=read('results/sprint7_visual_review.json')
    check('Chaque rendu final a été affiché et inspecté',review.get('pptx_sha256')==sha256(PPT.read_bytes()).hexdigest()
          and {x['slide'] for x in review['slides'] if x['inspected']}==set(range(1,85))
          and all(sha256((ROOT/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in review['slides']))
else:
    check('Chaque rendu final a été affiché et inspecté',False,'Inspection visuelle à terminer avant livraison.')
edit=ROOT/'slides/build/editability_check.json'
check('Édition sur copie de test, sauvegarde et réouverture vérifiées',edit.exists() and all(read('slides/build/editability_check.json').get(k) is True
    for k in ['table_first_cell','table_last_cell','chart_value','embedded_source'])
    and read('slides/build/editability_check.json').get('source_sha256')==sha256(PPT.read_bytes()).hexdigest())
passed=sum(c['passed'] for c in checks)
report={'date':'2026-12-19','sprint':7,'checks_passed':passed,'checks_total':len(checks),
    'status':'PASS' if passed==len(checks) else 'FAIL','pptx':str(PPT),
    'pptx_sha256':sha256(PPT.read_bytes()).hexdigest(),'main_slides':22,'appendix_slides':62,
    'planned_presentation_seconds':1200,'checks':checks,
    'limits':['Contrôles de restitution, pas tests de contrôles de sécurité ni acceptations réelles.',
              'Reproduction financière antérieure préservée, pas nouveau calibrage empirique.',
              'Édition/rendu PowerPoint vérifiés via API, compatibilité Google Slides non testée.']}
savepath=ROOT/'results/validation_sprint7.json'
savepath.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
md=['# Validation finale Sprint 7','',f'**{passed}/{len(checks)} contrôles réussis, {report["status"]}.**','',
    'Le fichier livré contient 22 diapositives principales et 62 annexes. Les contrôles ne constituent pas une preuve opérationnelle des contrôles de sécurité.','',
    '| Contrôle | Résultat | Détail |','|---|---|---|']
md+=['| '+c['check']+' | '+('OK' if c['passed'] else 'ÉCHEC')+' | '+c['detail'].replace('|','/')+' |' for c in checks]
(ROOT/'results/validation_sprint7.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
for c in checks:
    if not c['passed']:print('ÉCHEC :',c['check'],c['detail'])
print(f'{passed}/{len(checks)} contrôles de restitution.')
raise SystemExit(0 if passed==len(checks) else 1)
