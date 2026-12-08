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
     [("Software", "Git, tests,", "CI/CD"), ("AI Engineering", "AI tools,", "AI-ready data"), ("Domain", "what a row", "means"),
      ("People and BA", "discovery,", "scope"), ("Architecture", "whole", "platform"), ("Ops, cost, security", "built in from", "day one")],
     ["Source apps", "and their", "owners"], ["BI, DS, ML,", "AI agents,", "applications"]),
    ("ds", "FDE Data Scientist", "Finds what is true and changes a decision with it.",
     ["Framing the question", "Exploration and statistics", "Experiments", "Causal reasoning", "Forecasting and modelling", "Explaining uncertainty"],
     [("Software", "tested,", "repeatable code"), ("AI Engineering", "AI tools,", "model choice"), ("Domain", "what drives", "the business"),
      ("People and BA", "which decision", "changes?"), ("Data engineering", "where data", "comes from"), ("Ops, cost, security", "rerun, privacy,", "run cost")],
     ["Data engineers", "and domain", "experts"], ["Decision", "makers and", "ML engineers"]),
    ("ml", "FDE ML and AI Engineer", "Puts a prediction, retrieval system or agent into real use, safely.",
     ["Features and training", "Retrieval and agents", "Evaluation", "Serving and latency", "Monitoring and drift", "Guardrails and human review"],
     [("Software", "services,", "APIs, tests"), ("Data", "pipelines,", "quality"), ("Domain", "cost of a", "wrong answer"),
      ("People and BA", "agree what", "good means"), ("Architecture", "where it fits", "in their systems"), ("Ops, cost, security", "cost per case,", "access, audit")],
     ["Data engineers,", "scientists,", "content owners"], ["Applications,", "users and", "reviewers"]),
    ("bi", "FDE BI Engineer", "Gives people numbers they trust and act on.",
     ["Metric definitions", "Semantic layer", "Dashboard design", "Self-service and ask-in-words", "Query performance", "Access and refresh"],
     [("Software", "version control,", "tests"), ("AI Engineering", "AI tools,", "checked answers"), ("Domain", "how they run", "the business"),
      ("People and BA", "decisions,", "adoption"), ("Data engineering", "SQL, models,", "lineage"), ("Ops, cost, security", "refresh alerts,", "who sees what")],
     ["Data engineers", "and metric", "owners"], ["Managers, teams", "and their", "decisions"]),
    ("se", "FDE Software Engineer (data and AI)", "Builds the application and integrations that put data and AI into daily work.",
     ["APIs and integration", "Application design", "Identity and access", "Testing and release", "Reliability and scale", "User experience"],
     [("Data", "SQL, models,", "contracts"), ("AI Engineering", "models, agents,", "evaluation"), ("Domain", "the work being", "changed"),
      ("People and BA", "watch users,", "scope"), ("Architecture", "their estate,", "your fit"), ("Ops, cost, security", "observe, secure,", "run cost")],
     ["Data and AI", "services,", "system owners"], ["Users,", "support and", "operations"]),
]
FILLS = [BUTTER, BLUE, MINT, ROSE, LAV, BUTTER]

# name, short label for chips, the one question it asks, page on this site or None
THINKING = [
    ("Entrepreneur thinking", "Entrepreneur", "Worth solving?", "/how-we-work/talks/ideas-and-patterns/"),
    ("System thinking", "System", "What else moves?", "/how-we-work/talks/frameworks-and-systems/"),
    ("Platform thinking", "Platform", "Who can reuse it?", None),
    ("Critical thinking", "Critical", "Is it true?", "/how-we-work/critical-thinking/"),
    ("Fail fast", "Fail fast", "Riskiest first?", "/how-we-work/talks/test-before-you-build/"),
    ("Agile", "Agile", "What can we show?", None),
    ("Articulation", "Articulation", "Can they act on it?", "/how-we-work/talks/effective-communicator/"),
    ("Hold the room", "Hold the room", "Calm, clear, decided?", None),
]


