"""Data platform cost best practices: one front page at /learn/data-platform-cost-best-practices/.

    python3 _guides/cost_best_practices.py

It is the short answer with links down: compute detail lives on /learn/databricks-compute/, the estimate on the
calculator. Dollar rates come from _tools/dbx_cost/prices.json, and the hidden-cost example is computed at build
time by running the calculator's own model (needs node), so the page cannot drift from the calculator.
The query-plan signs and the billing SQL were not run for this page; the page says so.
"""
import json
import subprocess
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import bi_choice as B  # noqa: E402  (drawing kit + CSS)
import components as C  # noqa: E402

wb = C.wb
SITE = wb.SITE
SLUG = "data-platform-cost-best-practices"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-08"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t
# verdict cells hold sentences here, so let them wrap; long code scrolls inside its box
FIT = "<style>.bi table.t td.v{white-space:normal}.bi pre{overflow-x:auto}</style>"
PRICES = json.loads((ROOT / "_tools/dbx_cost/prices.json").read_text())
CALC = "/learn/data-systems/platform/cost/calculator/"
ANALYTICS = ('<script data-goatcounter="https://cleandataengineering.goatcounter.com/count" async '
             'src="//gc.zgo.at/count.js"></script>')

TITLE = "Data platform cost best practices: workload, compute, data model, query plan"
DESC = ("How to keep a data platform cost optimal: what decides the bill, which compute suits each workload, how to size a cluster, "
        "the data model and layout choices that cut cost, what to look for in a query plan, and the hidden costs, with a link to a free cost calculator.")

MODEL_JS = """
const fs = require('fs'), root = process.argv[1];
global.window = {DBX_PRICES: JSON.parse(fs.readFileSync(root + '/_tools/dbx_cost/prices.json'))};
global.document = {readyState: 'loading', addEventListener() {}, querySelector() { return null; }};
global.location = {hash: ''};
require(root + '/_tools/dbx_cost/calculator.js');
const r = window.DBX_MODEL.model(Object.assign({}, window.DBX_MODEL.state));
console.log(JSON.stringify({total: r.total, lines: r.lines.filter(l => l.hidden).map(l => ({name: l.name, usd: l.usd}))}));
"""

# calculator line name -> (group shown on this page, why it hides, fix)
HIDDEN = {
    "Bronze tables": ("Bronze history", "Bronze keeps every change, and nobody sets an end date.", "Decide how long you really need to replay; expire the rest."),
    "Monitoring dashboards by teams": ("Monitoring dashboards", "Each team builds its own cost and health dashboards, refreshed all night.", "One shared warehouse; refresh hourly in business hours."),
    "Dev and test environments": ("Dev and test compute", "It is not production, so nobody watches it.", "Tag by environment; small compute, auto-stop, sampled data."),
    "Backfills": ("Backfills", "Planned as a one-off, then repeated after releases.", "Estimate each backfill and run it as its own tagged job."),
    "Old file versions (time travel)": ("Old file versions", "Every merge leaves old files until VACUUM removes them.", "Shorter time travel where you never replay."),
    "Table maintenance (OPTIMIZE, VACUUM, statistics)": ("Table maintenance", "It runs in the background.", "Let predictive optimization decide; drop tables nobody reads."),
    "Dev and test storage": ("Dev and test storage", "Copies of production stay after the work ends.", "Samples or shallow clones, with an expiry."),
    "Failed runs and retries": ("Failed runs and retries", "The job succeeded in the end, so nobody looks back.", "Fix the most frequent failures; cap retries."),
    "Data quality monitoring": ("Data quality monitoring", "Switched on per table, billed per profile run.", "Monitor the tables someone acts on."),
    "Data sent out": ("Data sent out", "It sits on the cloud bill, not the Databricks bill.", "Keep readers in the same region; share instead of copying out."),
    "Storage requests": ("Storage requests", "Many small files mean many reads and writes.", "Compact; avoid over-partitioning."),
}

# costs that do not show in the calculator's default example but appear with other settings
HIDDEN_MORE = [
    ("Warehouse awake outside business hours", "Scheduled refreshes each look cheap and together keep it on.", "Refresh in a batch; short auto-stop."),
    ("Idle all-purpose clusters", "People stop typing; the cluster keeps billing.", "Short auto-termination, enforced by cluster policy."),
    ("Cluster start-up on classic compute", "You pay for the machines while they boot, on every run.", "Share one job cluster across tasks, use pools, or go serverless."),
    ("NAT gateway traffic", "Storage traffic routed through NAT is charged per GB.", "Add an S3 gateway endpoint."),
    ("AI endpoints left running", "Vector search and serving endpoints can bill while idle.", "Delete what is unused; check scale-to-zero rules."),
]

