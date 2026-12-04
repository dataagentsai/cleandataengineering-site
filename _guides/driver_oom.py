"""Driver OutOfMemoryError in Spark: which operations bring data to the driver. One page at /learn/spark-driver-out-of-memory/.

    python3 _guides/driver_oom.py      (then python3 _site/nav.py and python3 _site/seo.py)

Body text lives in _guides/driver_oom/body.html (s1..s10); drawings and the results table are built here.
The measured run is _guides/driver_oom/demo.py (PySpark); it writes driver_oom/results.json, which fills s6.
Re-run the demo with:  ~/CostIntelligence1/.venv/bin/python _guides/driver_oom/demo.py --oom
(toPandas needs pandas; the 4 Dec 2026 run used a scratch PYTHONPATH with pandas 2.2.3, the venv has none.)
"""
import json
import re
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
SLUG = "spark-driver-out-of-memory"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-04"
DIR = Path(__file__).parent / "driver_oom"
BODY = DIR / "body.html"
DEMO = DIR / "demo.py"
RESULTS = DIR / "results.json"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t

TITLE = "Spark driver OutOfMemoryError: which operations bring data to the driver"
DESC = ("Why the Spark driver runs out of memory, explained from zero: the operations that pull data back to the driver (collect, toPandas, collectAsMap, "
        "broadcast joins and more), the safe ones, what else fills the driver, a real PySpark run showing each one, how to read the error, and what to do instead.")

# What each demo case sends to the driver, in plain words, for the results table (ids match demo.py).
TRAVELS = {
    "collect": "Every row",
    "topandas": "Every row, into pandas",
    "rdd_collect": "Every value, pickled into Python",
    "collectasmap": "Every key and value, as a dict",
    "broadcast_big": "The whole big table, to build the broadcast",
    "take": "5 rows",
    "limit_collect": "1,000 rows",
    "count": "One number per partition",
    "agg_collect": "One row per region (4 rows)",
    "broadcast_small": "The 4-row table, to build the broadcast",
    "tolocaliterator": "Every row, but one partition at a time",
    "write": "Only task status; data goes to storage",
}
PULLS_ALL = {"collect", "topandas", "rdd_collect", "collectasmap", "broadcast_big"}

QA = [
    ("What causes OutOfMemoryError on the Spark driver?", "Usually an action that brings a large result back to the driver, such as collect(), toPandas() or collectAsMap(), or a broadcast join whose smaller side is not small. Less often the driver fills with bookkeeping: very long query plans, millions of files to list, or a huge number of tasks."),
    ("Does a broadcast join use driver memory?", "Yes. Spark collects the smaller table to the driver, builds a hash table there, and then sends a copy to every executor. A broadcast join of a large table fails the same way a collect() does."),
    ("Should I increase spark.driver.maxResultSize?", "Only when you know the result is bounded and a little over the limit. As a first fix it just turns a clean error into a real crash. The better fix is to stop bringing the data to the driver: write it from the executors, or aggregate on the cluster first."),
    ("Is toLocalIterator safe?", "Safer than collect, because it fetches one partition at a time, so the driver needs room only for the largest partition. It is slow, since it runs a small job for each partition, and one huge partition still breaks it."),
    ("Is count() or show() dangerous?", "No. count() brings back one number per partition and show() brings back 20 rows by default. Both are safe on any size of table."),
]

RELATED = [
    ("Spark performance: 12 problems", "/learn/data-platform-sim/performance/"),
    ("Spark internals", "/learn/data-platform-sim/spark/"),
    ("Inside Spark: what travels to the driver", "/learn/how-delta-works/inside-spark/"),
    ("PySpark and the JVM", "/learn/how-delta-works/python-and-jvm/"),
    ("Join types", "/learn/databricks-interview/joins/"),
    ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
    ("AQE, Photon, Predictive Optimization", "/learn/databricks-interview/aqe-photon-po/"),
    ("Cluster architecture, memory, machine types", "/learn/databricks-compute/cluster-architecture/"),
    ("Shift left: fail fast on data code", "/learn/shift-left/"),
]


