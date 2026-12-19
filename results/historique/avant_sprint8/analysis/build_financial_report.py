"""Restitution française des résultats effectivement calculés au Sprint4."""
import json
import copy
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'models'))
from financial_models import analytical_core,case_config
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def write(p,s):(ROOT/p).write_text(s,encoding='utf-8')
def f(x,n=0):return f'{x:,.{n}f}'.replace(',',' ').replace('.',',')
inputs=read('data/financial_model_inputs.json');results=read('results/finance/model_results.json')
risks=results['risks'];tail=read('results/finance/sensitivity_tail.json');oat=read('results/finance/sensitivity_ale.json')
allocation=[]
for fraction in [0,.5,1]:
    cfg=case_config(inputs,'R02');cfg['incremental_response_fraction']=fraction
    allocation.append({'incremental_fraction':fraction,'analytical':analytical_core(cfg),
       'condition':'Frais de réponse réellement supplémentaires aux coûts IT de F02 ; aucune preuve de cette ventilation disponible.'})
write('results/finance/response_allocation_sensitivity.json',json.dumps(allocation,ensure_ascii=False,indent=2)+'\n')
def t(risk,kind):return next(v for v in tail if v['risk_id']==risk and v['kind']==kind)
lines=['# Quantification financière de R02 et R05 — Sprint 4','',
 '**État actuel sous hypothèses, horizon du 1er décembre 2026 au 30 novembre 2027.** Arrêté des faits : 30 novembre 2026 ; calculs exécutés le 18 décembre 2026. Modèles synthétiques en confiance **C**, distincts des cotations ordinales et de toute acceptation.',
 '', '## Résultats centraux','',
 '1 kMAD = 1 000 MAD. SLE = espérance de perte nette par événement défini ; ARO = nombre moyen de ces événements par an ; ALE = espérance de la somme des pertes sur un an. Les chiffres présentés sont arrondis ; les JSON conservent la précision de calcul, pas une précision empirique.',
 '', '| Risque et unité événement | SLE (kMAD/événement) | ARO (événements/an) | ALE analytique (kMAD/an) | Moyenne simulée | Médiane | P90 | P95 |',
 '|---|---:|---:|---:|---:|---:|---:|---:|']
for r in ['R02','R05']:
    a=risks[r]['analytical'];s=risks[r]['simulated']
    lines.append('| '+r+' — '+a['event_unit']+' | '+f(a['sle_kmad_per_event'],1)+' | '+f(a['aro_events_per_year'],3)+' | '+f(a['ale_kmad_per_year'],1)+' | '+' | '.join(f(s[k],1) for k in ['mean','median','p90','p95'])+' |')
