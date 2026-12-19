# Registre de risques Kawkab — cotations Sprint 3, finance Sprint 4

**Actualisation Sprint4 :** modèles financiers actuels R02/R05 exécutés ; [résultats, hypothèses et sensibilités](quantification_financiere.md). Les fiches ordinales ci-dessous conservent leurs justifications Sprint3. La cible reste non évaluée.

Arrêté 30/11/2026 ; horizon 01/12/2026–30/11/2027 ; critères v 1 du Sprint 2 conservés. **Douze scénarios proposés, pas décisions approuvées.**

## Lecture et limites

V mesure la probabilité d’au moins un épisode avec conséquence sur douze mois. Les nombres prospectifs AR01–AR12 sont des cas de travail non calibrés ; les faits P/I les motivent sans prouver leur valeur. Les bornes ne sont pas des intervalles de confiance. La confiance A/B/C décrit la preuve, sans modifier V.

I=max(opérationnel, financier, confidentialité, intégrité, juridique, réputation) ; S=V×I ordinal. I4 impose au moins Élevé, I5 Critique. Le coût illustratif par épisode sert seulement à classer une gravité financière ; les modèles SLE/ARO/ALE du Sprint4 sont désormais documentés dans la section financière finale.

Inhérent : mêmes activités et architecture sans crédit des barrières existantes. Actuel : barrières à l’arrêté seulement. Deux crédits limités de jugement (mot de passe R01, fermeture de l’espace R07) ; aucun effet mesuré revendiqué. Les autres contrôles sont décrits sans remise numérique automatique. **Aucune cotation résiduelle cible.**

## Classement préliminaire actuel

| Rang | Risque | V | I | S brut | Bande brute → décision | Confiance V/I | Haut V/I/S, décision |
|---:|---|---:|---:|---:|---|---|---|
| 1 | R06 — Lecture inter-banques via l’autorisation défaillante des API | 4 | 4 | 16 | Critique → Critique | C/C | 5/4/20, Critique |
| 2 | R12 — Compromission des copies et de l’identité de reprise | 3 | 5 | 15 | Élevé → Critique | C/C | 4/5/20, Critique |
| 3 | R02 — Rançongiciel sur le cœur métier à Casablanca | 3 | 5 | 15 | Élevé → Critique | C/C | 4/5/20, Critique |
| 4 | R04 — Panne du cœur par exploitation d’un correctif critique en retard | 3 | 5 | 15 | Élevé → Critique | C/C | 4/5/20, Critique |
| 5 | R05 — Détournement d’un paiement par changement frauduleux de RIB | 5 | 3 | 15 | Élevé → Élevé | B/B | 5/3/15, Élevé |
| 6 | R08 — Réutilisation indue de données par le centre d’appels étranger | 3 | 4 | 12 | Élevé → Élevé | C/C | 4/5/20, Critique |
| 7 | R07 — Nouvelle exposition publique d’un espace GED cloud | 3 | 4 | 12 | Élevé → Élevé | C/C | 4/5/20, Critique |
| 8 | R01 — Consultation illicite par un compte intermédiaire compromis | 4 | 3 | 12 | Élevé → Élevé | C/C | 5/4/20, Critique |
| 9 | R03 — Altération de garanties via un accès privilégié éditeur | 3 | 4 | 12 | Élevé → Élevé | C/C | 4/4/16, Critique |
| 10 | R11 — Panne du fournisseur cloud ou d’une dépendance d’accès | 3 | 4 | 12 | Élevé → Élevé | C/C | 4/5/20, Critique |
| 11 | R09 — Saturation malveillante du service mobile | 4 | 3 | 12 | Élevé → Élevé | B/C | 5/4/20, Critique |
| 12 | R10 — Indemnisation d’un faux sinistre à partir d’images manipulées | 4 | 3 | 12 | Élevé → Élevé | C/C | 5/3/15, Élevé |

Départage : bande centrale, S central, urgence de vérification juridique, dépendance partagée, ID. Ce départage ne crée ni points de score ni valeur financière. Les bornes hautes gouvernent le circuit de décision. L’exposition R08 exige une vérification juridique avant décision sur la pratique ; un manquement confirmé ne serait jamais acceptable par simple signature.

## Fiches complètes

### R01 — Consultation illicite par un compte intermédiaire compromis

**Processus :** Émettre, gérer et consulter les contrats ; Servir la relation assurés et intermédiaires par les canaux (SV03, SV04).
**Actifs métier :** B01, B02 ; **supports :** T04, T07, T16, T18 ; **dépendances :** PR07, PR05.
**Propriétaire métier proposé :** Distribution. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Cybercriminel obtenant les secrets d’un agent général ou courtier. **Événement :** Ouverture d’une session usurpée et lecture non autorisée de contrats.
**Condition :** Mot de passe seul sur portail ; 140 comptes partagés ; journalisation portail hors SOC. Le poste agent n’est pas géré par Kawkab.
**Chaîne cause→événement→conséquence :** Vol ou réutilisation d’un secret sur poste agent (voie hypothétique) → Authentification au portail sous identité d’un intermédiaire → Consultation d’un lot de contrats accessible à ce compte → Atteinte à la confidentialité et aux droits des assurés.
**Conséquence métier :** Divulgation de données contractuelles et réponse aux personnes ; la modification de RIB et l’API bancaire relèvent d’autres scénarios.
**Preuves :** P01, P02, P09 ; slides sources 3, 4, 5, 6, 8.
**Incidents :** I05 — Direct : un compte confirmé compromis, 300 contrats consultés ; quatre signalements ne sont pas quatre compromissions.
**Contrôles existants :** C03, C10 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J08, J10 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Une session malveillante ou campagne liée, personnes distinctes dédupliquées. **Frontière :** R01 = authentification intermédiaire usurpée. R06 = utilisateur bancaire authentifié outrepassant son périmètre. Si un même accès détourne aussi un paiement, un seul dossier de perte lié à R05.

**Hypothèses AR01 :** AR01 : taille future du lot et nombre de personnes inconnus ; 100/300/3 000 sont des cas de travail. ; AR01 : probabilités proposées par jugement, sans mesure de taux ; réduction du point central par mot de passe à valider.

**Inhérent — V5 / I3 / S15 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=4/5/5 pour 50%/85%/99% de travail. Sans barrière d’authentification créditée, hypothèse élevée 85 % sur un an dans ce réseau de 420 intermédiaires ; I05 motive le scénario, pas ce taux. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut 2). Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 3 / 3 | Coût par épisode supposé 300–800 kMAD de réponse F03, central 500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 2 / 3 / 4 | Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 1 / 1 | Lecture seule dans cette frontière, pas modification de droits. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 3 | De l’écart interne à une atteinte substantielle aux droits, niveau 3 conditionnel ; aucune amende présumée. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés. Aucune barrière actuelle créditée dans cet état. |

