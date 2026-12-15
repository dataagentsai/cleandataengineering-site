"""FDE training: the executive summary with weeks, and one page per stream.

    python3 _guides/fde_training.py      (writes /forward-deployed/training/ and /forward-deployed/streams/<slug>/)

Table of contents only, no exercises (the owner's call, 8 Dec 2026). The weeks are our proposal.
"""
from html import escape as E

import fde_t_shape as F
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, svg, text

C, fig, ROOT = F.C, F.fig, F.ROOT
BASE = "/forward-deployed/training/"

# weeks, name, who, colour, drawing lines
PHASES = [
    ("Weeks 1-2", "Foundations", "Only those who need them", BUTTER),
    ("Weeks 3-7", "FDE core", "Everyone together", BLUE),
    ("Weeks 8-11", "Stream depth", "One stream each", MINT),
    ("Week 12", "Shared case", "Mixed teams across streams", ROSE),
]

# one row per week: the subject it counts towards, and the colour
WEEKS = [
    ("Software engineering", BUTTER), ("AI engineering", LAV), ("BA and domain", ROSE), ("Data, end to end", MINT),
    ("Software engineering", BUTTER), ("AI engineering", LAV), ("Run, prove, hand over", BLUE),
    ("Your stream", MINT), ("Your stream", MINT), ("Your stream", MINT), ("Your stream", MINT), ("Shared case", ROSE),
]


# the customer-facing group: one skill a week, weeks 2 to 9, awareness for everyone (name, short, question, link)
CUSTOMER = [
    ("Know the customer's business", "Their business", "How do they make money?", "/how-we-work/talks/product-thinking/"),
    ("Discovery calls", "Discovery", "What hurts, and who decides?", "/how-we-work/talks/selling-and-money/"),
    ("Qualify", "Qualify", "Is it worth pursuing?", None),
    ("Demo and story", "Demo and story", "Can they see it working?", "/how-we-work/talks/effective-communicator/"),
    ("Pilot or proof of concept", "Pilot", "What proves it, by when?", "/how-we-work/talks/test-before-you-build/"),
    ("Proposal, estimate and price", "Proposal", "What are we promising?", "/how-we-work/estimation/"),
    ("Objections and negotiation", "Objections", "What is the real worry?", None),
    ("Land and expand", "Expand", "Who uses it next?", None),
]

# a pre-sales stream, kept outside F.ROLES so the T-shape page is unchanged (same shape as F.ROLES entries)
PRESALES = ("presales", "FDE Solutions Engineer (pre-sales)",
            "Shows a customer what is possible, scopes it honestly, and hands the team that will build it a plan it can deliver.",
            ["Discovery and qualification", "Demos and storytelling", "Solution design for a bid", "Bids and RFPs", "Estimates and pilots", "Handover to delivery"],
            [("Software", "working demos,", "not slides"), ("Data and AI", "what is feasible,", "with which data"), ("Domain", "their industry,", "their words"),
             ("People and BA", "buyers,", "champions"), ("Architecture", "fit with their", "estate"), ("Ops, cost, security", "run cost,", "risk answers")],
            ["Account owner,", "sales and", "the customer"], ["Delivery team", "and customer", "success"])
F.FULL["presales"] = "Full-stack pre-sales"
F.SHORT["presales"] = "Pre-sales"
ALL_ROLES = list(F.ROLES) + [PRESALES]


def by_subject():
    """Subject, number of weeks, which weeks, colour: counted from WEEKS."""
    names = list(dict.fromkeys(n for n, _ in WEEKS))
    return [(n, len(w), w, next(f for m, f in WEEKS if m == n))
            for n in names for w in [[i + 1 for i, (m, _) in enumerate(WEEKS) if m == n]]]


FOUNDATIONS = [("Week 1: software engineering", ["Python", "SQL", "Git and testing"]),
               ("Week 2: AI engineering", ["How models work", "Working with AI coding tools", "Cloud and data platform basics"])]
CORE_WEEKS = [("Week 3", "BA and domain", F.CORE[0:3]), ("Week 4", "Data, end to end", F.CORE[3:5]),
              ("Week 5", "Software engineering", F.CORE[5:6]), ("Week 6", "AI engineering", F.CORE[6:7]),
              ("Week 7", "Run, prove, hand over", F.CORE[7:11])]
