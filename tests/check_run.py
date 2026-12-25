"""Check the six local trials, including raw sensor timing, after run.py full."""
import csv
import json
import math
from pathlib import Path
import struct
import unittest

OUT = Path(__file__).resolve().parents[1] / "temp"


class AcquisitionTests(unittest.TestCase):
    def test_image(self):
        png = (OUT / "camera.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (640, 480))

    def test_trials(self):
        results = json.loads((OUT / "full.json").read_text())
        self.assertEqual([(r["trial"], r["camera"]) for r in results],
                         [(i, active) for i in (1, 2, 3) for active in (False, True)])
        for row in results:
            self.assertGreaterEqual(row["seconds"], 60)
            if not row["camera"]:
                continue
            with self.subTest(trial=row["trial"]):
                with (OUT / f"frames-{row['trial']}.csv").open() as stream:
                    samples = list(csv.DictReader(stream))
                self.assertEqual(len(samples), row["frames"])
                self.assertAlmostEqual(len(samples) / row["seconds"], row["fps"])
                x = [float(s["x"]) for s in samples]
                self.assertGreater(max(x) - min(x), 0.5)
                intervals = []
                for a, b in zip(samples, samples[1:]):
                    self.assertAlmostEqual(float(b["sim_s"]) - float(a["sim_s"]), 0.04)
                    intervals.append(1000 * (float(b["wall_s"]) - float(a["wall_s"])))
                self.assertGreater(min(intervals), 0)
                p95 = sorted(intervals)[math.ceil(.95 * len(intervals)) - 1]
                self.assertAlmostEqual(p95, row["p95_ms"])


if __name__ == "__main__":
    unittest.main()
