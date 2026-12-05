"""Drawings for 'Grain first: the one question that saves a data model'. kit, figure, E and ROOT are injected by build.py.
Numbers come from _writing/bench/grain-first.json (sqlite3, one run)."""


def _person(cx, top, reach=0):
    """A stick person; reach = +1 points the right arm out, -1 the left arm."""
    d = (f'<circle class="hz" cx="{cx}" cy="{top + 13}" r="13"/>'
         f'<line class="lnc" x1="{cx}" y1="{top + 26}" x2="{cx}" y2="{top + 66}"/>'
         f'<line class="lnc" x1="{cx}" y1="{top + 66}" x2="{cx - 12}" y2="{top + 92}"/>'
         f'<line class="lnc" x1="{cx}" y1="{top + 66}" x2="{cx + 12}" y2="{top + 92}"/>')
    s = reach or 1
    d += f'<line class="lnc" x1="{cx}" y1="{top + 38}" x2="{cx + 30 * s}" y2="{top + 30}"/>'
    d += f'<line class="lnc" x1="{cx}" y1="{top + 38}" x2="{cx - 16 * s}" y2="{top + 58}"/>'
    return d


def _table(x, y, cols, rows, widths, hl=()):
    """A small hand-drawn table. hl = row indexes to shade butter yellow."""
    t = kit.text
    rh = 26
    w = sum(widths)
    d = ""
    for i in hl:
        d += f'<rect class="pf pf-bxs" x="{x + 2}" y="{y + rh * (i + 1) + 2}" width="{w - 4}" height="{rh - 2}"/>'
    d += f'<rect class="hz" style="fill:none" x="{x}" y="{y}" width="{w}" height="{rh * (len(rows) + 1)}" rx="6"/>'
    d += f'<line class="ln" x1="{x}" y1="{y + rh}" x2="{x + w}" y2="{y + rh}"/>'
    cx = x
    for j, c in enumerate(cols):
        d += t(cx + 10, y + 18, c, "sm")
        if j:
            d += f'<line class="ln" x1="{cx}" y1="{y}" x2="{cx}" y2="{y + rh * (len(rows) + 1)}" style="opacity:.35"/>'
        cx += widths[j]
    for i, r in enumerate(rows):
        cx = x
        for j, v in enumerate(r):
            d += t(cx + 10, y + rh * (i + 1) + 18, v, "tx")
            cx += widths[j]
    return d


def drawing_grain_two_analysts():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 26, "the same two tables, the same month, the same question: what was revenue?", "sm", "middle")
    d += _person(110, 60, 1) + t(110, 182, "Meera", "bd", "middle")
    d += _person(890, 60, -1) + t(890, 182, "Arjun", "bd", "middle")
    d += b(300, 70, 165, 100, "orders", ["1,000 rows", "one row = one order"], "bx")
    d += b(535, 70, 170, 100, "order_lines", ["2,213 rows", "one row = one item"], "bx")
    d += '<line class="lnd" x1="467" y1="120" x2="533" y2="120"/>' + t(500, 110, "join", "sm", "middle")
    d += a(146, 92, 296, 112, "sums order totals", lx=220, ly=86)
    d += a(856, 92, 709, 112, "joins, then sums", lx=785, ly=86)
    d += b(20, 205, 180, 80, "₹33,53,088", "the true revenue", "bx")
    d += b(800, 205, 180, 80, "₹91,65,408", "2.7 times too much", "bxs")
    d += b(310, 205, 380, 80, "The missing word: grain", "what does one row of each table mean?", "solid")
    return figure(1000, 300, d,
                  "Two analysts, Meera and Arjun, read the same two tables: orders, with one row per order, and order_lines, with one row per item. "
                  "Meera sums order totals from orders and gets ₹33,53,088. Arjun joins orders to order_lines, then sums order totals, and gets ₹91,65,408. "
                  "In the middle: the missing word is grain, what one row of each table means.",
                  "Both numbers come from one sqlite3 run on 1,000 made-up orders. Nobody typed a wrong number; one of them summed at the wrong grain.")


