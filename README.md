# Panoptes

## V0.3 · Le parc

Le [lecteur hors ligne](dashboard/park/index.html) ouvre les six vidéos du dossier media. Les deux vues montrent la même traversée sous trois éclairages. Consulte la [note sur la compréhension vidéo](docs/03-vision.md) pour les questions d’observation.

Depuis la racine du projet, installer les dépendances puis démarrer le direct Webots.

~~~powershell
uv pip install --python .venv/Scripts/python.exe -r requirements-park.txt
.\.venv\Scripts\python.exe run.py park
~~~

Ouvrir [le direct local](http://127.0.0.1:8765/). Le bouton Monochrome agit sur la caméra principale. Figer la vue suspend l’affichage pendant que la simulation continue. Le diagnostic mesure le gris moyen avant compression. Voir le [cahier des charges et les plans](docs/banc-observation/Panoptes.pdf). Dans un second terminal, lancer les contrôles puis arrêter la scène.

~~~powershell
.\.venv\Scripts\python.exe tests/check_park.py
New-Item -ItemType File -Path temp/park/stop -Force
~~~

La commande de régénération des six MP4 est `.\.venv\Scripts\python.exe run.py record`. Les véhicules suivent des trajectoires prédéfinies. La cadence affichée en direct mesure la production des images par le contrôleur. Le navigateur peut en afficher moins.

## Expériences Colab

Chaque notebook fonctionne indépendamment sur CPU avec des données synthétiques. [Résultats mesurés sur Colab](docs/04-resultats-colab.md).

1. [Éclairage et mouvement apparent](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/01_lumiere.ipynb)
2. [Convolutions denses et séparables](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/02_convolutions.ipynb)
3. [Masquage vidéo et auto-supervision](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/03_video.ipynb)
4. [Compression et mesures CPU](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/04_compression.ipynb)

## Délégation

Depuis PowerShell 7.2 ou supérieur avec Claude Code connecté, lancer par exemple `./tools/opus.ps1 -Tasks park,science -Parallelism 2`. Chaque mission utilise le quota Claude et écrit son brouillon dans temp/opus. Le lanceur vérifie le modèle rapporté. Le responsable de l’intégration relit les réponses avant de les ajouter au projet.

## V0.1 · Première expérience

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
