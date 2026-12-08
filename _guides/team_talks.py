"""Team talks: twelve short talks and a book summary section, at /how-we-work/talks/.

    python3 _guides/team_talks.py      (writes the pages with menu and footer already applied)

Agreed with the owner on 8 Dec 2026: a main page first, then one page per talk (practical approach,
diagrams, traps drawn as pictures) and one page per book, linked both ways. No speaker names, ever.
Each talk and its books live in _guides/talks/talk_NN.py (TALK and BOOKS); see _guides/talks/BRIEF.md.
A talk shows as "Coming" until its file exists. Drawing helpers are in team_talks_kit.py.
"""
import importlib
import json
import os
import re
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
sys.path.insert(0, str(ROOT / "_site"))
import learn_to_learn as L  # noqa: E402
import nav  # noqa: E402
from team_talks_kit import arrow, box, svg  # noqa: E402

C, DT, wb, SITE = L.C, L.DT, L.wb, L.SITE
BLUE, MINT, BUTTER, ROSE, LAV = L.BLUE, L.MINT, L.BUTTER, L.ROSE, L.LAV
fig = L.fig
BASE = "/how-we-work/talks/"
DATE = "2026-12-08"

# group, [(number, title, question, slug or None while the page is not written)]
TALKS = [
    ("Opening", [(0, "The Lion Mindset: Take the First Step", "How do we meet change by acting early?")]),
    ("How to Learn", [(1, "Learn to Learn: Self-Driven and Consistent", "How do I keep learning when nobody asks me to?")]),
    ("How to Think", [
        (2, "Think Big", "What makes us think small, and how do we stop?"),
        (3, "Stay Curious: Expand Your Context", "How do I enlarge what I can see?"),
        (4, "Thinking Frameworks and System Thinking", "Which tool fits, and what else does my change affect?"),
        (5, "Test Before You Build", "How do I find out early that I am wrong?")]),
    ("How to Build", [
        (6, "Product Thinking: Escape the Builder Trap", "Is this problem worth solving, and for whom?"),
        (7, "Ideas and Patterns: What YC Companies Teach Us", "What repeats across companies that grew and companies that closed?"),
        (8, "Why Products and Startups Fail", "What usually goes wrong?"),
        (9, "Selling and Money Basics", "How do we get a yes, and stay alive?"),
        (10, "Building a Startup Culture and Focus", "What do we do differently from Monday, and what do we stop?")]),
    ("How to Lead", [
        (11, "Effective Leader: Debriefs and Feedback", "How do I help others grow?"),
        (12, "Effective Communicator", "How do I explain clearly so people act?")]),
]


# ---- content files ------------------------------------------------------------

def load():
    talks, books = {}, {}
    only = os.environ.get("TALKS_ONLY")  # e.g. "6,7": skip files other writers are still editing
    for p in sorted((Path(__file__).parent / "talks").glob("talk_*.py")):
        if only and int(p.stem.split("_")[1]) not in {int(x) for x in only.split(",")}:
            continue
        m = importlib.import_module(f"talks.{p.stem}")
        talks[m.TALK["n"]] = m.TALK
        for slug, b in m.BOOKS.items():
            assert slug not in books, f"book {slug} is in two talk files"
            books[slug] = {**b, "talk": m.TALK["n"]}
    return talks, books


CONTENT, BOOKS = load()


# ---- pages --------------------------------------------------------------------

def ul(items):
    return "<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def links(pairs):
    return "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in pairs) + "</ul>"


def book_url(slug):
    return f"{BASE}books/{slug}/"


def wrap(path, title, desc, trail, body):
    """The full page: structured data, then the site's own header and footer."""
    url = SITE + path
    crumbs = [("How we work", "/how-we-work/")] + trail
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    head = DT.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    crumb = " › ".join(['<a href="/">Home</a>'] + [f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]] + [E(crumbs[-1][0])])
    html = wb.page(title, desc, url, f'<p class="crumbs">{crumb}</p>{body}', head)
    h, f = nav.header(), nav.footer()
    html = nav.HEAD_RE.sub(lambda m: h, html, count=1)
    return nav.FOOT_RE.sub(lambda m: f, html, count=1)


