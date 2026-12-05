"""Drawings for '10 Databricks interview questions, answered with pictures'. Globals kit, figure, E, ROOT are injected."""

KEYS = ["bx", "bxs", "solid"]


def _fill(x, y, w, h, k, rx=3):
    return (f'<rect class="pf pf-{k}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
            f'<rect class="{k} ol" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>')


def _sq(x, y, k, s=13):
    return _fill(x, y, s, s, k)


def drawing_dbxq_shuffle_skew():
    b, t = kit.box, kit.text
    d = t(245, 30, "Q1 · What is a shuffle?", "bd", "middle")
    ys = [60, 150, 240]
    for i, y in enumerate(ys):
        for y2 in ys:
            d += f'<line class="lnd" x1="172" y1="{y + 33}" x2="328" y2="{y2 + 33}"/>'
    for i, y in enumerate(ys):
        d += f'<rect class="hz" x="20" y="{y}" width="150" height="66" rx="10"/>' + t(32, y + 40, f"map {i + 1}", "tx")
        d += "".join(_sq(90 + j * 24, y + 24, KEYS[(i + j) % 3], 18) for j in range(3))
        d += f'<rect class="hz" x="330" y="{y}" width="150" height="66" rx="10"/>' + t(340, y + 40, f"reduce {i + 1}", "tx")
        d += "".join(_sq(406 + j * 23, y + 24, KEYS[i], 18) for j in range(3))
    d += t(245, 336, "each colour is one key; every key goes to one reduce task", "sm", "middle")
    d += '<line class="lnd" x1="505" y1="40" x2="505" y2="330"/>'
    d += t(755, 30, "Q2 · One task runs for an hour?", "bd", "middle")
    widths = [70, 64, 76, 58, 72, 66, 80, 62]
    for i, w in enumerate(widths):
        d += _fill(540, 58 + i * 24, w, 14, "bx")
    d += _fill(540, 250, 420, 20, "bxs", 4)
    d += t(960, 72, "199 of 200 tasks done...", "sm", "end")
    d += t(960, 92, "...and one still running", "sm", "end")
    d += t(750, 296, "one task holds the hot key, such as a null or -1", "tx", "middle")
    d += t(750, 336, "fix in order: drop junk keys, AQE, broadcast, isolate; salt last", "sm", "middle")
    return figure(1000, 350, d,
                  "Left: three map tasks, each holding rows of three keys, send every key to its own reduce task across many crossing lines. Right: eight short task bars and one very long one, the task holding the hot key.",
                  "A shuffle moves rows so equal keys meet. Skew is when one key is so big that one task does most of the work.")


def _file(x, y, w, h, mark=None, kind="hz", style=""):
    s = f'<rect class="{kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"{style}/>'
    return s


