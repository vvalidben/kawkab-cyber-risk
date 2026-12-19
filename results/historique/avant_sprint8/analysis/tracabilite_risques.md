# Traçabilité et frontières — Sprint 3

## Toutes les observations et tous les incidents

| ID | Slide source | Risques et rôle |
|---|---:|---|
| P01 | 5 | R01 : Facteur/condition ou besoin ; voir fiche et registre P. ; R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P02 | 5 | R01 : Facteur/condition ou besoin ; voir fiche et registre P. ; R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P03 | 5 | R05 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P04 | 5 | R07 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P05 | 5 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R03 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P06 | 6 | R06 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P07 | 6 | R10 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P08 | 6 | R05 : Facteur/condition ou besoin ; voir fiche et registre P. ; R08 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P09 | 6 | R01 : Facteur/condition ou besoin ; voir fiche et registre P. ; R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R03 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. ; R06 : Facteur/condition ou besoin ; voir fiche et registre P. ; R07 : Facteur/condition ou besoin ; voir fiche et registre P. ; R09 : Facteur/condition ou besoin ; voir fiche et registre P. ; R11 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P10 | 6 | R08 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P11 | 7 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. ; R07 : Facteur/condition ou besoin ; voir fiche et registre P. ; R11 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P12 | 7 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P13 | 7 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. ; R07 : Facteur/condition ou besoin ; voir fiche et registre P. ; R09 : Facteur/condition ou besoin ; voir fiche et registre P. ; R11 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P14 | 7 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R04 : Facteur/condition ou besoin ; voir fiche et registre P. ; R09 : Facteur/condition ou besoin ; voir fiche et registre P. ; R11 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| P15 | 7 | R02 : Facteur/condition ou besoin ; voir fiche et registre P. ; R07 : Facteur/condition ou besoin ; voir fiche et registre P. ; R08 : Facteur/condition ou besoin ; voir fiche et registre P. ; R09 : Facteur/condition ou besoin ; voir fiche et registre P. ; R11 : Facteur/condition ou besoin ; voir fiche et registre P. ; R12 : Facteur/condition ou besoin ; voir fiche et registre P. |
| I01 | 8 | R02 : Analogie limitée : rançongiciel chez un agent, agence trois jours ; portail non atteint, aucune panne centrale ni fréquence centrale démontrée. |
| I02 | 8 | R05 : Direct : 14 détournements confirmés, total net 520 kMAD ; six centre, cinq mobile, trois inconnus. Une seule population. |
| I03 | 8 | R09 : Direct : saturation malveillante mobile 3 h,45 kMAD observés. Ni panne fournisseur ni preuve de perte 30 kMAD/h réalisée. |
| I04 | 8 | R07 : Direct : même événement que P04, 8 200 documents, environ 2 500 assurés,19 jours ; consultation non établie. |
| I05 | 8 | R01 : Direct : un compte confirmé compromis, 300 contrats consultés ; quatre signalements ne sont pas quatre compromissions. |

P14 est une exigence de continuité, pas un contrôle. I01 est une analogie externe limitée, I02 une seule population de 14 paiements, I03 seulement saturation mobile, I04 le même épisode que P04, I05 une compromission confirmée et 300 contrats (personnes à dédupliquer).

## Couverture demandée

| Thème | Scénarios |
|---|---|
| Identité et intermédiaires | R01 |
| Rançongiciel | R02 |
| Privilèges et fournisseurs | R03 |
| Correctifs critiques | R04 |
| Fraude RIB et paiement | R05 |
| Autorisation API bancaire | R06 |
| Exposition cloud | R07 |
| Prestataire étranger | R08 |
| Disponibilité digitale | R09, R11 |
| Images manipulées | R10 |
| Lacunes de détection | R01, R02, R03, R04, R06, R07, R09, R11, R12 |
| Reprise compromise et dépendances | R12, R02, R04, R11 |

## Éviter les doubles comptes

P09 est facteur transverse de détection/qualification, pas scénario de perte autonome en double. Moyenne 4 h ≠ containment, restauration, maximum ni durée supplémentaire à ajouter systématiquement.

- R02, R04, R11, R12 : Un seul épisode de panne, une chronologie et un coût cœur ; R12 branche de récupération, non ALE autonome.
- R05, R10 : Un versement unique ne donne qu’une perte nette ; distinguer sinistre légitime/RIB et sinistre fictif, marquer multi-technique si nécessaire.
- R01, R06, R07, R08 : Un épisode de divulgation multi-vecteurs : personnes et frais de réponse dédupliqués ; documents, contrats et personnes ne sont pas interchangeables.
- R09, R11, R02, R04 : F01 canal et F02 cœur ne se cumulent pas pour les mêmes transactions/durée ; défaut fournisseur et DDoS sont causes distinctes.
- R03, R02, R04 : Classer selon conséquence finale ; privilège ou correctif peuvent être vecteurs du rançongiciel sans seconde perte.