I central=3 par maximum, donc V×I=5 ×3=15. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V4 / I3 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=3/4/5 pour 20%/60%/95% de travail. Un secret reste nécessaire : crédit limité et hypothétique de cette barrière, ramenant le point central à 60 %. Comptes partagés, absence de MFA portail et I05 empêchent un crédit fort. Borne haute 95 % conserve V5. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Pas d’arrêt significatif dans la lecture bornée ; incident local peut perturber le service (haut 2). Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 3 / 3 | Coût par épisode supposé 300–800 kMAD de réponse F03, central 500 ; bas<100 si clôture limitée. Aucun coût par dossier F05 multiplié sans dénominateur. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 2 / 3 / 4 | Hypothèse 100/300/3 000 personnes ordinaires distinctes →2/3/4. Les 300 contrats de I05 ne prouvent pas 300 personnes. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 1 / 1 | Lecture seule dans cette frontière, pas modification de droits. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 3 | De l’écart interne à une atteinte substantielle aux droits, niveau 3 conditionnel ; aucune amende présumée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Réaction limitée à nationale selon publicité ; central communauté/intermédiaires <=30 jours supposés. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=3 par maximum, donc V×I=4 ×3=12. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** R01 : seule barrière mot de passe reçoit un crédit de jugement V5→V4, C ; absence de MFA/partage maintient une borneV5. I inchangé, aucune réduction du lot prouvée.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Personnes distinctes et contenu des 300 contrats I05 ; Droits et journaux des comptes partagés ; Tests d’authentification et couverture réelle des agents.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R02 — Rançongiciel sur le cœur métier à Casablanca

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats (SV01, SV02, SV03).
**Actifs métier :** B02, B03, B04 ; **supports :** T01, T02, T07, T09, T10, T11, T12, T15, T18, T20, T21 ; **dépendances :** PR01, PR02, PR05.
**Propriétaire métier proposé :** Sinistres ; coordination DG des services partagés. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Groupe criminel de rançongiciel. **Événement :** Chiffrement des systèmes de production supportant le cœur métier.
**Condition :** Couverture EDR partielle, accès et correctifs à qualifier ; copies et identité d’administration peuvent partager la compromission.
**Chaîne cause→événement→conséquence :** Compromission d’un poste ou identifiant (vecteur non établi) → Accès et propagation hypothétiques vers le cœur → Chiffrement/arrêt du cœur et des traitements dépendants → Reprise de confiance lente ou impossible si branche R12 activée.
**Conséquence métier :** Arrêt des déclarations, paiements et émission, pertes d’exploitation et reconstruction. L’exfiltration n’est pas ajoutée automatiquement.
**Preuves :** P01, P02, P05, P09, P11, P12, P13, P14, P15 ; slides sources 3, 4, 5, 6, 7, 8.
**Incidents :** I01 — Analogie limitée : rançongiciel chez un agent, agence trois jours ; portail non atteint, aucune panne centrale ni fréquence centrale démontrée.
**Contrôles existants :** C01, C02, C06, C10, C12, C14, C15 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J05, J07, J08, J09, J10 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un épisode central de chiffrement et sa reprise, incluant éventuelle défaillance de récupération R12. **Frontière :** Déclencheur chiffrement R02 ; crash non chiffrant lié à correctif R04 ; panne fournisseur R11. Une seule perte de cœur par épisode, même si plusieurs causes ou R12.

**Hypothèses AR02 :** AR02 : durées 12/48/96 h sont des cas de gravité, pas PV de reprise ni RTO validés. ; AR02 : probabilités de travail 10/35/70 % ; absence de preuve d’effet ne signifie pas absence de tout effet.

**Inhérent — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. 35 % de travail ; vecteurs plausibles mais aucune fréquence centrale disponible. I01 ne permet pas d’extrapoler une attaque centrale annuelle. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Durée centrale 48 h, tolérance déclarations 8 h P14 : ratio 6 →5 ; bas 12 h →4, haut 96 h →5. Le test 12 h P13 n’est pas un engagement de reprise cyber. Aucune barrière actuelle créditée dans cet état. |
| Financier | 3 / 5 / 5 | Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas 12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 1 / 2 | Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne 2. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 2 / 3 / 4 | Reconstruction et transactions en attente, central 3 ; lot non réconciliable au haut 4. Perte irrécouvrable systémique non présumée. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Conséquence réglementaire conditionnelle jusqu’au contrôle matériel 4 ; pas de sanction certaine. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Communauté régionale au central, publicité nationale au haut ; durées hypothétiques. Aucune barrière actuelle créditée dans cet état. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. EDR, MFA VPN et SOC sont reconnus, mais couverture et efficacité sur cette chaîne non démontrées. Même V3 central et bornes ; aucune remise numérique automatique. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Durée centrale 48 h, tolérance déclarations 8 h P14 : ratio 6 →5 ; bas 12 h →4, haut 96 h →5. Le test 12 h P13 n’est pas un engagement de reprise cyber. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 3 / 5 / 5 | Repère de sévérité : 48 h×120 kMAD/h F02=5 760 kMAD →5 ; bas 12 h=1 440 →3. Ni SLE complète ni coûts réponse additionnés à ce stade. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 1 / 2 | Pas d’exfiltration présumée ; accès accessoire aux identifiants possible, borne 2. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 2 / 3 / 4 | Reconstruction et transactions en attente, central 3 ; lot non réconciliable au haut 4. Perte irrécouvrable systémique non présumée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Conséquence réglementaire conditionnelle jusqu’au contrôle matériel 4 ; pas de sanction certaine. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Communauté régionale au central, publicité nationale au haut ; durées hypothétiques. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Chemins de propagation, efficacité EDR et comptes privilégiés ; Test de restauration propre sous identité isolée ; Durées, modes dégradés et pertes nettes sans chevauchement.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R03 — Altération de garanties via un accès privilégié éditeur

**Processus :** Émettre, gérer et consulter les contrats (SV03).
**Actifs métier :** B02 ; **supports :** T01, T02, T07, T14, T18 ; **dépendances :** PR02, PR01, PR05.
**Propriétaire métier proposé :** Distribution. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Prestataire malveillant ou attaquant contrôlant son compte partagé. **Événement :** Modification clandestine de contrats ou garanties par l’accès éditeur.
**Condition :** Compte éditeur partagé P05, traçabilité individuelle insuffisante ; privilèges d’écriture effectifs à confirmer.
**Chaîne cause→événement→conséquence :** Compromission ou abus de l’accès éditeur → Session privilégiée partagée supposée capable d’écrire → Modification d’un lot de garanties sans attribution fiable → Droits erronés, litiges et travail de rapprochement.
**Conséquence métier :** Erreurs de couverture et droits contractuels ; atteinte à l’intégrité indépendante d’un chiffrement ou d’un détournement de RIB.
**Preuves :** P05, P09 ; slides sources 3, 4, 5, 6.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C01, C02, C06, C10, C17 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J05, J06, J08, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Une campagne d’altération liée et son lot de contrats. **Frontière :** R03 = abus de privilège avec altération non chiffrante. Un rançongiciel lancé par le même compte est R02, pas une seconde perte R03.

