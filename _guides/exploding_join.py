"""Exploding joins and nested arrays: explode-join-collect_list vs higher-order functions. One page at /learn/exploding-join-nested-arrays/.

    python3 _guides/exploding_join.py      (then python3 _site/nav.py and python3 _site/seo.py)

Body text lives in _guides/exploding_join/body.html (s1..s8); drawings, the results table and the reading are built here.
The measured run is _guides/exploding_join/demo.py (open-source PySpark, local mode, 1 GB heap); it writes results.json.
Re-run with ~/CostIntelligence1/.venv/bin/python _guides/exploding_join/demo.py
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
SLUG = "exploding-join-nested-arrays"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-04"
DIR = Path(__file__).parent / "exploding_join"
BODY = DIR / "body.html"
DEMO = DIR / "demo.py"
RESULTS = DIR / "results.json"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t

TITLE = "Exploding joins and nested arrays: explode, join, collect_list, or higher-order functions?"
DESC = ("Total calories per workout from a nested array of exercises, five ways, measured: why explode, join and collect_list shuffle twice, how a "
        "reference table with duplicate keys multiplies rows and gives wrong totals (the EXPLODING_JOIN insight), and how aggregate, transform and a "
        "map lookup compute the same answer inside each row with no shuffle.")

QA = [
    ("What does an exploding join mean?", "A join that outputs many more rows than it reads. In a lookup join it almost always means the key is not unique in the lookup table, so every row matches several rows and is multiplied. Totals computed afterwards are too high, not only slow."),
    ("How do I avoid explode and collect_list in Spark?", "Use higher-order functions on the array: aggregate to fold it to one value, transform to change each element, filter to keep some elements. They work inside each row, so there is no explode, no shuffle and no collect_list to rebuild the array."),
    ("How do I join a nested array to a reference table without exploding?", "If the reference table is small, turn it into a map from key to value and look values up inside the array with element_at, inside aggregate or transform. If you must explode, broadcast the reference table, make sure its key is unique, and sum per session instead of rebuilding the array."),
    ("Are higher-order functions the same as Python UDFs?", "No. F.aggregate, F.transform and F.filter take Python lambdas, but Spark turns them into its own expressions that run inside the engine. A Python UDF sends rows out to a Python worker."),
    ("Why do my totals double after a join?", "The table you joined to has more than one row per key, for example a second version or a row per date. Check with GROUP BY key HAVING COUNT(*) > 1, and fix the key before joining."),
]

RELATED = [
    ("Join types", "/learn/databricks-interview/joins/"),
    ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
    ("Joins in Delta and Spark, measured", "/learn/how-delta-works/joins/"),
    ("Reading query plans and the Spark UI", "/learn/how-delta-works/plan-and-ui/"),
    ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/"),
    ("Serverless vs classic compute", "/learn/serverless-vs-classic-compute/"),
]


def d_flow():
    steps = [("1 session row", "array of 12", "w"), ("explode", "12 rows", "r"), ("shuffle join", "to reference", "r"),
             ("shuffle again", "group by session", "r"), ("collect_list", "1 row again", "y"), ("sum", "the answer", "g")]
    i = t(500, 22, "The current job: take the row apart, join, put it back together", 16, "middle")
    for k, (a, b, f) in enumerate(steps):
        x = 10 + k * 165
        i += bx(x, 40, 150, 64, [a, b], f, 15)
        if k < len(steps) - 1:
            i += ar(x + 152, 72, x + 163, 72)
    i += t(500, 140, "Pink steps move every exercise row across the network. Two of them only undo each other.", 15, "middle")
    return svg(1000, 155, "The current job in six steps: one session row with an array of twelve exercises; explode into twelve rows; shuffle join to the reference table; shuffle again to group by session; collect_list back into one row; sum. The explode, the join and the regroup move every exercise row across the network, and two of the steps only undo each other.", i)


def d_dup():
    i = t(250, 22, "Unique key: one match each", 16, "middle") + t(750, 22, "Duplicate key: every row doubles", 16, "middle")
    for side, x0, refs in [(0, 30, [("run", "10/min")]), (1, 530, [("run", "10/min  v1"), ("run", "10/min  v2")])]:
        i += bx(x0, 50, 150, 50, ["exercise: run", "30 minutes"], "b", 14)
        for k, (a, b) in enumerate(refs):
            y = 50 + k * 60
            i += bx(x0 + 270, y, 150, 50, [f"ref: {a}", b], "y", 14)
            i += ar(x0 + 152, 75, x0 + 268, y + 25)
        out = 1 if side == 0 else 2
        for k in range(out):
            i += bx(x0 + 60 + k * 170, 190, 160, 44, [f"row: 300 cal"], "g" if out == 1 else "r", 14)
        i += t(x0 + 210, 262, "total 300 cal: right" if out == 1 else "total 600 cal: wrong, and twice the rows", 14, "middle")
    i += '<line x1="500" y1="40" x2="500" y2="270" stroke="#111" stroke-width="1" stroke-dasharray="4 6"/>'
    return svg(1000, 280, "Left: one exercise row, run for 30 minutes, matches one reference row at 10 calories per minute, giving one row of 300 calories, which is right. Right: the reference has two rows for run, version 1 and version 2, so the exercise matches both and produces two rows of 300 calories: a total of 600, wrong, and twice the rows.", i)


def d_hof():
    i = t(500, 22, "Higher-order functions: the answer is computed inside each row", 16, "middle")
    i += bx(20, 44, 560, 120, [], "w") + t(300, 66, "one session row", 14, "middle")
    for k in range(5):
        i += bx(40 + k * 106, 80, 96, 64, ["run 30m" if k == 0 else ("row 20m" if k == 1 else "...")], "b", 14)
    i += ar(582, 104, 650, 104, label="aggregate", lx=616, ly=96)
    i += bx(652, 74, 150, 60, ["total: 980 cal"], "g", 15)
    i += bx(830, 44, 150, 120, ["rates map", "run: 10", "row: 8", "... 50 types"], "y", 14)
    i += ar(828, 150, 582, 150, dash=True, label="lookup", lx=705, ly=145)
    i += t(500, 196, "No explode, no join, no shuffle, no collect_list. One row in, one row out.", 15, "middle")
    return svg(1000, 210, "One session row holds its array of exercises. The aggregate function walks the array and produces the total calories in the same row. A small map of calories per minute by exercise type is looked up from inside the array. No explode, no join, no shuffle, no collect_list: one row in, one row out.", i)


def results():
    return json.loads(RESULTS.read_text())


def n(x):
    return "" if x is None else f"{x:,}"


def results_table(r):
    rows = []
    for w in r["ways"]:
        ok = w["wrong_sessions"] == 0
        rows.append(f'<tr><td><b>{E(w["name"])}</b></td><td>{n(w["join_rows_in"]) or "no join"}</td><td>{n(w["join_rows_out"]) or "no join"}</td>'
                    f'<td>{w["shuffle_bytes"] / 1e6:,.1f} MB</td><td>{w["seconds"]:.2f} s</td>'
                    f'<td class="v {"pursue" if ok else "drop"}">{"All right" if ok else f"{w["wrong_sessions"]:,} wrong (x{w["total_vs_correct"]:g})"}</td></tr>')
    return ('<div class="tw"><table class="t"><tr><th>Way</th><th>Rows into join</th><th>Rows out of join</th><th>Shuffle written</th>'
            '<th>Time</th><th>Totals</th></tr>' + "".join(rows) + "</table></div>")


def reading(r):
    w = {x["id"]: x for x in r["ways"]}
    a, b, c, d, e = (w[k] for k in ["explode_shuffle", "duplicate_keys", "explode_broadcast", "hof_map", "hof_inline"])
    return (f"The current job (first line) shuffled {a['shuffle_bytes'] / 1e6:,.1f} MB and took {a['seconds']:.2f} s. "
            f"With duplicate reference keys the join made {b['join_rows_out'] / b['join_rows_in']:g} times as many rows, shuffled "
            f"{b['shuffle_bytes'] / 1e6:,.1f} MB, and got every one of the {b['wrong_sessions']:,} sessions wrong. "
            f"A broadcast join with a plain sum cut the shuffle to {c['shuffle_bytes'] / 1e6:,.1f} MB. "
            f"The two array-function ways shuffled {d['shuffle_bytes'] / 1e6:,.1f} MB and {e['shuffle_bytes'] / 1e6:,.1f} MB and took "
            f"{d['seconds']:.2f} s and {e['seconds']:.2f} s, with every total right.")


PLAN_ROWS = [("explode_shuffle", "Explode, shuffle join, collect_list"), ("explode_broadcast", "Explode, broadcast join, sum"),
             ("hof_map", "Map lookup inside the array"), ("hof_inline", "Calories already in the array")]


def plans(r):
    w = {x["id"]: x for x in r["ways"]}
    rows = "".join(f'<tr><td>{E(name)}</td><td>{", ".join(f"<code>{E(m)}</code>" for m in w[k]["plan_markers"]) or "none of these: scan and projection only"}</td></tr>'
                   for k, name in PLAN_ROWS)
    return f'<div class="tw"><table class="t"><tr><th>Way</th><th>Operators found in the physical plan</th></tr>{rows}</table></div>'


def sample(r):
    s = r["sample"]
    lines = [f'session_id: {s["session_id"]}', "exercises: ["]
    lines += [f'  {{type: {e["type"]}, minutes: {e["minutes"]}, calories: {e["calories"]}}},' for e in s["exercises"]]
    lines += [f'  ... {s["count"] - len(s["exercises"])} more', "]"]
    return E("\n".join(lines))


def fill(r):
    w = {x["id"]: x for x in r["ways"]}
    rep = {
        "{{FLOW}}": fig(d_flow(), "Explode, join and rebuild: three trips across the network for one number per row."),
        "{{DUP}}": fig(d_dup(), "A second row per key doubles both the rows and the answer."),
        "{{HOF}}": fig(d_hof(), "Bring the small lookup to the row, not every row to the lookup."),
        "{{RESULTS}}": results_table(r), "{{READING}}": E(reading(r)), "{{PLANS}}": plans(r),
        "{{SAMPLE}}": sample(r), "{{SAMPLE_COUNT}}": str(r["sample"]["count"]),
        "{{SESSIONS}}": f'{r["sessions"]:,}', "{{EX_ROWS}}": f'{r["exercise_rows"]:,}',
        "{{DUP_ROWS}}": f'{w["duplicate_keys"]["join_rows_out"]:,}', "{{DUP_RATIO}}": f'{w["duplicate_keys"]["total_vs_correct"]:g}',
        "{{SPARK}}": E(r["spark"]), "{{DEMO}}": E(DEMO.read_text()),
    }
    html = BODY.read_text()
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n_)}</a>' for n_, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Exploding joins and nested arrays</p>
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
        print("exploding join ->", path)


if __name__ == "__main__":
    main()
