"""System design: /system-design/ (topics, one per page) and /system-design/books/ (book summaries).

    python3 _systemdesign/build.py && python3 _site/nav.py && python3 _site/seo.py

Content lives in topics.py and books.py. Pages reuse the site shell from _writing/build.py.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent


def _load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


wb = _load(ROOT / "_writing" / "build.py", "writing_build")
TOPICS = _load(HERE / "topics.py", "sd_topics").TOPICS
BOOKS = _load(HERE / "books.py", "sd_books").BOOKS
E, SITE = wb.E, wb.SITE
GROUPS = ["Start here", "Building blocks", "Data", "Worked designs"]
PRINC = _load(HERE / "principles.py", "sd_principles")
BASE = "/system-design/"

CSS = """<style>
  .crumbs { font-size:13.5px; color:var(--faint); margin:28px 0 0; } .crumbs a { color:var(--muted); }
  .lede { font-size:19px; color:var(--ink-soft); }
  .group { margin:34px 0 0; } .group h2 { margin:0 0 4px; }
  .cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:16px; margin:14px 0 0; }
  .card { border:1.5px solid var(--ink); border-radius:var(--wob); padding:14px 18px; background:#fff; display:flex; flex-direction:column; }
  .card h3 { font-family:var(--hand); font-weight:400; font-size:24px; margin:0 0 2px; } .card h3 a { color:var(--ink); text-decoration:none; }
  .card h3 a:hover { text-decoration:underline; text-decoration-style:wavy; }
  .card .v { font-size:12.5px; color:var(--faint); margin:0 0 6px; }
  .card p { font-size:15px; color:var(--ink-soft); margin:0 0 6px; line-height:1.5; }
  .page h2 { margin-top:34px; } .page ul, .page ol { padding-left:22px; } .page li { margin:6px 0; }
  .page code { font-family:var(--mono); font-size:.86em; background:var(--surface-2); padding:1px 5px; border-radius:3px; }
  .page blockquote { margin:0 0 16px; padding:10px 18px; background:var(--rose-wash); border:1.5px solid var(--ink); border-radius:var(--wob); color:var(--ink-soft); }
  .tw { overflow-x:auto; } .page table { border-collapse:collapse; font-size:14.5px; width:100%; margin:0 0 18px; }
  .page th, .page td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--rule); vertical-align:top; }
  .page th { font-size:11.5px; letter-spacing:.08em; text-transform:uppercase; color:var(--faint); }
  .big { background:var(--butter-wash); border:1.5px solid var(--ink); border-radius:var(--wob); padding:6px 20px; margin:18px 0; }
  .pager { display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; border-top:1px solid var(--rule); margin-top:36px; padding-top:16px; }
  .meta { font-size:14px; color:var(--faint); margin:0 0 8px; }
