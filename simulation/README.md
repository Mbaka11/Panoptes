# Reference scene

Open [panoptes.wbt](worlds/panoptes.wbt) in Webots R2027a. The scene uses only Webots built-in primitives. The associated Python controller is `benchmark`.

In the ENU frame, positions are in meters and angles in radians.

| Element | Initial coordinates (x, y, z) | Verification |
|---|---|---|
| Fixed robot `CAMBOT` | (0, −4, 2.25) | The `camera` sensor faces +y with a downward tilt of 0.38. |
| Orange sphere `BALL` | (−1.68, 0, 0.717) | The radius is 0.145 m and the mass 250 g. |
| Junction of the two slopes | (0, 0, ≈ 0.40) | The height increases toward the edges, with a slope of 0.1 rad on each side. |

At launch, the ball appears on the left of the camera's field of view. Gravity makes it cross the junction, then climb the opposite slope. Its oscillation may dampen over the course of the simulation. The visual graduations, spaced 25 cm apart on each board, do not affect collisions. To compare two trials, reset the simulation to restore the initial position and velocity.

The camera's horizontal field of view is 1.14 rad at 640 × 480. The initial viewpoint of the 3D window matches its pose, but the framing of that window depends on its dimensions. The physics step is 10 ms.
