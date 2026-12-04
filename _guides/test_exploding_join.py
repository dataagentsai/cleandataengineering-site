"""Table-driven checks for the exploding-join page (run: python3 -m pytest _guides/test_exploding_join.py).

They do not run Spark. They check that the page's claims match the recorded run (exploding_join/results.json).
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import exploding_join as X  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = X.render()
RES = X.results()
W = {w["id"]: w for w in RES["ways"]}

# (way, totals all right, has a join, shuffles more than 10 MB)
EXPECTED = [
    ("explode_shuffle", True, True, True),
    ("duplicate_keys", False, True, True),
    ("explode_broadcast", True, True, False),
    ("hof_map", True, False, False),
    ("hof_inline", True, False, False),
]


@pytest.mark.parametrize("wid,right,has_join,big_shuffle", EXPECTED)
def test_recorded_run_matches_the_claim(wid, right, has_join, big_shuffle):
    w = W[wid]
    assert (w["wrong_sessions"] == 0) is right
    assert (w["join_rows_out"] is not None) is has_join
    assert (w["shuffle_bytes"] > 10_000_000) is big_shuffle


# (way, plan operator that must be there, or must be absent)
PLAN = [
    ("explode_shuffle", "SortMergeJoin", True), ("explode_shuffle", "ObjectHashAggregate", True),   # collect_list
    ("explode_broadcast", "BroadcastHashJoin", True), ("explode_broadcast", "ObjectHashAggregate", False),
    ("hof_map", "Generate explode", False), ("hof_map", "Exchange hashpartitioning", False),
    ("hof_inline", "Generate explode", False), ("hof_inline", "Exchange hashpartitioning", False),
]


@pytest.mark.parametrize("wid,op,present", PLAN)
def test_plan_operators(wid, op, present):
    assert (op in W[wid]["plan_markers"]) is present


def test_duplicate_key_doubles_rows_and_totals():
    d = W["duplicate_keys"]
    assert d["join_rows_out"] == 2 * d["join_rows_in"]
    assert d["total_vs_correct"] == 2.0 and d["wrong_sessions"] == RES["sessions"]


def test_reading_is_computed_from_results():
    assert X.reading(RES) in HTML.replace("&#x27;", "'")


REQUIRED = [
    ("patterns", ["aggregate", "transform", "filter", "element_at", "map_from_entries", "explode", "collect_list", "broadcast"]),
    ("explosion", ["EXPLODING_JOIN", "HAVING COUNT(*) &gt; 1", "more than one row per key"]),
    ("verdicts and honesty", ["Pursue", "Drop", "Not confirmed", "Two honest notes", "Nothing was run on Databricks"]),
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
