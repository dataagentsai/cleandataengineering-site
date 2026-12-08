"""The FDE T: depth, breadth and mindset by role, at /forward-deployed/t-shape/.

    python3 _guides/fde_t_shape.py      (writes the page with menu and footer already applied)

Agreed with the owner on 8 Dec 2026: draw a T for each FDE role, show a typical data lifecycle with its
touchpoints, and make clear why a developer also wears the analyst, architect and operator hats.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
sys.path.insert(0, str(ROOT / "_site"))
import learn_to_learn as L  # noqa: E402
import nav  # noqa: E402
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, shape, svg, text  # noqa: E402

C, DT, wb, SITE, fig = L.C, L.DT, L.wb, L.SITE, L.fig
URL_PATH = "/forward-deployed/t-shape/"
DATE = "2026-12-08"
TITLE = "The FDE T: depth, breadth and ownership"
DESC = ("What a forward deployed data, ML, BI or software engineer goes deep on and co-owns, drawn as a T for each role, "
        "with a data lifecycle showing every touchpoint.")

# ---- the T for each role ------------------------------------------------------

# slug, name, one line, depth (top to bottom), breadth (title, two short lines), upstream, downstream
ROLES = [
    ("de", "FDE Data Engineer", "Makes the data arrive, correct and affordable, from source to use.",
     ["Source ingestion and APIs", "Batch and streaming", "Data modelling", "Data quality and reconciliation", "Performance tuning", "Serving and data contracts"],
     [("Software", "Git, tests,", "CI/CD"), ("AI", "AI tools,", "AI-ready data"), ("Domain", "what a row", "means"),
      ("People and BA", "discovery,", "scope"), ("Architecture", "whole", "platform"), ("Ops, cost, security", "built in from", "day one")],
     ["Source apps", "and their", "owners"], ["BI, DS, ML,", "AI agents,", "applications"]),
    ("ds", "FDE Data Scientist", "Finds what is true and changes a decision with it.",
     ["Framing the question", "Exploration and statistics", "Experiments", "Causal reasoning", "Forecasting and modelling", "Explaining uncertainty"],
     [("Software", "tested,", "repeatable code"), ("AI", "AI tools,", "model choice"), ("Domain", "what drives", "the business"),
      ("People and BA", "which decision", "changes?"), ("Data engineering", "where data", "comes from"), ("Ops, cost, security", "rerun, privacy,", "run cost")],
     ["Data engineers", "and domain", "experts"], ["Decision", "makers and", "ML engineers"]),
    ("ml", "FDE ML and AI Engineer", "Puts a prediction, retrieval system or agent into real use, safely.",
     ["Features and training", "Retrieval and agents", "Evaluation", "Serving and latency", "Monitoring and drift", "Guardrails and human review"],
     [("Software", "services,", "APIs, tests"), ("Data", "pipelines,", "quality"), ("Domain", "cost of a", "wrong answer"),
      ("People and BA", "agree what", "good means"), ("Architecture", "where it fits", "in their systems"), ("Ops, cost, security", "cost per case,", "access, audit")],
     ["Data engineers,", "data scientists,", "knowledge owners"], ["Applications,", "users and", "reviewers"]),
    ("bi", "FDE BI Engineer", "Gives people numbers they trust and act on.",
     ["Metric definitions", "Semantic layer", "Dashboard design", "Self-service and ask-in-words", "Query performance", "Access and refresh"],
     [("Software", "version control,", "tests"), ("AI", "AI tools,", "checked answers"), ("Domain", "how they run", "the business"),
      ("People and BA", "decisions,", "adoption"), ("Data engineering", "SQL, models,", "lineage"), ("Ops, cost, security", "refresh alerts,", "who sees what")],
     ["Data engineers", "and metric", "owners"], ["Managers, teams", "and their", "decisions"]),
    ("se", "FDE Software Engineer (data and AI)", "Builds the application and integrations that put data and AI into daily work.",
     ["APIs and integration", "Application design", "Identity and access", "Testing and release", "Reliability and scale", "User experience"],
     [("Data", "SQL, models,", "contracts"), ("AI", "models, agents,", "evaluation"), ("Domain", "the work being", "changed"),
      ("People and BA", "watch users,", "scope"), ("Architecture", "their estate,", "your fit"), ("Ops, cost, security", "observe, secure,", "run cost")],
     ["Data and AI", "services,", "system owners"], ["Users,", "support and", "operations"]),
]
FILLS = [BUTTER, BLUE, MINT, ROSE, LAV, BUTTER]


def d_t(name, depth, breadth, up, down):
    b = text(500, 26, "BREADTH: working level, co-owned", 20)
    for i, (title, one, two) in enumerate(breadth):
        x, y = 14 + (i % 3) * 326, 42 + (i // 3) * 92
        b += box(x, y, 320, 86, FILLS[i], ["", ""], 12) + text(x + 160, y + 34, title, 21) + text(x + 160, y + 66, f"{one} {two}", 17)
    b += box(255, 226, 490, 48, "#fff", ["DEPTH: your craft"], 20)
    for i, item in enumerate(depth):
        b += box(255, 280 + i * 56, 490, 50, MINT, [item], 20)
    b += text(114, 340, "Upstream", 20) + box(10, 356, 208, 120, "#fff", up, 18) + arrow("M222,416 H248")
    b += text(886, 340, "Downstream", 20) + box(782, 356, 208, 120, "#fff", down, 18) + arrow("M750,416 H776")
    b += box(14, 628, 972, 88, ROSE, ["MINDSET", "own the result · see end to end · act early · remove risk"], 20)
    label = (f"T shape for {name}. Breadth: " + ", ".join(t for t, _, _ in breadth) + ". Depth: " + ", ".join(depth)
             + ". Upstream: " + " ".join(up) + ". Downstream: " + " ".join(down) + ".")
    return svg(724, label, b)


# before, now, did Agile already say it
CHANGED = [
    ("Long documents first", "Working software early", True),
    ("Handovers between boxes", "Co-own end to end", True),
    ("Delivered to specification", "Used, with a result", True),
    ("One narrow skill", "T: depth and breadth", False),
    ("Ops, cost, security later", "Built in from day one", False),
    ("Business is someone else's", "Know their domain", False),
    ("Software follows rules", "AI in what and how you build", False),
    ("Project ends, lessons stay", "Lessons become product", False),
]


def d_changed():
    b = text(230, 30, "BEFORE", 23) + text(770, 30, "NOW", 23)
    for i, (before, now, agile) in enumerate(CHANGED):
        y = 50 + i * 88
        b += box(10, y, 430, 72, "#fff", [before], 21) + arrow(f"M446,{y + 36} H550")
        b += box(556, y, 434, 72, BLUE if agile else MINT, [now], 21)
    b += box(250, 764, 40, 30, BLUE, [""]) + text(300, 786, "Agile said this first", 19, "start")
    b += box(560, 764, 40, 30, MINT, [""]) + text(610, 786, "added emphasis now", 19, "start")
    return svg(804, "What changed: " + "; ".join(f"{a} becomes {n}" for a, n, _ in CHANGED) + ".", b)


# the formula: role slug to its depth term, then what is added to every role
FULL = {"de": "Full-stack DE", "ds": "Full-stack DS", "ml": "Full-stack ML and AI", "bi": "Full-stack BI", "se": "Full-stack SE"}
SHORT = {"de": "FDE DE", "ds": "FDE DS", "ml": "FDE ML", "bi": "FDE BI", "se": "FDE SE"}


def terms(slug):
    """The added terms. A role's own craft is never listed again."""
    first = {"se": ["Data", "AI"], "ml": ["SE", "Data"]}.get(slug, ["SE", "AI"])
    return first + ["Domain", "BA", "Non-functional", "Ownership"]


