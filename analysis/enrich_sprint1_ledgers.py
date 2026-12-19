"""Complète les registres documentaires sans générer de cotation."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def save(name, value):
    (ROOT/'data'/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

support = [
 ('Couverture EDR déclarée par catégorie et absence de gestion des postes agents hors domaine.', ['Quel inventaire de référence ? Quels serveurs non couverts ? Les agents EDR remontent-ils et sont-ils supervisés ?']),
 ('MFA sur le VPN salariés, authentification simple du portail et 140 comptes partagés chez les agents.', ['Combien de comptes nominatifs ? Quels droits et journaux pour les comptes partagés ? Quelle MFA sur les accès administrateurs ?']),
 ('Cumul possible création de bénéficiaire et validation individuelle jusqu’à 50 kMAD.', ['Quels contrôles compensatoires, contrôles RIB et rapprochements ? Qui dispose du droit et comment sont traités les montants supérieurs ?']),
 ('Une exposition GED corrigée ; revue trimestrielle prévue sans preuve d’exécution.', ['Quels objets et destinataires concernés ? Quels logs d’accès ? Quel lien temporel avec I04 ? Quelles revues réellement effectuées ?']),
 ('41 correctifs critiques hors délai dont huit sur le progiciel ; accès éditeur via compte partagé.', ['Quelle date de scan et quel état par correctif ? « Patchés par l’éditeur » signifie-t-il responsabilité ou correction achevée ? Quels privilèges et traces ?']),
 ('Défaut de séparation des consultations de contrats entre banques au test ; pas de retest.', ['Quels endpoints, identifiants et droits ? Correction livrée ? Retest indépendant ? Logs d’exploitation et contrat d’API ?']),
 ('Volume de déclarations auto suspectes et contrôle par échantillonnage.', ['Périodes comparables ? Nombre total de déclarations ? Faux positifs et fraudes confirmées ? Taux et critères d’échantillonnage ?']),
 ('Prestataire à l’étranger habilité à modifier les RIB ; absence de clause d’audit sécurité dans le constat.', ['Pays et sous-traitants ? Justification des habilitations ? Double contrôle et preuve de consentement ? Contrat complet et clauses de sécurité ?']),
 ('SOC 24/7, deux périmètres de logs non intégrés, qualification moyenne à 4 h.', ['Période et échantillon de la moyenne ? Distribution des délais ? Couverture IAM, banques et éditeur ? Règles et tests de détection ?']),
 ('Pièce d’autorisation du transfert non retrouvée et déclarations à jour pour le siège seulement.', ['Quel pays, quelles données et quelles formalités ? Pièces archivées ailleurs ? Autorisations et sous-traitants de la GED/application ?']),
 ('Réplication du progiciel vers Rabat toutes les 30 min ; sauvegarde GED déclarée par l’hébergeur.', ['Quels périmètres, rétentions et comptes ? Contrat GED ? Copies isolées, restauration et dépendances réseau/identité ?']),
 ('Gestion des sauvegardes liée à l’annuaire et copies cloud supprimables par les administrateurs.', ['Quelles copies sont isolées ? Rétention verrouillée ? Comptes de secours ? Séparation des rôles et tests de suppression ?']),
 ('Bascule du progiciel en 12 h avec perte mesurée 1 h au test de mars ; GED testée, mobile exclu.', ['Quel périmètre et quelles conditions de test ? Rapport GED détaillé ? Compromission simulée ? Validation métier et restauration de dépendances ?']),
 ('Tolérances métier déclarées par service, distinctes des résultats de test.', ['Qui a validé les tolérances ? En heures ouvrées ou continues ? Services prioritaires, volumes minimum et modes dégradés ?']),
 ('Cellule de crise définie, information intermédiaires/autorités absente de la procédure, exercice en 2023.', ['Composition, astreintes et suppléance ? Déclenchement ? Contacts ? Comptes rendus et actions du dernier exercice ?'])
]
audit = read('audit_evidence.json')
for entry,(supported, questions) in zip(audit,support,strict=True):
    source = entry['source_date_verbatim']
    found = re.search(r'(\d{2}/2026|2026)$',source)
    date = found.group(1) if found else 'Non indiquée'
    entry.update({'source':source.split(' · ')[0], 'source_date':date,
                  'source_date_precision':'mois' if '/' in date else ('année' if date=='2026' else 'inconnue'),
                  'case_cutoff':'2026-11-30', 'supports':supported,
                  'does_not_establish':entry['interpretation_limit'], 'open_questions':questions})
save('audit_evidence.json',audit)

incident_support = [
 ('Rançongiciel chez un agent hors domaine et interruption locale de trois jours.', ['Date exacte ? Mécanisme initial ? Pertes locales et compagnie ? Éléments techniques justifiant le portail non atteint ?']),
 ('14 détournements de règlements et 520 kMAD nets, avec répartition de canaux renseignée.', ['Dates et montants individuels ? Recouvrements inclus dans le net ? Étapes de changement RIB et validation ? Cause des trois cas indéterminés ?']),
 ('Une saturation malveillante de l’application, trois heures indisponibles et coût historique de 45 kMAD.', ['Date, débit et mécanisme ? Coûts effectivement inclus ? Pourquoi ce coût diffère du taux indicatif prospectif ? Autres services affectés ?']),
 ('Exposition publique de 8 200 documents relatifs à environ 2 500 assurés pendant 19 jours.', ['Dates de début/fin ? Nature des données et définition de dossier ? Traces de consultation ? Même événement que P04 à confirmer ?']),
 ('Quatre signalements, un compte compromis confirmé, 300 contrats consultés et enquête ouverte.', ['Dates et état final de l’enquête ? Nature des données consultées ? Export possible ? Sort des trois autres signalements ?'])
]
incidents = read('incidents.json')
for entry,(supported,questions) in zip(incidents,incident_support,strict=True):
    entry.update({'source':'Historique pédagogique des incidents et signaux de l’énoncé',
                  'source_date':'Non indiquée pour chaque événement',
                  'source_date_precision':'inconnue',
                  'period_verbatim':'sur les 12 derniers mois',
                  'period_interpretation':'Période relative à l’arrêté du cas ; dates exactes non fournies, ne pas assimiler automatiquement à l’année civile 2026.',
                  'case_cutoff':'2026-11-30','supports':supported,
                  'does_not_establish':entry['interpretation_limit'],'open_questions':questions})
save('incidents.json',incidents)

lines=['# Registres des observations et des incidents','',
       'Faits issus d’un cas fictif. Les rubriques « étaye », « ne démontre pas » et « questions » sont des annotations documentaires de l’analyste ; aucune cotation. Dates non fournies laissées inconnues.','']
for title,entries in [('Éléments d’audit P01–P15',audit),('Incidents et signaux I01–I05',incidents)]:
    lines += ['## '+title,'']
    for e in entries:
        lines += [f"### {e['id']} — source, diapositive {e['source_slide']:02}",'',
                  f"**Source :** {e['source']}. **Date :** {e['source_date']}. **Arrêté du cas :** 30/11/2026.",'',
                  '**Observation exacte :** '+e.get('finding_verbatim',e.get('observation_verbatim','')),'']
        if 'consequence_verbatim' in e:
            lines += ['**Conséquence exacte :** '+e['consequence_verbatim'],'',
                      '**Période :** '+e['period_verbatim']+'. '+e['period_interpretation'],'']
        lines += ['**Ce que cela étaye :** '+e['supports'],'',
                  '**Ce que cela ne démontre pas :** '+e['does_not_establish'],'',
                  '**Questions ouvertes :**','']+['- '+q for q in e['open_questions']]+['']
(ROOT/'analysis/registre_preuves.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

fin = read('financial_inputs.json')
ledger = [dict(item,source_date='Date spécifique non fournie ; arrêté du cas 30/11/2026') for item in fin['inputs']]
ledger += [
 {'id':'F06','item_verbatim':'Budget additionnel année 1','value':2200,'unit':'kMAD','source_slide':2,'nature':'Contrainte du cas','cross_reference':'Diapositive 10 : 2 200 kMAD ; diapositive 2 : 2,2 MMAD'},
 {'id':'F07','item_verbatim':'Seuil de validation individuelle de règlement','value':50,'unit':'kMAD/règlement','source_slide':5,'evidence_id':'P03','nature':'Seuil de droit existant, pas perte attendue'},
 {'id':'F08','item_verbatim':'Perte nette historique des 14 règlements détournés','value':520,'unit':'kMAD au total','source_slide':8,'incident_id':'I02','nature':'Perte nette observée du cas'},
 {'id':'F09','item_verbatim':'Coût historique de la saturation mobile de 3 h','value':45,'unit':'kMAD/incident','source_slide':8,'incident_id':'I03','nature':'Coût observé du cas'}]
save('financial_ledger.json',ledger)
measures=read('candidate_measures.json')
for m in measures:
    m['unit']='kMAD'
    m['year']=1
save('candidate_measures.json',measures)

# Independent path: read numerical text boxes in original slide geometry, not the
# expected total or normalized measure cost list. Separate source left/right columns.
layout=read('source_layout.json')
source10=next(s for s in layout['slides'] if s['number']==10)
numbers=[s for s in source10['shapes'] if re.fullmatch(r'\d+',s['text']) and .24*layout['height_emu']<s['y']<.86*layout['height_emu']]
left=[int(s['text']) for s in numbers if s['x']<layout['width_emu']/2]
right=[int(s['text']) for s in numbers if s['x']>=layout['width_emu']/2]
recomputed=sum(left)+sum(right)
normal=sum(m['cost_year_one_kmad'] for m in measures)
comparison={'source_slide':10,'method':'Somme des cases numériques de coût identifiées par géométrie, deux colonnes ; contre-vérification du registre normalisé.',
            'left_column_costs_kmad':left,'right_column_costs_kmad':right,
            'left_subtotal_kmad':sum(left),'right_subtotal_kmad':sum(right),
            'independent_catalogue_total_kmad':recomputed,'normalized_catalogue_total_kmad':normal,
            'expected_user_total_kmad':3670,'difference_vs_expected_kmad':recomputed-3670,
            'budget_kmad':2200,'catalogue_minus_budget_kmad':recomputed-2200,
            'cost_basis':'CAPEX + OPEX année 1 ; estimations pédagogiques ; statut fiscal non précisé',
            'selected_measures':None}
save('catalogue_reconciliation.json',comparison)
lines=['# Entrées financières et catalogue année 1','',
       'Transcription du cas ; aucune fréquence, ALE ou mesure retenue n’est estimée ici. 1 kMAD = 1 000 MAD ; 1 MMAD = 1 000 kMAD.','',
       '## Données financières de référence','',
       '| ID | Poste | Valeur et unité d’origine | Source | Précaution |','|---|---|---|---|---|']
for e in fin['inputs']:
    lines += [f"| {e['id']} | {e['item_verbatim']} | {e['value_verbatim']} | Slide 09 | {e['caution_verbatim']} |"]
lines += ['', '## Autres montants du cas','',
          '| ID | Poste | Valeur | Source | Nature |','|---|---|---|---|---|']
for e in ledger[5:]:
    lines += [f"| {e['id']} | {e['item_verbatim']} | {e['value']} {e['unit']} | Slide {e['source_slide']:02} | {e['nature']} |"]
lines += ['','I01 : impact compagnie non chiffré ; aucun zéro de perte n’est imputé. Aucune amende fournie. Pour F05, le nombre de dossiers concernés reste à définir avant tout calcul.','',
          '## Douze mesures candidates — diapositive source 10','',
          'Les IDs M01–M12 sont internes et suivent l’ordre de lecture par ligne, gauche puis droite. Toutes les mesures sont candidates, sans sélection ni mise en œuvre.','',
          '| ID | Mesure exacte | Coût année 1 (kMAD) |','|---|---|---:|']
for m in measures:
    lines += [f"| {m['id']} | {m['label_verbatim']} | {m['cost_year_one_kmad']} |"]
lines += ['', '## Recalcul indépendant du catalogue','',
          'Lecture des cellules de coût par leur position dans le fichier source, distincte du registre normalisé :','',
          f"- Colonne de gauche : {' + '.join(map(str,left))} = **{sum(left):,} kMAD**.".replace(',',' '),
          f"- Colonne de droite : {' + '.join(map(str,right))} = **{sum(right):,} kMAD**.".replace(',',' '),
          f'- Total indépendant : **{recomputed:,} kMAD = {recomputed*1000:,} MAD**.'.replace(',',' '),
          f'- Somme du registre normalisé : **{normal:,} kMAD**.'.replace(',',' '),
          '- Total attendu par la consigne : **3 670 kMAD** ; écart : **0 kMAD**.',
          '- Budget disponible : **2 200 kMAD = 2 200 000 MAD**.',
          '- Dépassement du catalogue intégral par rapport au budget : **1 470 kMAD = 1 470 000 MAD**.','',
          'Aucun désaccord constaté ; aucun montant n’a été ajusté pour atteindre la cible. Le budget ne permet pas de prendre tout le catalogue aux prix indiqués. Les arbitrages et dépendances seront étudiés plus tard, sans compter plusieurs fois un contrôle partagé. Les ventilations CAPEX/OPEX, TVA et coûts après l’année 1 ne sont pas fournis.']
(ROOT/'analysis/donnees_financieres_catalogue.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Registres enrichis : {len(audit)} P + {len(incidents)} I ; catalogue indépendant {recomputed} kMAD.')
