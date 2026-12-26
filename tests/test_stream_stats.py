import json
import unittest

from tools.stream_stats import StreamStats


class StreamStatsTest(unittest.TestCase):
    def feed(self, *samples):
        stats = StreamStats()
        for sequence, now in samples:
            stats.add(sequence, now)
        return stats

    def check(self, report, **expected):
        for key, value in expected.items():
            with self.subTest(key=key):
                self.assertAlmostEqual(report[key], value, places=6)

    def test_empty_and_single_sample(self):
        report = StreamStats().report(5.0)
        self.assertEqual(set(json.loads(json.dumps(report))), {
            "frames", "duplicates", "skipped", "resets", "fps", "max_gap_ms", "stalled"})
        self.check(report, frames=0, duplicates=0, skipped=0, resets=0, fps=0, max_gap_ms=0)
        self.assertIs(report["stalled"], True)
        report = self.feed((7, 1.0)).report(1.5)
        self.check(report, frames=1, skipped=0, resets=0, fps=0, max_gap_ms=0)
        self.assertIs(report["stalled"], False)

    def test_steady_20_fps(self):
        report = self.feed(*((i, 10 + i * 0.05) for i in range(21))).report(11.01)
        self.check(report, frames=21, duplicates=0, skipped=0, resets=0, fps=20, max_gap_ms=50)
        self.assertIs(report["stalled"], False)

    def test_duplicates_do_not_refresh_stale_timer(self):
        stats = self.feed((0, 0.0), (1, 0.5), (1, 1.0), (1, 1.4))
        self.assertIs(stats.report(1.45)["stalled"], False)
        report = stats.report(1.5)
        self.check(report, frames=2, duplicates=2, skipped=0, fps=2, max_gap_ms=500)
        self.assertIs(report["stalled"], True)

    def test_forward_gap_counts_missing_frames(self):
        report = self.feed((3, 0.0), (4, 0.25), (8, 0.5)).report(0.6)
        self.check(report, frames=3, skipped=3, resets=0, fps=4, max_gap_ms=250)

    def test_restart_counts_as_new_delivery(self):
        report = self.feed((100, 0.0), (101, 0.25), (0, 0.5), (1, 0.75)).report(0.8)
        self.check(report, frames=4, duplicates=0, skipped=0, resets=1, fps=4, max_gap_ms=250)

    def test_recovery_after_stall(self):
        stats = self.feed((0, 0.0), (1, 0.5))
        self.assertIs(stats.report(2.0)["stalled"], True)
        stats.add(2, 2.5)
        report = stats.report(2.6)
        self.check(report, frames=3, skipped=0, fps=0.8, max_gap_ms=2000)
        self.assertIs(report["stalled"], False)

if __name__ == "__main__":
    unittest.main()
