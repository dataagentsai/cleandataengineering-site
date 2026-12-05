"""Drawings for 'SCD types 1, 2 and 3 in one picture'. kit, figure, E and ROOT are injected by build.py.
Report answers come from _writing/bench/scd-types-in-one-picture.json (sqlite3, one run)."""


def _tbl(x, y, cols, rows, widths, hl=(), cls="tx"):
    """A small hand-drawn table; hl = row indexes shaded butter yellow."""
    t = kit.text
    rh = 28
    w = sum(widths)
    h = rh * (len(rows) + 1)
    d = "".join(f'<rect class="pf pf-bxs" x="{x + 2}" y="{y + rh * (i + 1) + 2}" width="{w - 4}" height="{rh - 3}"/>' for i in hl)
    d += f'<rect class="hz" style="fill:none" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
    d += f'<line class="ln" x1="{x}" y1="{y + rh}" x2="{x + w}" y2="{y + rh}"/>'
    cx = x
    for j, c in enumerate(cols):
        d += t(cx + 8, y + 19, c, "sm")
        cx += widths[j]
    for i, r in enumerate(rows):
        cx = x
        for j, v in enumerate(r):
            d += t(cx + 8, y + rh * (i + 1) + 20, v, cls)
            cx += widths[j]
    return d


def drawing_scd_three_ways():
    b, t = kit.box, kit.text
    d = t(500, 24, "Asha moves from Pune to Sydney on 1 July 2026. Where does her March order of ₹4,000 show up?", "sm", "middle")
    cols = [(10, "Type 1: overwrite", "one row; the old city is gone", "bx"),
            (345, "Type 2: add a row", "one row per version, with dates", "bx"),
            (680, "Type 3: add a column", "room for one old value", "bx")]
    for x, title, sub, k in cols:
        d += b(x, 45, 310, 74, title, sub, k)
    # type 1
    d += _tbl(45, 150, ["id", "city"], [["C042", "Sydney"]], [90, 150])
    d += t(150, 234, "Pune", "sm") + '<line class="ln" x1="146" y1="230" x2="190" y2="224"/>'
    d += t(200, 234, "overwritten, gone", "sm")
    # type 2
    d += _tbl(355, 150, ["key", "city", "from", "to", "now"],
              [["101", "Pune", "Jan 24", "Jun 26", "N"], ["102", "Sydney", "Jul 26", "open", "Y"]],
              [50, 74, 68, 68, 40], hl=(0,), cls="sm")
    # type 3
    d += _tbl(705, 150, ["id", "current", "previous"], [["C042", "Sydney", "Pune"]], [80, 90, 90])
    d += t(500, 268, "the March order lands in", "sm", "middle")
    d += b(10, 285, 310, 82, "Sydney", "history rewritten", "bxs")
    d += b(345, 285, 310, 82, "Pune", "as it was on the day", "solid")
    d += b(680, 285, 310, 82, "Sydney", "Pune only via previous", "bx")
    return figure(1000, 380, d,
                  "Three customer tables side by side for Asha, who moved from Pune to Sydney on 1 July 2026. "
                  "Type 1 overwrites: one row, city Sydney, Pune crossed out. Type 2 adds a row: key 101 Pune from January 2024 to June 2026, not current; "
                  "key 102 Sydney from July 2026, current. Type 3 adds a column: current city Sydney, previous city Pune. "
                  "Underneath, where her March order of ₹4,000 lands in a sales-by-city report: Sydney for type 1, Pune for type 2, Sydney for type 3 unless you ask for the previous city.",
                  "One move, kept three ways. The answers come from a sqlite3 run with one made-up customer and two made-up orders.")


