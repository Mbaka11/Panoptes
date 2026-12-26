# Quelle question poser à une vidéo ?

Dans le parc, arrête la caméra sur une image où le bus est visible. Peux-tu prouver avec cette seule image qu’il roule ? Regarde ensuite quelques images consécutives, puis la seconde vue au même instant. Cette expérience sépare plusieurs tâches.

## Quatre questions

| Question | Ce qu’on évalue | Exemple de limite |
|---|---|---|
| Que montre cette image ? | La reconnaissance d’une catégorie [1] | Un bus arrêté et un bus en mouvement peuvent avoir la même apparence. |
| Qu’est-ce qui change dans l’image ? | Le mouvement apparent [2] | Une ombre qui se déplace change aussi les pixels. |
| Quel événement vient de se produire ? | La compréhension d’une séquence [3] | Un véhicule caché par un arbre n’a pas forcément quitté la scène. |
| Quelle action choisir pour obtenir une récompense ? | L’apprentissage par renforcement, ou RL [4] | Il faut définir des actions, leurs conséquences et une récompense. |

Dans la v0.3, les caméras sont fixes. Les véhicules suivent un scénario écrit à l’avance. Le spectateur peut modifier la lumière et relire les séquences. Aucun agent n’a de décision à prendre. Le RL n’apporte donc rien à la première expérience d’observation. Un modèle peut d’ailleurs être utilisé en RL comme en apprentissage supervisé.

## Deux directions de recherche sur la vidéo

[VideoMAE (2022)](https://arxiv.org/abs/2203.12602) apprend à reconstruire des portions cachées de vidéos. [V-JEPA 2 (2025)](https://arxiv.org/abs/2506.09985) étudie la prédiction de représentations internes à partir du contexte vidéo. Ces deux exemples d’apprentissage auto-supervisé utilisent des informations tirées de la vidéo elle-même. Ils illustrent des voies de recherche, sans établir de classement universel.

Un score publié dépend de la tâche, du jeu de données et du protocole. Les trois ambiances du parc répètent la même animation. Une séparation aléatoire de leurs images entre entraînement et test donnerait des exemples presque identiques. Gardons ces clips pour observer des phénomènes, sans en déduire une précision sur des vidéos réelles.

## Première séance de lecture

1. Mets la vidéo en pause et décris uniquement ce que tu vois.
2. Avance de cinq images. Note ce que la séquence te permet maintenant d’affirmer.
3. Compare les vues avant, pendant et après une occultation.
4. Change d’ambiance sur une image figée. Quels changements visuels sont indépendants du mouvement ?

## Références fondatrices

1. Krizhevsky, Sutskever et Hinton (2012), [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html).
2. Horn et Schunck (1981), [Determining Optical Flow](https://doi.org/10.1016/0004-3702(81)90024-2).
3. Simonyan et Zisserman (2014), [Two-Stream Convolutional Networks for Action Recognition in Videos](https://arxiv.org/abs/1406.2199).
4. Mnih et al. (2015), [Human-level control through deep reinforcement learning](https://doi.org/10.1038/nature14236).
