# Hypothèses et entrées financières — Sprint 4

Source canonique : `data/financial_model_inputs.json`. Les sources financières exactes F01–F09 et les observations P/I restent inchangées. Les paramètres futurs sont des choix d’analystes en confiance C, sauf les conventions/valeurs sources explicitement qualifiées. Les détails ci-dessous ne sont pas des observations supplémentaires.

## Seize fiches traçables

### AF01 — Unité et horizon

**Valeur/plage :** `"1 an ;1 kMAD=1 000 MAD"` ; unité : année ; MAD/kMAD.
**Source :** H15 ; F01–F09 ; arrêté30/11/2026.
**Raison et limite :** Pertes nettes annuelles du01/12/2026 au30/11/2027 ; historique relatif12 mois, dates exactes absentes.
**Confiance :** B. **Sensibilité :** Données historiques tronquées ou horizon modifié imposent recalibration.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF02 — Fréquence R02

**Valeur/plage :** `{"p_low": 0.1, "p_central": 0.35, "p_high": 0.7, "shape": 4}` ; unité : probabilité annuelle ; forme Gamma.
**Source :** AR02 ; I01 analogie limitée, aucune fréquence cœur observée.
**Raison et limite :** Conserver35 % annuel central du Sprint3 ; taux moyen dérivé exactement pour Gamma-Poisson. Shape4=CV50 % de croyance, non donnée.
**Confiance :** C. **Sensibilité :** OAT probabilité10/70 % ; dispersion shape1/16 à moyenne constante.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF03 — Durée normale R02

**Valeur/plage :** `[12, 24, 48]` ; unité : heures/épisode.
**Source :** P13 test ordinaire12 h ; P14 ; AR02.
**Raison et limite :** Triangulaire synthétique, moyenne28 h ;12 h ne vaut pas garantie de retour cyber.
**Confiance :** C. **Sensibilité :** OAT durée normale jeux12/18/36 et24/48/72.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF04 — Reprise dégradée conditionnelle

**Valeur/plage :** `{"mean": 0.25, "beta_shape": [2, 6], "low": 0.1, "high": 0.5}` ; unité : probabilité par épisode R02.
**Source :** P11–P13 ; AR12.
**Raison et limite :** Branche R12 conditionnelle au R02, sans égaler sa probabilité annuelle globale ; Beta exprime ignorance partagée dans l’année.
**Confiance :** C. **Sensibilité :** OAT q10/50 % ; dépendance positive fréquence/reprise testée.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF05 — Durée totale dégradée R02

**Valeur/plage :** `[48, 96, 168]` ; unité : heures/épisode.
**Source :** P12/P13 ; AR02 et AR12.
**Raison et limite :** Durée totale, jamais ajoutée à la durée normale ; extension du cas haut96 h Sprint3 vers branche168 h déjà documentée R12.
**Confiance :** C. **Sensibilité :** OAT jeux36/60/96 et72/120/168 ; aucune borne réelle garantie.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF06 — Taux de coût effectif du cœur

**Valeur/plage :** `[90, 120, 150]` ; unité : kMAD/heure.
**Source :** F02 slide9 =120 kMAD/h.
**Raison et limite :** Mode fourni ; marge analyste±25 % pour coût et charge, tirage annuel commun ; aucune perte canal ajoutée.
**Confiance :** C. **Sensibilité :** OAT90/150 ; stress profil de charge50 % du taux central.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF07 — Frais de réponse et allocation

**Valeur/plage :** `{"F03": [300, 500, 800], "fraction_incremental_central": 0, "fraction_range": [0, 1]}` ; unité : kMAD/épisode ; fraction.
**Source :** F03 ; F02 inclut IT ; H08.
**Raison et limite :** Tout F03 est exclu du supplément central sans ventilation ; variantes50/100 % ne deviennent additives que si réellement supplémentaires.
**Confiance :** C. **Sensibilité :** OAT fraction0/1 ; haut conditionnel explicitement séparé.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF08 — Fréquence de cas fraude

**Valeur/plage :** `{"prior": [2, 0.25], "observed": [14, 1], "posterior": [16, 1.25], "mean": 12.8, "case_low_high": [8, 21]}` ; unité : cas/an ; paramètre taux en années.
**Source :** I02/F08 slide8 ; prior et scénarios analystes.
**Raison et limite :** Une année ne fixe pas fréquence future ; faible prior équivalent0,25 année ; hypothèse de comptage Poisson conditionnel, campagnes inconnues.
**Confiance :** C. **Sensibilité :** OAT taux8/21 ; prior sans régularisation14 ; dispersion et regroupement testés.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF09 — Bornes de perte nette individuelle

**Valeur/plage :** `[15, 80]` ; unité : kMAD/cas.
**Source :** F04 slide9 ; P03 seuil50 distinct.
**Raison et limite :** Bornes supposées du modèle central, pas maximum réel ;15–80 ne permet pas de déduire la forme des pertes.
**Confiance :** C. **Sensibilité :** Variante borne haute160, moyenne annuelle maintenue, effet de queue.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF10 — Moyenne annuelle de gravité fraude

**Valeur/plage :** `[25, 37.142857142857146, 65]` ; unité : kMAD/cas.
**Source :** I02 :520/14 ; fourchette F04 ; bornes annuelles analystes.
**Raison et limite :** Mode historique37,14 ; distribution asymétrique autorise dérive, moyenne future42,38 ; pas de tendance observée affirmée.
**Confiance :** C. **Sensibilité :** OAT triangle20/25/35 et40/55/70 ; variante sans variabilité annuelle.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF11 — Dispersion conditionnelle des cas

