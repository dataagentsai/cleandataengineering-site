"""Table-driven checks for the Spark driver out-of-memory page (run: python3 -m pytest _guides/test_driver_oom.py).

They do not run Spark. They check that the page says what the recorded run (driver_oom/results.json) shows.
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import driver_oom as D  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = D.render()
RES = D.results()
CASES = {c["id"]: c for c in RES["part1"]["cases"]}

REQUIRED = [
    ("group 1 operations", ["collect()", "toPandas()", "collectAsMap()", "countByKey()", "toLocalIterator()", "collectAsList()"]),
    ("hidden pulls", ["broadcast(", "autoBroadcastJoinThreshold", "BroadcastExchange", "sc.broadcast(", "createDataFrame(pandas_df)"]),
    ("safe operations", ["count()", "take(n)", "show()", "write"]),
    ("bookkeeping causes", ["withColumn", "small files", "accumulator", "Spark UI"]),
    ("settings", ["spark.driver.memory", "spark.driver.maxResultSize", "spark.driver.memoryOverhead", "spark.sql.broadcastTimeout"]),
    ("error messages", ["Java heap space", "GC overhead limit exceeded", "Not enough memory to build and broadcast the table", "Answer from Java side is empty", "exit code 137"]),
    ("verdicts and honesty", ["Pursue", "Drop", "Not confirmed", "local mode"]),
]


@pytest.mark.parametrize("name,words", REQUIRED)
def test_required_words(name, words):
    assert [w for w in words if w not in HTML] == []


# expected outcome of each demo case: True = must pass under the 4 MB guard, False = must be stopped by it
EXPECTED = [
    ("collect", False), ("topandas", False), ("rdd_collect", False), ("collectasmap", False), ("broadcast_big", False),
    ("take", True), ("limit_collect", True), ("count", True), ("agg_collect", True), ("broadcast_small", True),
    ("tolocaliterator", True), ("write", True),
]


@pytest.mark.parametrize("cid,passes", EXPECTED)
def test_recorded_run_matches_the_claim(cid, passes):
    case = CASES[cid]
    assert (case["status"] == "ok") is passes, case
    if not passes:
        assert "maxResultSize" in case["detail"], case["detail"]  # stopped by the guard, not some other error


@pytest.mark.parametrize("cid", [c for c, _ in EXPECTED])
def test_every_case_is_on_the_page(cid):
    assert E(CASES[cid]["code"]) in HTML and cid in D.TRAVELS


def test_pull_all_set_matches_expected():
    assert D.PULLS_ALL == {c for c, passes in EXPECTED if not passes}


def test_real_oom_recorded():
    p = RES["part2"]
    assert p["status"] == "failed" and "OutOfMemoryError" in p["jvm_said"]
    assert p["jvm_said"] in HTML


def test_forbidden_names():
    assert not re.search(r"octave|jkh|dataagents(?!ai)", HTML, re.I)


def test_internal_links_exist():
    for href in set(re.findall(r'href="(/[^"#?]*)"', HTML)):
        target = ROOT / href.strip("/")
        assert (target / "index.html").exists() or target.is_file() or href == "/", href


def test_no_unfilled_placeholders():
    assert "{{" not in HTML


def E(s):
    from html import escape
    return escape(s)
