"""Extrait les PDF effectivement téléchargés et rend l'instruction scannée pour lecture."""
from pathlib import Path
import sys
import json
from hashlib import sha256

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.tools/python'))
import pymupdf

OUT=ROOT/'results/sprint8/legal'
OUT.mkdir(parents=True,exist_ok=True)
records=[]
for p in sorted((ROOT/'sources/sprint8').glob('*.pdf')):
    document=pymupdf.open(p)
    text='\n'.join(f'\n--- PAGE PDF {i+1} ---\n'+page.get_text() for i,page in enumerate(document))
    target=OUT/(p.stem+'.txt')
    target.write_text(text,encoding='utf-8')
    row={'source':p.relative_to(ROOT).as_posix(),'sha256':sha256(p.read_bytes()).hexdigest(),
         'pages':len(document),'text_file':target.relative_to(ROOT).as_posix(),'text_characters':len(text)}
    if p.stem=='SJ04_www':
        row['renders']=[]
        for i,page in enumerate(document):
            image=OUT/f'ACAPS_{i+1}.png'
            page.get_pixmap(matrix=pymupdf.Matrix(1.8,1.8)).save(image)
            row['renders'].append(image.relative_to(ROOT).as_posix())
    records.append(row)
    print(p.stem,len(document),'pages,',len(text),'caractères extraits')
(OUT/'reading_inputs.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
