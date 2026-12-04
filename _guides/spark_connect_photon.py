"""SparkContext, Spark Connect and Photon: what each is, and what falls back from Photon but still costs Photon.
One page at /learn/sparkcontext-spark-connect-photon/.

    python3 _guides/spark_connect_photon.py      (then python3 _site/nav.py and python3 _site/seo.py)

Body text lives in _guides/spark_connect_photon/body.html (s1..s10); drawings and the measured tables are built here.
The measured run is _guides/spark_connect_photon/demo.py; it writes results.json, which fills s4 and s6.
Re-run with ~/CostIntelligence1/.venv/bin/python and a PYTHONPATH holding pandas, pyarrow, grpcio, grpcio-status and
googleapis-common-protos (the 4 Dec 2026 run used a scratch folder; the venv has none of them).
Photon is not measured: it exists only on Databricks, and no Databricks run was made for this page.
"""
import json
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
SLUG = "sparkcontext-spark-connect-photon"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-04"
DIR = Path(__file__).parent / "spark_connect_photon"
BODY = DIR / "body.html"
DEMO = DIR / "demo.py"
RESULTS = DIR / "results.json"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t

TITLE = "SparkContext, Spark Connect and Photon: what each one is, and when Photon falls back"
DESC = ("SparkContext and Spark Connect are two ways to reach Spark; Photon is a faster engine that runs the plan. Explained with drawings and a real "
        "run of twelve calls both ways, why Photon does not need Spark Connect, what falls back from Photon but is still billed at the Photon rate, and how to check.")

QA = [
    ("Does Photon need Spark Connect?", "No. Photon replaces operators in the physical plan on the executors. It never sees how the plan arrived, so it works with a classic SparkContext on a dedicated cluster as well as with Spark Connect. They only appear together on serverless, which uses Spark Connect and always has Photon on."),
    ("What is the difference between SparkContext and Spark Connect?", "SparkContext is the driver's own connection to the cluster, and your code runs in the same process as it. Spark Connect makes your code a thin client that sends a description of each query to a Spark server over gRPC; the client has no SparkContext, so RDDs, broadcast variables, accumulators and JVM access are not available."),
    ("Why does spark.sparkContext fail on Databricks serverless?", "Serverless uses Spark Connect. On a Spark Connect client, spark.sparkContext raises a NOT_IMPLEMENTED error, because the SparkContext lives on the server, not in your notebook. Use DataFrame and SQL APIs instead, or a dedicated access mode cluster for code that truly needs the SparkContext."),
    ("If part of a query falls back from Photon, do I still pay for Photon?", "On classic compute, yes. Photon raises the DBU rate for the whole cluster for every minute it runs, whatever share of the work Photon actually did. On SQL warehouses and serverless, Photon is always on and part of the price."),
    ("What makes Photon fall back?", "Python and Scala UDFs, RDD code, typed Dataset lambdas, expressions or data types Photon does not support, some non-Parquet sources and some streaming operators. Driver-side work such as collect or pandas never runs in Photon at all."),
]

RELATED = [
    ("Photon and every cache", "/learn/databricks-compute/photon-and-caches/"),
    ("How billing works: DBUs, SKUs, autoscaling", "/learn/databricks-compute/how-billing-works/"),
    ("Choosing compute: serverless, classic, warehouses", "/learn/databricks-compute/choosing-compute/"),
    ("Spark driver out of memory", "/learn/spark-driver-out-of-memory/"),
    ("PySpark and the JVM", "/learn/how-delta-works/python-and-jvm/"),
    ("Reading query plans and the Spark UI", "/learn/how-delta-works/plan-and-ui/"),
    ("AQE, Photon, Predictive Optimization", "/learn/databricks-interview/aqe-photon-po/"),
]

CASE_NOTE = {
    "df_agg": "DataFrame aggregate", "sql": "SQL", "conf": "Change a SQL setting", "python_udf": "Python UDF",
    "pandas_udf": "pandas UDF", "cache": "Cache a DataFrame", "topandas": "To pandas", "sparkcontext": "Get the SparkContext",
    "rdd": "RDD from a DataFrame", "parallelize": "RDD from a Python list", "accumulator": "Accumulator", "jvm": "Reach the Java object",
}