CASE = [("Week 12", ["Discovery and scope", "Data, application and AI solution", "Operate, cost and secure", "Adoption and handover"])]

# slug: four weeks of (title, topics), then links into the rest of the site
STREAMS = {
    "de": ([("Get the data", ["Source systems and ingestion", "Batch and streaming pipelines"]),
            ("Shape the data", ["Data modelling", "Spark and performance"]),
            ("Trust the data", ["Data quality and reconciliation", "Governance, access and lineage"]),
            ("Run the data", ["Orchestration, deployment and monitoring", "Cost control and data contracts"])],
           [("Data engineering", "/data-engineering/"), ("Data systems, end to end", "/learn/data-systems/"), ("Medallion architecture", "/learn/medallion-architecture/"),
            ("Streaming", "/learn/streaming/"), ("Gold data modelling", "/learn/gold-data-modelling/"), ("Shift left", "/learn/shift-left/")]),
    "ds": ([("Frame", ["Business question to hypothesis", "Exploratory analysis"]),
            ("Reason", ["Statistics for decisions", "Experiments and A/B tests"]),
            ("Predict", ["Causal reasoning", "Forecasting and modelling"]),
            ("Decide", ["Explaining uncertainty", "Results that change a decision"])],
           [("Fundamentals", "/learn/fundamentals/"), ("Learning path: ML engineering", "/paths/ml-engineering/"), ("Critical thinking in data projects", "/how-we-work/critical-thinking/")]),
    "ml": ([("Choose", ["Rules, machine learning or generative AI", "Features and training"]),
            ("Build", ["Retrieval", "Agents and tools"]),
            ("Prove", ["Evaluation", "Guardrails, safety and human review"]),
            ("Run", ["Serving, latency and cost", "Monitoring and drift"])],
           [("Learning path: AI engineering", "/paths/ai-engineering/"), ("Agent harness: intro course", "/learn/agent-harness-intro/"), ("Eval harness", "/learn/eval-harness/"),
            ("Agent guardrails", "/learn/agent-guardrails/"), ("Responsible AI", "/learn/responsible-ai/")]),
    "bi": ([("Understand", ["Decisions people need to make", "Existing reports and their hidden rules"]),
            ("Define", ["Metric definitions", "Semantic layer"]),
            ("Show", ["Dashboard design", "Self-service and asking in plain words"]),
            ("Run", ["Performance, access and refresh", "Measuring use and retiring reports"])],
           [("Metric views", "/learn/metric-views/"), ("Power BI and Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"), ("Gold data modelling", "/learn/gold-data-modelling/")]),
    "se": ([("Design", ["Application design", "APIs and integration with their systems"]),
            ("Secure", ["Identity and access", "Calling models and data services safely"]),
            ("Ship", ["Testing strategy", "CI/CD and release"]),
            ("Run", ["Reliability, scale and observability", "User experience and adoption"])],
           [("Learning path: software engineering", "/paths/software-engineering/"), ("Technical anchor", "/learn/technical-anchor/"), ("Agent harness: intro course", "/learn/agent-harness-intro/")]),
    "presales": ([("Understand", ["Customer business and buying process", "Discovery calls and qualification"]),
                  ("Show", ["Demos and storytelling", "Solution design for a bid"]),
                  ("Win", ["Bids, RFPs and security questionnaires", "Estimates, pricing and pilots"]),
                  ("Hand over", ["Objections and negotiation", "Handover to delivery and expansion"])],
                 [("Selling and money basics", "/how-we-work/talks/selling-and-money/"), ("Product thinking", "/how-we-work/talks/product-thinking/"),
                  ("Estimation mistakes in data projects", "/how-we-work/estimation/"), ("Business analysis", "/how-we-work/#ba"),
                  ("Effective communicator", "/how-we-work/talks/effective-communicator/"), ("Startup culture", "/how-we-work/startup-culture/")]),
}


