"""Whole-frame gradient histograms for static studio shapes."""
import csv
import io
import math
import zipfile
from PIL import Image

SIDE = 64
CELLS = 1
BINS = 9


class ShapeModel:
    def __init__(self, path):
        grays, labels = [], []
        with zipfile.ZipFile(path) as archive:
            rows = csv.DictReader(io.StringIO(archive.read("manifest.csv").decode("utf-8-sig")))
            for row in rows:
                if row["split"].strip() == "train":
                    with Image.open(io.BytesIO(archive.read(row["path"].strip()))) as image:
                        grays.append(self._gray(image))
                    labels.append(row["label"].strip())
        if not grays:
            raise ValueError("no training images in manifest")
        self.items = [(self._describe(g), label) for g, label in zip(grays, labels)]

    @staticmethod
    def _gray(image):
        if image.mode != "RGB" or image.size != (320, 240):
            raise ValueError("Expected one 320 x 240 RGB image")
        return image.convert("L").resize((SIDE, SIDE), Image.Resampling.BILINEAR)

    def _describe(self, gray):
        data = gray.tobytes()
        hist = [0.0] * (CELLS * CELLS * BINS)
        for y in range(1, SIDE - 1):
            for x in range(1, SIDE - 1):
                i = y * SIDE + x
                dx, dy = data[i + 1] - data[i - 1], data[i + SIDE] - data[i - SIDE]
                angle = int((math.atan2(dy, dx) % math.pi) / math.pi * BINS) % BINS
                cell = (y * CELLS // SIDE) * CELLS + x * CELLS // SIDE
                hist[cell * BINS + angle] += math.hypot(dx, dy)
        total = sum(hist) or 1.0
        return [math.sqrt(v / total) for v in hist]

    def predict(self, image):
        query = self._describe(self._gray(image))
        return min((math.dist(query, vector), label) for vector, label in self.items)[1]