def drawing_grain_two_grains():
    t = kit.text
    d = t(200, 28, "orders", "bd", "middle") + t(200, 50, "grain: one row = one order", "sm", "middle")
    d += t(700, 28, "order_lines", "bd", "middle") + t(700, 50, "grain: one row = one item in an order", "sm", "middle")
    d += _table(70, 70, ["order_id", "order_total"], [["1", "₹5,946"], ["2", "₹2,499"], ["3", "₹7,095"]], [110, 150], hl=(0,))
    lines = [["1", "Running shoes", "₹2,499"], ["1", "Water bottle", "₹549"], ["1", "Socks, 3 pairs", "₹399"], ["1", "Running shoes", "₹2,499"],
             ["2", "Running shoes", "₹2,499"], ["3", "Running shoes", "₹2,499"], ["3", "Gym bag", "₹3,798"], ["3", "Socks, 3 pairs", "₹798"]]
    d += _table(500, 70, ["order_id", "product", "line_amount"], lines, [100, 170, 130], hl=(0, 1, 2, 3))
    d += kit.path("M332,110 Q420,120 496,150", "lnd")
    d += t(70, 230, ["order 1 is one row here,", "and four rows on the right.", "Neither table is wrong;", "they answer to different grains."], "sm")
    return figure(1000, 320, d,
                  "Two small tables. Orders, one row per order: order 1 ₹5,946, order 2 ₹2,499, order 3 ₹7,095. Order lines, one row per item: order 1 has four lines "
                  "(running shoes, water bottle, socks, running shoes), order 2 has one, order 3 has three. Order 1 is shaded in both.",
                  "The first three orders from the run. Order 1 is one row in orders and four rows in order_lines.")


def drawing_grain_copies():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 95, 170, 90, "Order 1", "order_total ₹5,946", "solid")
    d += a(182, 140, 228, 140, "join", ly=130)
    rows = [["Running shoes", "₹2,499", "₹5,946"], ["Water bottle", "₹549", "₹5,946"], ["Socks, 3 pairs", "₹399", "₹5,946"], ["Running shoes", "₹2,499", "₹5,946"]]
    d += '<rect class="pf pf-bxs" x="522" y="64" width="114" height="102"/>'
    d += _table(232, 36, ["product", "line_amount", "order_total"], rows, [160, 130, 120])
    d += t(577, 192, "copied onto every line", "sm", "middle")
    d += b(680, 30, 300, 90, "sum(order_total) = ₹23,784", "wrong: one order counted four times", "bxs")
    d += b(680, 150, 300, 90, "sum(line_amount) = ₹5,946", "right: the measure of this grain", "bx")
    d += a(644, 100, 676, 80) + a(644, 120, 676, 190)
    d += t(500, 268, "after the join, one row means one order line; only line-level numbers add up", "sm", "middle")
    return figure(1000, 285, d,
                  "Order 1, with an order total of ₹5,946, is joined to its four lines. The order total is copied onto each of the four rows. "
                  "Summing the order total gives ₹23,784, four times too much. Summing the line amount gives ₹5,946, which is right.",
                  "A join changes the grain. A number that belonged to the old grain gets copied, and copies add up.")


def drawing_grain_tag():
    t = kit.text
    d = '<rect class="hz" x="40" y="70" width="230" height="170" rx="6"/>'
    d += '<rect class="pf pf-bx" x="42" y="72" width="226" height="30"/>'
    d += "".join(f'<line class="ln" x1="40" y1="{102 + i * 28}" x2="270" y2="{102 + i * 28}"/>' for i in range(5))
    d += '<line class="ln" x1="120" y1="70" x2="120" y2="240"/><line class="ln" x1="195" y1="70" x2="195" y2="240"/>'
    d += t(155, 270, "order_lines", "bd", "middle")
    d += '<path class="ln" d="M270,90 Q330,60 372,96"/>'
    d += '<path class="hz" d="M372,80 L410,40 L960,40 L960,250 L410,250 L372,210 Z"/><circle class="hz" cx="395" cy="145" r="8"/>'
    rows = [("Grain", "one row = one item in one order"), ("Key", "order_id + line_no, never repeated"),
            ("Adds up here", "qty, line_amount"), ("Does not add up", "order_total (it belongs to the order)"),
            ("Test", "no key appears twice")]
    for i, (k, v) in enumerate(rows):
        y = 82 + i * 38
        d += t(440, y, k, "sm") + t(600, y, v, "tx")
    return figure(1000, 290, d,
                  "A small table called order_lines with a luggage tag tied to it. The tag reads: grain, one row is one item in one order; "
                  "key, order_id plus line_no, never repeated; adds up here, qty and line_amount; does not add up, order_total; test, no key appears twice.",
                  "Tie a grain tag to every table you publish. Five lines, and the next analyst never has to guess.")


DRAWINGS = {"grain-two-analysts": drawing_grain_two_analysts, "grain-two-grains": drawing_grain_two_grains,
            "grain-copies": drawing_grain_copies, "grain-tag": drawing_grain_tag}