def d_subjects():
    rows = by_subject()
    b = text(500, 32, "Weeks per subject (12 in total)", 28)
    for i, (name, n, weeks, fill) in enumerate(rows):
        y = 52 + i * 86
        b += box(6, y, 400, 74, "#fff", [name], 26) + box(420, y, n * 105, 74, fill, [str(n)], 30)
        which = f"week {weeks[0]}" if n == 1 else (f"weeks {weeks[0]}-{weeks[-1]}" if weeks[-1] - weeks[0] == n - 1 else "weeks " + ", ".join(map(str, weeks)))
        b += text(994, y + 47, which, 23, "end")
    return svg(52 + len(rows) * 86, "Weeks per subject: " + "; ".join(f"{n}: {c}" for n, c, _, _ in rows) + ".", b)


def d_weeks():
    b = ""
    for i, (name, fill) in enumerate(WEEKS):
        y = 6 + i * 74
        b += box(6, y, 200, 66, "#fff", [f"Week {i + 1}"], 26) + box(216, y, 476, 66, fill, [name], 27)
    b += box(704, 80, 150, 584, ROSE, ["Customer-", "facing", "group", "weeks", "2 to 9"], 22)
    b += box(868, 154, 126, 584, BUTTER, ["Thinking", "group", "weeks", "3 to 10"], 22)
    return svg(896, "Twelve weeks: " + "; ".join(f"week {i + 1}: {n}" for i, (n, _) in enumerate(WEEKS)) + ". The customer-facing group runs from week 2 to week 9, and the thinking group from week 3 to week 10.", b)


def d_map():
    b = box(150, 6, 700, 86, BUTTER, ["Foundations"], 30) + arrow("M500,96 V120")
    b += box(150, 128, 700, 86, BLUE, ["FDE core"], 30) + arrow("M500,218 V244")
    for i, (t, fill) in enumerate([("DE", MINT), ("DS", LAV), ("ML · AI", MINT), ("BI", LAV), ("SE", MINT), ("Pre-sales", ROSE)]):
        b += box(6 + i * 166, 252, 158, 110, fill, [t], 28) + arrow(f"M{85 + i * 166},366 V396")
    b += box(150, 404, 700, 86, ROSE, ["Shared case"], 30)
    b += F.thinking_band(500)
    return svg(672, "Foundations, then the FDE core, then one of six streams (DE, DS, ML, BI, SE, pre-sales), then a shared case, "
               "with the thinking group throughout and the customer-facing group in weeks 2 to 9.", b)


def d_customer():
    b = ""
    for i, (name, _, question, _) in enumerate(CUSTOMER):
        y = 6 + i * 90
        b += box(6, y, 470, 78, ROSE, [name], 27) + box(524, y, 470, 78, "#fff", [question], 27)
        b += arrow(f"M480,{y + 39} H518")
    return svg(len(CUSTOMER) * 90 + 6, "Customer-facing group: " + "; ".join(f"{n}: {q}" for n, _, q, _ in CUSTOMER) + ".", b)


def d_roles():
    """Who does what from first call to renewal: sales, pre-sales, FDE, customer success."""
    cols = [("Sales", "Owns the deal", ROSE), ("Pre-sales", "Shows and scopes", LAV), ("FDE", "Builds and runs it", MINT), ("Customer success", "Keeps it used", BLUE)]
    b = ""
    for i, (n, line, fill) in enumerate(cols):
        x = 6 + i * 254
        b += box(x, 6, 226, 84, fill, [n], 21) + box(x, 98, 226, 84, "#fff", [line], 21)
        if i < 3:
            b += arrow(f"M{x + 228},48 H{x + 252}")
    b += box(6, 196, 988, 72, BUTTER, ["An FDE joins the whole line, but does not own the price or the contract"], 25)
    return svg(276, "Four roles from first call to renewal: sales owns the deal, pre-sales shows and scopes it, the FDE builds and runs it, customer success keeps it used. "
               "An FDE joins the whole line but does not own the price or the contract.", b)


def d_stream(name, weeks):
    b = ""
    for i, (title, _) in enumerate(weeks):
        x = 6 + i * 250
        b += box(x, 6, 232, 90, MINT, [f"Week {i + 8}"], 29) + box(x, 104, 232, 110, "#fff", title.split(" and "), 24)
        if i < 3:
            b += arrow(f"M{x + 234},51 H{x + 248}")
    return svg(220, f"{name} stream, weeks 8 to 11: " + "; ".join(f"{t}: {', '.join(x)}" for t, x in weeks) + ".", b)