**Hypothèses AR03 :** AR03 : accès éditeur capable d’écriture supposé ; 2 000 enregistrements centraux, non observés. ; AR03 : probabilités et coût de rapprochement non calibrés.

**Inhérent — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. 35 % de travail, faute de fréquence d’abus ou de cartographie des droits ; scénario suppose l’écriture possible. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Interruption de l’émission hypothétique 8 h sur 48 h →2 ; haut 48 h sur 48 h →3. Aucune barrière actuelle créditée dans cet état. |
| Financier | 2 / 3 / 4 | Réponse et correction supposées 500 kMAD →3 ; bas 100, haut 1 500. Aucun tarif de fraude RIB transposé. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 2 / 3 | Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 3 / 4 / 4 | Lot hypothétique 101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Atteinte substantielle aux obligations et droits au central ; conséquence 4 seulement conditionnelle. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Litiges limités au central communauté 30 jours, haut national ; hypothèses à valider. Aucune barrière actuelle créditée dans cet état. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. Scan des correctifs, SOC et séparation de directions ne prouvent ni PAM ni double contrôle des écritures. Valeurs inchangées ; risque à reconfigurer si l’éditeur ne peut pas écrire. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Interruption de l’émission hypothétique 8 h sur 48 h →2 ; haut 48 h sur 48 h →3. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 2 / 3 / 4 | Réponse et correction supposées 500 kMAD →3 ; bas 100, haut 1 500. Aucun tarif de fraude RIB transposé. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 2 / 3 | Consultations accessoires supposées <=100 personnes ordinaires au central, pas exfiltration massive par défaut. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 3 / 4 / 4 | Lot hypothétique 101/2 000/100 000 contrats →3/4/4. Aucun lot réellement altéré n’est rapporté. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Atteinte substantielle aux obligations et droits au central ; conséquence 4 seulement conditionnelle. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Litiges limités au central communauté 30 jours, haut national ; hypothèses à valider. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Matrice des privilèges éditeur et sessions nominatives ; Rapprochements détectant les modifications de garanties ; Volumes de contrats modifiables par session.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R04 — Panne du cœur par exploitation d’un correctif critique en retard

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats (SV01, SV02, SV03).
**Actifs métier :** B02, B03, B04 ; **supports :** T01, T02, T09, T10, T11, T18, T21 ; **dépendances :** PR01, PR02, PR05.
**Propriétaire métier proposé :** Sinistres ; coordination DG des services partagés. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Attaquant exploitant une vulnérabilité logicielle critique. **Événement :** Déni de service logiciel ou crash du cœur sans chiffrement.
**Condition :** 41 correctifs critiques en retard dont huit cœur ; CVE, exposition et exploitabilité non fournies ; responsabilité éditeur ne prouve pas résolution.
**Chaîne cause→événement→conséquence :** Atteinte d’une interface vulnérable supposée accessible → Exploitation d’un défaut critique non corrigé → Crash/dégradation du cœur ; même défaut possible sur secours → Interruption des traitements métier au-delà des tolérances.
**Conséquence métier :** Indisponibilité des traitements centraux et réconciliation des opérations interrompues.
**Preuves :** P01, P05, P09, P11, P13, P14 ; slides sources 3, 4, 5, 6, 7.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C01, C02, C06, C10, C12, C14 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J08, J09, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un épisode de crash central attribuable à une exploitation non chiffrante. **Frontière :** Si l’exploitation sert un rançongiciel, attribuer l’épisode final à R02 et R04 devient facteur causal ; aucune addition des heures du même cœur.

**Hypothèses AR04 :** AR04 : CVE et exposition inconnues ; retenir l’exploitation comme scénario conditionnel, non comme faille exploitable démontrée. ; AR04 : durées 8/24/72 h et probabilités 10/35/70 % à valider.

**Inhérent — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. 35 % de travail ; criticité et retard ne prouvent pas atteignabilité ni exploit connu. Fourchette large, requalification nécessaire après inventaire CVE. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 3 / 5 / 5 | Hypothèses 8/24/72 h ; sur déclaration 8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule 12 h à une vulnérabilité commune. Aucune barrière actuelle créditée dans cet état. |
| Financier | 3 / 4 / 5 | Repère F02 : 24 ×120=2 880 kMAD →4 ; bas 8 ×120=960 →3 ; haut 72 ×120=8 640 →5. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 1 / 1 | Déni de service borné : aucune lecture de données dans cette chaîne. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 2 / 3 | Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Conséquence de continuité et droits conditionnelle 3, pas d’illégalité déjà constatée. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Atteinte à la confiance supposée communauté au central, nationale au haut. Aucune barrière actuelle créditée dans cet état. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/70% de travail. La découverte des retards n’est pas leur correction. EDR/SOC et réplication ne démontrent pas blocage du défaut ou secours exempt. Aucun gain chiffré. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 3 / 5 / 5 | Hypothèses 8/24/72 h ; sur déclaration 8 h →3/5/5. Ne pas appliquer mécaniquement le test de bascule 12 h à une vulnérabilité commune. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 3 / 4 / 5 | Repère F02 : 24 ×120=2 880 kMAD →4 ; bas 8 ×120=960 →3 ; haut 72 ×120=8 640 →5. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 1 / 1 | Déni de service borné : aucune lecture de données dans cette chaîne. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 2 / 3 | Transactions réversibles interrompues au central, isolées ou plus étendues aux bornes ; pas altération massive affirmée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Conséquence de continuité et droits conditionnelle 3, pas d’illégalité déjà constatée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Atteinte à la confiance supposée communauté au central, nationale au haut. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Liste CVE, preuve de patch et tests de régression ; Exposition réelle du cœur et chemins réseau ; Défaut commun au secours et capacité de correction en urgence.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R05 — Détournement d’un paiement par changement frauduleux de RIB

**Processus :** Modifier les coordonnées de paiement et régler les sinistres (SV02).
**Actifs métier :** B01, B03, B04 ; **supports :** T01, T03, T07, T17, T20 ; **dépendances :** PR04, PR01, PR11.
**Propriétaire métier proposé :** Sinistres. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Fraudeur externe, employé ou opérateur de centre d’appels complice/compromis. **Événement :** Validation et exécution d’un règlement légitime vers un RIB substitué.
**Condition :** Un gestionnaire crée le bénéficiaire et valide seul <=50 kMAD ; centre étranger modifie les RIB ; vérification indépendante non établie.
**Chaîne cause→événement→conséquence :** Obtention d’une modification de RIB via centre, mobile ou autre canal → Enregistrement du bénéficiaire frauduleux → Validation insuffisamment indépendante → Un paiement légitime part au fraudeur, reste à indemniser/récupérer.
**Conséquence métier :** Perte nette sur un paiement détourné et contestation de l’assuré ; le dossier assuré peut être légitime.
**Preuves :** P03, P08 ; slides sources 3, 4, 5, 6, 8.
**Incidents :** I02 — Direct : 14 détournements confirmés, total net 520 kMAD ; six centre, cinq mobile, trois inconnus. Une seule population.
**Contrôles existants :** C04, C09, C17 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J05, J06, J08, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un paiement détourné ; occurrence annuelle = au moins un paiement, non nombre annuel de cas. **Frontière :** I02 entier affecté à R05. R10 = faux sinistre payé, non RIB substitué d’un sinistre légitime. Un même versement multi-technique reste une seule perte.

