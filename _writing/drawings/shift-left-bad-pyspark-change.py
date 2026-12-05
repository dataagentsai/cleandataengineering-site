"""Drawings for 'Shift left: catching a bad PySpark change before it ever runs'.
kit, figure, E and ROOT are injected by build.py. The finding quoted comes from _writing/bench/shift-left-bad-pyspark-change.json."""
import json as _json
import math as _math

_RUNS = _json.loads((ROOT / "_writing" / "bench" / "shift-left-bad-pyspark-change.json").read_text())["runs"]
_BAD = next(f for f in _RUNS["bad"]["findings"] if f["gate"] == "block")


def drawing_sl_timeline():
    b, a, t = kit.box, kit.arrow, kit.text
    stations = [("Editor", "you type it", "bx"), ("Commit", "on your laptop", "bx"), ("Pull request", "a reviewer looks", "solid"),
                ("Nightly run", "the job runs", "bx"), ("3 a.m.", "someone is paged", "bxm")]
    costs = ["seconds", "seconds", "about 1 second", "hours of a cluster", "hours, and a person"]
    d = t(500, 22, "the same bug costs more the further right it is found", "sm", "middle")
    for i, ((n, s, k), c) in enumerate(zip(stations, costs)):
        x = 10 + i * 198
        d += b(x, 60, 176, 84, n, s, k)
        if i < 4:
            d += a(x + 178, 102, x + 196, 102)
        d += t(x + 88, 208, c, "tx", "middle")
    d += '<line class="ln" x1="20" y1="160" x2="980" y2="160"/>'
    d += t(500, 182, "COST TO FIND AND FIX", "lbl", "middle")
    # a stop sign over the pull request
    cx, cy = 494, 264
    pts = " ".join(f"{cx + 30 * _math.cos(_math.radians(j * 45 + 22.5)):.1f},{cy + 30 * _math.sin(_math.radians(j * 45 + 22.5)):.1f}" for j in range(8))
    d += f'<polygon class="zr" points="{pts}"/><polygon class="ln" points="{pts}"/>' + t(cx, cy + 6, "STOP", "bd", "middle")
    d += t(cx + 45, 262, ["the static check stops the", "join here, before it runs"], "sm")
    d += '<path class="lnd" d="M494,231 L494,218"/>'
    d += t(800, 262, ["without it, the first sign", "is a bill or a page"], "sm", "middle")
    return figure(1000, 300, d, "Five stations from left to right: editor, commit, pull request, nightly run, and a 3 a.m. page. The cost to find a bug grows from seconds to hours of a cluster and a person. A stop sign under the pull request marks where the static check stops the bad join.",
                  "Shift left means moving the check toward the left of this line, where a bug costs seconds instead of a night.")


def drawing_sl_explode():
    t = kit.text
    d = t(500, 22, "a join with no condition pairs every order with every customer", "sm", "middle")
    orders = ["order 1", "order 2", "order 3", "order 4"]
    custs = ["Asha", "Ravi", "Meena"]
    for i, o in enumerate(orders):
        y = 60 + i * 52
        d += f'<rect class="bx" x="40" y="{y}" width="120" height="38" rx="8"/>' + t(100, y + 25, o, "tx", "middle")
    for j, c in enumerate(custs):
        y = 86 + j * 52
        d += f'<rect class="bxs" x="300" y="{y}" width="120" height="38" rx="8"/>' + t(360, y + 25, c, "tx", "middle")
    for i in range(4):
        for j in range(3):
            d += f'<line class="ln" x1="160" y1="{79 + i * 52}" x2="300" y2="{105 + j * 52}" stroke-opacity=".55"/>'
    # result grid 4 x 3
    for i in range(4):
        for j in range(3):
            d += f'<rect class="pf pf-solid" x="{520 + j * 62}" y="{60 + i * 52}" width="52" height="38" rx="5"/><rect class="ln" x="{520 + j * 62}" y="{60 + i * 52}" width="52" height="38" rx="5"/>'
    d += kit.arrow(430, 160, 505, 160)
    d += t(613, 290, "4 × 3 = 12 rows, all wrong", "bd", "middle")
    d += t(830, 110, ["at real sizes,", "say 20 lakh orders", "and 5 lakh customers:"], "sm", "middle")
    d += t(830, 190, "1 lakh crore rows", "bd", "middle")
    d += t(830, 220, ["and a cluster that", "runs until killed"], "sm", "middle")
    return figure(1000, 305, d, "Four orders on the left, three customers in the middle, with lines from every order to every customer. The result is a grid of twelve rows. At real sizes, 20 lakh orders and 5 lakh customers would make 1 lakh crore rows.",
                  "A cartesian product. Small inputs make a surprising table; real inputs make a job that never finishes.")


