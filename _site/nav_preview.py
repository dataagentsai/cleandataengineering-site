"""Local preview of the proposed menu (from _site/registry.py) and the Data engineering hub page. Nothing is published.

    python3 _site/nav_preview.py      ->  _preview/nav-v2/index.html   (_preview/ is git-ignored)

It refuses to build if a page sits in two places, or if any page in today's menu (_site/nav.py) has no home in the
registry and is not reachable another way (REACHED_ELSEWHERE / REACHED_PREFIXES). Links in the preview go to the live site.
"""
import collections
import importlib.util
import json
import re
import sys
from html import escape as E, unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import registry as R  # noqa: E402

LIVE = "https://cleandataengineering.ai"
OUT = ROOT / "_preview" / "nav-v2" / "index.html"


def old_menu():
    spec = importlib.util.spec_from_file_location("nav", ROOT / "_site" / "nav.py")
    nav = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nav)
    links, labels = [], collections.Counter()

    def walk(items):
        for it in items:
            labels[it[0].lower()] += 1
            if it[1]:
                links.append(it[1])
            kids = it[2] if len(it) > 2 and isinstance(it[2], (list, tuple)) else []
            walk(kids)
    for s in nav.SECTIONS:
        walk(s[1])
    return links, labels


def check():
    hrefs = [h for *_, h in R.pages()]
    dup = [h for h, n in collections.Counter(hrefs).items() if n > 1]
    if dup:
        raise SystemExit(f"pages listed twice: {dup}")
    old, _ = old_menu()
    have = set(hrefs)
    lost = sorted({h for h in old if h not in have and h not in R.REACHED_ELSEWHERE and not h.startswith(R.REACHED_PREFIXES)})
    if lost:
        raise SystemExit(f"pages in today's menu with no home: {lost}")
    missing = [h for h in hrefs if h.startswith("/") and not page_file(h).exists()]
    return missing


def page_file(href):
    path = href.split("#")[0].strip("/")
    return ROOT / path / "index.html" if path else ROOT / "index.html"


def desc(href):
    if not href.startswith("/"):
        return "Open specification or code on GitHub."
    f = page_file(href)
    if not f.exists():
        return ""
    m = re.search(r'<meta name="description" content="([^"]*)"', f.read_text(errors="ignore"))
    d = unescape(m.group(1)) if m else ""
    return d if len(d) <= 170 else d[:167].rsplit(" ", 1)[0] + "…"


def link(href):
    return href if href.startswith("http") else LIVE + href


def panel():
    out = ['<aside class="sidepanel" id="sidepanel" aria-label="Site sections">', '<a class="sbrand" href="#">Clean Data Engineering</a>']
    for section, groups in R.SECTIONS:
        out.append(f"<h4>{E(section)}</h4><ul>")
        if len(groups) == 1 and groups[0][0] == section or section == "Start here":
            out += [f'<li><a href="{link(h)}">{E(t)}</a></li>' for t, h in groups[0][1]]
        else:
            for g, items in groups:
                ks = "".join(f'<li><a href="{link(h)}">{E(t)}</a></li>' for t, h in items)
                out.append(f'<li><details><summary><a href="#g-{slug(g)}">{E(g)}</a></summary><ul>{ks}</ul></details></li>')
        out.append("</ul>")
    out.append("</aside>")
    return "".join(out)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def de_hub():
    groups = dict(R.SECTIONS)["Data engineering"]
    chips = ["All", "Any platform", "Databricks", "AWS", "Azure"]
    out = ['<div class="chips" id="chips">' + "".join(f'<button data-p="{c}"{" class=on" if c == "All" else ""}>{c}</button>' for c in chips) + "</div>"]
    for g, items in groups:
        rows = []
        for t, h in items:
            d = desc(h)
            plats = R.platform_of(t, h, d)
            tags = "".join(f'<span class="tag">{p}</span>' for p in plats)
            rows.append(f'<li data-p="{"|".join(plats)}"><a href="{link(h)}">{E(t)}</a> {tags}<br><span class="d">{E(d)}</span></li>')
        out.append(f'<section class="grp" id="g-{slug(g)}"><h3>{E(g)} <span class="n">{len(items)} pages</span></h3><ul>{"".join(rows)}</ul></section>')
    return "".join(out)


