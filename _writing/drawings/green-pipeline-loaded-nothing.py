"""Drawings for 'The pipeline that ran green for 30 days and loaded nothing'.
kit, figure, E and ROOT are injected by build.py. Numbers come from _writing/bench/green-pipeline-loaded-nothing.json."""
import json as _json

_BENCH = _json.loads((ROOT / "_writing" / "bench" / "green-pipeline-loaded-nothing.json").read_text())
_DAYS = _BENCH["days"]


def _tick(cx, cy):
    return (f'<circle class="zg" cx="{cx}" cy="{cy}" r="11"/><circle class="ln" cx="{cx}" cy="{cy}" r="11"/>'
            f'<path class="ln" d="M{cx - 5},{cy} L{cx - 1},{cy + 5} L{cx + 6},{cy - 5}"/>')


def _cross(cx, cy):
    return (f'<circle class="zr" cx="{cx}" cy="{cy}" r="11"/><circle class="ln" cx="{cx}" cy="{cy}" r="11"/>'
            f'<path class="ln" d="M{cx - 5},{cy - 5} L{cx + 5},{cy + 5} M{cx + 5},{cy - 5} L{cx - 5},{cy + 5}"/>')


def drawing_gpl_hero():
    t = kit.text
    x0, step = 130, 28.5
    top = max(r["rows_loaded"] for r in _DAYS)
    d = t(500, 24, "our small rerun: 30 nightly runs, every one green, and from day 12 every one empty", "bd", "middle")
    d += t(115, 77, "job status", "sm", "end") + t(115, 200, "rows loaded", "sm", "end")
    for r in _DAYS:
        cx = x0 + (r["day"] - 1) * step + 12
        d += _tick(cx, 72)
        h = 120 * r["rows_loaded"] / top
        if h:
            d += f'<rect class="pf pf-bx" x="{cx - 9}" y="{250 - h}" width="18" height="{h}"/><rect class="ln" x="{cx - 9}" y="{250 - h}" width="18" height="{h}"/>'
        else:
            d += f'<line class="lnc" x1="{cx - 8}" y1="249" x2="{cx + 8}" y2="249"/>'
        if r["day"] in (1, 12, 30):
            d += t(cx, 274, f"day {r['day']}", "sm", "middle")
    d += '<line class="ln" x1="125" y1="251" x2="990" y2="251"/>'
    sx = x0 + 11 * step - 2
    d += f'<line class="lnd" x1="{sx}" y1="92" x2="{sx}" y2="258"/>'
    d += t(sx + 12, 120, ["the source starts writing", "to a new folder"], "sm")
    d += t(800, 200, "0 rows, 19 nights running", "bd", "middle")
    return figure(1000, 290, d, "Thirty days in a row. Every day has a green tick for job status. Below, bars show rows loaded: about a thousand a day for eleven days, then flat at zero from day 12 to day 30.",
                  "From our small rerun: the job succeeded on all 30 nights; on 19 of them it loaded nothing. Nothing turned red.")


def drawing_gpl_folder():
    b, a, t = kit.box, kit.arrow, kit.text

    def folder(x, y, label, full):
        s = (f'<path class="hz" d="M{x},{y + 12} L{x},{y + 80} L{x + 120},{y + 80} L{x + 120},{y + 12} L{x + 52},{y + 12} L{x + 44},{y} L{x + 6},{y} Z"/>')
        if full:
            s += "".join(f'<rect class="bxs" x="{x + 14 + j * 24}" y="{y + 30}" width="18" height="24" rx="2"/>' for j in range(4))
        s += t(x + 60, y + 104, label, "tx", "middle")
        return s

    d = b(10, 20, 180, 80, "The source", ["an order system", "owned by another team"], "bxm")
    d += a(100, 102, 100, 160, "from day 12", lx=110, ly=135, anchor="start")
    d += folder(40, 165, "orders_v2/", True)
    d += folder(330, 165, "orders/", False)
    d += t(390, 300, "empty since day 12", "sm", "middle")
    d += b(560, 160, 190, 90, "Nightly job", ["reads orders/,", "finds no new files"], "bx")
    d += a(458, 205, 558, 205, "reads")
    d += a(752, 205, 800, 205)
    d += b(802, 160, 180, 90, "bronze_orders", "+ 0 rows", "bx")
    d += b(640, 20, 260, 80, "Scheduler", "exit code 0: SUCCEEDED", "bxs")
    d += _tick(918, 60)
    d += a(700, 158, 730, 102)
    return figure(1000, 315, d, "The source team starts writing files to a new folder, orders_v2. The nightly job still reads the old folder, orders, which is now empty. It appends zero rows to bronze_orders and reports success to the scheduler.",
                  "Nothing failed. An empty folder is a perfectly valid input, so the job did exactly what it was told.")


