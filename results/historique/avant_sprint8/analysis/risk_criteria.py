"""Application déterministe des règles v1 ; aucun scénario Kawkab coté ici."""
import math

DIMENSIONS=('operations','financial','privacy','integrity','legal','reputation')
BANDS=('Faible','Modéré','Élevé','Critique')

def likelihood_level(p):
    if not isinstance(p,(int,float)) or not math.isfinite(p) or not 0<=p<=1:
        raise ValueError('Probabilité requise dans [0,1].')
    return 1+sum(p>=b for b in (.05,.20,.50,.80))

def financial_level(kmad):
    if not isinstance(kmad,(int,float)) or not math.isfinite(kmad) or kmad<0:
        raise ValueError('Perte nette connue, positive ou nulle, en kMAD requise.')
    return 1+sum(kmad>=b for b in (100,500,1500,5000))

def operational_level(hours,tolerance_hours=None,grave_personal_harm=False):
    if not isinstance(hours,(int,float)) or not math.isfinite(hours) or hours<0:
        raise ValueError('Durée connue positive ou nulle requise.')
    if grave_personal_harm:return 5
    if tolerance_hours is None:
        return 1+sum(hours>b for b in (1,4,8,24))
    if not isinstance(tolerance_hours,(int,float)) or not math.isfinite(tolerance_hours) or tolerance_hours<=0:
        raise ValueError('Tolérance strictement positive requise.')
    ratio=hours/tolerance_hours
    return 1+sum(ratio>b for b in (.10,.50,1,2))

def privacy_level(ordinary,high_gravity,grave_durable_harm=False):
    if any(not isinstance(n,int) or isinstance(n,bool) or n<0 for n in (ordinary,high_gravity)):
        raise ValueError('Nombre de personnes distinctes connu, entier et non négatif requis.')
    if grave_durable_harm:return 5
    a=1+sum(ordinary>b for b in (10,100,1000,100000))
    b=1+sum(high_gravity>b for b in (0,10,100,10000))
    return max(a,b)

def raw_band(score):
    if not isinstance(score,int) or not 1<=score<=25:raise ValueError('Indice entier de 1 à 25 requis.')
    return BANDS[sum(score>b for b in (4,9,15))]

def assess(v,impacts,confidence='B',legal_state='no_known_gap'):
    if set(impacts)!=set(DIMENSIONS):raise ValueError('Les six dimensions sont requises.')
    if confidence not in ('A','B','C'):raise ValueError('Confiance A/B/C requise.')
    if legal_state not in ('no_known_gap','unresolved','confirmed_mandatory_gap'):raise ValueError('Statut juridique inconnu.')
    if v is None or any(n is None for n in impacts.values()):
        return {'score':None,'impact':None,'raw_band':None,'decision_band':None,
                'confidence':'C','acceptance':'Suspendue : information déterminante indéterminée'}
    if type(v) is not int or not 1<=v<=5 or any(type(n) is not int or not 1<=n<=5 for n in impacts.values()):
        raise ValueError('V et impacts doivent être des entiers de 1 à 5.')
    impact=max(impacts.values());score=v*impact;brut=raw_band(score)
    idx=BANDS.index(brut)
    if impact==4:idx=max(idx,2)
    if impact==5:idx=3
    acceptance='Circuit ordinaire de la bande, sous délégation et conditions'
    if idx==2:acceptance='Maintien temporaire sous arbitrage DG et délégation Conseil'
    if idx==3:acceptance='Pas d’acceptation ordinaire ; Conseil pour exception temporaire licite'
    if confidence=='C':acceptance='Pas d’acceptation ordinaire ; clarification et au moins DG'
    if legal_state=='unresolved':acceptance='Suspendue pour la pratique dépendant de la vérification juridique'
    if legal_state=='confirmed_mandatory_gap':acceptance='Non acceptable en l’état : régularisation requise'
    return {'score':score,'impact':impact,'raw_band':brut,'decision_band':BANDS[idx],
            'confidence':confidence,'acceptance':acceptance}
