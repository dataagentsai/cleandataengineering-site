"""Drawings for 'Broadcast join vs sort-merge join: we ran both at three sizes'.
kit, figure, E and ROOT are injected by build.py."""


def drawing_bsm_hero():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(245, 26, "BROADCAST JOIN", "lbl", "middle") + t(755, 26, "SORT-MERGE JOIN", "lbl", "middle")
    d += '<line class="lnd" x1="500" y1="15" x2="500" y2="430"/>'
    # left: the small table goes to the driver, then a copy to every executor
    d += b(10, 50, 140, 76, "Small table", "10,000 rows", "bxs")
    d += a(152, 88, 203, 88)
    d += b(205, 45, 190, 86, "Driver", ["collects it, builds", "a lookup table"], "solid")
    for i in range(3):
        x = 15 + i * 160
        d += a(300, 133, x + 72, 203)
        d += f'<rect class="pf pf-bxs" x="{x + 56}" y="207" width="32" height="22" rx="3"/><rect class="ln" x="{x + 56}" y="207" width="32" height="22" rx="3"/>'
        d += b(x, 240, 145, 110, f"Executor {i + 1}", ["its own big-table", "rows + the copy"], "bx")
    d += t(395, 170, "a copy to each", "sm")
    d += t(245, 395, ["only the small table moves;", "the big table stays where it is"], "sm", "middle")
    # right: both tables are cut by key and sent across the network
    tops = [520, 680, 840]
    for i, x in enumerate(tops):
        d += b(x, 50, 145, 80, f"Executor {i + 1}", ["both tables,", "keys all mixed"], "bx")
        d += b(x, 270, 145, 90, ["Keys " + ["0 to 3", "4 to 6", "7 to 9"][i]], ["sort both sides,", "then merge"], "bxs")
    for x1 in tops:
        for x2 in tops:
            d += f'<line class="ln" x1="{x1 + 72}" y1="132" x2="{x2 + 72}" y2="266"/>'
    d += t(755, 395, ["the shuffle: rows of BOTH tables", "cross the network, grouped by key"], "sm", "middle")
    return figure(1000, 440, d,
                  "Left, a broadcast join: the small table goes to the driver, which sends one copy to each of three executors; the big table never moves. Right, a sort-merge join: three executors each hold both tables with keys mixed; lines from every executor to every key bucket show both tables crossing the network, then each bucket sorts and merges.",
                  "Where each join moves data. Broadcast copies the small table everywhere. Sort-merge moves both tables, big one included.")


def drawing_bsm_bars():
    t = kit.text
    rows = [("10,000 rows", "0.7 MB", 1.01, 2.58), ("500,000 rows", "36 MB", 1.73, 3.04), ("3,000,000 rows", "216 MB", None, 5.9)]
    X0, S = 230, 110          # bars start at x=230, 110 px per second
    d = t(500, 22, "seconds to join a 5,000,000-row table to a dimension of three sizes (shorter is better)", "sm", "middle")
    for i, (n, mb, bc, sm) in enumerate(rows):
        y = 55 + i * 110
        d += t(20, y + 28, n, "bd") + t(20, y + 52, f"dimension: {mb}", "sm")
        if bc is None:
            d += f'<rect class="zr" x="{X0}" y="{y + 4}" width="240" height="30" rx="4"/>'
            d += f'<line class="lnc" x1="{X0 + 8}" y1="{y + 9}" x2="{X0 + 28}" y2="{y + 29}"/><line class="lnc" x1="{X0 + 28}" y1="{y + 9}" x2="{X0 + 8}" y2="{y + 29}"/>'
            d += t(X0 + 40, y + 25, "broadcast: failed, out of memory", "tx")
        else:
            d += f'<rect class="pf pf-bx" x="{X0}" y="{y + 4}" width="{bc * S}" height="30" rx="4"/><rect class="ln" x="{X0}" y="{y + 4}" width="{bc * S}" height="30" rx="4"/>'
            d += t(X0 + bc * S + 10, y + 25, f"broadcast {bc:.2f} s", "tx")
        d += f'<rect class="pf pf-bxs" x="{X0}" y="{y + 42}" width="{sm * S}" height="30" rx="4"/><rect class="ln" x="{X0}" y="{y + 42}" width="{sm * S}" height="30" rx="4"/>'
        d += t(X0 + sm * S + 10, y + 63, f"sort-merge {sm:.2f} s".replace("5.90", "5.9"), "tx")
    d += f'<line class="ln" x1="{X0}" y1="45" x2="{X0}" y2="385"/>'
    return figure(1000, 395, d,
                  "Horizontal bars. With a 10,000-row dimension, broadcast takes 1.01 seconds and sort-merge 2.58. With 500,000 rows, broadcast 1.73 and sort-merge 3.04. With 3,000,000 rows, broadcast fails with an out-of-memory error and sort-merge takes 5.9 seconds.",
                  "Measured on a laptop with local Spark, median of three runs. Broadcast wins while it fits, then stops working at all.")


