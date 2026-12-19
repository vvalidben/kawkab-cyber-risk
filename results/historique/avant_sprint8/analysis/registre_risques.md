# Registre de risques Kawkab — état courant Sprint 5

Réparations IR01–IR06, évaluation et cibles conditionnelles documentées. Les anciens registres sont archivés ; sourceP/I et critères v1 inchangés. Aucune mesure catalogue réellement mise en œuvre.

[Évaluation et DP1](evaluation_risques.md) · [Portefeuille](portefeuille_traitement.md) · [Budget](budget_traitement.md) · [Cibles et DP2](registre_residuel_cible.md) · [Finance exécutée Sprint 4](quantification_financiere.md)

## R01 — Consultation illicite par un compte intermédiaire compromis

**Processus :** Émettre, gérer et consulter les contrats ; Servir la relation assurés et intermédiaires par les canaux
**Actifs métier :** B01, B02 ; supports T04, T07, T16, T18 ; dépendances PR07, PR05.
**Propriétaire proposé :** Distribution.
**Menace/événement :** Cybercriminel obtenant les secrets d’un agent général ou courtier ; Ouverture d’une session usurpée et lecture non autorisée de contrats.
**Condition :** Mot de passe seul sur portail ; 140 comptes partagés ; journalisation portail hors SOC. Le poste agent n’est pas géré par Kawkab.
**Chemin :** Vol ou réutilisation d’un secret sur poste agent (voie hypothétique) → Authentification au portail sous identité d’un intermédiaire → Consultation d’un lot de contrats accessible à ce compte → Atteinte à la confidentialité et aux droits des assurés.
**Conséquence :** Divulgation de données contractuelles et réponse aux personnes ; la modification de RIB et l’API bancaire relèvent d’autres scénarios.
**Preuves :** P01, P02, P09 ; incidents I05 ; slides 3, 4, 5, 6, 8.
**Contrôles existants :** C03, C10 ; catalogue futur distinct.
**Droit :** J01, J08, J10 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V5/I3/S15 — Élevé ; confiance C.
**V :** Sans barrière d’authentification créditée, hypothèse élevée 85 % sur un an dans ce réseau de 420 intermédiaires ; I05 motive le scénario, pas ce taux.
**Probabilité annuelle de travail bas/central/haut :** 50 % / 85 % / 99 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut2). |
| Financier | 1 / 3 / 3 | Coût par épisode supposé 300–800 kMAD de réponse F03, central500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur. |
| Confidentialité/vie privée | 2 / 3 / 4 | Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes. |
| Intégrité/fraude | 1 / 1 / 1 | Lecture seule dans cette frontière, pas modification de droits. |
| Juridique | 2 / 3 / 3 | De l’écart interne à une atteinte substantielle aux droits, niveau3 conditionnel ; aucune amende présumée. |
| Réputation | 2 / 3 / 4 | Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés. |
S central = V5 × max des six impacts I3 = 15. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V5/I3/S15 — Élevé ; confiance C.
**V :** Révision Sprint 5 : contrôle constaté mais aucune ampleur de réduction annuelle démontrée. Retrait du crédit numérique de jugement ; valeurs de travail de l’inhérent conservées par prudence, non preuve d’absence d’effet. Le mot de passe existe, sans efficacité mesurée contre secrets volés et comptes partagés.
**Probabilité annuelle de travail bas/central/haut :** 50 % / 85 % / 99 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut2). |
| Financier | 1 / 3 / 3 | Coût par épisode supposé 300–800 kMAD de réponse F03, central500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur. |
| Confidentialité/vie privée | 2 / 3 / 4 | Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes. |
| Intégrité/fraude | 1 / 1 / 1 | Lecture seule dans cette frontière, pas modification de droits. |
| Juridique | 2 / 3 / 3 | De l’écart interne à une atteinte substantielle aux droits, niveau3 conditionnel ; aucune amende présumée. |
| Réputation | 2 / 3 / 4 | Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés. |
V5 × max des six dimensions I3 = 15 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V3/I3/S9 — Modéré ; confiance C.
**V :** MFA portail, fin du partage et PAM réduiraient les accès usurpés. Vol de session et postes agents non gérés persistent ; M11/M01 non financés.
**Probabilité annuelle de travail bas/central/haut :** 5 % / 30 % / 75 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Gravité conditionnelle conservée : Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut2). Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 3 / 3 | Gravité conditionnelle conservée : Coût par épisode supposé 300–800 kMAD de réponse F03, central500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 2 / 3 / 4 | Gravité conditionnelle conservée : Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 1 / 1 | Gravité conditionnelle conservée : Lecture seule dans cette frontière, pas modification de droits. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 3 | Gravité conditionnelle conservée : De l’écart interne à une atteinte substantielle aux droits, niveau3 conditionnel ; aucune amende présumée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V3 × I3 = 9, brut Modéré, décision Modéré après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** Révision Sprint 5 : crédit numérique retiré, aucun écart de V/I établi ; contrôle existant reconnu avec limites de preuve.
**Cible conditionnelle :** Collecter essais de contournement, couverture et incidents/volumes ; la plage reste hypothèse TR01, pas effet mesuré.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R02 — Rançongiciel sur le cœur métier à Casablanca

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats
**Actifs métier :** B02, B03, B04 ; supports T01, T02, T07, T09, T10, T11, T12, T15, T18, T20, T21 ; dépendances PR01, PR02, PR05.
**Propriétaire proposé :** Sinistres ; coordination DG des services partagés.
**Menace/événement :** Groupe criminel de rançongiciel ; Chiffrement des systèmes de production supportant le cœur métier.
**Condition :** Couverture EDR partielle, accès et correctifs à qualifier ; copies et identité d’administration peuvent partager la compromission.
**Chemin :** Compromission d’un poste ou identifiant (vecteur non établi) → Accès et propagation hypothétiques vers le cœur → Chiffrement/arrêt du cœur et des traitements dépendants → Reprise de confiance lente ou impossible si branche R12 activée.
**Conséquence :** Arrêt des déclarations, paiements et émission, pertes d’exploitation et reconstruction. L’exfiltration n’est pas ajoutée automatiquement.
**Preuves :** P01, P02, P05, P09, P11, P12, P13, P14, P15 ; incidents I01 ; slides 3, 4, 5, 6, 7, 8.
**Contrôles existants :** C01, C02, C06, C10, C12, C14, C15 ; catalogue futur distinct.
**Droit :** J01, J05, J07, J08, J09, J10 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I5/S15 — Critique ; confiance C.
**V :** 35 % de travail ; vecteurs plausibles mais aucune fréquence centrale disponible. I01 ne permet pas d’extrapoler une attaque centrale annuelle.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Durée centrale48 h, tolérance déclarations8 h P14 : ratio6 →5 ; bas12 h →4, haut96 h →5. Le test12 h P13 n’est pas un engagement de reprise cyber. |
| Financier | 3 / 5 / 5 | Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade. |
| Confidentialité/vie privée | 1 / 1 / 2 | Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne2. |
| Intégrité/fraude | 2 / 3 / 4 | Reconstruction et transactions en attente, central3 ; lot non réconciliable au haut4. Perte irrécouvrable systémique non présumée. |
| Juridique | 2 / 3 / 4 | Conséquence réglementaire conditionnelle jusqu’au contrôle matériel4 ; pas de sanction certaine. |
| Réputation | 2 / 3 / 4 | Communauté régionale au central, publicité nationale au haut ; durées hypothétiques. |
S central = V3 × max des six impacts I5 = 15. Bande brute Élevé, bande de décision Critique après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I5/S15 — Critique ; confiance C.
**V :** EDR, MFA VPN et SOC sont reconnus, mais couverture et efficacité sur cette chaîne non démontrées. Même V3 central et bornes ; aucune remise numérique automatique.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Durée centrale48 h, tolérance déclarations8 h P14 : ratio6 →5 ; bas12 h →4, haut96 h →5. Le test12 h P13 n’est pas un engagement de reprise cyber. |
| Financier | 3 / 5 / 5 | Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade. |
| Confidentialité/vie privée | 1 / 1 / 2 | Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne2. |
| Intégrité/fraude | 2 / 3 / 4 | Reconstruction et transactions en attente, central3 ; lot non réconciliable au haut4. Perte irrécouvrable systémique non présumée. |
| Juridique | 2 / 3 / 4 | Conséquence réglementaire conditionnelle jusqu’au contrôle matériel4 ; pas de sanction certaine. |
| Réputation | 2 / 3 / 4 | Communauté régionale au central, publicité nationale au haut ; durées hypothétiques. |
V3 × max des six dimensions I5 = 15 ; brut Élevé, décision Critique. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I5/S10 — Critique ; confiance C.
**V :** Réduction des entrées par privilèges/patchs et des échecs de copie ; M09 ne supprime pas l’infection. EDR/SOC étendus et exercice M10 absents.
**Probabilité annuelle de travail bas/central/haut :** 4 % / 15 % / 40 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Gravité conditionnelle conservée : Durée centrale48 h, tolérance déclarations8 h P14 : ratio6 →5 ; bas12 h →4, haut96 h →5. Le test12 h P13 n’est pas un engagement de reprise cyber. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 3 / 5 / 5 | Gravité conditionnelle conservée : Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 1 / 2 | Gravité conditionnelle conservée : Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne2. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 2 / 3 / 4 | Gravité conditionnelle conservée : Reconstruction et transactions en attente, central3 ; lot non réconciliable au haut4. Perte irrécouvrable systémique non présumée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Conséquence réglementaire conditionnelle jusqu’au contrôle matériel4 ; pas de sanction certaine. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Communauté régionale au central, publicité nationale au haut ; durées hypothétiques. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** T-M02/T-M04/T-M09 ; aucune baisse I5 car retour métier propre total dans tolérances non démontré, ni mode dégradé financé.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