</style>"""


def write(rel, title, desc, body):
    html = wb.page(title, desc, SITE + rel, body, wb.kit_css() + CSS)
    out = ROOT / rel.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


def crumbs(*trail):
    return '<p class="crumbs">' + " · ".join(f'<a href="{h}">{E(t)}</a>' if h else E(t) for t, h in trail) + "</p>"


def pager(prev, nxt):
    p = f'<a href="{prev[1]}">← {E(prev[0])}</a>' if prev else "<span></span>"
    n = f'<a href="{nxt[1]}">{E(nxt[0])} →</a>' if nxt else "<span></span>"
    return f'<div class="pager">{p}{n}</div>'


def cards(items):
    return '<div class="cards">' + "".join(
        f'<div class="card"><h3><a href="{h}">{E(t)}</a></h3>' + (f'<p class="v">{E(v)}</p>' if v else "") + f"<p>{E(s)}</p></div>"
        for t, h, v, s in items) + "</div>"


def topic_url(t):
    return f"{BASE}{t['slug']}/"


def hub():
    parts = []
    for g in PRINC.GROUP_ORDER:
        pc = [(p["title"], f'{BASE}{p["slug"]}/', "", p["summary"]) for p in PRINC.PAGES if p["group"] == g]
        if pc:
            parts.append(f'<section class="group"><h2>{E(g)}</h2>{cards(pc)}</section>')
    for g in GROUPS:
        items = [(t["title"], topic_url(t), "", t["summary"]) for t in TOPICS if t["group"] == g]
        parts.append(f'<section class="group"><h2>{E(g)}</h2>{cards(items)}</section>')
    books = [(b["title"], f"{BASE}books/{b['slug']}/", f"{b['author']} · {b['level']}", b["summary"].split(". ")[0] + ".") for b in BOOKS]
    parts.append(f'<section class="group"><h2>Books worth reading</h2><p>Study notes in our own words: the big ideas, a chapter map and how to use each book. <a href="{BASE}books/">All book summaries</a></p>{cards(books[:3])}</section>')
    body = (crumbs(("Home", "/"), ("System design", None)) + '<div class="hero" style="padding-top:28px"><h1>System design</h1>'
            '<p class="lede">How to design systems that grow, stay up and can be explained on one page. One idea per page, each with the trade-offs and questions to check yourself. Read in order, or jump to what you need.</p></div>'
            '<div class="big"><p><strong>Suggested order:</strong> start with the approach and estimation pages, then the building blocks, then data, and finish with the two worked designs, which use everything before them. For depth, read the book summaries alongside.</p></div>'
            + "".join(parts))
    write(BASE, "System design: one idea per page", "System design topics one page each, with worked designs and summaries of the best books, such as Designing Data-Intensive Applications.", body)


def topic_pages():
    order = [t for g in GROUPS for t in TOPICS if t["group"] == g]
    for i, t in enumerate(order):
        prev = (order[i - 1]["title"], topic_url(order[i - 1])) if i else None
        nxt = (order[i + 1]["title"], topic_url(order[i + 1])) if i + 1 < len(order) else None
        books = [b for b in BOOKS if t["slug"] in b["related"]]
        more = ""
        if books:
            more = "<h2>Read more</h2><ul>" + "".join(f'<li><a href="{BASE}books/{b["slug"]}/">{E(b["title"])}</a>, {E(b["author"])}</li>' for b in books) + "</ul>"
        body = (crumbs(("Home", "/"), ("System design", BASE), (t["group"], None))
                + f'<div class="hero" style="padding-top:28px"><h1>{E(t["title"])}</h1><p class="lede">{E(t["summary"])}</p></div>'
                + '<div class="page">' + wb.markdown(t["body"].strip(), {}) + more + "</div>" + pager(prev, nxt))
        write(topic_url(t), t["title"], t["summary"], body)


def books_hub():
    items = [(b["title"], f"{BASE}books/{b['slug']}/", f"{b['author']} · {b['year']} · {b['level']}", b["summary"].split(". ")[0] + ".") for b in BOOKS]
    body = (crumbs(("Home", "/"), ("System design", BASE), ("Books", None))
            + '<div class="hero" style="padding-top:28px"><h1>System design books, summarised</h1>'
            '<p class="lede">Eight books that shaped how engineers design systems. Each page gives the big ideas, a chapter-by-chapter map and advice on how to read it. These are study notes in our own words, not a replacement for the books.</p></div>'
            + cards(items))
    write(BASE + "books/", "System design books, summarised", "Summaries of Designing Data-Intensive Applications, System Design Interview, Building Microservices, Site Reliability Engineering and more.", body)


def book_pages():
    for i, b in enumerate(BOOKS):
        url = f"{BASE}books/{b['slug']}/"
        prev = (BOOKS[i - 1]["title"], f"{BASE}books/{BOOKS[i - 1]['slug']}/") if i else None
        nxt = (BOOKS[i + 1]["title"], f"{BASE}books/{BOOKS[i + 1]['slug']}/") if i + 1 < len(BOOKS) else None
        topics = {t["slug"]: t for t in TOPICS}
        rel = "".join(f'<li><a href="{topic_url(topics[s])}">{E(topics[s]["title"])}</a></li>' for s in b["related"])
        body = (crumbs(("Home", "/"), ("System design", BASE), ("Books", BASE + "books/"))
                + f'<div class="hero" style="padding-top:28px"><h1>{E(b["title"])}</h1><p class="meta">{E(b["author"])} · {E(b["year"])} · {E(b["level"])}</p>'
                f'<p class="lede">{E(b["summary"])}</p></div><div class="page">'
                f'<h2>Who it is for</h2><p>{E(b["who"])}</p>'
                "<h2>The big ideas</h2><ul>" + "".join(f"<li>{E(x)}</li>" for x in b["ideas"]) + "</ul>"
                "<h2>Chapter by chapter</h2><div class=\"tw\"><table><tr><th>Chapter</th><th>What it teaches</th></tr>"
                + "".join(f"<tr><td>{E(c)}</td><td>{E(n)}</td></tr>" for c, n in b["chapters"]) + "</table></div>"
                f'<h2>How to use it</h2><p>{E(b["use"])}</p>'
                f"<h2>Related pages on this site</h2><ul>{rel}</ul>"
                '<blockquote>These are our own study notes. Buy or borrow the book for the full argument and examples.</blockquote></div>'
                + pager(prev, nxt))
        write(url, b["title"] + ": summary", b["summary"], body)


def main():
    hub()
    topic_pages()
    books_hub()
    book_pages()
    PRINC.write_pages(crumbs, pager, write)
    sim = HERE / "simulator.py"
    if sim.exists():  # the four-lab simulator page; see simulator.py
        _load(sim, "sd_simulator").write_page(write, crumbs, wb)
    print(f"wrote hub, {len(TOPICS)} topics, books hub, {len(BOOKS)} books")


if __name__ == "__main__":
    main()