lines+=['','Les colonnes moyenne, médiane, P90 et P95 sont des **pertes annuelles en kMAD**, calculées sur 200 000 années fictives par risque. Le P95 est un percentile du modèle : **ni pire cas, ni plafond, ni intervalle de confiance**. Il subsiste une queue au-delà, et des pertes hors hypothèses peuvent être supérieures.',
 '', 'R02 présente environ 65 % d’années sans épisode : sa médiane nulle ne signifie pas gravité nulle. Son coût moyen par épisode reste élevé. Les deux risques ne sont pas agrégés en un portefeuille : ni les dépendances entre eux ni les pertes simultanées ne sont établies.',
 '', '## R02 — chiffrement du cœur et reprise','',
 '**Événement :** un épisode central, de l’interruption à la remise en service métier, comprenant sa branche de récupération compromise R12. Ce n’est pas un incident agent I01 transposé au cœur ; I01 ne calibre pas une fréquence centrale. Aucune exfiltration, rançon ou pénalité n’est supposée.',
 '', 'La probabilité de travail de 35 % d’au moins un épisode annuel provient de AR02, confiance C. Un taux annuel aléatoire Gamma de forme 4 (CV 50 %) alimente le nombre Poisson. Avec θ = (1−p)^(−1/4)−1, P(N=0)=(1+θ)^−4 et ARO=4θ. On obtient **ARO='+f(risks['R02']['analytical']['aro_events_per_year'],3)+' épisode/an**, différent de 0,35. Ni le score V3 ni une alerte ne sont convertis en argent ou en fréquence.',
 '', 'La durée totale D suit une triangulaire 12/24/48 h si reprise normale (moyenne 28 h), ou 48/96/168 h si reprise dégradée (moyenne 104 h). La probabilité annuelle commune de branche dégradée est Beta(2,6), puis chaque épisode tire sa branche. Sa moyenne de 25 % est une hypothèse conditionnelle au R02, **pas** la probabilité annuelle du risque R12 tous déclencheurs confondus. E[D]=0,75×28+0,25×104=**47 h**.',
 '', 'Le coût effectif horaire est triangulaire 90/120/150 kMAD/h, moyenne 120, tiré une fois par année et commun aux épisodes de cette année. Le mode 120 vient de F02 ; les bornes ±25 % sont analystes. Une durée de test de 12 h ne garantit ni une durée cyber ni le profil économique horaire.',
 '', '**SLE = E[D]×E[C] = 47×120 = 5 640 kMAD/épisode ; ALE = '+f(risks['R02']['analytical']['aro_events_per_year'],6)+'×5 640 = '+f(risks['R02']['analytical']['ale_kmad_per_year'],2)+' kMAD/an.**',
 '', 'F01 appli/portail est exclu : aucune perte supplémentaire à celle du cœur démontrée. F03 (300–800 kMAD/incident, mode de travail 500) est conservé dans les entrées mais **aucun supplément n’est ajouté au central**, car F02 inclut des coûts IT. Les variantes 50/100 % d’incrémentalité exigent une ventilation prouvant que ces frais ne sont pas déjà comptés. La durée dégradée est totale : elle ne s’ajoute pas à une seconde durée normale, et aucune ALE R12 autonome ne s’ajoute.',
 '', 'Allocation F03 à 0 % / 50 % / 100 % supplémentaire, autres paramètres centraux : ALE='+ ' / '.join(f(x['analytical']['ale_kmad_per_year'],1) for x in allocation)+' kMAD/an. Il s’agit de calculs analytiques conditionnels, sans preuve d’une addition réelle.',
 '', '## R05 — paiements individuels et campagnes','',
 '**Événement central :** un paiement réellement détourné par changement frauduleux de RIB sur un sinistre légitime. F04 et I02 sont nets ; on ne soustrait pas une seconde récupération et on n’ajoute pas F03 majeur à chacun des paiements.',
 '', '**Historique conservé : 14 cas confirmés, 520 kMAD nets, soit '+f(520/14,2)+' kMAD/cas.** Six cas centre d’appels, cinq mobile, trois inconnus constituent la même population de 14. Le nombre de campagnes n’est pas connu ; 520 n’est pas une SLE, et les 14 cas ne sont pas 14 campagnes établies.',
 '', 'Le comptage conditionnel Poisson est régularisé par un faible prior analyste Gamma(forme 2, taux 0,25 année), moyenne préalable 8 cas/an. Une année relative d’observation de 14 cas donne Gamma(forme 16, taux 1,25 année), **ARO=12,8 cas/an**. Le prior est une convention contestable testée en sensibilité, pas une statistique officielle. La détection incomplète et la non-stationnarité restent des limites.',
 '', 'La moyenne annuelle de gravité μ est triangulaire 25 / (520÷14) / 65 kMAD/cas. Le **mode** est historique ; son espérance future est '+f(risks['R05']['analytical']['sle_kmad_per_case'],2)+'. Ce choix asymétrique permet une évolution de gravité, sans affirmer une tendance observée. Chaque perte conditionnelle est Beta affine sur 15–80 kMAD, concentration 6, paramétrée pour E[Y|μ]=μ. Faute de montants individuels, cette forme et sa variance ne sont pas identifiables dans les données.',
 '', '**SLE = '+f(risks['R05']['analytical']['sle_kmad_per_case'],2)+' kMAD/cas ; ALE = 12,8×'+f(risks['R05']['analytical']['sle_kmad_per_case'],6)+' = '+f(risks['R05']['analytical']['ale_kmad_per_year'],2)+' kMAD/an**, soit '+f(risks['R05']['analytical']['ale_mad_per_year'],0)+' MAD/an. Fréquence et gravité futures sont aléatoires, sans imposer la répétition de 14 cas et 520 kMAD.',
 '', 'La variante campagnes prend une taille géométrique de moyenne 3 cas/campagne et un taux de campagnes égal au taux cas/3. ARO='+f(t('R05','grouped')['analytical']['aro_events_per_year'],3)+' campagnes/an ; SLE='+f(t('R05','grouped')['analytical']['sle_kmad_per_event'],2)+' kMAD/campagne. Leur produit conserve l’ALE='+f(t('R05','grouped')['analytical']['ale_kmad_per_year'],2)+'. C’est une comparaison contrôlée à même espérance de cas, **pas un posterior de campagnes recalibré sur des regroupements observés**.',
 '', '## Jeux bas, central et haut','',
 'Jeux alternatifs cohérents, pas quantiles ni intervalles statistiques. Pour R02, le haut comprend F03 entièrement supplémentaire **seulement sous cette condition de ventilation**. Une ligne haute n’est pas un maximum réel.',
 '', '| Risque | Jeu | SLE (kMAD/événement) | ARO/an | ALE (kMAD/an) |','|---|---|---:|---:|---:|']
