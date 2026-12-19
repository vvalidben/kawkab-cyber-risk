"""Calculs de calendrier et de mesure ; aucune autorisation ni action sur le SI."""
from datetime import date,datetime,timedelta
import math

def elapsed_minutes(start,end):
    if start is None or end is None:return None
    a=datetime.fromisoformat(start);b=datetime.fromisoformat(end)
    if a.utcoffset() is None or b.utcoffset() is None:raise ValueError('Horodatages avec fuseau requis.')
    value=(b-a).total_seconds()/60
    if value<0:raise ValueError('Chronologie inversée.')
    return value

def acceptance_dates(decision_date,band,earlier_constraints=()):
    """À utiliser seulement après vraie signature ; les essais utilisent une date fictive."""
    if decision_date is None:return {'expires_on':None,'review_on':None}
    limits={'Faible':(365,180),'Modéré':(180,90),'Élevé':(90,30),'Critique':(30,7)}
    if band not in limits:raise ValueError('Bande inconnue.')
    d=date.fromisoformat(decision_date);days,review=limits[band]
    expiry=min([d+timedelta(days=days),*[date.fromisoformat(x) for x in earlier_constraints]])
    if expiry<d:raise ValueError('Condition déjà expirée : décision à suspendre.')
    return {'expires_on':expiry.isoformat(),'review_on':min(d+timedelta(days=review),expiry).isoformat()}

def indicator_state(value,warning,critical,critical_override=False):
    """Seuils de type > ou >= ; une source absente ne devient jamais zéro."""
    if critical_override:return 'CRITIQUE'
    if value is None:return 'NON_MESURE'
    if type(value) not in (int,float) or not math.isfinite(value) or value<0:raise ValueError('Valeur numérique finie non négative requise.')
    for t in (warning,critical):
        if t['operator'] not in ('>','>=') or type(t['value']) not in (int,float) or not math.isfinite(t['value']) or t['value']<0:
            raise ValueError('Seuil non négatif fini avec opérateur > ou >= requis.')
    if critical['value']<warning['value']:raise ValueError('Seuil critique inférieur au seuil d’alerte.')
    def hit(t):return value>=t['value'] if t['operator']=='>=' else value>t['value']
    if hit(critical):return 'CRITIQUE'
    if hit(warning):return 'ALERTE'
    return 'SOUS_SEUIL'

def safe_percentage(numerator,denominator):
    if numerator is None or denominator is None or denominator==0:return None
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<0 for x in [numerator,denominator]) or numerator>denominator:
        raise ValueError('Périmètre/dénominateur incohérent.')
    return 100*numerator/denominator

def evaluate_indicator(spec,value,scope=None,critical_override=False):
    warning=spec['warning_threshold'];critical=spec['critical_threshold']
    facets=spec.get('faceted_thresholds',[])
    if facets:
        facet=next((f for f in facets if scope==f['scope'] or scope in f['scope'].split('/')),None)
        if facet is None:raise ValueError('Service/périmètre requis, pas seuil de canal par défaut.')
        operator=facet.get('operators',warning['operator'])
        warning={'operator':operator,'value':facet['warning_minutes']}
        critical={'operator':facet.get('operators',critical['operator']),'value':facet['critical_minutes']}
    return indicator_state(value,warning,critical,critical_override)
