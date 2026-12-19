# État du projet Kawkab Assurances

Dernière mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté de l’évaluation : **30 novembre 2026**.

## Reprise et périmètre du lot

La demande était « continue your work », accompagnée du brief de mission. Aucun fichier de travail antérieur ni `PROJECT_STATE.md` n’a été trouvé dans l’espace `C:/projet magement des risques/`, initialement vide. Ne pas supposer une analyse déjà réalisée dans un autre échange.

Le lot exécuté constitue le **sprint initial de collecte documentaire**. Il prépare le travail par sprint demandé dans le brief. Aucune cotation, estimation de fréquence, conclusion juridique, sélection de budget ou acceptation de risque n’a été produite. La validation visuelle de la source reste un préalable ouvert.

## Travaux accomplis

- Arborescence `sources/data/analysis/models/results/slides/deliverables` créée.
- Original retrouvé dans Downloads et copie binaire préservée ; instructions utilisateur conservées.
- SHA-256 : `ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a`.
- Lecture de l’extraction textuelle des **21 diapositives**, des tableaux et des parties de notes. Aucun texte substantiel de notes détecté ; aucune image, aucun graphique et aucun SmartArt embarqué. Les diagrammes utilisent des formes et lignes.
- **15 constats P01–P15**, **5 incidents/signaux I01–I05**, **5 entrées financières**, **12 mesures candidates** et les données métier de reprise normalisés, avec provenance et limites d’interprétation.
- Registre des hypothèses/incertitudes, journal des décisions et matrice de **32 exigences** créés.
- Structure **proposée** de 22 diapositives, couverture comprise, avec allocation provisoire de 20 minutes en quatre parts de cinq minutes.
- Scripts de collecte reproductibles sans dépendance externe ; contrôles documentaires exécutés, résultats dans `results/validation_collecte.md` et `.json`.

## Artefacts à lire

| Artefact | Rôle |
|---|---|
| README.md | Mission, contraintes, arborescence et reproduction |
| sources/enonce_extrait.md | Transcription des 21 diapositives et notes |
| data/source_extraction.json | Ordre réel, texte, tableau natif, notes et inventaire d’objets |
| data/audit_evidence.json ; data/incidents.json | P01–P15 et I01–I05 exacts et limites |
| data/financial_inputs.json | Données indicatives, unités et budget |
| data/candidate_measures.json | Catalogue année 1, non sélectionné |
| data/recovery_source_inputs.json | Tolérances, réplication et test de bascule |
| analysis/registre_preuves.md | Version lisible du registre documentaire |
| analysis/points_attention_source.md | Confusions à éviter et réserves de lecture |
| analysis/registre_hypotheses.md | Incertitudes, sans paramètres inventés |
| analysis/journal_decisions.md | Décisions de préparation et raisons |
| analysis/matrice_exigences_validation.md | 32 exigences, critères et états |
| slides/structure_proposee_22_slides.md | Structure proposée, pas présentation finale |
| results/validation_collecte.md | Contrôles réellement exécutés et limites |

`models/` et `deliverables/` sont volontairement vides à ce stade. Aucun PPTX final, PDF final, rapport Word ni site web n’a été créé.

## Décisions importantes

1. Un seul processus ISO/IEC 27005:2022 ; NIST SP 800-30 Rev. 1 approfondira identification/analyse. Aucun accès au standard ISO payant revendiqué.
2. Budget additionnel année 1 : **2 200 kMAD = 2 200 000 MAD** ; toutes les mesures du catalogue restent candidates. Leur somme de 3 670 kMAD ne constitue pas un plan retenu.
3. Maintenir séparés faits du cas, hypothèses, estimations et décisions proposées. Les futurs scores cibles ne représenteront pas des contrôles déjà mis en œuvre.
4. Ne pas confondre exposition/vol, alertes/incidents, déclarations suspectes/fraudes, absence de pièce/infraction établie, réplication/sauvegarde ou bascule/restauration sûre.
5. Le gabarit de restitution n’est pas fourni ; la structure de 22 diapositives est une proposition explicitement identifiée.
6. Les numéros Fxx/Mxx sont internes ; conserver les Pxx/Ixx originaux et les futurs R01–R12.

## Validations réalisées et limites

Les contrôles exécutés couvrent l’intégrité ZIP, les empreintes, le nombre et l’ordre des slides, la présence des identifiants, les transcriptions, les unités, le catalogue de coûts, les 22 entrées proposées et la durée de présentation. Lire le résultat exact dans `results/validation_collecte.md`.

**Lecture visuelle non accomplie :** le rendu COM PowerPoint a échoué (0x80070520). L’interface Windows de PowerPoint a pu être lancée, mais l’application s’est fermée pendant la tentative d’ouverture. Aucun fichier source n’a été ouvert avec succès dans PowerPoint et aucun rendu n’a été inspecté. Les schémas des diapositives 4 et 12 restent à vérifier visuellement avant de commencer l’analyse substantielle. L’extraction seule n’est pas présentée comme une validation visuelle.

## Questions et incertitudes ouvertes

- Horaires d’ouverture et fenêtres d’intervention non fournis ; ne pas inventer d’horaires.
- Statut IIV/SIS non établi ; pays du centre d’appels non indiqué ; pièces CNDP et contrats non joints.
- Recherche juridique officielle **non commencée** : au moins quatre obligations à vérifier, articles, dates d’entrée en vigueur et champ applicables au 30/11/2026. Ne pas appliquer automatiquement le RGPD au seul motif de l’hébergement européen.
- Rapports techniques détaillés non fournis ; efficacité et couverture des contrôles à apprécier prudemment.
- Fréquences futures à estimer et justifier ; I01 ne calibre pas directement le cœur compagnie.
- Unité « dossier concerné » à préciser ; documents/assurés/contrats différents. I03 historique 45 kMAD pour 3 h distinct du taux prospectif 30 kMAD/h.
- P05 n’établit pas la correction des huit correctifs du progiciel.
- Autorisation de dépenser et décisions d’acceptation restent du ressort du comité et des propriétaires fictifs ; notre mission consiste à proposer.

## Prochain sprint proposé

**Sprint 1 — Contexte, droit applicable et critères.** À démarrer lorsque l’utilisateur le demande, en commençant par réparer le préalable de visualisation des 21 slides et surtout des schémas 4 et 12.

Résultats attendus : contexte et parties prenantes, actifs/dépendances et C/I/D ; registre juridique officiel avec au moins quatre obligations, applicabilité conditionnelle 05-20/DNSSI/décret 2-24-921 ; critères V/I 1–5, agrégation, confiance A/B/C, acceptation/escalade et autorités. Mettre à jour les trois registres et la matrice des exigences.

Sprints ultérieurs possibles, sans les exécuter maintenant : identification des 12 scénarios et cotations ; quantification et Monte-Carlo ; traitement/budget/PRA/acceptation/KRI ; édition et vérification de la présentation finale avec préparation des questions.

Ne pas redemander le fichier original : il est accessible et conservé. Ne pas reprendre comme achevés des éléments marqués à produire. Attendre l’instruction de sprint après ce lot.
