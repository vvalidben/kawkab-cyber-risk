# Registre des hypothèses, estimations et incertitudes

Version du 18 décembre 2026, après Sprint 2. Aucun scénario n’est coté. Les seuils et cadres proposés sont des hypothèses de méthode, distinctes des données financières du cas.

| ID | Nature | Élément | Fondement / portée | Validation ou action requise | Statut |
|---|---|---|---|---|---|
| H01 | Convention proposée | Plan de traitement sur 12 mois après lancement | Énoncé, diapositives 2 et 13 ; M1 à M12 sans date de lancement inventée | Distinguer l’horizon probabiliste fixe H15 de l’exécution réelle du plan | Proposé |
| H02 | Incertitude | Horaires d’ouverture et fenêtres de maintenance absents | Interdiction d’arrêt planifié en heures d’ouverture, diapositive 2 | Faire approuver les fenêtres par agences, centre d’appels et métiers ; prévoir retour arrière | Ouvert |
| H03 | Incertitude juridique | Désignation IIV/SIS et statut public non établis | Diapositive 11 ; registre JC01–JC04 | Champs officiels étudiés au Sprint 2 ; obtenir statut/désignation et qualifier aussi les rôles opérateur, sans présumer l’assujettissement | Applicabilité étudiée, preuve du statut ouverte |
| H04 | Incertitude juridique | Autorisation CNDP du transfert non retrouvée | P10 | Demander registre, récépissés, autorisations, pays, destinataires et contrats ; vérifier droit applicable | Ouvert |
| H05 | Incertitude de preuve | Efficacité des contrôles partiellement documentée | P01–P15 | Distinguer présence, couverture, exploitation et efficacité ; justifier chaque crédit | Ouvert |
| H06 | Incertitude financière | Fréquence d’un incident central majeur insuffisamment documentée | I01 concerne un agent, pas le cœur compagnie | Choisir et justifier basse/centrale/haute dans le sprint quantitatif ; confiance explicite | Non estimé |
| H07 | Incertitude de dénominateur | « dossier concerné » pour le coût d’exposition | 8 200 documents et environ 2 500 assurés dans I04 ; diapositive 9 | Définir l’unité facturée sans confondre documents, assurés, contrats et dossiers | Ouvert |
| H08 | Incertitude de recouvrement | Coûts métiers et IT de l’arrêt central, puis réponse à incident | Diapositive 9 | Décomposer les coûts pour éviter de recompter la même remédiation ou perte | Ouvert |
| H09 | Incertitude de reprise | Test de bascule de mars 2026 et reprise après attaque | P11–P14 | Définir périmètre, dépendances et critères de restauration saine ; aucune preuve d’immutabilité | Ouvert |
| H10 | Incertitude de preuve | P05 : « 8 sur le progiciel, patchés par l’éditeur » | Ces correctifs figurent dans les 41 critiques hors délai | Interprétation prudente : responsabilité de l’éditeur, correction non démontrée | À confirmer |
| H11 | Incertitude technique | Diagramme fonctionnel sans détail d’exploitation | Diapositive 4 | Liens inspectés visuellement dans la vue OOXML le 18/12/2026 ; ne pas inférer segmentation, ACL, protocoles ou efficacité du WAF | Sens du schéma clarifié ; détail technique absent |
| H12 | Incertitude de date | Dates individuelles des incidents non fournies | Diapositive 8 : « sur les 12 derniers mois » | Conserver la période relative ; ne pas l’assimiler automatiquement à l’année civile 2026 | Ouvert |
| H13 | Incertitude financière | Ventilation CAPEX/OPEX, fiscalité et récurrence après année 1 absentes | Catalogue, diapositive 10 | Conserver les coûts pédagogiques agrégés année 1 ; ne pas inventer une TVA ou un coût récurrent | Ouvert |
| H14 | Incertitude de métrique métier | « 1 200 déclarations / jour, dont 70 % de remboursements santé » | Diapositive 3 | Garder la formulation ; clarifier déclarations, remboursements, dossiers et opérations avant toute dérivation | Ouvert |
| H15 | Convention analyste | Horizon probabiliste 01/12/2026–30/11/2027 | Douze mois après l’arrêté 30/11/2026 ; aucune réalisation postérieure supposée connue | Si lancement du plan décalé, préciser et réviser la projection ; garder les faits à l’arrêté | Fixé v1 avant cotation |
| H16 | Proposition organisationnelle | Propriétaires métier et délégations | Sinistres, distribution, antifraude ; DG/Conseil ; comité sans signature présumée | Obtenir organigramme, mandats et approbations ; aucun propriétaire effectivement nommé par les consultants | Proposé |
| H17 | Convention analyste | Probabilité V1–V5 : bornes 5/20/50/80 % sur douze mois | Grille commune, pas seuil ISO/NIST imposé | Documenter l’estimation et les bornes ; une alerte ou ARO n’est pas une probabilité | Fixé v1 avant cotation |
| H18 | Convention analyste | Six impacts, max et bornes financières/opérationnelles/confidentialité | Méthode v1 ; finances par épisode en kMAD ; besoins C/I/D séparés sur 1–3 | Valider auprès métiers ; appliquer sans adapter les seuils au résultat souhaité | Fixé v1 avant cotation |
| H19 | Convention analyste | S=V×I ; bandes 1–4/5–9/10–15/16–25 ; planchers I4/I5 | Grille de décision ; score ordinal sans valeur monétaire | Conserver score brut et motif des surclassements ; droit impératif prioritaire | Fixé v1 avant cotation |
| H20 | Convention analyste | Confiance A/B/C séparée de V ; preuves anciennes à challenger après douze mois | Qualité, couverture, représentativité et hypothèses, pas multiplicateur | Qualifier V/I et borne haute crédible ; âge de preuve pas délai légal de péremption | Fixé v1 |
| H21 | Convention analyste | Porte de qualité et traitement des inconnues | Pas d’acceptation ordinaire avec entrée déterminante indéterminée | Recueillir les preuves et itérer ; pas de score 1 ou 5 fabriqué | Fixé v1 |
| H22 | Proposition d’inventaire | Six services, six actifs métier et 21 supports ; C/I/D 1–3 | Regroupements fonctionnels et besoins proposés, liens fins à confirmer | Valider contenu santé, flux, accès réels, héritage et tolérances non chiffrées | Inventaire v1 proposé |
| H23 | Proposition de délégation | Durées maximales 365/180/90/30 jours ; revues 180/90/30/7 jours | Cadre d’acceptation v1 ; adoption du Conseil nécessaire | Renseigner dates réelles, délégations et conditions ; première revue du cadre proposée au 31/01/2027 | Proposé, non approuvé |
| H24 | Incertitude de version juridique | Consolidations 17-99 et 01/AS/19 non certifiées exhaustives au 30/11/2026 | Articles officiels lus, mais datations internes et version 2022 de circulaire signalées | Maintenir veille ciblée ; ne pas effacer les sources ou prétendre une certification exhaustive | Réserve documentée |
| H25 | Incertitude de date opposable | Transition cloud calculée à partir de BO7432 FR du 21/08/2025 | Art.18–19 et arrêté3-17-25 ; 24 mois donnent 21/08/2027 comme repère | Confirmer édition générale opposable et conditions de recours existant avant invoquer une échéance contraignante | Conditionnel ; aucun dépassement affirmé |