def hub():
    secs = ""
    for group, talks in TALKS:
        rows = ""
        for n, title, question in talks:
            slug = CONTENT.get(n, {}).get("slug")
            name = f'<a href="{BASE}{slug}/"><b>{E(title)}</b></a>' if slug else f"<b>{E(title)}</b>"
            rows += f"<tr><td>{n or 'Start'}</td><td>{name}</td><td>{E(question)}</td><td>{'Ready' if slug else 'Coming'}</td></tr>"
        secs += (f"<section><h2>{E(group)}</h2><div class=\"tw\"><table class=\"t\"><tr><th>Talk</th><th>Topic</th>"
                 f"<th>The question it answers</th><th>Page</th></tr>{rows}</table></div></section>")
    shelf = links([(f"Talk {b['talk']}: {b['title']}, {b['author']}", book_url(s)) for s, b in sorted(BOOKS.items(), key=lambda kv: kv[1]["talk"])])
    boxes = box(20, 30, 220, 80, BUTTER, ["How to Learn"], 18) + box(266, 30, 220, 80, BLUE, ["How to Think"], 18)
    boxes += box(512, 30, 220, 80, MINT, ["How to Build"], 18) + box(758, 30, 220, 80, ROSE, ["How to Lead"], 18)
    boxes += arrow("M242,70 H262") + arrow("M488,70 H508") + arrow("M734,70 H754")
    pic = svg(130, "Four groups in order: how to learn, how to think, how to build, how to lead.", boxes)
    body = f"""<p class="eyebrow" style="margin-top:22px">How we work · short talks for teams</p>
<h1>Stay curious. Think big. Be consistent.</h1>
<p class="lede">Short talks that a team gives to itself. One person researches one topic, presents it in 10 to 15 minutes and ends with one thing everyone tries that week.</p>
<div class="tf">{fig(pic, "An opening talk, then four groups.")}
{secs}
<section><h2>How each talk works</h2>
{C.table(["Part", "What happens"], [("Open", "A story or a question"), ("Messages", "Two or three, each with a real example"),
         ("The trap", "How we fall into it, and one way out"), ("My try", "What the speaker did themselves"),
         ("One action", "Something small for everyone this week"), ("Next week", "Two minutes: did we do it?")])}</section>
<section><h2>Book summaries</h2><p>Written in our own words from published summaries and reviews.</p>{shelf}</section>
</div>"""
    return wrap(BASE, "Team talks: learn, think, build, lead",
                "Short team talks on learning, thinking, building products and leading, with practical steps, pictures, traps and book summaries.",
                [("Team talks", BASE)], body)


def paras(items):
    return "".join(f"<p>{E(p)}</p>" for p in items)