for r in ['R02','R05']:
    for name in ['low','central','high']:
        a=risks[r]['cases'][name]
        lines.append('| '+r+' | '+{'low':'Bas','central':'Central','high':'Haut'}[name]+' | '+f(a['sle_kmad_per_event'],1)+' | '+f(a['aro_events_per_year'],3)+' | '+f(a['ale_kmad_per_year'],1)+' |')
lines+=['','Paramètres exacts, sources, justifications et confiance dans [les hypothèses financières](hypotheses_financieres.md) et `data/financial_model_inputs.json`.','',
 '## Concordance analytique et Monte-Carlo','',
 '| Risque | Moyenne moins ALE (kMAD/an) | Écart relatif | Erreur standard numérique de moyenne (kMAD/an) | Écart en erreurs standards |',
 '|---|---:|---:|---:|---:|']
for r in ['R02','R05']:
    s=risks[r]['simulated'];lines.append('| '+r+' | '+f(s['mean_minus_analytical_kmad'],2)+' | '+f(s['relative_mean_difference']*100,3)+' % | '+f(s['mean_monte_carlo_standard_error'],2)+' | '+f(s['difference_in_standard_errors'],2)+' |')
lines+=['','Les écarts de moyenne sont compatibles avec le bruit des tirages ; aucun écart matériel d’espérance inexpliqué. Cette erreur standard décrit la précision numérique de la moyenne simulée **sous le modèle**, pas l’incertitude sur la vérité de ses paramètres. Les formules analytiques intègrent les paramètres annuels communs dans les seconds moments ; elles ne supposent pas toutes les gravités annuelles indépendantes.',
 '', '## Sensibilité et facteurs dominants','',
 'Pour R02, la fréquence non observée du cœur domine l’amplitude d’ALE des plages testées. La reprise dégradée et le coût économique des heures interrompues suivent. Pour R05, le taux des cas et la moyenne annuelle de gravité dominent. Les conclusions dépendent des amplitudes de test choisies, pas d’une part universelle de variance expliquée.',
 '', '| Risque | Facteur | ALE valeur basse (kMAD/an) | ALE centrale | ALE valeur haute |','|---|---|---:|---:|---:|']