**Finance actuelle (Sprint 4 inchangé) :** SLE 5640.0 kMAD/événement, ARO 0.4548/an, ALE 2565.27 kMAD/an. Pas de cible financière calculée.

## R03 — Altération de garanties via un accès privilégié éditeur

**Processus :** Émettre, gérer et consulter les contrats
**Actifs métier :** B02 ; supports T01, T02, T07, T14, T18 ; dépendances PR02, PR01, PR05.
**Propriétaire proposé :** Distribution.
**Menace/événement :** Prestataire malveillant ou attaquant contrôlant son compte partagé ; Modification clandestine de contrats ou garanties par l’accès éditeur.
**Condition :** Compte éditeur partagé P05, traçabilité individuelle insuffisante ; privilèges d’écriture effectifs à confirmer.
**Chemin :** Compromission ou abus de l’accès éditeur → Session privilégiée partagée supposée capable d’écrire → Modification d’un lot de garanties sans attribution fiable → Droits erronés, litiges et travail de rapprochement.
**Conséquence :** Erreurs de couverture et droits contractuels ; atteinte à l’intégrité indépendante d’un chiffrement ou d’un détournement de RIB.
**Preuves :** P05, P09 ; incidents aucun direct ; slides 3, 4, 5, 6.
**Contrôles existants :** C01, C02, C06, C10, C17 ; catalogue futur distinct.
**Droit :** J01, J05, J06, J08, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I4/S12 — Élevé ; confiance C.
**V :** 35 % de travail, faute de fréquence d’abus ou de cartographie des droits ; scénario suppose l’écriture possible.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Interruption de l’émission hypothétique8 h sur 48 h →2 ; haut48 h sur 48 h →3. |
| Financier | 2 / 3 / 4 | Réponse et correction supposées500 kMAD →3 ; bas100, haut1 500. Aucun tarif de fraude RIB transposé. |
| Confidentialité/vie privée | 1 / 2 / 3 | Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut. |
| Intégrité/fraude | 3 / 4 / 4 | Lot hypothétique101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté. |
| Juridique | 2 / 3 / 4 | Atteinte substantielle aux obligations et droits au central ; conséquence4 seulement conditionnelle. |
| Réputation | 2 / 3 / 4 | Litiges limités au central communauté30 jours, haut national ; hypothèses à valider. |
S central = V3 × max des six impacts I4 = 12. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I4/S12 — Élevé ; confiance C.
**V :** Scan des correctifs, SOC et séparation de directions ne prouvent ni PAM ni double contrôle des écritures. Valeurs inchangées ; risque à reconfigurer si l’éditeur ne peut pas écrire.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Interruption de l’émission hypothétique8 h sur 48 h →2 ; haut48 h sur 48 h →3. |
| Financier | 2 / 3 / 4 | Réponse et correction supposées500 kMAD →3 ; bas100, haut1 500. Aucun tarif de fraude RIB transposé. |
| Confidentialité/vie privée | 1 / 2 / 3 | Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut. |
| Intégrité/fraude | 3 / 4 / 4 | Lot hypothétique101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté. |
| Juridique | 2 / 3 / 4 | Atteinte substantielle aux obligations et droits au central ; conséquence4 seulement conditionnelle. |
| Réputation | 2 / 3 / 4 | Litiges limités au central communauté30 jours, haut national ; hypothèses à valider. |
V3 × max des six dimensions I4 = 12 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I4/S8 — Élevé ; confiance C.
**V :** Accès éditeur nominatifs, temporaires, contrôlés et trace des changements ; clauses seules ne valent pas contrôle technique.
**Probabilité annuelle de travail bas/central/haut :** 4 % / 15 % / 60 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Gravité conditionnelle conservée : Interruption de l’émission hypothétique8 h sur 48 h →2 ; haut48 h sur 48 h →3. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 2 / 3 / 4 | Gravité conditionnelle conservée : Réponse et correction supposées500 kMAD →3 ; bas100, haut1 500. Aucun tarif de fraude RIB transposé. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 2 / 3 | Gravité conditionnelle conservée : Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 3 / 4 / 4 | Gravité conditionnelle conservée : Lot hypothétique101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Atteinte substantielle aux obligations et droits au central ; conséquence4 seulement conditionnelle. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Litiges limités au central communauté30 jours, haut national ; hypothèses à valider. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** T-M02/T-M04, autorisations d’écriture réelles et tests d’abus ; lot altérable toujours potentiellement2 000, I4 conservé.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R04 — Panne du cœur par exploitation d’un correctif critique en retard

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats
**Actifs métier :** B02, B03, B04 ; supports T01, T02, T09, T10, T11, T18, T21 ; dépendances PR01, PR02, PR05.
**Propriétaire proposé :** Sinistres ; coordination DG des services partagés.
**Menace/événement :** Attaquant exploitant une vulnérabilité logicielle critique ; Déni de service logiciel ou crash du cœur sans chiffrement.
**Condition :** 41 correctifs critiques en retard dont huit cœur ; CVE, exposition et exploitabilité non fournies ; responsabilité éditeur ne prouve pas résolution.
**Chemin :** Atteinte d’une interface vulnérable supposée accessible → Exploitation d’un défaut critique non corrigé → Crash/dégradation du cœur ; même défaut possible sur secours → Interruption des traitements métier au-delà des tolérances.
**Conséquence :** Indisponibilité des traitements centraux et réconciliation des opérations interrompues.
**Preuves :** P01, P05, P09, P11, P13, P14 ; incidents aucun direct ; slides 3, 4, 5, 6, 7.
**Contrôles existants :** C01, C02, C06, C10, C12, C14 ; catalogue futur distinct.
**Droit :** J01, J08, J09, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I5/S15 — Critique ; confiance C.
**V :** 35 % de travail ; criticité et retard ne prouvent pas atteignabilité ni exploit connu. Fourchette large, requalification nécessaire après inventaire CVE.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 3 / 5 / 5 | Hypothèses8/24/72 h ; sur déclaration8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule12 h à une vulnérabilité commune. |
| Financier | 3 / 4 / 5 | Repère F02 : 24×120=2 880 kMAD →4 ; bas8×120=960 →3 ; haut72×120=8 640 →5. |
| Confidentialité/vie privée | 1 / 1 / 1 | Déni de service borné : aucune lecture de données dans cette chaîne. |
| Intégrité/fraude | 1 / 2 / 3 | Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée. |
| Juridique | 2 / 3 / 4 | Conséquence de continuité et droits conditionnelle3, pas d’illégalité déjà constatée. |
| Réputation | 2 / 3 / 4 | Atteinte à la confiance supposée communauté au central, nationale au haut. |
S central = V3 × max des six impacts I5 = 15. Bande brute Élevé, bande de décision Critique après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I5/S15 — Critique ; confiance C.
**V :** La découverte des retards n’est pas leur correction. EDR/SOC et réplication ne démontrent pas blocage du défaut ou secours exempt. Aucun gain chiffré.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 3 / 5 / 5 | Hypothèses8/24/72 h ; sur déclaration8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule12 h à une vulnérabilité commune. |
| Financier | 3 / 4 / 5 | Repère F02 : 24×120=2 880 kMAD →4 ; bas8×120=960 →3 ; haut72×120=8 640 →5. |
| Confidentialité/vie privée | 1 / 1 / 1 | Déni de service borné : aucune lecture de données dans cette chaîne. |
| Intégrité/fraude | 1 / 2 / 3 | Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée. |
| Juridique | 2 / 3 / 4 | Conséquence de continuité et droits conditionnelle3, pas d’illégalité déjà constatée. |
| Réputation | 2 / 3 / 4 | Atteinte à la confiance supposée communauté au central, nationale au haut. |
V3 × max des six dimensions I5 = 15 ; brut Élevé, décision Critique. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I5/S10 — Critique ; confiance C.
**V :** Fermeture des retards et gestion durable réduiraient le succès d’exploitation ; ni tous les nouveaux défauts ni la récidive ne sont éliminés.
**Probabilité annuelle de travail bas/central/haut :** 4 % / 15 % / 40 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 3 / 5 / 5 | Gravité conditionnelle conservée : Hypothèses8/24/72 h ; sur déclaration8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule12 h à une vulnérabilité commune. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 3 / 4 / 5 | Gravité conditionnelle conservée : Repère F02 : 24×120=2 880 kMAD →4 ; bas8×120=960 →3 ; haut72×120=8 640 →5. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 1 / 1 | Gravité conditionnelle conservée : Déni de service borné : aucune lecture de données dans cette chaîne. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 2 / 3 | Gravité conditionnelle conservée : Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Conséquence de continuité et droits conditionnelle3, pas d’illégalité déjà constatée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Atteinte à la confiance supposée communauté au central, nationale au haut. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** Rescans et non-régression sur production/secours, preuves de restauration ; I5 conservé faute de délai métier vérifié.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R05 — Détournement d’un paiement par changement frauduleux de RIB

