"""Extraction sans dépendance : ordre réel, textes, tableaux, notes et objets OOXML."""
import hashlib
import json
import posixpath
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'sources/Kawkab_Assurances_Enonce_EMSI.pptx'
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

def paragraphs(element):
    return [] if element is None else [
        ''.join(t.text or '' for t in p.findall('.//a:t', NS))
        for p in element.findall('.//a:p', NS)]

def relationships(z, part):
    folder, name = posixpath.split(part)
    rel = posixpath.join(folder, '_rels', name + '.rels')
    if rel not in z.namelist():
        return {}
    return {r.attrib['Id']: dict(r.attrib, resolved=posixpath.normpath(
        posixpath.join(folder, r.attrib['Target'])))
        for r in ET.fromstring(z.read(rel))}

with ZipFile(SOURCE) as z:
    pres = ET.fromstring(z.read('ppt/presentation.xml'))
    rels = relationships(z, 'ppt/presentation.xml')
    slides = []
    for number, slide_id in enumerate(pres.findall('p:sldIdLst/p:sldId', NS), 1):
        part = rels[slide_id.attrib['{' + NS['r'] + '}id']]['resolved']
        xml = ET.fromstring(z.read(part))
        slide_rels = relationships(z, part)
        tables = [[[paragraphs(cell) for cell in row.findall('a:tc', NS)]
                   for row in table.findall('a:tr', NS)]
                  for table in xml.findall('.//a:tbl', NS)]
        notes = []
        for rel in slide_rels.values():
            if rel['Type'].endswith('/notesSlide'):
                note_xml = ET.fromstring(z.read(rel['resolved']))
                for shape in note_xml.findall('.//p:sp', NS):
                    ph = shape.find('.//p:ph', NS)
                    if ph is None or ph.attrib.get('type') not in ('sldImg', 'sldNum', 'dt', 'hdr', 'ftr'):
                        notes.extend(t for t in paragraphs(shape) if t.strip())
        diagrams = [r for r in slide_rels.values() if any(
            word in r['Type'] for word in ('/diagram', '/chart', '/image', '/oleObject'))]
        linked_text = {}
        for rel in diagrams:
            target = rel['resolved']
            if target.endswith('.xml') and target in z.namelist():
                linked_text[target] = paragraphs(ET.fromstring(z.read(target)))
        slides.append({'number': number, 'part': part,
                       'paragraphs': paragraphs(xml), 'tables': tables,
                       'notes': notes, 'visual_relationships': diagrams,
                       'linked_object_text': linked_text,
                       'shape_counts': {name: len(xml.findall('.//p:' + name, NS))
                                        for name in ('sp', 'pic', 'cxnSp', 'graphicFrame', 'grpSp')}})
    embedded = [n for n in z.namelist() if n.startswith(('ppt/media/', 'ppt/embeddings/', 'ppt/diagrams/', 'ppt/charts/'))]
manifest = {'source': SOURCE.name, 'sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            'slide_count': len(slides), 'embedded_parts': embedded, 'slides': slides}
(ROOT / 'data/source_extraction.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
lines = ['# Énoncé original — extraction structurée', '',
         'Texte extrait du fichier OOXML ; ce document ne remplace pas la lecture visuelle.',
         f"SHA-256 : `{manifest['sha256']}`", '']
for slide in slides:
    lines += [f"## Diapositive {slide['number']}", ''] + [p for p in slide['paragraphs'] if p.strip()] + ['']
    for i, table in enumerate(slide['tables'], 1):
        lines += [f'### Tableau {i}', '']
        lines += [' | '.join(' / '.join(cell) for cell in row) for row in table]
    lines += ['', 'Notes substantielles :', *slide['notes']] if slide['notes'] else ['', 'Aucune note substantielle détectée.']
    lines += ['', 'Objets : ' + json.dumps(slide['shape_counts']), '']
(ROOT / 'sources/enonce_extrait.md').write_text('\n'.join(lines), encoding='utf-8')
print(json.dumps({k: manifest[k] for k in ('source','sha256','slide_count','embedded_parts')}, ensure_ascii=False))
