"""Inventorie les formes et prépare une lecture spatiale sans modifier le PPTX."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
raw = json.loads((ROOT/'data/source_extraction.json').read_text(encoding='utf-8'))

def color(el, path, default):
    node = el.find(path + '/a:srgbClr', NS)
    return node.attrib['val'] if node is not None else default

with ZipFile(ROOT/'sources/Kawkab_Assurances_Enonce_EMSI.pptx') as z:
    size = ET.fromstring(z.read('ppt/presentation.xml')).find('p:sldSz',NS)
    width, height = int(size.attrib['cx']), int(size.attrib['cy'])
    slides = []
    for source in raw['slides']:
        xml = ET.fromstring(z.read(source['part']))
        shapes = []
        for shape in xml.findall('p:cSld/p:spTree/p:sp', NS):
            tr = shape.find('p:spPr/a:xfrm',NS)
            if tr is None:
                continue
            off, ext = tr.find('a:off',NS), tr.find('a:ext',NS)
            texts = [''.join(n.text or '' for n in p.findall('.//a:t',NS))
                     for p in shape.findall('p:txBody/a:p',NS)]
            style = shape.find('.//a:rPr',NS)
            pp = shape.find('p:txBody/a:p/a:pPr',NS)
            bp = shape.find('p:txBody/a:bodyPr',NS)
            geom = shape.find('p:spPr/a:prstGeom',NS)
            line = shape.find('p:spPr/a:ln',NS)
            nv = shape.find('p:nvSpPr/p:cNvPr',NS)
            shapes.append({
                'id': nv.attrib['id'], 'name': nv.attrib.get('name',''),
                'x':int(off.attrib['x']), 'y':int(off.attrib['y']),
                'w':int(ext.attrib['cx']), 'h':int(ext.attrib['cy']),
                'rotation_degrees':int(tr.attrib.get('rot',0))/60000,
                'flipH':tr.attrib.get('flipH')=='1', 'flipV':tr.attrib.get('flipV')=='1',
                'geometry':geom.attrib['prst'] if geom is not None else 'rect',
                'fill':color(shape,'p:spPr/a:solidFill',None),
                'line_color':color(shape,'p:spPr/a:ln/a:solidFill',None),
                'line_width_emu':int(line.attrib.get('w',12700)) if line is not None else 0,
                'head_arrow':line.find('a:headEnd',NS).attrib.get('type') if line is not None and line.find('a:headEnd',NS) is not None else None,
                'tail_arrow':line.find('a:tailEnd',NS).attrib.get('type') if line is not None and line.find('a:tailEnd',NS) is not None else None,
                'text':'\n'.join(t for t in texts if t),
                'font_size_pt':int(style.attrib.get('sz',1400))/100 if style is not None else 14,
                'font_family':style.find('a:latin',NS).attrib['typeface'] if style is not None and style.find('a:latin',NS) is not None else 'Aptos',
                'bold': style is not None and style.attrib.get('b')=='1',
                'text_color':color(style,'a:solidFill','303B35') if style is not None else '303B35',
                'align': pp.attrib.get('algn','l') if pp is not None else 'l',
                'anchor':bp.attrib.get('anchor','t') if bp is not None else 't'})
        # XML body order preserves the adjacent heading/body groups; move recurring
        # header/footer furniture out of the middle of the reading sequence.
        text_shapes = [s for s in shapes if s['text']]
        footer = [s for s in text_shapes if s['y'] > .93*height or s['text']=='EMSI']
        header = [s for s in text_shapes if s['y'] < .23*height and s not in footer]
        body = [s for s in text_shapes if s not in header and s not in footer]
        # A native table is a graphicFrame, not p:sp. Insert before lower text.
        reading = [s['text'] for s in sorted(header,key=lambda s:(s['y'],s['x']))]
        native_tables = list(source['tables'])
        frames=xml.findall('p:cSld/p:spTree/p:graphicFrame',NS)
        table_y=int(frames[0].find('p:xfrm/a:off',NS).attrib['y']) if frames else height
        for shape in body:
            if native_tables and shape['y']>=table_y:
                for table in native_tables:
                    reading += [' | '.join(' / '.join(cell) for cell in row) for row in table]
                native_tables=[]
            reading.append(shape['text'])
        for table in native_tables:
            reading += [' | '.join(' / '.join(cell) for cell in row) for row in table]
        reading += [s['text'] for s in footer]
        slides.append({'number':source['number'], 'part':source['part'],
                       'background':color(xml,'p:cSld/p:bg/p:bgPr/a:solidFill','FFFFFF'),
                       'shapes':shapes,'reading_order':reading,
                       'native_table_count':len(source['tables']), 'notes':source['notes']})
    note_parts = [p for p in z.namelist() if p.startswith('ppt/notesSlides/notesSlide') and p.endswith('.xml')]

result = {'width_emu':width,'height_emu':height,'source_sha256':raw['sha256'],
          'reading_order_method':'En-tête spatial, corps en groupes adjacents OOXML, tableau natif, pied de page ; les schémas ont une lecture distincte documentée.',
          'render_limit':'Vue de lecture des formes OOXML, pas rendu PowerPoint ; police et retours à la ligne peuvent différer. Tableau natif conservé dans l’extraction, non dessiné.',
          'notes_parts':note_parts,'slides':slides}
(ROOT/'data/source_layout.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines = ['# Énoncé — ordre de lecture documentaire','',result['reading_order_method'],
         'Les pieds de page sont reportés en fin de slide. Pour les flèches et activités transversales, lire aussi `architecture_dependances.md`.','']
for slide in slides:
    lines += [f"## Diapositive source {slide['number']:02}",'']+slide['reading_order']+['',
              'Notes substantielles : '+ (' / '.join(slide['notes']) if slide['notes'] else 'aucune détectée.'),'']
(ROOT/'sources/enonce_ordre_lecture.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'{len(slides)} diapositives inventoriées ; {len(note_parts)} parties de notes.')