def d_formula(slugs):
    b = ""
    for i, slug in enumerate(slugs):
        y = 10 + i * 168
        b += box(10, y, 160, 152, ROSE, [SHORT[slug], "="], 22) + box(184, y, 806, 70, MINT, [FULL[slug]], 25)
        for j, term in enumerate(terms(slug)):
            x, row = 184 + (j % 3) * 270, y + 76 + (j // 3) * 40
            b += box(x, row, 266, 36, [BUTTER, BLUE, LAV][j % 3], [f"+ {term}"], 18)
    label = "; ".join(f"{SHORT[s]} is {FULL[s]} plus " + ", ".join(terms(s)) for s in slugs)
    return svg(10 + len(slugs) * 168, label + ".", b)


def d_dots():
    b = box(300, 10, 400, 70, BUTTER, ["Customer's problem"], 23) + arrow("M500,82 V112")
    b += box(10, 118, 250, 150, "#fff", ["UPSTREAM", "source systems", "and owners"], 20)
    b += box(330, 118, 340, 150, MINT, ["YOU", "depth in one craft", "breadth across the rest"], 21)
    b += box(740, 118, 250, 150, "#fff", ["DOWNSTREAM", "users, reports,", "models, apps"], 20)
    b += arrow("M262,193 H324") + arrow("M672,193 H734")
    b += text(500, 306, "co-owned across the whole flow", 19)
    for i, t in enumerate(["Domain", "Design", "Test", "Ops", "Cost", "Security"]):
        b += box(10 + i * 165, 320, 155, 60, LAV, [t], 20)
    b += arrow("M500,384 V414")
    b += box(200, 420, 600, 78, ROSE, ["RESULT: used, and it changes something"], 22)
    b += box(250, 540, 500, 70, BLUE, ["Lessons become reusable product"], 21) + arrow("M500,500 V534")
    b += arrow("M248,575 H4 V45 H294", True) + text(135, 560, "next customer", 18)
    return svg(620, "The customer's problem leads to you, between upstream sources and downstream users. Domain, design, "
               "test, operations, cost and security are co-owned. The result must be used, and lessons become reusable "
               "product for the next customer.", b)


def d_silo():
    b = text(14, 28, "In a box: finish your part, pass it on", 21, "start")
    for i, s in enumerate(["Analyst", "Architect", "Developer", "Tester", "Ops"]):
        x = 14 + i * 202
        b += box(x, 46, 164, 74, "#fff", [s], 21)
        if i < 4:
            b += shape(f"M{x + 183},36 v94") + arrow(f"M{x + 166},83 H{x + 200}", True)
    b += text(500, 160, "Problems surface late, usually in production", 19)
    b += text(14, 224, "Forward deployed: you carry their questions", 21, "start")
    b += box(370, 350, 260, 100, MINT, ["YOU", "depth in one craft"], 21)
    for x, y, t, fill, path in [
        (10, 245, ["Analyst", "right problem?"], BUTTER, "M372,365 L300,320"),
        (360, 235, ["Architect", "how does it fit?"], BLUE, "M500,348 V325"),
        (710, 245, ["Tester", "how will we know?"], LAV, "M628,365 L706,320"),
        (10, 465, ["Ops", "who sees it fail?"], ROSE, "M372,440 L300,482"),
        (360, 475, ["Security", "who can see this?"], BUTTER, "M500,452 V470"),
        (710, 465, ["FinOps", "what does it cost?"], BLUE, "M628,440 L706,482")]:
        b += box(x, y, 280, 86, fill, t, 20) + arrow(path)
    return svg(570, "Above: analyst, architect, developer, tester and ops separated by walls. Below: one engineer in the "
               "middle asking each of their questions.", b)


def d_systems():
    b = "".join(text(x, 28, t, 21) for x, t in [(130, "Upstream"), (500, "Platform (your depth)"), (870, "Downstream")])
    for i, t in enumerate(["Sales app", "ERP", "Partner files", "Events"]):
        b += box(10, 48 + i * 86, 240, 70, BUTTER, [t], 20) + arrow(f"M254,{83 + i * 86} L336,{140 + i * 50}")
    b += shape("M344,44 H656 V384 H344 Z")
    for i, t in enumerate(["Ingest", "Store raw", "Clean and join", "Model for use", "Serve"]):
        b += box(364, 56 + i * 64, 272, 56, MINT, [t], 20)
    for i, t in enumerate(["Reports", "Data science", "AI agents", "Applications"]):
        b += box(750, 48 + i * 86, 240, 70, LAV, [t], 20) + arrow(f"M660,{140 + i * 50} L744,{83 + i * 86}")
    b += text(500, 424, "Across every box, each with an owner you work with", 20)
    for i, t in enumerate(["Orchestration", "Data quality", "Security", "Catalog and lineage", "Monitoring", "Cost"]):
        b += box(10 + (i % 3) * 330, 442 + (i // 3) * 74, 320, 64, ROSE, [t], 20)
    return svg(590, "Four source systems feed a data platform of ingest, store raw, clean and join, model and serve, which "
               "feeds reports, data science, AI agents and applications. Orchestration, quality, security, catalog, "
               "monitoring and cost run across all of it.", b)


# ---- a typical data lifecycle -------------------------------------------------

# stage, people you meet, systems touched, hat you wear, why you wear it, what goes wrong if you do not
DLC = [
    ("Discover", ["Business users", "Domain experts"], ["Current reports", "Spreadsheets"], "Analyst",
     "You will make a hundred small choices that depend on what the user means.", "A correct pipeline that answers the wrong question."),
    ("Sources", ["Source owners", "DBAs"], ["Apps, ERP", "APIs, files"], "Integrator",
     "Only the person reading the data notices what the source does not promise.", "A source changes a column and your numbers silently go wrong."),
    ("Design", ["Architect", "Security"], ["Platform", "Identity"], "Architect",
     "Your choice of keys, history and layers decides what others can build later.", "Rework when the second use case arrives."),
    ("Build", ["Other developers", "Platform team"], ["Repository", "Pipelines"], "Engineer",
     "This is your depth. Others must be able to read, change and reuse it.", "Code only its author can touch."),
    ("Test", ["Testers", "Business users"], ["CI", "Test data"], "Tester",
     "You know where your logic is fragile better than anyone.", "The business finds the defect before you do."),
    ("Release", ["Release owner", "Approvers"], ["CI/CD", "Environments"], "Release owner",
     "Approvals and access take time, and only you know what the release needs.", "Finished work waits weeks to go live."),
    ("Operate", ["Ops, FinOps", "Support"], ["Monitoring", "Cost reports"], "Operator",
     "Alerts, reruns and cost are decided by how you wrote it.", "A 2 a.m. failure nobody can fix, and a surprise bill."),
    ("Use", ["Users", "BI, DS, ML teams"], ["Dashboards", "Agents, apps"], "Product owner",
     "If nobody uses it, the work has not delivered a result.", "Delivered, signed off and unused."),
]


def d_dlc():
    b = ""
    for i, (stage, people, systems, hat, _, _) in enumerate(DLC):
        x, y = 6 + (i % 4) * 251, 10 + (i // 4) * 340
        b += box(x, y, 236, 62, BLUE, [f"{i + 1}. {stage}"], 22) + box(x, y + 70, 236, 82, BUTTER, people, 18)
        b += box(x, y + 160, 236, 82, "#fff", systems, 18) + box(x, y + 250, 236, 56, MINT, [f"Hat: {hat}"], 17)
        if i % 4 < 3:
            b += arrow(f"M{x + 237},{y + 31} H{x + 249}")
    b += arrow("M877,320 V332 H124 V344")
    b += text(500, 690, "Blue: stage · Yellow: people · White: systems · Green: your hat", 19)
    b += text(500, 726, "What you learn in use goes back to the next discovery", 19)
    return svg(740, "Data lifecycle in eight stages: " + ", ".join(d[0] for d in DLC) + ". Each stage lists the people met, "
               "systems touched and the hat the developer wears, with a loop back from use to discovery.", b)


# ---- tables -------------------------------------------------------------------

NONFUNCTIONAL = [
    ("Does it do the job? (functional)", "Rules, calculations, outputs", "Business user"),
    ("Is it right?", "Checks, reconciliation with a trusted figure", "Quality engineer, data owner"),
    ("Is it on time and fast?", "Freshness target, performance at real volume", "Platform team"),
    ("Does it keep running?", "Monitoring, alerts, safe rerun, runbook", "Ops"),
    ("Who can see it?", "Least access, masked personal data, audit trail", "Security, governance"),
    ("What does it cost?", "Run cost known before release, then watched", "FinOps"),
    ("Can it be changed?", "Tests, readable code, lineage, decisions written down", "Architect, next developer"),
]

SHIFT = [
    ("\"That is not my task.\"", "\"Who covers it, and what do they need from me?\""),
    ("\"The requirement said so.\"", "\"Does this solve the problem you have?\""),
    ("\"It works on my data.\"", "\"It works on your data, at your volume, and we can prove it.\""),
    ("\"Ops will handle it.\"", "\"Here is the alert, the rerun and the runbook.\""),
    ("\"I will raise it when it breaks.\"", "\"This could break. Here is what I suggest we do now.\""),
    ("\"My part is done.\"", "\"Is it being used, and is the result there?\""),
]

DERISK = [
    ("In week one", "Ask for data access, approvals and a sample of real data. These are often the slowest items."),
    ("Before design", "Name every upstream owner and downstream user, and talk to them."),
    ("Early build", "Take one thin slice from source to user, to find integration problems while they are cheap."),
    ("Every week", "Show something working and say plainly what is at risk."),
    ("Before release", "Rehearse a failure, a rerun and a rollback."),
    ("Before leaving", "Their team runs it without you."),
]

CORE = [
    "The role and its limits", "Discovery, including the customer's domain", "Scoping and stakeholders", "Data and system access",
    "End-to-end view: upstream, downstream and integration", "Design, build and test to production", "AI building blocks",
    "Co-own operations, cost and security", "Proof of value", "Handover and exit", "Feeding lessons back to the product",
]

SOURCES = [
    ("Palantir: Dev versus Delta, how its two engineering roles differ", "https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87"),
    ("Palantir: a current forward deployed software engineer posting", "https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0"),
    ("Nabeel Qureshi: reflections on working at Palantir", "https://nabeelqu.substack.com/p/reflections-on-palantir"),
    ("Pragmatic Engineer: forward deployed engineers", "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"),
    ("Silicon Valley Product Group (Marty Cagan): forward deployed engineers", "https://www.svpg.com/forward-deployed-engineers"),
    ("First Round Review: hiring forward deployed engineers", "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"),
    ("The Agile Manifesto principles", "https://agilemanifesto.org/principles.html"),
]


# ---- page ---------------------------------------------------------------------

def section(anchor, title, inner):
    return f'<section id="{anchor}"><h2>{E(title)}</h2>{inner}</section>'


def body():
    jump = " · ".join(f'<a href="#{s}">{E(n)}</a>' for s, n, *_ in ROLES)
    ts = "".join(f'<h3 id="{slug}">{E(name)}</h3>{fig(d_t(name, depth, breadth, up, down), line)}<p><a href="/forward-deployed/streams/{slug}/">The {E(name)} stream in detail</a></p>'
                 for slug, name, line, depth, breadth, up, down in ROLES)
    hats = C.table(["Stage", "Hat you wear", "Why you, as the developer", "If you do not"], [(d[0], d[3], d[4], d[5]) for d in DLC])
    sources = "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in SOURCES) + "</ul>"
    core = "<ol>" + "".join(f"<li>{E(c)}</li>" for c in CORE) + "</ol>"
    return f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · our view</p>
<h1>{E(TITLE)}</h1>
<p class="lede">A forward deployed engineer (FDE) works inside the customer's world, builds there and answers for whether it works. That needs a T: real depth in one craft, working breadth across the rest, and ownership underneath. Someone else may go deeper than you, but you co-own it.</p>
<p><b>Next:</b> <a href="/forward-deployed/training/">the training plan, week by week</a>.</p>
<div class="tf">
{section("changed", "What changed", fig(d_changed(), "Agile gave us several of these habits. The forward deployed role asks one person to hold them all, at the customer."))}
{section("dots", "Connect the dots", fig(d_dots(), "One flow, one owner of the result, many people working with you."))}
{section("box", "From a box to the whole picture", fig(d_silo(), "The other roles still exist. You carry their questions while you build.")
         + C.table(["In a box", "Co-owning"], SHIFT))}
{section("formula", "Each role in one line", fig(d_formula([r[0] for r in ROLES]), "Full-stack means your craft from end to end. Non-functional means operations, cost, security, quality and performance."))}
{section("t", "One T for each role", f"<p>Only the upright changes much. The bar and the mindset stay close to the same.</p><p>{jump}</p>{ts}"
         + "<p>Business analysis is not a separate T here: everyone carries it in the People and BA part of the bar.</p>")}
{section("systems", "Systems and subsystems you touch", "<p>Drawn for a data platform.</p>" + fig(d_systems(), "Integration is where most surprises live, so look there first."))}
{section("lifecycle", "A typical data lifecycle: people, systems and hats", "<p>An example to talk from. Real programmes differ, and stages overlap and repeat.</p>"
         + fig(d_dlc(), "A developer meets many people before and after writing code.") + hats)}
{section("quality", "Working is more than functional", C.table(["Question", "What you build in", "Who may go deeper"], NONFUNCTIONAL))}
{section("derisk", "Remove risk before it arrives", C.table(["When", "What you do"], DERISK))}
{section("core", "What everyone learns", "<p>The common core in eleven points. Each role then adds its own depth.</p>" + core)}
{section("new", "What is new, honestly", '''<p>Much of this is not new. Agile already asked for daily contact with the business, cross-functional teams and working software. T-shaped skill is a long-used idea too.</p>
<p>The forward deployed role, associated with Palantir, moves the builder into the customer's organisation, holds that builder to a result, and aims to feed what is learned back into a product used by many customers. Palantir describes the contrast as product engineers building one capability for many customers, and forward deployed engineers bringing many capabilities to one customer.</p>
<p>Employers use the title loosely. The T and the lifecycle on this page are our way of teaching it, not an industry standard.</p>''')}
{section("sources", "Read further", sources + '<p>Also on this site: the <a href="/forward-deployed/">forward deployed roadmap</a>.</p>')}
</div>"""


def wrap(path, title, desc, trail, inner):
    """A page under /forward-deployed/ with structured data, menu and footer."""
    url = SITE + path
    crumbs = [("Forward deployed", "/forward-deployed/")] + trail
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    head = DT.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    crumb = " › ".join(['<a href="/">Home</a>'] + [f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]] + [E(crumbs[-1][0])])
    html = wb.page(title, desc, url, f'<p class="crumbs">{crumb}</p>{inner}', head)
    h, f = nav.header(), nav.footer()
    html = nav.HEAD_RE.sub(lambda m: h, html, count=1)
    return nav.FOOT_RE.sub(lambda m: f, html, count=1)


def page():
    return wrap(URL_PATH, TITLE, DESC, [("The FDE T", URL_PATH)], body())


def main():
    out = ROOT / URL_PATH.strip("/")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print(out / "index.html")


if __name__ == "__main__":
    main()