def stream_url(slug):
    return f"/forward-deployed/streams/{slug}/"


def lis(items):
    return "<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def links(pairs):
    return "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in pairs) + "</ul>"


def weeks_table(rows):
    return C.table(["Week", "Contents"], [(w, "; ".join(t)) for w, t in rows])


def summary():
    streams = links([(f"{name}: {line}", stream_url(slug)) for slug, name, line, *_ in ALL_ROLES])
    core = C.table(["Week", "Theme", "Core points"], [(w, theme, "; ".join(points)) for w, theme, points in CORE_WEEKS])
    body = f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · training · executive summary</p>
<h1>FDE training in 12 weeks</h1>
<p class="lede">One common core, one stream of depth, one shared case, with a thinking group and a customer-facing group alongside. Planned as part-time learning of about 8 to 10 hours a week. It is a start towards the role, not a finished FDE: employers usually ask for some years of experience. The weeks are a proposal to adjust to the group.</p>
<p>Start with <a href="{F.URL_PATH}">what changed and the FDE T</a>, then see <a href="/forward-deployed/industry/">what the industry says</a>.</p>
<div class="tf">
{F.section("subjects", "How many weeks on what", fig(d_subjects(), "Software and AI engineering get two weeks each, and run through the streams too."))}
{F.section("weeks", "Week by week", fig(d_weeks(), "Pass the entry check and skip weeks 1 and 2, which makes it 10 weeks."))}
{F.section("map", "The shape", fig(d_map(), "Everyone shares the start and the end. Depth differs in the middle."))}
{F.section("thinking", "The thinking group", fig(F.d_thinking(), "One skill a week, from week 3 to week 10.") + C.table(["Week", "Skill"], [(f"Week {i + 3}", t[0]) for i, t in enumerate(F.THINKING)]))}
{F.section("customer", "The customer-facing group", fig(d_customer(), "One skill a week, from week 2 to week 9. Awareness for everyone.") + C.table(["Week", "Skill"], [(f"Week {i + 2}", t[0]) for i, t in enumerate(CUSTOMER)]) + '<p><a href="/forward-deployed/customer-facing/">Sales, pre-sales and the FDE</a>: what each skill covers and where an FDE stops.</p>')}
{F.section("foundations", "Weeks 1-2: foundations", weeks_table(FOUNDATIONS))}
{F.section("core", "Weeks 3-7: FDE core", core)}
{F.section("streams", "Weeks 8-11: streams", streams)}
{F.section("case", "Week 12: shared case", weeks_table(CASE))}
<p>Twelve weeks starts the journey. The <a href="/forward-deployed/">forward deployed roadmap</a> covers the longer growth that follows.</p>
</div>"""
    return F.wrap(BASE, "FDE training in 12 weeks", "An executive summary of forward deployed engineer training: foundations, a common core, "
                  "five streams and a shared case, week by week.", [("Training", BASE)], body)


CUSTOMER_PATH = "/forward-deployed/customer-facing/"

# skill, what it covers, where an FDE stops
CUSTOMER_COVERS = [
    ("Know the customer's business", "How they make money, who buys, and how they buy.", "Learn it. Do not guess their numbers."),
    ("Discovery calls", "Questions that find the pain, its cost and who decides.", "Listen first. Do not pitch in the first call."),
    ("Qualify", "Fit, budget, timing and risk: whether to pursue, and when to walk away.", "Say no early. It is a service to both sides."),
    ("Demo and story", "Show a working slice and tell the before and after in their words.", "Show what works. Do not demo what does not exist."),
    ("Pilot or proof of concept", "A time-boxed trial with success criteria and an exit.", "Agree what 'proved' means before you start."),
    ("Proposal, estimate and price", "Scope, assumptions, an honest estimate, and how work is paid for.", "Give the estimate. The commercial owner sets the price."),
    ("Objections and negotiation", "Security, cost, 'we will build it ourselves', competitors: find the real worry.", "Answer with facts. Do not promise to win a point."),
    ("Land and expand", "Adoption, reviews, renewal, and feeding lessons back to the product.", "Report what you see. Do not sell beyond the need."),
]


def customer_page():
    covers = C.table(["Skill", "What it covers", "Where an FDE stops"], CUSTOMER_COVERS)
    links_ = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, _, _, u in CUSTOMER if u)
    body = f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · customer-facing</p>
<h1>Sales, pre-sales and the forward deployed engineer</h1>
<p class="lede">A forward deployed engineer sits with the customer, so they are part of the sale whether or not it is in their title. This page adds the customer-facing skills to the training: eight skills for everyone, and a pre-sales stream for those who want to go deeper.</p>
<p><a href="{BASE}">Back to the 12-week summary</a> · <a href="{stream_url('presales')}">The pre-sales stream</a></p>
<div class="tf">
{F.section("roles", "Who does what", fig(d_roles(), "Four roles from first call to renewal. The FDE joins the whole line.") + "<p>In a small company one person may hold several of these roles. In a large one they are separate teams. Either way, an FDE who understands the others works better with them.</p>")}
{F.section("group", "The customer-facing group", fig(d_customer(), "One skill a week, from week 2 to week 9.") + "<p>Awareness for everyone: you learn what each skill is, why it matters, and how to work with the people who do it. You practise in the shared case in week 12. Pre-sales engineers go further in their own stream.</p>")}
{F.section("covers", "What each skill covers, and where an FDE stops", covers + "<p>The right-hand column matters. A forward deployed engineer who over-promises to win a point creates a delivery problem for themselves. Scope what you can deliver, and hand price and contract to the people who own them.</p>")}
{F.section("stream", "Going deeper: the pre-sales stream", f'<p>For people who want pre-sales as their craft. Four weeks in the stream, weeks 8 to 11: understand, show, win, hand over. <a href="{stream_url("presales")}">See the stream</a>.</p>')}
{F.section("read", "Read more on this site", "<p>" + links_ + ' · <a href="/how-we-work/startup-culture/">Startup culture</a></p>')}
</div>"""
    return F.wrap(CUSTOMER_PATH, "Sales, pre-sales and the forward deployed engineer",
                  "Customer-facing skills for forward deployed engineers: discovery, qualifying, demos, pilots, proposals, objections and expansion, plus a pre-sales stream.",
                  [("Customer-facing", CUSTOMER_PATH)], body)


