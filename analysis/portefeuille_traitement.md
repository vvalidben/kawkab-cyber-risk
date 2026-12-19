# Portefeuille et comparaison des options — Sprint 5

**PA recommandé : M02/M03/M04/M05/M07/M09/M12, total 2 120 kMAD, marge 80 kMAD sur 2 200.** Coûts catalogue complets, aucun rabais ni périmètre partiel utilisé pour faire entrer un lot. Les autorités approuvent les engagements ; aucun achat ou déploiement effectué.

## Choix entre portefeuilles

| Portefeuille | Lots | Coût année 1 kMAD | Marge kMAD | Motif / limites |
|---|---|---:|---:|---|
| PA — Prévention ciblée, données et reprise | M02, M03, M04, M05, M07, M09, M12 | 2120 | 80 | Traite autorisation API non retestée, exposition GED et revue, privilèges, correctifs cœur, fraude confirmée, copies et tiers. Couverture causale et obligations, pas nombre de contrôles ni somme de scores. Détection cloud/portail et EDR, DDoS, images, postes agents, crise complète ; reprises longues encore possibles. |
| PB — Exercice cyber à la place de CSPM | M02, M03, M04, M05, M09, M10, M12 | 2020 | 180 | Alternative plausible privilégiant coordination/reprise de bout en bout ; coût inférieur. Non retenue car P04/I04 et absence de revue restent une exposition directe des données sans garde-fou systématique. M07 absent, publication GED toujours possible ; M10 ne remplace pas les permissions cloud. À reconsidérer si contrôle équivalent de posture est prouvé et financé. |
| PC — Détection renforcée plutôt que correctifs/CSPM | M01, M02, M03, M05, M09, M10, M12 | 2140 | 60 | Alternative plausible orientée détection/réponse ; non retenue avec les 41 correctifs critiques dont 8 cœur non démontrés corrigés et revue cloud non prouvée. M04/M07 absents ; admissible à réexaminer seulement après preuve de correction et de contrôle cloud équivalent sous financement confirmé. |

L’arbitrage privilégie les conditions directement observées : API inter-banques non retestée, GED publique et revue absente, privilèges partagés, correctifs du cœur, paiements détournés, copies supprimables et tiers. La quantification du cœur souligne sa matérialité, sans prétendre à un ROI garanti. Aucun total de points ordinaux « économisés » ou de contrôles achetés n’est utilisé comme objectif.

## Décision par mesure et effet attendu

