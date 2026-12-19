"""Corrections éditoriales Sprint 8, sans modifier le modèle ni la durée."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def refine(slides):
    legal=json.loads((ROOT/'data/legal_register.json').read_text(encoding='utf-8'))
    risk=json.loads((ROOT/'data/risk_register.json').read_text(encoding='utf-8'))['risks']
    j06=next(j for j in legal['retained_obligations'] if j['id']=='J06')
    old='https://www.acaps.ma/fr/files/circulairegeneralesept2022'
    def walk(x):
        if isinstance(x,str):
            return x.replace(old,j06['official_url']).replace('Art.93, p.41 PDF',j06['exact_provision']).replace('page imprimée 44','page imprimée 45').replace('loi05-20','loi 05-20').replace('DDo S','DDoS').replace('circulaire consultée consolidée jusqu’en 2022, veille complémentaire à maintenir','copie officielle incluant 2023 relue ; consolidation exhaustive à novembre 2026 non certifiée')
        if isinstance(x,list):return [walk(v) for v in x]
        if isinstance(x,dict):return {k:walk(v) for k,v in x.items()}
        return x
    for i,s in enumerate(slides):slides[i]=walk(s)
    slides[1]['subtitle']='Le portefeuille vise certains chemins d’attaque. L’acceptabilité globale reste à démontrer'
    slides[64]['subtitle']='Un facteur à la fois, plages choisies par l’analyste ; ALE en kMAD/an'
    if slides[64].get('appendix_id') and slides[64].get('physical_number'):
        slides[64]['subtitle']=slides[64]['appendix_id']+'  '+slides[64]['subtitle']
    next(e for e in slides[59]['elements'] if e['kind']=='table')['rows'][2][2]='Durées : 28/104 h ; part dégradée 25 %'
    for rid,n in [('R01',27),('R05',31),('R07',33)]:
        r=next(r for r in risk if r['id']==rid)
        slides[n-1]['cues']=[('Hypothèses : '+' ; '.join(r['assumptions'])) if c.startswith('Hypothèses :') else c for c in slides[n-1]['cues']]
    slides[37]['cues'].append('Précision Sprint 8 : R12 est relié aux cinq lots financés M02/M04/M07/M09/M12. M04 et M12 sont des prérequis techniques/juridiques sans baisse chiffrée attribuée. Seuls M02/M07/M09 portent le crédit de vraisemblance de TR12 ; toutes les portes et dépendances restent obligatoires.')
    row=next(e for e in slides[48]['elements'] if e['kind']=='table')['rows'][1]
    row[0]='J06\nManuel des procédures de gestion interne\n'+j06['exact_provision']
    row[2]='P03, P15\n\nProcédure partielle, pas absence totale de manuel. Copie officielle incluant 2023 relue ; consolidation exhaustive à novembre 2026 non certifiée.'
    slides[48]['cues'].append('Relecture du 19/12/2026 : '+j06['exact_provision']+'. Copie incluant AS/01/23 du 15/03/2023, BO7208 du 29/06/2023. Le texte de l’article est confirmé ; sa date d’effet distincte et une consolidation exhaustive de 2026 ne sont pas reconstituées. '+j06['official_url'])
    cloud=slides[54]
    body=[e for e in cloud['elements'] if e['kind']=='text' and e.get('x')==520 and e.get('y')==188][0]
    body['text']='GED/mobile Europe : champ, classification et date du recours non établis.\n\nPublication arabe et française : 21/08/2025. La transition de 24 mois aboutit au 21/08/2027 pour les seuls recours existants visés.\n\nDSI/conformité qualifier ces conditions et les prestataires. Cette date ne dispense pas des autres obligations de la loi 05-20.'
    cloud['cues']=[c.replace('La publication française de l’arrêté 21/08/2025 est vérifiée ; confirmer la date opposable de l’édition générale avant utiliser juridiquement l’échéance calculée.','Publication arabe BO7432 du 21/08/2025, p.6593 et française même date p.2343 confirmées. Le repère du 21/08/2027 reste conditionnel aux seuls recours existants visés.') for c in cloud['cues']]
    cloud['cues'].append('Le décret 2-24-921 art.19 fait dépendre sa prise d’effet de la publication de l’arrêté prévu à son art.4 ; art.18 prévoit 24 mois pour les recours existants visés. L’édition générale arabe et la traduction française portent le 21/08/2025. Ce contrôle résout la date générale, pas le statut IIV ni la situation contractuelle de Kawkab.')
    cloud['sources'].append('BO7432, 21/08/2025, arrêté 3-17-25 art.1–2, p.6593 : https://documentationjuridiquemarocaine.gov.ma/ar/bo-en-ligne/view/17744#page=13')
    slides[52]['cues'].append('Décret d’application 2-21-406 du 15/07/2021 : annexe incluant assurances et prévoyance sociale, coordonnateur ACAPS. Appartenance au secteur ne prouve pas désignation individuelle IIV au sens de l’art.16 de la loi 05-20. Publications arabe BO7011 du 09/08/2021 et française BO7028 du 07/10/2021. Source officielle complémentaire consignée dans results/sprint8/legal_verification.json.')
    slides[52]['sources'].append(next(s for s in legal['sources'] if s['id']=='SJ05')['sprint8_effective_date_evidence']['source'])
    # La matrice reçoit une légende native explicite, dans l’espace libre.
    matrix=slides[12]
    matrix['elements']=[e for e in matrix['elements'] if e.get('role')!='Risk legend']
    for x,label,color in [(202,'Faible','DDEBDD'),(340,'Modéré','FFF0BC'),(478,'Élevé','FFD1A4'),(616,'Critique','EBA5A0')]:
        matrix['elements'].append({'kind':'text','text':label,'x':x,'y':448,'w':126,'h':18,'size':12,'bold':True,'color':'173448','fill':color,'role':'Risk legend','align':'center'})
    for n in [63,64]:
        s=slides[n-1]
        s['source_footer']='Modèle actuel C. Classes de largeurs différentes : proportions, non densité. « 0,0 % » peut désigner une fréquence positive <0,05 %'
        s['cues'].append('Attention à l’arrondi des étiquettes : 0,0 % n’affirme pas une impossibilité. R02 >50 000 : 16/200 000 = 0,008 %. R05 zéro : 15/200 000 = 0,0075 % ; R05 >2 000 : 9/200 000 = 0,0045 %. Les cellules incorporées conservent toute la précision des fréquences simulées.')
    t=next(e for e in slides[66]['elements'] if e['kind']=='table')
    for row in t['rows']:
        row[3]='PA proposé' if row[0] in {'M02','M03','M04','M05','M07','M09','M12'} else 'Hors PA'
        row[1]=row[1].replace('DDo S','DDoS').replace('Sauvegardes immuables / test restauration','Copies immuables et test de restauration')
    t['size']=14
    t=next(e for e in slides[70]['elements'] if e['kind']=='table')
    t['rows']=[
        ['RC00 Activer la crise','Qualifier, nommer responsable et suppléant ; escalader sans attente si un contact manque.','SOC / RSSI puis DG\nFaits, hypothèses, horodatages et mandats'],
        ['RC01 Contenir et préserver','Contenir la propagation, protéger les copies et les traces. Aucune bascule aveugle.','RSSI / DSI / SOC\nIsolements, empreintes et restrictions de réplication'],
        ['RC02 Amorcer hors SI compromis','Administration, identités et communication indépendantes. AD suspect ne rétablit pas la confiance.','DSI / RSSI / DG\nHabilitations, garde des secrets et canaux validés'],
        ['RC03 Isoler un socle propre','Capacité attestée, images vérifiées, administration protégée ; aucun flux infecté.','DSI / fournisseurs\nVersions, capacité, isolement et traces'],
        ['RC04 Requalifier les identités','Séparer comptes production / copies / reprise, révoquer et renouveler les secrets.','DSI / IAM / RSSI\nConnexions, révocations, rotations et clés testées'],
        ['RC05 Choisir le point propre','Prouver lisibilité et confiance. Mesurer âge et cohérence ; escalader tout écart P14.','DSI / RSSI / métiers\nCatalogue, immutabilité, contamination, point et perte'],
    ]
    t['size']=13.5
    for n in [82,83]:
        slides[n-1]['cues'].append('Banque de contre-examen Sprint 8 : voir deliverables/soumission_finale/Preparation_orale_et_QA.md, questions complémentaires 11–24 et grille de répétition croisée. La séquence de questions demeure de 10 minutes, choix de dix questions, pas lecture des 24.')
    qa_tables={82:[
        ['Pourquoi aucun risque acceptable ?','12 actuels Élevés/Critiques. Confiance C et bornes hautes bloquent l’acceptation ordinaire. PA n’est pas un acte de rétention.','05,13,19'],
        ['Pourquoi aucun crédit actuel ?','Contrôles, couverture et limites reconnus. Efficacité annuelle non démontrée : aucun bénéfice central inventé.','07,09–10'],
        ['Pourquoi PA plutôt que PB ?','PA conserve M07 face à P04/I04. PB : 2 020 kMAD, avec M10 mais sans M07. Contrôle équivalent à prouver.','15–16'],
        ['Pourquoi ARO 0,455 ?','p = 35 % signifie au moins un épisode. Gamma-Poisson, forme 4 : ARO = 4[(1−p)^(−1/4)−1], distinct de p.','11–12'],
        ['Pourquoi ALE fraude ≠ 520 ?','520 kMAD : total historique de 14 cas. Projection : taux moyen 12,8/an × gravité moyenne 42,38 kMAD/cas.','11'],
    ],83:[
        ['P95 et médiane zéro ?','P95 : quantile annuel du modèle, sans plafond ni garantie. R02 : environ 65 % d’années sans épisode ; médiane nulle.','12'],
        ['Double comptage évité ?','F01 exclu du cœur ; F03 non ajouté au central ; R12 branche de R02. Fraudes hybrides comptées une seule fois.','08,11'],
        ['Pourquoi 12 h ne suffit pas ?','Bascule technique >8 h tolérées pour déclaration ; perte 1 h >30 min tolérées. Mobile exclu et reprise saine non prouvée.','17'],
        ['Notifier sous 72 heures ?','Aucun délai universel de violation identifié dans 09-08 consultée. Appliquer l’article et le champ précis, dont ACAPS17 et branches 05-20.','04,20'],
        ['Que signer aujourd’hui ?','Un programme sous visas et des demandes de preuve/financement. Aucune acceptation globale, conformité ou économie garantie.','19,22'],
    ]}
    for n,rows in qa_tables.items():
        t=next(e for e in slides[n-1]['elements'] if e['kind']=='table');t['rows']=rows;t['size']=14
    for n in [80,81]:
        slides[n-1]['cues'].insert(0,'Lecture courante Sprint 8 : les extraits ci-dessous conservent leur date historique. H06 « non estimé » décrit le Sprint 2 ; R02 est désormais modélisé à p=35 %, confiance C. Les crédits H27 R01/R07 ont été retirés au Sprint 5 ; V actuels 5/4. L’hypothèse R05 90 % est remplacée par le modèle 99,9918 %, V5. Pour décider, retenir les registres courants et le gel slides/frozen_results.json, pas une étape préparatoire.')
    panels=[e for e in slides[80]['elements'] if e['kind']=='text' and e.get('y')==188]
    panels[0]['text']='Probabilités AR01–AR12 et TR01–TR12\nContrôles et effets restant à éprouver\nCibles conditionnelles après fin M12\nAcceptation et mandats proposés\nReprise saine et dépendances non prouvées'
    panels[1]['text']='Prouver couverture et tests T-Mxx\nVérifier toutes les portes GCIBLE\nConfirmer propriétaires et pouvoirs\nFinancer ressources et exercice M10\nMesurer les KRI avant toute couleur'
    for s in legal['sources']:
        slides[83]['cues']=[s['title']+' : '+s['url']+' Statut : '+s['effective_status_at_cutoff'] if c.startswith(s['title']+' :') else c for c in slides[83]['cues']]
    slides[81]['cues'].append('Hypothèses vulnérables : forme Gamma 4 et prior fraude Gamma(2 ; taux 0,25 an) sont des choix de modélisation non calibrés empiriquement. Deux cent mille tirages réduisent l’erreur Monte Carlo, pas l’erreur de modèle. Les sensibilités ne sont pas des intervalles de confiance.')
    slides[82]['cues'].append('Défense : RPO déclaration proposé 15 min ne résulte pas d’une réplication de 30 min ; il exige un point indépendant et un rejeu cohérent à prouver. Si une porte de confiance échoue, STOP et escalade même si la tolérance métier est dépassée. M10 demande au minimum 70 kMAD supplémentaires si toute la marge est libre, hors autres coûts inconnus. Appartenance au secteur assurances dans le décret 2-21-406 ne suffit pas à établir IIV.')
    slides[83]['elements'][-1]['text']=slides[83]['elements'][-1]['text'].replace('Recherche : 18 décembre 2026','Relecture ciblée : 19 décembre 2026')
    slides[83]['cues'].append('Sprint 8 : sources légales matérielles rouvertes sur sites officiels ; instruction ACAPS relue sur les six pages rendues. Les réserves de consolidation, de champ Kawkab et de pièces manquantes restent dans le journal de vérification. L’archivage direct de certains PDF DGSSI a échoué sur la chaîne TLS locale, tandis que leur contenu officiel a été relu par l’outil web ; aucune vérification TLS n’a été désactivée.')
    for s in slides:
        s['cues']=list(dict.fromkeys(s['cues']))
        s['sources']=list(dict.fromkeys(s['sources']))

if __name__=='__main__':
    path=ROOT/'slides/deck_content.json'
    spec=json.loads(path.read_text(encoding='utf-8'))
    refine(spec['slides']);spec['finalized_date']='2026-12-19';spec['revision']='Sprint 8'
    path.write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    freeze=json.loads((ROOT/'slides/frozen_results.json').read_text(encoding='utf-8'))
    for key,file in [('risk_register','data/risk_register.json'),('legal_register','data/legal_register.json')]:
        freeze[key]=json.loads((ROOT/file).read_text(encoding='utf-8'))
    (ROOT/'slides/frozen_results.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Contenu Sprint 8 réconcilié, 84 diapositives, sans changement de résultat ni de durée.')
