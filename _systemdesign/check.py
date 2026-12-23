"""Table-driven checks for the System design section: python3 _systemdesign/check.py"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent


def load(name):
    sp = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


TOPICS, BOOKS = load("topics").TOPICS, load("books").BOOKS
SLUGS = {t["slug"] for t in TOPICS}
SECTIONS = ["## Check yourself"]

# (name, ok, detail) rows; each row is one case
cases = []
for t in TOPICS:
    cases.append((f"topic {t['slug']} page exists", (ROOT / "system-design" / t["slug"] / "index.html").exists(), ""))
    cases.append((f"topic {t['slug']} has check section", all(s in t["body"] for s in SECTIONS), ""))
    cases.append((f"topic {t['slug']} has summary", len(t["summary"]) > 20, ""))
for b in BOOKS:
    cases.append((f"book {b['slug']} page exists", (ROOT / "system-design" / "books" / b["slug"] / "index.html").exists(), ""))
    cases.append((f"book {b['slug']} related slugs valid", set(b["related"]) <= SLUGS, str(set(b["related"]) - SLUGS)))
    cases.append((f"book {b['slug']} has chapters and ideas", len(b["chapters"]) >= 5 and len(b["ideas"]) >= 3, ""))

# internal links in the generated pages must resolve to a built page
for p in (ROOT / "system-design").rglob("index.html"):
    for href in re.findall(r'href="(/[^"#]*)"', p.read_text()):
        if href.startswith(("/assets", "/writing/feed")):
            continue
        target = ROOT / href.strip("/") / "index.html" if href != "/" else ROOT / "index.html"
        cases.append((f"{p.relative_to(ROOT)} -> {href}", target.exists() or (ROOT / href.strip("/")).exists(), ""))

bad = [c for c in cases if not c[1]]
for name, _, detail in bad:
    print("FAIL", name, detail)
print(f"{len(cases) - len(bad)}/{len(cases)} checks passed")
sys.exit(1 if bad else 0)
