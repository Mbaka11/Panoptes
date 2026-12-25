"""Verify and package the synthetic studio frames for Colab."""
from collections import Counter
import csv
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from PIL import Image

root = Path(__file__).resolve().parents[1]
folder = root / "temp/dataset"
rows = list(csv.DictReader((folder / "manifest.csv").open(encoding="utf-8-sig")))
assert Counter((r["split"], r["label"]) for r in rows) == Counter({
    (s, c): n for s, n in {"train": 105, "val": 20, "test": 25}.items()
    for c in ("cube", "sphere", "cylinder")})
seen, poses = set(), {}
for r in rows:
    path = folder / r["path"]
    assert path.parent == folder / r["split"] / r["label"]
    assert path.suffix.lower() == ".jpg"
    assert poses.setdefault(r["pose_id"], r["split"]) == r["split"]
    with Image.open(path) as image:
        image.load()
        assert image.size == (320, 240) and image.mode == "RGB"
        digest = hashlib.sha256(image.tobytes()).digest()
        assert digest not in seen, path
        seen.add(digest)
assert len({r["light"] for r in rows}) == 5
assert len({r["color"] for r in rows}) == 5
target = root / "temp/studio.zip"
with ZipFile(target, "w") as z:
    for name in ["manifest.csv"] + sorted(r["path"] for r in rows):
        z.writestr(ZipInfo(name), (folder / name).read_bytes())
print(len(rows), "images,", len(poses), "poses,", hashlib.sha256(target.read_bytes()).hexdigest())
