"""Databricks serverless vs classic compute: how the same job behaves on each. One page at /learn/serverless-vs-classic-compute/.

    python3 _guides/serverless_vs_classic.py      (then python3 _site/nav.py and python3 _site/seo.py)

Body text lives in _guides/serverless_vs_classic/body.html (s1..s11); drawings and the measured table are built here.
The measured run is _guides/serverless_vs_classic/demo.py (open-source PySpark, local mode): spill under five memory and
partition settings, read from Spark's REST API; it writes results.json, which fills s4.
Re-run with ~/CostIntelligence1/.venv/bin/python _guides/serverless_vs_classic/demo.py  (about a minute; peak heap 1.2 GB).
Nothing was run on Databricks: serverless facts are general knowledge, flagged on the page.
Choice and cost live on /learn/databricks-compute/choosing-compute/ and cost-by-workload/; this page links there, not repeats.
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
SLUG = "serverless-vs-classic-compute"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-04"
DIR = Path(__file__).parent / "serverless_vs_classic"
BODY = DIR / "body.html"
DEMO = DIR / "demo.py"
RESULTS = DIR / "results.json"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t

TITLE = "Databricks serverless vs classic compute: how the same job behaves on each"
DESC = ("Serverless and classic Databricks compute compared on twenty points that change how a job runs: machines, memory per core, spill, "
        "Spark settings, Spark Connect, libraries, networking, debugging and billing. With a measured test of why adding workers does not fix spill, "
        "what you can still tune on each, code that breaks when moved, and a verdict per job.")

QA = [
    ("Does adding workers fix disk spill in Spark?", "Usually not. Spill is decided per task: a task spills when its slice of data does not fit in its share of memory, which is roughly the executor's usable memory divided by its cores. More workers add task slots but keep the same memory per task. Fix spill with more memory per core (memory-optimized machines) or less data per task (more shuffle partitions, fixing skew)."),
    ("Can serverless Databricks spill to disk?", "Yes. Serverless runs Spark too, and query history records spilled bytes. Zero spill only means a query fitted this time; a peak memory near the limit on the heaviest operators means it will spill when the data grows."),
    ("Can I choose memory-optimized machines on serverless?", "No. On serverless Databricks picks the machines. If a job really needs a lot of memory per core, reduce the data per task (partitions, skew, reading less) or run it on classic compute with memory-optimized workers."),
    ("Why does my code fail on serverless but work on a classic cluster?", "Serverless uses Spark Connect, so sparkContext, RDDs, accumulators and JVM access are not available. It also allows only a short list of Spark settings, has no init scripts or custom containers, and works only with Unity Catalog."),
    ("Is serverless cheaper than classic?", "It depends on the shape of the work. Serverless has a higher rate per unit but no start-up wait and little idle cost, so it suits short, spiky and interactive work. Long, steady jobs are often cheaper on a right-sized classic job cluster. Measure cost per run on both."),
]

RELATED = [
    ("Choosing compute: serverless, classic, warehouses", "/learn/databricks-compute/choosing-compute/"),
    ("Compute settings: warehouses, jobs, node types", "/learn/databricks-compute/compute-settings/"),
    ("Cost map: workloads, compute and DBU rates", "/learn/databricks-compute/cost-by-workload/"),
    ("Serverless visibility and logs", "/learn/databricks-compute/logs-and-visibility/"),
    ("Cluster architecture, memory, machine types", "/learn/databricks-compute/cluster-architecture/"),
    ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/"),
    ("Spark driver out of memory", "/learn/spark-driver-out-of-memory/"),
    ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
]


def d_owner():
    i = t(250, 24, "Classic: your machines, your knobs", 16, "middle") + t(750, 24, "Serverless: Databricks' machines, few knobs", 16, "middle")
    i += bx(20, 40, 460, 190, [], "w") + t(250, 62, "Your cloud account", 14, "middle")
    i += bx(40, 76, 130, 50, ["Driver VM"], "b", 14)
    for k in range(3):
        i += bx(190 + k * 95, 76, 85, 50, ["Worker", "VM"], "b", 13)
    i += t(250, 160, "You pick: machine type, count, settings,", 14, "middle")
    i += t(250, 180, "libraries, init scripts. Spark UI is yours.", 14, "middle")
    i += t(250, 205, "Billed from boot to shutdown, idle included.", 14, "middle")
    i += bx(520, 40, 460, 190, [], "w") + t(750, 62, "Databricks' cloud account", 14, "middle")
    for k in range(5):
        i += bx(540 + k * 86, 76, 76, 50, ["warm"], "g", 13)
    i += t(750, 160, "Databricks picks size, machines, most settings.", 14, "middle")
    i += t(750, 180, "You see a query profile, not a Spark UI.", 14, "middle")
    i += t(750, 205, "Billed for the work, at a higher rate.", 14, "middle")
    i += bx(380, 250, 240, 40, ["Your data, in your storage"], "y", 14)
    i += ar(250, 232, 420, 250, dash=True) + ar(750, 232, 580, 250, dash=True)
    return svg(1000, 300, "Left, classic: a driver and worker virtual machines in your own cloud account; you pick machine type, count, settings, libraries and init scripts, have the Spark UI, and pay from boot to shutdown. Right, serverless: warm machines in Databricks' cloud account; Databricks picks size, machines and most settings, you see a query profile, and pay for the work at a higher rate. Both read your data in your storage.", i)


def d_memory():
    i = t(500, 22, "One task's share of memory decides spill", 16, "middle")
    # (x, title, executors, executor height, share height, fill, note); share height = memory one core's task gets
    panels = [(10, "Starting point", 1, 86, 66, "r", "slice too big: spills"),
              (340, "Add workers", 2, 86, 66, "r", "same share each: still spills"),
              (670, "Memory-optimized", 1, 190, 170, "g", "bigger share: fits")]
    for x, title, nexec, h, share, f, note in panels:
        i += t(x + 160, 50, title, 15, "middle")
        for e in range(nexec):
            ey = 64 + e * 104
            i += bx(x + 10, ey, 300, h, [], "w")
            for c in range(4):
                i += bx(x + 22 + c * 72, ey + h - 10 - share, 66, share, [f"core {c + 1}"], f, 13)
        i += t(x + 160, 280, note, 15, "middle")
    i += t(500, 315, "Same data per task in all three. Only the memory each task gets changes.", 15, "middle")
    return svg(1000, 330, "Three panels. Starting point: one executor whose memory is split between four cores, each share too small for its slice, so tasks spill. Add workers: two such executors, each core still gets the same small share, so tasks still spill. Memory-optimized: one executor with four cores and twice the memory, each share is bigger and the slice fits. The data per task is the same in all three.", i)


def results():
    return json.loads(RESULTS.read_text())


def spill_table(r):
    rows = []
    for x in r["runs"]:
        spilled = x["spill_disk_bytes"] > 0
        rows.append(f'<tr><td><b>{E(x["meaning"])}</b></td><td>{x["slots"]}</td><td>{x["usable_mb_per_slot"]} MB</td><td>{x["partitions"]}</td>'
                    f'<td class="v {"drop" if spilled else "pursue"}">{"Spilled" if spilled else "No spill"}</td>'
                    f'<td>{x["spill_disk_bytes"] / 1e6:,.1f} MB</td><td>{x["seconds"]:.1f} s</td></tr>')
    return ('<div class="tw"><table class="t"><tr><th>Run</th><th>Task slots</th><th>Usable memory per slot</th><th>Shuffle partitions</th>'
            '<th>Result</th><th>Spill to disk</th><th>Time</th></tr>' + "".join(rows) + "</table></div>")


def fill(r):
    rep = {
        "{{OWNER}}": fig(d_owner(), "Who owns the machines decides who holds the knobs."),
        "{{MEMORY}}": fig(d_memory(), "Adding workers adds shares; it does not make any share bigger."),
        "{{SPILL}}": spill_table(r),
        "{{ROWS}}": f'{r["rows"]:,}', "{{SPARK}}": E(r["spark"]),
        "{{DEMO}}": E(DEMO.read_text()),
    }
    html = BODY.read_text()
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="/learn/databricks-compute/">Databricks compute</a> › Serverless vs classic</p>
<p class="eyebrow" style="margin-top:22px">Databricks compute · behaviour, memory and spill</p>
<h1>{E(TITLE)}</h1><p class="lede">{E(DESC)}</p>
{fill(results())}
<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(QA)}</section>
<section id="next"><p class="eyebrow">Next</p><h2>Where to go next</h2><p>Related on this site: {rel}</p><p><a href="/learn/databricks-compute/">All Databricks compute and cost pages</a></p></section></div>"""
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
        print("serverless vs classic ->", path)


if __name__ == "__main__":
    main()
