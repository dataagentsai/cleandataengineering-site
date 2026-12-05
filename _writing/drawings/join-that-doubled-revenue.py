"""Drawings for 'The join that doubled revenue: fan-out traps in SQL'. kit, figure, E and ROOT are injected by build.py.
Numbers come from _writing/bench/join-that-doubled-revenue.json (sqlite3, one run)."""


def _tbl(x, y, cols, rows, widths, hl_col=None):
    """A small hand-drawn table; hl_col = column index shaded butter yellow."""
    t = kit.text
    rh = 28
    w = sum(widths)
    h = rh * (len(rows) + 1)
    d = ""
    if hl_col is not None:
        cx = x + sum(widths[:hl_col])
        d += f'<rect class="pf pf-bxs" x="{cx + 2}" y="{y + rh + 2}" width="{widths[hl_col] - 4}" height="{h - rh - 4}"/>'
    d += f'<rect class="hz" style="fill:none" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
    d += f'<line class="ln" x1="{x}" y1="{y + rh}" x2="{x + w}" y2="{y + rh}"/>'
    cx = x
    for j, c in enumerate(cols):
        d += t(cx + 8, y + 19, c, "sm")
        cx += widths[j]
    for i, r in enumerate(rows):
        cx = x
        for j, v in enumerate(r):
            d += t(cx + 8, y + rh * (i + 1) + 20, v, "tx")
            cx += widths[j]
    return d


def drawing_fanout_hero():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 24, "the ticket: \"add payment method to the revenue report\"", "sm", "middle")
    d += b(10, 60, 170, 112, "Order 3", ["₹3,499", "one row"], "solid")
    d += t(205, 122, "join", "bd", "middle")
    d += t(355, 50, "payments: one row per event", "sm", "middle")
    d += _tbl(230, 60, ["method", "status"], [["Netbanking", "failed"], ["UPI", "authorised"], ["UPI", "captured"]], [130, 120])
    d += a(488, 116, 528, 116)
    d += t(690, 50, "after the join: three rows", "sm", "middle")
    d += _tbl(540, 60, ["order", "amount", "status"], [["3", "₹3,499", "failed"], ["3", "₹3,499", "authorised"], ["3", "₹3,499", "captured"]],
              [70, 110, 120], hl_col=1)
    d += t(855, 110, ["sum:", "₹10,497"], "bd")
    d += t(855, 160, "3 times", "sm")
    d += b(140, 215, 720, 84, "Across 1,000 orders: ₹23,99,700 became ₹50,36,506",
           "one innocent join, no error, 2.1 times the real revenue", "bxs")
    return figure(1000, 312, d,
                  "Order 3, worth ₹3,499, is joined to its three payment events: a failed netbanking attempt, a UPI authorisation and a UPI capture. "
                  "The join gives three rows, each carrying ₹3,499, which sum to ₹10,497. Underneath: across 1,000 orders, revenue of ₹23,99,700 became ₹50,36,506.",
                  "Fan-out: one order meets three payment rows and is counted three times. The totals are from one sqlite3 run on 1,000 made-up orders.")


def _counter(x, y, label, value):
    t = kit.text
    d = f'<rect class="hz" x="{x}" y="{y}" width="200" height="90" rx="10"/>'
    d += f'<rect class="pf pf-bx" x="{x + 18}" y="{y + 32}" width="164" height="44" rx="6"/>'
    d += f'<rect class="hz" style="fill:none" x="{x + 18}" y="{y + 32}" width="164" height="44" rx="6"/>'
    d += t(x + 100, y + 22, label, "sm", "middle") + t(x + 100, y + 62, value, "tt", "middle")
    return d


def drawing_fanout_row_counter():
    b, a, t = kit.box, kit.arrow, kit.text
    d = _counter(40, 60, "rows in: orders", "1,000")
    d += a(242, 105, 380, 105, "join to payments", ly=92)
    d += _counter(385, 60, "rows out", "2,094")
    d += ('<circle class="hz" cx="700" cy="74" r="13"/><line class="lnc" x1="700" y1="87" x2="700" y2="126"/>'
          '<line class="lnc" x1="700" y1="126" x2="688" y2="152"/><line class="lnc" x1="700" y1="126" x2="712" y2="152"/>'
          '<line class="lnc" x1="700" y1="98" x2="676" y2="70"/><line class="lnc" x1="700" y1="98" x2="724" y2="112"/>')
    d += t(740, 80, ["\"I only wanted a column.", "Why are there more rows?\""], "tx")
    d += t(500, 196, "a join that should only add columns must leave the row count alone", "bd", "middle")
    return figure(1000, 215, d,
                  "Two counters. Rows in, from orders: 1,000. After the join to payments, rows out: 2,094. A stick person asks: I only wanted a column, why are there more rows?",
                  "Check 1: count rows before and after. It takes one line and catches fan-out every time.")


def drawing_fanout_key_check():
    b, a, t = kit.box, kit.arrow, kit.text
    d = '<rect class="hz" x="20" y="40" width="430" height="150" rx="8"/>'
    d += t(40, 76, ["select order_id, count(*)", "from payments", "group by order_id", "having count(*) > 1"], "tx")
    d += t(235, 215, "is order_id unique in payments?", "sm", "middle")
    d += a(455, 115, 540, 115)
    d += b(545, 40, 435, 150, "1,000 of 1,000 orders repeat",
           ["906 orders have 2 rows", "94 orders have 3 rows", "", "so payments is not one row per order"], "bxs")
    return figure(1000, 230, d,
                  "A small SQL query groups payments by order_id and keeps groups with more than one row. The answer: all 1,000 orders repeat; 906 have two rows and 94 have three. So payments is not one row per order.",
                  "Check 2: before you join, prove the key is unique on the side you are joining to. Here it never was.")


def drawing_fanout_aggregate_first():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 70, 190, 100, "payments", ["2,094 rows", "one per event"], "bx")
    d += a(202, 120, 248, 120)
    d += '<path class="hz" d="M252,60 L432,60 L372,130 L372,180 L312,180 L312,130 Z"/>'
    d += t(342, 86, "squeeze", "bd", "middle") + t(342, 106, "group by order", "sm", "middle")
    d += t(342, 210, ["keep the captured", "method; count tries"], "sm", "middle")
    d += a(436, 120, 482, 120)
    d += b(486, 70, 190, 100, "pay", ["1,000 rows", "one per order"], "bx")
    d += b(486, 220, 190, 80, "orders", "1,000 rows", "bx")
    d += a(678, 120, 738, 160) + a(678, 260, 738, 210)
    d += b(742, 125, 248, 120, "Revenue report", ["1,000 rows", "₹23,99,700", "same as before the join"], "solid")
    d += t(600, 30, "check 3: bring both sides to the same grain, then join one to one", "sm", "middle")
    return figure(1000, 315, d,
                  "Payments, 2,094 rows with one per event, go through a funnel that groups them by order, keeping the captured method and counting attempts. "
                  "The result has 1,000 rows, one per order. It joins one to one with orders, 1,000 rows, giving a revenue report of 1,000 rows and ₹23,99,700, the same as before the join.",
                  "Aggregate before you join. The many side is squeezed to one row per order first, so nothing can fan out.")


DRAWINGS = {"fanout-hero": drawing_fanout_hero, "fanout-row-counter": drawing_fanout_row_counter,
            "fanout-key-check": drawing_fanout_key_check, "fanout-aggregate-first": drawing_fanout_aggregate_first}
