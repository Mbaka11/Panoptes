# Résultats des expériences Colab

Version testée [0834f27](https://github.com/Mbaka11/Panoptes/commit/0834f27). Les quatre notebooks ont été exécutés sur CPU dans Google Colab. Les chiffres décrivent une exécution sur données synthétiques.

## Éclairage

Sur une texture immobile, la moyenne de la valeur absolue de la dérivée temporelle est de 0,02961. Après division de chaque image par sa moyenne, elle tombe à 8,7 × 10⁻¹⁷. Ici, la lumière varie par un facteur multiplicatif global. Une ombre locale viole cette hypothèse.

## Convolutions

Les deux CNN reconnaissent les 160 textures de test. Dans le bloc comparé, la convolution dense utilise 4 608 poids et 4 718 592 multiplications-accumulations par image. Le bloc séparable en utilise 656 et 671 744. Le rapport de 14,2 % porte sur ce bloc seul. Le jeu de textures est suffisamment simple pour que les deux modèles atteignent 100 % sur cette graine.

## Vidéo

Avec le masque aléatoire, 67 % des portions masquées restent visibles à la même position à un autre instant. Le masque en tubes ramène cette proportion à zéro par construction. Les erreurs quadratiques de recopie sont respectivement de 0,0377 et 0,0406. La démonstration compare deux mécanismes de masquage sur un clip synthétique. Pour les objectifs de préentraînement, voir [la note de recherche](03-vision.md).

## Compression

Chaque mesure de durée couvre un lot de 500 exemples sur CPU, avec un seul fil PyTorch. Le stockage inclut les poids et les biais selon le format théorique décrit dans le notebook.

| Variante | Exactitude | Octets théoriques | Durée médiane par lot |
|---|---:|---:|---:|
| Référence | 83,4 % | 10 252 | 113,8 µs |
| INT8 simulé | 83,6 % | 2 964 | 114,9 µs |
| Élagage de 70 % | 70,4 % | 3 752 | 113,5 µs |
| Petit réseau | 84,6 % | 1 292 | 42,1 µs |
| Petit réseau distillé | 83,4 % | 1 292 | 42,2 µs |

Le notebook déquantifie les poids avant le calcul et conserve des opérations denses après élagage. Ces deux variantes évaluent la dégradation du modèle et le stockage potentiel. Le petit réseau réduit effectivement la taille des matrices et divise ici la durée par environ 2,7. Une comparaison sur puce demanderait des mesures propres au matériel.

## Vérifications Webots

Les six vidéos du parc ont été décodées intégralement. Chaque flux H.264 contient 160 images de 640 × 360 à 20 images par seconde, soit 8 secondes. Le contrôle porte sur les fichiers. Pour vérifier la synchronisation à l’écran, figer la lecture, changer d’ambiance et comparer le même instant sur les deux vues.