def d_flow():
    i = t(250, 24, "collect(): every partition travels to the driver", 16, "middle")
    i += t(750, 24, "write(): each executor writes its own part", 16, "middle")
    # left panel
    i += bx(160, 40, 180, 56, ["Driver", "one machine"], "r", 15)
    for k in range(3):
        x = 30 + k * 160
        i += bx(x, 180, 130, 50, [f"Executor {k + 1}", "partitions"], "b", 14)
        i += ar(x + 65, 178, 210 + k * 40, 98)
    i += t(250, 262, "All slices land in one memory at once.", 14, "middle")
    i += t(250, 284, "Too big: the driver dies.", 14, "middle")
    # right panel
    i += bx(660, 40, 180, 56, ["Driver", "only hears 'done'"], "w", 15)
    for k in range(3):
        x = 530 + k * 160
        i += bx(x, 140, 130, 50, [f"Executor {k + 1}", "partitions"], "b", 14)
        i += ar(x + 65, 138, 720 + k * 30, 98, dash=True)
        i += ar(x + 65, 192, x + 65, 222)
    i += bx(540, 224, 420, 40, ["Storage: Parquet, Delta, Iceberg"], "g", 14)
    i += t(750, 284, "Data never passes through the driver.", 14, "middle")
    i += '<line x1="500" y1="40" x2="500" y2="290" stroke="#111" stroke-width="1" stroke-dasharray="4 6"/>'
    return svg(1000, 300, "Left: with collect, three executors each send their partitions up to one driver, so all the data lands in one memory. Right: with write, each executor writes its own partitions straight to storage and only tells the driver it is done, shown with dashed arrows.", i)


def d_broadcast():
    i = t(500, 22, "A broadcast join, step by step", 16, "middle")
    for k in range(3):
        i += bx(30, 50 + k * 62, 150, 48, [f"Executor {k + 1}", "piece of table B"], "b", 13)
        i += ar(182, 74 + k * 62, 368, 128)
    i += t(275, 44, "1  collect every piece", 14, "middle")
    i += bx(370, 90, 260, 80, ["Driver", "builds one hash table", "of ALL of table B"], "r", 15)
    i += t(500, 196, "2  the whole table sits in", 14, "middle") + t(500, 214, "driver memory, once", 14, "middle")
    for k in range(3):
        i += bx(820, 50 + k * 62, 150, 48, [f"Executor {k + 1}", "full copy of B"], "y", 13)
        i += ar(632, 128, 818, 74 + k * 62)
    i += t(725, 44, "3  send a copy to each", 14, "middle")
    i += t(500, 258, "Small B (a few MB): fast, no shuffle.  Big B: the driver runs out first.", 15, "middle")
    return svg(1000, 275, "Step 1: each executor sends its piece of table B to the driver. Step 2: the driver builds one hash table holding all of table B. Step 3: the driver sends a full copy to every executor. With a small table this is fast; with a big table the driver runs out of memory first.", i)


def d_memory():
    i = t(500, 22, "What lives on a PySpark driver node", 16, "middle")
    i += bx(20, 40, 600, 190, [], "w")
    i += t(320, 62, "Java process (the JVM)", 15, "middle")
    parts = [("Results of collect", "r"), ("Broadcast tables", "r"), ("Query plans", "y"), ("File lists", "y"), ("Task + UI state", "y")]
    for k, (name, f) in enumerate(parts):
        i += bx(36 + k * 116, 78, 108, 66, [name], f, 13)
    i += t(320, 172, "Heap: spark.driver.memory", 14, "middle")
    i += t(320, 196, "Guard on results: spark.driver.maxResultSize", 14, "middle")
    i += t(320, 218, "Off-heap room: spark.driver.memoryOverhead", 13, "middle")
    i += bx(650, 40, 330, 190, [], "w")
    i += t(815, 62, "Python process", 15, "middle")
    i += bx(670, 78, 140, 66, ["pandas from", "toPandas()"], "r", 13)
    i += bx(825, 78, 140, 66, ["Your lists,", "dicts, files"], "y", 13)
    i += t(815, 172, "Not inside the Java heap.", 14, "middle")
    i += t(815, 196, "Limited only by the machine.", 14, "middle")
    i += t(500, 262, "Pink: rows you asked for.  Butter: bookkeeping that grows with plans, files and tasks.", 14, "middle")
    return svg(1000, 275, "A PySpark driver node runs two processes. The Java process holds results of collect, broadcast tables, query plans, file lists and task and UI state, inside the heap set by spark.driver.memory, with results guarded by maxResultSize. The Python process holds pandas DataFrames from toPandas and your own lists and files, outside the Java heap.", i)


