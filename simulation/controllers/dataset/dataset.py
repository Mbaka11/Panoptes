"""Render a balanced, reproducible three-class studio dataset with Webots."""
import csv
import math
import os
from pathlib import Path
import random
import traceback

CLASSES = ("cube", "sphere", "cylinder")
COLORS = {
    "coral": [0.94, 0.19, 0.10],
    "azure": [0.07, 0.47, 0.92],
    "jade": [0.04, 0.70, 0.43],
    "amber": [0.99, 0.60, 0.05],
    "violet": [0.56, 0.21, 0.92],
}
# Intensity, RGB tint, incoming direction, ambient intensity.
LIGHTS = {
    "neutral": (2.6, [1, 1, 1], [0.65, 0.42, -1], 0.36),
    "warm": (2.9, [1, 0.71, 0.44], [0.74, 0.75, -0.8], 0.28),
    "cool": (2.7, [0.52, 0.75, 1], [-0.65, 0.35, -1], 0.34),
    "soft": (1.4, [1, 0.95, 0.90], [0.15, 0.55, -1], 0.54),
    "side": (3.3, [1, 0.91, 0.85], [-1, 0.30, -0.38], 0.16),
}
OUT = Path(__file__).resolve().parents[3] / "temp" / "dataset"


def poses():
    """Each block of five poses covers all colors and all light presets."""
    rng = random.Random(203)
    lights, colors = list(LIGHTS), list(COLORS)
    index = 0
    for split, blocks in (("train", 21), ("val", 4), ("test", 5)):
        for block in range(blocks):
            for i, light in enumerate(lights):
                color = colors[(i + block) % len(colors)]
                x = round(rng.uniform(-0.18, 0.18), 6)
                y = round(rng.uniform(-0.12, 0.12), 6)
                yaw = round(rng.uniform(0, math.pi / 2), 6)
                scale = round(rng.uniform(0.75, 1.15), 6)
                yield split, index, light, color, x, y, yaw, scale
                index += 1


def generate(robot, camera, step):
    shapes = {name: robot.getFromDef(name.upper()) for name in CLASSES}
    coat = robot.getFromDef("COAT").getField("baseColor")
    key = robot.getFromDef("KEY")
    for shape in shapes.values():
        shape.getField("translation").setSFVec3f([0, 0, -5])
    for split in ("train", "val", "test"):
        for name in CLASSES:
            (OUT / split / name).mkdir(parents=True, exist_ok=True)

    manifest = OUT / "manifest.csv"
    manifest.unlink(missing_ok=True)
    draft = OUT / "manifest.csv.part"
    with draft.open("w", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["path", "label", "split", "pose_id", "light", "color",
                         "x", "y", "yaw", "scale"])
        for pose in poses():
            split, idx, light, color, x, y, yaw, scale = pose
            intensity, rgb, direction, ambient = LIGHTS[light]
            key.getField("intensity").setSFFloat(intensity)
            key.getField("color").setSFColor(rgb)
            key.getField("direction").setSFVec3f(direction)
            key.getField("ambientIntensity").setSFFloat(ambient)
            coat.setSFColor(COLORS[color])
            for label, shape in shapes.items():
                shape.getField("scale").setSFVec3f([scale] * 3)
                shape.getField("rotation").setSFRotation([0, 0, 1, yaw])
                pos = shape.getField("translation")
                pos.setSFVec3f([x, y, 0.30 * scale])
                # Allow an extra sensor period after the supervisor field updates.
                if robot.step(2 * step) == -1:
                    raise SystemExit
                relative = f"{split}/{label}/{idx:03}.jpg"
                if camera.saveImage(str(OUT / relative), 95) != 0:
                    raise OSError(relative)
                writer.writerow([relative, label, *pose])
                pos.setSFVec3f([0, 0, -5])
            if (idx + 1) % 25 == 0:
                print(f"Studio: {3 * (idx + 1)} / 450", flush=True)
    draft.replace(manifest)


if __name__ == "__main__":
    from controller import Supervisor

    supervisor = Supervisor()
    camera = supervisor.getDevice("camera")
    step_ms = int(supervisor.getBasicTimeStep())
    camera.enable(step_ms)
    if os.environ.get("PANOPTES_RUN") in ("dataset", "inspect"):
        try:
            if os.environ["PANOPTES_RUN"] == "inspect":
                from inspection import inspect_studio
                inspect_studio(supervisor, camera, step_ms, LIGHTS, COLORS, CLASSES)
            else:
                generate(supervisor, camera, step_ms)
        except Exception:
            traceback.print_exc()
            supervisor.simulationQuit(1)
        else:
            supervisor.simulationQuit(0)
    else:
        while supervisor.step(step_ms) != -1:
            pass
