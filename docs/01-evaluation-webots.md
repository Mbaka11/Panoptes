# Expérience 01 — Évaluer Webots

**Question** — Le PC équipé d'une RTX 3070 peut-il simuler une scène simple en temps réel tout en fournissant un flux vidéo régulier ?

Webots est le premier candidat pour ses [caméras virtuelles configurables](https://www.cyberbotics.com/doc/guide/sensors). Ce test mesure le comportement du simulateur sur le PC. Les performances de la Jetson devront être mesurées sur carte.

## Protocole proposé

1. Relever la version de Webots, le système, le processeur, la RAM, le GPU et son pilote.
2. Créer dans simulation/ une scène éclairée avec une caméra fixe et une balle colorée roulant sur une pente. Fixer le pas physique à 10 ms.
3. Choisir le mode temps réel. Après 10 secondes de chauffe, mesurer pendant 60 secondes murales avec la caméra désactivée, puis activée en 640 × 480 avec une image demandée toutes les 40 ms.
4. Répéter trois fois chaque configuration depuis le même état. Utiliser une horloge monotone du PC pour dater chaque nouvelle acquisition. Ne pas compter plusieurs lectures de la même acquisition.
5. Garder les données brutes dans temp/ et publier une synthèse dans docs/ avec une capture de la scène.

| Essai | Caméra | Secondes simulées / secondes réelles | Images reçues / seconde réelle | 95e percentile des intervalles entre images |
|---|---|---|---|---|
| À réaliser | Active | — | — | — |

## Décision

Seuils de départ proposés pour les trois essais avec caméra active, sans modèle ML.

- Rapport temps simulé / temps réel entre 0,95 et 1,05.
- Au moins 24 images reçues par seconde réelle en moyenne.
- 95e percentile des intervalles inférieur ou égal à 60 ms.

Si les seuils sont atteints, conserver Webots pour la prochaine expérience. Sinon, comparer avec le témoin sans caméra et refaire le test à résolution réduite pour isoler le coût de l'acquisition. Ces intervalles mesurent la régularité du flux, pas la latence de bout en bout.