for v in oat:lines.append('| '+v['risk_id']+' | '+v['driver']+' | '+f(v['low_ale_kmad'],1)+' | '+f(v['central_ale_kmad'],1)+' | '+f(v['high_ale_kmad'],1)+' |')
c=t('R02','correlated');g=t('R05','grouped');b2=t('R02','base');b5=t('R05','base')
lines+=['','Le stress de dépendance R02 maintient les moyennes marginales de fréquence et de probabilité de reprise dégradée, mais les couple : 25 % d’années stressées, fréquence×2 et q=70 % ; sinon fréquence×2/3 et q=10 %. Son ALE vaut '+f(c['analytical']['ale_kmad_per_year'],0)+' kMAD/an, contre '+f(risks['R02']['analytical']['ale_kmad_per_year'],0)+' au central, car fréquence et gravité sont positivement liées. Sa SLE est pondérée par les événements, pas la moyenne non pondérée des environnements.',
 '', 'À 50 000 tirages par variante, P95 R02 passe de '+f(b2['simulated']['p95'],0)+' à '+f(c['simulated']['p95'],0)+' kMAD sous cette dépendance. Pour R05, le regroupement en campagnes fait passer le P95 de '+f(b5['simulated']['p95'],0)+' à '+f(g['simulated']['p95'],0)+' kMAD, **sans changer l’ALE analytique**. Les petits écarts des autres variantes peuvent être du bruit numérique ; ne pas les surinterpréter.',
 '', 'Treize variantes de queue testent également dispersion des taux, paramètres annuels de gravité, dispersion Beta et support individuel porté à 160 kMAD. Cette dernière variante rappelle que la fourchette indicative 15–80 n’est pas une limite réelle garantie. La concentration Beta change surtout la variance, pas l’espérance conditionnelle.',
 '', '## Graphiques','',
 '![Distribution annuelle](../results/finance/charts/distribution_pertes_annuelles.png)','',
 '![Dépassement annuel](../results/finance/charts/depassement_annuel.png)','',
 '![Sensibilité ALE](../results/finance/charts/sensibilite_ale.png)','',
 '![Sensibilité P95](../results/finance/charts/sensibilite_p95.png)','',
 'Versions SVG modifiables au même emplacement. Histogrammes : toutes les pertes simulées et les années nulles sont incluses, axe vertical logarithmique. Dépassement : P(L>x), la masse à zéro est conservée ; représentation comprimée à environ 2 000 points sélectionnés par risque.',
 '', '## Rapprochement avec le Sprint 3 et limites de décision','',
 'Les indices V×I et leurs seuils ne sont pas convertis en argent et ne sont pas recalibrés pour obtenir une ALE. R02 conserve la probabilité de travail 35 % d’AR02. La durée moyenne financière 47 h remplace le seul repère de gravité 48 h ; le support monte à 168 h via la branche R12, sans garantie sur la queue réelle.',
 '', 'R05 : le modèle de comptage donne P(au moins un cas)≈'+f(risks['R05']['analytical']['annual_probability_at_least_one']*100,4)+' %, au-delà du jugement initial 90 % (borne haute 99 %) d’AR05. **Cette divergence est explicite :** la fréquence générative financière affine l’hypothèse d’occurrence sous stationnarité ; la plage du Sprint3 n’est pas un intervalle statistique. Le niveau V5 reste identique, et les cotations ordinales préliminaires sont conservées comme telles. Le B ordinal de R05 n’est pas une validation des paramètres financiers : qualité financière C pour les deux modèles.',
 '', 'Les événements synthétiques sont limités en durée et gravité individuelle, mais les fréquences annuelles ne sont pas plafonnées. Les supports sont des conventions de calcul, pas des plafonds économiques. Aucune somme d’ALE, de P95 ou de score de portefeuille n’est produite. Le budget de traitement de 2 200 kMAD est distinct d’un seuil d’acceptation des pertes ; une probabilité de le dépasser ne définit pas l’appétence au risque.',
 '', 'À obtenir avant usage décisionnel : fréquence centrale sur plusieurs années, chemins et résultats de reprise propre, profil de coût par heure et ventilation F02/F03, dates/montants nets des14 paiements, rapprochement des campagnes, fraudes non détectées et volumes d’opportunités. La sensibilité ne remplace pas ces preuves. Pas de décision de traitement, ROI, acceptation ou cible résiduelle réalisée au Sprint4.']