def talk(n):
    t = CONTENT[n]
    group = next(g for g, ts in TALKS for num, *_ in ts if num == n)
    path = f"{BASE}{t['slug']}/"
    secs = ""
    for s in t["sections"]:
        secs += (f"<section><h2>{E(s['h'])}</h2>" + (fig(s["draw"](), s["cap"]) if s.get("draw") else "") + paras(s.get("paras", []))
                 + (ul(s["bullets"]) if s.get("bullets") else "") + (C.table(*s["table"]) if s.get("table") else "") + "</section>")
    steps = "<ol>" + "".join(f"<li>{E(x)}</li>" for x in t["steps"]) + "</ol>"
    steps_pic = fig(t["steps_draw"][0](), t["steps_draw"][1]) if t.get("steps_draw") else ""
    example = f"<h3>An example (made up)</h3>{C.table(['Step', 'What happens'], t['example'])}" if t.get("example") else ""
    traps = "".join(f"<h3>{E(name)}</h3>{fig(d(), cap)}<p><b>Way out:</b> {E(out)}</p>" for name, d, cap, out in t["traps"])
    mine = [(f"{b['title']}, {b['author']} (summary)", book_url(s)) for s, b in BOOKS.items() if b["talk"] == n]
    shelf = f"<h3>Book summaries</h3>{links(mine)}" if mine else ""
    label = f"Team talk {n} · {group}" if n else "Team talk · Opening"
    body = f"""<p class="eyebrow" style="margin-top:22px">{E(label)}</p>
<h1>{E(t['title'])}</h1>
<p class="lede">{E(t['lede'])}</p>
<div class="tf">{secs}
<section><h2>The practical approach</h2><h3>{E(t['steps_title'])}</h3>{steps}{steps_pic}{example}</section>
<section><h2>Traps, in pictures</h2>{traps}</section>
<section><h2>One action this week</h2><p>{E(t['action'])}</p></section>
<section><h2>Run the talk</h2>{C.table(["Minutes", "What to do"], t["plan"])}</section>
<section><h2>Research it</h2>{shelf}<h3>Free reading and video</h3>{links(t['free'])}</section>
<section><p><a href="{BASE}">All team talks</a></p></section>
</div>"""
    return wrap(path, t["title"], t["description"], [("Team talks", BASE), (t["title"], path)], body)


def book(slug):
    b = BOOKS[slug]
    talk_slug = CONTENT[b["talk"]]["slug"]
    ideas = "".join(f"<h3>{i}. {E(name)}</h3>{paras(more)}" for i, (name, more) in enumerate(b["ideas"], 1))
    stories = "".join(f"<h3>{E(name)}</h3>{paras(more)}" for name, more in b["stories"])
    swaps = (f"<section><h2>{E(b.get('swaps_title', 'Change the question'))}</h2>{C.table(b.get('swaps_head', ['Instead of asking', 'Ask']), b['swaps'])}"
             "<p class=\"note\">These pairs are our own wording of the ideas.</p></section>") if b.get("swaps") else ""
    inner = f"""<section><h2>Why it matters</h2>{paras(b['why'])}</section>
<section><h2>The ideas</h2>{ideas}</section>
<section><h2>Stories to retell</h2>{stories}</section>
{swaps}
<section><h2>Where to be careful</h2>{ul(b['limits'])}</section>
<section><h2>Try it this week</h2>{ul(b['week'])}</section>
<section><h2>Go further</h2>{links(b['links'])}</section>"""
    path = book_url(slug)
    body = f"""<p class="eyebrow" style="margin-top:22px">Book summary · {minutes(inner)} minute read</p>
<h1>{E(b['title'])}</h1>
<p>{E(b['author'])}</p>
<p class="lede">{E(b['one'])}</p>
<p class="note">Written in our own words from published summaries, interviews and reviews, not from a reading of the full book. It does not replace the book. Check any story or detail in the book before you quote it.</p>
<div class="tf">{inner}
<section><p><a href="{BASE}{talk_slug}/">Back to the talk</a> · <a href="{BASE}">All team talks</a></p></section></div>"""
    return wrap(path, f"{b['title']}: book summary", f"A summary of {b['title']}: the main ideas, stories, limits and what to try this week.",
                [("Team talks", BASE), (b["title"], path)], body)


def words(html):
    return len(re.sub(r"<[^>]+>", " ", html).split())


def minutes(html):
    return max(1, round(words(html) / 200))


def all_pages():
    """URL path -> HTML, for every page this module owns."""
    out = {BASE: hub()}
    out.update({f"{BASE}{t['slug']}/": talk(n) for n, t in CONTENT.items()})
    out.update({book_url(slug): book(slug) for slug in BOOKS})
    return out


def main():
    for path, html in all_pages().items():
        out = ROOT / path.strip("/")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(html)
        print("team talks ->", path)


if __name__ == "__main__":
    main()