def thinking_band(y):
    """The eight thinking skills as two rows of large chips, 166 high."""
    b = text(500, y + 24, "THINKING", 24)
    for i, (_, short, _, _) in enumerate(THINKING):
        x, row = 10 + (i % 4) * 247, y + 38 + (i // 4) * 66
        b += box(x, row, 238, 60, BUTTER, [short], 23)
    return b


def d_thinking():
    b = ""
    for i, (name, _, question, _) in enumerate(THINKING):
        y = 6 + i * 90
        b += box(6, y, 470, 78, BUTTER, [name], 27) + box(524, y, 470, 78, "#fff", [question], 27)
        b += arrow(f"M480,{y + 39} H518")
    return svg(len(THINKING) * 90 + 6, "Thinking group: " + "; ".join(f"{n}: {q}" for n, _, q, _ in THINKING) + ".", b)



def d_t(name, depth, breadth, up, down):
    b = ""
    for i, (title, _, _) in enumerate(breadth):
        b += box(6 + (i % 3) * 332, 6 + (i // 3) * 84, 324, 76, FILLS[i], [SHORT_BREADTH.get(title, title)], 26)
    for i, item in enumerate(depth):
        b += box(266, 182 + i * 66, 468, 58, MINT, [SHORT_DEPTH.get(item, item)], 25)
    b += text(110, 262, "Upstream", 24) + box(4, 280, 212, 132, "#fff", up, 21) + arrow("M220,346 H260")
    b += text(890, 262, "Downstream", 24) + box(784, 280, 212, 132, "#fff", down, 21) + arrow("M738,346 H778")
    b += thinking_band(584)
    b += box(6, 762, 988, 72, ROSE, ["Own the result · End to end · De-risk"], 26)
    label = (f"T shape for {name}. Breadth: " + ", ".join(t for t, _, _ in breadth) + ". Depth: " + ", ".join(depth)
             + ". Upstream: " + " ".join(up) + ". Downstream: " + " ".join(down) + ". Thinking: " + ", ".join(t[0] for t in THINKING) + ".")
    return svg(840, label, b)


SHORT_BREADTH = {"Ops, cost, security": "Ops · Cost · Security", "Data engineering": "Data eng."}
SHORT_DEPTH = {"Source ingestion and APIs": "Ingestion", "Batch and streaming": "Batch and streaming", "Data quality and reconciliation": "Data quality",
               "Performance tuning": "Performance", "Serving and data contracts": "Serving", "Exploration and statistics": "Statistics",
               "Forecasting and modelling": "Forecasting", "Explaining uncertainty": "Uncertainty", "Guardrails and human review": "Guardrails",
               "Self-service and ask-in-words": "Self-service"}


# before, now, did Agile already say it
CHANGED = [
    ("Documents", "Working software", True),
    ("Handovers", "Co-ownership", True),
    ("Delivered", "Used", True),
    ("One skill", "T shape", False),
    ("Run it later", "Run-ready", False),
    ("\"Their business\"", "Know the domain", False),
    ("Rules only", "AI engineering", False),
    ("Project ends", "Reusable product", False),
]


def d_changed():
    b = text(215, 34, "BEFORE", 28) + text(785, 34, "NOW", 28)
    for i, (before, now, agile) in enumerate(CHANGED):
        y = 52 + i * 92
        b += box(6, y, 420, 80, "#fff", [before], 28) + arrow(f"M432,{y + 40} H566")
        b += box(574, y, 420, 80, BLUE if agile else MINT, [now], 28)
    b += box(120, 800, 52, 38, BLUE, [""]) + text(186, 828, "Agile had it", 24, "start")
    b += box(580, 800, 52, 38, MINT, [""]) + text(646, 828, "Stronger now", 24, "start")
    return svg(846, "What changed: " + "; ".join(f"{a} becomes {n}" for a, n, _ in CHANGED) + ".", b)


# the formula: role slug to its depth term, then what is added to every role
FULL = {"de": "Full-stack DE", "ds": "Full-stack DS", "ml": "Full-stack AI Engineering and ML", "bi": "Full-stack BI", "se": "Full-stack SE"}
SHORT = {"de": "FDE DE", "ds": "FDE DS", "ml": "FDE ML", "bi": "FDE BI", "se": "FDE SE"}


def terms(slug):
    """The added terms. A role's own craft is never listed again."""
    first = {"se": ["Data", "AI Engineering"], "ml": ["SE", "Data"]}.get(slug, ["SE", "AI Engineering"])
    return first + ["Domain", "BA", "Run-ready", "Thinking", "Ownership"]


def d_formula(slugs):
    b = ""
    for i, slug in enumerate(slugs):
        y = 6 + i * 250
        b += box(6, y, 190, 232, ROSE, [SHORT[slug], "="], 28) + box(206, y, 788, 70, MINT, [FULL[slug]], 30)
        for j, term in enumerate(terms(slug)):
            if j < 6:
                b += box(206 + (j % 3) * 264, y + 78 + (j // 3) * 52, 258, 46, [BUTTER, BLUE, LAV][j % 3], [f"+ {term}"], 23)
            else:
                b += box(206, y + 182, 788, 50, ROSE, [f"+ {term}"], 24)
    label = "; ".join(f"{SHORT[s]} is {FULL[s]} plus " + ", ".join(terms(s)) for s in slugs)
    return svg(len(slugs) * 250, label + ".", b)


# this, not this
THIS_NOT = [
    ("Solve their problem", "Build to the ticket"),
    ("Show it working", "Describe it"),
    ("Own the result", "Finish my part"),
    ("Ask the source owner", "Assume the data"),
    ("Raise risk early", "Wait till it breaks"),
    ("Build run-ready", "Leave it to Ops"),
    ("Prove it is used", "Close the task"),
    ("Hand it over", "Stay indispensable"),
]


def d_this_not():
    b = text(240, 36, "THIS", 30) + text(760, 36, "NOT THIS", 30)
    for i, (this, not_this) in enumerate(THIS_NOT):
        y = 54 + i * 92
        b += box(6, y, 482, 80, MINT, [this], 28) + box(512, y, 482, 80, ROSE, [not_this], 28, dash=True)
    return svg(792, "This, not this: " + "; ".join(f"{a}, not {n}" for a, n in THIS_NOT) + ".", b)


def d_lead():
    b = text(500, 36, "Everyone is both", 30)
    b += box(6, 58, 400, 120, MINT, ["LEAD"], 38) + box(594, 58, 400, 120, BLUE, ["FOLLOW"], 38)
    b += arrow("M414,92 H586") + arrow("M586,146 H414")
    for i, (t, fill) in enumerate([("Others first", BUTTER), ("Leaders make leaders", LAV), ("A positive culture of learning and growth", ROSE)]):
        y = 214 + i * 112
        b += box(6, y, 988, 94, fill, [t], 32)
    b += arrow("M500,534 V568")
    b += box(6, 576, 988, 190, MINT, ["", ""], 20) + text(500, 676, "1 + 1 = 11", 66) + text(500, 736, "in a culture like that", 28)
    return svg(772, "Everyone is both a leader and a follower: sometimes I lead, sometimes I follow. Others first. Leaders make "
               "leaders. A positive culture of learning and growth. In a culture like that, one plus one becomes eleven.", b)


def d_dots():
    b = box(260, 6, 480, 80, BUTTER, ["Problem"], 30) + arrow("M500,90 V122")
    b += box(6, 130, 270, 120, "#fff", ["Upstream"], 28) + box(340, 130, 320, 120, MINT, ["YOU"], 34)
    b += box(724, 130, 270, 120, "#fff", ["Downstream"], 28) + arrow("M280,190 H334") + arrow("M664,190 H718")
    for i, t in enumerate(["Software", "AI Engineering", "Domain", "Design", "Test", "Ops", "Cost", "Security"]):
        b += box(6 + (i % 4) * 248, 276 + (i // 4) * 76, 244, 68, LAV, [t], 23)
    b += thinking_band(432) + arrow("M500,602 V634")
    b += box(180, 642, 640, 86, ROSE, ["Result, in use"], 30) + arrow("M500,732 V764")
    b += box(180, 772, 640, 80, BLUE, ["Reusable product"], 28)
    b += arrow("M176,812 H4 V46 H254", True)
    return svg(858, "A problem leads to you, between upstream and downstream. Software, AI engineering, domain, design, test, ops, cost and security "
               "are co-owned. Eight thinking skills support you. The result must be in use and becomes reusable product.", b)


def d_silo():
    b = text(500, 34, "In a box", 28)
    for i, s in enumerate(["Analyst", "Architect", "Developer", "Tester", "Ops"]):
        x = 6 + i * 202
        b += box(x, 52, 180, 90, "#fff", [s], 24)
        if i < 4:
            b += shape(f"M{x + 191},40 v116")
    b += text(500, 222, "Co-owning", 28)
    b += box(360, 358, 280, 110, MINT, ["YOU"], 34)
    for x, y, t, fill, path in [
        (6, 242, "Right problem?", BUTTER, "M362,370 L296,330"),
        (360, 238, "Does it fit?", BLUE, "M500,356 V332"),
        (714, 242, "How we know?", LAV, "M638,370 L710,330"),
        (6, 494, "Who sees failure?", ROSE, "M362,456 L296,500"),
        (360, 498, "Who can see?", BUTTER, "M500,470 V494"),
        (714, 494, "What cost?", BLUE, "M638,456 L710,500")]:
        b += box(x, y, 280, 90, fill, [t], 24) + arrow(path)
    return svg(594, "Above: analyst, architect, developer, tester and ops separated by walls. Below: one engineer asking "
               "the questions of analyst, architect, tester, ops, security and FinOps.", b)


def d_systems():
    b = "".join(text(x, 32, t, 26) for x, t in [(130, "Upstream"), (500, "Your depth"), (870, "Downstream")])
    for i, t in enumerate(["Apps", "ERP", "Files", "Events"]):
        b += box(6, 52 + i * 96, 248, 80, BUTTER, [t], 27) + arrow(f"M258,{92 + i * 96} L334,{150 + i * 60}")
    for i, t in enumerate(["Ingest", "Store", "Clean", "Model", "Serve"]):
        b += box(342, 52 + i * 76, 316, 68, MINT, [t], 27)
    for i, t in enumerate(["Reports", "Science", "Agents", "Apps"]):
        b += box(746, 52 + i * 96, 248, 80, LAV, [t], 27) + arrow(f"M662,{150 + i * 60} L742,{92 + i * 96}")
    for i, t in enumerate(["Orchestration", "Quality", "Security", "Lineage", "Monitoring", "Cost"]):
        b += box(6 + (i % 3) * 332, 450 + (i // 3) * 76, 324, 68, ROSE, [t], 25)
    return svg(598, "Apps, ERP, files and events feed ingest, store, clean, model and serve, which feed reports, data "
               "science, agents and applications. Orchestration, quality, security, lineage, monitoring and cost run across.", b)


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
    who = ["Users", "Source owners", "Architect", "Developers", "Testers", "Approvers", "Ops, FinOps", "Users, teams"]
    b = text(110, 30, "Stage", 26) + text(430, 30, "Who you meet", 26) + text(808, 30, "Your hat", 26)
    for i, (stage, _, _, hat, _, _) in enumerate(DLC):
        y = 48 + i * 90
        b += box(6, y, 210, 76, BLUE, [stage], 27) + box(248, y, 364, 76, "#fff", [who[i]], 26)
        b += box(644, y, 330, 76, MINT, [hat], 26) + arrow(f"M220,{y + 38} H242") + arrow(f"M616,{y + 38} H638")
        if i < 7:
            b += arrow(f"M110,{y + 77} V{y + 88}")
    b += arrow("M976,716 H994 V86 H978", True)
    return svg(768, "Data lifecycle: " + "; ".join(f"{d[0]}: meet {who[i]}, hat {d[3]}" for i, d in enumerate(DLC))
               + ". A loop returns from use to discovery.", b)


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
    "End-to-end view: upstream, downstream and integration", "Design, build and test to production", "AI engineering building blocks",
    "Co-own operations, cost and security", "Evaluation and proof of value", "Handover and exit", "Feeding lessons back to the product",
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


def folded(label, table):
    return f"<details><summary>{E(label)}</summary>{table}</details>"


def body():
    jump = " · ".join(f'<a href="#{s}">{E(n)}</a>' for s, n, *_ in ROLES)
    ts = "".join(f'<h3 id="{slug}">{E(name)}</h3>{fig(d_t(name, depth, breadth, up, down), line)}<p><a href="/forward-deployed/streams/{slug}/">The {E(name)} stream</a></p>'
                 for slug, name, line, depth, breadth, up, down in ROLES)
    hats = C.table(["Stage", "Hat you wear", "Why you, as the developer", "If you do not"], [(d[0], d[3], d[4], d[5]) for d in DLC])
    learn = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, _, _, u in THINKING if u)
    sources = "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in SOURCES) + "</ul>"
    core = "<ol>" + "".join(f"<li>{E(c)}</li>" for c in CORE) + "</ol>"
    return f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · our view</p>
<h1>{E(TITLE)}</h1>
<p class="lede">Depth in one craft. Breadth across the rest. Ownership of the result.</p>
<p><b>Next:</b> <a href="/forward-deployed/training/">training, week by week</a> · <a href="/forward-deployed/industry/">what the industry says</a></p>
<div class="tf">
{section("changed", "What changed", fig(d_changed(), "Agile started it. One person now holds it all, at the customer."))}
{section("this", "This, not this", fig(d_this_not(), "The same job, done two ways."))}
{section("dots", "Connect the dots", fig(d_dots(), "One flow, one owner of the result."))}
{section("box", "From a box to the whole picture", fig(d_silo(), "Others still go deeper. You carry their questions.") + folded("What we say differently", C.table(["In a box", "Co-owning"], SHIFT)))}
{section("thinking", "The thinking group", fig(d_thinking(), "How every role thinks, whatever its craft.") + f"<p>Read more: {learn}</p>")}
{section("lead", "Everyone leads, everyone follows", fig(d_lead(), "Sometimes I lead, sometimes I follow."))}
{section("formula", "Each role in one line", fig(d_formula([r[0] for r in ROLES]), "Run-ready: operations, cost, security, quality, performance."))}
{section("t", "One T for each role", f"<p>{jump}</p>{ts}")}
{section("systems", "Systems you touch", fig(d_systems(), "Surprises live at the joins."))}
{section("lifecycle", "A data lifecycle: who and which hat", fig(d_dlc(), "An example. Stages overlap and repeat.") + folded("Why a developer wears each hat", hats))}
{section("quality", "Working is more than functional", folded("The questions to build in", C.table(["Question", "What you build in", "Who may go deeper"], NONFUNCTIONAL)))}
{section("derisk", "Remove risk early", folded("What to do, and when", C.table(["When", "What you do"], DERISK)))}
{section("core", "What everyone learns", folded("The eleven core points", core))}
{section("new", "What is new, honestly", '''<p>Agile already asked for contact with the business, cross-functional teams and working software. T-shaped skill is a long-used idea.</p>
<p>The forward deployed role, associated with Palantir, moves the builder into the customer, holds them to a result and feeds lessons back into a product. Palantir contrasts product engineers, who build one capability for many customers, with forward deployed engineers, who bring many capabilities to one.</p>
<p>Employers use the title loosely. These pictures are our way of teaching it, not an industry standard.</p>''')}
{section("sources", "Read further", sources + '<p>Also here: the <a href="/forward-deployed/">forward deployed roadmap</a>.</p>')}
</div>"""


# Large, crisp pictures: wider column, no sketch frame, bold plain lettering, heavier lines.
CRISP = ("<style>.wrap{max-width:1180px}.tf .fig{border:0;border-radius:0;padding:0;margin:20px 0}.tf .fig svg{min-width:0}"
         ".tf .fig text{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;font-weight:650}"
         ".tf .fig rect,.tf .fig path[stroke]{stroke-width:2.4}.tf .fig p{font-size:16px;text-align:center}</style>")


def wrap(path, title, desc, trail, inner):
    """A page under /forward-deployed/ with structured data, menu and footer."""
    url = SITE + path
    crumbs = [("Forward deployed", "/forward-deployed/")] + trail
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    head = DT.CSS + CRISP + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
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