**Processus :** Modifier les coordonnées de paiement et régler les sinistres
**Actifs métier :** B01, B03, B04 ; supports T01, T03, T07, T17, T20 ; dépendances PR04, PR01, PR11.
**Propriétaire proposé :** Sinistres.
**Menace/événement :** Fraudeur externe, employé ou opérateur de centre d’appels complice/compromis ; Validation et exécution d’un règlement légitime vers un RIB substitué.
**Condition :** Un gestionnaire crée le bénéficiaire et valide seul <=50 kMAD ; centre étranger modifie les RIB ; vérification indépendante non établie.
**Chemin :** Obtention d’une modification de RIB via centre, mobile ou autre canal → Enregistrement du bénéficiaire frauduleux → Validation insuffisamment indépendante → Un paiement légitime part au fraudeur, reste à indemniser/récupérer.
**Conséquence :** Perte nette sur un paiement détourné et contestation de l’assuré ; le dossier assuré peut être légitime.
**Preuves :** P03, P08 ; incidents I02 ; slides 3, 4, 5, 6, 8.
**Contrôles existants :** C04, C09, C17 ; catalogue futur distinct.
**Droit :** J01, J05, J06, J08, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V5/I3/S15 — Élevé ; confiance C.
**V :** Révision Sprint 5 : même calibration prospective de travail que l’actuel, en absence de mesure du bénéfice des contrôles retirés. Ne pas conserver un ancien point90 % inférieur àla projection actuelle99,9918 % ; contre-factuel toujours de confiance C.
**Probabilité annuelle de travail bas/central/haut :** 60 % / 99,9918 % / 99,9999 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée. |
| Financier | 1 / 1 / 1 | Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de 14 cas, jamais perte unique. Le seuil50 n’est pas plafond universel. |
| Confidentialité/vie privée | 1 / 2 / 3 | Données d’identité/RIB d’une victime, gravité élevée supposée : niveau2 ; haut plusieurs personnes <=100 de gravité élevée →3. |
| Intégrité/fraude | 3 / 3 / 3 | Un paiement non autorisé suffit au niveau3 de la grille, indépendamment de son montant. |
| Juridique | 2 / 3 / 3 | Paiement indu et atteinte substantielle aux droits : conséquence3 conditionnelle, non constat juridique d’une infraction de Kawkab. |
| Réputation | 1 / 2 / 3 | Litige individuel au central ; campagne liée médiatisée au haut3 sans national présumé. |
V5 × max des six dimensions I3 = 15 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Actuel :** V5/I3/S15 — Élevé ; confiance C.
**V :** Révision Sprint 5 : point central aligné sur le Gamma-Poisson du Sprint 4, sous stationnarité et prior subjectif. Ce n’est pas une mesure empirique de 99,9918 %. Bas60 % conservé comme scénario de rupture de régime ; haut99,9999 % de précaution. Plage non statistique, V5 central inchangé.
**Probabilité annuelle de travail bas/central/haut :** 60 % / 99,9918 % / 99,9999 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée. |
| Financier | 1 / 1 / 1 | Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de 14 cas, jamais perte unique. Le seuil50 n’est pas plafond universel. |
| Confidentialité/vie privée | 1 / 2 / 3 | Données d’identité/RIB d’une victime, gravité élevée supposée : niveau2 ; haut plusieurs personnes <=100 de gravité élevée →3. |
| Intégrité/fraude | 3 / 3 / 3 | Un paiement non autorisé suffit au niveau3 de la grille, indépendamment de son montant. |
| Juridique | 2 / 3 / 3 | Paiement indu et atteinte substantielle aux droits : conséquence3 conditionnelle, non constat juridique d’une infraction de Kawkab. |
| Réputation | 1 / 2 / 3 | Litige individuel au central ; campagne liée médiatisée au haut3 sans national présumé. |
V5 × max des six dimensions I3 = 15 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V5/I3/S15 — Élevé ; confiance C.
**V :** Double validation et vérification du bénéficiaire réduiraient le taux de succès, mais la probabilité d’au moins un cas peut rester>=80 % ; aucun crédit numérique de V sans calibration.
**Probabilité annuelle de travail bas/central/haut :** 60 % / 99,9918 % / 99,9999 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Gravité conditionnelle conservée : Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 1 / 1 | Gravité conditionnelle conservée : Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de 14 cas, jamais perte unique. Le seuil50 n’est pas plafond universel. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 2 / 3 | Gravité conditionnelle conservée : Données d’identité/RIB d’une victime, gravité élevée supposée : niveau2 ; haut plusieurs personnes <=100 de gravité élevée →3. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 3 / 3 / 3 | Gravité conditionnelle conservée : Un paiement non autorisé suffit au niveau3 de la grille, indépendamment de son montant. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 3 | Gravité conditionnelle conservée : Paiement indu et atteinte substantielle aux droits : conséquence3 conditionnelle, non constat juridique d’une infraction de Kawkab. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 1 / 2 / 3 | Gravité conditionnelle conservée : Litige individuel au central ; campagne liée médiatisée au haut3 sans national présumé. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V5 × I3 = 15, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Élevé interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V5 et I3 inchangés ; p actuel chiffré affiné par le modèle du Sprint 4 et confiance V portée à C, sans effet de contrôle nouvellement mesuré.
**Cible conditionnelle :** T-M03 tous canaux, rapprochement des 14 cas, overrides et dépendance des validateurs ; taux futur à établir avant franchissement d’un seuil V.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; DG sous délégation Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

