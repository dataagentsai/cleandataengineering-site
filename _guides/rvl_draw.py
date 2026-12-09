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


def d_pbi_anatomy():
    """Report -> semantic model -> storage mode -> source: who computes at each step."""
    s = ""
    cols = [("1 Report", ["Visuals, slicers,", "pages"], "g", "draws pictures"),
            ("2 Semantic model", ["Tables, relationships,", "DAX measures, roles"], "b", "the meaning and the rules"),
            ("3 Storage mode", ["Import, DirectQuery", "or Direct Lake"], "y", "where numbers come from"),
            ("4 Source", ["Warehouse, lakehouse,", "files in a lake"], "w", "where data really lives")]
    for i, (h, ln, f, sub) in enumerate(cols):
        x = 10 + i * 215
        s += t(x, 16, h, 14) + bx(x, 26, 185, 64, ln, f, 14) + t(x, 108, sub, 12)
        if i < 3:
            s += ar(x + 185, 58, x + 215, 58)
    s += t(10, 150, "A click sends a DAX query left to right; numbers come back right to left.", 13)
    rows = [("Import", "numbers come from a compressed copy inside Power BI memory; the source is only touched at refresh", "g"),
            ("DirectQuery", "each visual becomes a SQL query to the source on every click; the source does the work", "y"),
            ("Direct Lake", "needed columns are loaded from lake files into Power BI memory on first use, then answered like Import", "b")]
    for i, (n, d, f) in enumerate(rows):
        y = 170 + i * 50
        s += bx(10, y, 130, 38, [n], f, 14) + t(155, y + 24, d, 13)
    return svg(880, 330, "How Power BI works: report, model, storage mode, source", s)


def d_directlake():
    s = ""
    steps = [(["Your S3 bucket", "Delta + UniForm", "(Databricks writes)"], "y"),
             (["OneLake shortcut", "read-only, S3 key,", "cache 1 to 28 days"], "w"),
             (["Parquet columns", "+ Delta log"], "b"),
             (["Transcoding", "load only the columns", "a query needs"], "b"),
             (["Model memory", "VertiPaq columns,", "dictionary encoded"], "g"),
             (["DAX query", "answered in memory"], "g")]
    for i, (ln, f) in enumerate(steps):
        x = 10 + i * 148
        s += bx(x, 40, 130, 74, ln, f, 12.5)
        if i < 5:
            s += ar(x + 130, 77, x + 148, 77)
    s += t(10, 24, "Data path (moves bytes)", 13)
    s += t(10, 150, "AWS", 13) + t(160, 150, "crosses cloud here: egress is paid on every byte that is read", 12)
    s += f'<line x1="158" y1="120" x2="158" y2="160" stroke="#111" stroke-width="1.4" stroke-dasharray="5 4"/>'
    s += t(10, 200, "Framing (moves no data): the model reads the Delta log, notes which Parquet files are current, evicts only changed columns.", 13)
    s += bx(10, 215, 250, 52, ["Cold: memory empty,", "every column loads from S3"], "r", 13)
    s += bx(280, 215, 250, 52, ["Warm: columns resident,", "no bytes leave S3"], "g", 13)
    s += bx(550, 215, 300, 52, ["Evicted: memory pressure or", "capacity pause, load again"], "y", 13)
    return svg(880, 285, "How Direct Lake reads lake files into memory", s)


def d_paths():
    """Every path from raw S3 to Power BI; the dashed line is where data leaves AWS."""
    s = ""
    rows = [
        ("A Redshift", [(["Raw S3"], "w"), (["Redshift gold", "tables"], "y"), (["Redshift", "engine"], "b")], ["Import", "DirectQuery", "Composite"]),
        ("B S3 Tables", [(["Raw S3"], "w"), (["S3 Tables gold", "(Iceberg)"], "y"), (["Athena + gateway", "VM"], "b")], ["Import", "DirectQuery", "Direct Lake?"]),
        ("C Databricks", [(["Raw S3"], "w"), (["Delta gold on S3", "+ UniForm"], "y"), (["Databricks SQL", "warehouse"], "b")], ["Import", "DirectQuery", "Composite"]),
        ("D Databricks + OneLake", [(["Raw S3"], "w"), (["Delta gold on S3", "+ UniForm"], "y"), (["OneLake S3", "shortcut (Azure)"], "r")], ["Direct Lake", "Import via SQL", "DirectQuery via SQL"]),
    ]
    for i, (name, hops, modes) in enumerate(rows):
        y = 28 + i * 96
        s += t(10, y + 8, name, 14)
        for j, (ln, f) in enumerate(hops):
            x = 10 + j * 150
            s += bx(x, y + 16, 125, 50, ln, f, 12.5)
            s += ar(x + 125, y + 41, x + 150, y + 41)
        for k, m in enumerate(modes):
            x = 470 + k * 120
            s += bx(x, y + 22, 108, 38, [m], "g", 12)
        s += ar(460, y + 41, 470, y + 41)
        s += ar(470 + 3 * 120 - 12, y + 41, 840, y + 41)
        s += bx(842, y + 16, 90, 50, ["Power BI", "model"], "g", 12.5)
    s += f'<line x1="285" y1="14" x2="285" y2="410" stroke="#111" stroke-width="1.3" stroke-dasharray="5 4"/>'
    s += t(292, 408, "Row D: bytes leave AWS here, on every read", 12)
    return svg(945, 420, "All paths from raw S3 to Power BI", s)
