"""Validate a complete independent studio batch and generate a local review page."""
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
from statistics import median
import sys

from PIL import Image

CLASSES = ("cube", "sphere", "cylinder")
LIGHTS = ("neutral", "warm", "cool", "soft", "side")
COLORS = ("coral", "azure", "jade", "amber", "violet")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def evaluate(folder):
    truth, predictions = [json.loads((folder / (n + ".json")).read_bytes())
                          for n in ("truth", "predictions")]
    require(len(truth) == len(predictions) == 300, "Incomplete batch")
    matrix = {c: dict.fromkeys(CLASSES, 0) for c in CLASSES}
    groups = defaultdict(list)
    hashes, times, rows = set(), [], []
    for i, (case, output) in enumerate(zip(truth, predictions)):
        require(case["id"] == i == output["id"], "Out of order case")
        label, guess = case["label"], output["predicted"]
        require(label in CLASSES and guess in CLASSES, "Invalid class")
        require(case["color"] in COLORS and case["light"] in LIGHTS, "Invalid preset")
        with Image.open(folder / f"{i:03}.png") as img:
            require(img.size == (320, 240) and img.mode == "RGB", "Invalid frame")
            lo, hi = img.convert("L").getextrema()
            require(hi > lo, "Blank frame")
            digest = hashlib.sha256(img.tobytes()).hexdigest()
        require(digest == output["sha256"] and digest not in hashes, "Changed or duplicate input")
        hashes.add(digest)
        require(math.isfinite(output["ms"]) and output["ms"] >= 0, "Invalid timing")
        times.append(output["ms"])
        groups[case["group"]].append(case)
        matrix[label][guess] += 1
        rows.append(dict(id=i, label=label, predicted=guess, light=case["light"], color=case["color"]))
    require(set(groups) == set(range(100)), "Missing configuration")
    for triplet in groups.values():
        require(Counter(r["label"] for r in triplet) == Counter(CLASSES), "Invalid class balance")
        for field in ("x", "y", "yaw", "scale", "color", "light"):
            require(len({r[field] for r in triplet}) == 1, "Unmatched triplet")
    require(all(sum(r["light"] == light and r["color"] == color for r in rows) == 12
                for light in LIGHTS for color in COLORS), "Uneven coverage")
    correct = sum(matrix[c][c] for c in CLASSES)
    summary = dict(correct=correct, total=len(rows), confusion=matrix,
                   median_ms=round(median(times), 3), p95_ms=sorted(times)[284],
                   passed=correct >= 240 and min(matrix[c][c] for c in CLASSES) >= 70)
    return summary, rows


if __name__ == "__main__":
    folder = Path(sys.argv[1]).resolve()
    summary, rows = evaluate(folder)
    (folder / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf8")
    print(folder, summary)
    template = Path(__file__).resolve().parents[1] / "dashboard/studio-report.html"
    report = template.read_text(encoding="utf8").replace("__DATA__", json.dumps([summary, rows]))
    (folder / "review.html").write_text(report, encoding="utf8")
    print((folder / "review.html").as_uri())
    raise SystemExit(0 if summary["passed"] else 2)
