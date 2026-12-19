# Communication et consultation — Sprint 6

**Plan proposé, aucun message envoyé et aucune consultation effective revendiquée.** [Règles légales et sources](notifications_obligations.md). Les cibles internes ci-dessous ne sont pas des délais légaux, ni des SLA fournisseur établis.

| ID | Public et type | Déclencheur / rythme | Responsable / visa | Canal et contenu |
|---|---|---|---|---|
| COM01 | RSSI, DSI, SOC, directeur de crise/suppléant — Escalade interne | Signal sérieux de compromission ou service critique menacé. Cible interne 15 min pour alerte, cellule sous 30 min ; pas performance actuellement démontrée | SOC/RSSI / Préautorisation d’alerte interne à formaliser, pas attente du comité | Canal de crise indépendant du domaine à constituer. Faits/heure/périmètre, impact connu, niveau de confiance, décision d’isolement demandée ; inconnues explicites. |
| COM02 | DG, Sinistres, Distribution, Finance, conformité et communication — Pilotage interne | Activation et chaque changement d’impact/objectif. Point de situation cible sous 1 h puis au plus toutes les 2 h tant que crise active, et à chaque fait majeur ; objectifs internes | Directeur de crise / DG/suppléant habilité | Réunion/canal sûr et journal versionné hors SI compromis. Services ouverts/fermés, temps consommé versus RTO/MTD, pertes de données, décisions, ressources et prochaine mise à jour. |
| COM03 | Conseil et comité des risques — Escalade de risque interne | Borne Critique, maintien temporaire ou financement manquant. Saisine Conseil sous 24 h proposée par cadre ; pas délai légal de déclaration de cyberincident | DG/Risques / Conseil décide dans son mandat, comité recommande | Circuit d’urgence sécurisé à formaliser. Exposition actuelle/cible, bornes C, alternatives et coûts connus/inconnus, besoin de décision licite et expiration. |
| COM04 | Éditeur, cloud GED/mobile, SOC, DNS, banques exécutantes et API, centre d’appels — Coordination prestataires/partenaires | Service/données/identités tiers affectés ou dépendance de reprise. Prise de contact cible sous 30 min de besoin identifié ; réponse fournisseur selon vrai contrat, SLA manquant à obtenir | DSI et propriétaire de contrat / RSSI/conformité pour données partagées | Contact authentifié hors domaine et canal chiffré selon contrat. Périmètre, preuve de confiance, clés/accès, point de reprise, contraintes, relevés et décisions ; pas copie massive de données de santé. |
| COM05 | Agents, courtiers et personnel du centre d’appels — Consignes externes opérationnelles | Canal/accès perturbé ou compromission à prévenir. Information utile dès consigne approuvée ; cible interne premier message sous 1 h d’impact confirmé, mise à jour au fait majeur | Distribution/communication / DG/RSSI/conformité | Canal de diffusion authentifié à vérifier, pas portail compromis par défaut. Fonctions indisponibles, actions autorisées/interdites, prévention hameçonnage, point de contact validé ; aucun mode de paiement alternatif improvisé. |
| COM06 | Assurés concernés et représentants du service clients — Information externe adaptée | Impact de service ou risque pour les personnes nécessitant information. Selon faits, urgence et règles NL01/NL06 ; cible interne premier statut de service sous 2 h après qualification, sans attendre le rapport final et sans retarder devoir applicable | Communication et métiers / DG/conformité, suppléance à prévoir | Support sûr/accessibilité et groupe de destinataires qualifié, pas annonce à tous 1,1 million par défaut. Faits établis et incertitudes, impact, consignes de protection et contact authentifié ; consultation/vol de données non affirmés sans preuve. |
| COM07 | ACAPS et autres autorités compétentes selon faits — Qualification/communication sectorielle externe | Incident cyber et information appropriée requise dans le cadre sectoriel. Communication appropriée/opportune selon NL01 ; aucune échéance chiffrée uniforme identifiée dans art. 17 | Conformité/DG ou délégataire habilité / Mandat de notification avec suppléance, pas visa tardif bloquant une obligation | Canal officiel vérifié et accusé de réception. Chronologie, services touchés, mesures, faits connus/inconnus, prochaine mise à jour et interlocuteur. |
| COM08 | DGSSI/autorité nationale — Déclaration légale conditionnelle externe | NL02/NL04/NL05 si champ et événement pertinents établis. Selon texte : dès connaissance ou sans délai ; une cible interne ne crée pas une période de grâce | RSSI/conformité selon mandat préétabli / Conformité qualifie le champ en amont, signal initial complété ensuite | Canal officiel DGSSI authentifié, référence SN04 à revérifier. Éléments initiaux disponibles, impact, périmètre, mesures et compléments ; pas attendre forensic final ni réunion Conseil. |
| COM09 | CNDP/personnes selon obligation ou demande applicable — Qualification externe protection des données | Base spécifique, demande/condition opposable, ou changement des informations d’un traitement déclaré. NL06 : pas délai général 72 h identifié ; NL07 art. 15 sans délai pour changements concernés ; vérifier autres obligations | Conformité/responsable du traitement / Avis juridique et mandat ; instruction ne retarde pas un délai opposable | Canal officiel et dossier de formalités avec preuve de transmission. Identifier la base, le destinataire et le déclencheur ; tenir faits/impact/mesures et traçabilité de toute décision. |

