"""Table-driven checks for the Agents in production page (run: python3 -m pytest _guides/test_agents_in_production.py)."""
import re
import sys
from html import escape
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import agents_in_production as A  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HTML = A.render()
TAGS = {t[0] for t in A.TAGS}

# (table name, rows, expected columns per row)
TABLES = [
    ("CASES", A.CASES, 6), ("STACK", A.STACK, 4), ("PATTERNS", A.PATTERNS, 4), ("CHALLENGES", A.CHALLENGES, 4),
    ("FAILURES", A.FAILURES, 3), ("CHECKS", A.CHECKS, 2), ("DOS", A.DOS, 2), ("TAGS", A.TAGS, 4),
]


@pytest.mark.parametrize("name,rows,cols", TABLES)
def test_rows_are_complete(name, rows, cols):
    assert rows, name
    for r in rows:
        assert len(r) == cols and all(str(c).strip() for c in r), (name, r)


@pytest.mark.parametrize("name,rows,cols", TABLES)
def test_every_row_is_on_the_page(name, rows, cols):
    assert [r[0] for r in rows if escape(r[0]) not in HTML] == []


@pytest.mark.parametrize("row", A.CASES, ids=[c[0] for c in A.CASES])
def test_every_case_has_a_known_evidence_tag(row):
    assert row[4] in TAGS


@pytest.mark.parametrize("row", A.DOS, ids=[d[0][:30] for d in A.DOS])
def test_verdicts_are_pursue_or_drop(row):
    assert row[1] in {"Pursue", "Drop"}


REQUIRED = [
    ("honesty", ["Not confirmed", "inference", "search-result summaries"]),
    ("anchor cases", ["Air Canada", "Replit", "Klarna", "Alex", "Ceba", "Dial Bridge", "BNY"]),
    ("sections", ["The short answer", "Tech stack", "Twelve patterns", "What goes wrong", "Ten questions"]),
]


@pytest.mark.parametrize("name,words", REQUIRED)
def test_required_words(name, words):
    assert [w for w in words if w not in HTML] == []


def test_forbidden_names():
    assert not re.search(r"octave|jkh|dataagents(?!ai)|sydney|5 feb|permanent resident", HTML, re.I)


def test_no_unfilled_placeholders():
    assert "{{" not in HTML


def test_internal_links_exist():
    for href in set(re.findall(r'href="(/[^"#?]*)"', HTML)):
        target = ROOT / href.strip("/")
        assert (target / "index.html").exists() or target.is_file() or href == "/", href