def numbers():
    old, labels = old_menu()
    new_links = len(R.pages())
    groups = sum(len(g) for _, g in R.SECTIONS)
    new_labels = collections.Counter([s.lower() for s, _ in R.SECTIONS] + [g.lower() for _, gs in R.SECTIONS for g, _ in gs if g not in dict(R.SECTIONS)])
    return [("Links in the menu", len(old), new_links),
            ("Distinct pages", len(set(h.split("#")[0] for h in old)), len(set(h for *_, h in R.pages()))),
            ("Pages listed in more than one place", sum(1 for h, n in collections.Counter(old).items() if n > 1), 0),
            ("Times 'Data engineering' appears", labels["data engineering"], 1),
            ("Times 'Certifications' appears", labels["certifications"], 1),
            ("Top-level sections", 6, len(R.SECTIONS)),
            ("What you see before opening anything", "6 headings, 37 items", f"{len(R.SECTIONS)} headings, {groups} groups")]


def build():
    missing = check()
    home = (ROOT / "index.html").read_text()
    theme = re.search(r"<style>.*?</style>", home, re.S).group(0)
    fonts = "".join(re.findall(r'<link[^>]+fonts[^>]+>', home))
    spec = importlib.util.spec_from_file_location("nav", ROOT / "_site" / "nav.py")
    nav = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nav)
    nums = "".join(f"<tr><td>{E(a)}</td><td>{b}</td><td><b>{c}</b></td></tr>" for a, b, c in numbers())
    css = """<style>
 .prev{border:1.5px solid var(--ink);border-radius:var(--wob);background:var(--butter-wash);padding:10px 16px;margin:14px 0}
 .chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 6px}.chips button{font:inherit;font-size:14px;border:1.5px solid var(--ink);border-radius:999px;padding:3px 13px;background:#fff;cursor:pointer}
 .chips button.on{background:var(--ink);color:#fff}
 .grp{border:1.5px solid var(--ink);border-radius:var(--wob);padding:6px 16px 10px;margin:14px 0;background:#fff}
 .grp h3{margin:10px 0 6px}.grp .n{font-family:var(--sans);font-size:12px;color:var(--faint);font-weight:400;margin-left:6px}
 .grp ul{list-style:none;padding:0;margin:0}.grp li{padding:7px 0;border-top:1px dashed var(--rule)}
 .grp li a{font-weight:700}.grp .d{font-size:13.5px;color:var(--muted)}
 .tag{font-size:11px;border:1px solid var(--rule-firm);border-radius:999px;padding:0 7px;margin-left:4px;color:var(--ink-soft);white-space:nowrap}
 table.cmp td,table.cmp th{padding:5px 10px;border-bottom:1px dashed var(--rule);text-align:left;font-size:14.5px}
</style>"""
    js = """<script>
document.querySelectorAll('#chips button').forEach(function(b){b.onclick=function(){
 document.querySelectorAll('#chips button').forEach(function(x){x.classList.toggle('on',x===b)});var p=b.dataset.p;
 document.querySelectorAll('.grp').forEach(function(g){var shown=0;g.querySelectorAll('li').forEach(function(li){
  var ok=p==='All'||li.dataset.p.split('|').indexOf(p)>=0;li.style.display=ok?'':'none';if(ok)shown++;});
  g.style.display=shown?'':'none';g.querySelector('.n').textContent=shown+' pages';});};});
</script>"""
    warn = f'<p class="prev">Missing local files (check before switching): {E(", ".join(missing))}</p>' if missing else ""
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Menu preview: one home per page</title>{fonts}{theme}{nav.CSS}{css}</head><body>
<header><div class="wrap"><nav class="topbar"><a class="brand" href="#">Clean Data Engineering</a>
<button class="sxbtn" type="button">🔍 Search<kbd>/</kbd></button><a class="lnk" href="{LIVE}/writing/">Blog</a><a class="act dark" href="{LIVE}/paths/">Find my path</a></nav>
{panel()}</div></header>
<main><div class="wrap">
<p class="prev"><b>Preview only, not live.</b> The menu on the left is the proposed one: every page appears once, by subject.
Links open the live site. Below: the Data engineering hub page, with platform tabs instead of a separate "On your cloud" tree.</p>
{warn}
<h2>Before and after</h2><table class="cmp"><tr><th></th><th>Today</th><th>Proposed</th></tr>{nums}</table>
<h1 style="margin-top:28px">Data engineering</h1>
<p class="lede">Everything about building data platforms, in {len(dict(R.SECTIONS)["Data engineering"])} groups. Pick a platform to see only its pages, or
<a href="{LIVE}/paths/">find your path</a> for a reading order.</p>
{de_hub()}
</div></main>{js}</body></html>"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html)
    return OUT, missing


if __name__ == "__main__":
    out, missing = build()
    for a, b, c in numbers():
        print(f"{a:40} {str(b):24} -> {c}")
    print("missing local files:", missing or "none")
    print("preview ->", out)
