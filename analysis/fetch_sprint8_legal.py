"""Réouvre les PDF officiels avec vérification TLS normale, sans contourner les erreurs."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'sources/sprint8'
OUT.mkdir(parents=True,exist_ok=True)
register=json.loads((ROOT/'data/legal_register.json').read_text(encoding='utf-8'))
jobs=[(s['id'],s['url']) for s in register['sources'] if '.pdf' in s['url']]
jobs += [('SJ03_actualise','https://www.acaps.ma/sites/default/files/2024-11/circulaire_de_lautorite_ndeg_01_as_19_du_02_janvier_2019_prise_pour_lapplication_de_certaines_dispositions_du_code_des_assurances_0.pdf'),
         ('SJ04_www',next(s['url'] for s in register['sources'] if s['id']=='SJ04').replace('https://acaps.ma','https://www.acaps.ma')),
         ('SJ12_application','https://www.dgssi.gov.ma/sites/default/files/legislative/brochure/2024-07/Decree%202-21-406-in%20french.pdf')]

def fetch(job):
    sid,url=job
    result={'id':sid,'url':url,'date':'2026-12-19','tls_verification':True}
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20) as response:
            data=response.read()
            result['final_url']=response.url
        if not data.startswith(b'%PDF'):
            raise ValueError('Réponse reçue sans contenu PDF')
        file=OUT/(sid+'.pdf')
        file.write_bytes(data)
        result.update({'status':'DOWNLOADED_NOT_YET_READ','path':file.relative_to(ROOT).as_posix(),
                       'sha256':sha256(data).hexdigest(),'bytes':len(data)})
    except Exception as exc:
        result.update({'status':'DOWNLOAD_FAILED','error':str(exc)})
    return result

with ThreadPoolExecutor(max_workers=4) as pool:
    records=list(pool.map(fetch,jobs))
(OUT/'download_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for record in records:
    print(record['id'],record['status'],record.get('error',record.get('bytes')))
