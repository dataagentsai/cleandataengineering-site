"""Table-driven checks for the SparkContext / Spark Connect / Photon page (run: python3 -m pytest _guides/test_spark_connect_photon.py).

They do not run Spark. They check that the page says what the recorded run (spark_connect_photon/results.json) shows.
"""
import re
import sys
from html import escape
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import spark_connect_photon as P  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = P.render()
RES = P.results()
CLASSIC = {c["id"]: c for c in RES["classic"]["cases"]}
CONNECT = {c["id"]: c for c in RES["connect"]["cases"]}

# (case, works on classic, works on Spark Connect)
EXPECTED = [
    ("df_agg", True, True), ("sql", True, True), ("conf", True, True), ("python_udf", True, True),
    ("pandas_udf", True, True), ("cache", True, True), ("topandas", True, True),
    ("sparkcontext", True, False), ("rdd", True, False), ("parallelize", True, False),
    ("accumulator", True, False), ("jvm", True, False),
]


@pytest.mark.parametrize("cid,classic_ok,connect_ok", EXPECTED)
def test_recorded_run_matches_the_claim(cid, classic_ok, connect_ok):
    assert (CLASSIC[cid]["status"] == "ok") is classic_ok, CLASSIC[cid]
    assert (CONNECT[cid]["status"] == "ok") is connect_ok, CONNECT[cid]
    if not connect_ok:
        assert "NOT_IMPLEMENTED" in CONNECT[cid]["detail"] or "NOT_SUPPORTED" in CONNECT[cid]["detail"]


@pytest.mark.parametrize("cid", [c for c, _, _ in EXPECTED])
def test_every_case_is_on_the_page(cid):
    assert escape(CONNECT[cid]["code"]) in HTML and cid in P.CASE_NOTE


# (plan, marker that must appear in the recorded plan and on the page)
PLAN_MARKERS = [("python_udf", "BatchEvalPython"), ("pandas_udf", "ArrowEvalPython"), ("rdd", "Scan ExistingRDD"), ("builtin", "*(1) Filter")]


@pytest.mark.parametrize("plan,marker", PLAN_MARKERS)
def test_plans_show_the_boundaries(plan, marker):
    lines = RES["classic"]["plan_markers"][plan]
    assert any(marker in ln for ln in lines)
    assert escape(marker) in HTML


def test_python_udf_runs_twice_as_the_page_says():
    assert sum("BatchEvalPython" in ln for ln in RES["classic"]["plan_markers"]["python_udf"]) == 2
    assert "<b>twice</b>" in HTML


def test_proto_size_on_page():
    assert f'<b>{RES["connect"]["proto_bytes"]} bytes</b>' in HTML


REQUIRED = [
    ("concepts", ["SparkContext", "Spark Connect", "Photon", "gRPC", "protobuf", "Py4J", "SparkSession"]),
    ("databricks modes", ["serverless", "standard", "dedicated", "Databricks Connect", "SQL warehouse"]),
    ("fallbacks", ["UDF", "RDD", "Dataset", "streaming", "Parquet", "collect"]),
    ("verdicts and honesty", ["Pursue", "Drop", "Not confirmed", "not</b> measured"]),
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