**Hypothèses AR05 :** AR05 : unité un paiement ; intervalle 15–80 kMAD fourni, pertes annexes non ajoutées. ; AR05 : 90 % annuel prospectif proposé ; stabilité du processus et absence de changement post-arrêté supposées.

**Inhérent — V5 / I3 / S15 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=4/5/5 pour 60%/90%/99% de travail. Hypothèse 90 % de répétition d’au moins un paiement sur l’horizon ; 14 cas historiques motivent V5 sans convertir 14 en probabilité ou ARO future. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 1 / 1 | Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de 14 cas, jamais perte unique. Le seuil 50 n’est pas plafond universel. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 2 / 3 | Données d’identité/RIB d’une victime, gravité élevée supposée : niveau 2 ; haut plusieurs personnes <=100 de gravité élevée →3. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 3 / 3 / 3 | Un paiement non autorisé suffit au niveau 3 de la grille, indépendamment de son montant. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 3 | Paiement indu et atteinte substantielle aux droits : conséquence 3 conditionnelle, non constat juridique d’une infraction de Kawkab. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 1 / 2 / 3 | Litige individuel au central ; campagne liée médiatisée au haut 3 sans national présumé. Aucune barrière actuelle créditée dans cet état. |

I central=3 par maximum, donc V×I=5 ×3=15. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V5 / I3 / S15 ; brut Élevé, décision Élevé ; confiance B.**

V bas/central/haut=4/5/5 pour 60%/90%/99% de travail. Répétition historique malgré les contrôles ; seuil 50 et directions séparées ne démontrent pas séparation effective. V5 conservé, borne basse V4 ; pas de fréquence Poisson imposée. Confiance V=B.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Un paiement peut être repris sans arrêt significatif du service ; haut perturbation limitée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 1 / 1 | Fourchette fournie F04 : 15–80 kMAD nets par cas →1. 520 kMAD I02 est total de 14 cas, jamais perte unique. Le seuil 50 n’est pas plafond universel. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 2 / 3 | Données d’identité/RIB d’une victime, gravité élevée supposée : niveau 2 ; haut plusieurs personnes <=100 de gravité élevée →3. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 3 / 3 / 3 | Un paiement non autorisé suffit au niveau 3 de la grille, indépendamment de son montant. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 3 | Paiement indu et atteinte substantielle aux droits : conséquence 3 conditionnelle, non constat juridique d’une infraction de Kawkab. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 1 / 2 / 3 | Litige individuel au central ; campagne liée médiatisée au haut 3 sans national présumé. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=3 par maximum, donc V×I=5 ×3=15. Bande brute conservée. Preuves répétées I02 et unité de perte bornée ; projection de répétition reste un jugement de confiance B.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** DG avec propriétaire, sous délégation, maintien temporaire<=90 jours, revue<=30 jours. Confiance B ne vaut pas acceptation ; décision écrite du propriétaire et autorité sous délégation. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Montants et dates des 14 cas, rattachements pour éviter doublons ; Flux et habilitations RIB/validation par canal ; Vérification indépendante et récupération nette.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R06 — Lecture inter-banques via l’autorisation défaillante des API

**Processus :** Émettre, gérer et consulter les contrats ; Servir la relation assurés et intermédiaires par les canaux (SV03, SV04).
**Actifs métier :** B01, B02 ; **supports :** T01, T05, T18 ; **dépendances :** PR06, PR01, PR05.
**Propriétaire métier proposé :** Distribution. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Utilisateur bancaire autorisé dans son périmètre ou détenteur de son jeton. **Événement :** Lecture de contrats d’une autre banque par référence d’objet.
**Condition :** Test juin 2026 : contrôle d’autorisation inter-banques défaillant ; aucun retest de correction fourni.
**Chaîne cause→événement→conséquence :** Authentification légitime d’un partenaire bancaire → Changement d’identifiant de contrat dans une requête (hypothèse de chemin) → Autorisation de périmètre insuffisante → Lecture hors portefeuille et divulgation à un tiers bancaire.
**Conséquence métier :** Exposition de données contractuelles entre partenaires ; aucune modification de paiement présumée.
**Preuves :** P06, P09 ; slides sources 3, 4, 6.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C07, C10, C16 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J08, J10 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Une campagne d’accès API liée ; personnes distinctes exposées dédupliquées. **Frontière :** Utilisateur API bancaire et défaut d’autorisation objet, distinct du secret portail R01. Le test n’est pas un incident d’exploitation observé.

**Hypothèses AR06 :** AR06 : aucune donnée sur volumétrie ni exploitation après test ; cas 300/5 000/50 000 distincts proposés. ; AR06 : défaut présumé non démontré corrigé, sans prétendre encore exploitable au 30/11.

**Inhérent — V4 / I4 / S16 ; brut Critique, décision Critique ; confiance C.**

V bas/central/haut=3/4/5 pour 20%/60%/90% de travail. Probabilité centrale 60 % proposée : défaut démontré en test, exposition active et utilisateurs effectifs inconnus. Aucun incident réel extrapolé du test. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Lecture seule, pas interruption au central ; investigation peut perturber au haut 2. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 3 / 4 | Réponse supposée 500 kMAD (F03), haut 1 500 si extension ; estimation de travail, sans tarif par contrat. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 3 / 4 / 4 | 300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 1 / 1 | Pas écriture dans le scénario borné. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Atteinte aux droits et obligations de sécurité conditionnelle ; portée 4 à instruire, sans amende inventée. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Communauté des banques/assurés au central, partenaire perdu ou national au haut 4. Aucune barrière actuelle créditée dans cet état. |

I central=4 par maximum, donc V×I=4 ×4=16. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V4 / I4 / S16 ; brut Critique, décision Critique ; confiance C.**

V bas/central/haut=3/4/5 pour 20%/60%/90% de travail. Test et WAF sont reconnus ; le WAF ne prouve pas l’autorisation métier et aucun retest ne démontre correction. Même V4, forte incertitude sur exploitation annuelle. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Lecture seule, pas interruption au central ; investigation peut perturber au haut 2. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 3 / 4 | Réponse supposée 500 kMAD (F03), haut 1 500 si extension ; estimation de travail, sans tarif par contrat. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 3 / 4 / 4 | 300/5 000/50 000 personnes ordinaires supposées →3/4/4. Taille des portefeuilles accessible non connue. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 1 / 1 | Pas écriture dans le scénario borné. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Atteinte aux droits et obligations de sécurité conditionnelle ; portée 4 à instruire, sans amende inventée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Communauté des banques/assurés au central, partenaire perdu ou national au haut 4. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=4 par maximum, donc V×I=4 ×4=16. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Retest complet autorisation et segmentation des portefeuilles ; Journaux API et usages réels depuis juin ; Nombre de personnes et champs accessibles.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R07 — Nouvelle exposition publique d’un espace GED cloud

