# État du projet Kawkab Assurances

Mise à jour : **19 décembre 2026**, Africa/Casablanca. Arrêté : **30 novembre 2026**.

## État courant

**Sprint 7 achevé.** Présentation finale réelle sauvegardée : [PowerPoint éditable](deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx), **22 diapositives principales et 62 annexes**, couverture comprise dans les 22. Notes substantielles françaises et sources précises. Annexes masquées pendant le parcours principal, accessibles dans PowerPoint.

[Préparation orale](deliverables/Preparation_orale_Kawkab.md) : quatre consultants, **300 secondes chacun**, total **1 200 secondes / 20 minutes**, dix questions pour dix minutes. Chaque membre prépare l’ensemble du dossier. Aucun entraînement réel n’est prétendu.

## Vérification réellement effectuée

- **709/709 contrôles de restitution réussis**, [rapport](results/validation_sprint7.md).
- Fichier sauvegardé rouvert dans **PowerPoint 16.0**, toutes les diapositives rendues et affichées pour inspection visuelle. Relevé avec empreintes : `results/sprint7_visual_review.json`.
- Tableaux, diagrammes et quatre graphiques natifs, avec classeurs incorporés et sources. Sur une copie privée : modification des première/dernière cellules d’une table et d’une valeur de graphique, sauvegarde et réouverture vérifiées via API Office.
- Contrôle des notes de chaque diapositive, des sources, des chiffres et du total de temps. Aucun fichier aplati en images.
- Source originale, finance, critères, budget et scores préservés. Les écarts des anciens documents sont explicitement résolus par [la réconciliation](analysis/reconciliation_sprint7.md).
- La compatibilité Google Slides n’a pas été testée. Cette inspection de présentation ne prouve aucun contrôle de sécurité ni aucune capacité de reprise.

## Résultats et décisions conservés

Actuel/inhérent : **5 Critiques, 7 Élevés**. Cible conditionnelle : **3 Critiques, 8 Élevés, 1 Modéré**, confiance C. DP1 conditionnel, DP2 négatif. Aucune acceptation autorisée. Aucune baisse effective due à la rédaction de la restitution.

PA : **2 120 kMAD**, marge **80** sur **2 200**. M02/M03/M04/M05/M07/M09/M12 proposés. M10=150 reste non financé : ajout à PA donne **2 270**, besoin minimal supplémentaire **70** si toute marge disponible, sans couvrir les autres coûts inconnus.

R02 actuel : ALE **2 565,3 kMAD/an**, P95 **14 115,7**. R05 : **542,5**, P95 **979,3**. Deux simulations de 200 000 années sauvegardées, graines inchangées. Ni total de portefeuille, ni ALE cible, ni ROI garanti.

PRA R02 conçu, pas exécuté. Réplication 30 min, test 12 h/perte 1 h reconnus. Tolérances déclaration/paiement/émission 8/24/48 h et 30/60/240 min. Objectifs proposés RTO 6/18/36 h, RPO 15/30/120 min. Environnement propre, identités/clés/copies, rejeu et dépendances fournisseurs à prouver. Mobile hors test et rapport GED détaillé non joint.

Droit : J01–J12 retenus avec sources officielles et provisions. JC01–JC04 et notifications de rôle 05-20 restent conditionnels. Pas d’IIV présumée, pas de délai universel 72 h. Incertitudes de consolidation et dates opposables restent consignées, sans rétroactivité.

## Artefacts et reproduction

[README final](README.md), [plan](slides/plan_final.md), `slides/deck_content.json`, `slides/frozen_results.json`, `slides/build/input_manifest.json`, `slides/build_powerpoint.ps1`, `analysis/validate_sprint7.py` et [sources/calculs](deliverables/Kawkab_Sources_Calculs.zip).

Les anciens états ont été archivés avant modification dans `results/historique/avant_sprint7/`. Matrice finale : **75 exigences**. Décisions D67–D73 ajoutées. Les modèles et leur reproduction sont décrits dans `models/README.md`. Les générateurs antérieurs ne doivent pas écraser le suivi final sans réapplication des sprints suivants.

## Vérification de la consigne détaillée Sprint 7

La consigne détaillée a été rapprochée des livrables le **19 décembre 2026**. Le fichier final a été rouvert dans PowerPoint et ses **84 rendus régénérés** : leurs empreintes sont identiques aux images déjà inspectées. Les **709 contrôles** ont été rejoués avec succès. Critères, droit, notifications, portefeuille, objectifs de reprise, propositions de décision et hypothèses financières ont également été comparés aux données gelées, sans écart.

Les 22 principales incluent la couverture. R01–R12, preuves, références juridiques précises, hypothèses, simulations et reprise technique sont accessibles dans les notes et annexes. Le parcours prévu reste de 1 200 secondes, quatre séquences de 300 secondes, avec dix questions préparées. Le README contient les procédures de reproduction, de construction et les limites. Aucun nouveau calibrage ni changement de décision n’a été nécessaire pour cette vérification.

## Suite

Restitution et dossier académique terminés. Attendre une demande de correction ou de répétition. Les achats, notifications, consultations, exercices, restaurations et décisions d’acceptation restent à autoriser et exécuter par les responsables de Kawkab ; aucun n’a été réalisé par ces scripts.