**Finance actuelle (Sprint 4 inchangé) :** SLE 42.38 kMAD/événement, ARO 12.8/an, ALE 542.48 kMAD/an. Pas de cible financière calculée.

## R06 — Lecture inter-banques via l’autorisation défaillante des API

**Processus :** Émettre, gérer et consulter les contrats ; Servir la relation assurés et intermédiaires par les canaux
**Actifs métier :** B01, B02 ; supports T01, T05, T18 ; dépendances PR06, PR01, PR05.
**Propriétaire proposé :** Distribution.
**Menace/événement :** Utilisateur bancaire autorisé dans son périmètre ou détenteur de son jeton ; Lecture de contrats d’une autre banque par référence d’objet.
**Condition :** Test juin2026 : contrôle d’autorisation inter-banques défaillant ; aucun retest de correction fourni.
**Chemin :** Authentification légitime d’un partenaire bancaire → Changement d’identifiant de contrat dans une requête (hypothèse de chemin) → Autorisation de périmètre insuffisante → Lecture hors portefeuille et divulgation à un tiers bancaire.
**Conséquence :** Exposition de données contractuelles entre partenaires ; aucune modification de paiement présumée.
**Preuves :** P06, P09 ; incidents aucun direct ; slides 3, 4, 6.
**Contrôles existants :** C07, C10, C16 ; catalogue futur distinct.
**Droit :** J01, J08, J10 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V4/I4/S16 — Critique ; confiance C.
**V :** Probabilité centrale60 % proposée : défaut démontré en test, exposition active et utilisateurs effectifs inconnus. Aucun incident réel extrapolé du test.
**Probabilité annuelle de travail bas/central/haut :** 20 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Lecture seule, pas interruption au central ; investigation peut perturber au haut2. |
| Financier | 1 / 3 / 4 | Réponse supposée500 kMAD (F03), haut1 500 si extension ; estimation de travail, sans tarif par contrat. |
| Confidentialité/vie privée | 3 / 4 / 4 | 300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue. |
| Intégrité/fraude | 1 / 1 / 1 | Pas écriture dans le scénario borné. |
| Juridique | 2 / 3 / 4 | Atteinte aux droits et obligations de sécurité conditionnelle ; portée4 à instruire, sans amende inventée. |
| Réputation | 2 / 3 / 4 | Communauté des banques/assurés au central, partenaire perdu ou national au haut4. |
S central = V4 × max des six impacts I4 = 16. Bande brute Critique, bande de décision Critique après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V4/I4/S16 — Critique ; confiance C.
**V :** Test et WAF sont reconnus ; le WAF ne prouve pas l’autorisation métier et aucun retest ne démontre correction. Même V4, forte incertitude sur exploitation annuelle.
**Probabilité annuelle de travail bas/central/haut :** 20 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Lecture seule, pas interruption au central ; investigation peut perturber au haut2. |
| Financier | 1 / 3 / 4 | Réponse supposée500 kMAD (F03), haut1 500 si extension ; estimation de travail, sans tarif par contrat. |
| Confidentialité/vie privée | 3 / 4 / 4 | 300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue. |
| Intégrité/fraude | 1 / 1 / 1 | Pas écriture dans le scénario borné. |
| Juridique | 2 / 3 / 4 | Atteinte aux droits et obligations de sécurité conditionnelle ; portée4 à instruire, sans amende inventée. |
| Réputation | 2 / 3 / 4 | Communauté des banques/assurés au central, partenaire perdu ou national au haut4. |
V4 × max des six dimensions I4 = 16 ; brut Critique, décision Critique. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I4/S8 — Élevé ; confiance C.
**V :** Autorisation objet serveur correctement appliquée et retestée bloquerait le chemin démontré ; vulnérabilités futures et autres identités restent possibles.
**Probabilité annuelle de travail bas/central/haut :** 2 % / 12 % / 55 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Gravité conditionnelle conservée : Lecture seule, pas interruption au central ; investigation peut perturber au haut2. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 3 / 4 | Gravité conditionnelle conservée : Réponse supposée500 kMAD (F03), haut1 500 si extension ; estimation de travail, sans tarif par contrat. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 3 / 4 / 4 | Gravité conditionnelle conservée : 300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 1 / 1 | Gravité conditionnelle conservée : Pas écriture dans le scénario borné. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Atteinte aux droits et obligations de sécurité conditionnelle ; portée4 à instruire, sans amende inventée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Communauté des banques/assurés au central, partenaire perdu ou national au haut4. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** T-M05 complet3 banques/rôles, nouveau test après chaque version ; aucune hypothèse de plafond de personnes, I4 conservé.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R07 — Nouvelle exposition publique d’un espace GED cloud