write('analysis/quantification_financiere.md','\n'.join(lines)+'\n')

h=['# Hypothèses et entrées financières — Sprint 4','',
 'Source canonique : `data/financial_model_inputs.json`. Les sources financières exactes F01–F09 et les observations P/I restent inchangées. Les paramètres futurs sont des choix d’analystes en confiance C, sauf les conventions/valeurs sources explicitement qualifiées. Les détails ci-dessous ne sont pas des observations supplémentaires.',
 '', '## Seize fiches traçables','']
for a in inputs['assumptions']:
    h += ['### '+a['id']+' — '+a['parameter'],'',
      '**Valeur/plage :** `'+json.dumps(a['value_or_range'],ensure_ascii=False)+'` ; unité : '+a['unit']+'.',
      '**Source :** '+a['source']+'.', '**Raison et limite :** '+a['rationale'],
      '**Confiance :** '+a['confidence']+'. **Sensibilité :** '+a['sensitivity'],'**Statut :** '+a['status']+'.','']
h+=['## Distribution des jeux bas/central/haut','',
 'Les paramètres du central servent à la simulation principale. Les jeux bas/haut sont des scénarios analytiques cohérents ; ils ne sont pas mélangés avec des poids inventés et ne sont pas les quantiles simulés.',
 '', '```json',json.dumps(inputs['cases'],ensure_ascii=False,indent=2),'```','',
 '## Traitement des données source','',
 '- F02 :120 kMAD/h utilisé comme mode du taux effectif, moyenne identique au central ; marge90/150 analyste.',
 '- F03 :300–800 kMAD/événement conservé, mode500 analyste ; fraction additive0 au central, faute de ventilation ; tester0,5/1 seulement comme allocations supplémentaires conditionnelles.',
 '- F04 :15–80 kMAD/cas net ; pas plafond universel50 kMAD de P03.',
 '- I02/F08 :14 cas,520 kMAD nets sur les12 derniers mois relatifs ; dates exactes et regroupements absents.',
 '- F01 :30 kMAD/h du canal exclu du cœur faute d’incrémentalité ; I03 reste3 h/45 kMAD historique.',
 '- F05 :50–150 **MAD**/dossier non utilisé : pas d’exfiltration présumée ni de dénominateur documentaire inventé.',
 '- F06 :2 200 kMAD de budget traitement, pas plafond de perte ; catalogue3 670 kMAD non sélectionné.',
 '', 'Toutes les sources sont le cas pédagogique, non un jeu de sinistres auditables indépendamment. Aucune inflation, franchise, couverture d’assurance cyber, récupération additionnelle, pénalité ou fiscalité n’est ajoutée.']
write('analysis/hypotheses_financieres.md','\n'.join(h)+'\n')