**Valeur/plage :** `6` ; unité : concentration Beta.
**Source :** AF09/AF10 ; choix analyste.
**Raison et limite :** Aucun montant individuel fourni ; impossible de déduire la variance des seuls14 et520.
**Confiance :** C. **Sensibilité :** Sensibilité concentration2/20 ; moyenne inchangée, P95 variable.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF12 — Dépendances annuelles

**Valeur/plage :** `"Paramètres communs par an ; taux/gravité indépendants au central"` ; unité : structure.
**Source :** Absence de séries détaillées ; hypothèse analyste.
**Raison et limite :** Définit précisément ce qui est indépendant ; ne présume pas indépendance des R02/R05 au niveau portefeuille.
**Confiance :** C. **Sensibilité :** R02 stress25 % des années : fréquence×2 et q70 %, sinon fréquence×2/3 et q10 %, moyennes marginales conservées.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF13 — Campagnes fraude alternatives

**Valeur/plage :** `{"mean_cases": 3, "geometric_p": 0.3333333333333333}` ; unité : cas/campagne.
**Source :** Regroupements absents de I02 ; choix analyste.
**Raison et limite :** Sensibilité de regroupement, pas estimation du nombre historique de campagnes ; même espérance de cas et de perte annuelle.
**Confiance :** C. **Sensibilité :** Comparer P95 cas indépendants/campagnes ; ARO et SLE doivent utiliser la même unité.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF14 — Simulation

**Valeur/plage :** `{"annual_trials": 200000, "variant_trials": 50000, "seeds": [20261218, 20261219]}` ; unité : années fictives ; graine.
**Source :** Choix reproductible analyste.
**Raison et limite :** Assez de tirages pour comparer espérance analytique et simulation ; pas200 000 années réelles observées.
**Confiance :** B. **Sensibilité :** Rejeu exact des deux simulations centrales ; erreur standard de Monte-Carlo affichée.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF15 — Temps et extrapolation de coût

**Valeur/plage :** `"Coût horaire constant sur les heures modélisées ; pas de profil horaire fourni"` ; unité : convention.
**Source :** F02 ; horaires manquants H02.
**Raison et limite :** Coûts nets linéaires simplifiés ;12 h de test ne calibre pas la distribution ni la charge nocturne.
**Confiance :** C. **Sensibilité :** Profil50 % en OAT ; amplitude vraie, saisonnalité et longue panne restent ouvertes.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

### AF16 — Exclusions et plafonds

**Valeur/plage :** `"Aucune pénalité/exfiltration ; aucune somme portefeuille"` ; unité : règle.
**Source :** Brief ; frontières Sprint3.
**Raison et limite :** Bornes sur gravité individuelle synthétique ; fréquence annuelle non plafonnée, pas maximum annuel garanti.
**Confiance :** C. **Sensibilité :** P95 n’est ni pire cas, ni plafond, ni intervalle de confiance ; longue queue hors support peut exister.
**Statut :** Hypothèse de modèle à confirmer ; aucune acceptation.

## Distribution des jeux bas/central/haut

Les paramètres du central servent à la simulation principale. Les jeux bas/haut sont des scénarios analytiques cohérents ; ils ne sont pas mélangés avec des poids inventés et ne sont pas les quantiles simulés.

```json
{
  "definition": "Bas/central/haut sont des jeux cohérents alternatifs, pas P5/P50/P95 ni intervalles de confiance.",
  "R02": {
    "low": {
      "p_at_least_one": 0.1,
      "hourly_cost_kmad": [
        90,
        90,
        90
      ],
      "q_mean": 0.1,
      "normal_duration_hours": [
        12,
        18,
        36
      ],
      "degraded_duration_hours": [
        36,
        60,
        96
      ],
      "incremental_response_fraction": 0.0
    },
    "central": {},
    "high": {
      "p_at_least_one": 0.7,
      "hourly_cost_kmad": [
        150,
        150,
        150
      ],
      "q_mean": 0.5,
      "normal_duration_hours": [
        24,
        48,
        72
      ],
      "degraded_duration_hours": [
        72,
        120,
        168
      ],
      "incremental_response_fraction": 1.0
    }
  },
  "R05": {
    "low": {
      "annual_case_rate_mean": 8.0,
      "annual_mean_severity_kmad": [
        20,
        25,
        35
      ]
    },
    "central": {},
    "high": {
      "annual_case_rate_mean": 21.0,
      "annual_mean_severity_kmad": [
        40,
        55,
        70
      ]
    }
  },
  "high_R02_caveat": "Ajout de F03 seulement si entièrement supplémentaire à F02 : variante conditionnelle, pas fait démontré ni montant à réserver automatiquement."
}
```

## Traitement des données source

- F02 :120 kMAD/h utilisé comme mode du taux effectif, moyenne identique au central ; marge90/150 analyste.
- F03 :300–800 kMAD/événement conservé, mode500 analyste ; fraction additive0 au central, faute de ventilation ; tester0,5/1 seulement comme allocations supplémentaires conditionnelles.
- F04 :15–80 kMAD/cas net ; pas plafond universel50 kMAD de P03.
- I02/F08 :14 cas,520 kMAD nets sur les12 derniers mois relatifs ; dates exactes et regroupements absents.
- F01 :30 kMAD/h du canal exclu du cœur faute d’incrémentalité ; I03 reste3 h/45 kMAD historique.
- F05 :50–150 **MAD**/dossier non utilisé : pas d’exfiltration présumée ni de dénominateur documentaire inventé.
- F06 :2 200 kMAD de budget traitement, pas plafond de perte ; catalogue3 670 kMAD non sélectionné.

Toutes les sources sont le cas pédagogique, non un jeu de sinistres auditables indépendamment. Aucune inflation, franchise, couverture d’assurance cyber, récupération additionnelle, pénalité ou fiscalité n’est ajoutée.
