"""Lecture locale des textes officiels ; rendu de l’instruction numérisée."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.tools/python'))
import pymupdf
folder=ROOT/'sources/juridique'
for source in folder.glob('*.pdf'):
    with pymupdf.open(source) as doc:
        text=''.join(f'\n--- PAGE {i+1} ---\n'+page.get_text() for i,page in enumerate(doc))
        source.with_suffix('.txt').write_text(text,encoding='utf-8')
        if source.name=='acaps_instruction_cyber_2023.pdf':
            output=folder/'lecture_instruction';output.mkdir(exist_ok=True)
            for i,page in enumerate(doc):
                page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5)).save(output/f'page_{i+1}.png')
            print(f'Instruction ACAPS : {len(doc)} pages rendues.')