**Processus :** Déclarer et instruire les sinistres ; Mettre à disposition les pièces des dossiers et contrats (SV05, SV01).
**Actifs métier :** B02, B03, B06 ; **supports :** T06, T13, T18, T12 ; **dépendances :** PR03, PR01, PR05.
**Propriétaire métier proposé :** Sinistres. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Erreur de configuration administrative, puis tiers pouvant accéder publiquement. **Événement :** Ouverture accidentelle d’un espace GED sans authentification.
**Condition :** Un espace corrigé ; revue trimestrielle prévue mais non prouvée ; journaux cloud non intégrés au SOC.
**Chaîne cause→événement→conséquence :** Modification erronée d’une permission cloud → Publication d’un espace contenant des pièces → Détection tardive possible → Données personnelles exposées même sans preuve de consultation.
**Conséquence métier :** Perte de maîtrise de la confidentialité, vérifications et communication conditionnelle ; consultation effective non affirmée.
**Preuves :** P04, P09, P11, P13, P15 ; slides sources 3, 4, 5, 6, 7, 8.
**Incidents :** I04 — Direct : même événement que P04, 8 200 documents, environ 2 500 assurés,19 jours ; consultation non établie.
**Contrôles existants :** C05, C10, C11, C13, C15 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J02, J03, J08, J10, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Une configuration publique et sa période d’exposition ; personnes distinctes, pas documents. **Frontière :** P04 et I04 ne sont pas deux événements. R07 = publication involontaire ; R08 = réutilisation par prestataire étranger. Même document/personne dédupliqué dans un épisode lié.

**Hypothèses AR07 :** AR07 : magnitude centrale représentative de I04, non identité document/personne ; sensibilité santé à confirmer. ; AR07 : crédit V4→V3 provisoire de la correction localisée, confiance C ; borne haute sans bénéfice de classe V.

**Inhérent — V4 / I4 / S16 ; brut Critique, décision Critique ; confiance C.**

V bas/central/haut=3/4/5 pour 35%/65%/90% de travail. 65 % de travail en l’absence des contrôles crédités, motivé par l’épisode observé mais non mesuré par celui-ci. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Exposition sans panne au central ; investigation/restriction limitée possible. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 3 / 4 | Réponse centrale 500 kMAD de travail, haut 1 500. F05 par dossier non appliqué aux 8 200 documents ou 2 500 personnes faute de dénominateur. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 3 / 4 / 5 | Bas 300 ordinaires →3 ; central 2 500 personnes de gravité élevée supposée →4 ; haut 20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 1 / 1 | Exposition en lecture ; aucune altération présumée. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Réaction communauté au central, nationale au haut ; durées non observées. Aucune barrière actuelle créditée dans cet état. |

I central=4 par maximum, donc V×I=4 ×4=16. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 15%/40%/75% de travail. Crédit étroit de la fermeture prouvée du seul espace : ce chemin connu est fermé ; point de travail 40 %, non réduction systémique mesurée. Revue trimestrielle et CSPM non crédités. Haut 75 % maintient V4. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Exposition sans panne au central ; investigation/restriction limitée possible. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 3 / 4 | Réponse centrale 500 kMAD de travail, haut 1 500. F05 par dossier non appliqué aux 8 200 documents ou 2 500 personnes faute de dénominateur. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 3 / 4 / 5 | Bas 300 ordinaires →3 ; central 2 500 personnes de gravité élevée supposée →4 ; haut 20 000 de gravité élevée →5. Présence santé exacte et nombre futur non établis. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 1 / 1 | Exposition en lecture ; aucune altération présumée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Obligations sécurité/sous-traitance/formalités à examiner ; pas d’infraction certaine déduite du seul récit. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Réaction communauté au central, nationale au haut ; durées non observées. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** R07 : correction du seul espace public documentée ; réduction de jugement V4→V3, C, limitée au chemin connu. Haut actuelV4 et I inchangé ; pas preuve de gouvernance cloud générale.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Preuve de correction et inventaire complet des espaces ; Logs d’accès aux 19 jours et personnes distinctes ; Rapports de revue cloud et nature santé des pièces.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R08 — Réutilisation indue de données par le centre d’appels étranger

**Processus :** Modifier les coordonnées de paiement et régler les sinistres ; Servir la relation assurés et intermédiaires par les canaux (SV04, SV02).
**Actifs métier :** B01, B04 ; **supports :** T17, T07 ; **dépendances :** PR04, PR01.
**Propriétaire métier proposé :** Distribution ; Sinistres associé pour les données RIB. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Opérateur du centre étranger ou sous-traitant ultérieur non autorisé. **Événement :** Copie puis réutilisation/divulgation de coordonnées et RIB hors instructions.
**Condition :** Accès RIB au centre et absence de clause d’audit sécurité rapportés ; pays, flux et preuve d’autorisation du transfert manquants.
**Chaîne cause→événement→conséquence :** Accès de travail légitime à des données d’assurés → Extraction ou copie non autorisée → Réutilisation ou communication à un autre destinataire → Atteinte aux personnes et contrôle contractuel/juridique du traitement international.
**Conséquence métier :** Divulgation et perte de maîtrise des données traitées hors du pays, indépendamment d’un paiement frauduleux.
**Preuves :** P08, P10, P15 ; slides sources 3, 4, 6, 7.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C09, C11, C15, C17 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J02, J03, J04, J10, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Une campagne de réutilisation liée et ses personnes distinctes. **Frontière :** La localisation étrangère n’est pas à elle seule une illégalité. I02 appartient à R05 et ne prouve pas une fuite chez le centre. Un même abus RIB/fuite donne des composantes d’un épisode, pas deux totaux.

**Hypothèses AR08 :** AR08 : contenu et volume accessibles au centre inconnus ; central 500 personnes proposé. ; AR08 : garanties, pays et voie légale non établis ; risque opérationnel coté, licéité de la pratique suspendue à vérification.

**Inhérent — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/75% de travail. 35 % de travail faute de données sur habilitations, instructions et abus de données ; ne pas assimiler tout accès étranger à une fuite. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Mesures de confinement du centre peuvent perturber le service : cas de travail 4 h, repli sans tolérance formelle →2 ; haut 8 h →3. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 3 / 4 | Réponse 500 kMAD supposée ; haut 1 500. Aucun coût juridique ou sanction chiffrée présumé. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 3 / 4 / 5 | 11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 1 / 2 | Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Conséquence juridique 3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 3 / 4 | Réaction des assurés/partenaires au central, nationale au haut. Aucune barrière actuelle créditée dans cet état. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/75% de travail. Relation contractuelle et déclarations siège existent, sans preuve de leur couverture des flux. Aucun crédit numérique de clause ou d’audit absent ; V3 inchangé. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 2 / 3 | Mesures de confinement du centre peuvent perturber le service : cas de travail 4 h, repli sans tolérance formelle →2 ; haut 8 h →3. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 3 / 4 | Réponse 500 kMAD supposée ; haut 1 500. Aucun coût juridique ou sanction chiffrée présumé. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 3 / 4 / 5 | 11/500/20 000 personnes avec RIB/identité de gravité élevée supposée →3/4/5 ; échelle de travail, pas export constaté. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 1 / 2 | Lecture et réutilisation dans cette frontière ; changement frauduleux de RIB classé R05. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Conséquence juridique 3 conditionnelle ; document non retrouvé P10 ne démontre pas absence d’autorisation ni manquement acquis. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 3 / 4 | Réaction des assurés/partenaires au central, nationale au haut. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Pays, destinataires, flux et sous-traitants ultérieurs ; Autorisation/voie CNDP et formalités couvrant les traitements ; Contrats complets, instructions et droit d’audit effectif.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R09 — Saturation malveillante du service mobile

