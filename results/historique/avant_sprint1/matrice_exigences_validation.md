# Matrice des exigences et de validation

État au 18 décembre 2026. « Collecté » atteste la disponibilité documentaire, pas la validation de l’étude finale. U = instructions utilisateur conservées dans `sources/instructions_utilisateur.txt` ; E = diapositive de l’énoncé.

| ID | Exigence | Source | Preuve ou livrable prévu | Critère de validation | État |
|---|---|---|---|---|---|
| EX01 | Préserver l’original | U | sources/*.pptx ; empreinte | Égalité SHA-256 avec fichier source | Vérifié |
| EX02 | Lire les 21 slides, tableaux, schémas et notes | U | enonce_extrait.md ; source_extraction.json | 21 slides dans l’ordre ; notes et objets inventoriés ; schémas lus visuellement | Partiel : visuel en attente |
| EX03 | Répertoires et continuité du projet | U | README ; PROJECT_STATE ; registres | Structure complète ; état et prochain sprint explicites | Produit |
| EX04 | Mission, périmètre, exclusions et acteurs | E2–4, E13 | Future analyse de contexte ; slides 3–4 | Services, actifs, dépendances, C/I/D et propriétaires complets | Sources collectées |
| EX05 | Méthode unique ISO 27005 enrichie de NIST | E11–12, U | Future note méthodologique ; slide 5 | Une seule appréciation ; rôle de NIST précis ; pas de citation inventée | À produire |
| EX06 | Au moins quatre obligations marocaines | E11, E13, U | Futur registre juridique ; slide 4 et annexes | Texte officiel, article, dates, applicabilité, preuve, action et incertitude | Recherche à faire |
| EX07 | Vérifier le champ 05-20, DNSSI et décret cloud | E11, U | Futur registre juridique | Statut IIV/SIS non présumé ; droit au 30/11/2026 ; statut des orientations distingué | Recherche à faire |
| EX08 | Échelles V/I de 1 à 5 | E13 | Futurs critères ; slide 5 | Définitions, dimensions, agrégation, calcul et exemples cohérents | À produire |
| EX09 | Acceptation et escalade | E13, E18 | Futurs critères et décisions ; slides 5 et 19 | Seuils, autorités et règles d’escalade explicites | À produire |
| EX10 | 12 scénarios distincts R01–R12 | E14, E20, U | Futur registre des risques ; slides 7–8 et annexe | 12 IDs uniques ; menace, événement, condition, actif et conséquence | À produire |
| EX11 | Traçabilité P01–P15 et I01–I05 | E5–8, E14 | Registre des preuves ; futur registre des risques | IDs complets ; chaque lien justifié ; signaux séparés des incidents | Collecte vérifiée, liens R à faire |
| EX12 | Besoins de confidentialité/intégrité/disponibilité | E14 | Future matrice des actifs ; slide 6 | Besoins liés à un service et justifiés | À produire |
| EX13 | Cotations inhérentes, actuelles et cibles | E15, E17 | Futur registre ; slides 9–10 et 18 | Trois états séparés ; mesures existantes prouvées ; cibles conditionnelles | À produire |
| EX14 | V et I justifiés séparément | E15 | Futur registre et fiches détaillées | Justification indépendante par dimension ; preuve ou hypothèse identifiable | À produire |
| EX15 | Confiance A/B/C et incertitude | E15 | Futur registre des risques | Règles de confiance définies ; lacunes et sensibilité explicites | À produire |
| EX16 | Deux quantifications SLE/ARO/ALE | E9, E15 | models/ ; results/ ; slide 11 | Formules, unités et paramètres reproductibles ; historique correctement calibré | Entrées collectées |
| EX17 | Monte-Carlo pour au moins un risque | E15, U | Futur script et paramètres ; slide 12 | Graine, distributions, nombre de tirages, moyenne, percentile et sensibilité documentés | À produire |
| EX18 | Éviter doubles comptes et fausse précision | E9, U | Futures conventions de modèle | Arrêts imbriqués traités ; dossier défini ; aucune amende inventée ; aucune conversion score/MAD | Précautions documentées |
| EX19 | Matrices, classement et qualité de l’appréciation | E16 | Futures matrices et décision ; slides 13–14 | Comparaison aux seuils, priorités expliquées, décision qualité explicite | À produire |
| EX20 | Alternatives retenues et écartées | E10, E17 | Futur plan ; slide 15 | Réduction/évitement/partage/maintien examinés ; exclusions motivées | Catalogue collecté |
| EX21 | Budget additionnel année 1 ≤ 2 200 kMAD | E2, E10 | Futur budget ; slide 16 | Coûts uniques, somme contrôlée, CAPEX/OPEX an 1, dépendances couvertes | Plafond et catalogue collectés |
| EX22 | Feuille de route sur 12 mois sans arrêt en ouverture | E2, E17 | Futur calendrier ; slide 16 | Responsables, dépendances, fenêtres hors ouverture, retour arrière et preuve de réalisation | À produire |
| EX23 | PRA cyber sur un risque majeur du registre | E7, E17 | Futur plan de reprise ; slide 17 | Scénario R identifié, objectifs métier/capacité testée, RTO/RPO, restauration saine, ordre et tests | Entrées collectées |
| EX24 | Réduction résiduelle causale et vérifiable | E17–18, U | Futures fiches et slide 18 | Action → mécanisme → V/I ; efficacité supposée puis critères de test ; écarts escaladés | À produire |
| EX25 | Acceptations seulement proposées | E18 | Futures fiches d’acceptation ; slide 19 | Propriétaire, autorité, conditions, durée, réexamen ; pas de dérogation illégale présumée | À produire |
| EX26 | Communication et consultation transversales | E12, E19 | Futur plan ; slide 20 | Destinataires, contenu, canal, moment, consultations et désaccords | À produire |
| EX27 | KRI, surveillance et revue | E19 | Futur dispositif ; slide 21 | Liens R, seuils, source, cadence, responsable, action et déclencheurs | À produire |
| EX28 | 22 slides principales et annexes utiles | E20, U | slides/ ; future présentation | 22 principales, couverture comprise ; structure explicitement proposée | Structure proposée |
| EX29 | 20 minutes, quatre voix et 10 minutes de questions | E20, U | Future présentation et préparation Q/R | 1 200 s ; chaque membre intervient et peut défendre l’ensemble | Allocation proposée |
| EX30 | Français professionnel et calculs joints ; aucun Word | E20, U | Future présentation et modèles | Contenus français ; notes et sources ; calculs exécutables ; pas de rapport Word | À produire |
| EX31 | Véracité des déclarations de validation | U | results/ et PROJECT_STATE | Ne revendiquer que les ouvertures, exécutions et inspections réellement accomplies | Appliqué à ce lot |
| EX32 | Attendre le sprint demandé | U | PROJECT_STATE et journal des décisions | Ne pas lancer les sprints substantiels suivants sans instruction | En vigueur |

Le choix de sortie et la procédure d’export PowerPoint seront vérifiés au sprint d’édition. À ce stade, aucune présentation finale n’a été créée ni promise comme déjà disponible.
