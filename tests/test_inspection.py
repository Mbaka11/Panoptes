"""Offline validation of the published inspection evidence and model interface."""
from collections import Counter
import csv
import hashlib
import io
from pathlib import Path
import unittest
from zipfile import ZipFile

from PIL import Image
from simulation.controllers.dataset.shape_model import ShapeModel
from tools.studio_report import CLASSES

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/specification"


class InspectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (DOC / "evidence/qualification.csv").open() as stream:
            cls.rows = list(csv.DictReader(stream))

    def test_repeat(self):
        self.assertEqual(len(self.rows), 300)
        self.assertEqual(len({r["sha256"] for r in self.rows}), 300)
        for r in self.rows:
            self.assertEqual(r["sha256"], r["repeat_hash"])
            self.assertEqual(r["predicted"], r["repeat_prediction"])
        self.assertEqual(Counter(r["label"] for r in self.rows if r["label"] == r["predicted"]),
                         {"cube": 95, "sphere": 100, "cylinder": 99})

    def test_configuration_split(self):
        keys = ("x", "y", "yaw", "scale")
        def pose(row):
            return tuple(round(float(row[k]), 5) for k in keys)
        with ZipFile(ROOT / "data/studio.zip") as archive:
            old = list(csv.DictReader(io.StringIO(archive.read("manifest.csv").decode())))
        poses = {pose(r) for r in self.rows}
        self.assertEqual(len(poses), 100)
        self.assertTrue(poses.isdisjoint(map(pose, old)))
        for group in range(100):
            cases = [r for r in self.rows if int(r["group"]) == group]
            self.assertCountEqual([r["label"] for r in cases], CLASSES)
            self.assertEqual(len({pose(r) for r in cases}), 1)

    def test_predictions_from_published_pixels(self):
        model = ShapeModel(ROOT / "data/studio.zip")
        self.assertEqual(len(model.items), 315)
        for r in self.rows:
            if int(r["id"]) >= 3 and r["predicted"] == r["label"]:
                continue
            with Image.open(DOC / "figures" / ("%03d.png" % int(r["id"]))) as image:
                self.assertEqual(hashlib.sha256(image.tobytes()).hexdigest(), r["sha256"])
                self.assertEqual(model.predict(image), r["predicted"])
        with self.assertRaises(ValueError):
            model.predict(Image.new("RGB", (640, 360)))