def stream(role):
    slug, name, line, depth, breadth, up, down = role
    weeks, more = STREAMS[slug]
    others = links([(n, stream_url(s)) for s, n, *_ in ALL_ROLES if s != slug])
    co_own = C.table(["Area", "What you co-own"], [(t, f"{a} {b}") for t, a, b in breadth])
    body = f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · stream</p>
<h1>{E(name)}</h1>
<p class="lede">{E(line)}</p>
<p><a href="{BASE}">Back to the 12-week summary</a></p>
<div class="tf">
{F.section("formula", "In one line", fig(F.d_formula([slug]), "Your craft end to end, plus what every forward deployed role carries."))}
{F.section("t", "Your T", fig(F.d_t(name, depth, breadth, up, down), line))}
{F.section("weeks", "Your four weeks of depth", fig(d_stream(name, weeks), "Weeks 8 to 11.") + C.table(["Week", "Contents"], [(f"Week {i + 8}: {t}", "; ".join(x)) for i, (t, x) in enumerate(weeks)]))}
{F.section("breadth", "What you also carry", co_own)}
{F.section("flow", "Who you work between", "<h3>Upstream</h3>" + lis([" ".join(up)]) + "<h3>Downstream</h3>" + lis([" ".join(down)]))}
{F.section("more", "Learn more on this site", links(more))}
{F.section("others", "Other streams", others)}
</div>"""
    path = stream_url(slug)
    return F.wrap(path, f"{name}: stream", f"{line} The depth, the four stream weeks and what this forward deployed role co-owns.",
                  [("Training", BASE), (name, path)], body)


def all_pages():
    return {BASE: summary(), CUSTOMER_PATH: customer_page(), **{stream_url(r[0]): stream(r) for r in ALL_ROLES}}


def main():
    for path, html in all_pages().items():
        out = ROOT / path.strip("/")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(html)
        print(path)


if __name__ == "__main__":
    main()
