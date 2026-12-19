"""Version de projection des annexes denses ; les notes gardent le détail intégral."""


def refine(slides):
    slides[45]['cues'] = [
        'Une preuve peut éclairer plusieurs scénarios sans créer plusieurs pertes indépendantes. P09 décrit une limite de surveillance commune. Son rattachement à plusieurs risques ne justifie aucun total financier.',
        'P01 à P15 et I01 à I05 restent des identifiants de l’énoncé. Le tableau relie leurs usages aux fiches R01 à R12. Les notes de chaque fiche expliquent séparément la vraisemblance, les impacts et les frontières.',
        'Une relation dans cette matrice ne prouve ni l’exploitation réelle d’une faille ni l’efficacité d’un contrôle. Revenir à la preuve source et à sa portée avant de défendre une cotation.'
    ]
    replacements = {
        72: [
            ['RC06 Restaurer en zone isolée', 'Socle corrigé, données cohérentes, tests de sécurité. Le démarrage DB ne clôt pas le RTO.', 'DSI / éditeur\nVersions, tests et transactions rejouées ou rejetées'],
            ['RC07 Vérifier les canaux', 'Vérifier chaque dépendance du service minimum. Garder les autres canaux fermés.', 'DSI / métiers / contrats\nEssais GED, mobile et partenaires, SLA et contacts'],
            ['RC08 Rapprocher les données', 'Valider les données par fonction. Isoler les ordres suspects, expliciter la perte restante.', 'Sinistres / Finance / Distribution\nÉcarts, visas et absence de doublons'],
            ['RC09 Autoriser la reconnexion', 'Décision nominative et horodatée. Confiance ou copie saine non établie : STOP et escalade.', 'DG / crise, RSSI, DSI et métiers\nVisas, objections et délégations'],
            ['RC10 Rouvrir par service', 'Valider le minimum métier utilisable. Mesurer chaque RTO et RPO séparément.', 'DSI / métiers\nHorodatages, pilote, élargissement ou repli'],
            ['RC11 Stabiliser et réviser', 'Clore après preuves et correction des écarts. Recoter après vérification.', 'DG / RSSI / DSI / Risques\nBilan, actions, responsables et échéances'],
        ],
        73: [
            ['GR01 Environnement propre, capacité 6 h', 'DSI / Finance', 'Devis, capacité, isolement et images signées'],
            ['GR02 Identités et clés hors AD compromis', 'DSI / RSSI', 'Amorçage, rotation, garde des clés et séparation testés'],
            ['GR03 Copie immuable, point propre suffisant', 'DSI / hébergeur', 'Anti-suppression, rétention et restauration testées'],
            ['GR04 RPO déclaration 15 min, rejeu cohérent', 'Sinistres / DSI', 'Point indépendant, déduplication et perte mesurée'],
            ['GR05 Rapport GED et reprise métier', 'Sinistres / DSI / hébergeur', 'Rapport complet, temps, RPO et liens vérifiés'],
            ['GR06 Mobile et dépendances DNS/OTP', 'Distribution / DSI / tiers', 'Essais complets, comptes, certificats et régions'],
            ['GR07 Exercice complet M10', 'DG / Finance / RSSI', 'Financement explicite, puis exercice intégré'],
            ['GR08 Journaux fiables et confinement', 'RSSI / SOC', 'Collecte hors SI ou M01 financé. Moyenne 4 h ≠ maximum'],
            ['GR09 Contacts, mandats, mode alternatif', 'DG / métiers / conformité', 'Annuaire, canal indépendant, capacité et protection'],
            ['GR10 Paiements sans doublon ni RIB suspect', 'Sinistres / Finance / DSI', 'T-M03, relevés indépendants, toutes voies rapprochées'],
        ],
        77: [
            ['K01 Correctifs cœur échus\nR02, R04, R12', 'Nombre de correctifs critiques échus sans preuve de correction, dédupliqués.', 'DSI / vulnérabilités\nQuotidien et après changement', 'Alerte ≥1 / critique ≥5\nDG/RSSI : traiter ou restreindre, rescanner.'],
            ['K02 Comptes partagés\nR01, R02, R03, R05, R12', 'Comptes partagés utilisables, par système et compte. Dédupliquer.', 'DSI / IAM / Distribution\nPrivilèges : quotidien\nPortail : hebdomadaire', '≥1 / ≥10\nRestreindre, attribuer les accès, exiger MFA/PAM.'],
            ['K03 Fraudes payées\nR05, R10', 'Cas avérés payés sur 30 jours, par type RIB/images. Un hybride compte une fois.', 'Sinistres / Finance / Antifraude\nQuotidien, revue hebdomadaire', '≥1 / ≥2\nDG/RSSI : analyser la campagne, suspendre si nécessaire.'],
            ['K04 Espaces GED publics\nR07', 'Espaces publics sans autorisation légitime, accès réel vérifié.', 'DSI / cloud / RSSI / Sinistres\nQuotidien et après changement', '≥1 / ≥2\nContenir, qualifier les données et les notifications.'],
            ['K05 Âge du point propre\nR02, R04, R11, R12', 'Minutes depuis la dernière transaction propre, cohérente et récupérable.', 'DSI / sauvegardes / métiers\nChaque cycle, quotidien, continu en crise', 'SV01 >15 / >30 min\nSV02 >30 / >60\nSV03 >120 / >240\nProtéger les copies, escalader.'],
        ],
        78: [
            ['K06 Reprise sûre / tolérance\nR02, R04, R11, R12', 'RTO cyber métier / maximum P14, par fonction. Retenir le ratio le plus haut.', 'DSI / PRA / métiers\nChaque test ou changement, revue mensuelle', '>0,75 / >1\nDG/Conseil : capacité non conforme, chiffrer et retester.'],
            ['K07 Traces critiques absentes\nR01–R04, R06–R07, R09, R11–R12', '100 × sources critiques sans traces fiables / toutes sources attendues.', 'RSSI / SOC / DSI\nQuotidien et à chaque incident', '>0 % / ≥10 %\nCompenser ou restreindre, qualifier le budget M01.'],
            ['K08 Défaut API non clos\nR06', 'Maximum de jours depuis constat, tant que le retest ne prouve pas la clôture.', 'DSI / API / Distribution\nHebdomadaire et à chaque version ou retest', '>7 / >30 jours\nRestreindre le chemin, corriger et retester.'],
            ['K09 Indisponibilité en cours\nR02, R04, R09, R11', 'Minutes depuis la perte de fonction jusqu’au minimum métier validé.', 'DSI / exploitation / métiers\nContinu en incident, synthèse quotidienne', 'Alerte / critique en min :\nCanaux 30/120, SV01 180/360\nSV02 540/1080, SV03 1080/2160\nDG : crise/PRA, portes sûres.'],
            ['K10 Flux externes sans preuve\nR03, R07, R08, R11', 'Flux actifs à haut risque sans pièces légales, garanties ou clauses requises.', 'Conformité / juridique / métiers\nMensuel, avant changement ou incident', '≥1 / ≥3\nRégulariser ou restreindre selon avis juridique.'],
        ],
    }
    for number, rows in replacements.items():
        table = next(e for e in slides[number-1]['elements'] if e['kind'] == 'table')
        table['rows'] = rows
        table['size'] = 13.5
        table['h'] = 326
    # La couverture porte la date de finalisation, distincte de l'arrêté du cas.
    for e in slides[0]['elements']:
        if e.get('role') == 'Date':
            e['text'] = '19 décembre 2026'
        elif e.get('text', '').startswith('Horizon actuel'):
            e['text'] = 'Horizon actuel : du 01/12/2026 au 30/11/2027'
