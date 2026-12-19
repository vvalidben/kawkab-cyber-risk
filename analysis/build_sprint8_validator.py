"""Dérive un validateur courant distinct, conserve les rapports historiques."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/'analysis/validate_sprint7.py').read_text(encoding='utf-8')
replacements={
"PPT=ROOT/'deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx'":"PPT=ROOT/'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx'",
"deliverables/Preparation_orale_Kawkab.md":"deliverables/soumission_finale/Preparation_orale_et_QA.md",
"))==10 and 'répétition croisée'":"))==24 and 'répétition croisée'",
"Dix questions et préparation croisée du groupe":"Vingt-quatre questions préparées, sélection pour dix minutes et répétition croisée",
"slides/build/geometry_audit.json":"results/sprint8/geometry_audit.json",
"results/sprint7_visual_review.json":"results/sprint8/visual_review.json",
"slides/build/editability_check.json":"results/sprint8/editability_check.json",
"'sprint':7":"'sprint':8",
"results/validation_sprint7":"results/validation_sprint8",
"Validation finale Sprint 7":"Validation de restitution Sprint 8",
"Reproduction financière antérieure préservée, pas nouveau calibrage empirique.":"Reproduction complète exécutée au Sprint 8 ; paramètres non validés empiriquement.",
}
for old,new in replacements.items():
    if old not in src:raise ValueError('Texte attendu absent : '+old)
    src=src.replace(old,new)
start=src.index("manifest=read(")
end=src.index('review_path=',start)
block='''baseline=read('results/sprint8/baseline_manifest.json')
allowed={'README.md','PROJECT_STATE.md','data/risk_register.json','data/risk_assumptions.json','data/legal_register.json',
         'data/requirements_matrix.json','analysis/matrice_exigences_validation.md','analysis/journal_decisions.md',
         'analysis/registre_hypotheses.md','slides/build_content.py','slides/build_powerpoint.ps1','slides/check_editability.ps1',
         'slides/deck_content.json','slides/frozen_results.json','analysis/registre_juridique.md'}
changed=[]
entries=baseline['files']
for f in entries:
    if sha256((ROOT/f['path']).read_bytes()).hexdigest()!=f['sha256']:
        changed.append(f['path'])
check('Modifications du socle uniquement déclarées et originals archivés',set(changed)<=allowed,repr(changed))
check('Archive avant Sprint 8 intacte',all(sha256((ROOT/f['snapshot']).read_bytes()).hexdigest()==f['sha256'] for f in entries))
for p in ['data/scoring_framework.json','data/treatment_budget.json','data/financial_model_inputs.json','models/financial_models.py']:
    check('Socle numérique inchangé : '+p,sha256((ROOT/p).read_bytes()).hexdigest()==sha256((ROOT/'results/historique/avant_sprint8'/p).read_bytes()).hexdigest())
check('Résultats financiers identiques au gel avant Sprint 8',read('results/finance/model_results.json')==read('results/historique/avant_sprint8/slides/frozen_results.json')['financial_results'])
audit=read('results/sprint8/numerical_traceability_audit.json')
check('Audit indépendant numérique et chaîne complète',audit['checks_passed']==audit['checks_total']==263)
repro=read('results/sprint8/reproduction_check.json')
check('Huit sorties réellement reproduites identiques',repro['success'] and len(repro['files'])==8 and all(x['byte_identical'] for x in repro['files']))
req=read('data/requirements_matrix.json')
check('Checklist complète : 83 exigences et Sprint 8 explicite',len(req)==83 and len({r['id'] for r in req})==83 and {f'EX{i}' for i in range(76,84)}<={r['id'] for r in req})
before=read('results/historique/avant_sprint8/data/risk_register.json')['risks']
check('Toutes les cotations et cibles numériques préservées',all(r['assessment']==b['assessment'] and r['target_residual']==b['target_residual'] for r,b in zip(read('data/risk_register.json')['risks'],before)))
lr=read('results/sprint8/legal_verification.json')
check('Revue juridique ciblée réalisée et réserves conservées',lr['global_status']=='VERIFICATION_CIBLEE_REALISEE_AVEC_RESERVES' and len(lr['sources'])==12 and not lr['compliance_certified'] and not lr['kawkab_IIV_status_verified'] and not lr['exhaustive_2026_consolidation_certified'])
check('Anciennes hypothèses R01/R05/R07 remplacées dans notes actives',all('Hypothèses : '+' ; '.join(next(r for r in freeze['risk_register']['risks'] if r['id']==rid)['assumptions']) in note_texts[n-1] for rid,n in [('R01',27),('R05',31),('R07',33)]))
check('Unité visible de sensibilité','kMAD/an' in texts[64])
check('Pas de réduction déjà réalisée suggérée par la synthèse','vise' in texts[1] and 'réduit certains' not in texts[1])
check('Légende de matrice complète',all(v in texts[12] for v in ['Faible','Modéré','Élevé','Critique']))
check('Fréquences arrondies à zéro explicitement expliquées',all('fréquence positive' in texts[n-1] and '16/200 000' in note_texts[n-1] for n in [63,64]))
'''
src=src[:start]+block+src[end:]
(ROOT/'analysis/validate_sprint8.py').write_text(src,encoding='utf-8')
print('Validateur Sprint 8 distinct créé, aucun rapport antérieur réécrit.')