**Processus :** Déclarer et instruire les sinistres ; Mettre à disposition les pièces des dossiers et contrats
**Actifs métier :** B02, B03, B06 ; supports T06, T13, T18, T12 ; dépendances PR03, PR01, PR05.
**Propriétaire proposé :** Sinistres.
**Menace/événement :** Erreur de configuration administrative, puis tiers pouvant accéder publiquement ; Ouverture accidentelle d’un espace GED sans authentification.
**Condition :** Un espace corrigé ; revue trimestrielle prévue mais non prouvée ; journaux cloud non intégrés au SOC.
**Chemin :** Modification erronée d’une permission cloud → Publication d’un espace contenant des pièces → Détection tardive possible → Données personnelles exposées même sans preuve de consultation.
**Conséquence :** Perte de maîtrise de la confidentialité, vérifications et communication conditionnelle ; consultation effective non affirmée.
**Preuves :** P04, P09, P11, P13, P15 ; incidents I04 ; slides 3, 4, 5, 6, 7, 8.
**Contrôles existants :** C05, C10, C11, C13, C15 ; catalogue futur distinct.
**Droit :** J01, J02, J03, J08, J10, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V4/I4/S16 — Critique ; confiance C.
**V :** 65 % de travail en l’absence des contrôles crédités, motivé par l’épisode observé mais non mesuré par celui-ci.
**Probabilité annuelle de travail bas/central/haut :** 35 % / 65 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Exposition sans panne au central ; investigation/restriction limitée possible. |
| Financier | 1 / 3 / 4 | Réponse centrale500 kMAD de travail, haut1 500. F05 par dossier non appliqué aux8 200 documents ou2 500 personnes faute de dénominateur. |
| Confidentialité/vie privée | 3 / 4 / 5 | Bas300 ordinaires →3 ; central2 500 personnes de gravité élevée supposée →4 ; haut20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis. |
| Intégrité/fraude | 1 / 1 / 1 | Exposition en lecture ; aucune altération présumée. |
| Juridique | 2 / 3 / 4 | Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit. |
| Réputation | 2 / 3 / 4 | Réaction communauté au central, nationale au haut ; durées non observées. |
S central = V4 × max des six impacts I4 = 16. Bande brute Critique, bande de décision Critique après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V4/I4/S16 — Critique ; confiance C.
**V :** Révision Sprint 5 : contrôle constaté mais aucune ampleur de réduction annuelle démontrée. Retrait du crédit numérique de jugement ; valeurs de travail de l’inhérent conservées par prudence, non preuve d’absence d’effet. La correction ferme le seul espace connu ; elle ne mesure pas la récurrence des erreurs sur l’ensemble de la GED.
**Probabilité annuelle de travail bas/central/haut :** 35 % / 65 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Exposition sans panne au central ; investigation/restriction limitée possible. |
| Financier | 1 / 3 / 4 | Réponse centrale500 kMAD de travail, haut1 500. F05 par dossier non appliqué aux8 200 documents ou2 500 personnes faute de dénominateur. |
| Confidentialité/vie privée | 3 / 4 / 5 | Bas300 ordinaires →3 ; central2 500 personnes de gravité élevée supposée →4 ; haut20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis. |
| Intégrité/fraude | 1 / 1 / 1 | Exposition en lecture ; aucune altération présumée. |
| Juridique | 2 / 3 / 4 | Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit. |
| Réputation | 2 / 3 / 4 | Réaction communauté au central, nationale au haut ; durées non observées. |
V4 × max des six dimensions I4 = 16 ; brut Critique, décision Critique. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I4/S8 — Élevé ; confiance C.
**V :** Blocage préventif des accès publics, revues effectives et moindre privilège cloud réduiraient la récurrence ; un outil seulement installé ne suffit pas.
**Probabilité annuelle de travail bas/central/haut :** 3 % / 15 % / 70 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Gravité conditionnelle conservée : Exposition sans panne au central ; investigation/restriction limitée possible. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 3 / 4 | Gravité conditionnelle conservée : Réponse centrale500 kMAD de travail, haut1 500. F05 par dossier non appliqué aux8 200 documents ou2 500 personnes faute de dénominateur. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 3 / 4 / 5 | Gravité conditionnelle conservée : Bas300 ordinaires →3 ; central2 500 personnes de gravité élevée supposée →4 ; haut20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 1 / 1 | Gravité conditionnelle conservée : Exposition en lecture ; aucune altération présumée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Réaction communauté au central, nationale au haut ; durées non observées. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I4 = 8, brut Modéré, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** Révision Sprint 5 : crédit numérique retiré, aucun écart de V/I établi ; contrôle existant reconnu avec limites de preuve.
**Cible conditionnelle :** T-M07/T-M02, couverture de tous espaces et preuve de traitement des dérives ; volume/sensibilité exposable non limité, I4 central/I5 haut conservés.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R08 — Réutilisation indue de données par le centre d’appels étranger

**Processus :** Modifier les coordonnées de paiement et régler les sinistres ; Servir la relation assurés et intermédiaires par les canaux
**Actifs métier :** B01, B04 ; supports T17, T07 ; dépendances PR04, PR01.
**Propriétaire proposé :** Distribution ; Sinistres associé pour les données RIB.
**Menace/événement :** Opérateur du centre étranger ou sous-traitant ultérieur non autorisé ; Copie puis réutilisation/divulgation de coordonnées et RIB hors instructions.
**Condition :** Accès RIB au centre et absence de clause d’audit sécurité rapportés ; pays, flux et preuve d’autorisation du transfert manquants.
**Chemin :** Accès de travail légitime à des données d’assurés → Extraction ou copie non autorisée → Réutilisation ou communication à un autre destinataire → Atteinte aux personnes et contrôle contractuel/juridique du traitement international.
**Conséquence :** Divulgation et perte de maîtrise des données traitées hors du pays, indépendamment d’un paiement frauduleux.
**Preuves :** P08, P10, P15 ; incidents aucun direct ; slides 3, 4, 6, 7.
**Contrôles existants :** C09, C11, C15, C17 ; catalogue futur distinct.
**Droit :** J01, J02, J03, J04, J10, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I4/S12 — Élevé ; confiance C.
**V :** 35 % de travail faute de données sur habilitations, instructions et abus de données ; ne pas assimiler tout accès étranger à une fuite.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 75 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Mesures de confinement du centre peuvent perturber le service : cas de travail4 h, repli sans tolérance formelle →2 ; haut8 h →3. |
| Financier | 1 / 3 / 4 | Réponse500 kMAD supposée ; haut1 500. Aucun coût juridique ou sanction chiffrée présumé. |
| Confidentialité/vie privée | 3 / 4 / 5 | 11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté. |
| Intégrité/fraude | 1 / 1 / 2 | Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05. |
| Juridique | 2 / 3 / 4 | Conséquence juridique3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis. |
| Réputation | 2 / 3 / 4 | Réaction des assurés/partenaires au central, nationale au haut. |
S central = V3 × max des six impacts I4 = 12. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I4/S12 — Élevé ; confiance C.
**V :** Relation contractuelle et déclarations siège existent, sans preuve de leur couverture des flux. Aucun crédit numérique de clause ou d’audit absent ; V3 inchangé.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 75 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Mesures de confinement du centre peuvent perturber le service : cas de travail4 h, repli sans tolérance formelle →2 ; haut8 h →3. |
| Financier | 1 / 3 / 4 | Réponse500 kMAD supposée ; haut1 500. Aucun coût juridique ou sanction chiffrée présumé. |
| Confidentialité/vie privée | 3 / 4 / 5 | 11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté. |
| Intégrité/fraude | 1 / 1 / 2 | Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05. |
| Juridique | 2 / 3 / 4 | Conséquence juridique3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis. |
| Réputation | 2 / 3 / 4 | Réaction des assurés/partenaires au central, nationale au haut. |
V3 × max des six dimensions I4 = 12 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V3/I4/S12 — Élevé ; confiance C.
**V :** M12 établit pièces et remédiations ; M03 réduit le détournement RIB, pas la réutilisation de données. Pas de DLP ou supervision des copies démontrée.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 75 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Gravité conditionnelle conservée : Mesures de confinement du centre peuvent perturber le service : cas de travail4 h, repli sans tolérance formelle →2 ; haut8 h →3. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 3 / 4 | Gravité conditionnelle conservée : Réponse500 kMAD supposée ; haut1 500. Aucun coût juridique ou sanction chiffrée présumé. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 3 / 4 / 5 | Gravité conditionnelle conservée : 11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 1 / 2 | Gravité conditionnelle conservée : Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Conséquence juridique3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 3 / 4 | Gravité conditionnelle conservée : Réaction des assurés/partenaires au central, nationale au haut. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V3 × I4 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** Pas de baisse V/I. Pièces pays/flux/contrats et base juridique impératives ; audit seul ne prouve pas moindre fuite.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Pratique juridiquement non résolue : acceptation suspendue jusqu’à avis conformité.

