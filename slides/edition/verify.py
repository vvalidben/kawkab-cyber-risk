from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import re,sys,json,hashlib,math,xml.etree.ElementTree as ET
P=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(P/'slides'))
from link_chart_workbooks import cell_values,refs,NS
B=P/'slides/build/edition'
src=B/'Kawkab_Assurances_Illustre.pptx'
z=ZipFile(src)
original=ZipFile(P/'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx')
sha=hashlib.sha256(src.read_bytes()).hexdigest()
def doc(f):return json.loads((B/f).read_text(encoding='utf-8-sig'))
render=doc('render_record_1_84.json')
test=doc('test_chart.json')
assert sha==render['source_sha256']==test['source_sha256']
assert all(test[k] for k in ('table_first_cell','table_last_cell','chart_value','embedded_source'))
assert len(render['renders'])==84 and not any(r['overflow'] for r in doc('geometry_1_84.json'))
timings=[0]*4;charts=[];ns='{http://schemas.openxmlformats.org/drawingml/2006/main}'
for i in range(1,85):
 sp='ppt/slides/slide%d.xml'%i
 xml=ET.fromstring(z.read(sp))
 assert (xml.get('show')=='0')==(i>22)
 notes=z.read('ppt/notesSlides/notesSlide%d.xml'%i).decode()
 assert 'Sources' in notes and len(notes)>900
 if i<=22:
  who,secs=re.search(r'Consultant (\d), temps cible (\d+) secondes',notes).groups()
  timings[int(who)-1]+=int(secs)
 else:
  assert [e.text for e in xml.iter(ns+'t')]==[e.text for e in ET.fromstring(original.read(sp)).iter(ns+'t')]
 for node in xml.findall('.//c:chart',NS):
  part=refs(z,sp)[node.get('{'+NS['r']+'}id')]
  chart=ET.fromstring(z.read(part))
  xfile=refs(z,part)[chart.find('c:externalData',NS).get('{'+NS['r']+'}id')]
  sheet,cells=cell_values(z.read(xfile));assert 'Source' in cells.values()
  for j,ser in enumerate(chart.findall('.//c:ser',NS)):
   for tag in ['cat','val','xVal','yVal','tx']:
    col='A' if tag in ['cat','xVal'] else chr(66+j)
    for pt in ser.findall('c:'+tag+'//c:pt',NS):
     actual=cells[col+str(int(pt.get('idx'))+(1 if tag=='tx' else 2))]
     ref=pt.find('c:v',NS).text
     assert str(actual)==ref or math.isclose(float(actual),float(ref),rel_tol=1e-12,abs_tol=1e-12),(part,actual,ref)
  charts.append(i)
assert timings==[300]*4 and charts==[2,7,11,12,15,18,63,64],(timings,charts)
for srcname,media in [('emsi logo.png','emsi.png'),('Honoris logo.png','honoris.png')]:assert z.read('ppt/media/'+media)==(P/'slides/edition'/srcname).read_bytes()
assert z.read('ppt/slides/slide1.xml').count(b'<p:pic>')==3
out=P/'deliverables/Kawkab_Assurances_Illustre.pptx'
with ZipFile(out,'w',ZIP_DEFLATED) as w:
 for k in z.namelist():w.writestr(k,(B/'cover.jpg').read_bytes() if k=='docProps/thumbnail.jpeg' else z.read(k))
with ZipFile(out) as w:
 assert w.testzip() is None
 assert [k for k in w.namelist() if w.read(k)!=z.read(k)]==['docProps/thumbnail.jpeg']
report=dict(pptx=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),rendered_sha256=sha,only_change_after_render='docProps/thumbnail.jpeg',powerpoint_renders=84,main=22,hidden=62,native_charts_verified=charts,seconds=timings,geometry_overflow=0,original_logo_files_verified=True,appendix_text_preserved=True,editability_test=test)
(B/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(report)

