# Panoptes

Projet de laboratoire virtuel pour étudier la vision embarquée et comparer une simulation aux mesures d'une caméra physique.

**État initial** — Le concept et le plan sont documentés. La première démonstration reste à construire.

## Première expérience

[Évaluer Webots sur la RTX 3070](docs/01-evaluation-webots.md) avec une caméra fixe et un objet en mouvement. On veut savoir si la scène reste fluide pendant l'acquisition vidéo avant de choisir définitivement le simulateur.

## Étapes prévues

1. Valider la simulation sur le PC existant, sans achat.
2. Comparer un modèle de reconnaissance sur des images virtuelles et réelles du même jouet.
3. Si les résultats le justifient, tester le logiciel sur une Jetson Orin Nano Super reliée à la simulation.
4. Comparer les images simulées aux observations d'une caméra réelle et consigner les écarts.

Le budget envisagé est de 1 000 dollars, devise à confirmer. La première expérience ne nécessite ni cloud ni imprimante 3D.

## Dossiers

- **docs/** contient les protocoles et décisions.
- **simulation/** accueillera les scènes et les programmes Webots.
- **tests/** accueillera les tests reproductibles.
- **temp/** est réservé aux captures et fichiers locaux ignorés par Git.