def results():
    return json.loads(RESULTS.read_text())


def results_table(r):
    rows = []
    for c in r["part1"]["cases"]:
        ok = c["status"] == "ok"
        what = "Passed" if ok else "Stopped by the guard"
        if not ok and "maxResultSize" not in c["detail"]:
            what = "Failed: " + c["detail"][:120]
        rows.append(f'<tr><td><code>{E(c["code"])}</code></td><td>{E(TRAVELS[c["id"]])}</td>'
                    f'<td class="v {"pursue" if ok else "drop"}">{what}</td><td>{c["seconds"]:.2f} s</td></tr>')
    hits = [re.search(r"results of (\d+) tasks \(([\d.]+) MiB\)", c["detail"]) for c in r["part1"]["cases"]]
    hits = [h for h in hits if h]
    tasks = sorted({int(h.group(1)) for h in hits})
    mib = sorted({float(h.group(2)) for h in hits})
    span = lambda xs, f: f(xs[0]) if len(xs) == 1 else f"{f(xs[0])} to {f(xs[-1])}"  # noqa: E731
    return ('<div class="tw"><table class="t"><tr><th>Code</th><th>What travels to the driver</th>'
            f'<th>With a {E(r["part1"]["max_result_size"].upper())}B limit</th><th>Time</th></tr>' + "".join(rows) + "</table></div>"
            f'<p>Every "Stopped" line ended with the same message: <code>Total size of serialized results of {span(tasks, str)} tasks '
            f'({span(mib, lambda x: f"{x:.1f}")} MiB) is bigger than spark.driver.maxResultSize (4.0 MiB)</code>. '
            f'Spark stopped each job after only {span(tasks, str)} of the {r["part1"]["partitions"]} partitions had come back.</p>')


def oom_block(r):
    p = r.get("part2") or {}
    return ('<div class="tw"><table class="t">'
            f'<tr><td>The Java driver logged</td><td><code>{E(p.get("jvm_said") or "(nothing)")}</code></td></tr>'
            f'<tr><td>Python then saw</td><td><code>{E(p.get("python_saw") or "(nothing)")}</code></td></tr>'
            f'<tr><td>Time to die</td><td>{p.get("seconds", 0):.1f} s</td></tr></table></div>')


def fill(r):
    p1, p2 = r["part1"], r.get("part2") or {}
    rep = {
        "{{FLOW}}": fig(d_flow(), "collect brings the data to one place; write keeps it spread out."),
        "{{BROADCAST}}": fig(d_broadcast(), "The driver holds the whole broadcast table before any executor gets it."),
        "{{MEMORY}}": fig(d_memory(), "Two processes, two kinds of memory trouble."),
        "{{RESULTS}}": results_table(r),
        "{{OOM}}": oom_block(r),
        "{{SPARK}}": E(r["spark"]), "{{PYTHON}}": E(r["python"]),
        "{{LIMIT}}": E(p1["max_result_size"]), "{{ROWS}}": f'{p1["rows"]:,}', "{{PARTS}}": str(p1["partitions"]),
        "{{OOM_MEM}}": E(p2.get("driver_memory", "512m").replace("m", " MB")), "{{OOM_ROWS}}": f'{p2.get("rows", 0):,}',
        "{{DEMO}}": E(DEMO.read_text()),
    }
    html = BODY.read_text()
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Spark driver out of memory</p>
<p class="eyebrow" style="margin-top:22px">Data engineering · Spark performance</p>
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
        print("driver oom ->", path)


if __name__ == "__main__":
    main()
