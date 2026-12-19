# État du projet Kawkab Assurances

Mise à jour : **18 décembre 2026**, Africa/Casablanca. Arrêté du cas : **30 novembre 2026**, horizon actuel 01/12/2026–30/11/2027.

## Statut courant

**Sprint 6 achevé : PRA cyber R02, objectifs de reprise, exercices conçus, douze fiches de décision proposées, communication/consultation, notifications sourcées, dix KRI et revues produits.** **135/135 contrôles de conception/calcul réussis.** Aucun de ces contrôles n’est un exercice de restauration réelle.

Le PRA n’est pas prêt à une exécution sûre démontrée : environnement propre, identités/clés/copies, récupération fine, fournisseurs et capacités restent à prouver. Aucune restauration, bascule, reconnexion, notification, consultation, collecte KRI, réunion ou acceptation réellement exécutée/autorisée.

Le portefeuille PA reste **2 120 kMAD**, marge **80 kMAD** sur 2 200 ; M02/M03/M04/M05/M07/M09/M12 chiffrés proposés, pas contrôles disponibles présumés. M10=150 non retenu : ajout porterait à 2 270, dépassement minimal 70 si toute marge 80 disponible ; capacité et autres besoins non chiffrés peuvent ajouter un besoin. Aucun coût inconnu traité comme zéro.

Les états de risque du Sprint 5 restent : actuel 5 Critiques/7 Élevés, cible conditionnelle 3 Critiques/8 Élevés/1 Modéré, confiance C. DP1 conditionnel et DP2 négatif inchangés. Aucune baisse I/V ou ALE résiduelle due à la rédaction de PRA. Modèles financiers actuels, sources 21 slides/15P/5I, catalogue et critères v 1 préservés. Contrôles historiques :36/36,38/38,68/68,70/70,79/79 ; copies avant chaque sprint dans `results/historique/`.

## Rapprochement des faits et objectifs

| Sous-fonction | Maximum interruption P14 | Perte tolérée P14 | RTO proposé | RPO proposé |
|---|---:|---:|---:|---:|
| Déclaration SV01 seulement |8 h |30 min |6 h |15 min |
| Paiements SV02 seulement |24 h |1 h |18 h |30 min |
| Émission SV03 seulement |48 h |4 h |36 h |120 min |

RTO proposé laisse 25 % de réserve avant interruption maximale ; RPO proposé la moitié de la perte tolérée. Choix d’analyste à faire approuver/financer/tester, pas engagements acquis. Pas de tolérance inventée pour instruction, modification RIB, mobile, portail ou GED.

P11 : réplication 30 min. P13 : bascule progiciel 12 h et perte 1 h en mars 2026. Sous même périmètre,12 h dépasse les 8 h de déclaration de 4 h ;60 min dépasse 30 min de 30 min. Paiement : perte au seuil exact, pas marge ; émission : perte en deçà 4 h, sous réserve de portée. Le RTO métier cyber de chaque service demeure inconnu : test ordinaire, pas restauration saine ni reprise mobile. Cadence 30 min ne garantit pas point cohérent ou RPO 30, encore moins 15 min. Aucun motif du décalage 1 h n’est inventé sans PV détaillé.

## Livrables

| Fichier | Contenu |
|---|---|
| analysis/pra_cyber_R02.md ; data/cyber_recovery_plan.json |12 phases RC00–RC11,13 capacités,10 lacunes GR, rôles, portes de confiance, dépendances et retour au service |
| analysis/objectifs_reprise.md ; data/recovery_service_objectives.json |Faits 30 min/12 h/1 h, trois tolérances et objectifs, portée, marges et horloges |
| analysis/exercice_restauration_crise.md ; data/recovery_exercise_plan.json |EX01 technique M09/EX02 complet M10, sixinjections, participants, mesures, succès, échecs et rejeu ; résultatsnull |
| analysis/acceptations_proposees.md ; data/proposed_acceptance_records.json |12 décisions non approuvées, propriétaires/autorités, conditions, revue et échéances ; aucun D/signataire réel |
| analysis/communication_consultation.md ; data/communication_consultation_plan.json |9 circuits,6 consultations et 3 modèles, escalade interne distincte de notification externe |
| data/crisis_contacts_template.json |Annuaire par rôle à compléter : personne/suppléant/canal/mandat inconnus, pas faux contact |
| analysis/notifications_obligations.md ; data/notification_legal_register.json |SN01–SN04, huit règles, sources/articles, champs conditionnels et délais sans règle générique |
| sources/recherche_notifications_sprint6.md ; results/sprint6/notification_reading_record.json |Journal officiel et empreintes des pages ACAPS5/6 réellement relues ; dates/limites |
| analysis/kri_surveillance.md ; data/kri_register.json |10 indicateurs, formules/unités/sources/fréquences/propriétaires, seuils et réponses, qualité/facettes |
| analysis/revues_declencheurs.md ; data/review_monitoring_framework.json |5 périodicités et 8 déclencheurs, avis/délais internes et obligations séparés |
| analysis/governance_rules.py |Calculs d’horloges et délais, taux/facettes/valeur inconnue ; aucun accord ou contrôle du SI |
| data/risk_register.json ; data/treatment_roadmap.json |Références de gouvernance/reprise ajoutées seulement, cotes/choix/coûts inchangés |
| analysis/registre_hypotheses.md ; journal_decisions.md |H50–H60 et D56–D66 après historique |
| data/requirements_matrix.json ; analysis/matrice_exigences_validation.md |67 exigences suivies |
| results/validation_sprint6.* ; results/sprint6/preserved_inputs.json |Vérifications de conception et empreintes, pas mesure opérationnelle |

