"""Table-driven checks for the cost best practices page (run: python3 -m pytest _guides/test_cost_best_practices.py)."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import cost_best_practices as P  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = P.render()
EXAMPLE = P.hidden_example()

REQUIRED = [
    ("asked topics", ["What decides cost", "Workload type", "Right cluster type", "Data model", "Query plan", "cost calculator", "hidden cost"]),
    ("compute", ["Serverless SQL warehouse", "Job cluster", "Memory optimized", "auto-termination"]),
    ("plan signs", ["PushedFilters", "SortMergeJoin", "CartesianProduct", "Spill", "Skew"]),
    ("honesty", ["not a measured bill", "not re-run for this page", "was not run for this page"]),
]


@pytest.mark.parametrize("name,words", REQUIRED)
def test_required_words(name, words):
    assert [w for w in words if w not in HTML] == []


@pytest.mark.parametrize("line", EXAMPLE["lines"], ids=lambda x: x["name"])
def test_every_hidden_line_of_the_calculator_is_explained(line):
    assert line["name"] in P.HIDDEN
    assert P.HIDDEN[line["name"]][0] in HTML


@pytest.mark.parametrize("value", [EXAMPLE["total"], EXAMPLE["hidden"]])
def test_example_totals_are_on_the_page(value):
    assert f"${value:,.0f}" in HTML


@pytest.mark.parametrize("work,key", [(w[0], w[2]) for w in P.WORKLOADS])
def test_rates_come_from_the_price_file(work, key):
    row = HTML[HTML.index(f"<td>{P.E(work)}</td>"):]
    assert f"${P.PRICES['dbu'][key]['premium']:.2f}" in row[:row.index("</tr>")]


@pytest.mark.parametrize("pattern", [r"octave", r"jkh", r"dataagents(?!ai)", r"\{\{"])
def test_forbidden(pattern):
    assert not re.search(pattern, HTML, re.I)


def test_internal_links_exist():
    for href in set(re.findall(r'href="(/[^"#?]*)"', HTML)):
        target = ROOT / href.strip("/")
        assert (target / "index.html").exists() or target.is_file() or href == "/", href
