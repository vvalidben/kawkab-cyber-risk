"""Contrôle lecture seule du paquet actuel et de ses justificatifs."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json
ROOT=Path(__file__).resolve().parents[1]
archive=ROOT/'deliverables/Kawkab_Dossier_Complet_Sprint8.zip'
manifest=json.loads((ROOT/'results/sprint8/submission_manifest.json').read_text(encoding='utf-8'))
report=json.loads((ROOT/'results/sprint8/package_check.json').read_text(encoding='utf-8'))
assert sha256(archive.read_bytes()).hexdigest()==report['sha256']
names={r['path'] for r in manifest['files']}
needed=['models/financial_models.py','data/financial_model_inputs.json','results/finance/model_results.json','results/risk_matrices.json',
        'results/sprint8/reproduction_check.json','results/sprint8/traceability_chain.json','results/sprint8/legal_verification.json',
        'slides/build_powerpoint.ps1','slides/deck_content.json','README.md','PROJECT_STATE.md',
        'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx','deliverables/soumission_finale/Preparation_orale_et_QA.md',
        'deliverables/soumission_finale/Audit_et_validation_Sprint8.md','deliverables/soumission_finale/Checklist_validation.md']
assert set(needed)<=names
with ZipFile(archive) as z:
    assert z.testzip() is None
    for row in manifest['files']:
        actual=sha256(z.read('kawkab-cyber-risk/'+row['path'])).hexdigest()
        assert actual==row['sha256']==sha256((ROOT/row['path']).read_bytes()).hexdigest(),row['path']
    deck=z.read('kawkab-cyber-risk/deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx')
    val=json.loads(z.read('kawkab-cyber-risk/results/validation_sprint8.json'))
    assert sha256(deck).hexdigest()==val['pptx_sha256']
    assert val['status']=='PASS'
assert len(list((ROOT/'deliverables/soumission_finale').glob('*')))==5
assert all(p.suffix.lower() in {'.pptx','.md'} for p in (ROOT/'deliverables/soumission_finale').iterdir())
print(f"Paquet intègre : {len(names)} fichiers vérifiés dans ZIP et projet ; livrables requis présents ; aucun temporaire dans soumission_finale/.")
