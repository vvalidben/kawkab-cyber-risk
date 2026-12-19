# Points de lecture à conserver pour l’analyse

Il s’agit de précautions documentaires, pas de conclusions de risque ni de conclusions juridiques.

- **Périmètre métier :** le fonctionnement du progiciel et de l’émission de contrats est inclus ; les risques de sélection/tarification assurantielle et de placements sont exclus. Ne pas exclure le logiciel au motif que l’activité de souscription est mentionnée.
- **P01/P02 :** 88 % des postes et 65 % des serveurs couverts par EDR ; aucune preuve d’EDR pour les postes agents hors domaine. MFA sur VPN salariés uniquement ; portail par mot de passe, 140 comptes partagés.
- **P04/I04 :** une exposition GED corrigée ; consultation non établie. Revue trimestrielle prévue sans exécution prouvée. Ne pas comptabiliser deux incidents GED indépendants à partir de ces deux descriptions.
- **P07 :** 1 900 déclarations suspectes contre 1 350, et non autant de fraudes. Aucun montant de perte prouvé pour ces signalements.
- **P09 :** SOC 24/7 existant, cloud et portail hors intégration ; délai moyen de qualification de 4 h. Ce n’est pas un délai garanti ni un temps de restauration.
- **P10 :** absence de pièce retrouvée ne suffit pas à conclure à une infraction. Pays du centre d’appels inconnu. Le cloud européen ne rend pas automatiquement le RGPD applicable.
- **P11–P13 :** réplication 30 min, perte mesurée au test 1 h, bascule 12 h ; trois mesures différentes. GED testée par l’hébergeur avec rapport fourni ; son contenu détaillé et le contrat ne sont pas joints. Mobile hors test.
- **P14 :** interruption maximale déclarée de 8 h / 24 h / 48 h et pertes tolérées de 30 min / 1 h / 4 h selon le service. Les futurs objectifs de reprise devront être justifiés et distingués des capacités testées.
- **I01 :** attaque chez un agent, agence arrêtée 3 jours, portail non atteint ; ne pas déduire une fréquence d’attaque réussie du cœur compagnie.
- **I02 :** 14 détournements, perte nette totale 520 kMAD ; canaux 6 centre d’appels, 5 mobile, 3 indéterminés. Ne pas additionner des scénarios de canaux au total comme s’ils étaient indépendants.
- **I03 :** coût constaté 45 kMAD pour 3 h ; coût indicatif futur 30 kMAD/h. Conserver les deux bases et expliquer toute calibration ; ne pas remplacer 45 par 90.
- **I04 :** 8 200 documents, environ 2 500 assurés, 19 jours ; préciser le dénominateur « dossier » avant tout produit par 50–150 MAD.
- **I05 :** 4 signalements, 1 compte compromis confirmé et 300 contrats consultés ; enquête en cours. Ne pas convertir les signalements en quatre compromissions.
- **Finances :** coût net appli/portail excluant les déclarations différées ; arrêt central intégrant métiers et IT. Éviter les pertes d’indisponibilité superposées et vérifier le chevauchement avec la réponse à incident. Aucune sanction chiffrée fournie.
- **Coûts :** catalogue année 1 CAPEX + OPEX ; 12 mesures candidates, toutes non sélectionnées à ce stade. Une mesure partagée reçoit un budget unique, même si elle réduit plusieurs scénarios.
- **Droit :** au moins quatre obligations applicables à démontrer par texte officiel et article précis. La mention d’une orientation SBR Pilier 2 ne constitue pas en elle-même une obligation contraignante. Statut IIV non établi.
- **Qualité :** l’énoncé donne des extraits pédagogiques, pas les exports EDR/IAM, le rapport de pentest, les contrats ou les PV détaillés. Une référence Pxx constitue un fait fourni par le cas, pas une vérification indépendante.

## Schémas et objets

L’inventaire OOXML ne contient ni image embarquée, ni graphique, ni SmartArt. Les schémas sont construits avec des formes et lignes. Les schémas des diapositives 4 et 12 ont été inspectés visuellement sur les vues de lecture issues de leurs formes OOXML, puis leur sens a été documenté dans `architecture_dependances.md`. Il ne s’agit pas de rendus natifs PowerPoint. Le seul tableau natif se trouve à la diapositive 21 ; les six autres tableaux documentaires sont composés de formes textuelles et sont normalisés dans `data/source_tables.json`.

Les 11 parties de notes présentes dans le paquet ne contiennent pas de notes substantielles après exclusion des numéros, dates et miniatures. Aucune note substantielle n’est détectée sur les 21 diapositives.
