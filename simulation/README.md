# Scène de référence

Ouvrir [panoptes.wbt](worlds/panoptes.wbt) dans Webots R2027a. La scène utilise uniquement les primitives intégrées à Webots. Le contrôleur Python associé est `benchmark`.

Dans le repère ENU, les positions sont en mètres et les angles en radians.

| Élément | Coordonnées initiales (x, y, z) | Vérification |
|---|---|---|
| Robot fixe `CAMBOT` | (0, −4, 2,25) | Le capteur `camera` regarde vers +y avec une inclinaison de 0,38 vers le bas. |
| Sphère orange `BALL` | (−1,68, 0, 0,717) | Le rayon vaut 0,145 m et la masse 250 g. |
| Jonction des deux pentes | (0, 0, ≈ 0,40) | La hauteur augmente vers les bords, avec une pente de 0,1 rad de chaque côté. |

Au lancement, la balle apparaît à gauche dans le champ de la caméra. La gravité la fait traverser la jonction puis remonter sur le versant opposé. Son oscillation peut s’amortir au fil de la simulation. Les graduations visuelles, espacées de 25 cm sur chaque planche, ne modifient pas les collisions. Pour comparer deux essais, réinitialiser la simulation afin de retrouver la position et la vitesse initiales.

Le champ de vision horizontal de la caméra est de 1,14 rad en 640 × 480. Le point de vue initial de la fenêtre 3D reprend sa pose, mais le cadrage de cette fenêtre dépend de ses dimensions. Le pas physique est de 10 ms.