def drawing_dbxq_optimize_vacuum():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 24, "Q3 and Q4: OPTIMIZE makes the new files, VACUUM removes the old ones", "sm", "middle")
    xs = [10, 370, 730]
    heads = ["Before", "After OPTIMIZE", "After VACUUM"]
    for x, h in zip(xs, heads):
        d += b(x, 40, 260, 200, "", "", "bxm") + t(x + 130, 68, h, "bd", "middle")
    # panel 1: eight small files
    for j in range(8):
        d += _file(42 + (j % 4) * 50, 90 + (j // 4) * 50, 28, 38)
    d += t(140, 222, "many small files", "sm", "middle")
    # panel 2: one big file, old ones still there
    d += f'<rect class="pf pf-solid" x="398" y="96" width="104" height="80" rx="6"/><rect class="solid ol" x="394" y="92" width="104" height="80" rx="6"/>'
    for j in range(8):
        d += _file(515 + (j % 4) * 28, 98 + (j // 4) * 42, 16, 28, kind="lnd", style=' style="fill:none"')
    d += t(500, 202, ["one new big file;", "old files still on disk"], "sm", "middle")
    # panel 3: only the big file
    d += f'<rect class="pf pf-solid" x="812" y="96" width="104" height="80" rx="6"/><rect class="solid ol" x="808" y="92" width="104" height="80" rx="6"/>'
    d += t(860, 202, ["old files deleted;", "storage back down"], "sm", "middle")
    d += a(274, 140, 366, 140, "OPTIMIZE", ly=130)
    d += a(634, 140, 726, 140, "VACUUM", ly=130) + t(680, 164, "7 days later", "sm", "middle")
    d += t(500, 268, "time travel to Before: works", "tx", "middle") + t(860, 268, "time travel to Before: gone", "tx", "middle")
    d += t(500, 306, "never VACUUM with retention 0 in production: it breaks time travel and long-running readers", "sm", "middle")
    return figure(1000, 320, d,
                  "Three panels. Before: many small files. After OPTIMIZE: one new big file, with the old small files still on disk. After VACUUM, seven days later: only the big file. Time travel to before works in the middle panel and not in the last.",
                  "Neither command changes your data. Storage goes up between them, and time travel ends when VACUUM runs.")


def drawing_dbxq_compute():
    b, t = kit.box, kit.text
    d = t(500, 24, "Q5 and Q6: when does the meter run?", "sm", "middle")
    rows = [("All-purpose cluster", "for people exploring"), ("Job cluster", "starts, runs one job, stops"),
            ("Serverless job", "starts fast, bills while busy")]
    for i, (n, s) in enumerate(rows):
        y = 44 + i * 80
        d += b(10, y, 260, 64, n, s, "bx")
        d += f'<line class="lnd" x1="300" y1="{y + 32}" x2="965" y2="{y + 32}"/>'
    d += _fill(300, 60, 660, 32, "bxs", 5)
    d += t(630, 82, "on all day, mostly idle, at a higher rate", "tx", "middle")
    d += '<rect class="lnd" x="390" y="140" width="40" height="32" rx="5" style="fill:none"/>'
    d += _fill(430, 140, 210, 32, "bx", 5) + t(535, 162, "the nightly job", "tx", "middle")
    d += t(410, 194, "starts in minutes", "sm", "middle")
    for x, w in [(330, 60), (560, 90), (820, 50)]:
        d += _fill(x, 220, w, 32, "bx", 5)
    d += t(630, 296, "a working day, left to right", "sm", "middle")
    d += b(10, 312, 980, 84, "Is serverless always cheaper? No.",
           ["Bursty or short work: it usually wins. Large, steady work on a tuned classic job with spot workers can win.",
            "Compare cost per run from the system tables."], "bxs")
    return figure(1000, 410, d,
                  "Three rows over a working day. An all-purpose cluster is on all day and mostly idle. A job cluster starts in minutes, runs the nightly job and stops. A serverless job runs three short bursts. A note says serverless is not always cheaper.",
                  "Develop on interactive compute, run production on job or serverless compute, and compare cost per run.")


def _person(x, y):
    return (f'<circle class="hz" cx="{x}" cy="{y}" r="13"/><line class="lnc" x1="{x}" y1="{y + 13}" x2="{x}" y2="{y + 40}"/>'
            f'<line class="lnc" x1="{x}" y1="{y + 40}" x2="{x - 11}" y2="{y + 58}"/><line class="lnc" x1="{x}" y1="{y + 40}" x2="{x + 11}" y2="{y + 58}"/>'
            f'<line class="lnc" x1="{x - 16}" y1="{y + 24}" x2="{x + 16}" y2="{y + 24}"/>')


def drawing_dbxq_unity():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(10, 36, "Q7 · WHAT DOES IT TAKE TO READ ONE TABLE?", "lbl")
    d += _person(60, 56) + t(60, 140, "finance group", "sm", "middle")
    gates = [("USE CATALOG", "on main"), ("USE SCHEMA", "on main.gold"), ("SELECT", "on the orders table")]
    for i, (n, s) in enumerate(gates):
        x = 120 + i * 210
        d += b(x, 52, 190, 70, n, s, "bxs")
        d += a(x + 192, 87, x + 208, 87)
    d += b(750, 52, 240, 70, "main.gold.orders", "catalog . schema . table", "solid")
    d += t(500, 156, "grant to groups; a grant on a schema covers every current and future table in it", "sm", "middle")
    d += t(10, 198, "Q8 · WHO SEES WHICH ROWS?", "lbl")
    d += b(10, 212, 220, 130, "orders", ["west · ₹1,200", "east · ₹900", "west · ₹450", "north · ₹2,100"], "bx")
    d += a(232, 277, 263, 277)
    d += b(265, 212, 240, 130, "Row filter", ["a SQL function,", "attached to the table,", "run inside the plan"], "bxs")
    d += a(507, 277, 538, 277)
    d += b(540, 212, 200, 130, "Asha (west) sees", ["west · ₹1,200", "west · ₹450"], "bx")
    d += b(775, 212, 215, 130, "A dynamic view?", ["safe only if nobody", "is granted the", "base table"], "bxm")
    return figure(1000, 355, d,
                  "Top: a person from the finance group passes three gates, USE CATALOG, USE SCHEMA and SELECT, to reach main.gold.orders. Bottom: an orders table passes through a row filter attached to the table, and Asha from the west team sees only west rows. A side note: a dynamic view is safe only if nobody is granted the base table.",
                  "Three privileges to read a table, and a row filter that travels with the table on every route through the engine.")


def _rows(x, y, w, hot=None, struck=None):
    s = f'<rect class="hz" x="{x}" y="{y}" width="{w}" height="108" rx="4"/>'
    for r in range(6):
        ry = y + 8 + r * 16
        if r == hot:
            s += _fill(x + 8, ry, w - 16, 11, "bxs", 2)
        else:
            s += f'<line class="ln" x1="{x + 10}" y1="{ry + 6}" x2="{x + w - 10}" y2="{ry + 6}"/>'
        if r == struck:
            s += f'<line class="lnc" x1="{x + 4}" y1="{ry + 1}" x2="{x + w - 4}" y2="{ry + 11}"/>'
    return s


def drawing_dbxq_merge():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(10, 34, "Q9 · WITHOUT DELETION VECTORS", "lbl")
    d += _rows(30, 50, 80) + t(70, 178, "old file", "sm", "middle")
    d += a(116, 104, 216, 104, "UPDATE row 3", ly=94)
    d += _rows(225, 50, 80, hot=2) + t(265, 178, "new file", "sm", "middle")
    d += t(330, 96, ["all six rows written", "again to change one"], "tx")
    d += t(10, 214, "WITH DELETION VECTORS", "lbl")
    d += _rows(30, 230, 80, struck=2) + t(70, 358, "old file stays", "sm", "middle")
    d += a(116, 260, 216, 256)
    d += b(222, 228, 160, 56, "side file", "row 3 is deleted", "bxs")
    d += a(116, 310, 216, 318)
    d += f'<rect class="hz" x="225" y="300" width="80" height="34" rx="4"/>'+_fill(233, 312, 64, 11, "bxs", 2)
    d += t(315, 322, "new row 3", "sm")
    d += t(410, 262, ["only the changed row is written;", "the old row stays on disk until", "REORG ... PURGE, then VACUUM"], "tx")
    d += b(700, 40, 290, 150, "Q10 · MERGE rewrites", ["90% of the files?", "", "cluster on the merge key,", "put the key in the ON clause,", "turn on deletion vectors"], "solid")
    d += b(700, 220, 290, 120, "MERGE fails?", ["several source rows match", "one target row: deduplicate", "the batch to one row per key"], "bxm")
    return figure(1000, 370, d,
                  "Top: without deletion vectors, updating row 3 rewrites the whole file. Bottom: with deletion vectors, the old file stays, a small side file marks row 3 deleted, and only the new row 3 is written. Right: how to fix a MERGE that rewrites most files, and why a MERGE fails on duplicate source rows.",
                  "A deletion vector marks a row deleted instead of rewriting its file. The row is physically gone only after a purge and a VACUUM.")


DRAWINGS = {"dbxq-shuffle-skew": drawing_dbxq_shuffle_skew, "dbxq-optimize-vacuum": drawing_dbxq_optimize_vacuum,
            "dbxq-compute": drawing_dbxq_compute, "dbxq-unity": drawing_dbxq_unity, "dbxq-merge": drawing_dbxq_merge}
