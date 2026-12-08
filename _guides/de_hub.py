"""The Data Engineering hub at /data-engineering/: every data engineering page on the site, leader-first.

    python3 _guides/de_hub.py      (then python3 _site/nav.py and python3 _site/seo.py)

Agreed with the owner on 10 Nov 2026: pages move into streams in the menu (Data Engineering, AI
Engineering, ...) instead of one long Courses list; URLs never change. This hub is the stream's landing
page. Order: the story (Data systems), architecture guides, tools and simulators, delivering projects,
key concepts (from _paths/concepts.py ROLE_GROUPS), then learning paths by platform.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("data_systems_hub", ROOT / "_guides" / "data_systems.py")
ds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ds)
sys.path.insert(0, str(ROOT / "_paths"))
from concepts import CARDS, ROLE_GROUPS  # noqa: E402
from data import DISCIPLINES, PLATFORMS  # noqa: E402

E, wb, SITE = ds.E, ds.wb, ds.SITE
URL = f"{SITE}/data-engineering/"

STORY = [
    ("Data systems, end to end", "/learn/data-systems/", "rose", "Start here. Upstreams, the data platform and downstreams on one page, then a page per block and per hop with the questions to chase, what breaks in production and the decisions."),
    ("Upstreams: know your sources", "/learn/data-systems/upstreams/", "grey", "85 questions to ask about every source, streams included, with the reason for each; APIs, files, joins, and where the answers go."),
    ("The data platform, whole", "/learn/data-systems/platform/", "silver", "Five hops along the medallion and 24 cross-cutting concerns, with layout, environments and cost pages."),
]
GUIDES = [
    ("Forward deployed engineer roadmap", "/forward-deployed/", "One starting page for the data and AI forward deployed engineer: the role on one picture, four phases, eight tracks, and links into every guide."),
    ("Data engineering fundamentals", "/learn/fundamentals/", "Six plain-words mind-map guides: performance, cost, processing, security, storage and database families, with the CostSherlock rules that catch each mistake."),
    ("Performance fundamentals", "/learn/fundamentals/performance/", "Where the time goes in a data job: disk vs memory vs network, tasks, shuffles, layout, compression, waiting, and why gold exists."),
    ("Cost fundamentals", "/learn/fundamentals/cost/", "Where data platform money goes: idle and oversized compute, wasteful queries, storage growth, refresh frequency, egress, anomalies."),
    ("Processing fundamentals", "/learn/fundamentals/processing/", "How data jobs run: lazy plans, partitions, shuffles, batch vs streaming, state, idempotency, and when one machine is enough."),
    ("Security fundamentals", "/learn/fundamentals/security/", "Identity, secrets, encryption, classification, masking, audit and safe sharing, as a checklist you can walk."),
    ("Storage fundamentals", "/learn/fundamentals/storage/", "Files plus a ledger: formats, compression, partitioning and clustering, table logs, updates, maintenance and tiers."),
    ("Database families", "/learn/fundamentals/database-families/", "Relational, NoSQL, MPP, open table formats, object storage, graph and vector: what each is built for and how to choose."),
    ("Where data engineering time goes", "/learn/where-data-engineering-time-goes/", "Understanding what the source data means takes more hours than writing code. Two charts of where the time goes, and how to win the non-technical hours back."),
    ("Data platform architecture", "/learn/data-platform-architecture/", "How we build it: control plane, metadata, three services, streaming lane, agents that only suggest."),
    ("Delta Lake vs Iceberg on Databricks", "/learn/delta-vs-iceberg/", "Same Parquet, two contents pages; which Databricks features differ (change data feed, streaming, pipelines, lineage, masks) and which to pick on AWS."),
    ("Gold data modelling: grain, keys, facts and dimensions", "/learn/gold-data-modelling/", "Kimball done right on a lakehouse: grain first, surrogate vs business keys, SCD2 joins, every kind of fact, the bus matrix, schemas, materialize or pre-aggregate and at what grain, fast Power BI, joining and grain problems."),
    ("Silver to gold: the harness that builds facts and dimensions", "/learn/silver-to-gold/", "One harness for every fact: incremental loading and watermarks, windows, completeness and restatements, late data, history load, reloads and bad batches, pure builds tested on a synthetic world, troubleshooting and regression."),
    ("Declarative or not: Spark Declarative Pipelines, open source and on Databricks", "/learn/spark-declarative-pipelines/", "What declarative pipelines are, open-source SDP vs Lakeflow, what each costs (serverless vs classic), where declarative helps and where not, bronze to silver, silver to gold, and with a harness."),
    ("SCD Type 2: AUTO CDC or our own PySpark?", "/learn/scd2-auto-cdc-vs-pyspark/", "CDC input or full snapshots: when Lakeflow AUTO CDC is right, when to write the MERGE ourselves, clean tested code for both, and the cost."),
    ("Gold harness spec: facts and SCD2 dimensions from silver", "/learn/gold-harness-spec/", "Requirements, design and low-level design for one harness that builds every gold table as robustly as AUTO CDC: watermarks, triggers, keys, late data, pure functions, record-drop checks."),
    ("Iceberg lakehouse on AWS with Databricks: who owns the catalog?", "/learn/iceberg-lakehouse-aws-databricks/", "The whole platform with every concern, then AWS-owned (S3 Tables, Glue, Lake Formation) vs Unity Catalog-owned designs: who can write, what each restricts, every concern compared, case studies and the winner."),
    ("AWS-native vs Databricks lakehouse, with limitations", "/learn/databricks-vs-aws-lakehouse/", "S3 Tables, Glue and EMR against Unity Catalog, Delta and UniForm: format, compute, upkeep, pipelines, Power BI, governance, lineage, orchestration, cost, a scorecard and the documented limitations."),
    ("Who maintains your tables", "/learn/table-maintenance/", "Managed, external and AWS-managed Iceberg tables: who runs compaction and VACUUM, why the catalog pointer decides, and the setup to pick on AWS with Databricks."),
    ("Metric views, taught from zero", "/learn/metric-views/", "Ten pages: the semantic model idea first, then metric views, dbt and Power BI side by side, limits, parts, grain, row-level security, materialization, production and one example end to end."),
    ("Table, view, materialized view or metric view", "/learn/table-view-materialized-view-metric-view/", "Which of the four to use for a business number, with worked examples of the grain problem, ten copies of one formula, fan-out joins and speed, a decision chart and a verdict per scenario."),
    ("Databricks materialized views: refresh, cost, limits", "/learn/materialized-views/", "Where a refresh runs, incremental refresh vs full recompute, refresh policies, what forces a full recompute, cost, a checklist to avoid it, and six ways to see which refresh ran."),
    ("Databricks permissions: who can do what", "/learn/databricks-permissions/", "Five layers from identity to storage, the three admin roles, the USE CATALOG + USE SCHEMA + SELECT rule, ownership vs MANAGE, row filters and ABAC, service principals, and a debugging order."),
    ("Row vs column storage: file formats and databases", "/learn/row-vs-column-storage/", "How row and column layouts differ, how a column store rebuilds a row by position, what a query reads, why updates are awkward, and which to use, with a measured demo."),
    ("Spark driver OutOfMemoryError: what brings data to the driver", "/learn/spark-driver-out-of-memory/", "Which operations pull data back to the driver (collect, toPandas, collectAsMap, broadcast joins and more), which are safe, what else fills the driver, a real PySpark run of each, how to read the error and what to do instead."),
    ("Exploding joins and nested arrays", "/learn/exploding-join-nested-arrays/", "Total per row from a nested array, five ways, measured: explode, join and collect_list against higher-order functions and a map lookup, and how a non-unique reference key doubles rows and totals."),
    ("Data platform cost best practices", "/learn/data-platform-cost-best-practices/", "One page: what decides cost, which compute for each workload, cluster sizing, data model, query plan signs and the hidden costs, with a link to the calculator."),
    ("Databricks serverless vs classic compute", "/learn/serverless-vs-classic-compute/", "How the same job behaves on each: twenty differences, why spill follows memory per core and not the number of workers (measured), what you can still tune, code that breaks when moved, and a verdict per job."),
    ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/", "Two ways to reach Spark and one faster engine: why Photon does not need Spark Connect, twelve calls run both ways, which calls fail on serverless, and what falls back from Photon but is still billed at the Photon rate."),
    ("How reads and writes work in Delta Lake and Spark", "/learn/how-delta-works/", "Eleven picture-first pages measured on a real Delta table: the delta log and Parquet, data skipping, layout, joins, shuffles, the driver, PySpark and the JVM, Photon, query plans, the write paths and why ClickHouse is fast."),
    ("Databricks compute and cost, end to end", "/learn/databricks-compute/", "Thirteen pages with drawings: planes, driver and workers, memory and machine types, SQL warehouses and serverless (who owns it, prod and dev, business units), Photon and every cache, how billing works (DBUs, SKUs, autoscaling), dividing the bill, system tables and what reading them costs, Delta Sharing and cross-region cost, backup and recovery architecture, and cost-saving hacks."),
    ("Databricks interview prep", "/learn/databricks-interview/", "Twenty-one pages for hard data engineering interviews: table maintenance in pictures with real runs, OPTIMIZE and VACUUM, maintenance strategy, slow writes, backup and recovery on Azure, tagging, row-level security, compute choice, joins, skew and salting, AQE and Photon, cost levers, declarative pipelines, Asset Bundles, Lakeflow Connect, UniForm, Vector Search, dbt, ODCS, egress, and a question bank."),
    ("Medallion architecture", "/learn/medallion-architecture/", "Bronze, silver and gold, one order through every layer, nine rules, products per platform."),
    ("Streaming options at a glance", "/learn/streaming/options/", "Every fast-lane and platform-lane option in one table: path, delay, push or pull, Unity Catalog, cost, verdict and why, with links."),
    ("Streaming on AWS and Databricks", "/learn/streaming/", "IoT and ordinary sources, seconds and minutes: roles first, then options per part with pros, cons and a verdict; SCD, DLT, Auto Loader, replays, SLA report, cost."),
    ("Databricks real time: real-time mode and Lakehouse//RT", "/learn/streaming/real-time-mode/", "Real-time mode (GA) moves data in milliseconds; Lakehouse//RT (beta) answers queries in milliseconds. Limits, cost against Flink and DynamoDB, and where each fits."),
    ("Real-time analytics", "/learn/real-time-analytics/", "From a database change to a number on screen in a second: designs, products and cost."),
    ("Test architecture for data", "/learn/data-platform-architecture/testing/", "Unit, contract, data and simulation tests, and where each runs."),
    ("Test strategy in practice", "/learn/data-platform-architecture/test-strategy/", "Seventeen kinds of test on a reference build: when each runs, what blocks a release, what is proven, and how each works."),
    ("Shift left: fail fast on data code", "/learn/shift-left/", "Static and offline checks that catch PySpark and SQL problems before they run."),
    ("AWS + Databricks, and the ETL end to end", "/learn/data-platform-architecture/aws-databricks/", "The whole picture with a product in every box, and one ETL followed end to end."),
]
TOOLS = [
    ("Streaming simulator", "/learn/streaming/sim/", "IoT and database data through the fast lane and the medallion to a live screen and Power BI; then all three lanes over a simulated day."),
    ("Databricks cost calculator", "/learn/data-systems/platform/cost/calculator/", "Whole-platform and per-hop cost, streaming, hidden costs, what drives your bill."),
    ("Source system questionnaire", "/learn/data-systems/upstreams/questionnaire/", "The upstream questions as a printable form for source owners."),
    ("DataTwin Studio", "/learn/data-platform-sim/", "Watch one batch go through a real Spark and Delta Lake platform, then break it."),
    ("Problem Lab", "/learn/data-platform-sim/problems/", "Common data platform problems, reproduced and fixed."),
    ("Performance stories", "/learn/data-platform-sim/performance/", "Why jobs are slow, shown on real runs."),
]
DELIVER = [
    ("The technical anchor", "/learn/technical-anchor/", "The role that holds a data project's technical shape together."),
    ("Discovery", "/learn/technical-anchor/discovery/", "Fail fast for the whole project: the discovery document, beliefs to test, sign-off."),
    ("Project review", "/learn/technical-anchor/project-review/", "Review a data project's documents for gaps at its stage, with the checks."),
    ("Hard problems by layer", "/learn/hard-problems/", "The problems that are still hard at each layer of a data platform."),
]


MORE = [
    ("Spec-driven data platforms", "/leaders/spec-driven/data-platform/", "For leaders: describe the platform in specs, and generate and check the rest."),
    ("DataTwin, explained", "/learn/datatwin/", "Open spec: a fire drill for a data platform, with pretend sources and known answers."),
    ("Clean Data Engineering specs", "/projects/data-eng-specs/", "Open specs for what a data platform must have, be and face."),
    ("Data engineering projects to join", "/projects/?subject=data", "Real projects with a page each: why, architecture, tasks to pick up."),
]


def cards(items, with_fill=False):
    out = ""
    for it in items:
        if with_fill:
            name, href, fill, text = it
            style = f' style="--w:{ds.FILL[fill]}"'
        else:
            name, href, text = it
            style = ""
        out += f'<div class="card"{style}><h3><a href="{href}">{E(name)}</a></h3><p class="one">{E(text)}</p></div>'
    return f'<div class="cards">{out}</div>'


def page():
    de = next(d for d in DISCIPLINES if d["id"] == "data-engineering")
    groups = "".join(
        f'<h3>{E(g)}</h3><div class="ideas">' + "".join(f'<a href="/concepts/{c}/">{E(CARDS[c]["name"])}</a>' for c in ids if c in CARDS) + "</div>"
        for g, ids in ROLE_GROUPS["data-engineering"])
    paths = "".join(f'<a href="/paths/data-engineering/{p}/">{E(PLATFORMS[p])}</a>' for p in de["platforms"])
    body = f"""<p class="crumbs"><a href="/">Home</a> › Data Engineering</p>