def d_where():
    i = t(250, 24, "Classic: your code lives in the driver", 16, "middle")
    i += t(750, 24, "Spark Connect: your code is a client", 16, "middle")
    i += bx(60, 44, 380, 92, [], "r")
    i += bx(80, 70, 160, 52, ["Your Python"], "w", 14) + bx(260, 70, 160, 52, ["SparkContext", "+ planner"], "w", 14)
    i += t(250, 62, "Driver machine (one process family)", 13, "middle")
    i += ar(242, 96, 258, 96)
    i += bx(560, 56, 160, 66, ["Your Python", "(client, no JVM)"], "w", 14)
    i += bx(800, 44, 180, 92, ["Spark server", "SparkContext", "+ planner"], "r", 14)
    i += ar(722, 82, 798, 82, label="plan (protobuf)", lx=760, ly=74) + ar(798, 108, 722, 108, dash=True, label="results", lx=760, ly=126)
    for k in range(3):
        i += bx(40 + k * 140, 190, 125, 60, [f"Executor {k + 1}", "Photon or Java"], "g", 15)
        i += bx(540 + k * 150, 190, 135, 60, [f"Executor {k + 1}", "Photon or Java"], "g", 15)
        i += ar(250, 138, 100 + k * 140, 188) + ar(890, 138, 605 + k * 150, 188)
    i += '<line x1="500" y1="40" x2="500" y2="260" stroke="#111" stroke-width="1" stroke-dasharray="4 6"/>'
    i += t(500, 285, "Both sides end in the same place: a plan run on executors, by Photon or by Spark's Java engine.", 15, "middle")
    return svg(1000, 300, "Left, classic: your Python, the SparkContext and the planner sit together on the driver machine, which sends tasks to three executors. Right, Spark Connect: your Python is a separate client with no JVM; it sends a plan as protobuf to a Spark server holding the SparkContext and planner, and gets results back. In both, executors run the plan with Photon or with Spark's Java engine.", i)


def d_connect():
    steps = [("1", "You write", "df.filter(...).groupBy()", "b"), ("2", "Client records", "a plan, no data", "w"),
             ("3", "Action: send", "protobuf over gRPC", "y"), ("4", "Server plans", "and runs the job", "r"), ("5", "Rows stream", "back to the client", "g")]
    i = ""
    for k, (n, a, b, f) in enumerate(steps):
        x = 10 + k * 198
        i += bx(x, 40, 178, 74, [f"{n}  {a}", b], f, 16)
        if k < 4:
            i += ar(x + 180, 77, x + 196, 77)
    i += t(500, 150, "Nothing runs until step 3. Wrong column names may only show up then.", 15, "middle")
    return svg(1000, 165, "Five steps of Spark Connect: you write DataFrame code; the client only records a plan; on an action it sends the plan as protobuf over gRPC; the server plans and runs the job; rows stream back. Nothing runs until the action, so some errors appear late.", i)


def d_matrix():
    i = t(330, 24, "Photon off", 16, "middle") + t(720, 24, "Photon on", 16, "middle")
    i += t(80, 95, "Classic", 16, "middle") + t(80, 115, "SparkContext", 13, "middle")
    i += t(80, 200, "Spark", 16, "middle") + t(80, 220, "Connect", 16, "middle")
    cells = [(150, 40, ["Open-source Spark", "Databricks dedicated cluster,", "Photon box unticked"], "w"),
             (540, 40, ["Databricks dedicated cluster,", "Photon box ticked"], "g"),
             (150, 150, ["Open-source Spark Connect", "(the s4 run), standard access", "cluster without Photon"], "w"),
             (540, 150, ["Serverless, SQL warehouses*,", "standard access cluster", "with Photon"], "g")]
    for x, y, lines, f in cells:
        i += bx(x, y, 360, 96, lines, f, 17)
    i += t(500, 275, "All four exist. *SQL warehouses take SQL only, but the engine story is the same.", 14, "middle")
    return svg(1000, 290, "A two by two grid. Rows: classic SparkContext, Spark Connect. Columns: Photon off, Photon on. Classic without Photon: open-source Spark or a Databricks dedicated cluster with Photon unticked. Classic with Photon: a dedicated cluster with Photon ticked. Connect without Photon: open-source Spark Connect, as in the run on this page, or a standard access cluster without Photon. Connect with Photon: serverless, SQL warehouses and standard access clusters with Photon. All four combinations exist.", i)