## Consultations préparatoires et retour d’expérience

| ID | Participants | Quand | Décision à préparer |
|---|---|---|---|
| CONS01 | Sinistres/Finance/Distribution | G00 avant adoption des objectifs, puis revue après essais | Valider 6/18/36 h,15/30/120 min, sous-fonctions P14, minimum de service et modes alternatifs réellement possibles. |
| CONS02 | DSI/RSSI/SOC, éditeur et hébergeur | Avant devis/déploiement et avant EX01/EX02 | Prouver capacité, clés et identités de secours, copie propre, journaux et dépendances GED/mobile ; consigner limites. |
| CONS03 | Conformité/juridique/achats et prestataires | M12/G00 avant flux nouveaux, puis dès incident/changement | Qualifier rôles 05-20 ycompris art. 33, pays/voies CNDP, contrats, responsables et vraies modalités de notification. |
| CONS04 | DG/Conseil/Finance/Risques | Avant engagements/exception, revues trimestrielles et chaque écart critique | Financer lacunes et éventuel M10, nommer mandats/suppléants ; ne pas confondre plan annuel et acceptation temporaire. |
| CONS05 | Agents/courtiers, centre d’appels et service clients | Préparation des consignes avant exercice, puis retours opérationnels | Tester compréhension, contacts authentifiés et capacité de continuité sans modifier les paiements de manière non contrôlée. |
| CONS06 | Représentants du service assurés/usagers selon dispositif approuvé | Conception puis retour d’expérience, sans campagne réellement lancée ici | Évaluer clarté, accessibilité, besoins urgents et conséquences des fermetures de canal ; pas consultation effective prétendue. |

## Annuaire et règles

Titulaire/suppléant, téléphone hors domaine, canal, mandat, vérification et dernier test doivent être renseignés par rôle dans `crisis_contacts_template.json`. Les champs vides sont une lacune, pas des contacts prêts. Le canal public DGSSI est à revérifier, les interlocuteurs compagnie/prestataires ne sont pas inventés.

- Faits et hypothèses distingués, version/date/auteur/visa conservés
- Minimisation, confidentialité et canal authentifié ; pas de liste publique de données santé/RIB
- Délégataire de notification nommé avant incident pour éviter attente DG/Conseil
- Messages d’exercice marqués EXERCICE, aucun envoi réel sans mandat
- Accusé/référence et compléments horodatés après transmission réelle seulement

## Modèles à adapter, pas messages envoyés

### MSG01 — Point interne

[INC-ID] À[heure/fuseau], [faits vérifiés]. Services [ouverts/fermés], depuis[heure début connue ou intervalle]. Confiance[...], inconnues[...]. Mesures[...]. Décision attendue[...], responsable[...]. Prochaine mise à jour[...].

### MSG02 — Statut pour assurés/intermédiaires

Un incident perturbe actuellement[service]. Nous vérifions son périmètre et appliquons les mesures de sécurité nécessaires. Utilisez uniquement[canal authentifié validé]. Ne modifiez pas vos coordonnées de paiement sur demande non vérifiée. Prochaine information[...]. Les faits concernant les données seront précisés après qualification.

### MSG03 — Dossier initial autorité, à adapter

Émetteur/mandat[...], base et champ[NL...], première connaissance[...], faits établis/inconnus[...], périmètre/impact[...], mesures[...], point de contact vérifié[...], compléments[...]. Transmission[canal/heure/référence] à renseigner seulement après envoi réel.

Le nombre de documents/contrats n’est pas le nombre de personnes concernées. Une exposition publique ou un chiffrement ne prouve pas une exfiltration. La communication de service ne doit pas attendre une preuve finale de vol ; elle décrit précisément ce qui est connu et ce qui ne l’est pas.
