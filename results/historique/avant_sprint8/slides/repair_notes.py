"""Répare les notes omises de l'annexe de traçabilité dans le candidat existant."""
from pathlib import Path
from zipfile import ZipFile
from html import escape
import json
import re
from refine_content import refine

root=Path(__file__).resolve().parents[1]
spec_path=root/'slides/deck_content.json'
spec=json.loads(spec_path.read_text(encoding='utf-8'))
refine(spec['slides'])
spec_path.write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
ppt=root/'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx'
temporary=root/'slides/build/notes_repaired.pptx'
part='ppt/notesSlides/notesSlide46.xml'
paras=''.join('<a:p><a:pPr><a:buChar char="•"/></a:pPr><a:r><a:rPr b="0"/><a:t>'+escape(c)+'</a:t></a:r></a:p>'
              for c in spec['slides'][45]['cues'])
with ZipFile(ppt) as source:
    xml=source.read(part).decode('utf-8')
    xml,count=re.subn(r'(<a:p>.*?<a:t>Notes</a:t>.*?</a:p>)',lambda m:m[1]+paras,xml,count=1,flags=re.S)
    assert count==1
    with ZipFile(temporary,'w') as output:
        for info in source.infolist():
            output.writestr(info,xml.encode('utf-8') if info.filename==part else source.read(info.filename))
temporary.replace(ppt)
print('Notes de traçabilité complétées, contenu visuel inchangé.')
