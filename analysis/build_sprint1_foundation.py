"""Produit inventaires, tableaux et matrice de traçabilité documentaire."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def save(name,data):
    (ROOT/'data'/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

raw=read('source_extraction.json'); layout=read('source_layout.json')
audit=read('audit_evidence.json'); incidents=read('incidents.json')
finance=read('financial_inputs.json'); measures=read('candidate_measures.json')
tables=[]
for sn in (5,6,7):
    tables.append({'source_slide':sn,'source_representation':'Tableau de formes textuelles',
                   'headers':['ID','Source / date' if sn!=7 else 'Source','Constat' if sn!=7 else 'Observation'],
                   'rows':[[e['id'],e['source_date_verbatim'],e['finding_verbatim']] for e in audit if e['source_slide']==sn]})
tables.append({'source_slide':8,'source_representation':'Tableau de formes textuelles',
               'headers':['ID','Fait observé','Conséquence constatée'],
               'rows':[[e['id'],e['observation_verbatim'],e['consequence_verbatim']] for e in incidents]})
tables.append({'source_slide':9,'source_representation':'Tableau de formes textuelles',
               'headers':['Poste','Donnée indicative','Précaution'],
               'rows':[[e['item_verbatim'],e['value_verbatim'],e['caution_verbatim']] for e in finance['inputs']]})
tables.append({'source_slide':10,'source_representation':'Tableau de formes textuelles, deux couples mesure/coût par ligne',
               'headers':['Mesure candidate','kMAD','Mesure candidate','kMAD'],
               'rows':[[measures[i]['label_verbatim'],str(measures[i]['cost_year_one_kmad']),measures[i+1]['label_verbatim'],str(measures[i+1]['cost_year_one_kmad'])] for i in range(0,12,2)]})
native=raw['slides'][20]['tables'][0]
rubric=[[" / ".join(cell) for cell in row] for row in native]
tables.append({'source_slide':21,'source_representation':'Tableau natif DrawingML','headers':rubric[0],'rows':rubric[1:]})
save('source_tables.json',tables)
save('grading_rubric.json',{'source_slide':21,'criteria':[{'criterion':r[0],'points':int(r[1]),'expectation_verbatim':r[2]} for r in rubric[1:]],'recomputed_total':sum(int(r[1]) for r in rubric[1:])})

titles=[
 'Kawkab Assurances : évaluer et réduire l’exposition aux risques cyber',
 'Le comité des risques vous mandate','Un assureur multibranche en transformation',
 'Architecture fonctionnelle simplifiée','Éléments d’audit : postes, identité et cloud',
 'Éléments d’audit : canaux digitaux et tiers','Sauvegardes et reprise',
 'Incidents et signaux sur les 12 derniers mois','Chiffrer deux risques cyber majeurs',
 'Catalogue de mesures envisageables','Réglementation et référentiels à investiguer',
 'La démarche à suivre','Établir le contexte de l’étude','Identifier les risques cyber',
 'Analyser les risques','Évaluer et prioriser les risques','Traiter les risques et arbitrer',
 'Soumettre les risques à acceptation','Maintenir la maîtrise des risques',
 'Le travail à rendre','Critères d’évaluation']
contents=[
 'Cadre académique, quatre consultants, ISO/NIST, PRA/fraude/réglementation.',
 'Mandat, périmètre/exclusions, budget 2,2 MMAD et interdiction d’arrêt en ouverture.',
 '1,1 M assurés ; 300 000 utilisateurs ; 55 % primes auto ; 420 intermédiaires ; 900 salariés ; trois banques ; 1 200 déclarations/jour ; 70 % santé ; deux sites + cloud.',
 'Neuf blocs ; six flèches ; sept dépendances transversales ; architecture non technique.',
 'P01–P05 : EDR, IAM, droits, GED et correctifs.',
 'P06–P10 : API, signaux antifraude, centre d’appels, SOC et formalités.',
 'P11–P15 : réplication, sauvegardes, tests, tolérances métier et crise.',
 'I01–I05 : incidents avérés et signaux distingués ; pertes et populations.',
 'Cinq paramètres de coût indicatifs, unités et précautions ; fréquences à justifier.',
 'Douze mesures en deux colonnes ; coûts CAPEX + OPEX année 1 ; 2 200 kMAD disponibles.',
 'ISO, NIST, CNDP/DGSSI et ACAPS ; textes et champs à vérifier.',
 'Une démarche ; appréciation 2–4 ; deux décisions ; activités transversales.',
 'Contexte et critères, au moins quatre obligations ; réponse 03–05.',
 'Actifs/CID, dépendances, 10–12 scénarios, traçabilité ; réponse 06–08.',
 'Inhérent/actuel, V/I, A/B/C, deux SLE/ARO/ALE, Monte-Carlo ; réponse 09–12.',
 'Matrices, seuils, priorités, décision de qualité et itération ; réponse 13–14.',
 'Alternatives, coûts, 12 mois, PRA et cible ; réponse 15–18.',
 'Propriétaires, autorité, conditions et réexamen ; réponse 19.',
 'Communication, consultation, KRI et revue ; réponse 20–21.',
 '22 slides hors annexes ; 20 min + 10 min de questions ; quatre membres ; aucun Word.',
 'Huit critères ; points 2 + 3 + 4 + 3 + 4 + 1 + 1 + 2 = 20.']
artifacts=[
 'analysis/comprehension_projet.md','analysis/comprehension_projet.md',
 'analysis/comprehension_projet.md','analysis/architecture_dependances.md',
 'data/audit_evidence.json','data/audit_evidence.json','data/audit_evidence.json',
 'data/incidents.json','data/financial_inputs.json','data/candidate_measures.json',
 'data/references_extraites.json','analysis/architecture_dependances.md',
 'analysis/matrice_exigences_validation.md','analysis/matrice_exigences_validation.md',
 'analysis/matrice_exigences_validation.md','analysis/matrice_exigences_validation.md',
 'analysis/matrice_exigences_validation.md','analysis/matrice_exigences_validation.md',
 'analysis/matrice_exigences_validation.md','slides/structure_proposee_22_slides.md',
 'data/grading_rubric.json']
coverage=[]
for slide,title,content,artifact in zip(raw['slides'],titles,contents,artifacts,strict=True):
    coverage.append({'source_slide':slide['number'],'title':title,'content_accounted_for':content,
                     'extracted_to':artifact,'notes_substantive_count':len(slide['notes']),
                     'status':'Texte et sens du schéma inspectés' if slide['number'] in (4,12) else ('Texte et tableau de coûts inspectés' if slide['number']==10 else 'Texte et données inspectés'),
                     'visual_review_path':f"sources/lecture_formes/source_{slide['number']:02}.png" if slide['number'] in (4,12,10) else None})
save('source_slide_inventory.json',coverage)

refs=[
 {'id':'REF01','source_slide':11,'label':'ISO/IEC 27005:2022','description_verbatim':'Cadre de gestion des risques liés à la sécurité de l’information.','references_verbatim':['iso.org/fr/standard/80585.html']},
 {'id':'REF02','source_slide':11,'label':'NIST SP 800-30 Rev. 1','description_verbatim':'Guide d’appréciation des risques : sources de menace, événements, vulnérabilités, vraisemblance, impact et incertitude.','references_verbatim':['csrc.nist.gov/pubs/sp/800/30/r1/final']},
 {'id':'REF03','source_slide':11,'label':'CNDP / DGSSI','description_verbatim':'Loi 09-08 : sécurité des traitements, sous-traitants et transferts à l’étranger. Loi 05-20 et DNSSI : vérifier le statut IIV/SIS (et le décret cloud 2-24-921). Le cas ne fournit pas de désignation IIV.','references_verbatim':['cndp.ma','dgssi.gov.ma']},
 {'id':'REF04','source_slide':11,'label':'ACAPS','description_verbatim':'Loi 17-99, loi 64-12 et circulaires ACAPS en vigueur. Orientations SBR Pilier 2 (contrôle interne, PCA, sous-traitance) : point de départ, pas preuve d’obligation.','references_verbatim':['acaps.ma']}]
for ref in refs:
    ref['verification_status']='Référence transcrite de l’énoncé ; contenu externe, articles, version et dates non vérifiés dans le Sprint 1'
save('references_extraites.json',refs)

# The actual inspection record is maintained separately, after images are viewed.
# A rebuild must never fabricate a new visual inspection or replace reviewed hashes.
review=read('visual_review.json')

assets=[]
for name,role in [('sources/Kawkab_Assurances_Enonce_EMSI.pptx','Énoncé original, copie de travail non modifiée'),('sources/instructions_utilisateur.txt','Master prompt reçu'),('sources/consigne_sprint1.md','Relevé de la consigne Sprint 1')]:
    path=ROOT/name
    assets.append({'path':name,'role':role,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
save('source_inventory.json',{'date':'2026-12-18','case_cutoff':'2026-11-30','assets':assets,
                            'source_slides':coverage,'native_notes_parts':len(layout['notes_parts']),
                            'missing_sources':['Gabarit officiel de réponse de 22 slides','Rapports détaillés P01–P15, contrats et exports sous-jacents','Textes juridiques officiels vérifiés à l’arrêté du cas'],
                            'references':refs})
lines=['# Inventaire des sources et couverture des 21 diapositives','',
       'Date de collecte : 18 décembre 2026. Arrêté du cas : 30 novembre 2026.','',
       '## Documents disponibles','', '| Source | Rôle | Octets | SHA-256 |','|---|---|---:|---|']
for a in assets:
    lines += [f"| {a['path']} | {a['role']} | {a['bytes']} | `{a['sha256']}` |"]
lines += ['', 'L’original de Downloads a été comparé à la copie conservée. Les extractions sont dérivées de cet unique énoncé et ne constituent pas des preuves indépendantes.', '',
          '## Inventaire par slide source','',
          '| Source | Titre | Éléments pris en compte | Artefact de traçabilité | Statut |',
          '|---|---|---|---|---|']
for c in coverage:
    lines += [f"| {c['source_slide']:02} | {c['title']} | {c['content_accounted_for']} | {c['extracted_to']} | {c['status']} |"]
lines += ['', '## Notes, tableaux et schémas','',
          '21 slides comptabilisées. 11 parties de notes sont présentes ; aucun texte substantiel n’est détecté, après exclusion des placeholders de date, numéro et miniature. Les notes n’ont pas été complétées par invention.', '',
          'Sept tableaux documentaires sont normalisés dans `data/source_tables.json` : sources 05, 06, 07, 08, 09, 10 et 21. Le dernier seul est un tableau natif ; les six autres utilisent des formes textuelles. Le barème est aussi dans `data/grading_rubric.json`.', '',
          'Les schémas 04 et 12 ont été inspectés par vues des formes OOXML. Le catalogue 10 a aussi été vérifié visuellement. Voir `data/visual_review.json` et `analysis/architecture_dependances.md`. Aucune inspection native PowerPoint n’est revendiquée.', '',
          '## Références indiquées dans l’énoncé','',
          'Ces références sont des pistes fournies par la source 11, pas des articles ou obligations déjà vérifiés. Aucune recherche web juridique n’a été exécutée dans ce sprint.','']
for r in refs:
    lines += [f"- **{r['id']} — {r['label']}** : {r['description_verbatim']} Référence indiquée : "+', '.join(r['references_verbatim'])+'.']
lines += ['', '## Sources absentes et limites','',
          '- Aucun gabarit officiel des 22 slides de réponse n’a été fourni ; appliquer la structure proposée du Sprint 1.',
          '- Les exports, scans, pentest, contrats, PV et rapports cités par P01–P15 ne sont pas joints séparément. L’énoncé en fournit des extraits pédagogiques.',
          '- Le cas indique un rapport de test GED fourni à l’assureur ; ce rapport détaillé n’est pas matériellement joint au fichier reçu.',
          '- Les dates exactes des incidents ne sont pas données ; « 12 derniers mois » est conservé sans le convertir en année civile 2026.',
          '- Les textes juridiques officiels, leur statut et leurs dates d’effet restent à rechercher ; aucune conclusion de conformité n’est tirée.']
(ROOT/'sources/inventaire_sources.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Inventaire : 21 slides ; 7 tableaux ; 4 blocs de références ; 3 vues inspectées.')
