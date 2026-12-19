# Objectifs de reprise et rapprochement des preuves — Sprint 6

**Faits :** réplication cœur toutes les 30 min (P11) ; bascule du progiciel testée en 12 h, perte mesurée 1 h en mars 2026 (P13). Ce test ne démontre pas une restauration métier propre après compromission. Aucune tolérance GED/mobile propre n’est fournie.

| Fonction/P14 | Maximum interruption | Perte tolérée | RTO proposé | RPO proposé | Réserve interruption / données | Comparaison numérique au test cœur |
|---|---:|---:|---:|---:|---|---|
| Déclaration uniquement, pas instruction complète | 8 h | 30 min | 6 h | 15 min | 2 h / 15 min | 12 h dépasse le maximum ; perte 60 min dépasse la tolérance |
| Paiement, pas délai propre du changement RIB | 24 h | 60 min | 18 h | 30 min | 6 h / 30 min | 12 h ne dépasse pas le maximum ; perte 60 min atteint la tolérance |
| Émission des contrats, pas toute la gestion des contrats | 48 h | 240 min | 36 h | 120 min | 12 h / 120 min | 12 h ne dépasse pas le maximum ; perte 60 min reste sous la tolérance |

La déclaration manque le maximum de 4 h et dépasse la perte tolérée de 30 min. Le paiement a une perte au seuil exact, sans marge ; émission dispose arithmétiquement de 3 h de marge de données. Ces comparaisons restent conditionnelles au même périmètre : ni les 12 h ni la perte 1 h ne valent mesures de RTO/RPO cyber de chaque service.

Les RTO 6/18/36 h sont des objectifs proposés avec réserve 25 % avant les limites 8/24/48 h ; RPO 15/30/120 min réservent la moitié de la perte tolérée. Ce choix d’analyste doit être approuvé par les métiers, financé et éprouvé ; aucune amélioration technique n’est présumée. Le test 12 h est déjà trop lent pour la déclaration, même avant la reconstruction de confiance.

Réplication 30 min≠sauvegarde immuable≠point sain garanti. Le décalage avec 1 h perdue peut résulter du périmètre, du retard, de la cohérence ou du point retenu : aucune cause n’est inventée sans PV détaillé. L’incident peut nécessiter un point propre plus ancien encore.

Le RPO 15 min de déclaration nécessite un point cohérent/rejeu fiable plus fin que la cadence déclarée 30 min : capacité non démontrée ni achat supposé. Si le cœur partage des données, retenir un point cohérent commun ; ne pas restaurer des tables liées à trois dates indépendantes.

## Services et dépendances

- SV01 : métier Direction sinistres ; données B01, B02, B03, B06 ; supports T01, T02, T03, T06, T07, T08, T09, T10, T11, T12, T15, T17, T18, T20, T21 ; tiers PR01, PR02, PR03, PR04, PR05, PR07, PR08, PR09.
- SV02 : métier Direction sinistres ; données B01, B03, B04 ; supports T01, T02, T03, T07, T08, T09, T10, T11, T12, T13, T15, T17, T18, T19, T20, T21 ; tiers PR01, PR02, PR03, PR04, PR05, PR09, PR10, PR11.
- SV03 : métier Direction distribution ; données B01, B02, B06 ; supports T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T14, T15, T16, T18, T21 ; tiers PR01, PR02, PR03, PR05, PR06, PR07, PR09.

Les liens de l’inventaire restent fonctionnels/à confirmer. GED requise par une fonction, identité, DNS, clés, banques exécutantes et canaux peuvent bloquer le service minimum. Les 3 banques de bancassurance PR06 ne sont pas présumées être les banques de virement PR11. SV04/SV05/SV06 et instruction/RIB/gestion hors sous-fonctions P14 doivent obtenir leurs propres objectifs.
