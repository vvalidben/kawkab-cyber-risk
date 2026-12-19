# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté des faits/droit : **30 novembre 2026**. Horizon : **01/12/2026–30/11/2027**.

## Statut courant

**Sprint3 achevé : 12 scénarios R01–R12, inhérent et actuel cotés, registres lisibles et machine, contrôles, matrices et sélection financière produits.** **68/68 contrôles réussis.**

Il s’agit d’une appréciation préliminaire proposée par les consultants : probabilités et gravités futures sous hypothèses explicites, non d’une validation par Kawkab. Aucune acceptation signée, aucun résiduel cible coté, aucun modèle SLE/ARO/ALE ou Monte-Carlo exécuté, aucun traitement sélectionné/budgété et aucune présentation finale produite.

Les Sprints1/2 sont préservés : 21 slides,15 constatsP,5 incidents/signauxI,12 mesures candidates (3 670 kMAD), budget2 200 kMAD ; six services, actifs/dépendances, douze obligations et quatre branches conditionnelles, critères et acceptation v1. Les contrôles historiques étaient36/36 puis38/38. Les copies antérieures se trouvent dans `results/historique/avant_sprint1/`, `avant_sprint2/` et `avant_sprint3/`. Les anciens validateurs gardent leurs hypothèses de sprint et ne sont pas le contrôle courant.

## Livrables Sprint3

| Fichier | Contenu |
|---|---|
| analysis/registre_risques.md | Douze fiches complètes, chaînes causales, actifs, propriétaires proposés, preuves, V/I/S distincts et écarts |
| data/risk_register.json | Source structurée des12 scénarios et24 états ; bornes, six impacts, confiance, circuit, cible vide |
| analysis/registre_controles_existants.md ; data/existing_controls.json | 17 contrôles/activités, portée, preuve d’opération, efficacité démontrée, limites et crédit |
| analysis/tracabilite_risques.md ; data/risk_traceability.json | Toutes les15 P et5 I reliées ; couverture des thèmes et règles anti-double-compte |
| analysis/matrices_risques.md ; results/risk_matrices.json | Deux matrices centrales5×5 aux mêmes critères |
| results/matrice_inherent.svg/.png ; matrice_current.svg/.png | Versions visuelles des matrices, modifiables enSVG |
| results/matrices_visual_review.json | Empreintes des deux PNG réellement inspectés ; la génération seule ne vaut pas inspection |
| analysis/synthese_appreciation.md | Classement ordinal, priorités droit/dépendances, porte de qualité et collecte à demander |
| analysis/selection_quantification.md ; data/financial_risk_selection.json | SélectionR02/R05, motifs, données/manques et alternatives ; pas les modèles |
| data/risk_assumptions.json ; analysis/registre_hypotheses.md | AR01–AR12 etH26–H31, cas de travail non validés |
| analysis/journal_decisions.md | D28–D35 ajoutées sans effacer les décisions antérieures |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md | 47 exigences, états partiels conservés pour finance/cible/traitement/deck |
| results/validation_sprint3.json/.md | Vérification documentaire et calculatoire, sans certification de probabilités ni conformité |
| results/sprint3_input_manifest.json | Empreintes des entrées immuables utilisées |

## Résultats et décisions importantes