PRACTICES = [
    ("Know the bill before tuning", "Tag every job, pipeline and warehouse; list the top 10 costs.", "Tuning whatever someone complained about."),
    ("Match compute to the workload", "Scheduled work on jobs compute; SQL on a warehouse.", "Scheduled jobs on an all-purpose cluster."),
    ("Switch off what is idle", "Short auto-stop and auto-termination.", "A warehouse awake all night for a few refreshes."),
    ("Process only what changed", "Incremental ingestion, merge and refresh.", "Full reload every run."),
    ("Run as often as the business reads", "Daily if it is read daily.", "Every 15 minutes because it sounds better."),
    ("Read less data", "Select needed columns; filter on clustering columns.", "SELECT * over the whole history."),
    ("Move and rewrite less data", "Broadcast small tables; cluster merge keys.", "Large shuffles and whole-table rewrites."),
    ("Size from evidence", "Check spill, CPU and queueing, then change one thing.", "Adding workers whenever a job is slow."),
    ("Delete what nobody uses", "Unused tables, dashboards, endpoints and clones.", "Maintaining tables with no readers."),
    ("Measure after every change", "Cost per run, before and after.", "Assuming the change saved money."),
]

DRIVERS = [
    ("How much data is read", "Longer runs, bigger compute", "Layout, filters, column selection, statistics"),
    ("How much data is moved (shuffle)", "Network, disk spill, longer runs", "Join strategy, data model, skew handling"),
    ("How much data is rewritten", "Merge and update time, old file versions", "Append where possible, clustering, deletion vectors"),
    ("How often it runs", "Every run pays a fixed overhead again", "Schedule to match how the result is used"),
    ("How long compute stays on", "Idle hours cost the same as busy hours", "Auto-stop, job clusters, triggered pipelines"),
    ("The rate per unit", "Same work, different price", "Compute type, Photon, spot, discounts"),
]

# (workload, compute, price key or None, why, drop)
WORKLOADS = [
    ("Scheduled batch ETL", "Job cluster, or serverless jobs", "jobs_classic", "Starts for the run and ends with it. Lower rate than all-purpose.", "All-purpose cluster"),
    ("Short, frequent runs (every few minutes)", "Serverless jobs", "jobs_serverless", "No boot time paid on each run.", "A new classic cluster each time"),
    ("Large, steady, long ETL", "Classic job cluster, spot workers", "jobs_classic", "Spot cuts the machine part; price it against serverless.", "On-demand everything, never compared"),
    ("Always-on streaming", "Classic job cluster, fixed size", "jobs_classic", "Predictable load; no idle to save.", "All-purpose cluster"),
    ("Streaming that can wait minutes", "Triggered pipeline or triggered stream", "jobs_serverless", "Compute stops between triggers.", "Continuous mode by habit"),
    ("BI dashboards", "Serverless SQL warehouse", "sql_serverless", "Starts in seconds, so auto-stop can be short.", "Long auto-stop"),
    ("Ad-hoc SQL by analysts", "Serverless SQL warehouse, small", "sql_serverless", "Bursty use with long gaps.", "One large warehouse for everyone"),
    ("Notebook exploration", "Serverless notebook, or small all-purpose with auto-termination", "all_purpose_classic", "Interactive and short-lived.", "A shared cluster that never stops"),
    ("Machine learning on GPU", "Dedicated cluster with GPU machines", "all_purpose_classic", "Needs a specific machine.", "A CPU cluster running for days"),
]

MACHINES = [
    ("General purpose", "Ordinary ETL with filters and modest joins", "Start here"),
    ("Memory optimized", "Spill, wide joins, large aggregations, heavy caching", "When the profile shows spill"),
    ("Compute optimized", "CPU-heavy work on little data per core: parsing, scoring", "When CPU is full and memory is not"),
    ("Storage optimized", "Repeated reads of the same data, large spill that cannot be avoided", "When local disk cache pays"),
    ("GPU", "Training and some inference", "Only for code that uses a GPU"),
]

SIZING = [
    ("Job is slow, CPU busy, no spill", "Add workers", "More tasks run at once."),
    ("Spill to disk", "More memory per core, or more shuffle partitions", "More workers of the same shape give each task the same memory."),
    ("One task far longer than the rest", "Fix skew", "A bigger cluster still waits for that task."),
    ("Driver out of memory", "Stop pulling data to the driver", "Remove collect() and toPandas() on large data."),
    ("Warehouse queries wait in a queue", "Add clusters (scale out)", "Concurrency problem."),
    ("One warehouse query is slow, no queue", "Fix the query, then size up", "A single heavy query needs a bigger size, not more clusters."),
    ("Heavy SQL or DataFrame work", "Try Photon, compare cost per run", "Higher DBU rate; it pays only if the run gets enough faster."),
]

