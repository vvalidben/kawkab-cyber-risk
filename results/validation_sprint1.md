# Vérification du Sprint 1

18 décembre 2026 — **36/36 contrôles réussis**.

Portée : fondation documentaire, sans validation d’une analyse de risque finale.

| Contrôle | Résultat | Éléments vérifiés |
|---|---|---|
| Original et copie identiques | OK | Comparaison SHA-256 aux deux chemins réels |
| Extraction et disposition liées à la source | OK | ca0924bde0508a08057916c014d69e8ccd8f727be1285567ec13569fd379fc3a |
| Paquet PowerPoint intègre | OK | CRC de toutes les entrées ZIP |
| 21 slides sources dans l’ordre réel | OK | presentation.xml et relations |
| Inventaire complet et titres exacts | OK | 21 entrées numérotées, titres confrontés à l’OOXML |
| Texte conservé dans l’ordre de lecture | OK | Aucun paragraphe source non vide absent de la version de lecture |
| Notes substantielles inventoriées | OK | 11 parties de notes ; aucun contenu substantiel détecté |
| Aucun objet visuel embarqué omis | OK | Pas de média, SmartArt ni graphique ; géométrie des formes conservée |
| Sept tableaux documentaires | OK | Trois audits, incidents, finances, catalogue, barème |
| 15 observations P uniques | OK | P01–P15 |
| 5 incidents/signaux I uniques | OK | I01–I05 |
| Champs complets des vingt entrées | OK | Source/date, observation, slide, étaye, limites et questions |
| Constats P transcrits exactement | OK | Comparaison au texte brut, sans reformuler les observations |
| Faits I et conséquences transcrits exactement | OK | Comparaison des deux champs à la source 08 |
| Dates inconnues conservées | OK | Aucune date individuelle d’incident ni de rapport non daté inventée |
| Aucune cotation dans les registres P/I | OK | Les registres contiennent des preuves et questions, aucun score |
| Inspection des schémas et du catalogue tracée | OK | Revues réellement effectuées, images et source reliées par empreintes ; pas rendu natif |
| Six flèches du schéma conservées | OK | Source 04 : six flèches horizontales vers la droite, sans liaison verticale inventée |
| Références transcrites sans vérification inventée | OK | Quatre blocs de références source 11 ; aucun article juridique validé dans ce sprint |
| Cinq coûts indicatifs et unités exactes | OK | MAD pour exposition ; kMAD pour autres taux/coûts ; source 09 |
| Montants complémentaires conservés | OK | Budget, seuil P03, pertes I02 et coût I03 ; aucun zéro attribué à I01 |
| Conversion explicite du budget | OK | 2 200 kMAD = 2 200 000 MAD |
| Douze mesures, coûts et unités présents | OK | Année 1, CAPEX + OPEX |
| Recalcul direct des cellules sources | OK | Douze cellules numériques du source, sans utiliser le total attendu comme entrée |
| Deux méthodes de somme concordantes | OK | 1 830 + 1 840 = 3 670 kMAD ; écart au total attendu nul |
| Écart au budget documenté | OK | Catalogue supérieur de 1 470 kMAD ; pas de prix forcé |
| Aucune mesure sélectionnée | OK | Catalogue séparé du futur plan |
| Barème de 20 points exact | OK | 2 + 3 + 4 + 3 + 4 + 1 + 1 + 2 |
| 36 exigences et champs de traçabilité | OK | EX01–EX32 conservés ; EX33–EX36 ajoutés |
| Numéros source/réponse valides | OK | Sources 01–21, réponses 01–22 ; hors-slides explicite si liste vide |
| Preuves disponibles effectivement présentes | OK | Fichiers de preuve existants ; ce rapport est écrit à la fin du contrôle |
| Structure de 22 slides et sujets 07/08 | OK | Structure explicite du Sprint 1 ; registres complets en annexe |
| 20 minutes et quatre voix | OK | 1 200 secondes ; 300 par voix ; 10 minutes de questions prévues |
| Fondation et lacunes documentées | OK | Mandat, exigences, sources et incertitudes maintenus |
| Travaux antérieurs préservés | OK | Historique avant augmentation du Sprint 1 |
| Aucune présentation finale ni modèle de risque produit | OK | Le Sprint 1 ne produit que la fondation documentaire et les vues de lecture source |

## Limites et suites

- Vues de lecture OOXML, pas ouverture ni rendu natif PowerPoint.
- Textes juridiques externes et pièces techniques détaillées non vérifiés.
- Aucun score, fréquence, ALE, sélection de mesure ou acceptation de risque produit.

Le sens des diagrammes 04 et 12 a été inspecté dans les vues OOXML affichées. La source reste conservée ; les échecs natifs antérieurs ne sont pas effacés. La réserve sur la fidélité du rendu natif est distincte de la compréhension documentaire désormais obtenue.

Les informations manquantes sont recensées dans le registre des hypothèses et les questions P/I. Elles ne sont pas remplacées par des faits supposés. Le prochain sprint n’est pas lancé automatiquement.
