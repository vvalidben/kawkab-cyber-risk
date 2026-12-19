# Journal de lecture des sources juridiques

Recherche du 18 décembre 2026, droit apprécié au 30 novembre 2026. Les URL, articles, dates, limites et empreintes sont dans `data/legal_register.json` et `sources/juridique/download_manifest.json`.

## Lecture effectivement effectuée

- Loi 09-08 : texte officiel CNDP, dispositions de champ, formalités, sous-traitance/sécurité et transferts vérifiées par texte web et extraction locale.
- Code 17-99 : article 239-2 et son contexte dans la consolidation ACAPS ; datation interne hétérogène de la consolidation consignée.
- Circulaire 01/AS/19 : en-tête, article 93 et contexte de procédures sinistres ; ne pas revendiquer une consolidation exhaustive 2026 de ce fichier.
- **Instruction P.IN.05/2023 : six pages locales rendues puis réellement affichées et inspectées.** Page 1 : champ et fondement ; page 2 : gouvernance/politique ; page 3 : surveillance, responsable et audit ; page 4 : gestion, cartographie et contrôles ; page 5 : tests, reprise, communication, sous-traitance ; page 6 : suite des clauses, veille/formation et article 22 d’entrée en vigueur au 01/01/2024. Les images sont dans `sources/juridique/lecture_instruction/page_1.png` à `page_6.png`.
- Loi 64-12 : articles 2, 3 et 19, fondement des compétences ACAPS ; pas comptée comme obligation cyber supplémentaire du cas.
- Loi 05-20 : champ, désignation IIV, obligations par catégories, dispositions opérateurs, clause finale d’effet. La qualification de Kawkab n’est pas déduite de sa seule activité.
- Décret cloud 2-24-921 : articles 1–2 et 17–19 ; arrêté 3-17-25 et référence BO 7432 vérifiés sur les pages officielles DGSSI. La date de signature du décret n’est pas sa prise d’effet.
- DNSSI : champ et modalités sur la page DGSSI, circulaire 2/2023 ; ne pas revendiquer une vérification de tous les contrôles détaillés du référentiel.
- Orientations SBR : sommaire, références réglementaires non renseignées et sections pertinentes repérées ; pas comptées comme obligations autonomes.
- Procédure CNDP de transfert et formulaire F118 : rôle et prérequis du traitement sous-jacent, sans remplacer les voies légales des articles 43–44.

## Conservation et limites techniques

Six PDF CNDP/ACAPS ont été archivés avec empreintes. Les trois tentatives d’archivage DGSSI ont échoué sur la validation locale du certificat TLS ; **le contrôle n’a pas été désactivé**. Ces textes ont toutefois été consultés avec l’outil web sur les URL officielles et sont référencés avec cette méthode ; il ne s’agit pas de copies locales prétendument conservées.

Le lecteur PDF local PyMuPDF a servi au rendu de l’instruction numérisée ; Poppler était absent. Les dépendances sont isolées dans `.tools/python/` et ne sont pas des livrables. L’installation réseau et le rendu ont été autorisés par le mécanisme d’exécution ; aucune modification des politiques de sécurité Windows n’a été effectuée.

Les résultats de recherche externes non officiels ont servi au plus de pistes. Ils ne fondent aucune obligation retenue. Une date affichée par un moteur, un chemin d’upload ou une consolidation contradictoire n’est jamais utilisée seule comme date d’effet.

## Points juridiques restant à confirmer sur le dossier Kawkab

Statut public/IIV et qualification opérateur ; nature précise des données et services sensibles ; pays, contrats et formalités par traitement/transfert ; documents de gouvernance ; périmètre et dates des tests et audits ; éventuelles autorisations de substitution d’audit. La borne transitoire cloud calculée sur le BO français doit être confirmée sur la publication opposable avant usage contraignant. Aucun de ces points n’est transformé en infraction certaine par manque de pièce.
