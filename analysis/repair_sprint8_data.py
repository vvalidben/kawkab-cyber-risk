"""Corrige les descriptions périmées, sans changer scores, prix ou résultats financiers."""
from pathlib import Path
from hashlib import sha256
import json
import re

ROOT=Path(__file__).resolve().parents[1]
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
def save(p,v):(ROOT/p).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

assumptions={
 'R01':'AR01 : probabilités de jugement non calibrées. Aucun crédit numérique au mot de passe seul dans l’actuel ; le crédit initial a été retiré au Sprint 5.',
 'R05':'AR05 : probabilité annuelle centrale issue du modèle Gamma-Poisson : 99,9918 %, hypothèse C, V5 inchangé. L’ancienne hypothèse 90 % est historique.',
 'R07':'AR07 : aucun crédit V4 à V3 dans l’actuel. La correction localisée ne démontre pas la maîtrise annuelle des espaces GED ; V4 central conservé au Sprint 5.'}
risks=read('data/risk_register.json')
ledger=read('data/risk_assumptions.json')
for r in risks['risks']:
    if r['id'] in assumptions:
        r['assumptions'][1]=assumptions[r['id']]
for a in ledger['items']:
    if a['risk_id'] in assumptions:
        a['assumptions'][1]=assumptions[a['risk_id']]
        a['sprint8_text_reconciliation']='Texte aligné sur les cotations et le modèle courants, sans changer les valeurs.'
save('data/risk_register.json',risks)
save('data/risk_assumptions.json',ledger)

legal=read('data/legal_register.json')
new_url='https://www.acaps.ma/sites/default/files/2024-11/circulaire_de_lautorite_ndeg_01_as_19_du_02_janvier_2019_prise_pour_lapplication_de_certaines_dispositions_du_code_des_assurances_0.pdf'
source=next(s for s in legal['sources'] if s['id']=='SJ03')
source['previous_url']=source.get('previous_url',source['url'])
source['url']=new_url
source['current_reading_file']='sources/sprint8/SJ03_actualise.pdf'
source['current_reading_sha256']=sha256((ROOT/source['current_reading_file']).read_bytes()).hexdigest()
source['research_date']='2026-12-19'
source['publication']='BO6778 ; copie actuelle incluant les modifications BO6862 du 05/03/2020, BO7118 du 18/08/2022 et BO7208 du 29/06/2023'
source['verification']='PDF officiel rouvert et téléchargé ; article 93 lu p.46 PDF, page imprimée 45, vérifiée sur le rendu. Couverture incluant AS/01/23 du 15/03/2023, BO7208 du 29/06/2023. Pas de certification de consolidation exhaustive en 2026.'
source['effective_status_at_cutoff']='Article 93 publié avant l’arrêté et confirmé dans la consolidation incluant 2023. Date d’effet distincte de cet article non reconstituée.'
for j in legal['retained_obligations']:
    if j['id']=='J06':
        j['official_url']=new_url
        j['exact_provision']='Art.93, p.46 PDF (page imprimée 45)'
        j['research_date']='2026-12-19'
        j['date_status']=source['effective_status_at_cutoff']
        j['uncertainty']='P15 décrit une procédure partielle. Le manuel complet et une consolidation exhaustive à novembre 2026 ne sont pas fournis. Référence officielle incluant les modifications publiées en 2023 relue au Sprint 8.'
        j['verification']='Article 93 du PDF officiel téléchargé et relu, sans constat de conformité de Kawkab.'
source=next(s for s in legal['sources'] if s['id']=='SJ05')
source['effective_status_at_cutoff']='Art.53 lu ; décret d’application 2-21-406 publié au BO arabe7011 du 09/08/2021 et français7028 du 07/10/2021. Dates des textes nécessaires à chaque obligation et champ Kawkab à qualifier, sans présumer désignation IIV.'
source['sprint8_effective_date_evidence']={'decree':'2-21-406 du 15/07/2021','arabic_publication':'BO7011 du 09/08/2021','french_publication':'BO7028 du 07/10/2021','source':'https://adala.justice.gov.ma/api/uploads/2025/10/03/D%C3%A9cret%20n%C2%B0%202-21-406%20du%204%20hija%201442%20%2815%20juillet%202021%29%20pris%20pour%20l%27application%20de%20la%20loi%20n%C2%B0%2005-20%20relative%20%C3%A0%20la%20cybers%C3%A9curit%C3%A9-1759480489834.pdf','limit':'Art.53 lu ; la date des textes nécessaires à chaque obligation et le champ Kawkab restent à qualifier. Ne vaut pas date de désignation IIV.'}
source=next(s for s in legal['sources'] if s['id']=='SJ07')
source['effective_status_at_cutoff']='Publication arabe et française BO7432 du 21/08/2025 vérifiée ; base de l’effet art.19 du décret cloud. Transition art.18 au 21/08/2027 seulement pour recours existants visés.'
source['verification']='Arrêté art.1–2 et tête de l’annexe lus via web ; publication générale arabe p.6593 et française p.2343 confirmées. Champ, classification et date du recours Kawkab non établis.'
source['sprint8_publication_evidence']={'arabic':'BO7432 du 21/08/2025, p.6593','french':'BO7432 du 21/08/2025, p.2343','arabic_url':'https://documentationjuridiquemarocaine.gov.ma/ar/bo-en-ligne/view/17744#page=13','conditional_transition_end':'2027-08-21','limit':'Seulement recours existants dans le champ du décret à sa prise d’effet. Ni statut Kawkab ni date de recours établis.'}
legal['sprint8_review_date']='2026-12-19'
legal['research_date']='2026-12-19'
for s in legal['sources']:s['research_date']='2026-12-19'
for rule in legal['conditional_rules']:
    if rule['id']=='JC03':
        rule['uncertainty']='Publication arabe et française du 21/08/2025 confirmée au Sprint 8 ; transition de 24 mois au 21/08/2027 seulement pour les recours existants visés. Statut Kawkab, classification et date du recours non établis. Une liste actuelle ne reconstitue pas celle au 30/11/2026.'
legal['sprint8_review_status']='Dispositions citées relues, avec réserves de consolidation et de qualification du cas. Aucune conformité juridique certifiée.'
save('data/legal_register.json',legal)
print('Trois hypothèses descriptives et la référence J06 corrigées. Scores, budget et finance inchangés.')
