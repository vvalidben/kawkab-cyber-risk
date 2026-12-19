"""Conserve l'état Sprint 7 avant l'audit final, sans réinitialiser les données."""
from pathlib import Path
from hashlib import sha256
import json
import shutil

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/sprint8'
HISTORY=ROOT/'results/historique/avant_sprint8'
OUT.mkdir(parents=True,exist_ok=True)
HISTORY.mkdir(parents=True,exist_ok=True)
manifest=OUT/'baseline_manifest.json'
if not manifest.exists():
    selected=[ROOT/'README.md',ROOT/'PROJECT_STATE.md']
    for folder in ['data','analysis','models']:
        selected += [p for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in {'.json','.md','.py','.txt'}
                     and '__pycache__' not in p.parts and 'sprint8' not in p.name]
    selected += [p for p in (ROOT/'slides').glob('*') if p.is_file()]
    selected += [p for p in (ROOT/'deliverables').glob('*') if p.is_file()]
    selected += [ROOT/p for p in ['results/validation_sprint7.json','results/validation_sprint7.md',
                                  'results/sprint7_visual_review.json','slides/build/input_manifest.json']]
    records=[]
    for source in sorted(set(selected)):
        rel=source.relative_to(ROOT)
        target=HISTORY/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,target)
        records.append({'path':rel.as_posix(),'sha256':sha256(source.read_bytes()).hexdigest(),
                        'snapshot':target.relative_to(ROOT).as_posix()})
    manifest.write_text(json.dumps({'date':'2026-12-19','files':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'État Sprint 7 archivé : {len(records)} fichiers.')
else:
    print('Instantané Sprint 7 existant conservé.')
