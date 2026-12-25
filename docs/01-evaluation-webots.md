# Expérience 01 — Cadence de la caméra Webots

Une caméra fixe observe une bille sur deux rampes. Le capteur est configuré pour 25 images/s en temps simulé. L’expérience mesure la cadence reçue en temps réel, sans inférence ML.

## Résultats

| Essai | Caméra | Temps simulé / réel | Images reçues | Images/s réelles | Intervalle p95 |
|---|---|---:|---:|---:|---:|
| 1 | Désactivée | 0,9942 | — | — | — |
| 1 | 640 × 480 | 0,9992 | 1499 | 24,98 | 45,18 ms |
| 2 | Désactivée | 0,9908 | — | — | — |
| 2 | 640 × 480 | 0,9501 | 1425 | 23,75 | 50,09 ms |
| 3 | Désactivée | 0,9998 | — | — | — |
| 3 | 640 × 480 | 0,9965 | 1494 | 24,90 | 45,24 ms |
| Complément | 320 × 240 | 0,9225 | 1384 | 23,06 | 61,10 ms |

Les trois essais avec caméra devaient chacun atteindre au moins 24 images/s, un rapport simulé/réel entre 0,95 et 1,05 et un intervalle p95 au plus égal à 60 ms. Le p95 indique la durée sous laquelle se situent 95 % des intervalles entre les images reçues.

**Le critère de cadence échoue au deuxième essai.** La scène reste exploitable pour le prototypage. Un seul passage à résolution réduite ne suffit pas à isoler l’effet de la résolution. Refaire la série sans charges graphiques concurrentes avant toute décision matérielle.

![Capture du capteur après la chauffe](camera.png)

## Conditions et limites

- Webots R2027a, Windows 10 Pro, Python 3.11.17, Ryzen 5 5600X, 32 Go de RAM, RTX 3060 Ti 8 Go, pilote 616.92.
- Rendu 3D actif, mode temps réel. Le témoin conserve le rendu de la scène avec le capteur désactivé.
- La sonde NVIDIA indique une charge globale médiane de 98 % sur la série. Elle inclut toutes les applications. Le premier échantillon au lancement est déjà à 96 %.
- Sur 83 relevés Windows du processus Webots pendant une partie des essais 2 et 3, la mémoire vidéo dédiée médiane est de 771 Mio. Ces relevés partiels ne donnent pas le pic de mémoire du système.
- Cette expérience ne mesure ni le débit maximal du GPU ni la latence de bout en bout. Elle ne prédit pas les performances d’une Jetson.

## Reproduction

Suivre les [commandes du projet](../README.md). Le mode full alterne trois fois le témoin et la caméra. Le mode low effectue un unique passage avec la caméra à 320 × 240.

1. Replacer la bille dans sa pose initiale et réinitialiser sa physique. Laisser passer 10 secondes de chauffe en temps réel.
2. Mesurer pendant 60 secondes réelles avec une horloge monotone. Le pas physique est de 10 ms. Lire une image BGRA tous les quatre pas avec la [caméra Webots](https://www.cyberbotics.com/doc/guide/sensors).
3. Diviser le nombre d’images reçues par la durée réelle écoulée. Pour le p95, trier les intervalles et prendre le rang supérieur ou égal à 95 % de leur nombre.
4. Vérifier les traces locales avec tests/check_run.py. Les fichiers CSV contiennent le temps simulé, le temps écoulé sur le PC et la position de la bille.