| ID | Mesure | Coût kMAD | Risques | Obligations | Décision et motif |
|---|---|---:|---|---|---|
| M01 | EDR et SOC étendus (cloud, portail) | 380 | R01, R02, R03, R04, R07, R09, R11, R12 | J01, J08, J10 | Différé et non financé dans ce portefeuille année 1. Différé : SOC24/7 existant mais couverture incomplète reste un risque explicite ; aucun gain attribué au portefeuille retenu. |
| M02 | MFA portail intermédiaires et PAM | 450 | R01, R02, R03, R05, R07, R12 | J01, J05, J08, J11 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : P02/P05/P12 relient plusieurs chemins ; ne gère pas les postes des 420 intermédiaires. |
| M03 | Double validation règlements / RIB | 160 | R05 | J01, J05, J06, J08 | Sélection recommandée, non achetée, non mise en œuvre. Retenu :14 pertes prouvées ; aucun crédit contre un faux sinistre à image trompeuse R10 ni baisse automatique de V annuelle. |
| M04 | Durcissement et gestion des correctifs | 260 | R02, R03, R04, R12 | J01, J08, J11 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : condition technique directement observée et dépendance des restaurations ; ne promet pas une reprise totale<=8 h. |
| M05 | Sécurité API bancassurance / retests | 300 | R06 | J01, J08 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : P06 démontré, aucun retest actuel ; aucune réduction de population d’un épisode réussi créditée. |
| M06 | Antifraude sinistres (images, scoring) | 600 | R10 | J05, J06, J08 | Exclu de l’arbitrage année 1 ; réexaminer après données. Exclu du portefeuille année 1 :600 kMAD et conversion des 1 900 signaux en pertes inconnue ; besoin d’analyse maintenu, pas risque accepté. |
| M07 | Gestion de la posture cloud (CSPM) | 250 | R07, R12 | J01, J02, J08 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : P04/I04 et absence de revue prouvée ; simple rapport CSPM sans blocage/traitement ne donne aucun crédit. |
| M08 | Protection DDoS de l’appli mobile | 200 | R09 | J08, J09 | Différé et non financé dans ce portefeuille année 1. Différé : incident mobile3 h/45 kMAD réel, mais dépendances cœur/données privilégiées ; R09 reste Élevé, escalade requise. |
| M09 | Sauvegardes immuables / test restauration | 520 | R02, R04, R11, R12 | J01, J08, J09, J11 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : branche R12 et gravité du cœur ; aucune baisse d’impact ou RTO métier garanti sans preuve de reprise complète. |
| M10 | Exercice de crise cyber et PRA | 150 | R02, R04, R07, R08, R09, R11, R12 | J05, J06, J07, J09, J10 | Différé et non financé dans ce portefeuille année 1. Différé :150 kMAD, ajout au portefeuille ferait2 270 ; ni J09 ni J10 ne sont dispensés, procédure et calendrier à instruire. |
| M11 | Sécurité des intermédiaires (charte, postes) | 220 | R01, R02 | J01, J02, J08 | Différé et non financé dans ce portefeuille année 1. Différé :220 kMAD ; MFA portail ne remplace pas cette protection, menace de vol de session conservée. |
| M12 | Audit tiers, contrats et conformité CNDP | 180 | R03, R05, R07, R08, R11, R12 | J02, J03, J04, J07, J11 | Sélection recommandée, non achetée, non mise en œuvre. Retenu : P08/P10/P11 et obligations ; ce lot ne prouve pas la conformité et n’inclut pas automatiquement J12 audit cyber indépendant. |

### M01 — mécanisme, faisabilité et preuve

**Effet :** Détection et réponse : réduire la durée d’une activité non détectée ; prévention EDR dans son périmètre.
**Dépendances :** Inventaire des sources, santé agents, couverture cloud/portail et processus SOC ; n’assure ni MFA ni autorisation métier.
**Preuve requise :** Tests d’alerte de bout en bout, sources manquantes visibles, attribution et temps de confinement mesurés.

### M02 — mécanisme, faisabilité et preuve

**Effet :** Réduire V des identités usurpées, accès privilégiés partagés et suppression de copies via un même compte.
**Dépendances :** Comptes nominatifs, suppression du partage, MFA portail, PAM éditeur/cloud, compte de secours isolé ; dépend des contrats, du support et des fenêtres approuvées.
**Preuve requise :** Refus mot de passe seul, accès de secours contrôlé, révocation jeton, compte éditeur partagé désactivé, sessions privilégiées attribuées ; couverture exhaustive du périmètre.

### M03 — mécanisme, faisabilité et preuve

**Effet :** Réduire le succès d’un changement de RIB/paiement par séparation de deux personnes et vérification indépendante du bénéficiaire.
**Dépendances :** Tous montants et canaux, identité des deux validateurs, indépendance réelle, traçabilité des overrides ; droits techniques protégés.
**Preuve requise :** Cas centre/mobile/autres routes, auto-approbation et double session du même opérateur refusées, modification après accord invalidant la validation ; rapprochement des 14 cas.

### M04 — mécanisme, faisabilité et preuve

**Effet :** Réduire V de l’exploitation d’un correctif et des images de restauration vulnérables.
**Dépendances :** Qualifier les 41 retards dont 8 cœur, compatibilité éditeur, exposition, tests de régression et retour arrière ; absence de preuve de correction ne vaut pas CVE exploitable certaine.
**Preuve requise :** Inventaire complet, rescans et version applicative, fermeture des 8 cœur, non-régression métier ; exceptions explicites sans leur donner le statut de correction.

### M05 — mécanisme, faisabilité et preuve

