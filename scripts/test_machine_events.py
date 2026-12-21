"""Small offline regression tests. No recording, download or audio player required."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import tempfile
import unittest

import machine_events as events


class MachineEvents(unittest.TestCase):
    def test_ties_and_reversal(self):
        self.assertEqual(events.rate([1, 2], [1, 3]), 3/8)
        self.assertEqual(events.rate([1, 3], [1, 2]), 5/8)

    def test_spectrum_and_uniform_gain(self):
        signal = [math.sin(2 * math.pi * 13 * i / 256) + (i % 7) * .001 for i in range(8000)]
        a = events.spectrum(signal)
        b = events.spectrum([3 * x + 7 for x in signal])
        self.assertEqual(len(a), 128)
        self.assertEqual(a.index(max(a)) + 1, 13)
        self.assertAlmostEqual(sum(a), 0, places=7)
        self.assertLess(max(abs(x - y) for x, y in zip(a, b)), 1e-6)

    def test_boundary_does_not_cross_windows(self):
        with tempfile.TemporaryDirectory() as work:
            collision, guided = Path(work)/"cls.csv", Path(work)/"ctc.csv"
            for path, edge in ((collision, 257), (guided, 256)):
                with path.open("w", newline="") as f:
                    csv.writer(f).writerow([0] * edge + [20] * (1024 - edge))
            out = events.contact(collision, guided)
            self.assertEqual(out["-100"]["rank"], .5)
            self.assertEqual(out["0"]["rank"], 1.)
            self.assertEqual(out["100"]["rank"], .5)

    def test_reject_modified_cache(self):
        with tempfile.TemporaryDirectory() as work:
            (Path(work) / events.DRONE).write_bytes(b"partial")
            with self.assertRaises(ValueError):
                events.source(Path(work), events.DRONE, False)

    def test_published_summary(self):
        data = Path(__file__).resolve().parents[1] / "data/machine_events.json"
        report = json.loads(data.read_text())
        d = report["drone"]
        self.assertEqual(sum(v.get("strata", 0) for v in d.values()), 150)
        for key in ("spectral", "louder"):
            self.assertAlmostEqual(sum(d[k][key] for k in ("F", "B", "L", "R", "C", "CC")) / 6,
                                   d["mean"][key])
        timing = report["timing"]
        for split, counts in timing["all"].items():
            for key, n in counts.items():
                self.assertEqual(n, sum(t[split][key] for k, t in timing.items() if k != "all"))
        for phase, group in report["vibration"]["all"].items():
            self.assertEqual(group["n"], sum(report["vibration"][k][phase]["n"] for k in ("64", "65")))
        self.assertEqual({row["n"] for row in report["printer"].values()}, {294})
        self.assertTrue(all(0 <= row["rank"] <= 1 for row in report["contact"].values()))


if __name__ == "__main__":
    unittest.main()