Les données financières de l’énoncé sont des **estimations fournies**, même lorsqu’elles sont transcrites exactement. Les pertes I02 et I03 sont des **faits historiques du cas fictif**. Les futurs résultats de modèles seront des estimations de l’analyste.

## Sprint3 — hypothèses de cotation, non faits établis

| ID | Hypothèse / convention | Justification et limite | Action / statut |
|---|---|---|---|
| H26 | Probabilités et gravités AR01–AR12 en cas bas/central/haut | Jugements explicites non calibrés ; les incidents motivent les scénarios, pas les pourcentages | Ouvert ; validation propriétaires et preuves. Si impossible à borner, rendre la cotation indéterminée |
| H27 | Deux crédits numériques de jugement seulement : R01 etR07 | Mot de passe exigé et espace connu fermé ; taille des réductions non mesurée ; bornes hautes conservent la classeV inhérente centrale | Ouvert ; retirer/revoir les crédits sans preuve suffisante ; aucune efficacité générale affirmée |
| H28 | Repères financiers par épisode pour la seule dimension de gravité | F02×durée ou proxy F03 ; montants supplémentaires spéculatifs marqués hypothèses ; pas SLE complète/ARO/ALE | Ouvert ; coûts nets et chevauchements à préciser avant Sprint4 |
| H29 | R12 est branche de reprise compromise d’un événement parent | V annuelle de l’événement conjoint, pas P(échec seul sachant reprise) ; pas indépendance présumée | Fixé comme règle anti-double-compte ; paramètres à confirmer |
| H30 | Aucun manquement impératif confirmé sur la seule absence de pièces | Obligations Sprint2 maintenues ; flux étrangerR08 juridiquement non résolu | Obtenir preuves, pays, contrats et voie CNDP ; un écart confirmé imposera régularisation |
| H31 | Départage ordinal : bande, S, vérification juridique, dépendances, ID | Critères de départage annoncés ; ne modifient ni S ni les seuils v1 | Proposé, sans poids financier ni approbation entreprise |

