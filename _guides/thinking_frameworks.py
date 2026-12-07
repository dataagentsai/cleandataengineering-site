"""Thinking frameworks: one page at /how-we-work/thinking-frameworks/.

    python3 _guides/thinking_frameworks.py      (then python3 _site/nav.py)

For training a team, linked from the forward deployed engineer roadmap. The owner agreed the eight
on 8 Dec 2026. One picture each, and one running example (a request for a real-time sales dashboard)
so the frameworks can be compared. The example is made up and the page says so. Reuses the drawing
helpers of learn_to_learn.py.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import learn_to_learn as L  # noqa: E402

C, DT, wb, SITE = L.C, L.DT, L.wb, L.SITE
BLUE, MINT, BUTTER, ROSE, LAV = L.BLUE, L.MINT, L.BUTTER, L.ROSE, L.LAV
svg, box, text, arrow, fig = L.svg, L.box, L.text, L.arrow, L.fig
URL_PATH = "/how-we-work/thinking-frameworks/"
DATE = "2026-12-08"
TITLE = "Thinking frameworks for data teams: eight questions, one picture each"
DESC = ("Eight thinking frameworks for data platform decisions, each as one picture on the same example: work backwards, "
        "first principles, trade-offs, second-order effects, one-way doors, bottleneck, pre-mortem and deterministic first.")


# ---- drawings ----------------------------------------------------------------

def d_all():
    cards = [(i, p) for i, p in enumerate(FRAMEWORKS)]
    b = ""
    fills = [BUTTER, BLUE, MINT, ROSE, LAV, BUTTER, BLUE, MINT]
    for i, p in cards:
        x, y = 8 + (i % 4) * 250, 10 + (i // 4) * 108
        b += box(x, y, 234, 90, fills[i], [f"{i + 1}. {p[1]}", p[2]], 15)
    return svg(222, "Eight frameworks and the question each one asks: " + "; ".join(f"{p[1]}: {p[2]}" for p in FRAMEWORKS) + ".", b)


def d_backwards():
    b = box(20, 70, 210, 80, MINT, ["Source", "depot system"])
    b += box(274, 70, 210, 80, BLUE, ["Table", "stock and sales", "per depot, per day"])
    b += box(528, 70, 210, 80, BUTTER, ["Number", "days of stock left"])
    b += box(782, 70, 200, 80, ROSE, ["Decision", "move tyres between", "depots, each morning"])
    b += arrow("M880,60 C860,10 660,10 640,66") + arrow("M628,60 C606,10 406,10 386,66") + arrow("M374,60 C352,10 152,10 132,66")
    b += text(500, 188, "think from right to left, then build from left to right", 17)
    return svg(204, "Working backwards: start from the decision, moving tyres between depots each morning, then the number "
                    "needed, then the table, then the source.", b)


def d_first():
    b = box(20, 100, 250, 80, ROSE, ["\"We need a real-time", "dashboard\""], 17)
    b += arrow("M272,140 L350,140") + text(311, 128, "peel it", 14)
    truths = ["A sale must be recorded at the source", "It must reach the place we query", "It must be added up correctly",
              "Someone must see it before they decide"]
    for i, t in enumerate(truths):
        b += box(356, 14 + i * 66, 420, 52, BLUE, [t], 16)
    b += box(806, 100, 180, 80, MINT, ["\"Real-time\" is", "not on the list"], 16)
    return svg(282, "Peeling a request into what must be true: the sale is recorded, it reaches the query place, it is added "
                    "up correctly, and someone sees it before deciding. Real-time is not one of them.", b)


OPTIONS = [("Nightly batch", 1, 1, 1), ("Every 15 minutes", 2, 2, 2), ("Streaming", 3, 3, 3)]


def d_tradeoff():
    b = ""
    for c, head in enumerate(["How fresh", "What it costs", "Work to run it"]):
        b += text(340 + c * 230, 28, head, 18)
    for r, (name, *scores) in enumerate(OPTIONS):
        y = 48 + r * 62
        b += box(20, y, 200, 46, BUTTER if r == 0 else "#fff", [name], 16)
        for c, score in enumerate(scores):
            for k in range(3):
                fill = [MINT, ROSE, ROSE][c] if k < score else "#fff"
                b += f'<circle cx="{300 + c * 230 + k * 40}" cy="{y + 23}" r="15" fill="{fill}" stroke="#111" stroke-width="1.5"/>'
                if k < score:
                    b += f'<circle cx="{300 + c * 230 + k * 40}" cy="{y + 23}" r="6" fill="#111"/>'
    return svg(236, "Three options compared. Nightly batch is least fresh, cheapest and easiest to run. Every fifteen minutes "
                    "is in the middle. Streaming is freshest, costs most and takes the most work.", b)


def d_second():
    steps = [("We build it", ["numbers refresh", "every minute"], MINT), ("And then?", ["people watch", "every small dip"], BUTTER),
             ("And then?", ["every dip becomes", "a call to the team"], ROSE), ("And then?", ["the team explains", "noise, builds less"], ROSE)]
    b = ""
    for i, (head, lines, fill) in enumerate(steps):
        x = 14 + i * 252
        b += text(x + 105, 26, head, 18) + box(x, 42, 212, 82, fill, lines, 16)
        if i < 3:
            b += arrow(f"M{x + 214},83 L{x + 248},83")
    return svg(140, "A chain of effects: numbers refresh every minute, people watch every dip, each dip becomes a call, "
                    "and the team spends its time explaining noise.", b)


def _door(x, fill, title, items, open_):
    b = f'<rect x="{x}" y="50" width="110" height="190" fill="{fill}" stroke="#111" stroke-width="1.8"/>'
    if open_:
        b += f'<path d="M{x},50 L{x + 54},70 L{x + 54},262 L{x},240 Z" fill="#fff" stroke="#111" stroke-width="1.5"/>'
        b += f'<circle cx="{x + 42}" cy="165" r="5" fill="#111"/>'
    else:
        b += f'<circle cx="{x + 90}" cy="150" r="6" fill="#111"/>'
    b += text(x + 55, 32, title, 18)
    for i, t in enumerate(items):
        b += box(x + 130, 56 + i * 62, 300, 48, "#fff", [t], 15)
    return b


def d_doors():
    b = _door(20, MINT, "Two-way door", ["how often it refreshes", "how the dashboard looks", "how big the compute is"], True)
    b += _door(540, ROSE, "One-way door", ["history you never saved", "what one row means", "names others now depend on"], False)
    b += text(235, 282, "decide today, change later", 17) + text(755, 282, "slow down, write it down", 17)
    return svg(296, "Two doors. Two-way door decisions, such as refresh frequency, layout and compute size, are easy to undo. "
                    "One-way door decisions, such as unsaved history, the grain of a row and names others depend on, are not.", b)


def d_bottleneck():
    b = box(20, 40, 250, 130, "#fff", [], 15)
    b += box(40, 78, 210, 54, ROSE, ["depot export:", "once a night"], 17)
    b += box(368, 40, 250, 130, BLUE, ["Pipeline", "takes 10 minutes"], 17)
    b += box(716, 40, 260, 130, MINT, ["Dashboard", "loads in 5 seconds"], 17)
    b += arrow("M272,105 L364,105") + arrow("M620,105 L712,105")
    b += text(145, 24, "Source", 18) + text(145, 198, "the limit is here", 17)
    b += text(672, 198, "making these faster changes nothing", 17)
    return svg(214, "The source exports once a night, the pipeline takes ten minutes and the dashboard five seconds. "
                    "The limit is the source, so speeding up the rest changes nothing.", b)


PREMORTEM = [("Nobody opens it", "ask who decides what, and when"), ("Numbers differ from finance", "agree definitions, reconcile early"),
             ("It is quietly out of date", "show data age on the screen"), ("The bill surprises us", "estimate run cost before building")]


def d_premortem():
    b = box(20, 8, 960, 44, ROSE, ["Imagine: it is six months from now and the dashboard has failed. Why?"], 17)
    b += text(250, 84, "reason people give", 16) + text(750, 84, "check we add today", 16)
    for i, (why, check) in enumerate(PREMORTEM):
        y = 98 + i * 60
        b += box(60, y, 380, 46, "#fff", [why], 16) + arrow(f"M444,{y + 23} L556,{y + 23}") + box(560, y, 380, 46, MINT, [check], 16)
    return svg(340, "A pre-mortem: imagine the dashboard failed, list why, and turn each reason into a check added today.", b)


def d_deterministic():
    b = box(20, 74, 220, 70, "#fff", ["A step in the work"], 17) + arrow("M242,109 L316,109")
    b += box(320, 66, 260, 86, BUTTER, ["Can a rule do it", "correctly?"], 17)
    b += arrow("M582,90 L668,50") + text(612, 54, "yes", 16)
    b += arrow("M582,128 L668,170") + text(612, 178, "no", 16)
    b += box(672, 14, 308, 68, MINT, ["Code or SQL", "stock totals, low-stock alert"], 16)
    b += box(672, 138, 308, 68, LAV, ["A model, checked by code", "summarise depot managers' notes"], 15)
    return svg(220, "For each step ask whether a rule can do it correctly. If yes, use code or SQL, as for stock totals and "
                    "low-stock alerts. If no, use a model with code checking it, as for summarising managers' notes.", b)


# ---- content ------------------------------------------------------------------

# id, name, question, drawing, caption, on the example, use when, the usual mistake
FRAMEWORKS = [
    ("backwards", "Work backwards", "who decides what?", d_backwards, "Start at the decision, not at the data you happen to have.",
     "The sales head does not want a dashboard. Each morning someone decides which depot to send tyres to, and needs days of stock left per depot.",
     "A request names a solution: a dashboard, a lake, an agent.", "Starting from the source tables and hoping someone finds a use."),
    ("first", "First principles", "what must be true?", d_first, "Strip the request to the facts any design must satisfy.",
     "Nothing here needs data within seconds. It needs correct stock numbers before the morning decision.",
     "A word such as real-time, AI or lakehouse is carrying the design.", "Copying another company's architecture without its reasons."),
    ("tradeoff", "Trade-offs", "what do we give up?", d_tradeoff, "No option wins every column. More filled circles means more of that thing.",
     "A nightly load before the morning decision gives the freshness that is used, at the lowest cost and effort.",
     "Someone says one option is simply better.", "Listing only the benefits of the option you already like."),
    ("second", "Second-order effects", "and then what?", d_second, "The first effect is the one you planned. Keep asking.",
     "Minute-by-minute stock numbers invite people to react to noise, and the data team becomes a help desk.",
     "The change affects what people watch, are paid for or depend on.", "Stopping at the first good effect."),
    ("doors", "One-way doors", "can we change our mind?", d_doors, "The idea of one-way and two-way doors is well known from Amazon.",
     "Refresh frequency can change next month. Yesterday's stock level, if never saved, cannot be recovered, so keep daily snapshots from day one.",
     "A decision is taking too long, or is being made too quickly.", "Weeks of debate on a setting, and ten minutes on the grain of a table."),
    ("bottleneck", "Bottleneck", "what limits the whole?", d_bottleneck, "From Goldratt's theory of constraints: improve the limit first.",
     "The depot system exports once a night. A streaming pipeline after it would deliver last night's data very quickly.",
     "Something is slow, late or expensive.", "Tuning the part you know instead of the part that limits."),
    ("premortem", "Failure first", "why did it fail?", d_premortem, "Called a pre-mortem, a method described by Gary Klein.",
     "Each person writes reasons alone for five minutes, then the team turns the top ones into checks.",
     "Before a build starts, and again before go-live.", "Asking \"any risks?\" in a meeting and taking silence as no."),
    ("deterministic", "Deterministic first", "can plain code do it?", d_deterministic, "A model earns its place only where a rule cannot do the job.",
     "Totals and alerts are SQL. Reading free-text notes about why stock did not move is a fair job for a model.",
     "Someone proposes AI for a step.", "Letting a model produce a number that people will act on."),
]

ANSWER = [("Decision it serves", "Which depot to send tyres to, each morning"),
          ("What we build", "A nightly load that finishes before the morning, with days of stock left per depot"),
          ("What we give up", "Seeing a sale on the screen the same minute"),
          ("Decided carefully", "Keep a daily stock snapshot; one row is one product, at one depot, on one day"),
          ("Decided quickly", "Dashboard layout and compute size"),
          ("Checks from the pre-mortem", "Data age on screen, reconciliation with finance, run cost estimate"),
          ("Where a model is used", "Only to summarise managers' notes, if that is wanted later"),
          ("What would change our mind", "A decision that is taken during the day and depends on the same day's sales")]

SESSION = [("5 minutes", "One person states a real request, in the words it arrived"),
           ("5 minutes", "Everyone writes, alone, the decision it serves"),
           ("30 minutes", "Walk the eight questions in order, one line of answer each"),
           ("10 minutes", "Write what you will build, what you give up and what would change your mind")]

NEXT = [("Learn to learn", "/how-we-work/learn-to-learn/"), ("Critical thinking: how do we know?", "/how-we-work/critical-thinking/"),
        ("Discovery: fail fast", "/learn/technical-anchor/discovery/"), ("Real-time analytics", "/learn/real-time-analytics/"),
        ("Scope by what it will not do", "/concepts/scope-out/"), ("Forward deployed engineer roadmap", "/forward-deployed/")]


def page():
    url = f"{SITE}{URL_PATH}"
    toc = "".join(f'<li><a href="#{p[0]}">{E(p[1])}</a></li>' for p in FRAMEWORKS)
    secs = ""
    for n, (pid, name, q, draw, cap, example, when, mistake) in enumerate(FRAMEWORKS, 1):
        secs += (f'<section id="{pid}"><p class="eyebrow">Framework {n} · {E(name)}</p><h2>{E(q[0].upper() + q[1:])}</h2>{fig(draw(), cap)}'
                 f"<p><b>On our example.</b> {E(example)}</p><p><b>Use it when:</b> {E(when)}<br><b>Usual mistake:</b> {E(mistake)}</p></section>")
    nxt = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in NEXT)
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/how-we-work/">How we work</a> › Thinking frameworks</p>
<p class="eyebrow" style="margin-top:22px">How we work · for teams and forward deployed engineers</p>
<h1>{E(TITLE)}</h1>
<p class="lede">A framework here is only a good question you remember to ask. These eight are shown on one made-up request: the sales head of a tyre company says, "We need a real-time sales dashboard."</p>
<div class="tf">
<section id="all"><p class="eyebrow">The whole set</p><h2>Eight questions</h2>{fig(d_all(), "Ask them in this order on a new request.")}
<nav class="toc"><b>The frameworks</b><ol>{toc}</ol></nav></section>
{secs}
<section id="answer"><p class="eyebrow">Putting it together</p><h2>What we told the sales head</h2>
{C.table(["Item", "Answer"], ANSWER)}</section>
<section id="team"><p class="eyebrow">For team leads</p><h2>A 50-minute team exercise</h2>
{C.table(["Time", "What the team does"], SESSION)}</section>
<section id="next"><p class="eyebrow">Related</p><h2>Where it connects</h2><p>{nxt}</p></section>
</div>"""
    crumbs = [("How we work", f"{SITE}/how-we-work/"), ("Thinking frameworks", url)]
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
    out = ROOT / "how-we-work" / "thinking-frameworks"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("thinking frameworks ->", out / "index.html")


if __name__ == "__main__":
    main()
