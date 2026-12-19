# Budget année 1 — Sprint 5

**Plafond :2 200 kMAD =2 200 000 MAD. Sélection :2 120 kMAD =2 120 000 MAD. Marge :80 kMAD =80 000 MAD.**

| Lot partagé compté une fois | Coût catalogue année 1 kMAD | Source |
|---|---:|---|
| M02 — MFA portail intermédiaires et PAM | 450 | Slide10 |
| M03 — Double validation règlements / RIB | 160 | Slide10 |
| M04 — Durcissement et gestion des correctifs | 260 | Slide10 |
| M05 — Sécurité API bancassurance / retests | 300 | Slide10 |
| M07 — Gestion de la posture cloud (CSPM) | 250 | Slide10 |
| M09 — Sauvegardes immuables / test restauration | 520 | Slide10 |
| M12 — Audit tiers, contrats et conformité CNDP | 180 | Slide10 |
| **Total recommandé** | **2 120** | Somme des 7 lots uniques |
| **Marge non affectée** | **80** | 2 200−2 120 |

Les prix sont CAPEX+OPEX année 1 agrégés dans le cas. La ventilation comptable, la TVA déjà incluse ou non et les engagements après année 1 ne sont pas fournis ; aucun partage ou supplément fiscal inventé. Le prix est compté au niveau du lot, jamais par scénario, jalon, test ou service. Pas de mensualisation fictive des décaissements.

## Besoins non chiffrés et conditions de financement

| ID | Besoin | Responsable | Suite / garde-fou |
|---|---|---|
| U01 | Capacité interne, pilotage, traitement des alertes locales, validation métier et juridique | DG/DSI/métiers/conformité | Confirmer charge et budget existant au jalon G00 ; pas assimilation à une ressource gratuite. |
| U02 | Audit cyber indépendant J12 si échéance dans la période | Conseil/audit interne | G02 : dates, cycle, accord éventuel et devis indépendant ; M12 audit tiers ne le couvre pas par défaut. |
| U03 | Régularisations, éventuels frais et remédiations au-delà de la revue M12 | Conformité/juridique/achats | Chiffrer selon voie CNDP/contrats et exigences applicables ; JC01–JC04 restent conditionnelles. |
| U04 | Renouvellements et croissance après année 1 : licences MFA/PAM/CSPM, stockage immuable, support | Finance/DSI/achats | Obtenir engagements récurrents et clauses de sortie ; aucun montant année 2 inventé. |
| U05 | Écarts de périmètre/devise/fiscalité/volumétrie des devis face au catalogue | Finance/achats | Vérifier que le devis couvre intégralement les périmètres et tests demandés au prix all-in ; ne pas ajouter une TVA spéculative ni cacher un supplément. |

**Aucun montant inconnu n’est traité comme zéro.** Le budget est complet pour les lots catalogue retenus, pas une certification du coût total de toutes les obligations. G00/G02 bloquent l’engagement si un besoin légal à échéance ou une capacité essentielle n’est pas financé. Un devis additionnel peut utiliser la marge après autorisation, sans lui attribuer d’avance80 ; au-delà, replanifier/arbitrer ou demander financement distinct, sans déroger au droit. Aucun prix catalogue ne devient rabais pour absorber un surcoût.

Contrôle indépendant prévu dans `validate_sprint5.py` : relire les coûts du tableau de la slide10 du PPTX, les rapprocher par libellé, puis recalculer le total/marge des identifiants uniques. Ce contrôle ne remplace pas un devis fournisseur réel.
