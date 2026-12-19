# Sélection des deux risques à quantifier — Sprint 3

**R02 cœur rançongiciel et R05 détournement de paiement.** Sélection par matérialité et disponibilité relative des données ; pas par score ordinal seul. Aucun modèle SLE/ARO/ALE ou Monte-Carlo exécuté ici.

## R02

Cœur commun, tolérance déclaration 8 h, paiement 24 h et émission 48 h ; gravitéI5 et dépendance de reprise. Risque systémique, même si R06 a un S central supérieur.

**Données utilisables :** F02 :120 kMAD/h cœur ; F03 :300–800 kMAD incident majeur, chevauchements à lever ; P13 :test 12 h, perte 1 h, non test cyber ; P14 :tolérances métier.
**Manques :** Fréquence centrale non calibrée ; I01 n’est pas observation du cœur ; Durée cyber et probabilité conditionnelle de la branche R12 ; Ventilation pertes/réponse, différé vs perdu.
**Frontière future :** Un épisode central incluant branche R12. Ne pas ajouter ALE R12 ou canaux F01 pour même interruption.

## R05

14 paiements confirmés et 520 kMAD nets observés ; processus cœur de règlement et répétition, malgré perte unitaire inférieure à la panne centrale.

**Données utilisables :** I02 :14 cas, total 520 kMAD,6 centre/5 mobile/3 inconnus ; F04 :15–80 kMAD nets par cas ; P03 :seuil de validation seule 50 kMAD, pas plafond général.
**Manques :** Dates et montants individuels, dépendance des cas/campagnes ; Récupération nette et pertes annexes sans doublon ; Volumes d’opportunités et changements de processus.
**Frontière future :** SLE future par paiement détourné, fréquence future en cas/an ;520 kMAD n’est pas SLE. Pas de fréquence de fraude image déduite de I02.

## Autres candidats

- R06 : Prioritaire ordinal et juridique mais personnes, exploitation réelle et pertes par dossier inconnues ; sélection financière ne vaut pas déclassement.
- R07 : Épisode factuel utile mais consultation non établie et dénominateur du tarif par dossier non résolu.
- R10 : Signalements suspects sans nombre de faux dossiers effectivement payés ni montants spécifiques.
- R09 : Incident mobile 45 kMAD matériel à conserver, portée plus circonscrite que cœur ; ne pas recalculer son historique avec 30/h.
- R12 : Conservé comme branche de gravité du modèle R02, pas troisième modèle ou perte autonome.