def drawing_scd_timeline():
    t = kit.text
    d = '<rect class="pf pf-bx" x="60" y="95" width="500" height="50" rx="10"/>'
    d += '<rect class="pf pf-bxs" x="560" y="95" width="380" height="50" rx="10"/>'
    d += '<line class="lnc" x1="60" y1="145" x2="940" y2="145"/>'
    d += t(310, 126, "lives in Pune", "bd", "middle") + t(750, 126, "lives in Sydney", "bd", "middle")
    d += t(60, 175, "Jan 2024", "sm", "middle") + t(940, 175, "Dec 2026", "sm", "middle")
    # the move: a suitcase
    d += '<line class="lnd" x1="560" y1="80" x2="560" y2="160"/>'
    d += ('<rect class="hz" x="538" y="38" width="44" height="32" rx="5"/><path class="ln" d="M552,38 L552,30 L568,30 L568,38"/>'
          '<line class="ln" x1="538" y1="52" x2="582" y2="52"/>')
    d += t(595, 60, "moves, 1 July 2026", "sm")
    # two orders
    for x, lab, amt in ((430, "10 Mar 2026", "₹4,000"), (790, "15 Sep 2026", "₹6,500")):
        d += f'<circle class="hz" cx="{x}" cy="145" r="10"/><circle class="hk" cx="{x}" cy="145" r="4"/>'
        d += f'<line class="ln" x1="{x}" y1="157" x2="{x}" y2="196"/>'
        d += t(x, 218, "order " + amt, "bd", "middle") + t(x, 240, lab, "sm", "middle")
    return figure(1000, 255, d,
                  "A timeline from January 2024 to December 2026. Asha lives in Pune until 1 July 2026, shown by a suitcase, then in Sydney. "
                  "She places an order of ₹4,000 on 10 March 2026, in Pune, and an order of ₹6,500 on 15 September 2026, in Sydney.",
                  "One customer, one move, two orders. The question every type answers differently: which city gets the March order?")


def drawing_scd_type2_keys():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 40, 260, 120, "Order O-1001", ["10 Mar 2026 · ₹4,000", "customer_key 101"], "bx")
    d += _tbl(420, 40, ["key", "id", "city", "valid", "now"],
              [["101", "C042", "Pune", "Jan 24 to Jun 26", "N"], ["102", "C042", "Sydney", "Jul 26 onwards", "Y"]],
              [55, 70, 80, 165, 45], hl=(0,))
    d += a(272, 90, 416, 86, "key 101", lx=344, ly=76)
    d += t(420, 150, "the key is stored with the order when it is loaded,", "sm")
    d += t(420, 172, "so the order points at the version true on that day", "sm")
    d += b(10, 210, 980, 74, "Join on customer_id C042 instead?",
           "both rows match, so every order is counted twice: ₹10,500 of real sales shows as ₹21,000", "bxm")
    d += '<line class="lnc" x1="30" y1="228" x2="52" y2="250"/><line class="lnc" x1="52" y1="228" x2="30" y2="250"/>'
    return figure(1000, 298, d,
                  "An order, O-1001 on 10 March 2026 for ₹4,000, carries customer_key 101 and points at exactly one row of the type 2 table: Pune, valid January 2024 to June 2026. "
                  "Below, a crossed-out note: joining on customer_id C042 matches both rows and counts every order twice, ₹10,500 of real sales showing as ₹21,000.",
                  "Type 2 works because the order carries the version's key, not just the customer's id.")


def drawing_scd_pick():
    b, a, t = kit.box, kit.arrow, kit.text
    qs = [(["Nobody ever needs", "the old value?"], "Type 1", "overwrite", "bx"),
          (["Only the value just", "before, side by side?"], "Type 3", "add a column", "bx"),
          (["Reports by what was", "true on the day?"], "Type 2", "add a row", "solid")]
    d = t(500, 22, "ask in order; stop at the first yes", "sm", "middle")
    for i, (q, ty, sub, k) in enumerate(qs):
        x = 30 + i * 330
        d += b(x, 40, 270, 96, q, "", "bxm")
        d += a(x + 135, 138, x + 135, 186, "yes", lx=x + 152, ly=166, anchor="start")
        d += b(x + 45, 188, 180, 70, ty, sub, k)
        if i < 2:
            d += a(x + 272, 88, x + 328, 88, "no", ly=78)
    return figure(1000, 272, d,
                  "Three questions in order. Nobody ever needs the old value? Type 1, overwrite. Only the value just before, side by side? Type 3, add a column. "
                  "Reports by what was true on the day? Type 2, add a row.",
                  "Picking a type is a question about the reports, not about the table. Many teams keep type 1 for some columns and type 2 for others.")


DRAWINGS = {"scd-three-ways": drawing_scd_three_ways, "scd-timeline": drawing_scd_timeline,
            "scd-type2-keys": drawing_scd_type2_keys, "scd-pick": drawing_scd_pick}