## Décisions et lacunes importantes

1. **Sécurité de restauration.** Ne pas déclarer Rabat propre parce qu’il est distant. Isoler/préserver, utiliser accès et environnement propres hors domaine compromis, choisir copie saine cohérente, restaurer images corrigées, rapprocher transactions, vérifier fournisseurs et obtenir les visas avant ouverture progressive. Empreinte correcte ne signifie pas absence de malware. Sans confiance suffisante, STOP et escalade/alternatives sûres.
2. **Identité et données.** Clés, privilèges et services récupérables sans AD compromis ; pas réutilisation de secrets/fédérations suspects. Données partagées restaurées à un point cohérent, pas trois dates contradictoires. Rapprocher paiements et relevés indépendants pour éviter doublons/RIBdétournés ; les 3 banques API ne sont pas présumées banques exécutantes.
3. **Horloges.** RTO depuis interruption jusqu’au minimum métier validé, détection/activation/rapprochement inclus ; RPO depuis dernier point propre récupérable, avant/après rejeu prouvé séparés. Horodatages avec fuseau,UTC/Africa-Casablanca ; inconnu pas 0. Un scénario accéléré ne prouve pas 36 h de reprise réelle.
4. **Fournisseurs/mobile.** PVGED détaillé non joint malgré test déclaré, contrat non vérifié ; mobile hors P13. Pas délai de 12 h transposé au cloud. DNS, certificats, clés, OTP si requis et dépendances réelles à qualifier ; canal non testé reste isolé. Aucun déplacement de données/pays improvisé sans conformité.
5. **Exercices.** EX01 relève du test M09 sous devis/périmètre, pas PCA complet ; EX02 nécessite M10 et ressources. Aucune interruption planifiée en ouverture agences/centre d’appels. Laboratoire isolé sans impact à prouver, sinon fenêtre hors ouverture ; échec bloque crédit cible et déclenche correction/retest. Cycle annuel ACAPS art. 16 et dates réelles à vérifier, pas report automatique à M8.
6. **Acceptations.** Dix bornes Critiques suivent Conseil, R05/R10Élevées DG sous délégation. Tous restent non approuvés. Revue dossiers 23/12/2026 proposée, non programmée ; D réel absent, dates effectives nulles. Après signature licite : plafonds 30/revue 7 ou 90/revue 30 jours calendaires, événement/échéance plus proche prime ; pas prolongation 12 mois par le programme.
7. **Notifications.** ACAPS art. 17 communication appropriée/opportune, pas délai numérique universel. 05-20 art. 8/14,27,30 et 33 conditionnels aux statuts/rôles ; art. 33 complète JC04 pour prestataires numériques significatifs sans imposer IIV à tout opérateur. 09-08 art. 15 concerne changements de traitement déclarés ; aucune règle générale 72 h de violation identifiée dans ce texte. Récépissé 24 h art. 19, délai 15 jours du rapport d’audit et RGPD reproduit dans un rapport CNDP ne sont pas délais d’incident Kawkab.
8. **KRI.** P05 huitretards cœur est une baseline source, pas nouveau scan ; données 30 jours fraude inconnues malgré 14 cas annuels ;1 900 suspects pasfraudes avérées. K05 âge point propre, K06RTO cyber et pourcentage K07 sont non mesurables sans preuve/périmètre ; pas vert. K09 seuils de canal sont alarmes internes, pas MTDP14. Sources locales/PAM/CSPM non automatiquement intégrées au SOC ; M01 reste exclu.
9. **Budget et gouvernance.** Cleanroom/capacité, rejeu fin, contrats/contacts, ressources et journaux restent à prouver/chiffrer. Le plan ne les achète pas. Conformité qualifie champ/destinataires et mandats avant incident ; un visa interne ne retarde jamais obligation externe applicable. Pas de notification envoyée.

## Vérification et reproduction

Depuis `kawkab-cyber-risk/` : `python -X utf8 analysis/build_sprint6_recovery.py`, puis `build_sprint6_governance.py`, `update_sprint6_tracking.py` et `validate_sprint6.py` dans ce même dossieranalysis. Bibliothèque standard Python seulement. Les contrôles portent sur conservation des sources, budget/cotes inchangés, calculs et règles, références et conception ; ils n’exécutent ni test de restauration ni transmission externe.

Les pages officielles déjà archivées ACAPS5/6 ont été réellement réaffichées et lues ; nouvelle recherche ciblée sur sources officielles consignée. Aucune certification exhaustive de droit/contrat, date opposable supplémentaire, nom/téléphone interne ou capacité non fournie inventés. Les réserves des sprints précédents demeurent.

## Prochain sprint — attendre la consigne

**Sprint 7 proposé : restitution finale en 22 slides et annexes**, avec réconciliation des sources, limites, budget, décisions et préparation des quatre intervenants selon votre prochaine demande. Le présent sprint ne produit pas encore le deck et n’autorise aucune mise en œuvre, invitation ou notification réelle.
