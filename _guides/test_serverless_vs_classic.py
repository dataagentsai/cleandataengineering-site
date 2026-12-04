"""Table-driven checks for the serverless vs classic page (run: python3 -m pytest _guides/test_serverless_vs_classic.py).

They do not run Spark. They check that the page's claims match the recorded run (serverless_vs_classic/results.json).
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import serverless_vs_classic as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = S.render()
RES = S.results()
RUNS = {r["id"]: r for r in RES["runs"]}

# (run, must spill) — the rule the page teaches: spill follows memory per task and data per task, not slot count
EXPECTED_SPILL = [
    ("baseline", True),
    ("twice_the_slots", True),      # "add workers"
    ("more_per_slot", False),       # "memory-optimized"
    ("more_partitions", False),     # less data per task
    ("fewer_partitions", True),     # more data per task
]


@pytest.mark.parametrize("rid,spills", EXPECTED_SPILL)
def test_recorded_run_matches_the_rule(rid, spills):
    assert (RUNS[rid]["spill_disk_bytes"] > 0) is spills, RUNS[rid]


# (run, run it must have the same usable memory per slot as, or None)
FAIRNESS = [("twice_the_slots", "baseline"), ("more_partitions", "baseline"), ("fewer_partitions", "baseline")]


@pytest.mark.parametrize("rid,same_as", FAIRNESS)
def test_comparisons_are_fair(rid, same_as):
    assert RUNS[rid]["usable_mb_per_slot"] == RUNS[same_as]["usable_mb_per_slot"]


def test_twice_the_slots_really_doubles_slots():
    assert RUNS["twice_the_slots"]["slots"] == 2 * RUNS["baseline"]["slots"]
    assert RUNS["more_per_slot"]["usable_mb_per_slot"] > 2 * RUNS["baseline"]["usable_mb_per_slot"]


@pytest.mark.parametrize("rid", [r for r, _ in EXPECTED_SPILL])
def test_every_run_is_on_the_page(rid):
    assert RUNS[rid]["meaning"] in HTML


REQUIRED = [
    ("comparison topics", ["Start-up", "Machine type", "Memory per core", "Spark settings", "Photon", "Spark Connect", "init scripts", "Networking", "Unity Catalog", "Spark UI", "query profile", "Idle cost"]),
    ("spill rule", ["memory per core", "memory-optimized", "shuffle partitions", "skew", "spilled_local_bytes", "peak memory"]),
    ("exam options", ["Add more workers", "Serverless never spills", "200 is already the default", "more memory per core, not more workers"]),
    ("verdicts and honesty", ["Pursue", "Drop", "Not confirmed", "Nothing on this page was run on Databricks"]),
]


@pytest.mark.parametrize("name,words", REQUIRED)
def test_required_words(name, words):
    assert [w for w in words if w not in HTML] == []


def test_forbidden_names():
    assert not re.search(r"octave|jkh|dataagents(?!ai)", HTML, re.I)


def test_internal_links_exist():
    for href in set(re.findall(r'href="(/[^"#?]*)"', HTML)):
        target = ROOT / href.strip("/")
        assert (target / "index.html").exists() or target.is_file() or href == "/", href


def test_no_unfilled_placeholders():
    assert "{{" not in HTML