## R09 — Saturation malveillante du service mobile

**Processus :** Servir la relation assurés et intermédiaires par les canaux
**Actifs métier :** B01, B02, B05 ; supports T03, T05, T08, T18, T20 ; dépendances PR03, PR09, PR05.
**Propriétaire proposé :** Distribution.
**Menace/événement :** Attaquant externe de déni de service ; Saturation du mobile empêchant l’accès des assurés.
**Condition :** Capacité de protection WAF/anti-DDoS non démontrée ; mobile non testé en reprise et signaux cloud hors SOC.
**Chemin :** Afflux malveillant de requêtes → Saturation d’une ressource du canal mobile → Service mobile indisponible malgré un cœur potentiellement disponible → Perte de service digital et pertes nettes non différées.
**Conséquence :** Indisponibilité d’un canal, sans supposer l’arrêt total des déclarations ou du cœur.
**Preuves :** P09, P13, P14, P15 ; incidents I03 ; slides 3, 4, 6, 7, 8.
**Contrôles existants :** C10, C15, C16 ; catalogue futur distinct.
**Droit :** J08, J09, J10 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V4/I3/S12 — Élevé ; confiance C.
**V :** 60 % de travail proposé : un événement historique et la dépendance digitale motivent V4, sans fréquence statistique fiable.
**Probabilité annuelle de travail bas/central/haut :** 20 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 3 / 4 | Durées de travail3/6/24 h sur canal sans tolérance dédiée : repli v1 →2/3/4, confiance C. P14 déclaration8 h ne vaut pas RTO mobile. |
| Financier | 1 / 2 / 3 | Repère futur F01 : 6×30=180 kMAD →2 ; bas3×30=90 →1 ; haut24×30=720 →3. Conserver I03 à45 kMAD pour3 h. |
| Confidentialité/vie privée | 1 / 1 / 1 | Saturation bornée sans divulgation. |
| Intégrité/fraude | 1 / 1 / 2 | Pas altération au central ; possibles soumissions à réconcilier au haut2. |
| Juridique | 1 / 2 / 3 | Perturbation limitée au central, conséquence3 éventuelle selon atteinte aux droits. |
| Réputation | 1 / 2 / 3 | Réaction limitée <=7 jours au central, élargissement possible au haut3. |
S central = V4 × max des six impacts I3 = 12. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V4/I3/S12 — Élevé ; confiance C.
**V :** WAF nominal et SOC existent, efficacité anti-saturation inconnue. Pas de baisse V ni de durée garantie ; l’incident3 h n’est pas la durée maximale future.
**Probabilité annuelle de travail bas/central/haut :** 20 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 3 / 4 | Durées de travail3/6/24 h sur canal sans tolérance dédiée : repli v1 →2/3/4, confiance C. P14 déclaration8 h ne vaut pas RTO mobile. |
| Financier | 1 / 2 / 3 | Repère futur F01 : 6×30=180 kMAD →2 ; bas3×30=90 →1 ; haut24×30=720 →3. Conserver I03 à45 kMAD pour3 h. |
| Confidentialité/vie privée | 1 / 1 / 1 | Saturation bornée sans divulgation. |
| Intégrité/fraude | 1 / 1 / 2 | Pas altération au central ; possibles soumissions à réconcilier au haut2. |
| Juridique | 1 / 2 / 3 | Perturbation limitée au central, conséquence3 éventuelle selon atteinte aux droits. |
| Réputation | 1 / 2 / 3 | Réaction limitée <=7 jours au central, élargissement possible au haut3. |
V4 × max des six dimensions I3 = 12 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V4/I3/S12 — Élevé ; confiance C.
**V :** M08 non financé ; ni PAM, correctif ni CSPM ne prouve capacité anti-saturation de bout en bout.
**Probabilité annuelle de travail bas/central/haut :** 20 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 3 / 4 | Gravité conditionnelle conservée : Durées de travail3/6/24 h sur canal sans tolérance dédiée : repli v1 →2/3/4, confiance C. P14 déclaration8 h ne vaut pas RTO mobile. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 2 / 3 | Gravité conditionnelle conservée : Repère futur F01 : 6×30=180 kMAD →2 ; bas3×30=90 →1 ; haut24×30=720 →3. Conserver I03 à45 kMAD pour3 h. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 1 / 1 | Gravité conditionnelle conservée : Saturation bornée sans divulgation. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 1 / 2 | Gravité conditionnelle conservée : Pas altération au central ; possibles soumissions à réconcilier au haut2. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 1 / 2 / 3 | Gravité conditionnelle conservée : Perturbation limitée au central, conséquence3 éventuelle selon atteinte aux droits. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 1 / 2 / 3 | Gravité conditionnelle conservée : Réaction limitée <=7 jours au central, élargissement possible au haut3. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V4 × I3 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** V/I inchangés. Proposer financement M08 ou alternative d’évitement limitée après validation de la capacité métier ; aucun mode dégradé efficace inventé.
**Disposition et circuit :** Réduction différée non financée ; maintien temporaire à demander ou évitement ciblé à instruire ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R10 — Indemnisation d’un faux sinistre à partir d’images manipulées

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Contrôler et investiguer la fraude exploitant le SI
**Actifs métier :** B03, B04, B05 ; supports T01, T03, T06 ; dépendances PR01, PR08.
**Propriétaire proposé :** Antifraude ; Sinistres responsable du paiement.
**Menace/événement :** Déclarant fraudeur utilisant images réemployées ou générées/modifiées ; Acceptation d’un sinistre auto fictif ou surévalué et paiement indu.
**Condition :** Hausse des déclarations suspectes à photos réutilisées/IA ; contrôle par sondage sans taux de couverture ou d’efficacité fourni.
**Chemin :** Soumission d’une image trompeuse → Échantillonnage ne sélectionnant pas le dossier ou examen trompé → Validation métier de la matérialité du faux sinistre → Paiement au bénéficiaire non éligible.
**Conséquence :** Perte nette sur un faux sinistre accepté ; aucune preuve que les 1 900 signalements aient tous été payés ou frauduleux.
**Preuves :** P07 ; incidents aucun direct ; slides 3, 4, 6.
**Contrôles existants :** C08, C17 ; catalogue futur distinct.
**Droit :** J05, J06, J08 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V4/I3/S12 — Élevé ; confiance C.
**V :** 60 % de travail pour au moins un faux dossier payé dans l’année, hypothèse plausible mais non calibrée face au volume de signalements. Bas5 % révèle l’incertitude sur conversion en paiements.
**Probabilité annuelle de travail bas/central/haut :** 5 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut2. |
| Financier | 1 / 1 / 3 | 15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central50 →1. Haut500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type. |
| Confidentialité/vie privée | 1 / 1 / 2 | Image trompeuse pas nécessairement donnée de victime ; bas/central1, identité réutilisée d’une personne au haut2. |
| Intégrité/fraude | 3 / 3 / 3 | Paiement indu isolé →3, même pour montant<100 kMAD. |
| Juridique | 1 / 2 / 3 | Écart et litige2 au central, obligation substantielle3 si conséquences établies. |
| Réputation | 1 / 2 / 3 | Litige limité2 au central, médiatisation communautaire3 au haut. |
S central = V4 × max des six impacts I3 = 12. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V4/I3/S12 — Élevé ; confiance C.
**V :** Contrôle par sondage reconnu ; aucun taux de détection ou paiement empêché n’est fourni. Même V4 central et bornes, sans assimiler1 900 suspects à1 900 pertes.
**Probabilité annuelle de travail bas/central/haut :** 5 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut2. |
| Financier | 1 / 1 / 3 | 15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central50 →1. Haut500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type. |
| Confidentialité/vie privée | 1 / 1 / 2 | Image trompeuse pas nécessairement donnée de victime ; bas/central1, identité réutilisée d’une personne au haut2. |
| Intégrité/fraude | 3 / 3 / 3 | Paiement indu isolé →3, même pour montant<100 kMAD. |
| Juridique | 1 / 2 / 3 | Écart et litige2 au central, obligation substantielle3 si conséquences établies. |
| Réputation | 1 / 2 / 3 | Litige limité2 au central, médiatisation communautaire3 au haut. |
V4 × max des six dimensions I3 = 12 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V4/I3/S12 — Élevé ; confiance C.
**V :** M06 non retenu ; le second valideur RIB M03 peut être trompé par un faux sinistre au bon bénéficiaire.
**Probabilité annuelle de travail bas/central/haut :** 5 % / 60 % / 90 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Gravité conditionnelle conservée : Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut2. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 1 / 1 / 3 | Gravité conditionnelle conservée : 15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central50 →1. Haut500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 1 / 2 | Gravité conditionnelle conservée : Image trompeuse pas nécessairement donnée de victime ; bas/central1, identité réutilisée d’une personne au haut2. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 3 / 3 / 3 | Gravité conditionnelle conservée : Paiement indu isolé →3, même pour montant<100 kMAD. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 1 / 2 / 3 | Gravité conditionnelle conservée : Écart et litige2 au central, obligation substantielle3 si conséquences établies. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 1 / 2 / 3 | Gravité conditionnelle conservée : Litige limité2 au central, médiatisation communautaire3 au haut. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V4 × I3 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Élevé interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** V/I inchangés. Qualifier faux dossiers payés, corpus et performance des sondages avant arbitrage M06.
**Disposition et circuit :** Réduction différée non financée ; maintien temporaire à demander ou évitement ciblé à instruire ; DG sous délégation Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R11 — Panne du fournisseur cloud ou d’une dépendance d’accès

