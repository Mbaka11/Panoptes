# Panoptes

Laboratoire de vision embarquée. Une caméra fixe observe une bille qui roule sur deux rampes dans Webots. La première expérience mesure la cadence d’acquisition et vérifie que le simulateur suit le temps réel.

![Image de la caméra Webots, 640 × 480](docs/camera.png)

[Scène et géométrie](simulation/README.md) · [Protocole et résultats](docs/01-evaluation-webots.md) · [Diagnostic matériel dans Colab](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/diagnostic.ipynb)

## Démarrage sur Windows

Depuis la racine du dépôt, avec [uv](https://docs.astral.sh/uv/) et WinGet disponibles dans PowerShell, installer uniquement les composants manquants.

~~~powershell
winget install --id Cyberbotics.Webots --exact
uv venv --python 3.11 .venv
.\.venv\Scripts\python.exe run.py demo
~~~

Le lanceur recherche Webots dans les installations utilisateur et système. Pour une installation personnalisée, définir WEBOTS_HOME sur le dossier Webots. Webots fournit lui-même le module Python controller. La scène ne télécharge aucun modèle 3D.

## Mesures locales

Fermer la démonstration avant de lancer les essais. Conserver la fenêtre dans le même état pendant chaque série. Les essais automatiques ferment leur propre instance de Webots.

~~~powershell
.\.venv\Scripts\python.exe run.py smoke
.\.venv\Scripts\python.exe run.py full
.\.venv\Scripts\python.exe tests/check_run.py
.\.venv\Scripts\python.exe run.py low
~~~

Le mode smoke vérifie le démarrage. Le mode full alterne trois fois caméra désactivée et caméra active. Les tests contrôlent le PNG, les horodatages, le mouvement et le calcul des statistiques. Les critères de performance sont évalués séparément dans le rapport.

Le mode low sert de comparaison en 320 × 240. Les sorties restent sous temp/ et sont remplacées à chaque nouvelle série du même type. Pour enregistrer aussi la charge globale du GPU NVIDIA, ajouter l’option --gpu au lancement de full. Les autres applications contribuent à ces mesures.

## Suite de l’expérience

Comparer des images du même objet en simulation et sur une caméra réelle. Le [notebook de diagnostic](notebooks/diagnostic.ipynb) vérifie le GPU attribué par Colab et la disponibilité de CUDA dans PyTorch. Il est indépendant de Webots. Une mesure sur matériel embarqué reste nécessaire pour évaluer une Jetson.
