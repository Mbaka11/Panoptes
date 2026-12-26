"""Produce a new fixed-camera batch, recording predictions separately from truth."""
import hashlib
import json
import math
import os
import random
import time
from pathlib import Path

from PIL import Image

from shape_model import ShapeModel

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(os.environ.get("PANOPTES_BATCH", ROOT / "temp/inspection"))
SEED = 47132
SHA = "2e451c5a94b88239cc81e26e053555f16625fc07e6329646680859589c6af5d7"


def trials(lights, colors, classes):
    rng = random.Random(SEED)
    for group in range(100):
        order = list(classes)
        rng.shuffle(order)
        config = dict(group=group, light=list(lights)[group % 5],
                      color=list(colors)[(group // 5) % 5],
                      x=rng.uniform(-0.18, 0.18), y=rng.uniform(-0.12, 0.12),
                      yaw=rng.uniform(0, math.pi / 2), scale=rng.uniform(0.75, 1.15))
        for label in order:
            yield dict(config, label=label)


def inspect_studio(robot, camera, step, lights, colors, classes):
    archive = ROOT / "data/studio.zip"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected studio archive")
    OUT.mkdir(exist_ok=True, parents=True)
    model = ShapeModel(archive)
    shapes = {name: robot.getFromDef(name.upper()) for name in classes}
    coat = robot.getFromDef("COAT").getField("baseColor")
    key = robot.getFromDef("KEY")
    for shape in shapes.values():
        shape.getField("translation").setSFVec3f([0, 0, -5])
    predictions, truth = [], []
    for i, case in enumerate(trials(lights, colors, classes)):
        intensity, rgb, direction, ambient = lights[case["light"]]
        key.getField("intensity").setSFFloat(intensity)
        key.getField("color").setSFColor(rgb)
        key.getField("direction").setSFVec3f(direction)
        key.getField("ambientIntensity").setSFFloat(ambient)
        coat.setSFColor(colors[case["color"]])
        obj = shapes[case["label"]]
        scale = case["scale"]
        obj.getField("scale").setSFVec3f([scale] * 3)
        obj.getField("rotation").setSFRotation([0, 0, 1, case["yaw"]])
        pos = obj.getField("translation")
        pos.setSFVec3f([case["x"], case["y"], 0.30 * scale])
        if robot.step(2 * step) == -1:
            raise RuntimeError("Webots stopped before batch completion")
        image = Image.frombytes("RGB", (320, 240), camera.getImage(), "raw", "BGRX")
        start = time.perf_counter()
        predicted = model.predict(image)
        ms = (time.perf_counter() - start) * 1000
        image.save(OUT / f"{i:03}.png")
        predictions.append(dict(id=i, predicted=predicted, ms=round(ms, 4),
                                sha256=hashlib.sha256(image.tobytes()).hexdigest()))
        truth.append(dict(case, id=i, seed=SEED))
        pos.setSFVec3f([0, 0, -5])
        if (i + 1) % 75 == 0:
            print("Inspection", i + 1, "/ 300", flush=True)
    for name, rows in (("predictions", predictions), ("truth", truth)):
        (OUT / f"{name}.json").write_text(json.dumps(rows, indent=2), encoding="utf8")
