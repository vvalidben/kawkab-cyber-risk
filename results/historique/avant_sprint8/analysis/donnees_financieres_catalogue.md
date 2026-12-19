# Entrées financières et catalogue année 1

Transcription du cas ; aucune fréquence, ALE ou mesure retenue n’est estimée ici. 1 kMAD = 1 000 MAD ; 1 MMAD = 1 000 kMAD.

## Données financières de référence

| ID | Poste | Valeur et unité d’origine | Source | Précaution |
|---|---|---|---|---|
| F01 | Indisponibilité appli / portail | 30 kMAD / heure | Slide 09 | Coût net estimé ; exclut les déclarations simplement différées. |
| F02 | Interruption du progiciel central | 120 kMAD / heure | Slide 09 | Coûts métiers et IT ; éviter le double comptage avec l’appli et le portail. |
| F03 | Réponse à incident majeur | 300 à 800 kMAD / événement | Slide 09 | Investigation, assistance, remédiation initiale. |
| F04 | Fraude au règlement de sinistre | 15 à 80 kMAD / cas | Slide 09 | Perte nette par cas ; historique I02 comme point de calibration. |
| F05 | Exposition de données | 50 à 150 MAD / dossier concerné | Slide 09 | Gestion et information des assurés ; pas de sanction présumée. |

## Autres montants du cas

| ID | Poste | Valeur | Source | Nature |
|---|---|---|---|---|
| F06 | Budget additionnel année 1 | 2200 kMAD | Slide 02 | Contrainte du cas |
| F07 | Seuil de validation individuelle de règlement | 50 kMAD/règlement | Slide 05 | Seuil de droit existant, pas perte attendue |
| F08 | Perte nette historique des 14 règlements détournés | 520 kMAD au total | Slide 08 | Perte nette observée du cas |
| F09 | Coût historique de la saturation mobile de 3 h | 45 kMAD/incident | Slide 08 | Coût observé du cas |

I01 : impact compagnie non chiffré ; aucun zéro de perte n’est imputé. Aucune amende fournie. Pour F05, le nombre de dossiers concernés reste à définir avant tout calcul.

## Douze mesures candidates — diapositive source 10

Les IDs M01–M12 sont internes et suivent l’ordre de lecture par ligne, gauche puis droite. Toutes les mesures sont candidates, sans sélection ni mise en œuvre.

| ID | Mesure exacte | Coût année 1 (kMAD) |
|---|---|---:|
| M01 | EDR et SOC étendus (cloud, portail) | 380 |
| M02 | MFA portail intermédiaires et PAM | 450 |
| M03 | Double validation règlements / RIB | 160 |
| M04 | Durcissement et gestion des correctifs | 260 |
| M05 | Sécurité API bancassurance / retests | 300 |
| M06 | Antifraude sinistres (images, scoring) | 600 |
| M07 | Gestion de la posture cloud (CSPM) | 250 |
| M08 | Protection DDoS de l’appli mobile | 200 |
| M09 | Sauvegardes immuables / test restauration | 520 |
| M10 | Exercice de crise cyber et PRA | 150 |
| M11 | Sécurité des intermédiaires (charte, postes) | 220 |
| M12 | Audit tiers, contrats et conformité CNDP | 180 |

## Recalcul indépendant du catalogue

Lecture des cellules de coût par leur position dans le fichier source, distincte du registre normalisé :

- Colonne de gauche : 380 + 160 + 300 + 250 + 520 + 220 = **1 830 kMAD**.
- Colonne de droite : 450 + 260 + 600 + 200 + 150 + 180 = **1 840 kMAD**.
- Total indépendant : **3 670 kMAD = 3 670 000 MAD**.
- Somme du registre normalisé : **3 670 kMAD**.
- Total attendu par la consigne : **3 670 kMAD** ; écart : **0 kMAD**.
- Budget disponible : **2 200 kMAD = 2 200 000 MAD**.
- Dépassement du catalogue intégral par rapport au budget : **1 470 kMAD = 1 470 000 MAD**.

Aucun désaccord constaté ; aucun montant n’a été ajusté pour atteindre la cible. Le budget ne permet pas de prendre tout le catalogue aux prix indiqués. Les arbitrages et dépendances seront étudiés plus tard, sans compter plusieurs fois un contrôle partagé. Les ventilations CAPEX/OPEX, TVA et coûts après l’année 1 ne sont pas fournis.