1. **Critères figés avant cotation.** Échelles1–5, six dimensions et maximum, indiceV×I ; bandes brutes1–4/5–9/10–15/16–25. I4 impose au moinsÉlevé ; I5Critique. Confiance sans multiplicateur ; borne haute pour le circuit. Paramètres comparés à la copie Sprint2, sans modification opportuniste.
2. **Actuel central : quatre Critiques, huit Élevés.** CritiquesR06/R12/R02/R04 ; ordre par bande, score, urgence de vérification juridique, dépendance, ID. Ce classement ordinal n’est ni une ALE ni un ordre monétaire. Dix bornes hautes sontCritiques ; R05/R10 restentÉlevées.
3. **Contrôles reconnus avec leurs limites.** EDR partiel, MFA VPN, SOC24/7, correction d’espace GED, tests et réplication décrits. Deux crédits de jugement révisables seulement : mot de passeR01V5→V4 ; espace corrigéR07V4→V3. Aucun effet mesuré ou gouvernance générale cloud affirmé ; I inchangé. Tous les autres écarts nuls sont justifiés par absence de preuve d’effet sur la chaîne.
4. **Qualité : onzeC, unB (R05).** Les plages prospectives AR ne sont pas des intervalles statistiques ; aucuneA. Valider avec propriétaires avant usage décisionnel. EnC, pas d’acceptation ordinaire. Si une hypothèse déterminante ne peut être validée ou bornée, rendre le score concerné indéterminé et suspendre la décision.
5. **Frontières.** DétectionP09 transverse, pas une perte autonome ; R12 branche de reprise deR02/R04/R11, pas exposition financière additionnable. R05RIB distinct deR10 faux sinistre ; un paiement ne peut donner deux pertes. Dédupliquer personnes/frais et ne pas additionner canal30/h et cœur120/h pour les mêmes opérations.
6. **Finance future : R02 etR05.** Cœur matériel + coûts disponibles ;14 paiements confirmés + plage de pertes unitaires. I01 n’est pas incident central ; I02520 kMAD est total de14cas, pas SLE ; I0345 kMAD reste l’observé pour3h. Pas de fréquence fraude issue des1 900 signalements.
7. **Droit maintenu.** Obligation applicable impérative confirmée non satisfaite = régularisation, jamais acceptation par score. R08 flux étranger juridiquement non résolu ; absence de pièceP10 n’est pas violation démontrée. JC01–JC04 restent conditionnelles ; pas de RGPD automatique pour cloudEU, pas de règle72h ou amende inventée. Sources officielles précises du Sprint2 conservées, aucune nouvelle recherche ou certification juridique prétendue au Sprint3.
8. **Autorités proposées seulement.** Propriétaire métier/DSI/RSSI séparés, DG/Conseil sous délégation selon cadre v1 et borne haute ; consultants proposent. Pas de signatures ni consultation effectivement réalisées.

## Sources et limites maintenues

PowerPoint conservé : `sources/Kawkab_Assurances_Enonce_EMSI.pptx`, SHA-256 `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`.

Les schémas04/12 ont été inspectés au Sprint1 dans des vues de formesOOXML ; aucun rendu natifPowerPoint certifié. Les six pages de l’instructionACAPS avaient été affichées au Sprint2, avec empreintes. SixPDF juridiques archivés ; trois téléchargementsDGSSI avaient échoué à la validationTLS, textes néanmoins lus via web officiel. Les limites de consolidation/version/dates opposables du registre juridique restent valables.

Les rapports techniques détaillés, logs et contrats ne sont pas joints. À obtenir : CVE/exposition, droits éditeur, retestAPI, personnes distinctes et données santé, pays/flux et voieCNDP, preuves d’immutabilité et restauration propre isolée, performance des sondages photo, dates/montants des14 paiements, tolérancesGED/mobile et modes dégradés. Aucun nom de fournisseur, titulaire de fonction, horaire d’ouverture ou mode dégradé efficace n’est inventé. Les besoinsP14 et C/I/D1–3 ne sont pas des contrôles.

## Vérification et reproduction

Contrôle courant : `python -X utf8 analysis/validate_sprint3.py`. Lire `results/validation_sprint3.md` pour le détail et les limites. Les formules, frontières, transcriptions, liens, placements et seuils sont vérifiés ; pas la vérité empirique des probabilités ni une décision juridique indépendante. Les matrices PNG sont inspectées séparément et leur revue est liée aux empreintes ; une régénération modifiée invalide cette revue.

Séquence Sprint3 depuis l’état Sprint2 préservé : `build_existing_controls.py`, `build_risk_register.py`, `render_risk_matrices.ps1` (facultatif pour recalculs mais nécessaire aux PNG), inspection si images changées, `update_sprint3_tracking.py`, `validate_sprint3.py`. Le README contient les commandes. Ne pas rejouer un ancien validateur comme s’il couvrait le suivi courant augmenté.

## Prochain sprint — attendre la consigne

**Sprint4 proposé : quantification financière deR02/R05**, SLE/ARO/ALE reproductibles puis simulation selon la demande suivante. Clarifier les unités, hypothèses et dépendances avant calcul ; brancherR12 dans la gravité deR02 et éviter les pertes partagées. Ne pas commencer modèles, traitements, cibles ou présentation sur la seule base du Sprint3.