MODEL = [
    ("Fix the grain of each fact table", "One row means one thing, so queries need no DISTINCT and no repeat aggregation.", "Mixed grains in one table"),
    ("Star schema for gold", "Small dimensions can be broadcast, so the large fact table is not shuffled.", "Long chains of normalised joins at query time"),
    ("Pre-aggregate what is read often", "Dashboards scan thousands of rows, not billions.", "Every tile scanning the raw fact table"),
    ("Cluster by the columns you filter and join on", "Whole files are skipped. Prefer liquid clustering for new tables.", "Partitioning by a high-cardinality column"),
    ("Keep files healthy", "Many tiny files cost requests and planning time.", "Never compacting a streaming target"),
    ("Right data types; join keys of the same type", "Smaller data, cheaper comparisons, no casting in joins.", "Everything stored as string"),
    ("Keep history only where someone needs it", "SCD2 rewrites and stores more than a current-value table.", "SCD2 on every dimension by default"),
    ("Update incrementally", "Cost follows the size of the change, not the size of the table.", "Rebuilding gold from scratch each night"),
]

PLAN_SIGNS = [
    ("PartitionFilters and PushedFilters are empty on the scan", "The whole table is read", "Filter on partition or clustering columns; do not wrap them in functions"),
    ("ReadSchema lists many columns you do not use", "Extra bytes read", "Select only what you need"),
    ("Files read is close to files total (query profile)", "Layout does not help this query", "Change clustering columns; compact"),
    ("Many Exchange steps", "Each is a shuffle across the network", "Filter and aggregate earlier; model to join less"),
    ("SortMergeJoin where one side is small", "Both sides shuffled and sorted", "Broadcast the small side; refresh statistics"),
    ("CartesianProduct or BroadcastNestedLoopJoin", "Rows multiply", "Add the missing equality join condition"),
    ("Rows out of a join far above rows in", "Exploding join", "Remove duplicate keys; aggregate before joining"),
    ("BatchEvalPython or ArrowEvalPython", "Rows leave the engine for Python, and Photon cannot run that step", "Use built-in functions"),
    ("Spill metrics above zero", "Memory per task too small", "More partitions, fix skew, or memory-optimized machines"),
    ("Max task time many times the median", "Skew", "Check adaptive query execution; split or salt the hot key"),
]

SQL = """SELECT u.sku_name,
       u.usage_metadata.job_id,
       u.usage_metadata.warehouse_id,
       SUM(u.usage_quantity * p.pricing.default) AS list_cost_usd
FROM system.billing.usage u
JOIN system.billing.list_prices p
  ON  u.sku_name = p.sku_name AND u.cloud = p.cloud
  AND u.usage_start_time >= p.price_start_time
  AND (p.price_end_time IS NULL OR u.usage_start_time < p.price_end_time)
WHERE u.usage_date >= current_date() - INTERVAL 30 DAYS
GROUP BY ALL
ORDER BY list_cost_usd DESC
LIMIT 20;"""

PLAN_CODE = """EXPLAIN FORMATTED
SELECT c.region, SUM(s.amount) AS sales
FROM sales s JOIN customer c ON s.customer_id = c.customer_id
WHERE s.sale_date >= '2026-11-01'
GROUP BY c.region;"""

QA = [
    ("What decides the cost of a data platform?", "How much data is read, moved and rewritten, how often the work runs, how long compute stays switched on, and the rate per unit of that compute. Storage, network and unplanned work such as retries, dev and test, and backfills come on top."),
    ("Which compute is cheapest for scheduled ETL on Databricks?", "A job cluster or serverless jobs, not an all-purpose cluster. Between those two it depends on run length and shape, so compare cost per run on your own job."),
    ("What are the hidden costs of a data platform?", "Old history and file versions, dev and test, monitoring dashboards, backfills, failed runs and retries, table maintenance, idle clusters and warehouses, cluster start-up, network traffic and endpoints left running."),
    ("Does adding workers always make a Spark job cheaper or faster?", "No. It helps when there are enough tasks to share. It does not fix spill caused by too little memory per core, or one skewed task."),
]

