"""Archive des sources officielles consultées ; aucune désactivation de TLS."""
import hashlib
import json
from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor

ROOT=Path(__file__).resolve().parents[1]
URLS={
 'cndp_loi_09_08.pdf':'https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf',
 'acaps_code_17_99.pdf':'https://www.acaps.ma/sites/default/files/2025-02/Loi_17-99_Code%20des%20assurances%20consolid%C3%A9_FR.pdf',
 'acaps_circulaire_01_AS_19.pdf':'https://www.acaps.ma/fr/files/circulairegeneralesept2022',
 'acaps_instruction_cyber_2023.pdf':'https://acaps.ma/sites/default/files/publication_documents/acaps_instruction_p.in_.05_2023_du_20_decembre_2023_relative_a_la_gestion_des_risques_cyber.pdf',
 'acaps_orientations_SBR.pdf':'https://acaps.ma/sites/default/files/2026-02/orientations%20aff%C3%A9rentes%20au%20syst%C3%A8me%20de%20gouvernance%20SBR%20pilier%202.pdf',
 'dgssi_loi_05_20.pdf':'https://www.dgssi.gov.ma/sites/default/files/legislative/brochure/2023-03/loi%2005-20.pdf',
 'dgssi_decret_cloud_2_24_921.pdf':'https://www.dgssi.gov.ma/sites/default/files/legislative/brochure/2025-04/DECREE%202.24.921%20FR%20.pdf',
 'dgssi_referentiel_cloud_BO7432.pdf':'https://www.dgssi.gov.ma/sites/default/files/publications/pdf/2025-11/Le-referentiel-des-exigences-de-qualification-des-prestataires-de-services-Cloud.pdf',
 'cndp_transfert_F118.pdf':'https://www.cndp.ma/wp-content/uploads/2025/09/CNDP-Transfert-Etranger-F118.pdf'}
folder=ROOT/'sources/juridique';folder.mkdir(exist_ok=True)
def fetch(item):
    name,url=item
    record={'file':name,'official_url':url,'consultation_date':'2026-12-18'}
    try:
        with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:
            content=response.read();record['resolved_url']=response.url
        if not content.startswith(b'%PDF'):raise ValueError('La réponse n’est pas un PDF ; aucune page de vérification contournée.')
        (folder/name).write_bytes(content)
        record.update(status='downloaded',bytes=len(content),sha256=hashlib.sha256(content).hexdigest())
    except Exception as error:
        record.update(status='unavailable',error=str(error))
    return record
with ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(fetch,URLS.items()))
(folder/'download_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for r in records:print(r['file'],r['status'])