def drawing_gpl_checks():
    t = kit.text
    rows = [("job status", lambda r: True), ("table not empty", lambda r: r["check_table_not_empty"] == "pass"),
            ("rows today vs 7-day avg", lambda r: r["check_rows_loaded_vs_avg"] == "pass"),
            ("freshness under 24 h", lambda r: r["check_freshness_24h"] == "pass")]
    x0, w = 250, 24.5
    d = t(500, 22, "what each check said after each nightly run (green: pass, red: fail)", "sm", "middle")
    for i, (name, ok) in enumerate(rows):
        y = 45 + i * 52
        d += t(235, y + 26, name, "tx", "end")
        for r in _DAYS:
            x = x0 + (r["day"] - 1) * w
            d += f'<rect class="{"zg" if ok(r) else "zr"}" x="{x}" y="{y}" width="{w - 3}" height="36" rx="3"/>'
            d += f'<rect x="{x}" y="{y}" width="{w - 3}" height="36" rx="3" fill="none" stroke="#9a9a9a" stroke-width="0.8"/>'
        d += f'<rect class="ln" x="{x0 - 3}" y="{y - 3}" width="{30 * w + 3}" height="42" rx="6"/>'
    for day in (1, 12, 19, 30):
        d += t(x0 + (day - 1) * w + w / 2 - 1, 270, f"day {day}", "sm", "middle")
    d += t(x0 + 15 * w, 300, "the average check went quiet on day 19: a week of zeros had become normal", "sm", "middle")
    return figure(1000, 315, d, "Four rows of thirty cells. Job status and table not empty are green on all thirty days. Rows today versus the 7-day average is red on days 12 to 18, then green again from day 19. Freshness is red from day 12 to day 30.",
                  "Measured on a laptop with Python's sqlite3, one run. Two checks never noticed. One noticed for a week. Freshness never stopped shouting.")


def drawing_gpl_two_checks():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 70, 170, 80, "Landing", "files arrive", "bxm")
    d += a(182, 110, 238, 110)
    d += b(240, 70, 170, 80, "Nightly job", "loads the files", "bx")
    d += a(412, 110, 468, 110)
    d += b(470, 70, 170, 80, "Bronze table", "", "bx")
    d += a(642, 110, 698, 110)
    d += b(700, 70, 170, 80, "Silver, gold", "dashboards", "bx")
    d += b(240, 195, 260, 96, "Volume check", ["rows this run: at least 500", "and at least half of usual"], "bxs")
    d += b(530, 195, 260, 96, "Freshness check", ["newest order in the table", "less than 24 hours old?"], "bxs")
    d += '<line class="lnd" x1="370" y1="193" x2="370" y2="152"/><line class="lnd" x1="600" y1="193" x2="580" y2="152"/>'
    d += b(820, 205, 170, 76, "If either fails", "stop here, page a person", "solid")
    d += a(792, 243, 818, 243)
    d += t(500, 30, "two small checks between the load and everything that reads from it", "sm", "middle")
    return figure(1000, 305, d, "A row: landing, nightly job, bronze table, silver and gold. Under it, a volume check on the load (at least 500 rows and at least half of usual) and a freshness check on the table (newest order under 24 hours old). If either fails, the run stops and a person is paged.",
                  "Ask about the data, not about the job. Both checks are one SQL query each.")


DRAWINGS = {"gpl-hero": drawing_gpl_hero, "gpl-folder": drawing_gpl_folder,
            "gpl-checks": drawing_gpl_checks, "gpl-two-checks": drawing_gpl_two_checks}
