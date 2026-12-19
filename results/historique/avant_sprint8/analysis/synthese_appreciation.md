# Appréciation préliminaire et qualité — Sprint 3

**État courant Sprint5 :** ce document conserve la synthèse historique Sprint3/4 ; lire [l’évaluation réparée et DP1](evaluation_risques.md) et [la cible et DP2](registre_residuel_cible.md). L’actuel est désormais5 Critiques/7 Élevés, confianceC ; les anciennes deux baisses de V ont été retirées.

**Actualisation Sprint4 :** les cotations ordinales de ce document sont conservées ; [la quantification R02/R05](quantification_financiere.md) est désormais exécutée, avec confiance financièreC et dépendances testées. Aucune cible ni acceptation.

**12 scénarios identifiés et cotés dans les états inhérent et actuel ; aucune cible cotée.** Registres complets en JSON et Markdown, matrices aux mêmes seuils, contrôles existants séparés des mesures candidates.

## Lecture du résultat

Au point central, l’actuel comporte quatre risques Critiques (R02, R04, R06, R12) et huit Élevés. L’inhérent comporte cinq Critiques (ajout de R07) et sept Élevés. R01 reste Élevé malgré V5→V4 ; R07 passe de Critique à Élevé par V4→V3. Ces deux crédits sont hypothétiques et ne sont pas des efficacités mesurées.

R06 arrive en tête centrale (16), puis R12/R02/R04 (15 mais Critiques par I5). R05 a aussi 15 mais I3 et bande Élevé ; les points ne remplacent pas le plancher de gravité. Les bornes hautes conduisent dix scénarios au circuit Critique ; R05 et R10 restent Élevés. Ce circuit prudent ne transforme pas leurs scores centraux.

Le risque de reprise R12 est transversal : identité, copies, fournisseur et retour métier. Son rang ne crée pas une perte indépendante. Le retard de patch R04 et la menace rançongiciel R02 ne deviennent pas deux sinistres lorsque la vulnérabilité sert le même chiffrement.

## Droit et priorités hors classement mécanique

Priorité de vérification des flux étrangers R08 : pays, destinataires, voie CNDP, contrats/instructions et audit (J02/J04/J11). P10 signifie pièce non retrouvée, pas infraction démontrée. Les obligations sectorielles ACAPS retenues au Sprint 2 s’appliquent selon leur champ ; la désignation IIV n’est pas une condition de cette instruction. JC01–JC04 restent conditionnelles.

R06 et R07 demandent de vérifier autorisations et exposition des données (J01/J08), sans présumer une exploitation API ni la consultation des documents publics. La qualité de preuve peut imposer collecte/escalade avant une décision de risque ; aucun score ne permet de déroger à une obligation impérative.

## Porte de qualité proposée

Onze scénarios restent en confiance globale C, seul R05 est B. Aucun A : preuves pédagogiques synthétiques, rapports techniques non joints, probabilités prospectives non calibrées. Le tableau est une appréciation de travail explicite, à confirmer avec propriétaires ; il n’autorise aucune acceptation ordinaire avec C. Si les cas de travail ne peuvent être validés ou bornés lors de cette consultation, remplacer la cotation concernée par indéterminée et suspendre la décision, sans fabriquer une valeur basse.

Les critères et seuils n’ont pas été modifiés après observation des scores. Le manque de preuve ne diminue pas V ; la confiance ne le multiplie pas. Les supports connus (EDR, SOC, tests, réplication, procédure) sont consignés avec limites ; leur existence ne prouve ni prévention de bout en bout ni restauration propre.

## Collecte prioritaire proposée, non consultation réalisée

1. Sinistres/Distribution/DSI : valider scénarios, propriétaires, tolérances et modes dégradés ; confirmer le contenu et la population des actifs.
2. RSSI/DSI/fournisseurs : obtenir tests autorisation API, accès privilégiés, correctifs, journaux cloud/portail et restauration isolée ; valider ou retirer les deux crédits de jugement.
3. Juridique/conformité/achats : obtenir formalités, flux étrangers, contrats et preuves de clauses ; traiter toute non-conformité applicable confirmée indépendamment du score.
4. Finance/Sinistres/antifraude : dédupliquer les 14 paiements et leurs pertes ; mesurer conversion des signalements images ; préciser les unités de coûts avant quantification.

Ces actions sont des demandes de preuve et de validation, pas une sélection budgétaire des 12 mesures. R02 et R05 sont sélectionnés pour la prochaine quantification, incluant R12 comme branche de R02. Aucune présentation produite.
