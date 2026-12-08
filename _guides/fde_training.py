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
    ("Weeks 3-6", "FDE core", "Everyone together", BLUE),
    ("Weeks 7-10", "Stream depth", "One stream each", MINT),
    ("Weeks 11-12", "Shared case", "Mixed teams across streams", ROSE),
]

FOUNDATIONS = [("Week 1", ["SQL", "Python", "Git and testing"]), ("Week 2", ["Cloud basics", "Data platform basics", "Working with AI coding tools"])]
CORE_WEEKS = [("Week 3", "Role and customer", F.CORE[0:3]), ("Week 4", "Data and the whole flow", F.CORE[3:5]),
              ("Week 5", "Build with AI", F.CORE[5:7]), ("Week 6", "Run, prove, hand over", F.CORE[7:11])]
CASE = [("Week 11", ["Discovery and scope", "Data foundation", "Measures and analysis"]),
        ("Week 12", ["Application and AI solution", "Operate, cost and secure", "Adoption and handover"])]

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
            ("Explain and predict", ["Causal reasoning", "Forecasting and modelling"]),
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
}


def d_weeks():
    b = ""
    for i, (weeks, name, who, fill) in enumerate(PHASES):
        y = 10 + i * 140
        b += box(10, y, 240, 112, fill, [weeks], 26) + box(266, y, 724, 112, "#fff", [name, who], 25)
        if i < 3:
            b += arrow(f"M130,{y + 114} V{y + 136}")
    return svg(550, "Twelve weeks: " + "; ".join(f"{w}: {n}, {who}" for w, n, who, _ in PHASES) + ".", b)


def d_map():
    b = box(150, 10, 700, 76, BUTTER, ["Foundations (if needed)"], 24) + arrow("M500,90 V116")
    b += box(150, 122, 700, 90, BLUE, ["FDE core: 11 points", "everyone"], 24) + arrow("M500,216 V252")
    b += text(500, 280, "choose one stream", 21)
    for i, (t, fill) in enumerate([("DE", MINT), ("DS", LAV), ("ML / AI", MINT), ("BI", LAV), ("SE", MINT)]):
        b += box(10 + i * 198, 296, 188, 96, fill, [t], 25) + arrow(f"M{104 + i * 198},394 V430")
    b += box(150, 436, 700, 90, ROSE, ["Shared case", "all streams, one customer problem"], 23)
    return svg(536, "Foundations, then the FDE core for everyone, then one of five streams (DE, DS, ML and AI, BI, SE), "
               "then a shared case for all streams.", b)


def d_stream(name, weeks):
    b = ""
    for i, (title, topics) in enumerate(weeks):
        y = 10 + i * 130
        b += box(10, y, 240, 108, MINT, [f"Week {i + 7}", title], 24) + box(266, y, 724, 108, "#fff", topics, 23)
        if i < 3:
            b += arrow(f"M130,{y + 110} V{y + 126}")
    return svg(510, f"{name} stream, weeks 7 to 10: " + "; ".join(f"{t}: {', '.join(x)}" for t, x in weeks) + ".", b)


def stream_url(slug):
    return f"/forward-deployed/streams/{slug}/"


def lis(items):
    return "<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def links(pairs):
    return "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in pairs) + "</ul>"


def weeks_table(rows):
    return C.table(["Week", "Contents"], [(w, "; ".join(t)) for w, t in rows])


def summary():
    streams = links([(f"{name}: {line}", stream_url(slug)) for slug, name, line, *_ in F.ROLES])
    core = C.table(["Week", "Theme", "Core points"], [(w, theme, "; ".join(points)) for w, theme, points in CORE_WEEKS])
    body = f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · training · executive summary</p>
<h1>FDE training in 12 weeks</h1>
<p class="lede">One common core, one stream of depth, one shared case. Planned as part-time learning of about 8 to 10 hours a week. The weeks are a proposal to adjust to the group, not a tested standard.</p>
<p>Start with <a href="{F.URL_PATH}">what changed and the FDE T</a>.</p>
<div class="tf">
{F.section("weeks", "The weeks", fig(d_weeks(), "Foundations can be skipped by those who pass an entry check, which makes it 10 weeks."))}
{F.section("map", "The shape", fig(d_map(), "Everyone shares the start and the end. Depth differs in the middle."))}
{F.section("foundations", "Weeks 1-2: foundations", weeks_table(FOUNDATIONS))}
{F.section("core", "Weeks 3-6: FDE core", core)}
{F.section("streams", "Weeks 7-10: streams", streams)}
{F.section("case", "Weeks 11-12: shared case", weeks_table(CASE))}
<p>Twelve weeks starts the journey. The <a href="/forward-deployed/">forward deployed roadmap</a> covers the longer growth that follows.</p>
</div>"""
    return F.wrap(BASE, "FDE training in 12 weeks", "An executive summary of forward deployed engineer training: foundations, a common core, "
                  "five streams and a shared case, week by week.", [("Training", BASE)], body)


def stream(role):
    slug, name, line, depth, breadth, up, down = role
    weeks, more = STREAMS[slug]
    others = links([(n, stream_url(s)) for s, n, *_ in F.ROLES if s != slug])
    co_own = C.table(["Area", "What you co-own"], [(t, f"{a} {b}") for t, a, b in breadth])
    body = f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · stream</p>
<h1>{E(name)}</h1>
<p class="lede">{E(line)}</p>
<p><a href="{BASE}">Back to the 12-week summary</a></p>
<div class="tf">
{F.section("formula", "In one line", fig(F.d_formula([slug]), "Your craft end to end, plus what every forward deployed role carries."))}
{F.section("t", "Your T", fig(F.d_t(name, depth, breadth, up, down), line))}
{F.section("weeks", "Your four weeks of depth", fig(d_stream(name, weeks), "Weeks 7 to 10 of the programme."))}
{F.section("breadth", "What you also carry", co_own)}
{F.section("flow", "Who you work between", "<h3>Upstream</h3>" + lis([" ".join(up)]) + "<h3>Downstream</h3>" + lis([" ".join(down)]))}
{F.section("more", "Learn more on this site", links(more))}
{F.section("others", "Other streams", others)}
</div>"""
    path = stream_url(slug)
    return F.wrap(path, f"{name}: stream", f"{line} The depth, the four stream weeks and what this forward deployed role co-owns.",
                  [("Training", BASE), (name, path)], body)


def all_pages():
    return {BASE: summary(), **{stream_url(r[0]): stream(r) for r in F.ROLES}}


def main():
    for path, html in all_pages().items():
        out = ROOT / path.strip("/")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(html)
        print(path)


if __name__ == "__main__":
    main()
