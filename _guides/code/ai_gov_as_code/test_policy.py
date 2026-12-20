import json
import unittest
from copy import deepcopy
from datetime import date

from policy import check

BASE = json.load(open("system.json"))
TODAY = date(2026, 12, 21)


def changed(**edits):
    s = deepcopy(BASE)
    for dotted, value in edits.items():
        *parents, leaf = dotted.split("__")
        node = s
        for p in parents:
            node = node[p]
        node[leaf] = value
    return s


CASES = [
    ("passes as written", changed(), []),
    ("prohibited tier", changed(risk_tier="prohibited"), ["prohibited use: cannot be deployed"]),
    ("no owner", changed(owner=""), ["no named owner"]),
    ("no oversight on high risk", changed(human_oversight=""), ["high risk needs a human oversight step"]),
    ("stale review", changed(last_risk_review="2026-01-01"), ["risk review older than 180 days"]),
    ("bias gap too wide", changed(evals__bias_gap=0.08), ["bias gap above 0.05"]),
    ("pass rate too low", changed(evals__pass_rate=0.80), ["eval pass rate below 0.90"]),
    ("data region mismatch", changed(data__region="us"), ["personal data region does not match model host"]),
]


class PolicyTest(unittest.TestCase):
    def test_check(self):
        for name, system, expected in CASES:
            with self.subTest(name):
                self.assertEqual(check(system, TODAY), expected)


if __name__ == "__main__":
    unittest.main()