runtime=results['metadata']['python_version'].split()[0]
readme=f'''# Modèles financiers reproductibles — Sprint 4

Lire d’abord [les résultats](../analysis/quantification_financiere.md) et [les hypothèses](../analysis/hypotheses_financieres.md). Entrées uniques : `data/financial_model_inputs.json`. Horizon :01/12/2026–30/11/2027 ; unité monétaire kMAD, conversion×1 000 vers MAD.

## Exécution

Depuis `kawkab-cyber-risk/`, Python **{runtime}** utilisé pour les résultats livrés :

```powershell
python -X utf8 models/financial_models.py
```

Le moteur de calcul n’utilise **que la bibliothèque standard Python** : random, math, statistics, json et gzip. Ni NumPy ni Matplotlib ne déterminent les tirages. Les flux pseudo-aléatoires distincts sont définis dans les deux fonctions `simulate_*` ; graines centrales R02=20261218 et R05=20261219. 200 000 tirages annuels pour chaque modèle ;13 variantes de50 000 tirages, graine20261300. Changer la graine ou le nombre de tirages change les résultats ; conserver la version Python pour une reproduction binaire.

Pour les quatre graphiques scientifiques PNG/SVG :

```powershell
python -m pip install --target .tools/sprint4_plot -r models/requirements-plots.txt
python -X utf8 models/plot_financial_results.py
```

Les versions effectivement utilisées et toutes les dépendances sont figées dans `requirements-plots.txt` et `results/finance/plot_environment.json`. Installation locale au projet ; le script prépare son chemin d’import. Matplotlib utilise Agg, sans navigateur. Une régénération n’atteste jamais une inspection visuelle ; revoir les PNG si leurs empreintes changent.

Pour reconstruire les documents et le suivi puis vérifier :

```powershell
python -X utf8 analysis/build_financial_report.py
python -X utf8 analysis/update_sprint4_tracking.py
python -X utf8 analysis/validate_sprint4.py
```

Le validateur **relance réellement le modèle complet** avec les mêmes graines dans `results/finance/reproduction/`, puis compare les huit fichiers numériques octet par octet et contrôle les unités, sources, formules, statistiques, supports, variantes et champs financiers. Les résultats sont conservés dans `results/validation_sprint4.*`.

Pour un rejeu manuel isolé :

```powershell
python -X utf8 models/financial_models.py --output results/finance/reproduction_manuelle
```

`prepare_sprint4_inputs.py` ne réinitialise pas un fichier d’entrées existant. Pour modifier une hypothèse, éditer le JSON canonique, relancer le moteur puis graphiques/documents/suivi/validation. Les preuves de revue visuelle et les résultats doivent correspondre aux nouveaux fichiers. Rejouer le Sprint3 seul remet ses suivis historiques ; réappliquer alors le Sprint4.

## Équations et distribution

R02 : lambda~Gamma(k=4,échelle θ), N|lambda~Poisson(lambda). θ=(1−p)^(-1/k)−1 sur un an, p=0,35. Le coût horaire C et q de reprise dégradée sont annuels communs. Pour chaque événement, B|q~Bernoulli(q), D~Tri(12,24,48) si B=0 sinon Tri(48,96,168). Y=C×D+a×R avec a=0 central et R~Tri(300,500,800). D est une durée totale, pas une durée à ajouter. E[D]=47 h ; SLE=5 640 kMAD ; ARO=0,4548353 ; ALE=2 565,2711 kMAD/an.

R05 : a priori lambda~Gamma(forme2,taux0,25 année), puis14 cas/1 an donnent Gamma(forme16,taux1,25 année). Les Gamma sont paramétrées explicitement en **échelle** dans `random.gammavariate`; pour R05 l’échelle vaut1/taux=0,8. N|lambda~Poisson(lambda). Mu~Tri(25,520/14,65) une fois par an ; chaque Y|mu=15+65×Beta(6×(mu−15)/65,6×(80−mu)/65). SLE=E[mu]=42,380952 kMAD/cas ; ARO=12,8 cas/an ; ALE=542,476190 kMAD/an. Un mode historique n’impose pas la moyenne future.

Les tirages annuels de lambda et mu (ou q et C) sont indépendants au central, mais les événements d’une année partagent leurs paramètres annuels. Fréquence Gamma et gravités ne sont donc pas remplacées par leurs seules valeurs moyennes dans la simulation. Les variantes testent les dépendances ignorées.

ALE=E[ΣY]. Au central, elle vaut E[lambda]×E[Y]. Avec une dépendance entre fréquence et gravité, utiliser E[lambda×m], où m est la gravité moyenne conditionnelle ; une SLE utilisée dans SLE×ARO doit être pondérée par les événements. Le stress R02 utilise un état annuel commun et préserve les moyennes marginales tout en changeant leur covariance.

Pour contrôler la variance annuelle, si lambda est indépendant du bloc annuel de gravité :

```
E[L²] = E[lambda] E[Y²] + E[lambda²] E[m²]
Var(L) = E[L²] − ALE²
```

Les seconds moments triangulaires et Beta sont intégrés analytiquement ; pour le stress dépendant, sommer ces expressions conditionnellement aux deux environnements. Pour une campagne de taille géométrique K (support1,2,…, moyenne g=3) : E[K(K−1)]=2g(g−1) et E[S²]=gE[Y²]+2g(g−1)E[mu²]. Le taux des campagnes vaut le taux cas/g.

Quantiles : type7 par interpolation sur l’échantillon annuel trié, h=(n−1)p. P95 n’est ni pire cas, ni plafond, ni intervalle de confiance. L’erreur standard de Monte-Carlo de la moyenne est s/√n ; elle ne mesure pas la validité du modèle. Aucune borne d’incertitude empirique des paramètres n’est prétendue.

## Supports, dépendances et limites

Les triangulaires et Beta ont les supports indiqués dans les entrées ; aucune troncature supplémentaire n’est cachée. Gamma et Poisson sont non plafonnées ; le nombre annuel peut dépasser1 et aucune perte annuelle maximale réelle n’est affirmée. Les durées sont de12–168 h au central, sans garantie de reprise ni d’exhaustivité de queue ; des pannes plus longues sont possibles dans le monde réel. La somme de durées par année est contrôlée dans les tirages livrés ; le modèle ne simule pas les dates ni les chevauchements calendaires, hypothèse rare-événement à tester pour un horizon/fréquence différents.

Le comptage Poisson utilise une somme de petits taux<=20 pour éviter les problèmes numériques, **sans tronquer** le taux total. La géométrique des campagnes est sur1,2,…, sans plafond. Les périodes de coûts sont linéaires et le profil économique horaire est inconnu ; une sensibilité de charge50 % est fournie.

Pas de coût canal ajouté au coût cœur, pas de perte R12 autonome, pas de F03 par cas fraude, pas de donnée volée ni pénalité inventée. Les valeurs hautes d’allocation F03 sont conditionnelles à la preuve de coûts supplémentaires. Les deux risques sont présentés séparément ; aucune hypothèse de dépendance inter-risques ou de total de portefeuille n’est fournie.

## Fichiers

- `annual_samples_R02.json.gz` :200 000 pertes annuelles, nombres d’épisodes, heures et épisodes dégradés ; gzip déterministe, mtime0.
- `annual_samples_R05.json.gz` :200 000 pertes annuelles et nombres de cas/événements.
- `R02_results.json`, `R05_results.json` : équations intégrées, statistiques et jeux bas/central/haut.
- `model_results.json` : synthèse et empreintes des entrées/script, environnement de calcul.
- `sensitivity_ale.json` : dix facteurs un à un, valeurs testées et ALE.
- `sensitivity_tail.json` : treize variantes, configuration, graines, analytique, simulation et empreinte de l’échantillon.
- `chart_data.json` : environ2 000 points de CDF exacte aux abscisses sélectionnées, masse nulle préservée ; histogrammes issus des échantillons complets.
- `charts/` : quatre PNG/SVG ; `charts_manifest.json` pour empreintes ; revue visuelle séparée après affichage.

Les décimales des fichiers servent au contrôle de calcul, pas à exprimer une certitude financière. La sélection de mesures, leur retour sur investissement et la cible résiduelle restent hors Sprint4.
'''
write('models/README.md',readme)
print('Rapport financier, hypothèses détaillées et instructions de reproduction produits depuis les résultats.')
