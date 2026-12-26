"""Topology checks for the published binary STL files."""
from collections import Counter
from pathlib import Path
import struct
import unittest


class MeshTests(unittest.TestCase):
    def test_closed_meshes(self):
        root = Path(__file__).resolve().parents[1] / "hardware/mechanical"
        for code in ("PM01", "ST01", "ST02", "ST03", "ST04", "SP01", "SP02", "SP03"):
            with self.subTest(code=code):
                self.assertTrue((root / "step" / f"{code}-A.step").is_file())
                data = (root / "stl" / f"{code}-A.stl").read_bytes()
                count = struct.unpack_from("<I", data, 80)[0]
                self.assertGreater(count, 0)
                self.assertEqual(len(data), 84 + count * 50)
                edges = Counter()
                for facet in struct.iter_unpack("<12fH", data[84:]):
                    a, b, c = facet[3:6], facet[6:9], facet[9:12]
                    for x, y in ((a, b), (b, c), (c, a)):
                        x, y = [tuple(round(t, 5) for t in v) for v in (x, y)]
                        self.assertNotEqual(x, y)
                        edges[x, y] += 1
                self.assertTrue(all(n == 1 and edges[y, x] == 1 for (x, y), n in edges.items()))