def _jug(cx, fill_h, spill=False):
    """A cartoon jug 120 wide, 150 tall, rim at y=70, bottom at y=220."""
    d = ""
    if spill:
        d += f'<ellipse class="zr" cx="{cx}" cy="222" rx="95" ry="9"/>'
    d += f'<path class="hz" d="M{cx - 60},70 L{cx - 52},220 L{cx + 52},220 L{cx + 60},70"/>'
    top = 220 - fill_h
    d += f'<rect class="pf pf-bxs" x="{cx - 51}" y="{top}" width="102" height="{fill_h - 2}" rx="3"/>'
    if spill:
        d += f'<path class="zr" d="M{cx - 64},72 Q{cx - 40},44 {cx},48 Q{cx + 40},44 {cx + 64},72 Z"/>'
        for s in (-1, 1):
            d += (f'<path class="zr" d="M{cx + s * 58},70 Q{cx + s * 74},80 {cx + s * 70},{100 + (s + 1) * 15} '
                  f'L{cx + s * 62},{100 + (s + 1) * 15} Q{cx + s * 62},84 {cx + s * 56},74 Z"/>')
            d += f'<circle class="zr" cx="{cx + s * 68}" cy="{150 + (s + 1) * 15}" r="5"/>'
    return d


def drawing_bsm_jugs():
    t = kit.text
    d = t(500, 24, "the driver has one jug of memory (1 GB here); the whole small table must fit in it, as a lookup table", "sm", "middle")
    d += _jug(170, 8) + _jug(500, 60) + _jug(830, 150, spill=True)
    d += t(170, 255, "10,000 rows, 0.7 MB", "bd", "middle") + t(170, 278, "fits easily", "sm", "middle")
    d += t(500, 255, "500,000 rows, 36 MB", "bd", "middle") + t(500, 278, "fits", "sm", "middle")
    d += t(830, 255, "3,000,000 rows, 216 MB", "bd", "middle") + t(830, 278, "Spark gave up: not enough memory", "sm", "middle")
    d += t(500, 320, "in memory a table weighs more than its bytes on disk, and the jug already holds Spark's own work", "sm", "middle")
    return figure(1000, 335, d,
                  "Three jugs, each the driver's 1 GB of memory. The first holds a thin layer for the 10,000-row table, the second a little more for 500,000 rows, the third overflows for 3,000,000 rows and Spark gives up.",
                  "Why the 216 MB table broke a 1 GB driver: it is collected, turned into a lookup table, and has to share the jug.")


def drawing_bsm_copies():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 120, 170, 90, "Driver", ["holds the table", "once"], "solid")
    for r in range(3):
        for c in range(6):
            x, y = 300 + c * 95, 40 + r * 92
            d += f'<rect class="hz" x="{x}" y="{y}" width="78" height="70" rx="8"/>'
            d += f'<rect class="pf pf-bxs" x="{x + 22}" y="{y + 22}" width="34" height="26" rx="3"/><rect class="ln" x="{x + 22}" y="{y + 22}" width="34" height="26" rx="3"/>'
    d += a(192, 165, 292, 165)
    d += t(930, 92, ["every", "executor", "gets its", "own copy"], "sm", "middle")
    d += t(500, 345, "say, a 500 MB table and 40 executors: 20 GB copied before the join starts, and 500 MB held in every one", "sm", "middle")
    return figure(1000, 360, d,
                  "One driver box on the left sends the small table to a grid of eighteen executors, each holding its own copy.",
                  "On a real cluster the second limit appears: the copy is made once per executor, so a broadcast costs table size times executors.")


DRAWINGS = {"bsm-hero": drawing_bsm_hero, "bsm-bars": drawing_bsm_bars,
            "bsm-jugs": drawing_bsm_jugs, "bsm-copies": drawing_bsm_copies}
