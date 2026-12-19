# Lecture de l’architecture et des dépendances

Provenance : diapositives sources **03, 04, 05–07 et 12**. Ce document décrit le cas ; il ne cote aucun risque et ne complète pas les flux manquants par invention.

## Vérification des schémas

Le 18 décembre 2026, les vues `sources/lecture_formes/source_04.png` et `source_12.png` ont été produites puis inspectées visuellement. Elles reprennent les libellés, positions, rotations et flèches de l’OOXML original. Le catalogue de la slide 10 a également été inspecté dans `source_10.png` pour vérifier l’association des mesures et des coûts.

Ces images sont des **vues de lecture des formes**, pas des rendus natifs PowerPoint. Le dessin des polices, des retours à la ligne et des détails décoratifs peut différer ; aucun nouveau contenu métier n’a été ajouté. L’inventaire XML a vérifié qu’il n’y avait pas d’image, SmartArt ou graphique embarqué à interpréter séparément. L’échec d’ouverture native antérieur reste consigné ; il n’empêche plus la lecture documentaire du sens des deux schémas.

## Diapositive 04 : neuf blocs et six flèches

Le dessin dispose trois colonnes de trois blocs. Les six flèches horizontales vont de gauche à droite, par rangée :

| Rangée | Bloc de gauche | Bloc intermédiaire | Bloc de droite |
|---|---|---|---|
| Haute | Assurés / appli mobile | Passerelle API / WAF | Progiciel contrats / sinistres |
| Centrale | Agents & courtiers (portail) | Réseau interne / IAM | Bases assurés / GED cloud |
| Basse | Centre d’appels / experts | Accès éditeur / prestataires | Sauvegardes / site secours |

La slide précise : « Les liens représentent les dépendances logiques ; aucun détail d’exploitation technique n’est fourni. » Ces chaînes sont la **transcription du dessin simplifié**. Elles n’établissent pas que le centre d’appels passe techniquement par un compte éditeur, qu’il accède directement aux sauvegardes ou que le portail ne dépend pas du progiciel. Elles ne sont pas un diagramme de flux exhaustif, une topologie réseau ni une matrice d’habilitation.

Le schéma n’a pas de flèche verticale entre les blocs de droite. Ne pas en inventer ni considérer l’absence de trait comme une absence de dépendance métier.

Le bandeau inférieur énumère les dépendances transversales suivantes : **annuaire, DNS, réseau, journaux SOC, banques partenaires (API), SMS OTP et sauvegardes**. La présence de « WAF » et « SMS OTP » dans ce schéma ne prouve ni leur périmètre, ni leur configuration, ni leur efficacité. Elle ne contredit pas P02 : la MFA n’est prouvée que pour le VPN salariés.

## Dépendances textuelles complémentaires, distinctes des flèches

| Élément établi | Source | Limite à garder |
|---|---|---|
| Production Casablanca, secours Rabat ; GED et appli chez un hébergeur en Europe | 03 | Pays précis, région cloud, architecture et contrats non fournis |
| 420 intermédiaires sur le portail et trois banques via API | 03 | Volumes et périmètres d’habilitation par partenaire inconnus |
| Postes agents hors domaine non gérés par la compagnie | P01, 05 | Mesures prises par chaque agent non documentées |
| Éditeur connecté au progiciel via un compte partagé pour les correctifs | P05, 05 | Chemin d’accès, privilèges et restrictions non fournis |
| Centre d’appels à l’étranger capable de modifier les RIB | P08, 06 | Pays, identité technique et validation métier non détaillés |
| SOC externalisé 24/7, sans journaux cloud et portail | 03, P09, 06 | Pas de preuve de détection sur ces périmètres |
| Progiciel répliqué vers Rabat toutes les 30 minutes | P11, 07 | Réplication ne démontre pas sauvegarde isolée ou reprise saine |
| Sauvegardes gérées via l’annuaire ; administrateurs cloud capables de supprimer les copies cloud | P12, 07 | Autres copies, comptes d’urgence et immutabilité non documentés |

Les dépendances techniques fines à obtenir sont notamment : flux applicatifs et banques, DNS/annuaire, réseau intersites, administration cloud, clés et secrets, services OTP, chaîne de sauvegarde, prestataires et conditions de rétablissement. Elles seront étudiées sans affirmer qu’elles sont déjà sécurisées.

## Diapositive 12 : une démarche et deux décisions

La disposition du schéma signifie :

1. Établir le contexte.
2. Conduire l’appréciation, composée de l’identification, de l’analyse et de l’évaluation.
3. Décider si cette appréciation est satisfaisante. Sinon, revoir le contexte ou l’analyse.
4. Traiter le risque.
5. Décider si le résiduel est acceptable. Sinon, proposer un nouveau traitement ou un arbitrage.
6. Soumettre l’acceptation aux propriétaires des risques.

Les deux bandes verticales, « Communication et consultation » et « Surveillance et revue », couvrent toutes ces étapes. Elles ne sont pas des tâches à ajouter seulement à la conclusion. Les activités 2–4 sont affichées côte à côte sous le libellé « Appréciation du risque » ; ce sont les composantes de la même démarche. Les flèches descendantes conduisent aux décisions puis au traitement et à l’acceptation. Les retours en cas de réponse négative sont indiqués dans les libellés orange.

Le rôle de NIST est explicitement limité à approfondir l’identification et l’analyse au sein de cette démarche. Cette lecture provient de l’énoncé ; elle n’est pas une citation de clauses du standard ISO payant.
