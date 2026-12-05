"""Drawings for 'Your dashboard is wrong and nobody knows: 6 checks that catch it'.
kit, figure, E and ROOT are injected by build.py. Numbers come from _writing/bench/dashboard-wrong-six-checks.json."""
import json as _json

_R = _json.loads((ROOT / "_writing" / "bench" / "dashboard-wrong-six-checks.json").read_text())["results"]


def drawing_dw_six_checks():
    b, a, t, n = kit.box, kit.arrow, kit.text, kit.num
    stages = [("Landing", "files arrive"), ("Bronze", "as received"), ("Silver", ["one row per", "order, customer"]),
              ("Gold", ["orders joined", "to customers"]), ("Semantic", ["net revenue,", "defined once"]), ("Dashboard", "the board sees")]
    checks = [("Freshness", ["newest row under", "24 hours old?"]), ("Duplicates", ["each order id", "only once?"]),
              ("Unique keys", ["each customer id", "once, before joins?"]), ("Reconcile", ["gold totals equal", "silver totals?"]),
              ("Metric test", ["right answer on a", "tiny test set?"]), ("Range", ["average order", "₹200 to ₹3,000?"])]
    d = t(500, 22, "six checks, each sitting where its kind of error first shows up", "sm", "middle")
    for i, ((name, sub), (cn, cs)) in enumerate(zip(stages, checks)):
        x = 8 + i * 165
        kind = "solid" if name == "Dashboard" else ("bxm" if name == "Landing" else "bx")
        d += b(x, 45, 148, 90, name, sub, kind)
        if i < 5:
            d += a(x + 150, 90, x + 163, 90)
        d += f'<line class="lnd" x1="{x + 74}" y1="137" x2="{x + 74}" y2="183"/>'
        d += b(x, 185, 148, 100, cn, cs, "bxs") + n(x + 14, 185, i + 1)
    d += t(500, 325, "an error that slips past a check travels right, and every layer it passes makes it look more official", "sm", "middle")
    return figure(1000, 340, d, "A pipeline of six boxes: landing, bronze, silver, gold, semantic and dashboard. Under each sits one check: freshness, duplicates, unique keys, reconcile, a metric test and a range check.",
                  "The six checks, drawn where they sit. Each one is a single query.")


def drawing_dw_fanout():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 80, 190, 110, "Order 1042", ["customer 42", "₹1,800"], "bx")
    d += a(202, 135, 318, 135) + t(260, 105, ["join on", "customer id"], "sm", "middle")
    # the customer table with two rows for customer 42
    d += '<rect class="hz" x="320" y="50" width="280" height="170" rx="10"/>'
    d += t(460, 80, "customer table", "bd", "middle")
    d += '<line class="ln" x1="330" y1="92" x2="590" y2="92"/>'
    d += t(345, 125, "42   Pune", "tx")
    d += '<rect class="zy" x="335" y="140" width="250" height="34" rx="4"/>' + t(345, 165, "42   Sydney", "tx")
    d += t(590, 200, "she moved; nobody closed the old row", "sm", "end")
    d += a(602, 125, 668, 85) + a(602, 160, 668, 190)
    d += b(670, 40, 320, 80, "Gold row 1", "order 1042 · Pune · ₹1,800", "bx")
    d += b(670, 150, 320, 80, "Gold row 2", "order 1042 · Sydney · ₹1,800", "bxs")
    d += t(830, 268, "one sale of ₹1,800, counted as ₹3,600", "bd", "middle")
    return figure(1000, 285, d, "Order 1042 for customer 42 is joined to the customer table, which has two rows for customer 42, one for Pune and one for Sydney. The gold table ends up with two rows for the one order, so ₹1,800 is counted twice.",
                  "A fan-out: one key that isn't unique quietly turns one row into two.")


def drawing_dw_plausible():
    t = kit.text
    x0, px = 500, 34          # the clean number sits at x=500; 34 px per percent
    d = t(500, 22, "November net revenue on the dashboard, after each planted error, against the clean build", "sm", "middle")
    d += '<rect class="zg" x="160" y="92" width="680" height="56" rx="8"/>'
    d += t(500, 180, "looks like a normal month: within 10% either way", "sm", "middle")
    d += '<line class="ln" x1="140" y1="120" x2="860" y2="120"/>'
    for p in (-10, -5, 0, 5, 10):
        x = x0 + p * px
        d += f'<line class="ln" x1="{x}" y1="113" x2="{x}" y2="127"/>' + t(x, 210, f"{p:+d}%" if p else "clean", "sm", "middle")
    marks = [("stale", "files stopped", 50), ("resent_file", "file sent twice", 50),
             ("fan_out", "fan-out", 50), ("definition_drift", "definition changed", 255)]
    for key, lab, ly in marks:
        pct = _R[key]["dashboard_vs_clean_pct"]
        x = x0 + pct * px
        d += f'<circle class="hk" cx="{x}" cy="120" r="7"/>'
        if ly < 120:
            d += f'<line class="ln" x1="{x}" y1="112" x2="{x}" y2="{ly + 26}"/>' + t(x, ly, lab, "tx", "middle") + t(x, ly + 18, f"{pct:+.1f}%", "sm", "middle")
        else:
            d += f'<line class="ln" x1="{x}" y1="128" x2="{x}" y2="{ly - 20}"/>' + t(x, ly, f"{lab} {pct:+.1f}%", "tx", "middle")
    # the absurd one, off the scale after a break
    d += '<path class="ln" d="M868,112 L878,128 M880,112 L890,128"/><line class="ln" x1="895" y1="120" x2="960" y2="120"/>'
    pct = _R["paise"]["dashboard_vs_clean_pct"]
    d += '<circle class="zr" cx="945" cy="120" r="9"/><circle class="ln" cx="945" cy="120" r="9"/>'
    d += t(945, 50, "paise", "tx", "middle") + t(945, 68, f"+{pct:,.0f}%", "sm", "middle") + '<line class="ln" x1="945" y1="76" x2="945" y2="110"/>'
    return figure(1000, 280, d, "A number line around the clean November revenue. Four wrong numbers, from files that stopped, a file sent twice, a fan-out and a changed definition, all land within 10 percent of the clean number. Only the paise error lands far off the scale.",
                  "Four of the five wrong numbers looked like an ordinary month. A range check only catches the absurd one.")


DRAWINGS = {"dw-six-checks": drawing_dw_six_checks, "dw-fanout": drawing_dw_fanout, "dw-plausible": drawing_dw_plausible}