RELATED = [
    ("Databricks cost calculator", CALC),
    ("Cost and FinOps: end to end and per hop", "/learn/data-systems/platform/cost/"),
    ("Cost map: workloads, compute and DBU rates", "/learn/databricks-compute/cost-by-workload/"),
    ("Choosing compute", "/learn/databricks-compute/choosing-compute/"),
    ("Serverless vs classic", "/learn/serverless-vs-classic-compute/"),
    ("Cost-saving hacks", "/learn/databricks-compute/cost-saving-hacks/"),
    ("How billing works", "/learn/databricks-compute/how-billing-works/"),
    ("Gold data modelling", "/learn/gold-data-modelling/"),
    ("Exploding joins", "/learn/exploding-join-nested-arrays/"),
    ("Cost fundamentals", "/learn/fundamentals/cost/"),
]


def hidden_example():
    out = subprocess.run(["node", "-e", MODEL_JS, str(ROOT)], capture_output=True, text=True, check=True).stdout
    r = json.loads(out)
    r["lines"].sort(key=lambda x: -x["usd"])
    r["hidden"] = sum(x["usd"] for x in r["lines"])
    return r


def table(head, rows):
    return ('<div class="tw"><table class="t"><tr>' + "".join(f"<th>{E(h)}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(rows_) + "</tr>" for rows_ in rows) + "</table></div>")


def td(x, cls=""):
    return f'<td class="{cls}">{E(x)}</td>' if cls else f"<td>{E(x)}</td>"


def plain(head, rows, classes=()):
    return table(head, [[td(c, classes[i] if i < len(classes) else "") for i, c in enumerate(r)] for r in rows])


def d_drivers():
    i = t(500, 22, "Where the money comes from", 17, "middle")
    i += bx(390, 38, 220, 46, ["Monthly bill"], "y", 17)
    for x, label, f in [(10, "Compute", "b"), (260, "Storage", "g"), (510, "Network", "w"), (760, "Hidden work", "r")]:
        i += ar(500, 86, x + 115, 122) + bx(x, 124, 230, 42, [label], f, 16)
    for x, lines in [(10, ["hours on  x  rate per hour", "hours = work done + idle"]), (260, ["tables, history,", "old file versions, logs"]),
                     (510, ["data between regions,", "out of the cloud, via NAT"]), (760, ["retries, backfills,", "dev, test, monitoring"])]:
        i += bx(x, 180, 230, 62, lines, "w", 14)
    i += t(500, 275, "Work done = data read + data moved + data rewritten, times how often it runs", 15, "middle")
    return svg(1000, 290, "The monthly bill splits into four parts. Compute: hours switched on times the rate per hour, where hours are work done plus idle. Storage: tables, history, old file versions and logs. Network: data between regions, out of the cloud and through NAT. Hidden work: retries, backfills, dev, test and monitoring. Work done is data read, moved and rewritten, times how often it runs.", i)


def d_choose():
    i = t(500, 22, "Pick compute by asking who is waiting", 17, "middle")
    cols = [(10, "Nobody: a schedule", ["Job cluster or", "serverless jobs"]),
            (260, "A dashboard or analyst", ["SQL warehouse,", "short auto-stop"]),
            (510, "An engineer exploring", ["Notebook compute,", "auto-termination"]),
            (760, "Events, all the time", ["Streaming: triggered", "if minutes are fine"])]
    for x, q, a in cols:
        i += bx(x, 40, 230, 48, [q], "y", 14) + ar(x + 115, 90, x + 115, 122) + bx(x, 124, 230, 62, a, "g", 15)
    return svg(1000, 200, "Four cases. A schedule with nobody waiting: job cluster or serverless jobs. A dashboard or analyst waiting: SQL warehouse with short auto-stop. An engineer exploring: notebook compute with auto-termination. Events arriving all the time: streaming, triggered if minutes are fine.", i)


def hidden_section():
    r = hidden_example()
    share = round(r["hidden"] / r["total"] * 100)
    rows = []
    for line in r["lines"]:
        name, why, fix = HIDDEN[line["name"]]
        usd = "under $5" if line["usd"] < 5 else f"${line['usd']:,.0f}"
        rows.append((name, usd, why, fix))
    return (f'<p><a class="btn" href="{CALC}">Open the free Databricks cost calculator</a></p>'
            "<p>It estimates the platform hop by hop (Databricks on AWS, list prices) and marks the lines that rarely make it into a plan as <b>hidden cost</b>.</p>"
            f'<div class="box"><p><b>Its default example</b> (about 30 TB, serverless pipelines, one batch a day, 150 dashboard users) comes to '
            f'<b>${r["total"]:,.0f} a month</b>, of which <b>${r["hidden"]:,.0f} ({share}%)</b> is hidden cost. '
            "These are model estimates from assumed settings, not a measured bill. Change the settings to yours.</p></div>"
            + plain(("Hidden cost", "In the example, per month", "Why it hides", "Fix"), rows)
            + "<h3>Others that appear with different settings</h3>"
            + plain(("Hidden cost", "Why it hides", "Fix"), HIDDEN_MORE))


def body_sections():
    price_rows = []
    for work, compute, key, why, drop in WORKLOADS:
        p = PRICES["dbu"][key]
        note = "" if p["label"].startswith("SQL") or "Serverless" in p["label"] else " + machines"
        price_rows.append((work, compute, f"${p['premium']:.2f}{note}", why, drop))
    S = B.sec
    return "".join([
        S("s1", "The short answer", "Ten practices", plain(("Practice", "Do this", "Not this"), PRACTICES, ("", "", ""))),
        S("s2", "Understand the bill", "What decides cost",
          fig(d_drivers(), "Most of what you can change is the work done and the time compute stays on.")
          + plain(("Driver", "What it does to the bill", "What you control"), DRIVERS)),
        S("s3", "Workload first", "Workload type and the compute that suits it",
          fig(d_choose(), "Start from the workload, not from the cluster you already have.")
          + plain(("Workload", "Pursue", "List rate per DBU", "Why", "Drop"), price_rows, ("", "v pursue", "", "", "v drop"))
          + f"<p>Rates are Premium plan, AWS us-east-1, from the calculator's price list dated {E(PRICES['as_of'])}; some come from third-party summaries. "
          "A DBU is Databricks' unit of compute per hour. A lower rate is not a lower bill: classic compute also pays the cloud for the machines, "
          "and the rate shown for notebooks is the classic all-purpose one. See the <a href=\"/learn/databricks-compute/cost-by-workload/\">cost map</a> for worked monthly examples.</p>"),
        S("s4", "Right cluster type", "Choose the machine, then the size",
          plain(("Machine family", "Good for", "When to pick it"), MACHINES)
          + "<h3>What you see, and what to change</h3>" + plain(("What you see", "Change", "Why"), SIZING)
          + '<div class="box"><p><b>Defaults to set by policy:</b> auto-termination on every interactive cluster, a maximum size on autoscaling, '
          "required cost tags, and spot for batch workers that can be retried (keep the driver on demand).</p></div>"),
        S("s5", "Data model", "The model and layout decide how much work every query does",
          plain(("Pursue", "Why it saves", "Drop"), MODEL, ("v pursue", "", "v drop"))),
        S("s6", "Query plan", "Read the plan before buying a bigger cluster",
          "<p>Run <code>EXPLAIN FORMATTED</code> before a query, and after it open the query profile (SQL warehouse and serverless) or the Spark UI (classic).</p>"
          f"<pre><code>{E(PLAN_CODE)}</code></pre>"
          + plain(("What you see in the plan or profile", "What it means", "Fix"), PLAN_SIGNS)
          + "<p>Operator names differ a little between engines (Photon prefixes its own) and versions. These signs were not re-run for this page.</p>"),
        S("s7", "Calculator", "The cost calculator and the hidden costs", hidden_section()),
        S("s8", "Keep it that way", "A monthly routine",
          "<ol><li>List the 20 largest costs for the last 30 days.</li><li>Give each one an owner and a workload type.</li>"
          "<li>Check each against the compute table above and fix the largest mismatch first.</li>"
          "<li>For the slowest of them, read the query plan.</li><li>Next month, compare cost per run.</li></ol>"
          f"<pre><code>{E(SQL)}</code></pre>"
          "<p>This shows list price, not your discounted rate, and leaves out the cloud's own bill for classic machines, storage and network. "
          "The query was not run for this page.</p>"),
    ])


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Data platform cost best practices</p>
<p class="eyebrow" style="margin-top:22px">Cost engineering · one page, with links down</p>
<h1>{E(TITLE)}</h1><p class="lede">{E(DESC)}</p>
<p>Examples use Databricks on AWS. The ideas carry to other platforms; the product names and prices do not.</p>
{body_sections()}
<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(QA)}</section>
<section id="next"><p class="eyebrow">Next</p><h2>Go deeper</h2><p>{rel}</p></section></div>"""
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]
    head = B.CSS + FIT + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + ANALYTICS
    return wb.page(TITLE, DESC, url, body, head)


def main():
    path = ROOT / "learn" / SLUG / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render())
    print("cost best practices ->", path)


if __name__ == "__main__":
    main()