**Effet :** Réduire V de lecture inter-banques par autorisation serveur à chaque objet et chaque requête.
**Dépendances :** Matrice des droits des 3 banques, cas négatifs, gestion des jetons et versions ; le WAF ne remplace pas cette autorisation.
**Preuve requise :** Retest indépendant de tous les accès croisés et rôles, preuves de refus et droits légitimes conservés ; pas un test positif unique.

### M06 — mécanisme, faisabilité et preuve

**Effet :** Réduire l’acceptation de faux sinistres via analyse des images et contrôle métier.
**Dépendances :** Corpus qualifié et licite, cas payés avérés, faux positifs, expertise et voie de recours ; dépendance aux données et au processus antifraude.
**Preuve requise :** Échantillon représentatif en aveugle, performance et coût des erreurs, preuve de fraude payée évitée.

### M07 — mécanisme, faisabilité et preuve

**Effet :** Réduire V d’une exposition publique par garde-fous préventifs et revue continue des permissions.
**Dépendances :** Inventaire de tous espaces GED, politique de blocage public, exceptions approuvées, responsabilités cloud ; alertes locales à opérer sans présumer SOC étendu M01.
**Preuve requise :** Tentative de publication interdite, dérive injectée détectée et traitée, inventaire complet et revues signées ; toutes les exceptions vérifiées.

### M08 — mécanisme, faisabilité et preuve

**Effet :** Réduire V et/ou durée d’un déni de service selon capacité prouvée.
**Dépendances :** Protection du chemin complet, DNS, débit, hébergeur et mécanisme de bascule ; niveau de service et tests de charge.
**Preuve requise :** Tests maîtrisés d’absorption et retour de service, métriques et capacité ; pas d’essai risquant une interruption en ouverture.

### M09 — mécanisme, faisabilité et preuve

**Effet :** Réduire la probabilité de copies inutilisables/supprimées, et vérifier une restauration intègre.
**Dépendances :** Périmètres cœur/GED, rétention et volumes, stockage et identité séparés, compatibilité PAM, images corrigées, dépendances IAM/DNS ; pas redondance mobile achetée implicitement.
**Preuve requise :** Suppression par compte AD/admin production refusée, copie propre restaurée en environnement isolé, intégrité métier contrôlée, temps/RPO mesurés et comparés à P14.

### M10 — mécanisme, faisabilité et preuve

**Effet :** Améliorer coordination, communication et reprise de bout en bout ; effet sur I seulement si durée/conséquence démontrée.
**Dépendances :** Services, prestataires, autorités et intermédiaires, critères métier et exercice compatible avec ouverture.
**Preuve requise :** Exercice cyber avec décisions, restauration et validation métier, délais réels et actions corrigées ; ne pas confondre avec seul test de copie.

### M11 — mécanisme, faisabilité et preuve

**Effet :** Réduire V de compromission des postes et pratiques des intermédiaires dans le périmètre négocié.
**Dépendances :** Contrats, propriétaires des postes, capacités de déploiement, support et droits ;420 intermédiaires ne signifie pas420 postes gérés par Kawkab.
**Preuve requise :** Population couverte, conformité et tests d’accès, clauses appliquées et exceptions suivies.

### M12 — mécanisme, faisabilité et preuve

**Effet :** Établir licéité et obligations contractuelles, réduire les zones non maîtrisées si remédiations exécutées ; audit seul sans gain V/I.
**Dépendances :** Contrats complets, pays/destinataires, flux et sous-traitants, CNDP, rôles, SLA/réversibilité ; issue juridique peut imposer restriction.
**Preuve requise :** Pièces opposables et voie applicable validées, clauses signées, auditabilité et actions suivies ; pas simple liste de documents manquants.

## Comparaison réduction / évitement / partage / rétention

### R06

**Réduction :** M05 ; candidats non financés : aucun de plus au catalogue.
**Évitement :** Suspendre la fonction API vulnérable ou son accès croisé jusqu’au retest si correction indisponible ; accord partenaires/métier et coût d’interruption à instruire.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R07

