"""Table-driven tests. Run: python3 -m unittest -v"""
import unittest
from types import SimpleNamespace as P

from fusion import fused, score, video_only
from posture import Sample, detect_falls, features, posture
from scenarios import ALL
from sensors import Event, bed_occupied, quiet_alerts


def body(shoulder, hip, visibility=0.9):
    marks = [P(x=0.0, y=0.0, visibility=0.0) for _ in range(33)]
    for i, (x, y) in ((11, shoulder), (12, shoulder), (23, hip), (24, hip)):
        marks[i] = P(x=x, y=y, visibility=visibility)
    return marks


class PostureTable(unittest.TestCase):
    def test_features_and_posture(self):
        rows = [
            ("standing", body((0.5, 0.3), (0.5, 0.6)), "upright"),
            ("flat", body((0.2, 0.8), (0.5, 0.8)), "down"),
            ("leaning", body((0.3, 0.4), (0.5, 0.6)), "between"),
            ("hidden", body((0.5, 0.3), (0.5, 0.6), visibility=0.1), "unknown"),
        ]
        for name, marks, want in rows:
            with self.subTest(name):
                self.assertEqual(posture(features(0.0, marks, 640, 480)), want)


class FallTable(unittest.TestCase):
    def test_falls(self):
        up = lambda t: Sample(t, 10, 0.45, True)
        down = lambda t, y=0.8: Sample(t, 85, y, True)
        rows = [
            ("quick and stays", [up(0), down(1), down(4.5)], 1),
            ("slow lie down", [up(0), down(3), down(8)], 0),
            ("no hip drop", [up(0), down(1, 0.5), down(5, 0.5)], 0),
            ("gets up", [up(0), down(1), up(2), up(6)], 0),
            ("counted once", [up(0), down(1), down(4.5), down(9)], 1),
        ]
        for name, samples, want in rows:
            with self.subTest(name):
                self.assertEqual(len(detect_falls(samples)), want)


class SensorTable(unittest.TestCase):
    def test_bed(self):
        events = [Event(10, "bed", 1), Event(50, "bed", 0)]
        for name, t, want in (("before", 2, False), ("just before report", 7, True),
                              ("lying", 30, True), ("got up", 60, False)):
            with self.subTest(name):
                self.assertEqual(bed_occupied(events, t), want)

    def test_quiet(self):
        rows = [
            ("bathroom too long", [Event(0, "motion", "bathroom")], 3600, 1),
            ("bathroom short", [Event(0, "motion", "bathroom")], 600, 0),
            ("asleep", [Event(0, "motion", "bedroom"), Event(1, "bed", 1)], 9 * 3600, 0),
            ("went out", [Event(0, "motion", "hall"), Event(1, "door", "out")], 9 * 3600, 0),
            ("keeps moving", [Event(i * 600, "motion", "hall") for i in range(10)], 5400, 0),
        ]
        for name, events, end, want in rows:
            with self.subTest(name):
                self.assertEqual(len(quiet_alerts(events, end)), want)


class ScoreTable(unittest.TestCase):
    def test_designs(self):
        rows = [
            ("camera only", video_only, {"caught": 1, "missed": 1, "false": 1}),
            ("camera and sensors", fused, {"caught": 2, "missed": 0, "false": 0}),
        ]
        for name, system, want in rows:
            with self.subTest(name):
                got = score(ALL, system)
                self.assertEqual({k: got[k] for k in want}, want)


if __name__ == "__main__":
    unittest.main()
