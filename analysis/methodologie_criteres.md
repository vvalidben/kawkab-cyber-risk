# Méthodologie et critères d’appréciation — version 1.0

18 décembre 2026. **Critères établis avant toute cotation R01–R12.** Les seuils, règles de combinaison et bornes ci-dessous sont des choix d’analyste H17–H21 proposés à l’adoption. Ils ne sont pas prescrits numériquement par un référentiel ou par la loi.

## Une seule démarche

Le processus du cas suit ISO/IEC 27005:2022 : contexte, identification, analyse, évaluation, traitement et acceptation, avec communication/consultation et surveillance/revue transversales. La fiche publique ISO confirme le guide, édition 4 d’octobre 2022 ; le texte payant n’a pas été consulté. [Fiche ISO](https://www.iso.org/standard/80585.html).

NIST SP 800-30 Rev. 1, publication de septembre 2012, soutient l’appréciation : source de menace, événement, vulnérabilité/condition, conséquence, vraisemblance et incertitude. Il n’ouvre pas une seconde étude et ne devient pas une obligation marocaine. [NIST](https://csrc.nist.gov/pubs/sp/800/30/r1/final).

## Unité et horizon

La vraisemblance concerne **au moins une réalisation avec la conséquence métier décrite pendant les douze mois du 01/12/2026 au 30/11/2027**. Une tentative, une alerte, une exposition et un détournement confirmé sont quatre observations différentes. Chaque scénario fixera avant analyse son périmètre, sa population et son unité d’épisode : incident d’arrêt, détournement ou campagne délimitée. La même unité doit servir aux trois états et aux calculs financiers ; aucun total annuel de fraudes ne devient implicitement la perte d’un cas.

Le coût d’impact est **par épisode défini**, pas l’ALE. Les fréquences annuelles relèvent du modèle séparé. Si une conversion ARO→probabilité est utile, `p = 1 − exp(−ARO)` n’est admissible que sous une hypothèse de comptage de Poisson explicitement justifiée ; ni l’ARO ni le nombre d’alertes ne valent directement un niveau V.

## Vraisemblance V, de 1 à 5

| V | Sens | Probabilité d’au moins une réalisation en douze mois |
|---|---|---|
| 1 | Très peu vraisemblable | 0 % ≤ p < 5 % |
| 2 | Peu vraisemblable | 5 % ≤ p < 20 % |
| 3 | Plausible | 20 % ≤ p < 50 % |
| 4 | Vraisemblable | 50 % ≤ p < 80 % |
| 5 | Très vraisemblable | 80 % ≤ p ≤ 100 % |

Une borne exacte appartient à la tranche supérieure. Les pourcentages ne sont pas des fréquences mesurées par défaut : s’ils sont estimés, indiquer basse/centrale/haute, fondement et confiance. L’absence d’incident connu ne prouve pas V1. Une activité d’attaque forte n’implique pas que la conséquence métier se réalise. Évaluer l’exposition, les capacités et intentions de menace, les conditions d’exploitation, les barrières démontrées et leur couverture ; ne pas multiplier arbitrairement des probabilités mal étayées.

## Impact I : six dimensions, cinq niveaux

Les dimensions sont évaluées **conditionnellement à la réalisation**, sans inclure une seconde fois sa probabilité. Pour chacune, appliquer le plus haut critère atteint. Les nombres et durées sont des conventions H18. « Sensible » au sens de la grille de confidentialité est une notion de gravité méthodologique ; elle ne remplace pas la définition légale de la loi 09-08.

### Opérations

Pour chaque service, calculer `r = durée d’interruption de service / interruption maximale déclarée ou validée`. Si plusieurs services sont touchés, retenir le niveau le plus élevé, sans additionner les durées simultanées. La durée est une durée de service réellement indisponible dans le scénario ; une bascule technique n’est pas automatiquement la reprise métier.

| Niveau | Rapport r | Valeur de repli si aucune tolérance service n’est disponible |
|---|---|---|
| 1 | 0 ≤ r ≤ 0,10 | 0 à 1 h incluse |
| 2 | 0,10 < r ≤ 0,50 | Plus de 1 h à 4 h incluses |
| 3 | 0,50 < r ≤ 1 | Plus de 4 h à 8 h incluses |
| 4 | 1 < r ≤ 2 | Plus de 8 h à 24 h incluses |
| 5 | r > 2 | Plus de 24 h |

La grille de repli est **provisoire**, avec confiance C sur cette dimension jusqu’à validation métier ; elle ne devient pas une tolérance contractuelle. Une conséquence crédible de mise en danger grave d’une personne ou d’impossibilité systémique de servir les prestations urgentes impose le niveau 5, quel que soit le rapport. Cette règle ne signifie pas qu’un tel dommage est établi dans le cas. P14 donne les références 8/24/48 h des trois services ; le registre garde leur statut déclaré.

### Finances

Perte nette par épisode, en **kMAD**, comprenant les coûts justifiés sans chevauchement. Le seuil est comparé avant arrondi. Aucun coût nul n’est imputé à un montant inconnu.

| Niveau | Perte nette L (kMAD) | Équivalent MAD |
|---|---|---|
| 1 | 0 ≤ L < 100 | Moins de 100 000 |
| 2 | 100 ≤ L < 500 | 100 000 à moins de 500 000 |
| 3 | 500 ≤ L < 1 500 | 500 000 à moins de 1 500 000 |
| 4 | 1 500 ≤ L < 5 000 | 1 500 000 à moins de 5 000 000 |
| 5 | L ≥ 5 000 | Au moins 5 000 000 |

Les pertes appli/portail et cœur ne s’additionnent pas pour les mêmes heures et impacts. Décomposer réponse à incident et coûts IT d’arrêt pour identifier les recouvrements. Aucune amende n’est présumée. Les effets réputationnels ne sont monétisés que si une base spécifique le permet. Le score ordinal n’est jamais converti en MAD.

### Confidentialité et vie privée

Compter les **personnes distinctes affectées**, pas les documents ou contrats. Une personne présente dans les deux catégories est affectée à la catégorie la plus grave et n’est pas recomptée dans l’autre. Pour cette grille, les données à gravité accrue sont notamment données de santé, secrets d’authentification et combinaisons d’identité permettant un détournement de paiement ; cette catégorie méthodologique est plus large que les données sensibles de l’article 1 de la loi 09-08.

| Niveau | Données ordinaires | Données à gravité accrue |
|---|---|---|
| 1 | Jusqu’à 10 personnes | Aucune |
| 2 | 11 à 100 personnes | 1 à 10 personnes |
| 3 | 101 à 1 000 personnes | 11 à 100 personnes |
| 4 | 1 001 à 100 000 personnes | 101 à 10 000 personnes |
| 5 | Plus de 100 000 personnes | Plus de 10 000 personnes |

Un préjudice individuel grave et durable crédible impose 5. Une exposition publique non consultée peut justifier une gravité **potentielle** : préciser le caractère potentiel et l’incertitude ; ne pas déclarer une exfiltration ou une consultation prouvée. Si le nombre ou la nature des données sont inconnus, documenter un intervalle et l’hypothèse de population ; ne pas choisir une tranche en assimilant documents et assurés.

### Intégrité et fraude

| Niveau | Critère conditionnel de gravité |
|---|---|
| 1 | Jusqu’à 10 enregistrements erronés, identifiables et réversibles avant effet métier |
| 2 | 11 à 100 enregistrements réversibles, sans règlement erroné exécuté |
| 3 | 101 à 1 000 enregistrements, ou règlement non autorisé isolé avec rapprochement possible |
| 4 | 1 001 à 100 000 enregistrements, ou détournements multiples liés à un même épisode, ou rapprochement d’un lot non fiable |
| 5 | Plus de 100 000 enregistrements, ou corruption systémique empêchant de reconstituer de manière fiable les droits et opérations |

Le critère le plus sévère prime. La perte monétaire figure aussi dans la dimension financière, mais les deux notes ne sont pas additionnées. Un signal antifraude non confirmé ne vaut ni paiement détourné ni altération établie.

### Droit et conformité

| Niveau | Conséquence juridique conditionnelle |
|---|---|
| 1 | Écart limité à une règle interne sans obligation juridique identifiée affectée |
| 2 | Défaut documentaire/formel limité, nécessitant régularisation sans restriction du service |
| 3 | Atteinte substantielle à une obligation applicable ou aux droits, nécessitant remédiation formalisée |
| 4 | Conséquence de contrôle ou injonction contraignant matériellement l’organisation ou une activité importante |
| 5 | Conséquence de suspension/retrait ou décision rendant impossible un service critique, à justifier par un texte et les hypothèses du scénario |

Ne pas inventer une sanction ou annoncer une procédure certaine. Une autorisation non retrouvée est une **question de preuve**, pas un manquement démontré ni un score juridique automatique. L’existence et l’applicabilité de l’obligation sont traitées séparément dans le registre juridique. Une obligation impérative réellement non respectée interdit l’acceptation de cette situation, même avec un niveau numérique faible.

### Réputation

| Niveau | Étendue et persistance du dommage envisagé |
|---|---|
| 1 | Sujet contenu en interne, pas de diffusion externe |
| 2 | Plaintes ou information externe confinées à un groupe limité, sans diffusion large, résolues en sept jours au plus |
| 3 | Défiance visible auprès d’un canal ou d’une communauté d’assurés, ou diffusion régionale, jusqu’à 30 jours |
| 4 | Diffusion nationale ou retrait d’un partenaire important, ou défiance large de plus de 30 à 90 jours |
| 5 | Défiance durable au-delà de 90 jours avec départs massifs/ruptures menaçant les services ou la viabilité |

Pour 5, durée seule ne suffit pas : documenter le dommage structurel. Retenir le plus haut critère satisfait pour les autres niveaux. Ces bornes sont des conventions, pas des prévisions médiatiques concernant Kawkab.

## Agrégation, calcul et seuils

`I = max(I_opérations, I_finances, I_confidentialité, I_intégrité, I_droit, I_réputation)` puis **`S = V × I`**. Pas de moyenne qui dilue un dommage grave ; pas d’addition entre dimensions. Documenter les six notes et la dimension dominante. S est un indice ordinal de priorité, **pas une perte attendue**. Des scores égaux peuvent nécessiter des décisions différentes selon gravité, urgence, obligations et dépendances.

| Score S | Bande brute | Orientation proposée |
|---|---|---|
| 1 à 4 | Faible | Maintien possible sous conditions |
| 5 à 9 | Modéré | Acceptation limitée ou traitement planifié |
| 10 à 15 | Élevé | Traitement prioritaire ; maintien temporaire sous arbitrage |
| 16 à 25 | Critique | Escalade immédiate ; pas d’acceptation ordinaire |

**Surclassements de décision H19 :** I=4 impose au moins la bande de décision Élevé ; I=5 impose Critique. Conserver S et bande brute inchangés et afficher le motif de surclassement dans une colonne distincte. Une obligation impérative non satisfaite produit le statut **« régularisation requise — non acceptable en l’état »**, sans modifier V ni fabriquer un score. Une incertitude sur l’obligation déclenche la vérification, pas une infraction affirmée.

Toutes les combinaisons V/I sont ainsi couvertes. Exemples abstraits de vérification, **sans cotation de Kawkab** : V1/I4 → S4, brut Faible, décision Élevé ; V1/I5 → S5, brut Modéré, décision Critique ; V3/I3 → S9, Modéré. La matrice de priorité appliquera ces mêmes règles à tous les scénarios.

## Trois états de risque

- **Inhérent :** conséquence et vraisemblance dans le périmètre métier retenu, sans crédit des contrôles de sécurité existants. Ne pas retirer les systèmes ou le service eux-mêmes pour construire ce contrefactuel. Conserver l’unité, la population et les critères.
- **Actuel :** exposition à l’arrêté, avec crédit limité aux contrôles réellement décrits et à leur couverture/efficacité étayées. P01 ne prouve pas un EDR efficace partout ; P02 ne prouve pas la MFA portail ; P13 ne prouve pas une restauration saine.
- **Résiduel cible :** estimation après traitements sélectionnés, dans une configuration et à une date cibles précisées. Indiquer pour chaque changement de V ou I le mécanisme causal, le périmètre, les prérequis et le test qui le vérifiera. Pas de baisse forfaitaire ou de pourcentage uniforme. Tant que la mesure n’est pas mise en œuvre et testée, elle ne réduit pas le risque actuel.

## Confiance et incertitude

Attribuer **séparément** confiance sur V et sur I ; pour I, préciser la confiance de la dimension dominante et des dimensions susceptibles de la dépasser. La confiance globale est la plus faible de ces confiances. A/B/C n’est pas une seconde probabilité et n’est jamais un multiplicateur du score.

| Confiance | Conditions documentaires |
|---|---|
| A, forte | Preuves pertinentes et recoupées, périmètre représentatif, dates compatibles avec l’état étudié ; efficacité créditée testée ; peu d’hypothèses matérielles |
| B, moyenne | Faits crédibles mais couverture, fréquence, durée, population ou efficacité partiellement documentées ; hypothèses bornées explicites |
| C, faible | Au moins une entrée déterminante manque, preuve non représentative, efficacité clé non testée ou extrapolation majeure ; plage crédible large |

Dans ce dossier, les extraits pédagogiques P/I sont des faits du cas, pas les rapports complets : une transposition vers un événement futur peut donc rester B/C. Un fait ancien peut éclairer une menace, mais ne suffit pas à prouver un contrôle actuel. Au-delà de douze mois, justifier explicitement la pertinence et rechercher une preuve actualisée ; cet âge est un critère de revue H20, pas une péremption légale.

Si une plage de V ou I franchit une bande de décision, conserver point central, bornes et scores correspondants. Utiliser la **borne haute crédible pour le circuit d’autorisation**, en affichant ce choix ; ne pas remplacer silencieusement le point central. Si aucune borne n’est défendable, déclarer l’entrée indéterminée, confiance C et décision d’acceptation suspendue : ne pas remplir 1 ou 5 comme un fait. Pour prioriser provisoirement, une borne de précaution doit rester explicitement une hypothèse et être revue.

## Mode opératoire réutilisable par un autre analyste

1. Décrire menace → événement → condition → actif/service → conséquence ; distinguer faits, hypothèses, estimations et décisions.
2. Fixer l’épisode et la fenêtre de douze mois ; relier services, actifs, P/I, obligations et propriétaire.
3. Estimer V et ses bornes avec justification indépendante, puis les six impacts et leurs bornes, avant d’examiner le produit.
4. Créditer les contrôles uniquement dans l’état approprié, avec une fiche de preuve et une explication causale. Refaire l’analyse des trois états, sans imposer artificiellement une diminution si le traitement change la portée.
5. Calculer max, produit, bande brute, surclassements, confiance et route de décision ; conserver toute incertitude matérielle.
6. Faire challenger par un second membre et les fonctions pertinentes, documenter les désaccords et appliquer la version de critères commune.
7. Appliquer le cadre d’acceptation et les obligations, puis fixer les preuves/tests, responsable et date de revue.

## Porte de qualité de l’appréciation

Une appréciation sera jugée suffisante pour prioriser si les douze scénarios sont distincts et tracés, V/I indépendants, six dimensions expliquées, contrôles crédités justifiés, modèles cohérents, obligations applicables vérifiées et sensibilités documentées. Les lacunes bloquant une acceptation restent explicites. L’absence de ces éléments conduit à une itération, pas à la déclaration automatique « satisfaisante ». Le Sprint 2 fige les règles ; il ne prononce pas encore ce jugement sur des scénarios non cotés.