**Processus :** Servir la relation assurés et intermédiaires par les canaux (SV04).
**Actifs métier :** B01, B02, B05 ; **supports :** T03, T05, T08, T18, T20 ; **dépendances :** PR03, PR09, PR05.
**Propriétaire métier proposé :** Distribution. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Attaquant externe de déni de service. **Événement :** Saturation du mobile empêchant l’accès des assurés.
**Condition :** Capacité de protection WAF/anti-DDoS non démontrée ; mobile non testé en reprise et signaux cloud hors SOC.
**Chaîne cause→événement→conséquence :** Afflux malveillant de requêtes → Saturation d’une ressource du canal mobile → Service mobile indisponible malgré un cœur potentiellement disponible → Perte de service digital et pertes nettes non différées.
**Conséquence métier :** Indisponibilité d’un canal, sans supposer l’arrêt total des déclarations ou du cœur.
**Preuves :** P09, P13, P14, P15 ; slides sources 3, 4, 6, 7, 8.
**Incidents :** I03 — Direct : saturation malveillante mobile 3 h,45 kMAD observés. Ni panne fournisseur ni preuve de perte 30 kMAD/h réalisée.
**Contrôles existants :** C10, C15, C16 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J08, J09, J10 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un épisode de saturation du canal mobile. **Frontière :** R09 = cause malveillante de saturation ; R11 = panne non malveillante du fournisseur. Ne pas ajouter 30/h au 120/h cœur pour les mêmes opérations.

**Hypothèses AR09 :** AR09 : 3/6/24 h sont des durées prospectives ; le futur repère 30/h ne réécrit pas la perte 45 historique. ; AR09 : tolérance du canal et effet des protections inconnus, donc impact C.

**Inhérent — V4 / I3 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=3/4/5 pour 20%/60%/90% de travail. 60 % de travail proposé : un événement historique et la dépendance digitale motivent V4, sans fréquence statistique fiable. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 2 / 3 / 4 | Durées de travail 3/6/24 h sur canal sans tolérance dédiée : repli v 1 →2/3/4, confiance C. P14 déclaration 8 h ne vaut pas RTO mobile. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 2 / 3 | Repère futur F01 : 6 ×30=180 kMAD →2 ; bas 3 ×30=90 →1 ; haut 24 ×30=720 →3. Conserver I03 à 45 kMAD pour 3 h. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 1 / 1 | Saturation bornée sans divulgation. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 1 / 2 | Pas altération au central ; possibles soumissions à réconcilier au haut 2. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 1 / 2 / 3 | Perturbation limitée au central, conséquence 3 éventuelle selon atteinte aux droits. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 1 / 2 / 3 | Réaction limitée <=7 jours au central, élargissement possible au haut 3. Aucune barrière actuelle créditée dans cet état. |

I central=3 par maximum, donc V×I=4 ×3=12. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V4 / I3 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=3/4/5 pour 20%/60%/90% de travail. WAF nominal et SOC existent, efficacité anti-saturation inconnue. Pas de baisse V ni de durée garantie ; l’incident 3 h n’est pas la durée maximale future. Confiance V=B.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 2 / 3 / 4 | Durées de travail 3/6/24 h sur canal sans tolérance dédiée : repli v 1 →2/3/4, confiance C. P14 déclaration 8 h ne vaut pas RTO mobile. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 2 / 3 | Repère futur F01 : 6 ×30=180 kMAD →2 ; bas 3 ×30=90 →1 ; haut 24 ×30=720 →3. Conserver I03 à 45 kMAD pour 3 h. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 1 / 1 | Saturation bornée sans divulgation. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 1 / 2 | Pas altération au central ; possibles soumissions à réconcilier au haut 2. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 1 / 2 / 3 | Perturbation limitée au central, conséquence 3 éventuelle selon atteinte aux droits. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 1 / 2 / 3 | Réaction limitée <=7 jours au central, élargissement possible au haut 3. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=3 par maximum, donc V×I=4 ×3=12. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Capacité anti-DDoS testée et métriques WAF ; Modes dégradés et tolérance métier du canal ; Composantes réelles des 45 kMAD I03.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R10 — Indemnisation d’un faux sinistre à partir d’images manipulées

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Contrôler et investiguer la fraude exploitant le SI (SV06, SV01, SV02).
**Actifs métier :** B03, B04, B05 ; **supports :** T01, T03, T06 ; **dépendances :** PR01, PR08.
**Propriétaire métier proposé :** Antifraude ; Sinistres responsable du paiement. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Déclarant fraudeur utilisant images réemployées ou générées/modifiées. **Événement :** Acceptation d’un sinistre auto fictif ou surévalué et paiement indu.
**Condition :** Hausse des déclarations suspectes à photos réutilisées/IA ; contrôle par sondage sans taux de couverture ou d’efficacité fourni.
**Chaîne cause→événement→conséquence :** Soumission d’une image trompeuse → Échantillonnage ne sélectionnant pas le dossier ou examen trompé → Validation métier de la matérialité du faux sinistre → Paiement au bénéficiaire non éligible.
**Conséquence métier :** Perte nette sur un faux sinistre accepté ; aucune preuve que les 1 900 signalements aient tous été payés ou frauduleux.
**Preuves :** P07 ; slides sources 3, 4, 6.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C08, C17 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J05, J06, J08 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un faux sinistre payé à tort, paiements fractionnés regroupés par dossier. **Frontière :** R10 = défaut de preuve du sinistre ; R05 = destination RIB d’une dette légitime. I02 ne calibre pas la fréquence d’images frauduleuses.

**Hypothèses AR10 :** AR10 : conversion suspect→fraude→paiement inconnue ; ne pas diviser 1 900 par 1 350 pour en tirer V. ; AR10 : montant central 50 kMAD est proxy non spécifique, haut 500 pour sensibilité ; quantification différée faute de données.

**Inhérent — V4 / I3 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/4/5 pour 5%/60%/90% de travail. 60 % de travail pour au moins un faux dossier payé dans l’année, hypothèse plausible mais non calibrée face au volume de signalements. Bas 5 % révèle l’incertitude sur conversion en paiements. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut 2. Aucune barrière actuelle créditée dans cet état. |
| Financier | 1 / 1 / 3 | 15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central 50 →1. Haut 500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 1 / 2 | Image trompeuse pas nécessairement donnée de victime ; bas/central 1, identité réutilisée d’une personne au haut 2. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 3 / 3 / 3 | Paiement indu isolé →3, même pour montant<100 kMAD. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 1 / 2 / 3 | Écart et litige 2 au central, obligation substantielle 3 si conséquences établies. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 1 / 2 / 3 | Litige limité 2 au central, médiatisation communautaire 3 au haut. Aucune barrière actuelle créditée dans cet état. |