**Processus :** Déclarer et instruire les sinistres ; Servir la relation assurés et intermédiaires par les canaux ; Mettre à disposition les pièces des dossiers et contrats
**Actifs métier :** B02, B03, B05, B06 ; supports T03, T06, T08, T12, T18, T20 ; dépendances PR03, PR09, PR05.
**Propriétaire proposé :** Sinistres ; Distribution associée et coordination DG.
**Menace/événement :** Défaillance non malveillante du fournisseur cloud ou du DNS/réseau d’accès ; Indisponibilité du mobile et/ou de la GED malgré un cœur disponible.
**Condition :** Dépendance cloud commune à confirmer ; garanties de sauvegarde GED non vérifiées, rapport détaillé de test non joint, mobile non testé.
**Chemin :** Panne du service hébergé ou dépendance d’accès → Indisponibilité des pièces GED et/ou du canal mobile → Repli local impossible ou limité (hypothèse à vérifier) → Retards d’instruction et perte d’accès digital.
**Conséquence :** Interruption de service hébergé et retards sans supposer une destruction du cœur ou une perte permanente de toutes pièces.
**Preuves :** P09, P11, P13, P14, P15 ; incidents aucun direct ; slides 3, 4, 6, 7.
**Contrôles existants :** C10, C13, C14, C15 ; catalogue futur distinct.
**Droit :** J02, J08, J09, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I4/S12 — Élevé ; confiance C.
**V :** 30 % de travail faute de SLA, historique fournisseur et diversité des dépendances. Pas d’incident cloud déduit de I03.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 30 % / 65 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 4 / 5 | Cas4/12/48 h ; tolérances GED/mobile absentes : repli v1 →2/4/5, confiance C. Les délais P14 d’autres services restent distincts. |
| Financier | 2 / 3 / 4 | Coût net d’épisode supposé100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au 30/h faute de ventilation. |
| Confidentialité/vie privée | 1 / 1 / 1 | Panne bornée, pas fuite présumée. |
| Intégrité/fraude | 1 / 2 / 3 | Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée. |
| Juridique | 1 / 2 / 3 | Perturbation contractuelle2, conséquence substantielle3 si atteinte aux droits démontrée. |
| Réputation | 1 / 3 / 4 | Réaction communauté au central, partenaire/national au haut. |
S central = V3 × max des six impacts I4 = 12. Bande brute Élevé, bande de décision Élevé après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I4/S12 — Élevé ; confiance C.
**V :** Sauvegarde et test GED reconnus sans durée vérifiable ; pas de test mobile. Le test cœur12 h ne borne pas ce fournisseur ; aucune remise V/I automatique.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 30 % / 65 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 4 / 5 | Cas4/12/48 h ; tolérances GED/mobile absentes : repli v1 →2/4/5, confiance C. Les délais P14 d’autres services restent distincts. |
| Financier | 2 / 3 / 4 | Coût net d’épisode supposé100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au 30/h faute de ventilation. |
| Confidentialité/vie privée | 1 / 1 / 1 | Panne bornée, pas fuite présumée. |
| Intégrité/fraude | 1 / 2 / 3 | Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée. |
| Juridique | 1 / 2 / 3 | Perturbation contractuelle2, conséquence substantielle3 si atteinte aux droits démontrée. |
| Réputation | 1 / 3 / 4 | Réaction communauté au central, partenaire/national au haut. |
V3 × max des six dimensions I4 = 12 ; brut Élevé, décision Élevé. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V3/I4/S12 — Élevé ; confiance C.
**V :** Sauvegarde et clauses aident la reprise, mais aucune redondance indépendante GED/mobile ni tolérance de canal testée n’est achetée.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 30 % / 65 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 2 / 4 / 5 | Gravité conditionnelle conservée : Cas4/12/48 h ; tolérances GED/mobile absentes : repli v1 →2/4/5, confiance C. Les délais P14 d’autres services restent distincts. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 2 / 3 / 4 | Gravité conditionnelle conservée : Coût net d’épisode supposé100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au 30/h faute de ventilation. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 1 / 1 | Gravité conditionnelle conservée : Panne bornée, pas fuite présumée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 1 / 2 / 3 | Gravité conditionnelle conservée : Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 1 / 2 / 3 | Gravité conditionnelle conservée : Perturbation contractuelle2, conséquence substantielle3 si atteinte aux droits démontrée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 1 / 3 / 4 | Gravité conditionnelle conservée : Réaction communauté au central, partenaire/national au haut. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V3 × I4 = 12, brut Élevé, décision Élevé après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** V/I inchangés ; obtenir SLA/rapport GED, dépendancesDNS et test mobile. M09 n’est pas un site alternatif mobile.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