def drawing_sl_pr():
    b, t = kit.box, kit.text
    d = '<rect class="hz" x="10" y="10" width="980" height="330" rx="14"/>'
    d += t(30, 42, "Pull request #418: rename cust_id to customer_id", "bd")
    d += '<line class="ln" x1="10" y1="58" x2="990" y2="58"/>'
    d += '<rect class="zr" x="30" y="72" width="560" height="30" rx="4"/>' + t(40, 93, "-   joined = orders.join(customers, on=\"cust_id\", how=\"inner\")", "sm")
    d += '<rect class="zg" x="30" y="106" width="560" height="30" rx="4"/>' + t(40, 127, "+   joined = orders.join(customers)", "sm")
    # the bot's comment
    d += b(30, 160, 600, 160, "Fix before merge (1)", [f"{_BAD['check']} Join with no join condition",
                                                         f"{_BAD['file']}:{_BAD['line']}",
                                                         f"\"{_BAD['message']}\"",
                                                         f"found by {_BAD['tool']} {_BAD['tool_rule']}"], "bxs")
    d += b(660, 160, 310, 160, "Merge blocked", ["the check exited with code 1,", "so the pipeline is red", "before any Spark runs"], "solid")
    d += t(800, 93, "the diff: one argument lost", "sm", "middle")
    d += t(800, 127, "in a rename", "sm", "middle")
    return figure(1000, 350, d, "A pull request card. The diff shows the join condition removed during a rename. Below, the shift-left review comment: fix before merge, SL-COST-CODE-14, join with no join condition, at jobs/daily_sales.py line 7, found by pyspark-antipattern rule S011. Beside it: merge blocked.",
                  "The real finding from our run, as a reviewer would see it on the pull request.")


def drawing_sl_how():
    b, a, t = kit.box, kit.arrow, kit.text
    steps = [("Read the code", ["parse it into a tree;", "never run it"], "bx"),
             ("Match a rule", [".join() with no", "condition"], "bxs"),
             ("Name the check", ["SL-COST-CODE-14,", "one catalog id"], "bx"),
             ("Apply the gate", ["MUST, so block:", "exit code 1"], "solid")]
    d = t(500, 22, "what the static check does, in about a second", "sm", "middle")
    for i, (n, s, k) in enumerate(steps):
        x = 10 + i * 250
        d += b(x, 45, 225, 100, n, s, k) + kit.num(x + 14, 45, i + 1)
        if i < 3:
            d += a(x + 227, 95, x + 248, 95)
    d += t(500, 178, "several tools can find the same mistake; the catalog id makes them one finding with one rule for what happens next", "sm", "middle")
    return figure(1000, 195, d, "Four steps: read the code into a syntax tree without running it, match a rule for a join with no condition, name the catalog check SL-COST-CODE-14, and apply the gate: a MUST check blocks with exit code 1.",
                  "No Spark, no data, no cluster: the check reads the code the way a reviewer would, only every time.")


DRAWINGS = {"sl-timeline": drawing_sl_timeline, "sl-explode": drawing_sl_explode, "sl-pr": drawing_sl_pr, "sl-how": drawing_sl_how}
