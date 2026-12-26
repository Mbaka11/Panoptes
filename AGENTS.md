# Panoptes

- Centraliser les décisions, les vérifications et la synthèse dans le fil principal.
- Pour les travaux parallèles explicitement demandés, déléguer les brouillons à Claude Code Opus 5.6 via tools/opus.ps1. Préférer Luna pour les contrôles simples. Les appels Claude utilisent le quota du compte connecté.
- Chaque mission reçoit son propre dossier dans temp/opus. Relire les propositions avant de les intégrer. Garder les journaux et les informations du compte hors de Git.
- Utiliser Google Colab pour exécuter les notebooks. Les vérifications locales peuvent analyser leur structure et compiler la syntaxe sans exécuter leurs cellules.
- Utiliser la connexion Chrome par extension pour les essais web. Respecter le travail en cours sur le bureau Windows.
- Documenter les mesures observées, les hypothèses et les limites de chaque expérience. Éviter les estimations de durée.

## Référence de conception matérielle

- S’inspirer de https://github.com/ethangao907/TurretedDifferentialSwerve pour organiser les livrables du banc d’observation fixe. Concevoir nos propres pièces.
- Conserver les sources paramétriques FreeCAD ou CadQuery, les exports STEP et STL en millimètres, les plans cotés PDF, la nomenclature et les photos de validation. Utiliser Blender pour les rendus et OrcaSlicer pour vérifier les impressions.
- Pour une éventuelle carte personnalisée, séparer les sources KiCad, les fichiers de fabrication et les données d’assemblage. Identifier la révision de chaque pièce et son état de validation.
- Produire les notices en LaTeX avec un PDF illustré, des vues éclatées et des étapes de montage. Conserver les sorties pédagogiques des notebooks Colab après contrôle.