def d_fallback():
    ops = [("Scan Delta", "g"), ("Filter", "g"), ("to rows", "y"), ("Python UDF", "r"), ("to columns", "y"), ("Aggregate", "g"), ("Write", "g")]
    i = t(500, 24, "One query, one cluster, one Photon rate", 16, "middle")
    for k, (name, f) in enumerate(ops):
        x = 10 + k * 141
        i += bx(x, 50, 125, 60, [name], f, 14)
        if k < len(ops) - 1:
            i += ar(x + 127, 80, x + 139, 80)
    i += t(150, 140, "Photon (native, column batches)", 14, "middle") + t(570, 140, "Normal Spark engine and a Python worker", 14, "middle")
    i += t(850, 140, "Photon again", 14, "middle")
    i += bx(10, 165, 980, 44, ["The DBU meter runs at the Photon rate for the whole cluster, through every box, the slow ones included."], "w", 14)
    return svg(1000, 225, "A query plan: scan Delta and filter run in Photon; a conversion turns column batches into rows; a Python UDF runs on the normal Spark engine with a Python worker; another conversion turns rows back into columns; aggregate and write run in Photon again. The DBU meter runs at the Photon rate for the whole cluster through every step.", i)


def results():
    return json.loads(RESULTS.read_text())


def results_table(r):
    cl = {c["id"]: c for c in r["classic"]["cases"]}
    rows = []
    for c in r["connect"]["cases"]:
        a, b = cl[c["id"]], c

        def cell(x):
            ok = x["status"] == "ok"
            return f'<td class="v {"pursue" if ok else "drop"}">{"Works" if ok else "Fails"}</td>'
        why = "" if b["status"] == "ok" else f'<br><span style="font-size:12.5px">{E(b["detail"])}</span>'
        rows.append(f'<tr><td>{E(CASE_NOTE[c["id"]])}<br><code>{E(c["code"])}</code></td>{cell(a)}{cell(b)}<td>{"" if b["status"] != "ok" else E(b["detail"])}{why}</td></tr>')
    return ('<div class="tw"><table class="t"><tr><th>Call</th><th>Classic</th><th>Spark Connect</th><th>Connect result or error</th></tr>'
            + "".join(rows) + "</table></div>")


PLAN_TITLES = [("builtin", "Built-in functions only: every operator inside a generated-code stage"),
               ("python_udf", "A Python UDF: BatchEvalPython sits outside the stage, twice"),
               ("pandas_udf", "A pandas UDF: ArrowEvalPython, cheaper hand-over, still outside"),
               ("rdd", "A DataFrame made from an RDD: Scan ExistingRDD, opaque to the engine")]


def plans(r):
    m = r["classic"]["plan_markers"]
    return "".join(f'<h3 style="font-size:16px">{E(title)}</h3><pre class="code">{E(chr(10).join(m[k]))}</pre>' for k, title in PLAN_TITLES)


def fill(r):
    rep = {
        "{{WHERE}}": fig(d_where(), "Two ways to reach Spark; the engine on the executors is a separate choice."),
        "{{CONNECT}}": fig(d_connect(), "Spark Connect sends a description of the query, not your code."),
        "{{MATRIX}}": fig(d_matrix(), "How you reach Spark and which engine runs the plan are independent."),
        "{{FALLBACK}}": fig(d_fallback(), "Illustration, not a measured plan: the shape of a Photon fallback."),
        "{{RESULTS}}": results_table(r),
        "{{PLANS}}": plans(r),
        "{{PROTO_BYTES}}": str(r["connect"]["proto_bytes"]),
        "{{PROTO}}": E(r["connect"]["proto_text"].strip()),
        "{{SPARK}}": E(r["spark"]), "{{PYTHON}}": E(r["python"]),
        "{{DEMO}}": E(DEMO.read_text()),
    }
    html = BODY.read_text()
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › SparkContext, Spark Connect and Photon</p>
<p class="eyebrow" style="margin-top:22px">Data engineering · Spark and Databricks compute</p>
<h1>{E(TITLE)}</h1><p class="lede">{E(DESC)}</p>
{fill(results())}
<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(QA)}</section>
<section id="next"><p class="eyebrow">Next</p><h2>Where to go next</h2><p>Related on this site: {rel}</p><p><a href="/data-engineering/">All data engineering</a></p></section></div>"""
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]
    head = B.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(TITLE, DESC, url, body, head)


def build_all():
    return {f"learn/{SLUG}/index.html": render()}


def main():
    for rel, html in build_all().items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)
        print("spark connect + photon ->", path)


if __name__ == "__main__":
    main()
