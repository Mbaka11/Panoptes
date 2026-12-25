"""Fixed camera demo. Set PANOPTES_RUN=full, low or smoke for automatic trials."""
import csv
import json
import math
import os
import sys
from pathlib import Path
from time import perf_counter

from controller import Supervisor

print("Python", sys.version, flush=True)
robot = Supervisor()
camera = robot.getDevice("camera")
ball = robot.getFromDef("BALL")
position = ball.getField("translation")
rotation = ball.getField("rotation")
xyz, axis = position.getSFVec3f(), rotation.getSFRotation()
step_ms = int(robot.getBasicTimeStep())
period = 40
assert period % step_ms == 0
out = Path(__file__).resolve().parents[3] / "temp"
out.mkdir(exist_ok=True)


def advance():
    if robot.step(step_ms) == -1:
        raise SystemExit


def trial(index, active, warmup, duration):
    position.setSFVec3f(xyz)
    rotation.setSFRotation(axis)
    ball.resetPhysics()
    if active:
        camera.enable(period)
    else:
        camera.disable()
    tick = 0
    begin = perf_counter()
    while perf_counter() - begin < warmup or tick % (period // step_ms):
        advance()
        tick += 1
    if active and index == 1:
        camera.saveImage(str(out / (prefix + "camera.png")), 100)
    start_sim = robot.getTime()
    start = now = perf_counter()
    samples = []
    while now - start < duration:
        advance()
        tick += 1
        if active and tick % (period // step_ms) == 0:
            data = camera.getImage()
            if not data or len(data) != camera.getWidth() * camera.getHeight() * 4:
                raise RuntimeError("Image BGRA manquante ou incomplète")
            samples.append((robot.getTime(), perf_counter() - start, *ball.getPosition()))
        now = perf_counter()
    elapsed = now - start
    result = dict(trial=index, camera=active, seconds=elapsed,
                  ratio=(robot.getTime() - start_sim) / elapsed)
    if active:
        intervals = sorted(1000 * (b[1] - a[1]) for a, b in zip(samples, samples[1:]))
        result.update(fps=len(samples) / elapsed,
                      p95_ms=intervals[math.ceil(.95 * len(intervals)) - 1],
                      frames=len(samples))
        with (out / f"{prefix}frames-{index}.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["sim_s", "wall_s", "x", "y", "z"])
            writer.writerows(samples)
    print(json.dumps(result), flush=True)
    return result


mode = os.getenv("PANOPTES_RUN")
if mode in ("full", "smoke", "low"):
    full = mode == "full"
    prefix = "" if full else mode + "-"
    warmup, duration = (1, 3) if mode == "smoke" else (10, 60)
    states = (True,) if mode == "low" else (False, True)
    results = []
    for i in range(1, 4 if full else 2):
        for enabled in states:
            results.append(trial(i, enabled, warmup, duration))
            (out / f"{mode}.json").write_text(json.dumps(results, indent=2))
    robot.simulationQuit(0)
else:
    camera.enable(period)
    while True:
        advance()
