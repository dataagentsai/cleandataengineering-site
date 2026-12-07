"""Learn to learn: one page at /how-we-work/learn-to-learn/.

    python3 _guides/learn_to_learn.py      (then python3 _site/nav.py)

For training a team, linked from the forward deployed engineer roadmap. The owner's rule: one picture
is better than many words, so every principle is a drawing with a few sentences under it. Kafka is the
one running example. Reuses de_time.py for CSS and fig().
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import components as C  # noqa: E402
import de_time as DT  # noqa: E402

wb = C.wb
SITE = wb.SITE
URL_PATH = "/how-we-work/learn-to-learn/"
DATE = "2026-12-08"
TITLE = "Learn to learn: how to keep up with technology, and make it stay"
DESC = ("Eleven principles for learning technology when it changes every month, each as one picture: map the family, crosswalk, "
        "choose your depth, look under the hood, study production failures, build a tiny one, simulate, teach, and recall.")

BLUE, MINT, BUTTER, ROSE, LAV = DT.BLUE, DT.MINT, DT.BUTTER, DT.ROSE, DT.LAV
fig = DT.fig
ARROW = ('<defs><marker id="l2a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>')


def svg(h, label, body):
    return f'<svg viewBox="0 0 1000 {h}" role="img" aria-label="{E(label)}">{ARROW}{body}</svg>'


def box(x, y, w, h, fill, lines, size=15, dash=False):
    """A rounded box with its lines of text centred in it."""
    size = round(size * 1.12)
    d = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#111" stroke-width="1.5"'
         + (' stroke-dasharray="6 4"' if dash else "") + "/>")
    lh = size + 6
    top = y + h / 2 - lh * (len(lines) - 1) / 2 + size * 0.35
    for i, t in enumerate(lines):
        d += f'<text x="{x + w / 2}" y="{top + i * lh:.0f}" text-anchor="middle" font-size="{size}">{E(t)}</text>'
    return d


def text(x, y, t, size=15, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{round(size * 1.12)}">{E(t)}</text>'


def arrow(path, dash=False):
    return (f'<path d="{path}" fill="none" stroke="#111" stroke-width="1.5" marker-end="url(#l2a)"'
            + (' stroke-dasharray="6 4"' if dash else "") + "/>")


# ---- drawings ----------------------------------------------------------------

STEPS = [("1", "Place it", "which family?", BUTTER, "map"), ("2", "Understand", "how it works", BLUE, "hood"),
         ("3", "Break it", "what fails", ROSE, "production"), ("4", "Build tiny", "your own", LAV, "build"),
         ("5", "Play", "turn the knobs", MINT, "play"), ("6", "Teach", "someone else", BUTTER, "teach")]


def d_loop():
    b = ""
    for i, (n, a, c, fill, _) in enumerate(STEPS):
        x = 8 + i * 167
        b += box(x, 20, 142, 92, fill, [f"{n}. {a}", c], 17)
        if i < len(STEPS) - 1:
            b += arrow(f"M{x + 143},66 L{x + 164},66")
    b += arrow("M914,114 C900,190 120,190 80,116", dash=True)
    b += text(500, 196, "come back after a day, a week, a month", 16)
    return svg(210, "A loop of six steps: place it in its family, understand how it works, break it, build a tiny one, "
                    "play with it, teach someone else, then come back after a day, a week and a month.", b)


FAMILIES = [("Databases", ["Postgres", "MySQL", "Oracle", "SQL Server"], BLUE),
            ("Streaming logs", ["Kafka", "Kinesis", "Event Hubs", "Pulsar"], MINT),
            ("Table formats", ["Delta Lake", "Iceberg", "Hudi"], BUTTER),
            ("Compute engines", ["Spark", "Flink", "Trino"], ROSE),
            ("Orchestrators", ["Airflow", "Dagster", "Prefect"], LAV)]


def d_map():
    b = box(375, 8, 250, 44, "#fff", ["Data technology"], 18)
    for i, (name, members, fill) in enumerate(FAMILIES):
        x = 12 + i * 198
        b += f'<path d="M500,52 C500,86 {x + 92},60 {x + 92},96" fill="none" stroke="#111" stroke-width="1.4"/>'
        b += box(x, 96, 184, 44, fill, [name], 16)
        for j, m in enumerate(members):
            b += box(x + 22, 154 + j * 38, 140, 30, "#fff", [m], 14)
    b += box(232, 322, 140, 32, MINT, ["a new one"], 14, dash=True)
    b += arrow("M372,336 C420,336 340,290 372,262", dash=True)
    b += text(430, 340, "hang it on a branch you already know", 15, "start")
    return svg(366, "A family tree of data technology with five branches: databases, streaming logs, table formats, "
                    "compute engines and orchestrators. A new technology is hung on a branch you already know.", b)


CROSS = [("The job", "Kafka", "Kinesis", "Event Hubs"),
         ("Split the stream", "partition", "shard", "partition"),
         ("Where am I?", "offset", "sequence number", "offset"),
         ("Share the reading", "consumer group", "KCL application", "consumer group"),
         ("Who runs the brokers?", "you or a vendor", "AWS", "Azure")]


def d_crosswalk():
    b, xs, ws = "", [12, 262, 506, 750], [236, 230, 230, 238]
    fills = ["#fff", MINT, BUTTER, BLUE]
    for r, row in enumerate(CROSS):
        y = 10 + r * 50
        for c, cell in enumerate(row):
            fill = fills[c] if r == 0 else (LAV if c == 0 else "#fff")
            b += box(xs[c], y, ws[c], 40, fill, [cell], 16 if r == 0 or c == 0 else 15)
    return svg(262, "A crosswalk table: the same jobs, splitting the stream, tracking position, sharing the reading and "
                    "running the brokers, under their names in Kafka, Kinesis and Event Hubs.", b)


LEVELS = [("Know", "the name, the family,", "when to use it", "most of them", MINT),
          ("Use", "build something real", "with good defaults", "your daily tools", BLUE),
          ("Open up", "how it stores, moves", "and recovers data", "the few that matter", BUTTER),
          ("Rebuild", "a tiny version", "of your own", "two or three a year", ROSE)]


def d_depth():
    b = ""
    for i, (n, a, c, who, fill) in enumerate(LEVELS):
        x, y = 12 + i * 248, 190 - i * 55
        b += box(x, y, 232, 110, fill, [n, a, c], 15)
        b += text(x + 116, y + 134, who, 16)
    b += arrow("M30,80 C150,20 330,6 520,12")
    b += text(40, 36, "deeper, and fewer", 16, "start")
    return svg(332, "A staircase of four depths: know the name for most technologies, use your daily tools, open up the few "
                    "that matter, and rebuild a tiny version of two or three a year.", b)


KEEP = ["the family map", "the jobs every member does", "what is always true", "the trade-offs", "how it fails", "rough sizes and speeds"]
LOOK = ["syntax", "setting names", "limits and quotas", "prices", "version differences", "menu clicks"]


def d_keep():
    b = '<circle cx="250" cy="190" r="178" fill="#fff4d6" stroke="#111" stroke-width="1.5"/>'
    b += text(250, 52, "Keep in your head", 20)
    for i, t in enumerate(KEEP):
        b += box(130, 70 + i * 43, 240, 34, "#fff", [t], 15)
    b += box(610, 10, 360, 360, BLUE, [], 15)
    b += text(790, 48, "Look it up", 20)
    for i, t in enumerate(LOOK):
        b += box(670, 70 + i * 43, 240, 34, "#fff", [t], 15)
        b += f'<line x1="640" y1="{108 + i * 43}" x2="940" y2="{108 + i * 43}" stroke="#111" stroke-width="1"/>'
    b += arrow("M440,170 L598,170")
    b += arrow("M598,220 L440,220", dash=True)
    b += text(520, 156, "ask when needed", 14)
    b += text(520, 244, "keep only the idea", 14)
    return svg(380, "Two stores. Keep in your head: the family map, the jobs, what is always true, trade-offs, failures and "
                    "rough sizes. Look up: syntax, setting names, limits, prices, versions and menu clicks.", b)


def _log(b_extra=""):
    b = box(10, 92, 140, 56, MINT, ["Producer"], 16) + arrow("M152,120 L218,120")
    b += text(480, 70, "one partition: a file you only add to", 16)
    for i in range(10):
        b += box(224 + i * 52, 96, 48, 48, BUTTER if i < 7 else "#fff", [str(i)], 17)
    b += arrow("M752,120 L810,120", dash=True) + text(900, 126, "new records", 15)
    return b + b_extra


def d_hood():
    x = _log(arrow("M404,210 L404,152") + box(330, 212, 150, 56, BLUE, ["Billing group", "read up to 3"], 14)
             + arrow("M560,210 L560,152") + box(496, 212, 150, 56, LAV, ["Fraud group", "read up to 6"], 14))
    return svg(282, "A producer appends records to a partition numbered 0 to 9. Two consumer groups each keep their own "
                    "position: billing has read up to 3 and fraud up to 6.", x)


FAILS = [("Lag", ["readers fall behind;", "old data is deleted", "before it is read"]),
         ("Hot partition", ["one busy key", "overloads one", "partition"]),
         ("Duplicates", ["a retry or restart", "delivers the same", "record again"]),
         ("Rebalance storm", ["readers keep joining", "and leaving; work", "keeps stopping"]),
         ("Lost copy", ["too few replicas", "in step when a", "broker dies"])]


def d_fails():
    b = ""
    for i, (n, lines) in enumerate(FAILS):
        x = 12 + i * 198
        b += f'<path d="M{x + 92},10 L{x + 122},62 L{x + 62},62 Z" fill="{ROSE}" stroke="#111" stroke-width="1.5"/>'
        b += text(x + 92, 52, "!", 24)
        b += text(x + 92, 90, n, 18)
        b += box(x, 104, 184, 90, "#fff", lines, 14)
    return svg(204, "Five production failures of a streaming log: consumer lag, a hot partition, duplicates, "
                    "rebalance storms and lost copies.", b)


BUILD = [("1", "one file", "append, read by number"), ("2", "positions", "two readers, own offsets"),
         ("3", "partitions", "key picks the file"), ("4", "crash", "kill it, restart, recover"), ("5", "copy", "a follower that catches up")]


def d_build():
    b = ""
    fills = [MINT, BLUE, BUTTER, ROSE, LAV]
    for i, (n, a, c) in enumerate(BUILD):
        x, y = 12 + i * 198, 130 - i * 28
        b += box(x, y, 184, 78, fills[i], [f"{n}. {a}", c], 15)
    b += text(30, 30, "MyKafka, one working step at a time", 18, "start")
    return svg(220, "Building MyKafka in five steps: one append-only file, reader positions, partitions, crash recovery, "
                    "and a follower copy.", b)


def d_play():
    b = box(40, 30, 220, 70, BUTTER, ["1. Predict", "write your guess first"], 16)
    b += box(390, 30, 220, 70, BLUE, ["2. Turn one knob", "only one"], 16)
    b += box(740, 30, 220, 70, MINT, ["3. Run and watch", "numbers, not feelings"], 16)
    b += box(390, 160, 220, 70, ROSE, ["4. Explain the gap", "this is the learning"], 16)
    b += arrow("M262,65 L386,65") + arrow("M612,65 L736,65") + arrow("M850,102 C850,180 720,196 614,196")
    b += arrow("M388,196 C260,196 150,180 150,104", dash=True)
    return svg(244, "A play loop: predict, turn one knob, run and watch, explain the gap between guess and result, and repeat.", b)


def _person(x, y, fill):
    return (f'<circle cx="{x}" cy="{y}" r="22" fill="{fill}" stroke="#111" stroke-width="1.5"/>'
            f'<path d="M{x - 34},{y + 78} q0,-52 34,-52 q34,0 34,52 z" fill="{fill}" stroke="#111" stroke-width="1.5"/>')


def d_teach():
    b = _person(120, 70, BUTTER) + text(120, 180, "you explain", 16)
    for i, f in enumerate([BLUE, MINT, LAV]):
        b += _person(660 + i * 110, 70, f)
    b += text(770, 180, "they ask", 16)
    b += arrow("M180,76 L590,76") + text(385, 62, "one picture, plain words, no jargon", 16)
    b += arrow("M590,128 L180,128", dash=True) + text(385, 154, "the question you cannot answer is your next lesson", 16)
    return svg(196, "You explain with one picture and plain words; their questions show you what to learn next.", b)


RECALL = [("Today", "learn it", 60), ("Next day", "redraw from memory", 250), ("A week", "explain it aloud", 530), ("A month", "use it or teach it", 840)]


def d_recall():
    b = arrow("M30,90 L975,90")
    for i, (when, what, x) in enumerate(RECALL):
        b += f'<circle cx="{x + 40}" cy="90" r="14" fill="{[BUTTER, BLUE, MINT, LAV][i]}" stroke="#111" stroke-width="1.5"/>'
        b += text(x + 40, 54, when, 18) + text(x + 40, 134, what, 15)
    return svg(150, "A timeline: learn today, redraw from memory the next day, explain aloud after a week, use or teach after a month.", b)


def d_coach():
    b = text(20, 28, "Crutch: it stays with the tool", 17, "start")
    b += box(20, 42, 200, 50, "#fff", ["ask for the answer"]) + arrow("M222,67 L290,67")
    b += box(294, 42, 200, 50, "#fff", ["copy it"]) + arrow("M496,67 L564,67")
    b += box(568, 42, 200, 50, ROSE, ["forgotten by Friday"])
    b += text(20, 136, "Coach: it stays with you", 17, "start")
    b += box(20, 150, 200, 50, "#fff", ["try it yourself first"]) + arrow("M222,175 L290,175")
    b += box(294, 150, 200, 50, "#fff", ["ask what you missed"]) + arrow("M496,175 L564,175")
    b += box(568, 150, 200, 50, "#fff", ["ask to be quizzed"]) + arrow("M770,175 L824,175")
    b += box(828, 150, 160, 50, MINT, ["it stays"])
    return svg(214, "Two ways to use an AI assistant. As a crutch: ask, copy, forget. As a coach: try first, ask what you "
                    "missed, ask to be quizzed, and it stays.", b)


# ---- content ------------------------------------------------------------------

# id, principle, drawing, caption, [sentences]
PRINCIPLES = [
    ("map", "Draw the family map before the details", d_map, "Names keep arriving. Families change slowly.",
     ["Keep one mind map of technology families. When something new appears, your first job is only to say which branch it hangs on."]),
    ("crosswalk", "Learn one member well, then crosswalk the rest", d_crosswalk, "Same jobs, different names. Learn the jobs once.",
     ["If you know one relational database well, you already know most of the next one.",
      "Then spend your time on the part that differs, because that is where production surprises come from. PostgreSQL and Oracle both give each reader a consistent view, but PostgreSQL keeps old row versions in the table and has to vacuum them, while Oracle keeps them in undo space."]),
    ("depth", "Choose the depth on purpose", d_depth, "You cannot learn everything deeply, and you do not need to.",
     ["Go deeper when you use it often, when its failure is expensive, and when the idea inside it will outlive the product."]),
    ("keep", "Decide what to keep in your head", d_keep, "Memory is for the things that let you reason. The rest is a search away.",
     ["A test: if you would need it to spot a wrong design in a meeting, keep it. If you only need it while typing, look it up."]),
    ("hood", "Open up the ones that matter", d_hood, "Kafka under the hood: one append-only file, and each reader remembers its own place.",
     ["Ask four things of any data system: how is data written, how is it found again, what happens when a machine dies, and how does it grow.",
      "This one picture explains why many groups can read the same records, and why you can rewind and read them again."]),
    ("production", "Study how it fails in production", d_fails, "A tutorial shows the sunny day. Your job is the other days.",
     ["For every technology, collect its failures: what you see, why it happens, how to detect it early, and how to fix it. Incident reports are the best textbook."]),
    ("build", "Build a tiny one, designed with Claude", d_build, "Small enough to read in one sitting, real enough to break.",
     ["Do this only for what matters: MyKafka, MyDeltaTable, MyClaudeCode, or a very small language model trained on a one-line corpus.",
      "You decide the design and Claude helps you write it. Ask it to explain choices and offer alternatives. If you cannot explain a line, you have not built it yet."]),
    ("play", "Make a simulator and play", d_play, "Guessing first is what turns watching into learning.",
     ["Give the tiny version a few knobs: number of partitions, number of readers, a button that kills a broker.",
      "Predict what happens when you add a fifth reader to four partitions, then run it. In a Kafka consumer group, the fifth one sits idle."]),
    ("teach", "Teach it to others", d_teach, "You find the holes in your understanding when someone else leans on it.",
     ["Give a fifteen-minute talk with one drawing. Write a one-page note. Pair with the newest person in the team."]),
    ("recall", "Recall it, spaced out", d_recall, "The gaps shown are a starting habit, not a law.",
     ["Pulling an idea out of your head strengthens it far more than reading it again. Close the page and redraw the picture."]),
    ("coach", "Use AI as a coach, not a crutch", d_coach, "The effort you skip is the learning you skip.",
     ["AI makes answers cheap, so the value is in judging them. Check what it tells you against the documentation or against your own tiny version."]),
]

NEW_TECH = [("Which family is it?", "A streaming log, a table format, an engine, something else."),
            ("Which member do I already know?", "That one is your starting point for the crosswalk."),
            ("What is truly different?", "Often only one or two ideas. Learn those."),
            ("What did it give up to get that?", "Every gain has a price: cost, speed, safety or simplicity."),
            ("How deep should I go?", "Know, use, open up or rebuild. Write down which, and why.")]

CARD = [("Family and neighbours", "Streaming log. Neighbours: Kinesis, Event Hubs, Pulsar."),
        ("The job, in one sentence", "Keep an ordered record of events that many readers can replay."),
        ("One picture", "The append-only partition with two readers."),
        ("Always true", "Order is kept inside one partition, not across a topic."),
        ("Main trade-off", "More partitions allow more parallel readers, and add files, memory and recovery work."),
        ("How it fails", "Lag, hot partition, duplicates, rebalance storm, lost copy."),
        ("Look up, do not memorise", "Setting names, default values, limits, prices."),
        ("My depth, and why", "Open up and rebuild: we depend on it, and the idea appears in many systems.")]

SESSION = [("Week 1", "Draw the family map together", "One shared mind map, each person owns a branch"),
           ("Week 2", "Crosswalk two members of one family", "A one-page crosswalk with the real differences"),
           ("Week 3", "Open up one technology and collect its failures", "A learning card per person"),
           ("Weeks 4 to 6", "Build the tiny version and a simulator", "Code in git, and a demo where something breaks"),
           ("Week 7", "Teach it back", "A fifteen-minute talk, then redraw from memory")]

NEXT = [("The AI universe: place the new thing", "/learn/ai-universe/"), ("Data platform mind map", "/learn/data-platform-mind-map/"),
        ("Fundamentals: mind-map guides", "/learn/fundamentals/"), ("How Delta Lake works under the hood", "/learn/how-delta-works/"),
        ("Shuffle in motion", "/learn/shuffle-in-motion/"), ("A small language model from scratch", "/learn/small-llm-from-scratch/"),
        ("Simulators", "/simulators/"), ("Thinking frameworks", "/how-we-work/thinking-frameworks/"), ("Critical thinking in data projects", "/how-we-work/critical-thinking/"),
        ("Forward deployed engineer roadmap", "/forward-deployed/")]


def page():
    url = f"{SITE}{URL_PATH}"
    toc = "".join(f'<li><a href="#{i}">{E(p)}</a></li>' for i, p, *_ in PRINCIPLES)
    secs = ""
    for n, (pid, name, draw, cap, says) in enumerate(PRINCIPLES, 1):
        secs += (f'<section id="{pid}"><p class="eyebrow">Principle {n}</p><h2>{E(name)}</h2>{fig(draw(), cap)}'
                 + "".join(f"<p>{E(s)}</p>" for s in says) + "</section>")
    nxt = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in NEXT)
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/how-we-work/">How we work</a> › Learn to learn</p>
<p class="eyebrow" style="margin-top:22px">How we work · for teams and forward deployed engineers</p>
<h1>{E(TITLE)}</h1>
<p class="lede">Tools change every month. How a person learns them well changes very little. Here are eleven principles, one picture each.</p>
<div class="tf">
<section id="loop"><p class="eyebrow">The whole idea</p><h2>One loop</h2>{fig(d_loop(), "Most technologies stop at step 1. The few that matter go all the way round.")}
<nav class="toc"><b>The principles</b><ol>{toc}</ol></nav></section>
{secs}
<section id="new"><p class="eyebrow">Use it on Monday</p><h2>A new technology arrives: five questions</h2>
{C.table(["Ask", "What you are looking for"], NEW_TECH)}</section>
<section id="card"><p class="eyebrow">What to keep</p><h2>The learning card: one page per technology</h2>
<p>Filled in here for Kafka. If it does not fit on one page, you are storing things you could look up.</p>
{C.table(["Box", "Kafka"], CARD)}</section>
<section id="team"><p class="eyebrow">For team leads</p><h2>Run it with a team</h2>
{C.table(["When", "What the team does", "What it leaves behind"], SESSION)}</section>
<section id="fde"><p class="eyebrow">Forward deployed engineering</p><h2>Why this matters in front of a customer</h2>
<p>A forward deployed engineer walks into a technology they did not choose. The family map and the crosswalk let them be useful in the first week, and the production failures let them ask the questions the customer's team respects. See the <a href="/forward-deployed/">forward deployed engineer roadmap</a>.</p></section>
<section id="next"><p class="eyebrow">Related</p><h2>Where it connects</h2><p>{nxt}</p></section>
</div>"""
    crumbs = [("How we work", f"{SITE}/how-we-work/"), ("Learn to learn", url)]
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    og = ('<meta property="og:type" content="article"><meta property="og:site_name" content="Clean Data Engineering">'
          f'<meta property="og:image" content="{SITE}/assets/og-card.png"><meta name="twitter:card" content="summary_large_image">')
    head = DT.CSS + og + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(TITLE, DESC, url, body, head)


def main():
    out = ROOT / "how-we-work" / "learn-to-learn"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("learn to learn ->", out / "index.html")


if __name__ == "__main__":
    main()
