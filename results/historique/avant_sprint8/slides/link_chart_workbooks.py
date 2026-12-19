"""Relie les caches natifs aux cellules réellement incorporées, sans modifier les données.

Office COM reçoit des tableaux de valeurs pour tracer correctement les séries.
Cette étape remplace les références littérales par des références au classeur
incorporé, en conservant les caches identiques. Aucune image ne remplace un graphique.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
from hashlib import sha256
from html import escape
import json
import math
import posixpath
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'c': 'http://schemas.openxmlformats.org/drawingml/2006/chart',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      's': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def resolve(part, target):
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))


def refs(archive, part):
    rel = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
    return {e.attrib['Id']: resolve(part, e.attrib['Target'])
            for e in ET.fromstring(archive.read(rel))}


def cell_values(workbook):
    with ZipFile(BytesIO(workbook)) as w:
        strings = []
        if 'xl/sharedStrings.xml' in w.namelist():
            strings = [''.join(e.itertext()) for e in ET.fromstring(w.read('xl/sharedStrings.xml'))]
        sheet = ET.fromstring(w.read('xl/workbook.xml')).find('s:sheets/s:sheet', NS).attrib['name']
        cells = {}
        for c in ET.fromstring(w.read('xl/worksheets/sheet1.xml')).findall('.//s:c', NS):
            v = c.find('s:v', NS)
            if v is not None:
                cells[c.attrib['r']] = strings[int(v.text)] if c.get('t') == 's' else float(v.text)
        return sheet, cells


def cache(tag, formula, values, numeric=True):
    ref = 'numRef' if numeric else 'strRef'
    ct = 'numCache' if numeric else 'strCache'
    fmt = '<c:formatCode>General</c:formatCode>' if numeric else ''
    pts = ''.join(f'<c:pt idx="{i}"><c:v>{escape(str(v))}</c:v></c:pt>' for i, v in enumerate(values))
    return (f'<c:{tag}><c:{ref}><c:f>{escape(formula)}</c:f><c:{ct}>{fmt}'
            f'<c:ptCount val="{len(values)}"/>{pts}</c:{ct}></c:{ref}></c:{tag}>')


def finalize(candidate=None, final=None):
    candidate = candidate or ROOT / 'slides/build/Kawkab_candidate.pptx'
    final = final or ROOT / 'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx'
    spec = json.loads((ROOT / 'slides/deck_content.json').read_text(encoding='utf-8'))
    changes, report = {}, []
    with ZipFile(candidate) as z:
        for i, slide in enumerate(spec['slides'], 1):
            charts = [e for e in slide['elements'] if e['kind'] == 'chart']
            if not charts:
                continue
            part = f'ppt/slides/slide{i}.xml'
            rels = refs(z, part)
            nodes = ET.fromstring(z.read(part)).findall('.//c:chart', NS)
            assert len(nodes) == len(charts)
            for node, chart in zip(nodes, charts):
                cp = rels[node.attrib['{' + NS['r'] + '}id']]
                xml = z.read(cp).decode('utf-8')
                ct = ET.fromstring(xml)
                external = ct.find('c:externalData', NS)
                wp = refs(z, cp)[external.attrib['{' + NS['r'] + '}id']]
                sheet, cells = cell_values(z.read(wp))
                xs = chart['numeric_x'] or chart['categories']
                n = len(xs)
                for j, x in enumerate(xs, 2):
                    actual = cells[f'A{j}']
                    assert actual == x or isinstance(actual, (int, float)) and str(x).replace('.', '', 1).isdigit() and math.isclose(actual, float(x), rel_tol=1e-12)
                assert any(v == 'Source' for v in cells.values())
                series_blocks = re.findall(r'<c:ser>.*?</c:ser>', xml, re.S)
                assert len(series_blocks) == len(chart['series'])
                for k, (block, series) in enumerate(zip(series_blocks, chart['series']), 2):
                    col = chr(64 + k)
                    for j, value in enumerate(series['values'], 2):
                        assert math.isclose(cells[f'{col}{j}'], value, rel_tol=1e-12, abs_tol=1e-12)
                    assert cells[col + '1'] == series['name']
                    new = re.sub(r'<c:tx>.*?</c:tx>', cache('tx', f"'{sheet}'!${col}$1", [series['name']], False), block, flags=re.S)
                    xtag, ytag = ('xVal', 'yVal') if chart['chart_type'] == 'scatter' else ('cat', 'val')
                    new = re.sub(fr'<c:{xtag}>.*?</c:{xtag}>', cache(xtag, f"'{sheet}'!$A$2:$A${n+1}", xs, bool(chart['numeric_x'])), new, flags=re.S)
                    new = re.sub(fr'<c:{ytag}>.*?</c:{ytag}>', cache(ytag, f"'{sheet}'!${col}$2:${col}${n+1}", series['values']), new, flags=re.S)
                    xml = xml.replace(block, new)
                # Les tailles automatiques Office sont ramenées au demi-point.
                xml = re.sub(r'\bsz="(\d+)"', lambda m: f'sz="{round(int(m[1])/50)*50}"', xml)
                ET.fromstring(xml)
                changes[cp] = xml.encode('utf-8')
                report.append({'slide': i, 'chart': cp, 'workbook': wp, 'points': n,
                               'values_verified': True, 'native_cell_references': True})
        assert len(report) == 4
        # Le pied de source hérite sinon d'une puce du type d'espace réservé.
        for i in range(1, 85):
            part = f'ppt/slides/slide{i}.xml'
            xml = z.read(part).decode('utf-8')
            for block in re.findall(r'<p:sp>.*?</p:sp>', xml, re.S):
                if 'name="Source"' not in block:
                    continue
                new = re.sub(r'<a:bu(?:Char|AutoNum|None)[^>]*/>', '', block)
                new = re.sub(r'<a:pPr([^>]*)/>', r'<a:pPr\1></a:pPr>', new)
                new = re.sub(r'(<a:pPr(?:\s[^>]*)?>)', r'\1<a:buNone/>', new)
                new = new.replace('<a:p>', '<a:p><a:pPr><a:buNone/></a:pPr>') if '<a:pPr' not in new else new
                xml = xml.replace(block, new)
            ET.fromstring(xml)
            changes[part] = xml.encode('utf-8')
        with ZipFile(final, 'w', ZIP_DEFLATED) as out:
            for info in z.infolist():
                payload=changes.get(info.filename, z.read(info.filename))
                if info.filename.endswith('.xml'):
                    payload=payload.replace(b'restrictre',b'restreindre')
                out.writestr(info, payload)
    result = {'candidate': str(candidate), 'final': str(final),
              'sha256': sha256(final.read_bytes()).hexdigest(), 'charts': report}
    (ROOT / 'slides/build/chart_link_validation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Quatre graphiques reliés aux classeurs incorporés, données et caches vérifiés.')


if __name__ == '__main__':
    finalize()