I central=3 par maximum, donc V×I=4 ×3=12. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V4 / I3 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/4/5 pour 5%/60%/90% de travail. Contrôle par sondage reconnu ; aucun taux de détection ou paiement empêché n’est fourni. Même V4 central et bornes, sans assimiler 1 900 suspects à 1 900 pertes. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 1 / 1 / 2 | Une instruction de dossier et contestation sans panne du service ; perturbation locale au haut 2. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 1 / 1 / 3 | 15–80 kMAD F04 concerne fraude paiement ; transposition au faux sinistre explicitement hypothétique au central 50 →1. Haut 500 →3 pour tester l’inadéquation du proxy. Pas perte observée de ce type. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 1 / 2 | Image trompeuse pas nécessairement donnée de victime ; bas/central 1, identité réutilisée d’une personne au haut 2. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 3 / 3 / 3 | Paiement indu isolé →3, même pour montant<100 kMAD. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 1 / 2 / 3 | Écart et litige 2 au central, obligation substantielle 3 si conséquences établies. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 1 / 2 / 3 | Litige limité 2 au central, médiatisation communautaire 3 au haut. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=3 par maximum, donc V×I=4 ×3=12. Bande brute conservée. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** DG avec propriétaire, sous délégation, maintien temporaire<=90 jours, revue<=30 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Échantillon de dossiers payés réellement frauduleux ; Performance et couverture du contrôle photo ; Distribution des montants propres aux faux sinistres.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R11 — Panne du fournisseur cloud ou d’une dépendance d’accès

**Processus :** Déclarer et instruire les sinistres ; Servir la relation assurés et intermédiaires par les canaux ; Mettre à disposition les pièces des dossiers et contrats (SV04, SV05, SV01).
**Actifs métier :** B02, B03, B05, B06 ; **supports :** T03, T06, T08, T12, T18, T20 ; **dépendances :** PR03, PR09, PR05.
**Propriétaire métier proposé :** Sinistres ; Distribution associée et coordination DG. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Défaillance non malveillante du fournisseur cloud ou du DNS/réseau d’accès. **Événement :** Indisponibilité du mobile et/ou de la GED malgré un cœur disponible.
**Condition :** Dépendance cloud commune à confirmer ; garanties de sauvegarde GED non vérifiées, rapport détaillé de test non joint, mobile non testé.
**Chaîne cause→événement→conséquence :** Panne du service hébergé ou dépendance d’accès → Indisponibilité des pièces GED et/ou du canal mobile → Repli local impossible ou limité (hypothèse à vérifier) → Retards d’instruction et perte d’accès digital.
**Conséquence métier :** Interruption de service hébergé et retards sans supposer une destruction du cœur ou une perte permanente de toutes pièces.
**Preuves :** P09, P11, P13, P14, P15 ; slides sources 3, 4, 6, 7.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C10, C13, C14, C15 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J02, J08, J09, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Un épisode fournisseur/dépendance ; GED et mobile impactés ensemble regroupés. **Frontière :** La co-panne GED/mobile est une hypothèse de dépendance, pas une topologie vérifiée. Cause distincte de DDoS R09. Pas appliquer 120/h cœur à un cœur fonctionnel.

**Hypothèses AR11 :** AR11 : dépendance commune et mode dégradé inconnus ; durées 4/12/48 h proposées. ; AR11 :500 kMAD central est proxy net sans ventilation, aucun SLA cloud déduit du secours Rabat.

**Inhérent — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/30%/65% de travail. 30 % de travail faute de SLA, historique fournisseur et diversité des dépendances. Pas d’incident cloud déduit de I03. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 2 / 4 / 5 | Cas 4/12/48 h ; tolérances GED/mobile absentes : repli v 1 →2/4/5, confiance C. Les délais P14 d’autres services restent distincts. Aucune barrière actuelle créditée dans cet état. |
| Financier | 2 / 3 / 4 | Coût net d’épisode supposé 100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au 30/h faute de ventilation. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 1 / 1 | Panne bornée, pas fuite présumée. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 1 / 2 / 3 | Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 1 / 2 / 3 | Perturbation contractuelle 2, conséquence substantielle 3 si atteinte aux droits démontrée. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 1 / 3 / 4 | Réaction communauté au central, partenaire/national au haut. Aucune barrière actuelle créditée dans cet état. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I4 / S12 ; brut Élevé, décision Élevé ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/30%/65% de travail. Sauvegarde et test GED reconnus sans durée vérifiable ; pas de test mobile. Le test cœur 12 h ne borne pas ce fournisseur ; aucune remise V/I automatique. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 2 / 4 / 5 | Cas 4/12/48 h ; tolérances GED/mobile absentes : repli v 1 →2/4/5, confiance C. Les délais P14 d’autres services restent distincts. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 2 / 3 / 4 | Coût net d’épisode supposé 100/500/1 500 kMAD →2/3/4, incluant réponse et service, non additionné au 30/h faute de ventilation. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 1 / 1 | Panne bornée, pas fuite présumée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 1 / 2 / 3 | Resoumissions réversibles, lot limité au central ; pas de corruption systémique affirmée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 1 / 2 / 3 | Perturbation contractuelle 2, conséquence substantielle 3 si atteinte aux droits démontrée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 1 / 3 / 4 | Réaction communauté au central, partenaire/national au haut. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=4 par maximum, donc V×I=3 ×4=12. Plancher I4 : au moins Élevé. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** SLA, architecture zones, DNS et indépendance GED/mobile ; Rapport GED et test mobile de bout en bout ; Mode dégradé, pièces locales et effets sur instruction.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.

### R12 — Compromission des copies et de l’identité de reprise