**Réduction :** M02, M07, M12 ; candidats non financés : M01, M10.
**Évitement :** Interdire toute publication GED publique et révoquer une exception non justifiée ; ne pas présumer que toute GED est déjà privée.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R12

**Réduction :** M02, M04, M07, M09, M12 ; candidats non financés : M01, M10.
**Évitement :** Empêcher toute réplication d’une corruption et tout usage d’une copie non fiable en crise ; dépend du diagnostic et d’une décision autorisée.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R02

**Réduction :** M02, M04, M09 ; candidats non financés : M01, M10, M11.
**Évitement :** Arrêt du cœur ne supprime pas les obligations de service ; comparer continuité et isolement en crise, pas abandon de l’assurance.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R04

**Réduction :** M04, M09 ; candidats non financés : M01, M10.
**Évitement :** Restreindre le chemin exposé non corrigeable jusqu’à fenêtre sûre ; compatibilité et effets métier à approuver.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R01

**Réduction :** M02 ; candidats non financés : M01, M11.
**Évitement :** Suspendre un compte compromis ou partagé sans identité fiable, sous décision Distribution et solution d’accès nominatif validée.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R05

**Réduction :** M02, M03, M12 ; candidats non financés : aucun de plus au catalogue.
**Évitement :** Suspendre les changements RIB non vérifiables ou route défaillante, sans imposer un arrêt complet des règlements ; capacité manuelle à établir.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R08

**Réduction :** M12 ; candidats non financés : M10.
**Évitement :** Restreindre les flux/écritures dont la licéité et les garanties ne peuvent être établies après instruction conformité ; absence de pièce seule ne prouve pas l’illégalité.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R03

**Réduction :** M02, M04, M12 ; candidats non financés : M01.
**Évitement :** Suspendre les sessions éditeur non nominatives/non supervisées ; organiser une maintenance compatible, après validation du métier.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R11

**Réduction :** M09, M12 ; candidats non financés : M01, M10.
**Évitement :** Réversibilité ou autre fournisseur seulement après devis et preuve de capacité ; aucune migration de remplacement financée implicitement.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R09

**Réduction :** Pas de lot financé spécifique ; candidats non financés : M01, M08, M10.
**Évitement :** Suspendre temporairement une fonction attaquée si cela réduit les dommages et qu’une capacité alternative est démontrée ; pas déviation gratuite présumée.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

### R10

**Réduction :** Pas de lot financé spécifique ; candidats non financés : M06.
**Évitement :** Refuser l’approbation automatique d’un dossier non étayé après avis métier/juridique ; charge d’expertise et droits de l’assuré à chiffrer.
**Partage :** Examiner assurance cyber/fraude, responsabilités et indemnisation contractuelles avec franchises, exclusions, plafonds, pays, couverture des prestataires et capacité de paiement. Non choisi sans police/devis ; aucun coût, gain V/I ou transfert d’obligation présumé. Clauses M12 ne remplacent pas les contrôles.
**Rétention :** Maintien temporaire explicite seulement, avec conditions, date d’expiration et revue ; jamais silence ni acceptation12 mois par le plan. Non approuvée ; circuit de borne haute et licéité impérative. Aucun risque actuel acceptable ordinairement.

## Coût d’opportunité et exposition restante

M01 différé380, M06 exclu de ce budget600, M08 différé200, M10 différé150, M11 différé220 : total 1 550 kMAD. Tous les 12 lots coûtent3 670, soit 1 470 au-dessus du plafond. Ajouter M10 seul porterait PA à2 270, dépassement 70 ; M08 à2 320, dépassement 120. Ces prix ne sont pas réduits arbitrairement.

M01 absent : pas de correction déclarée de tous les journaux cloud/portail ou couverture EDR ; M06 absent : fraude image non résolue ; M08 absent : saturation mobile non réduite ; M10 absent : pas d’exercice complet de crise financé ; M11 absent : agents hors gestion conservés. Les obligations J09/J10/J12 et les autres obligations applicables restent à traiter même si un produit n’est pas acheté. La réserve80 ne constitue pas le prix de ces travaux.
