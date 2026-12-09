"""Drawings for the Redshift vs lakehouse guide (/learn/redshift-vs-lakehouse/).

Uses the small drawing kit in bi_choice.py (bx, ar, svg, fig, t). Every drawing shows a mechanism,
not decoration: where a query goes, where a rule is applied, where a queue forms.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import bi_choice as B  # noqa: E402

bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t


def d_three():
    s = ""
    rows = [
        ("A. Warehouse", [(["Redshift storage", "(managed, closed)"], "y"), (["Redshift", "Serverless or RA3"], "b"), (["Redshift connector", "gateway if private"], "w"), (["Power BI model", "+ reports"], "g")]),
        ("B. AWS-native lakehouse", [(["S3 Tables (Iceberg)", "Glue + Lake Formation"], "y"), (["Athena or Redshift", "reading Iceberg"], "b"), (["Athena ODBC driver", "on a gateway VM"], "w"), (["Power BI model", "+ reports"], "g")]),
        ("C. Databricks lakehouse", [(["Delta / Iceberg on S3", "Unity Catalog"], "y"), (["Databricks SQL", "+ Spark + ML"], "b"), (["Databricks connector", "OAuth / SSO (ADBC)"], "w"), (["Power BI model", "+ reports"], "g")]),
    ]
    for i, (name, steps) in enumerate(rows):
        y = 18 + i * 108
        s += t(10, y + 40, name, 16)
        for j, (ln, f) in enumerate(steps):
            x = 210 + j * 170
            s += bx(x, y, 150, 62, ln, f, 14)
            if j < 3:
                s += ar(x + 150, y + 31, x + 170, y + 31)
    s += t(210, 345, "storage + rules", 13) + t(380, 345, "engine", 13) + t(550, 345, "connector", 13) + t(720, 345, "Power BI (the same in all three)", 13)
    return svg(930, 355, "Three architectures, same Power BI on top", s)


def d_click(title, steps, fills=None):
    """A row of numbered boxes: what a single click passes through."""
    n = len(steps)
    w = 128 if n >= 6 else 150
    gap = 18
    s = t(10, 20, title, 15)
    for i, ln in enumerate(steps):
        x = 10 + i * (w + gap)
        f = (fills or ["w"] * n)[i]
        s += bx(x, 36, w, 70, ln, f, 13)
        s += f'<circle cx="{x + 12}" cy="36" r="11" fill="#fff" stroke="#111" stroke-width="1.4"/>' + t(x + 12, 41, str(i + 1), 12, "middle")
        if i < n - 1:
            s += ar(x + w, 71, x + w + gap, 71)
    return svg(10 + n * (w + gap), 120, title, s)


def d_metric_gap():
    s = ""
    s += bx(10, 20, 150, 60, ["Power BI visual", "needs: revenue by month"], "g", 14)
    s += ar(160, 50, 215, 50)
    s += bx(215, 20, 210, 60, ["Power BI writes SQL:", "SELECT SUM(amount) ... GROUP BY"], "w", 13)
    s += ar(425, 50, 480, 50, label="blocked", lx=452, ly=40)
    s += bx(480, 20, 210, 60, ["Metric view needs:", "MEASURE(revenue)"], "r", 14)
    s += t(10, 120, "Four ways round it (status as of Dec 2026):", 14)
    ways = [
        (["1 Publish to Power BI", "metric view becomes one", "table + DAX measures", "Beta, one way, drops some"], "y"),
        (["2 Native query", "hand-written MEASURE()", "SQL in DirectQuery", "does not scale past a", "few visuals"], "w"),
        (["3 Wrapper view", "view with fixed", "MEASURE() columns", "grain is frozen"], "w"),
        (["4 Keep the model", "in Power BI, metric", "views for Genie and", "SQL users"], "g"),
    ]
    for i, (ln, f) in enumerate(ways):
        s += bx(10 + i * 175, 135, 165, 100, ln, f, 13)
    return svg(710, 250, "Why Power BI cannot read metric views directly, and the four ways round it", s)


def d_rls():
    s = ""
    cols = [
        ("Import", ["copy sits in", "Power BI memory"], "r", ["Engine rules NOT applied.", "Power BI role needed."]),
        ("DirectQuery,", ["shared credential"], "r", ["Engine sees one user.", "Everyone gets her rows."]),
        ("DirectQuery +", ["single sign-on"], "g", ["Engine sees the viewer.", "Its filters apply."]),
    ]
    for i, (a, b, f, c) in enumerate(cols):
        x = 10 + i * 290
        s += t(x + 130, 20, a + (" " + b[0] if len(b) == 1 else ""), 15, "middle")
        s += bx(x, 34, 120, 44, ["Viewer", "(Alice, North)"], "w", 13)
        s += ar(x + 120, 56, x + 150, 56)
        s += bx(x + 150, 34, 120, 44, ["Power BI"], "b", 14)
        s += ar(x + 210, 78, x + 210, 108)
        s += bx(x + 130, 108, 140, 54, ["Engine:", "Redshift / Athena /", "Databricks"], f, 13)
        s += t(x + 130, 190, c[0], 13, "middle") + t(x + 130, 207, c[1], 13, "middle")
    return svg(880, 220, "Who the engine thinks is asking, in three modes", s)


def d_queue():
    s = ""
    s += bx(10, 40, 120, 60, ["200 people", "open one page"], "g", 14)
    s += ar(130, 70, 175, 70, label="x 26", lx=152, ly=58)
    s += bx(175, 40, 150, 60, ["5,200 queries", "in about a minute"], "y", 14)
    s += ar(325, 70, 370, 70)
    s += bx(370, 40, 140, 60, ["Power BI sends", "a few at once"], "w", 14)
    s += ar(510, 70, 555, 70)
    s += bx(555, 40, 130, 60, ["Queue", "waits here"], "r", 14)
    s += ar(685, 70, 730, 70)
    s += bx(730, 40, 140, 60, ["Engine slots", "(per cluster)"], "b", 14)
    s += t(10, 140, "The fix is rarely a bigger engine. It is fewer, cheaper queries: Import for hot pages, aggregates, fewer visuals.", 14)
    return svg(880, 160, "One page open becomes dozens of queries each; a morning rush becomes thousands", s)


def d_two_places():
    s = ""
    s += bx(10, 20, 220, 70, ["Power BI DAX measure", "Revenue = SUM(net) filtered", "to status = Shipped"], "g", 13)
    s += bx(330, 20, 220, 70, ["Metric view (SQL)", "revenue = SUM(gross)", "minus refunds"], "y", 13)
    s += t(280, 62, "not equal", 14, "middle")
    s += ar(120, 90, 120, 130)
    s += ar(440, 90, 440, 130)
    s += bx(10, 130, 220, 54, ["Board report", "Revenue: 1.20 M"], "w", 14)
    s += bx(330, 130, 220, 54, ["Genie / agent answer", "Revenue: 1.31 M"], "r", 14)
    return svg(570, 200, "Same word, two definitions, two numbers", s)


def d_hybrid():
    s = ""
    s += bx(210, 14, 220, 56, ["Open table storage on S3", "(Iceberg, or Delta + UniForm)"], "y", 14)
    s += bx(10, 120, 190, 70, ["Databricks", "ETL, ML, AI, Genie"], "b", 14)
    s += bx(430, 120, 190, 70, ["Redshift (or Databricks SQL)", "serves the BI marts"], "b", 14)
    s += ar(120, 120, 250, 72)
    s += ar(520, 120, 390, 72)
    s += ar(525, 190, 525, 236)
    s += bx(405, 236, 240, 56, ["Power BI semantic models", "(stay as they are)"], "g", 14)
    s += t(10, 230, "Catalog federation lets one engine read the other's tables", 12)
    s += t(10, 246, "without copying; governance is split between", 12) + t(10, 262, "Unity Catalog and Lake Formation.", 12)
    return svg(660, 305, "Lakehouse for ML and data engineering, warehouse engine for BI, one copy of the data", s)