Les fiches AR suivantes relient les hypothèses numériques à leur propriétaire et aux données manquantes. Le détail de chaque dimension et des deux états figure dans `data/risk_assumptions.json` et `data/risk_register.json`. Aucun nombre prospectif ci-dessous n’est une fréquence observée.

| ID | Risque | P annuel actuel bas / central / haut | Vérification déterminante | Propriétaire proposé |
|---|---|---|---|---|
| AR01 | R01 | 20% / 60% / 95% | Personnes distinctes et contenu des 300 contrats I05 ; Droits et journaux des comptes partagés ; Tests d’authentification et couverture réelle des agents | Distribution |
| AR02 | R02 | 10% / 35% / 70% | Chemins de propagation, efficacité EDR et comptes privilégiés ; Test de restauration propre sous identité isolée ; Durées, modes dégradés et pertes nettes sans chevauchement | Sinistres ; coordination DG des services partagés |
| AR03 | R03 | 10% / 35% / 70% | Matrice des privilèges éditeur et sessions nominatives ; Rapprochements détectant les modifications de garanties ; Volumes de contrats modifiables par session | Distribution |
| AR04 | R04 | 10% / 35% / 70% | Liste CVE, preuve de patch et tests de régression ; Exposition réelle du cœur et chemins réseau ; Défaut commun au secours et capacité de correction en urgence | Sinistres ; coordination DG des services partagés |
| AR05 | R05 | 60% / 90% / 99% | Montants et dates des14 cas, rattachements pour éviter doublons ; Flux et habilitations RIB/validation par canal ; Vérification indépendante et récupération nette | Sinistres |
| AR06 | R06 | 20% / 60% / 90% | Retest complet autorisation et segmentation des portefeuilles ; Journaux API et usages réels depuis juin ; Nombre de personnes et champs accessibles | Distribution |
| AR07 | R07 | 15% / 40% / 75% | Preuve de correction et inventaire complet des espaces ; Logs d’accès aux19 jours et personnes distinctes ; Rapports de revue cloud et nature santé des pièces | Sinistres |
| AR08 | R08 | 10% / 35% / 75% | Pays, destinataires, flux et sous-traitants ultérieurs ; Autorisation/voie CNDP et formalités couvrant les traitements ; Contrats complets, instructions et droit d’audit effectif | Distribution ; Sinistres associé pour les données RIB |
| AR09 | R09 | 20% / 60% / 90% | Capacité anti-DDoS testée et métriques WAF ; Modes dégradés et tolérance métier du canal ; Composantes réelles des45 kMAD I03 | Distribution |
| AR10 | R10 | 5% / 60% / 90% | Échantillon de dossiers payés réellement frauduleux ; Performance et couverture du contrôle photo ; Distribution des montants propres aux faux sinistres | Antifraude ; Sinistres responsable du paiement |
| AR11 | R11 | 10% / 30% / 65% | SLA, architecture zones, DNS et indépendance GED/mobile ; Rapport GED et test mobile de bout en bout ; Mode dégradé, pièces locales et effets sur instruction | Sinistres ; Distribution associée et coordination DG |
| AR12 | R12 | 10% / 35% / 65% | Suppression contrôlée et restauration isolée avec identité de secours ; Preuves d’immutabilité/retention et indépendance AD/cloud ; Temps de retour métier, données perdues et réconciliation | Sinistres ; coordination DG des services partagés |