<p class="eyebrow" style="margin-top:22px">Stream · free guides, tools and paths</p>
<h1>Data Engineering</h1>
<p class="lede">Everything on this site about building data platforms: the story from sources to dashboards and agents, the architecture guides, tools and simulators, how to deliver data projects, the key concepts, and learning paths for each platform.</p>
<nav class="toc"><b>On this page</b><ol>
<li><a href="#story">Start here: data systems, end to end</a></li><li><a href="#guides">Architecture guides</a></li><li><a href="#tools">Tools and simulators</a></li>
<li><a href="#deliver">Delivering data projects</a></li><li><a href="#more">Specifications, projects, leaders</a></li><li><a href="#concepts">Key concepts</a></li><li><a href="#paths">Learning path by platform</a></li></ol></nav>

<section id="story"><p class="eyebrow">Foundations · shared by every stream</p><h2>Start with the data system, then the platform</h2>
<p>For data leaders first, then builders: the whole data system in one picture, then a page for each part with the questions to chase and the decisions to take.</p>{cards(STORY, True)}</section>

<section id="guides"><p class="eyebrow">Foundations · data platform</p><h2>Architecture guides</h2>{cards(GUIDES)}</section>

<section id="tools"><p class="eyebrow">Data Engineering · practice</p><h2>Tools and simulators</h2>{cards(TOOLS)}</section>