## R12 — Compromission des copies et de l’identité de reprise

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats ; Mettre à disposition les pièces des dossiers et contrats
**Actifs métier :** B02, B03, B04, B06 ; supports T01, T02, T07, T10, T11, T12, T13, T18, T20 ; dépendances PR01, PR03, PR05.
**Propriétaire proposé :** Sinistres ; coordination DG des services partagés.
**Menace/événement :** Attaquant ayant compromis un administrateur AD ou cloud ; Suppression/empoisonnement des points de reprise puis échec d’une restauration nécessaire.
**Condition :** Sauvegardes gérées via AD ; administrateurs cloud peuvent supprimer des copies ; immutabilité non démontrée et réplication susceptible de propager la corruption.
**Chemin :** Compromission d’une identité d’administration → Accès aux sauvegardes/répliques puis suppression ou corruption → Survenance d’un besoin de reprise pendant la même période → Absence de copie propre ou identité de restauration fiable, prolongation de l’arrêt.
**Conséquence :** Dépassement majeur des tolérances et rapprochement incertain ; disponibilité technique d’une réplique ne prouve pas confiance métier.
**Preuves :** P02, P09, P11, P12, P13, P14, P15 ; incidents aucun direct ; slides 3, 4, 5, 6, 7.
**Contrôles existants :** C02, C10, C12, C13, C14, C15 ; catalogue futur distinct.
**Droit :** J01, J08, J09, J10, J11 ; détails et URL dans [traitement obligations](traitement_obligations.md).

**Inhérent :** V3/I5/S15 — Critique ; confiance C.
**V :** 35 % proposé pour l’événement conjoint compromission+besoin ; la probabilité conditionnelle d’échec seul n’est pas substituée à V annuelle. Aucune indépendance des deux événements supposée.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 65 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Cas16/96/168 h ; déclaration8 h →4/5/5, sans garantie tirée du test cœur ordinaire. |
| Financier | 4 / 5 / 5 | Repère F02 central96×120=11 520 kMAD →5 ; bas16×120=1 920 →4 ; haut20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent. |
| Confidentialité/vie privée | 1 / 2 / 3 | Accès à secrets de reprise au central2 ; pas exfiltration massive présumée. |
| Intégrité/fraude | 3 / 4 / 5 | Lot non fiable et rapprochement4 ; haut perte systémique irrécupérable5 est hypothèse de gravité, non fait observé. |
| Juridique | 2 / 3 / 4 | Obligation de reprise et maîtrise des risques, conséquence3 conditionnelle, pas sanction certaine. |
| Réputation | 2 / 4 / 5 | Perte de confiance nationale au central, durable>90 jours au haut hypothétique. |
S central = V3 × max des six impacts I5 = 15. Bande brute Élevé, bande de décision Critique après planchers I4/I5. Aucun ajustement par confiance ni priorité de départage.

**Actuel :** V3/I5/S15 — Critique ; confiance C.
**V :** Réplication30 min, sauvegardes et test cœur12 h sont réels mais ne démontrent pas une copie propre isolée ni un test cyber. MFA VPN/SOC partiels ne suffisent pas à chiffrer un bénéfice ; V3 inchangé.
**Probabilité annuelle de travail bas/central/haut :** 10 % / 35 % / 65 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Cas16/96/168 h ; déclaration8 h →4/5/5, sans garantie tirée du test cœur ordinaire. |
| Financier | 4 / 5 / 5 | Repère F02 central96×120=11 520 kMAD →5 ; bas16×120=1 920 →4 ; haut20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent. |
| Confidentialité/vie privée | 1 / 2 / 3 | Accès à secrets de reprise au central2 ; pas exfiltration massive présumée. |
| Intégrité/fraude | 3 / 4 / 5 | Lot non fiable et rapprochement4 ; haut perte systémique irrécupérable5 est hypothèse de gravité, non fait observé. |
| Juridique | 2 / 3 / 4 | Obligation de reprise et maîtrise des risques, conséquence3 conditionnelle, pas sanction certaine. |
| Réputation | 2 / 4 / 5 | La borne haute n’est retenue que sous hypothèse de défiance>90 jours ET départs/ruptures menaçant structurellement les services ; aucun tel fait établi. |
V3 × max des six dimensions I5 = 15 ; brut Élevé, décision Critique. PlanchersI4/I5 et confiance distincte appliqués.

**Cible :** V2/I5/S10 — Critique ; confiance C.
**V :** Copies immuables administrées séparément, PAM et garde-fous réduiraient la probabilité de l’événement conjoint compromission+besoin de restauration sans copie fiable.
**Probabilité annuelle de travail bas/central/haut :** 2 % / 10 % / 35 % ; hypothèses, pas intervalle statistique.
| Dimension | Bas / central / haut | Justification |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Gravité conditionnelle conservée : Cas16/96/168 h ; déclaration8 h →4/5/5, sans garantie tirée du test cœur ordinaire. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Financier | 4 / 5 / 5 | Gravité conditionnelle conservée : Repère F02 central96×120=11 520 kMAD →5 ; bas16×120=1 920 →4 ; haut20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Confidentialité/vie privée | 1 / 2 / 3 | Gravité conditionnelle conservée : Accès à secrets de reprise au central2 ; pas exfiltration massive présumée. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Intégrité/fraude | 3 / 4 / 5 | Gravité conditionnelle conservée : Lot non fiable et rapprochement4 ; haut perte systémique irrécupérable5 est hypothèse de gravité, non fait observé. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Juridique | 2 / 3 / 4 | Gravité conditionnelle conservée : Obligation de reprise et maîtrise des risques, conséquence3 conditionnelle, pas sanction certaine. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
| Réputation | 2 / 4 / 5 | Gravité conditionnelle conservée : La borne haute n’est retenue que sous hypothèse de défiance>90 jours ET départs/ruptures menaçant structurellement les services ; aucun tel fait établi. Aucun plafond de volume, durée ou dommage d’un épisode réussi démontré par ce portefeuille ; aucune baisse de cette dimension créditée. |
V2 × I5 = 10, brut Élevé, décision Critique après planchers ; confiance C et borne haute Critique interdisent l’acceptation ordinaire ici.

**Écart inhérent/actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Cible conditionnelle :** T-M02/T-M09, suppression adverse et restauration intègre ; I5 conservé si l’échec survient, IAM/DNS et retour métier complet restent des dépendances.
**Disposition et circuit :** Réduction financée et exposition restante à escalader ; Conseil. Aucun manquement impératif confirmé par le dossier ; tout écart applicable confirmé impose régularisation, sans dérogation par score.