**Processus :** Déclarer et instruire les sinistres ; Modifier les coordonnées de paiement et régler les sinistres ; Émettre, gérer et consulter les contrats ; Mettre à disposition les pièces des dossiers et contrats (SV01, SV02, SV03, SV05).
**Actifs métier :** B02, B03, B04, B06 ; **supports :** T01, T02, T07, T10, T11, T12, T13, T18, T20 ; **dépendances :** PR01, PR03, PR05.
**Propriétaire métier proposé :** Sinistres ; coordination DG des services partagés. Titulaire/délégation à confirmer ; DSI/RSSI apportent le support technique.
**Menace :** Attaquant ayant compromis un administrateur AD ou cloud. **Événement :** Suppression/empoisonnement des points de reprise puis échec d’une restauration nécessaire.
**Condition :** Sauvegardes gérées via AD ; administrateurs cloud peuvent supprimer des copies ; immutabilité non démontrée et réplication susceptible de propager la corruption.
**Chaîne cause→événement→conséquence :** Compromission d’une identité d’administration → Accès aux sauvegardes/répliques puis suppression ou corruption → Survenance d’un besoin de reprise pendant la même période → Absence de copie propre ou identité de restauration fiable, prolongation de l’arrêt.
**Conséquence métier :** Dépassement majeur des tolérances et rapprochement incertain ; disponibilité technique d’une réplique ne prouve pas confiance métier.
**Preuves :** P02, P09, P11, P12, P13, P14, P15 ; slides sources 3, 4, 5, 6, 7.
**Incidents :** Aucun incident direct fourni ; absence de preuve ne signifie pas absence d’événement.
**Contrôles existants :** C02, C10, C12, C13, C14, C15 ; portée/efficacité/limites détaillées dans [le registre des contrôles](registre_controles_existants.md).
**Droit :** J01, J08, J09, J10, J11 ; statuts précis et sources officielles dans [le registre juridique](registre_juridique.md). Aucun manquement impératif confirmé par le seul dossier ; obligations à vérifier dans le registre juridique v 1. Une violation confirmée imposerait régularisation, quel que soit S.
**Unité :** Épisode conjoint sur douze mois : reprise compromise ET besoin réel de restauration ; pas probabilité conditionnelle de seul échec. **Frontière :** R12 est une branche aggravante de récupération dans R02/R04/R11 ou autre déclencheur. Le registre la distingue pour le propriétaire et les dépendances ; aucune ALE indépendante à ajouter.

**Hypothèses AR12 :** AR12 : probabilité jointe non calibrée ; pas somme ou produit indépendant de probabilités inconnues. ; AR12 :16/96/168 h sont gravités de branche ; immutabilité non démontrée ne veut pas dire absence certaine.

**Inhérent — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/65% de travail. 35 % proposé pour l’événement conjoint compromission+besoin ; la probabilité conditionnelle d’échec seul n’est pas substituée à V annuelle. Aucune indépendance des deux événements supposée. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Cas 16/96/168 h ; déclaration 8 h →4/5/5, sans garantie tirée du test cœur ordinaire. Aucune barrière actuelle créditée dans cet état. |
| Financier | 4 / 5 / 5 | Repère F02 central 96 ×120=11 520 kMAD →5 ; bas 16 ×120=1 920 →4 ; haut 20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent. Aucune barrière actuelle créditée dans cet état. |
| Confidentialité/vie privée | 1 / 2 / 3 | Accès à secrets de reprise au central 2 ; pas exfiltration massive présumée. Aucune barrière actuelle créditée dans cet état. |
| Intégrité/fraude | 3 / 4 / 5 | Lot non fiable et rapprochement 4 ; haut perte systémique irrécupérable 5 est hypothèse de gravité, non fait observé. Aucune barrière actuelle créditée dans cet état. |
| Juridique | 2 / 3 / 4 | Obligation de reprise et maîtrise des risques, conséquence 3 conditionnelle, pas sanction certaine. Aucune barrière actuelle créditée dans cet état. |
| Réputation | 2 / 4 / 5 | Perte de confiance nationale au central, durable>90 jours au haut hypothétique. Aucune barrière actuelle créditée dans cet état. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Actuel — V3 / I5 / S15 ; brut Élevé, décision Critique ; confiance C.**

V bas/central/haut=2/3/4 pour 10%/35%/65% de travail. Réplication 30 min, sauvegardes et test cœur 12 h sont réels mais ne démontrent pas une copie propre isolée ni un test cyber. MFA VPN/SOC partiels ne suffisent pas à chiffrer un bénéfice ; V3 inchangé. Confiance V=C.

| Dimension | Bas / central / haut | Justification propre à cet état |
|---|---|---|
| Opérationnel | 4 / 5 / 5 | Cas 16/96/168 h ; déclaration 8 h →4/5/5, sans garantie tirée du test cœur ordinaire. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Financier | 4 / 5 / 5 | Repère F02 central 96 ×120=11 520 kMAD →5 ; bas 16 ×120=1 920 →4 ; haut 20 160 →5. Composante d’un épisode parent, jamais total à ajouter au parent. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Confidentialité/vie privée | 1 / 2 / 3 | Accès à secrets de reprise au central 2 ; pas exfiltration massive présumée. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Intégrité/fraude | 3 / 4 / 5 | Lot non fiable et rapprochement 4 ; haut perte systémique irrécupérable 5 est hypothèse de gravité, non fait observé. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Juridique | 2 / 3 / 4 | Obligation de reprise et maîtrise des risques, conséquence 3 conditionnelle, pas sanction certaine. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |
| Réputation | 2 / 4 / 5 | Perte de confiance nationale au central, durable>90 jours au haut hypothétique. Aucun abaissement d’impact par contrôle dont l’effet ne serait pas prouvé. |

I central=5 par maximum, donc V×I=3 ×5=15. Plancher I5 : Critique même si S<=15. Hypothèse déterminante non testée sur probabilité, périmètre, durée ou efficacité. Confiance C bloque acceptation ordinaire ; aucun multiplicateur de V.

**Écart inhérent→actuel :** V et I centraux identiques : existence des contrôles reconnue mais effet sur cette chaîne non démontré. Absence de remise quantitative ne signifie ni absence ni inefficacité certaine ; demander les preuves listées.
**Circuit proposé selon borne haute :** Conseil pour exception temporaire licite <=30 jours, revue<=7 jours. Pas d’acceptation ordinaire en confiance C ; confirmer les hypothèses avant décision. Vérification de licéité des flux/clauses/formalités requise ; pas de pouvoir de déroger au droit impératif.
**À vérifier :** Suppression contrôlée et restauration isolée avec identité de secours ; Preuves d’immutabilité/retention et indépendance AD/cloud ; Temps de retour métier, données perdues et réconciliation.
**Résiduel cible : non évalué** ; aucune mesure catalogue présentée comme opérationnelle.


## Champs financiers exécutés au Sprint4

Valeurs annuelles en kMAD ;1 kMAD=1 000 MAD. Modèles actuels sous hypothèses, confianceC ; aucun score ordinal n’est transformé en montant.

| Risque | Unité événement | SLE | ARO/an | ALE analytique/an | Moyenne simulée/an | Médiane/an | P90/an | P95/an |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R02 | épisode central | 5 640,0 | 0,455 | 2 565,3 | 2 571,7 | 0,0 | 9 261,3 | 14 115,7 |
| R05 | cas individuel | 42,4 | 12,800 | 542,5 | 541,9 | 509,1 | 858,6 | 979,3 |

R12 est inclus comme branche de reprise dans R02, sans ALE indépendante. R05 : probabilité d’au moins un cas modélisée≈99,9918 %, supérieure au jugement initial90 %/haut99 % d’AR05, mais V5 inchangé. Le modèle est conditionnel à ses hypothèses ; leB ordinal ne certifie pas les paramètres financiersC. P95 est un percentile annuel modélisé, pas plafond ou intervalle de confiance. Aucun total de portefeuille ni effet de traitement calculé.