<section id="deliver"><p class="eyebrow">Data Engineering · practice</p><h2>Delivering data projects</h2>{cards(DELIVER)}</section>

<section id="more"><p class="eyebrow">Data Engineering · build with us</p><h2>Open specifications, projects and leaders</h2>{cards(MORE)}</section>

<section id="concepts"><p class="eyebrow">Data Engineering · key concepts</p><h2>Key concepts</h2>
<p>Short pages on the ideas every data engineer uses, whatever the platform. The <a href="/concepts/#a-z">full A to Z</a> covers every stream.</p>{groups}</section>

<section id="paths"><p class="eyebrow">Data Engineering · on your platform</p><h2>Learning path by platform</h2>
<p>Crawl, walk and run on the platform you use, with projects. <a href="/paths/data-engineering/">See the whole path</a>.</p><div class="ideas">{paths}</div></section>"""
    title = "Data Engineering"
    desc = "Free data engineering guides, tools and learning paths: data systems end to end, upstream questions, medallion and platform architecture, a Databricks cost calculator, simulators and key concepts."
    return wb.page(title, desc, URL, body, ds.CSS + ds.ld(title, desc, URL, [("Data Engineering", "/data-engineering/")]))


def main():
    out = ROOT / "data-engineering"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page())
    print("hub ->", out)


if __name__ == "__main__":
    main()
