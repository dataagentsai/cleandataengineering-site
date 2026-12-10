"""Redshift vs lakehouse, with Power BI on top: /learn/redshift-vs-lakehouse/ (hub + pages).

    python3 _guides/rvl.py      (then python3 _site/nav.py and python3 _site/seo.py)

The question: a client runs raw S3 -> Redshift -> many Power BI reports and is weighing
  A. stay on a Redshift warehouse,
  B. an AWS-native open lakehouse (S3 Tables / Iceberg),
  C. a Databricks lakehouse on AWS,
all with Power BI on top, and wants to be ready for ML and AI.

Facts come from five research briefings made on 9 Dec 2026 from vendor docs; each fact in a table
carries a 'Checked' mark (Docs = vendor page read, Secondary = blog or community, Unverified).
Judgements are labelled 'my analysis'. Limits and prices change often: confirm before a design.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import bi_choice as B  # noqa: E402
import rvl_draw as D  # noqa: E402

C = B.C
wb = B.wb
SITE = B.SITE
BASE = "/learn/redshift-vs-lakehouse/"
DATE = "2026-12-09"
fig, sec, p, ul = B.fig, B.sec, B.p, B.ul

CSS = B.CSS + """<style>
  .rvl .sev1 { background:#eaf6ef; } .rvl .sev2 { background:#fff6dc; } .rvl .sev3 { background:#fbeef3; }
  .rvl td.c { vertical-align:top; min-width:150px; font-size:13.5px; } .rvl .warn:empty { display:none; }
  .rvl .sim { border:var(--line); border-radius:var(--wob); padding:14px 16px; background:#fff; margin:14px 0; }
  .rvl .sim label { display:block; font-size:14px; margin:6px 0 2px; } .rvl .sim input[type=range] { width:100%; }
  .rvl .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:14px; } @media (max-width:760px){ .rvl .grid2 { grid-template-columns:1fr; } }
  .rvl .btns button { border:1.5px solid var(--ink); border-radius:999px; background:#fff; padding:4px 14px; margin:2px 6px 2px 0; font-size:15px; cursor:pointer; }
  .rvl .tabsg { border:1.5px solid var(--ink); border-radius:12px; padding:8px 10px; margin:16px 0; background:#fff; }
  .rvl .tabsg .grp { display:flex; flex-wrap:wrap; gap:6px; align-items:center; padding:3px 0; }
  .rvl .tabsg .gl { font-weight:700; font-size:13.5px; min-width:150px; color:#333; }
  .rvl .tabsg a { border:1px solid #999; border-radius:999px; padding:2px 11px; font-size:14px; color:var(--ink); text-decoration:none; background:#fff; }
  .rvl .tabsg a.on { background:var(--butter-wash); border-color:var(--ink); font-weight:700; }
  .rvl .tabsg .grp:not(.here) a { opacity:.8; }
  @media (max-width:700px){ .rvl .tabsg .gl { min-width:100%; } }
  .rvl .pn { display:flex; justify-content:space-between; gap:10px; border-top:1.5px solid var(--ink); margin-top:28px; padding-top:10px; font-size:15px; }
  .rvl .path { counter-reset:st; list-style:none; padding:0; } .rvl .path li { border:1.5px solid var(--ink); border-radius:10px; padding:8px 12px; margin:8px 0; background:#fff; }
  .rvl .btns button:hover { background:var(--butter-wash); }
  .rvl .tag { display:inline-block; border:1.5px solid var(--ink); border-radius:999px; padding:0 9px; font-size:12.5px; background:#fff; }
</style>"""

GROUPS = [
    ("1 Start", [("", "The decision"), ("power-bi-basics/", "How Power BI works"), ("dashboard-demo/", "Dashboard demo")]),
    ("2 How it works", [("under-the-hood/", "Under the hood"), ("power-bi-limits/", "Power BI limits"), ("direct-lake/", "Direct Lake"),
                        ("why-gaps/", "Why the gaps exist"), ("import-and-metric-views/", "Import and metric views"), ("semantic-and-security/", "Logic and security")]),
    ("3 Compare", [("all-paths/", "All paths"), ("performance-and-cost/", "Concurrency, performance, cost"), ("concerns/", "Every concern"),
                   ("worst-cases/", "Worst cases"), ("cost-examples/", "Sample costs")]),
    ("4 Beyond BI", [("why-move/", "Why leave Redshift"), ("ml-ai/", "ML and AI"), ("conversational-ui/", "Conversational UI"), ("genie/", "Genie")]),
    ("5 Evidence and tools", [("company-map/", "Company map"), ("evidence/", "Who did what"), ("test-plan/", "Cheap test plan"),
                              ("paths-simulator/", "Path simulator"), ("simulator/", "Rush simulator")]),
]
PAGES = [x for _, items in GROUPS for x in items]


def tabs(cur):
    rows = ""
    for g, items in GROUPS:
        on = any(sl == cur for sl, _ in items)
        links = "".join(f'<a class="{"on" if sl == cur else ""}" href="{BASE}{sl}">{E(n)}</a>' for sl, n in items)
        rows += f'<div class="grp{" here" if on else ""}"><span class="gl">{E(g)}</span>{links}</div>'
    return f'<div class="tabsg">{rows}</div>'


def prevnext(cur):
    slugs = [sl for sl, _ in PAGES]
    i = slugs.index(cur)
    pv = f'<a href="{BASE}{PAGES[i-1][0]}">← {E(PAGES[i-1][1])}</a>' if i > 0 else "<span></span>"
    nx = f'<a href="{BASE}{PAGES[i+1][0]}">{E(PAGES[i+1][1])} →</a>' if i + 1 < len(PAGES) else "<span></span>"
    return f'<div class="pn">{pv}<span>Page {i+1} of {len(PAGES)}</span>{nx}</div>'


def tb(head, rows, last_v=True, sev_cols=()):
    """Table; cells are escaped plain text. sev_cols: column indexes holding 1/2/3 severity numbers."""
    h = "".join(f"<th>{E(x)}</th>" for x in head)
    out = ""
    n = len(head)
    for row in rows:
        tds = ""
        for i, c in enumerate(row):
            if i in sev_cols:
                tds += f'<td class="c sev{c[0]}"><b>{c[0]}</b> · {E(c[1])}</td>'
            elif i == 0:
                tds += f"<td><b>{E(c)}</b></td>"
            elif last_v and i == n - 1:
                tds += f'<td class="v">{E(c)}</td>'
            else:
                tds += f"<td>{E(c)}</td>"
        out += f"<tr>{tds}</tr>"
    return f'<div class="tw"><table class="t"><tr>{h}</tr>{out}</table></div>'


def shell(slug, lede_html, inner, eyebrow):
    return f"""<div class="rvl"><div class="bi">{tabs(slug)}{inner}{prevnext(slug)}</div></div>"""


CHECK_NOTE = ("<p><span class=\"tag\">Docs</span> = a vendor page read on 9 Dec 2026 · <span class=\"tag\">Secondary</span> = blog, community or analyst, not the vendor · "
              "<span class=\"tag\">Unverified</span> = could not be confirmed, test it. Anything marked <b>my analysis</b> is judgement, not fact.</p>")

# =============================================================== PAGE 0: the decision
ARCH_ROWS = [
    ("A. Warehouse: Redshift + Power BI",
     "Stay as is. Data in Redshift's own storage, Redshift serves every Power BI query. Redshift can also read and write Iceberg on S3, so a lake can sit next to it.",
     "Lowest risk and lowest change. Weakest for ML and AI: no feature store, no model serving, no governed chat over data; ML teams export data out.",
     "Pursue if BI is nearly all the value"),
    ("B. AWS-native lakehouse: S3 Tables + Athena or Redshift + Power BI",
     "Open Iceberg tables in S3 Tables, Glue catalog, Lake Formation security, Athena or Redshift to query. You stitch about 8 to 12 AWS services.",
     "Most open and cheapest storage. Worst fit for Power BI: no native connector, a gateway VM, viewers share one gateway identity, no metric layer. Highest platform-engineering load.",
     "Drop as the Power BI serving path; Pursue as storage"),
    ("C. Databricks lakehouse + Power BI",
     "Delta or Iceberg on your S3 under Unity Catalog; Databricks SQL serves Power BI; the same platform does ETL, ML and AI.",
     "Best for ML, AI and one governance model. Power BI works well in Import and DirectQuery, but metric views reach Power BI only through a Beta feature, Direct Lake is not available on AWS first-party, and cost needs a pilot.",
     "Pursue when ML and AI are on the roadmap"),
    ("D. Hybrid: lakehouse for ML and data engineering, warehouse engine for BI (my analysis)",
     "Open tables in S3 are the one copy. Databricks owns ETL, ML and AI; Redshift (or Databricks SQL) serves the Power BI marts. Catalog federation lets each engine read the other's tables without copying.",
     "Fits a Power BI-heavy client best today: nothing in the BI estate has to move first. Costs two engines and split governance (Unity Catalog and Lake Formation).",
     "Pursue (staged)"),
]

QUESTIONS = [
    ("What hurts today?", "If the pain is not the warehouse (cost, concurrency, latency), moving BI buys little.", "A or D"),
    ("How much Power BI is Import, how much DirectQuery, how much hand-written SQL?", "Import on simple queries is cheap to repoint. DirectQuery and native SQL are expensive to move and re-test.", "Mostly Import: any. Heavy DirectQuery: A or D"),
    ("Must data scientists and AI builders work on the same governed data?", "Redshift alone makes them export data. A lakehouse gives one copy and one set of rules.", "C or D"),
    ("Is open format a principle or a preference?", "Iceberg on S3 serves any engine. Native Redshift tables stay in Redshift storage.", "Principle: B, C or D"),
    ("How big is the platform team and what do they know?", "B needs the most engineering (catalog, compaction, permissions, engine choice). A needs the least.", "Small team: A or C"),
    ("Is a Microsoft Fabric capacity acceptable?", "Copilot, data agents and Direct Lake all need one, whichever architecture you choose.", "Yes: more options in any"),
    ("Where must row-level security live?", "Engine rules apply only in DirectQuery with single sign-on. Import and shared accounts need Power BI roles anyway.", "Existing DAX security: keep Power BI as the enforcer"),
    ("What is the deadline and the tolerance for two platforms?", "A migration pays for both platforms during the dual run.", "Hard date soon: A, then D"),
]

FAQ0 = [
    ("Should a client on Redshift with many Power BI reports move to a Databricks lakehouse?", "Not as a first step for Power BI. Power BI works with all three options and its semantic models stay in Power BI whichever you pick. The reason to add a lakehouse is ML and AI readiness, so stand it up for that and move BI marts later, one domain at a time, if a pilot on your heaviest reports shows a clear gain."),
    ("Can Power BI use Databricks metric views?", "Only partly today. Power BI cannot write the MEASURE() syntax metric views need. The route Databricks offers is publishing a metric view as a Power BI semantic model, which is Beta as of late 2026, one way, and drops several kinds of measure."),
    ("Does Direct Lake work with Databricks on AWS?", "Not through a first-party mirrored catalog: Fabric mirroring of Databricks is documented for Azure Databricks only. On AWS you can point a OneLake S3 shortcut at the Delta files, which Microsoft documents, but it bypasses Unity Catalog rules, needs a Fabric capacity, and moves bytes across clouds on every cold load. No public production case was found; treat it as a pilot (see the Direct Lake page)."),
    ("Is an S3 Tables lakehouse a good Power BI source?", "As storage, yes. As the engine behind Power BI, it is the weakest of the three: there is no native Power BI connector, so you go through the Athena ODBC driver on a gateway, and the gateway cannot pass each viewer's identity to Lake Formation."),
]


STEP_DESC = [
    "The answer and the basics: what Power BI does with a click, shown on a report you can use.",
    "Why the limits exist: each storage mode traced hop by hop, Direct Lake, metric views, and where logic and security live.",
    "The options side by side: every route from S3 to Power BI with cost, speed, concurrency and bad days.",
    "What a lakehouse is really for: ML, AI, chat over data, and why teams leave Redshift.",
    "Proof and try-it-yourself: who runs what, the sources, a cheap test plan and two simulators.",
]
ASK_ROWS = [
    ("Should the client move off Redshift at all?", "The decision (this page), then Why leave Redshift", "Not for BI alone. Add a lakehouse for ML and AI; move BI one domain at a time after a pilot."),
    ("How does Power BI actually answer a click?", "How Power BI works, Dashboard demo", "A DAX query is answered from memory (Import, Direct Lake) or turned into SQL (DirectQuery)."),
    ("What are Import, DirectQuery and Direct Lake?", "How Power BI works, Under the hood", "Copy then answer from memory; ask the database every click; read lake files into memory."),
    ("Is Direct Lake the answer on AWS?", "Direct Lake, Why the gaps exist", "Not proven on AWS. It needs a Fabric capacity and an S3 shortcut; pilot only."),
    ("Why can Power BI not use Databricks metric views?", "Import and metric views, Why the gaps exist", "Power BI writes SUM(); metric views need MEASURE(). Keep DAX in Power BI and test both match."),
    ("Where should business logic and security live?", "Logic and security", "Shared grain and KPIs in gold tables; report measures in DAX; a test keeps them equal."),
    ("What will each route cost and how fast is it?", "All paths, Sample costs, Path simulator", "Import is cheapest and fastest per click; DirectQuery pays for awake warehouses; Direct Lake pays for capacity."),
    ("What if 500 people open reports at 9 am?", "Concurrency, performance, cost; Rush simulator", "DirectQuery queues; Import and Direct Lake answer from memory."),
    ("What can go badly wrong?", "Worst cases, Every concern", "Twelve bad days rated per architecture."),
    ("Which is best for ML, AI and chat over data?", "ML and AI, Conversational UI, Genie", "Databricks leads for ML and AI; chat quality depends on a curated semantic layer."),
    ("Who has done this before?", "Company map, Who did what", "Few named cases; most sources are vendor-written; labelled on each row."),
    ("How do we test it cheaply?", "Cheap test plan", "Seven tests for a few dollars before any migration."),
]
GLOSSARY = [
    ("Warehouse", "A database that stores data in its own format and answers SQL fast (here, Amazon Redshift)."),
    ("Lakehouse", "Data kept as open files (Delta or Iceberg tables) in your own S3, readable by several engines."),
    ("Semantic model", "Power BI's layer of tables, relationships, measures (DAX) and security that reports use."),
    ("Metric view", "Databricks' version of a semantic layer: measure definitions in Unity Catalog, queried with MEASURE()."),
    ("Import", "Power BI copies data into its own memory on a schedule; clicks are answered from the copy."),
    ("DirectQuery", "Power BI sends SQL to the database on every click; nothing is copied."),
    ("Direct Lake", "Power BI reads Delta files from OneLake straight into memory; needs Microsoft Fabric."),
    ("OneLake and shortcut", "Fabric's storage. A shortcut is a pointer from OneLake to files elsewhere, such as S3."),
    ("Fabric capacity (F SKU)", "The Microsoft compute you rent for Fabric and large Power BI; billed per hour whether used or not."),
    ("Unity Catalog, UniForm", "Databricks' catalog and permissions; UniForm adds Iceberg metadata to Delta tables so other engines can read them."),
]


def page_decision():
    url = SITE + BASE
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/concepts/semantic-layer/">BI and analytics</a> › Redshift vs lakehouse</p>
<p class="eyebrow" style="margin-top:22px">BI and analytics · free guide · {len(PAGES)} pages in five steps</p>
<h1>Redshift or a lakehouse, with Power BI on top?</h1>
<p class="lede">A company loads raw files into S3, then into Amazon Redshift, and has many Power BI reports. It now wants a lakehouse so it is ready for ML and AI. Power BI has real limits on a lakehouse, so is moving the right call? This guide compares three architectures (plus a hybrid) on how they work inside, what limits they hit, worst cases, cost, security, conversational UI and AI readiness. Dated 9 December 2026, from vendor documentation; limits change often.</p>
<div class="box"><b>The short answer (my analysis).</b> Do not treat this as Redshift versus Databricks for Power BI. Power BI works on all of them, and its semantic models stay in Power BI whichever you choose. Decide two things separately: <b>where data and ML live</b> (the case for a lakehouse) and <b>what serves Power BI</b> (the case for leaving things alone). For a Power BI-heavy client the safest path is staged: add a lakehouse for ML and AI first, leave the BI estate on Redshift, and move BI marts one domain at a time only when a pilot on the heaviest reports proves a gain.</div>
{sec("start", "Start here", "How to read this guide (23 pages, five steps)", p("You do not need every page. Read step 1, then jump to the question you have, using the table below.") + '<ol class="path">' + "".join(f'<li><b>{E(g)}.</b> {d} ' + " · ".join(f'<a href="{BASE}{sl}">{E(n)}</a>' for sl, n in items) + "</li>" for (g, items), d in zip(GROUPS, STEP_DESC)) + "</ol>")}
{sec("ask", "Find your answer", "Which page answers my question?", tb(["If your question is…", "Read", "One-line answer"], ASK_ROWS, last_v=False))}
{sec("words", "Glossary", "The ten words used everywhere", tb(["Word", "Plain meaning"], GLOSSARY, last_v=False))}
<ul class="toc"><li><a href="#three">The three architectures</a></li><li><a href="#facts">Five facts that decide it</a></li><li><a href="#verdict">Verdicts</a></li><li><a href="#questions">Eight questions that decide</a></li><li><a href="#faq">Questions people ask</a></li></ul>
{sec("three", "The picture", "Same Power BI, three different back ends", fig(D.d_three(), "Everything left of the Power BI model changes between the options. The model, the DAX and the reports do not have to.")
 + p("<b>Plain words.</b> A <b>warehouse</b> keeps data in its own tuned storage and answers SQL fast. A <b>lakehouse</b> keeps data as open files (Parquet in Delta or Iceberg tables) in your own S3 and lets several engines read them, so SQL, ML and AI work on one copy. <b>Power BI</b> is the reporting tool; its <b>semantic model</b> holds the relationships, measures and security that reports use."))}
{sec("facts", "What matters most", "Five facts that decide it", ul([
"<b>The Power BI semantic model stays in Power BI.</b> It is where the DAX, calculation groups, security roles and paginated reports live. Moving the data source does not move that.",
"<b>Direct Lake is a Fabric feature, not an AWS one.</b> Fabric cannot mirror Redshift, and mirroring of Databricks is documented for Azure Databricks only. On AWS the realistic modes are Import, DirectQuery and composite.",
"<b>Engine security reaches the viewer only in DirectQuery with single sign-on.</b> Import copies the data out; a shared service account makes everyone the same user. In both cases Power BI roles must do the work.",
"<b>S3 Tables has no Power BI connector.</b> You reach it through Athena (ODBC and a gateway) or Redshift, and the gateway cannot pass each viewer's identity to Lake Formation.",
"<b>Redshift has no ML or AI platform of its own.</b> It can call SageMaker and Bedrock, but feature stores, model serving and agents are separate services you integrate."])
 + CHECK_NOTE)}
{sec("verdict", "Verdicts", "What each option really is", tb(["Option", "What it is", "Honest trade-off", "Verdict"], ARCH_ROWS))}
{sec("questions", "How to decide", "Eight questions that decide it (my analysis)", tb(["Question", "Why it matters", "Points to"], QUESTIONS, last_v=True))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ0))}"""
    return url, shell("", "", inner, ""), FAQ0


# =============================================================== PAGE 1: under the hood
def page_hood():
    url = SITE + BASE + "under-the-hood/"
    A = D.d_click("A. One DirectQuery click on Redshift", [["Click or slicer"], ["Power BI builds", "a DAX query"], ["DAX becomes SQL", "one per visual"], ["Gateway", "if Redshift is private"], ["Redshift queue", "then compute"], ["Rows back", "max 1 million"]], ["g", "b", "b", "w", "y", "g"])
    Bd = D.d_click("B. One DirectQuery click on an S3 Tables lakehouse via Athena", [["Click or slicer"], ["Power BI builds", "a DAX query"], ["DAX becomes SQL", "one per visual"], ["Gateway VM", "Athena ODBC driver"], ["Athena scans", "Iceberg files in S3"], ["Rows back", "same role for all"]], ["g", "b", "b", "w", "y", "r"])
    Cd = D.d_click("C. One DirectQuery click on Databricks", [["Click or slicer"], ["Power BI builds", "a DAX query"], ["DAX becomes SQL", "one per visual"], ["Databricks", "connector (ADBC)"], ["SQL warehouse", "queue, then Photon"], ["Rows back", "UC rules if SSO"]], ["g", "b", "b", "w", "y", "g"])
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Under the hood</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · how it works inside</p>
<h1>Under the hood: what happens between a click and a number</h1>
<p class="lede">Every limit in this guide comes from one of a few mechanisms. Learn them once, with one click traced through each option, and the limits stop being a list to memorise.</p>
{sec("modes", "First, the three ways Power BI gets data", "Import, DirectQuery and Direct Lake in plain words", tb(["Mode", "What happens", "Where the work is done", "What it costs you"], [
("Import", "Power BI copies the data into its own compressed in-memory store (VertiPaq) on a schedule. Clicks are answered from that copy.", "Inside Power BI. The engine only works at refresh time.", "Stale between refreshes. Size and refresh limits. The engine's own security rules are not applied to the copy."),
("DirectQuery", "Nothing is copied. Each visual on the page turns into a SQL query sent to the engine at the moment of the click.", "In the engine, on every click, for every viewer.", "Every click costs engine time. Speed and cost depend on the engine. Row and time limits apply."),
("Direct Lake", "Power BI reads Delta files from OneLake (Fabric) straight into memory, column by column, when first asked. No copy step and no SQL to an engine.", "Inside Fabric capacity.", "Needs a Fabric capacity and the data in OneLake. Not a native option for Redshift or Databricks on AWS."),
("Composite", "Some tables Import (small dimensions, summary tables), others DirectQuery (big facts). Power BI answers from the summary when it can.", "Mixed.", "The most moving parts; the summary must match the detail."),
], last_v=False))}
{sec("a", "Architecture A", "A click on Redshift", fig(A, "The six steps of one DirectQuery click on Redshift.") + ul([
"<b>1 to 2.</b> You click. Power BI works out which tables and measures each visual needs and writes a DAX query for each visual.",
"<b>3.</b> For a DirectQuery table, each DAX query is translated into SQL. A page with 20 visuals sends 20 or more queries at once, and more after every slicer click.",
"<b>4.</b> If Redshift is on a private network, the query travels through an on-premises or VNet data gateway. For single sign-on, the gateway also carries the viewer's Entra identity (DirectQuery only).",
"<b>5.</b> Redshift places the query in a queue. With automatic workload management it runs in parallel until about 15 queries are active; AWS then advises turning on concurrency scaling, which adds extra clusters (the first hour a day per cluster is free). Result caching and automatic materialized views can answer repeats without recomputation.",
"<b>6.</b> Rows come back. Power BI refuses more than 1 million rows from one query by default and times a query out after about 4 minutes."])
 + p("<b>What this means.</b> Redshift is a good DirectQuery engine for steady dashboards, and Import with incremental refresh moves the cost to a few scheduled bursts. Redshift's own row-level security and masking only apply if the query runs as the viewer, which needs the single sign-on setup; there was conflicting evidence on whether that mapping works, so a pilot must prove it.") )}
{sec("b", "Architecture B", "A click on an S3 Tables lakehouse through Athena", fig(Bd, "Power BI has no native connector for S3 Tables or Iceberg, so the path runs through Athena's ODBC driver.") + ul([
"<b>4.</b> The Athena ODBC driver must be installed on a Windows machine running the Power BI gateway (a System DSN). You own that VM: patching, availability and the driver version.",
"<b>5.</b> Athena is serverless and charges per terabyte scanned ($5 per TB on demand). It has no warm cache between queries and the account has concurrency quotas (200 active queries by default in us-east-1, 20 in many other Regions; excess queries fail with an error rather than queue forever).",
"<b>6.</b> Lake Formation can restrict rows and columns, but the gateway does not pass each viewer's identity (no trusted identity propagation), so every viewer is the gateway's role. Per-user rules must be rebuilt in Power BI."])
 + p("<b>What this means.</b> Storage and table upkeep are strong (S3 Tables compacts files and expires old snapshots for you). As a Power BI engine it is the weakest of the three, so teams usually put Redshift or Databricks in front for BI and keep Athena for ad hoc work. Iceberg version 3 tables cannot be read by Athena at all, so keep BI-facing tables on version 2."))}
{sec("c", "Architecture C", "A click on Databricks", fig(Cd, "Databricks serves the click from a SQL warehouse; Unity Catalog rules apply when the viewer's own identity arrives.") + ul([
"<b>4.</b> The Databricks connector authenticates with OAuth (service principal) or, in public preview, Entra single sign-on to Databricks on AWS. Databricks is moving the connector to a new driver (ADBC), and the old ODBC driver is planned to be removed from the Power BI service from early 2027.",
"<b>5.</b> A SQL warehouse takes the query. Classic and pro warehouses add one cluster per about 10 concurrent queries; serverless warehouses scale themselves faster. The waiting queue holds up to 1,000 queries. Photon reads the Delta files, with a result cache for repeats.",
"<b>6.</b> With single sign-on, Unity Catalog row filters and column masks apply to that viewer. With a shared credential or Import, they do not."])
 + p("<b>What this means.</b> Databricks is a capable DirectQuery engine, and Databricks' own guidance is to keep separate warehouses for DirectQuery and for Import refresh. Metric views, the Databricks semantic layer, are not directly queryable by Power BI; see the limits page."))}
{sec("dl", "A side road", "Direct Lake, and why it does not fit AWS", p("Direct Lake skips both the copy and the SQL: Power BI loads Delta column files from OneLake into memory. To use it on AWS data you need a Fabric capacity and a <b>OneLake shortcut</b> to your S3 files. Microsoft's mirroring of the Databricks catalog (which adds metadata and keeps things tidy) is documented for Azure Databricks only; Fabric mirroring has no Redshift option either. A shortcut reads files with one stored AWS key, so Unity Catalog and Lake Formation rules are bypassed, every cold read crosses clouds (S3 transfer out is about $0.09 per GB, so about $90 per cold terabyte before caching), and when a table exceeds a guardrail Direct Lake on OneLake fails rather than falling back.")
 + CHECK_NOTE)}
{sec("next", "Read on", "Next", p(f'<a href="{BASE}power-bi-limits/">Power BI limits</a> shows each of these limits drawn and rated.'))}"""
    return url, shell("under-the-hood/", "", inner, ""), []


# =============================================================== PAGE 2: Power BI limits
LIMIT_ROWS = [
    ("Metric views", "Power BI cannot write MEASURE(). Publish-to-Power-BI is Beta (30 Nov 2026), one way, one table per view, drops several measure kinds, creates no relationships. The compatibility mode in the connector was removed.", "Not applicable (no metric layer)", "Not applicable (no metric layer)", "Docs"),
    ("Direct Lake and mirroring", "Mirroring documented for Azure Databricks only. On AWS you would use your own S3 shortcuts (bypasses Unity Catalog, adds egress, needs Fabric capacity).", "Not possible: Redshift is not a mirroring source", "Possible via S3 shortcut and Iceberg-to-Delta virtualization, with real limits (no equality deletes, V3 only partly, 5,000 commits)", "Docs"),
    ("Per-viewer security", "Engine rules apply only in DirectQuery with single sign-on (Public Preview on AWS, needs a recent Desktop and a federation policy).", "Needs gateway and Entra SSO setup; one forum disagrees that it works, so pilot it", "Gateway cannot pass viewer identity to Lake Formation", "Docs and Secondary"),
    ("Connector", "Two connectors and two sets of docs disagree on which to use for AWS (Databricks vs Azure Databricks). New ADBC driver GA 15 Oct 2026; ODBC removal planned from early 2027.", "Redshift connector 2.0 is GA and auto-migration is planned", "Athena connector needs ODBC driver and a gateway for the service", "Docs"),
    ("DirectQuery row limit", "1 million rows returned per query by default (a Premium setting can raise it).", "Same", "Same", "Docs"),
    ("Query timeout", "About 4 minutes per DirectQuery query in the service.", "Same", "Same, and Athena has its own 30-minute default", "Docs"),
    ("Parallel connections", "Default 10 connections per DirectQuery data source.", "Same", "Same", "Docs"),
    ("Import model size", "1 GB on Pro; larger on capacity. Scheduled refresh times out at 2 hours (shared) or 5 hours (capacity).", "Same", "Same", "Docs"),
    ("Incremental refresh folding", "Reports that range filters may not fold on the Databricks navigation path; a workaround is the native query function. Check on the current driver.", "Not reported", "Not reported", "Secondary"),
    ("Time intelligence in DirectQuery", "No quick-measure time intelligence and no automatic date hierarchy; DAX time functions work but can be slow.", "Same", "Same", "Docs"),
    ("Network path", "A gateway in your AWS network, or IP allow-lists for Power BI service ranges (only Azure-published ranges found). Private Link needs manual credential updates.", "Gateway needed for a private Redshift", "Gateway VM mandatory", "Secondary"),
]

MV_ROWS = [
    ("1. Publish to Power BI", "Metric view becomes one table in a Power BI model; measures become DAX.", "Beta. One way. Fails on multi-fact views; drops multi-window (for example year to date) measures, UDFs, and columns not declared as dimensions. No relationships. Needs Premium or Fabric capacity and the XMLA endpoint.", "Use for simple, new KPIs"),
    ("2. Native query", "Hand-write SELECT ... MEASURE(x) in DirectQuery.", "Fixed SQL per query; does not scale past a few visuals; hard to maintain.", "Avoid for reports"),
    ("3. Wrapper view", "A normal view over the metric view with fixed MEASURE() columns.", "Grain is frozen; one view per dimension combination.", "Only for one fixed report"),
    ("4. Keep the model in Power BI", "Power BI model has its own measures; metric views serve Genie, SQL and agents.", "Two definitions to keep equal (see the logic page).", "Pursue (default)"),
]

FAQ2 = [
    ("Why can't Power BI query Databricks metric views directly?", "Metric views need every measure written with MEASURE(), and Power BI writes its own SQL such as SUM(), so it cannot produce that syntax. Databricks removed its compatibility mode from the Power BI connector. The documented route is publishing the metric view as a Power BI semantic model, which is in Beta."),
    ("Does row-level security in Databricks apply to Power BI?", "Only in DirectQuery with single sign-on, where each viewer's own identity reaches Databricks. In Import mode or with a shared credential, Power BI roles must enforce the rules."),
    ("What is the Power BI DirectQuery row limit?", "One million rows returned from a source by default. It applies to rows returned, not rows scanned, so aggregate in the engine."),
]


def page_limits():
    url = SITE + BASE + "power-bi-limits/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Power BI limits</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · limits</p>
<h1>Power BI limits on each architecture, drawn</h1>
<p class="lede">Most of the Power BI worry is real but narrow. Two things are genuinely hard on a Databricks lakehouse on AWS: metric views, and Direct Lake. The rest are limits Power BI has on any DirectQuery source. This page separates the two.</p>
<div class="box"><b>Read this first.</b> Power BI works on Databricks on AWS in Import and DirectQuery through the supported connector, with OAuth, service principals and Entra single sign-on. The hard limits are about <b>where the semantic layer lives</b> and <b>which Fabric features you can use</b>, not about whether reports run.</div>
{sec("mv", "Limit 1", "Metric views from Power BI", fig(D.d_metric_gap(), "Power BI's SQL cannot use a metric view directly. Four ways round it, none perfect.") + tb(["Route", "How it works", "Limits (Dec 2026)", "Verdict"], MV_ROWS)
 + p("<b>My analysis.</b> With an existing DAX estate, do not rebuild into metric views in 2026. Keep the Power BI model for Power BI, and use metric views for Genie, SQL users and agents, with a test that the same KPI gives the same number in both. The publish route may become the bridge once it reaches general availability, but it is one way and cannot join with other Power BI tables.") + CHECK_NOTE)}
{sec("dl", "Limit 2", "Direct Lake and mirroring on AWS", p("Direct Lake is the fastest Fabric mode and needs data in OneLake. For Databricks, Microsoft's catalog mirroring is documented for <b>Azure</b> Databricks, and it also leaves out views, metric views and tables with row or column policies. For Databricks on AWS the only route is your own S3 shortcut to the Delta files. Direct Lake reads Delta features such as deletion vectors, column mapping and liquid clustering, but not TIMESTAMP_NTZ, and it is not available through any gateway.")
 + fig(D.d_rls(), "The same viewer, three modes. Only single sign-on lets the engine apply its own rules; a Direct Lake shortcut uses one stored key, like a shared credential."))}
{sec("matrix", "All limits in one table", "The limits, side by side", tb(["Limit", "What it is (Power BI on Databricks on AWS)", "On Redshift", "On S3 Tables lakehouse", "Checked"], LIMIT_ROWS)
 + p("A cell that says 'Same' is a Power BI limit, not an engine limit. It applies whatever engine is behind it. Most of the pain on the long list is therefore about Power BI DirectQuery, and the way to avoid it is the same on all three: Import for hot pages, aggregate tables, and fewer visuals per page."))}
{sec("changed", "What changed since mid-2025", "Changes to watch", ul([
"Databricks metric views reached general availability (2 Apr 2026); publishing them to Power BI is Beta (30 Nov 2026).",
"The Power BI connector's metric view compatibility mode was removed.",
"New ADBC driver for the Databricks connector is GA (15 Oct 2026); ODBC removal from the Power BI service is planned for early 2027, so audit every Databricks query for driver settings.",
"Entra single sign-on to Databricks on AWS is available in public preview.",
"Databricks One became Genie One; Vector Search became AI Search."]))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ2))}"""
    return url, shell("power-bi-limits/", "", inner, ""), FAQ2


# =============================================================== PAGE 3: logic and security
SEC_ROWS = [
    ("Import", "Power BI role (DAX filter on an entitlements table)", "Engine rules are not applied to the copy", "Workspace Admins, Members and Contributors see all rows", "Same on all three"),
    ("DirectQuery, shared credential", "Power BI role", "Engine sees one user: all viewers get that user's rows", "Same", "Same on all three"),
    ("DirectQuery, single sign-on", "Both apply; the viewer sees the overlap", "Redshift RLS and masking (pilot to confirm mapping); Unity Catalog row filters and masks (public preview SSO); Lake Formation cannot, gateway has no identity pass-through", "Test-as-role does not work with SSO", "A: pilot. B: no. C: yes"),
    ("Direct Lake (OneLake shortcut)", "Power BI role or OneLake security", "Not applied: Fabric reads files with one stored key", "SQL endpoint rules are not applied", "Not on A; B and C bypass the catalog"),
]

ENGINE_SEC = [
    ("Redshift", "Row-level security, dynamic data masking, column grants, roles (up to 1,000), federated permissions across warehouses through the Glue catalog", "Two or three permission surfaces (Redshift, Lake Formation, Glue); no built-in lineage or tag-driven policy like Unity Catalog", "Docs"),
    ("S3 Tables + Lake Formation", "Database, table, column, row and cell filters; tag-based access; credential vending to engines", "No native value masking; engines enforce differently; Athena cannot do some writes on registered tables; gateway has no identity pass-through", "Docs and Secondary"),
    ("Databricks Unity Catalog", "Row filters, column masks, ABAC policies (GA April 2026 for row and column), lineage, tags, system tables, one catalog for data, models and AI assets", "ABAC on views, DENY and metastore-level policies still Beta; enforcement is native on Databricks compute only", "Docs and Secondary"),
]

LOGIC_ROWS = [
    ("Meaning only in Power BI (DAX)", "One definition for reports. No governed number for Genie, SQL, notebooks or agents: they redefine it.", "Fine if Power BI is the only consumer, forever", "Only if truly sole consumer"),
    ("Meaning in the platform (metric views, or views and aggregate tables), thin Power BI model", "One definition, many readers. Power BI cannot read metric views directly yet, so measures are rebuilt or generated, and a test checks they agree.", "Best long term; costs a bridge today", "Pursue for new cross-tool KPIs"),
    ("Both, written by hand", "Two teams, two languages, two release cycles. Within months the numbers differ by a filter.", "The most common real-world mess", "Drop"),
    ("Both, one derived from the other, with an automated same-number test", "One source of truth, a tested copy.", "The practical pattern for a large Power BI estate", "Pursue"),
]

FAQ3 = [
    ("Where should business logic live when Power BI and a lakehouse both exist?", "Put row-level grain, joins, conformed dimensions and tested KPIs in the data layer (gold tables, views, or metric views), and keep time intelligence, calculation groups, report formatting and report-specific measures in DAX. Add an automated test that the same measure returns the same number in both."),
    ("Where should row-level security live?", "In the engine where possible (Unity Catalog row filters, Redshift RLS), driven by one entitlements table, plus a Power BI role that reads the same table wherever Power BI copies data or uses a shared credential."),
]


def page_logic():
    url = SITE + BASE + "semantic-and-security/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Logic and security</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · meaning and permission</p>
<h1>Logic and security in two places</h1>
<p class="lede">Every setup needs <b>meaning</b> (what revenue means, how tables join) and <b>permission</b> (who sees which rows). With Power BI on top of a platform, both can live in two places. This page shows what that does and how each architecture handles it. It builds on <a href="/learn/power-bi-vs-databricks-ai-bi/">the earlier Power BI vs AI/BI guide</a>, which recommends one set of definitions and one entitlements table.</p>
{sec("logic", "Meaning", "When the same number is defined twice", fig(D.d_two_places(), "A hand-written DAX measure and a hand-written metric view drift apart. The board and the chatbot then quote different revenue.") + tb(["Where meaning lives", "What happens", "When it fits", "Verdict"], LOGIC_ROWS)
 + p("<b>Per architecture.</b> On <b>A</b> there is no native metric layer: meaning lives in Power BI plus Redshift views and materialized views. On <b>B</b> there is none either; the realistic options are the Power BI model, dbt with MetricFlow (open-source support for Athena arrived in August 2026) or Amazon Quick topics (public preview). On <b>C</b> there are Unity Catalog metric views (GA), which is the only first-class platform layer of the three, with the Power BI bridge still in Beta. Industry commentary from Microsoft-focused practitioners is that Microsoft will keep investing in its own semantic model; a standard (now Apache Ossie, incubating, joined by Microsoft in 2026) exists but only tables and relationships convert reliably."))}
{sec("sec", "Permission", "Who the engine thinks is asking", fig(D.d_rls(), "The result of every security design is decided by whose identity reaches the engine.") + tb(["Power BI mode", "Where the rule runs", "Engine rules applied?", "Gaps", "A / B / C"], SEC_ROWS))}
{sec("engines", "Engine by engine", "What each platform gives you", tb(["Platform", "What it offers", "Gaps", "Checked"], ENGINE_SEC))}
{sec("both", "Both together", "The pattern that works (my analysis)", ul([
"One <b>entitlements table</b> in gold (who may see which region, plant or customer), owned by the data team and fed from your identity system.",
"The engine's filter reads it (a Unity Catalog row filter, or a Redshift RLS policy). A Power BI role reads the same table wherever Power BI copies data or uses a shared credential.",
"A <b>same-rows test</b> runs one test user through both Power BI and the engine and fails if the row counts differ. A <b>same-number test</b> compares each Power BI measure with the platform definition.",
"Publish secured dashboards with the viewer's own credentials, and give report readers the Viewer role, never Member."]) + CHECK_NOTE)}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ3))}"""
    return url, shell("semantic-and-security/", "", inner, ""), FAQ3


# =============================================================== PAGE 4: performance and cost
CONC_ROWS = [
    ("Redshift", "Automatic WLM; AWS advises concurrency scaling beyond about 15 parallel queries; manual queues cap at 50 slots; 2,000 connections hard limit; Serverless scales automatically (AI-driven scaling default since April 2026)", "First DirectQuery load after idle was reported slow in forums; no documented cold-start figure", "Docs"),
    ("Athena (S3 Tables)", "200 active DML queries by default in us-east-1 (20 in many Regions); excess queries error out; provisioned capacity up to 1,000 DPUs per account", "No cache between queries; each visual scans files; the gateway VM is a single point of throttling", "Docs"),
    ("Databricks SQL", "Classic and pro: one cluster per about 10 concurrent queries; queue holds 1,000; serverless uses automatic workload management", "No official serverless startup figure; a page of 10 visuals times 100 users can saturate a small warehouse", "Docs and Secondary"),
    ("Power BI", "10 DirectQuery connections per source by default; 1M rows returned; about 4-minute timeout; capacity smoothing and throttling on Fabric", "RLS reduces cache reuse; DirectQuery with RLS needs one query per user per tile", "Docs"),
]

COST_ROWS = [
    ("Import + Redshift Serverless", "Refresh 4 times a day, 10 minutes at 32 RPU: about 15 hours x $12 = about $180", "Power BI licences: see below. Cheapest engine bill; data up to the last refresh.", "Pursue for hot pages"),
    ("DirectQuery + Redshift Serverless (8 to 32 RPU, business hours)", "220 hours x 8 RPU x $0.375 = $660; at 32 RPU = $2,640", "Cost follows how often visuals refresh. Reservations cut up to 24% (1 year).", "Use for fresh or governed data"),
    ("DirectQuery + Redshift provisioned (2 x ra3.4xlarge, always on)", "2 x $3.26 x 730 hours = about $4,760 on demand", "Predictable; reserved prices are lower.", "Only if load is steady all day"),
    ("Import + Databricks SQL serverless Small for refresh", "About 15 hours x 12 DBU x $0.70 = about $125 (a Medium warehouse: about $250)", "Plus transformation jobs. DBU rate is a third-party figure; confirm.", "Pursue for hot pages"),
    ("DirectQuery + Databricks SQL serverless", "Small: 220 hours x 12 x $0.70 = $1,850; Medium (24 DBU) = $3,700; less with auto-stop", "Two bills: DBUs and AWS storage and network. Idle warehouses are the usual surprise.", "Use with separate DirectQuery warehouse"),
    ("DirectQuery + Athena on demand", "343,000 queries a month x 0.5 GB scanned = 172 TB x $5 = about $860; at 5 GB per query = about $8,600", "The lever is bytes scanned per query, not the engine price. Gateway VM extra.", "Drop for dashboards"),
    ("DirectQuery + Athena provisioned capacity (24 DPU)", "24 x $0.30 x 220 hours = about $1,580", "Removes the scan charge, adds a floor.", "Only with steady load"),
    ("Direct Lake on S3 (Fabric F64 + shortcut)", "F64 about $5,000 a month reserved (third-party figure) + about $90 per cold TB read across clouds", "Needs Fabric; Unity Catalog and Lake Formation rules bypassed.", "Drop on AWS data"),
]

LIC_ROWS = [
    ("Pro for everyone (25 authors + 500 viewers)", "525 x $14 = $7,350", "Simple; grows with every viewer"),
    ("Fabric F64 + 25 Pro authors", "about $5,000 reserved + $350", "Viewers free from F64; also unlocks Copilot, Direct Lake, XMLA. F64 price is a third-party figure."),
    ("Microsoft 365 E5 already includes Pro", "about $0 extra", "Check your agreement first"),
]

FAQ4 = [
    ("Why is Power BI DirectQuery slow or expensive on a warehouse?", "Every visual sends its own SQL on every click, and slicers resend them. A page of 20 visuals and 200 viewers is thousands of queries, each billed on scan or compute time. Fewer visuals, Import for hot pages and aggregate tables fix more than a bigger engine does."),
    ("Is Databricks faster or cheaper than Redshift for dashboards?", "No independent benchmark was found. The published claims are vendor-written (Databricks) or competitor-written, and they are directional at best. Test your own heaviest reports; see the test plan page."),
]


def page_perf():
    url = SITE + BASE + "performance-and-cost/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Concurrency, performance, cost</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · speed and bill</p>
<h1>Concurrency, performance and cost, in every arrangement</h1>
<p class="lede">Most surprises on any of these platforms come from one multiplication: people x visuals x queries per visual. This page shows the multiplication, the limits each engine puts on it, and the monthly bill of every arrangement under one stated usage pattern.</p>
{sec("mult", "The multiplication", "Why a morning rush hurts", fig(D.d_queue(), "In DirectQuery, 200 people on a 20-visual page send about 5,200 queries; the engine's slots decide how long the last person waits.")
 + p("A visual is one or more queries (about 1.3 on average in the example). A page of 20 visuals is about 26 queries; after a slicer click they all run again. Import mode answers these from memory, so the engine never sees the rush. Direct Lake does the same inside Fabric. That is why 'Import for hot pages' is the first advice for all three architectures."))}
{sec("limits", "Limits per engine", "Where each one queues", tb(["Engine", "Concurrency and limits", "Weak spots", "Checked"], CONC_ROWS)
 + p("<b>Benchmarks, honestly.</b> No independent benchmark of Databricks SQL against Redshift for BI was found. Databricks says 'up to 12x' price-performance but does not name a baseline, and its '74% lower cost' compares against its own classic compute. A competitor's comparison put Redshift Serverless and Databricks close (64 s and $0.85 against 80 s and $0.62 for one test) and mixed at larger size. Microsoft published a storage-mode benchmark on Azure Databricks: composite models with aggregations were fastest at billions of rows, Direct Lake on OneLake best across the widest range. Treat all of these as directional and run your own."))}
{sec("cost", "Cost of every arrangement", "The bill under one usage pattern", p("<b>Assumed usage.</b> 25 authors, 500 viewers of whom 200 are active each day, 3 pages each, 26 queries per page in DirectQuery: 15,600 queries a day, about 343,000 a month over 22 working days. Engines awake 10 hours a day, 220 hours a month. US list prices, us-east-1, December 2026: Redshift Serverless $0.375 per RPU-hour, Athena $5 per TB scanned or $0.30 per DPU-hour, Databricks serverless SQL about $0.70 per DBU (third-party figure; Small 12 DBU an hour, Medium 24). These are models, not quotes.")
 + tb(["Arrangement", "Engine cost per month (the arithmetic)", "Notes", "Verdict"], COST_ROWS)
 + p("<b>Power BI licences, on top (see the earlier guide for the full model):</b>") + tb(["Licensing", "Per month", "Notes"], LIC_ROWS, last_v=False)
 + p("<b>Not included:</b> ingestion and transformation jobs, storage, the gateway VMs, support plans, people, and the cost of running two platforms during a migration (usually the largest omitted line). Use the <a href=\"" + BASE + "simulator/\">simulator</a> to change the usage pattern, and the <a href=\"/learn/data-systems/platform/cost/calculator/\">Databricks cost calculator</a> for Databricks in more detail.") + CHECK_NOTE)}
{sec("rules", "What to do", "Four rules that hold on all three (my analysis)", ul([
"Import for hot pages and shared dashboards; DirectQuery only where freshness or per-viewer security demands it.",
"Aggregate tables or materialized views for any page that scans billions of rows.",
"Separate compute for Import refresh, DirectQuery and data science, so one cannot starve the others.",
"Set budgets, auto-stop and scan limits before anyone connects a report."]))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ4))}"""
    return url, shell("performance-and-cost/", "", inner, ""), FAQ4


# =============================================================== PAGE 5: worst cases
SCENARIOS = [
    ("1. Morning rush: 200 to 400 people open one heavy DirectQuery page within a minute", (2, "Queues; concurrency scaling adds cost"), (3, "Athena quotas, no cache, gateway bottleneck"), (2, "Queue then more clusters; extra DBUs"), "Simulator; load script, 200 parallel runs"),
    ("2. A 40-visual page with no aggregates over billions of rows", (2, "Auto materialized views help; sort keys"), (3, "Full scans: slow and $5 per TB"), (2, "Clustering and caches help; scans still cost"), "Load script with the real SQL"),
    ("3. Engine idle overnight, first users arrive", (2, "No documented resume figure; forums report slow first load"), (1, "Serverless; nothing to wake (gateway still must be up)"), (1, "Serverless seconds (third-party); classic minutes"), "Measure first query after 2 h idle"),
    ("4. Shared credential or Import, then a user changes region", (2, "RLS only if SSO mapping works; else Power BI role"), (3, "Gateway role for all; rebuild RLS in Power BI"), (2, "UC applies only with SSO (preview); Import stale until refresh"), "3 test users, row counts per mode"),
    ("5. Month end: 50 Import refreshes plus live users", (2, "Refresh competes with queries unless isolated"), (2, "Scan cost; gateway CPU"), (2, "Separate warehouse advised; refresh holds compute"), "Schedule the real refreshes on a test capacity"),
    ("6. A model outgrows its limit (Import size, or a Direct Lake guardrail)", (2, "Import and DirectQuery only; add aggregates"), (3, "Direct Lake route fails (no DirectQuery fallback on OneLake)"), (2, "Same fallbacks; Direct Lake only through shortcut"), "Grow a test model past the limit"),
    ("7. Same metric defined in DAX and in the platform, they disagree", (2, "Views plus DAX"), (2, "DAX plus nothing else"), (2, "Metric view plus DAX; test fixes it"), "Same-number test on 5 KPIs"),
    ("8. A data scientist pulls a huge extract during live dashboards", (2, "Isolate with a second workgroup or datashare"), (1, "Spark reads files; engines isolated"), (1, "Separate compute, same files"), "Run extract during the load test"),
    ("9. Team adopts Direct Lake on AWS data for speed", (1, "Not available, so no exposure (and no benefit)"), (3, "Cross-cloud reads, no catalog rules, fails on limits"), (3, "Same: shortcut, bypass, egress, capacity"), "Cost a cold terabyte read"),
    ("10. Late data and a 3-year backfill", (2, "Reload into managed storage, then vacuum and sort"), (2, "Rewrite Iceberg files; compaction automatic"), (1, "MERGE, restore and time travel on Delta"), "Backfill 1 month, time it"),
    ("11. Cost runaway: an always-on warehouse, or a report refreshing every minute", (2, "Pay per second; frequent refresh keeps it awake"), (3, "Scan billing has no ceiling unless limits are set (check)"), (2, "Idle warehouses and double bill; auto-stop and budgets"), "Set a budget alarm, then break it"),
    ("12. A new AI use case asks the same numbers a different way", (3, "No semantic layer or governed chat"), (3, "Quick topics in preview; no metric layer"), (1, "Metric views, Genie, one catalog"), "Ask 20 questions of the same data"),
]


def page_worst():
    url = SITE + BASE + "worst-cases/"
    rows = [(s[0], s[1], s[2], s[3], s[4]) for s in SCENARIOS]
    tot = [sum(s[i][0] for s in SCENARIOS) for i in (1, 2, 3)]
    total_row = [("Total (lower is better)", (2, str(tot[0])), (2, str(tot[1])), (2, str(tot[2])), "")]
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Worst cases</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · same bad day, three architectures</p>
<h1>Twelve worst cases, compared</h1>
<p class="lede">Feature lists hide how architectures fail. Here every architecture faces the same twelve bad days. Each cell gives a rating and the reason. The ratings are my judgement from the documented limits, so change them when your own tests disagree.</p>
<div class="box"><b>How to read it.</b> <span class="tag">1</span> copes, <span class="tag">2</span> painful but manageable, <span class="tag">3</span> breaks or needs a redesign. Assumes DirectQuery on hot pages; Import for those pages makes scenarios 1 to 3 easier everywhere. Scenario 9 rates A as 1 only because Direct Lake is not an option there.</div>
{sec("matrix", "The matrix", "Scenario by architecture", tb(["Worst case", "A. Redshift", "B. S3 Tables + Athena", "C. Databricks", "Cheapest way to test it"], rows + total_row, last_v=False, sev_cols=(1, 2, 3)))}
{sec("read", "What it says (my analysis)", "Reading the totals", ul([
f"<b>B scores worst ({tot[1]})</b> as a Power BI serving path: no native connector, a gateway for everything, no viewer identity, no metric layer, and scan billing without a ceiling. It scores well on storage-side cases (3, 8, 10), which is why it works as the storage layer under A or C.",
f"<b>C scores best ({tot[2]})</b>, mainly on ML and AI, backfills and isolation. It does not escape the Power BI limits (1, 2, 4, 5, 6, 9), because they come from Power BI.",
f"<b>A is in between ({tot[0]})</b>: safest for BI, weakest for AI.",
"<b>The totals do not say 'move'.</b> Scenarios that matter most to a Power BI-heavy client (1, 2, 4, 6) rate the same or worse on C than on A once Power BI is the front end. That is the argument for a staged, hybrid path."]))}
{sec("each", "One drawing each", "Three of the cases pictured", fig(D.d_queue(), "Case 1: the rush becomes a queue.") + fig(D.d_rls(), "Case 4: whose identity reaches the engine.") + fig(D.d_two_places(), "Case 7: two definitions, two numbers."))}
{sec("next", "Test them", "Run them cheaply", p(f'The <a href="{BASE}test-plan/">cheap test plan</a> shows how to run cases 1, 2, 3, 4, 8 and 11 for a few dollars, and the <a href="{BASE}simulator/">simulator</a> models 1, 2 and 11.'))}"""
    return url, shell("worst-cases/", "", inner, ""), []


# =============================================================== PAGE 6: conversational UI
CONV_ROWS = [
    ("Databricks Genie (C)", "Genie agents, Genie Code, Genie Ontology, Slack and Teams apps are GA. Answers use metric views and Unity Catalog rules for the asker. Power BI semantic models can be an external knowledge source (Beta).", "Answers over Databricks data only; no link into Power BI's DAX in production yet", "Wins for governed data questions"),
    ("Power BI Copilot and Fabric data agent (any)", "Answers from your Power BI semantic model, so definitions match reports. Data agent is GA and can be exposed over MCP; the Fabric IQ MCP is Microsoft's recommended consumption path.", "Needs a paid Fabric F2+ or P1+ capacity; quality depends on a well-described model; no help with raw lakehouse data", "Wins for questions about existing reports"),
    ("AWS-native (A or B)", "Amazon Quick topics (multi-dataset topics, public preview) and Bedrock calls from Redshift SQL are building blocks.", "No governed chat product over Redshift or S3 Tables; no metric layer; you assemble it", "Weakest today"),
]

FAQ6 = [
    ("Which architecture is best for a conversational data interface?", "Databricks (C) has the most complete governed chat product today (Genie over metric views and Unity Catalog rules). Power BI Copilot and data agents are strongest when the questions are about the Power BI models people already trust. AWS-native options are building blocks rather than a finished product. No independent accuracy comparison exists."),
    ("Should the model write SQL against raw tables?", "No. Reliable systems let the model choose from certified metrics and typed tools, so the number comes from a governed definition, not from free SQL."),
]


def page_conv():
    url = SITE + BASE + "conversational-ui/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Conversational UI</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · ask in plain words</p>
<h1>Conversational UI: who wins?</h1>
<p class="lede">People will soon ask their data questions in a chat box. Which architecture gives answers that match the reports, respect security and cost sensibly? There is no clean winner: it depends on which semantic layer you make the source of truth. No independent accuracy benchmark exists, so this is a judgement from documented features.</p>
{sec("table", "The options", "What each offers (Dec 2026)", tb(["Option", "What it is", "Limits", "Verdict"], CONV_ROWS) + CHECK_NOTE)}
{sec("verdict", "Verdict (my analysis)", "Who wins, and the catch", ul([
"<b>For questions about data in the platform, C wins:</b> Genie sits on the same governed metrics and the same row and column rules as dashboards and SQL.",
"<b>For questions about numbers in existing reports, Power BI wins:</b> a data agent over the Power BI model answers in the report's own definitions. It needs Fabric capacity.",
"<b>The catch:</b> a company that runs both will sooner or later get two answers to one question. That is the two-semantic-layers problem again; the worst-case matrix rates it.",
"<b>The rule that avoids it:</b> the model never writes free SQL. It picks from certified metrics through typed tools, and one place owns each KPI. Which place that is (Power BI model or platform metric view) is the real architecture decision.",
"A and B can reach the same result by building the pieces (a semantic layer such as dbt MetricFlow or a Power BI model, plus Bedrock agents), but you own the assembly."]))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ6))}"""
    return url, shell("conversational-ui/", "", inner, ""), FAQ6


# =============================================================== PAGE 7: ML and AI
ML_ROWS = [
    ("Notebooks and distributed compute", "SageMaker Unified Studio notebooks; Query Editor v2; data pulled over JDBC or the Data API, or UNLOAD to S3", "SageMaker Unified Studio, EMR Serverless, Glue; reads files directly", "Notebooks, serverless GPU (AI Runtime, GA Oct 2026, A10 and H100, Ray), jobs"),
    ("Feature store", "None native; SageMaker Feature Store separately", "SageMaker Feature Store (Lake Formation and Iceberg offline store)", "Feature engineering in Unity Catalog (confirm current GA labels)"),
    ("Experiment tracking and registry", "SageMaker, separate", "Managed MLflow on SageMaker", "MLflow 3, models in Unity Catalog"),
    ("Model serving", "Redshift ML (CREATE MODEL through SageMaker)", "SageMaker endpoints, Bedrock", "Model Serving, Foundation Model APIs, AI Gateway (renamed Unity Gateway)"),
    ("Vectors and search", "None native", "S3 Vectors (GA Dec 2025), Bedrock Knowledge Bases; OpenSearch for hybrid", "AI Search (formerly Vector Search)"),
    ("Agents", "Bedrock calls from SQL (no extra Redshift charge)", "Bedrock AgentCore and agents, you wire governance", "Agent Bricks (GA, parts Beta), Genie, Databricks Apps, Lakebase Postgres (GA Jan 2026)"),
    ("Governance", "Redshift permissions, Lake Formation for the lake", "Lake Formation, Glue, SageMaker Catalog", "Unity Catalog across data, models, features and agents"),
    ("Burden to run", "Lowest", "Highest (8 to 12 services, separate IAM and billing)", "Medium; one platform, fast-changing, many Beta items and renames"),
]

FAQ7 = [
    ("Is Redshift enough for data science and AI?", "It is enough for SQL-centred analytics and calling models from SQL. Data scientists usually export data to S3 or read through JDBC, and feature stores, model serving and agents are separate AWS services. Also, Python user-defined functions in Redshift reached end of support after 30 June 2026, so teams must move to Lambda functions."),
    ("Is the AWS-native lakehouse a real alternative to Databricks for ML?", "Every part exists (notebooks, MLflow, feature store, Bedrock, vectors), but as separate services with separate IAM, catalog and billing. The integration is yours. Databricks bundles them under one governance model, at the cost of a fast-moving surface where many features are Beta or renamed."),
]


def page_ml():
    url = SITE + BASE + "ml-ai/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › ML and AI</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · ready for ML and AI</p>
<h1>ML and AI engineering: what each architecture gives you</h1>
<p class="lede">This is the strongest argument for a lakehouse, and the part Power BI does not care about. Data scientists want open files, big compute, features, models and agents on governed data. Dec 2026 status, with the honest weaknesses.</p>
{sec("table", "Capability by capability", "What you get", tb(["Capability", "A. Redshift", "B. AWS-native lakehouse", "C. Databricks"], ML_ROWS, last_v=False) + CHECK_NOTE)}
{sec("honest", "Honest weaknesses", "Where each one hurts", ul([
"<b>A:</b> data copied out for ML; no governed chat; Python UDF end of support after 30 June 2026.",
"<b>B:</b> you integrate everything; Athena cannot read Iceberg version 3; skills and operations load is the highest.",
"<b>C:</b> two bills (DBUs and AWS); many features Beta or renamed in the last year (Databricks One became Genie One, Vector Search became AI Search); official DBU rates are hard to read from the pricing pages; the sub-second BI warehouse type (Lakehouse//RT) is Beta with vendor-only claims.",
"<b>All:</b> ML readiness is not free. It needs data engineering, a catalog and an evaluation habit, whichever platform."]))}
{sec("hybrid", "The pattern most clients land on (my analysis)", "A lakehouse for ML, a warehouse engine for BI", fig(D.d_hybrid(), "One copy of the data in open tables; Databricks for ETL, ML and AI; Redshift or Databricks SQL serving Power BI.")
 + p("Redshift can query Unity Catalog Iceberg tables through Glue catalog federation without copying data, and Unity Catalog can read Glue Iceberg tables. Limits: only tables Unity Catalog serves as Iceberg qualify (managed Iceberg, or Delta with UniForm); foreign Iceberg tables are read-only in Databricks; governance splits between Unity Catalog and Lake Formation. The pattern has sourced precedent from an AWS customer story (an airline querying Databricks-managed data from Redshift), but no independent survey measures how common it is."))}
{sec("best", "Best architecture for ML engineering (my analysis)", "Ranked, with the reason", tb(["Rank", "Architecture", "Why", "Cost of choosing it"], [
    ("1", "C. Databricks lakehouse (or D if you also serve Direct Lake)", "Notebooks, serverless GPU, feature engineering, MLflow, model serving, agents and vector search under one governance model (Unity Catalog)", "Two bills; many features Beta or renamed in the last year"),
    ("2", "B. AWS-native lakehouse", "Every part exists (SageMaker, managed MLflow, Bedrock, S3 Vectors) on open Iceberg data", "You integrate 8 to 12 services, each with its own IAM and billing"),
    ("3", "A. Redshift alone", "Good for SQL features and calling models from SQL (Redshift ML)", "Data scientists export data; feature store, serving and agents are separate services")], last_v=False))}
{sec("noredshift", "Is a design without Redshift correct?", "Yes for ML; it moves the BI estate", p("A lakehouse with no warehouse is a standard, widely deployed pattern: raw files land in S3, Delta tables are built in layers (bronze, silver, gold), Databricks SQL serves BI, and ML reads the same tables. The ML path has seven steps: <b>land raw files</b>, <b>build gold tables</b>, <b>engineer features</b> (feature tables in Unity Catalog), <b>train</b> (notebooks, serverless GPU, MLflow tracking), <b>register the model</b> (Unity Catalog), <b>serve it</b> (Model Serving or batch scoring into gold), <b>monitor and evaluate</b>. No step needs Redshift.")
 + p("<b>What removing Redshift costs (my analysis).</b> Every Power BI report that reads Redshift must be repointed and re-tested; SQL and stored procedures must be rewritten; row-level security must be rebuilt; the connector changes. Power BI itself is unaffected: its models, DAX and visuals stay. The staged hybrid defers that work: ML goes on the open tables now, and BI marts move one domain at a time only if a pilot proves a gain. Evidence of moves is on the <a href='" + BASE + "company-map/'>company map</a>.")
 + p("<b>Conversational AI.</b> The best architecture depends on the question source: Databricks Genie over metric views for platform data, Power BI Copilot or a Fabric data agent for report questions. See <a href='" + BASE + "conversational-ui/'>Conversational UI</a> and <a href='" + BASE + "genie/'>why Genie is not winning broadly</a>."))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ7))}"""
    return url, shell("ml-ai/", "", inner, ""), FAQ7


# =============================================================== PAGE 9: test plan
LOADTEST = '''"""Same burst, any engine. Prints p50/p95 and total seconds. Cost is up to you: keep N small first.

   pip install databricks-sql-connector redshift_connector pyathena
   ENGINE=databricks|redshift|athena  N=200  PARALLEL=50  SQL_FILE=page.sql python loadtest.py
Credentials come from environment variables or your own config, never from this file.
"""
import os, time, statistics, concurrent.futures as cf

ENGINE = os.environ["ENGINE"]
N = int(os.environ.get("N", "100"))
PAR = int(os.environ.get("PARALLEL", "50"))
SQLS = [s.strip() for s in open(os.environ["SQL_FILE"]).read().split(";") if s.strip()]  # one visual per statement


def connect():
    if ENGINE == "databricks":
        from databricks import sql
        return sql.connect(server_hostname=os.environ["DBX_HOST"], http_path=os.environ["DBX_HTTP_PATH"],
                           access_token=os.environ["DBX_TOKEN"])
    if ENGINE == "redshift":
        import redshift_connector
        return redshift_connector.connect(host=os.environ["RS_HOST"], database=os.environ["RS_DB"],
                                          user=os.environ["RS_USER"], password=os.environ["RS_PASSWORD"])
    from pyathena import connect as ac
    return ac(s3_staging_dir=os.environ["ATHENA_OUT"], region_name=os.environ["AWS_REGION"], work_group=os.environ.get("ATHENA_WG", "primary"))


def one(i):
    t0 = time.time()
    try:
        conn = connect()
        cur = conn.cursor()
        cur.execute(SQLS[i % len(SQLS)])
        cur.fetchall()
        conn.close()
        return time.time() - t0, None
    except Exception as e:  # queue rejections and quota errors are findings, count them
        return time.time() - t0, type(e).__name__


if __name__ == "__main__":
    start = time.time()
    with cf.ThreadPoolExecutor(PAR) as ex:
        res = list(ex.map(one, range(N)))
    ok = sorted(t for t, e in res if e is None)
    errs = [e for _, e in res if e]
    print(f"{ENGINE}: {len(ok)}/{N} ok, errors={len(errs)} {set(errs)}")
    if ok:
        print(f"p50={statistics.median(ok):.1f}s p95={ok[int(len(ok)*0.95)-1]:.1f}s wall={time.time()-start:.0f}s")
'''

TEST_ROWS = [
    ("What SQL does Power BI send, and how many queries per page?", "Power BI Desktop (free): Performance Analyzer on your heaviest page, then read the engine's query history", "$0", "Number of queries and the SQL for each visual"),
    ("Does the morning rush queue? (case 1)", "Load script, N=200 parallel, one engine at a time, auto-stop set to 1 minute", "Redshift Serverless 8 RPU for 1 hour = $3; Databricks Small for 1 hour = about $8; Athena cents", "p50 and p95 per engine, errors"),
    ("Is the page too heavy? (case 2)", "Replay the page's real SQL as the SQL file, on a few GB of generated data with one skewed key", "Cents to a few dollars", "Scan size and time per query"),
    ("Cold start after idle? (case 3)", "Let the engine idle 2 hours, run one query, record time to first row", "Under $1", "Wake-up seconds"),
    ("Security leak? (case 4)", "A tiny entitlements table, three test users, one report in Import, DirectQuery shared and DirectQuery SSO; compare row counts", "Almost $0", "Which mode shows which rows to whom"),
    ("ML job beside dashboards? (case 8)", "Start a large extract during the load test", "Same as case 1", "Dashboard p95 with and without the extract"),
    ("Does the bill runaway? (case 11)", "Set a budget alarm and a scan limit, then deliberately break it", "Under $5", "Whether the guardrail triggers"),
]

FAQ9 = [
    ("How can I test these limits without spending a lot?", "Use Power BI Desktop (free) to capture the real SQL, a small generated dataset, and one short burst per engine with auto-stop at one minute. Each engine burst costs a few dollars. Redshift Serverless offers a $300, 90-day trial credit."),
]


def page_test():
    url = SITE + BASE + "test-plan/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Cheap test plan</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · test the worst cases</p>
<h1>A cheap test plan: see the limits for a few dollars</h1>
<p class="lede">You do not need all three architectures at scale. Most limits come from how Power BI sends queries, how an engine queues them, and what each Power BI mode copies. Small, short bursts show these. The same script runs the same test on every engine, so numbers can be compared.</p>
<div class="warn"><b>Before you start.</b> Set a budget alarm and auto-stop first. Use a test account or workspace, never production. The script below has not been run against your accounts; test it with N=5 first. Free-tier limits change, so check what the free Databricks tier allows before relying on it.</div>
{sec("plan", "What to run", "Seven tests and what they cost", tb(["Question", "Cheapest way", "Rough cost", "You get"], TEST_ROWS, last_v=False))}
{sec("script", "The script", "One burst, any engine", C.code(LOADTEST, "Needs your own connection settings in environment variables. Errors are counted, because a rejected query is a result.")
 + p("Keep a short list of the page's real SQL (one statement per visual) in a file. Capture it from Power BI Desktop's Performance Analyzer or from the engine's query history."))}
{sec("pbi", "On the Power BI side", "Four checks with no cloud cost", ul([
"<b>Performance Analyzer</b> in Desktop: time per visual, split into DAX query, visual display and other.",
"<b>DAX Studio</b> Server Timings: formula-engine time against storage-engine time.",
"<b>Same-number test:</b> run the same measure through the model and the platform definition, compare.",
"<b>Same-rows test:</b> run a test user through each Power BI mode and the engine, compare row counts."]))}
{sec("sim", "Then model it", "Simulator", p(f'Try the same cases in the <a href="{BASE}simulator/">simulator</a>, then replace its assumptions with what you measured.'))}
{sec("faq", "FAQ", "Questions people ask", C.faq(FAQ9))}"""
    return url, shell("test-plan/", "", inner, ""), FAQ9


# =============================================================== PAGE 10: simulator
def page_sim():
    url = SITE + BASE + "simulator/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Simulator</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · try the rush</p>
<h1>Simulator: a morning rush on each architecture</h1>
<p class="lede">Choose a Power BI mode and an architecture, set how many people open how heavy a page, and see where queries pile up and what the month costs. <b>This is a model, not a measurement.</b> Its engine numbers are assumptions taken from the documented limits; replace them with your own test results.</p>
<div class="sim">
<div class="btns">Presets: <button data-preset="calm">Calm day</button><button data-preset="rush">Morning rush</button><button data-preset="worst">Worst case</button></div>
<div class="grid2"><div>
<label>Architecture<select id="arch"><option value="redshift">A. Redshift</option><option value="lake">B. S3 Tables + Athena</option><option value="dbx">C. Databricks</option></select></label>
<label>Power BI mode<select id="mode"><option value="dq">DirectQuery</option><option value="import">Import</option><option value="directlake">Direct Lake</option></select></label>
<label>People opening the page at once: <b id="v1"></b><input type="range" id="users" min="5" max="600" value="200"></label>
<label>Visuals per page<input type="range" id="visuals" min="3" max="60" value="20"></label>
<label>Queries per visual<input type="range" id="qpv" min="1" max="3" step="0.1" value="1.3"></label>
<label>Queries Power BI lets run at once per person<input type="range" id="par" min="1" max="12" value="6"></label>
<label>Rush window (seconds)<input type="range" id="win" min="10" max="300" value="60"></label>
<label><input type="checkbox" id="heavy"> Heavy queries (3x slower, no aggregates)</label>
<label><input type="checkbox" id="warm" checked> Engine already awake</label>
<label><input type="checkbox" id="q200"> Athena: use the us-east-1 quota of 200 queries (default elsewhere is 20)</label>
</div><div>
<h3 style="margin-top:0">Monthly usage for the cost table</h3>
<label>Active viewers per day<input type="number" id="dv" value="200" min="1"></label>
<label>Pages each<input type="number" id="ppv" value="3" min="1"></label>
<label>Hours awake per day<input type="number" id="ho" value="10" min="1" max="24"></label>
<label><input type="checkbox" id="astop" checked> Auto-stop is on</label>
<div id="warn" class="warn"></div>
</div></div>
<div id="out"></div>
<div id="cost"></div>
</div>
<p>Reading the output: a long queue and a high p95 mean viewers wait. The model shows the shape of the problem, which is why the same page can be fine on Import and miserable on DirectQuery. See <a href="{BASE}worst-cases/">the worst cases</a> and the <a href="{BASE}test-plan/">test plan</a>.</p>
<h2>The engine assumptions behind the model</h2>
<p>The gap between engines in the simulator comes from these numbers, which are my reading of vendor guidance and not measurements. Change them to what you measure.</p>
{tb(["Engine", "Parallel queries per cluster", "Seconds per dashboard query", "Most clusters", "Scale-out delay", "Source of the number"], [
("Redshift Serverless", "15", "0.8", "4", "20 s", "AWS advises concurrency scaling above about 15 parallel queries; the rest is assumed"),
("Athena on demand", "20 (200 with the switch)", "3.0", "1", "none", "Regional DML quota (200 in us-east-1, 20 in many Regions); time per query assumed, no cache"),
("Databricks SQL serverless", "10", "0.8", "4", "15 s", "Guidance of one cluster per about 10 concurrent queries; the rest is assumed"),
("Power BI memory (Import, Direct Lake)", "40", "0.15", "1", "none", "Assumed; answered inside Power BI")], last_v=False)}
<p>Real engines also cache results, and Power BI throttles by capacity; this model leaves both out, so treat the absolute seconds as a stress picture, not a forecast.</p>
<script src="sim.js"></script>"""
    return url, shell("simulator/", "", inner, ""), []


# =============================================================== rendering
TITLES = {
    "": ("Redshift or a lakehouse with Power BI on top? Three architectures compared", "A client on S3, Redshift and Power BI weighs Redshift, an AWS-native S3 Tables lakehouse and Databricks. How each works inside, Power BI limits, security, concurrency, cost, worst cases, conversational UI and ML/AI readiness."),
    "under-the-hood/": ("Under the hood: a Power BI click on Redshift, S3 Tables and Databricks", "What happens between a click and a number: Import, DirectQuery and Direct Lake, gateways, queues and security, traced on each architecture."),
    "power-bi-limits/": ("Power BI limits on Databricks, Redshift and S3 Tables", "Metric views from Power BI, Direct Lake on AWS, single sign-on, DirectQuery row and time limits, connector changes and network paths, with status as of December 2026."),
    "semantic-and-security/": ("Business logic and row-level security in Power BI and the platform", "What happens when meaning and permissions live in both Power BI and Redshift, S3 Tables or Databricks, and the pattern that works."),
    "performance-and-cost/": ("Power BI concurrency, performance and cost on Redshift, Athena and Databricks", "Why one click becomes many queries, each engine's limits, and the monthly cost of every arrangement under one stated usage pattern."),
    "worst-cases/": ("Twelve worst cases for Power BI on Redshift, S3 Tables and Databricks", "The same twelve bad days applied to three architectures, with ratings, reasons and the cheapest way to test each."),
    "conversational-ui/": ("Conversational UI over data: Genie, Power BI Copilot or AWS?", "Who wins at chat over data across Redshift, S3 Tables and Databricks, and why the semantic layer decides."),
    "ml-ai/": ("ML and AI readiness: Redshift vs AWS-native lakehouse vs Databricks", "Capability-by-capability comparison for data science, features, serving, vectors and agents, with honest weaknesses."),
    "evidence/": ("Who migrated, who runs Power BI on Databricks, and what benchmarks exist", "Named migrations, customers, benchmarks and practitioner lessons, each labelled as vendor, partner, analyst or independent."),
    "test-plan/": ("A cheap test plan for Power BI worst cases on three architectures", "Seven tests, a load script and a few dollars to see queueing, cold start, security and cost behaviour on Redshift, Athena and Databricks."),
    "power-bi-basics/": ("How Power BI works: semantic model, storage modes, VertiPaq and capacity explained", "A from-zero explainer with one worked example: what a click does, the engine inside Power BI, Import, DirectQuery, Direct Lake and composite with numbers, semantic layers, performance objects and licences."),
    "dashboard-demo/": ("A Power BI report opened up: fact, dimensions, KPIs and filters", "An interactive sales report with slicers and KPIs that shows the DAX, the SQL and the data scanned behind each visual in Import, DirectQuery, Direct Lake and composite modes."),
    "direct-lake/": ("Direct Lake explained: how it works, limits, cost, and S3 Delta to OneLake to Power BI", "How Direct Lake reads Delta tables, why it is fast, the capacity guardrails and prices, security, limitations, and whether Databricks Delta on S3 through OneLake is a proven path."),
    "why-gaps/": ("Why Direct Lake over S3 differs from native OneLake, and why Power BI cannot use metric views", "Why Direct Lake is fast but not magic, how S3 shortcuts differ from data stored in OneLake, and why Databricks metric views cannot be queried by Power BI, with evidence labels and what to do."),
    "import-and-metric-views/": ("Power BI Import on Databricks with and without a metric view, the SQL, workarounds and dbt", "Hop by hop Import from Unity Catalog Delta, why a metric view fails with Power BI-generated SQL, four workarounds with examples, whether dbt works, production evidence, cost and performance."),
    "all-paths/": ("All paths from raw S3 to Power BI: Redshift, S3 Tables, Databricks and OneLake compared", "Twelve paths end to end with data movement, who processes the query, where the semantic model and security live, concurrency by number of users, pros and cons with numbers."),
    "concerns/": ("Functional and non-functional concerns for Redshift, S3 Tables and Databricks with Power BI", "A checklist of what each architecture can do and how well: modes, semantic layer, concurrency, cold start, scale, cost, security, operations, lock-in and migration effort."),
    "paths-simulator/": ("Path simulator: data movement, processing and monthly cost for every Power BI route", "An in-browser model that shows gigabytes moved per hop and monthly cost for twelve routes from raw S3 to Power BI, including Direct Lake through OneLake."),
    "cost-examples/": ("Sample cost estimations for Power BI on Redshift, S3 Tables, Databricks and OneLake", "Three sample estates and twelve paths each, with storage, compute, data leaving AWS and Fabric capacity broken out, from one stated model."),
    "why-move/": ("Why companies leave Amazon Redshift, and why others stay", "Reasons stated in public ranked by frequency, with sources and their type, reasons to stay, and a symptom-to-cure table for a Power BI-heavy client."),
    "genie/": ("Databricks AI/BI Genie: why is it not getting wider success?", "What the evidence says about Genie adoption and accuracy: a Microsoft test from 9.5% to 88.5%, Databricks' own curation guidance, cost, and the gaps in public data."),
    "company-map/": ("Which company runs which architecture: Redshift, S3 Tables, Databricks and Direct Lake", "Named companies and their own published papers for each architecture, with what they reported, who wrote it and whether the page was opened."),
    "simulator/": ("Simulator: a Power BI morning rush on Redshift, Athena and Databricks", "An in-browser model of concurrency, latency and monthly cost for Import, DirectQuery and Direct Lake on each architecture."),
}


def render(slug, url, body, qa):
    title, desc = TITLES[slug]
    crumbs = [("BI and analytics", f"{SITE}/concepts/semantic-layer/"), ("Redshift vs lakehouse", SITE + BASE)]
    if slug:
        crumbs.append((title, url))
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    if qa:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    head = CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(title, desc, url, body, head)


def main():
    import shutil
    fns = {"": page_decision, "under-the-hood/": page_hood, "power-bi-limits/": page_limits, "semantic-and-security/": page_logic,
           "performance-and-cost/": page_perf, "worst-cases/": page_worst, "conversational-ui/": page_conv, "ml-ai/": page_ml,
           "test-plan/": page_test, "simulator/": page_sim}
    import rvl_directlake as DL
    import rvl_evidence2 as E2
    import rvl_demo as DM
    import rvl_gaps as GP
    import rvl_import as IM
    fns.update({"power-bi-basics/": lambda: DL.page_basics(sys.modules[__name__]), "direct-lake/": lambda: DL.page_dl(sys.modules[__name__]),
                "all-paths/": lambda: DL.page_paths(sys.modules[__name__]), "concerns/": lambda: DL.page_concerns(sys.modules[__name__]),
                "paths-simulator/": lambda: DL.page_pathsim(sys.modules[__name__]), "company-map/": lambda: E2.page_map(sys.modules[__name__]),
                "why-move/": lambda: E2.page_why(sys.modules[__name__]), "genie/": lambda: E2.page_genie(sys.modules[__name__]),
                "import-and-metric-views/": lambda: IM.page(sys.modules[__name__]), "why-gaps/": lambda: GP.page(sys.modules[__name__]), "dashboard-demo/": lambda: DM.page_dashboard(sys.modules[__name__]), "cost-examples/": lambda: DM.page_costs(sys.modules[__name__])})
    try:
        import rvl_evidence as EV
        fns["evidence/"] = lambda: EV.page(sys.modules[__name__])
    except ImportError:
        print("rvl_evidence not written yet: skipping evidence page")
    for slug, fn in fns.items():
        url, body, qa = fn()
        out = ROOT / BASE.strip("/") / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(render(slug, url, body, qa))
        print("rvl ->", out / "index.html")
    sim = ROOT / BASE.strip("/") / "simulator"
    shutil.copy(ROOT / "_tools" / "rvl_sim" / "sim.js", sim / "sim.js")
    (ROOT / "_tools" / "rvl_sim" / "loadtest.py").write_text(LOADTEST)
    for slug, js in (("paths-simulator", "paths.js"), ("dashboard-demo", "dashboard.js")):
        shutil.copy(ROOT / "_tools" / "rvl_sim" / js, ROOT / BASE.strip("/") / slug / js)


if __name__ == "__main__":
    main()
