# Présentation illustrée

La version illustrée est disponible dans [le PowerPoint éditable](deliverables/Kawkab_Assurances_Illustre.pptx).

Elle comprend les logos EMSI et Honoris, quatre illustrations, huit graphiques natifs, 22 diapositives principales et 62 annexes masquées. Le plan de parole de quatre personnes totalise 20 minutes. Les notes et les réserves du dossier restent accessibles.

Le [README du dossier audité](README.md) décrit les calculs, sources, limites et vérifications du Sprint 8. Son archive conserve sa version de référence. La présentation illustrée a été créée ensuite et se trouve à côté de cette archive.

## Sources de la mise en page

- `slides/edition/design.py` produit le candidat dans `slides/build/edition/` à partir du PowerPoint audité.
- `slides/edition/illustrations.png` contient les quatre illustrations créées pour ce cas pédagogique.
- Les deux fichiers de logo dans `slides/edition/` sont les fichiers fournis par l’utilisateur.
- `slides/edition/verify.py` vérifie les séries contre les classeurs incorporés, les textes des annexes et les temps de parole. Il exige les relevés Office produits localement avant publication du fichier final.

Pour reconstruire le candidat, exécuter `python -X utf8 slides/edition/design.py` depuis la racine. L’inspection et le test d’édition demandent Windows, PowerPoint et Excel, selon la procédure du README. Les fichiers temporaires `slides/build/` et l’environnement local `.tools/` sont exclus de Git. Le fichier final éditable est déjà livré dans `deliverables/`.
