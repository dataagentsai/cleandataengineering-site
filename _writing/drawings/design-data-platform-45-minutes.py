"""Drawings for 'Design a data platform in 45 minutes: a system-design interview walkthrough'.
Globals kit, figure, E, ROOT are injected."""


def drawing_dp45_clock():
    b, t = kit.box, kit.text
    x0, x1 = 80, 960
    sc = (x1 - x0) / 45
    stages = [(0, 5, "Clarify", ["who uses it,", "how fresh?"], "bxm"),
              (5, 15, "Sources", ["what comes in,", "how much, how?"], "bx"),
              (15, 30, "The drawing", ["the layers,", "end to end"], "solid"),
              (30, 40, "Deep dive", ["one hop,", "in detail"], "bx"),
              (40, 45, "Trade-offs", ["what you gave", "up, and why"], "bxs")]
    d = t(500, 26, "45 minutes, five stages; the drawing on the board grows at every one", "sm", "middle")
    # a small clock
    d += '<circle class="hz" cx="38" cy="96" r="24"/><line class="lnc" x1="38" y1="96" x2="38" y2="80"/><line class="lnc" x1="38" y1="96" x2="50" y2="101"/>'
    for i, (s, e, name, sub, k) in enumerate(stages):
        xa, xb = x0 + s * sc, x0 + e * sc
        fill = "bxs" if i % 2 else "bx"
        d += f'<rect class="pf pf-{fill}" x="{xa:.0f}" y="84" width="{xb - xa:.0f}" height="26" rx="4"/>'
        d += f'<line class="ln" x1="{xa:.0f}" y1="76" x2="{xa:.0f}" y2="118"/>'
        d += t(xa, 68, str(s), "sm", "middle")
        bx = 5 + i * 200
        d += f'<line class="lnd" x1="{(xa + xb) / 2:.0f}" y1="114" x2="{bx + 90}" y2="150"/>'
        d += b(bx, 152, 180, 100, name, sub, k)
    d += f'<line class="ln" x1="{x1}" y1="76" x2="{x1}" y2="118"/>' + t(x1, 68, "45 min", "sm", "middle")
    d += f'<line class="ln" x1="{x0}" y1="110" x2="{x1}" y2="110"/>'
    d += t(500, 288, "the interview is often lost in the first ten minutes, by drawing before asking", "sm", "middle")
    return figure(1000, 300, d,
                  "A 45-minute timeline split into five stages: clarify (0 to 5), sources (5 to 15), the drawing (15 to 30), deep dive (30 to 40), trade-offs (40 to 45).",
                  "The 45 minutes as a timeline. The drawing gets the biggest slice, but only after fifteen minutes of questions.")


def drawing_dp45_edges():
    b, a, t = kit.box, kit.arrow, kit.text
    ups = [("Orders database", "updates and deletes"), ("Payments API", "pulled, page by page"),
           ("Supplier files", "a CSV every night"), ("App events", "pushed, all day")]
    d = t(500, 24, "minute 15: the edges first; the middle stays empty until the sources are known", "sm", "middle")
    for i, (n, s) in enumerate(ups):
        y = 44 + i * 82
        d += b(10, y, 230, 66, n, s, "bx")
        d += a(242, y + 33, 298, y + 33)
    d += b(300, 44, 400, 312, "The data platform", ["drawn next, once the", "sources are known"], "bxm")
    downs = [("Dashboards", "daily sales by 7 a.m."), ("Demand model", "a forecast per store"), ("An agent", "typed tools, not SQL")]
    for i, (n, s) in enumerate(downs):
        y = 44 + i * 112
        d += b(760, y, 230, 90, n, s, "bxs")
        d += a(702, y + 45, 758, y + 45)
    d += t(125, 386, "upstreams: we don't own them", "sm", "middle") + t(875, 386, "downstreams: each needs its own freshness", "sm", "middle")
    return figure(1000, 400, d,
                  "Four sources on the left: orders database, payments API, supplier files, app events. Three users on the right: dashboards, a demand model, an agent. The platform in the middle is an empty dashed box.",
                  "Board, minute 15. Sources and users are on the board, with how each behaves. The platform box is still empty.")


def drawing_dp45_layers():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(10, 66, "CONTROL PLANE", "lbl")
    ctl = [(160, 250, "The manifest", "one YAML per source"), (440, 200, "Metadata DB", "validated config"),
           (670, 210, "Generators", "write the pipelines")]
    for i, (x, w, n, s) in enumerate(ctl):
        d += b(x, 30, w, 76, n, s, "bxs")
        if i < 2:
            d += a(x + w + 2, 68, ctl[i + 1][0] - 2, 68)
    d += a(775, 108, 775, 168, "run and record", lx=790, ly=142, anchor="start")
    d += '<line class="lnd" x1="150" y1="172" x2="860" y2="172"/>'
    d += t(10, 180, "DATA PLANE", "lbl")
    row = [("Sources", "we don't own", "bxm"), ("Ingestion", "one framework", "bx"), ("Bronze", "kept as it came", "bx"),
           ("Silver", "one clean row", "bx"), ("Gold", "shaped for use", "bxs"), ("Semantic", "one definition", "solid"),
           ("Uses", "dashboards, AI", "bxm")]
    for i, (n, s, k) in enumerate(row):
        x = 5 + i * 142
        d += b(x, 200, 124, 90, n, s, k)
        if i < 6:
            d += a(x + 126, 245, x + 140, 245)
    d += t(500, 322, "data moves one way: gold never reads bronze, and a dashboard never reads silver", "sm", "middle")
    return figure(1000, 335, d,
                  "The control plane on top: the manifest, a metadata database and generators that write pipelines. Below, the data plane: sources, ingestion, bronze, silver, gold, semantic, uses.",
                  "Board, minute 30. The middle row is the medallion; the control plane above turns written instructions into pipelines.")


def drawing_dp45_hop():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 80, 170, 90, "Bronze", "every row received", "bx")
    d += a(182, 125, 268, 125)
    d += b(270, 70, 210, 110, "The check", ["the contract:", "types, keys, rules"], "bxs")
    d += a(482, 100, 640, 60, "passes", ly=66)
    d += b(642, 16, 210, 90, "Silver", ["one row per order,", "merged on the key"], "bx")
    d += a(482, 150, 640, 192, "fails", ly=186)
    d += b(642, 150, 210, 90, "Quarantine", ["the row + the reason,", "replayed after a fix"], "bxm")
    notes = [("Run it twice?", "merge, so no double rows"), ("History?", "keep old addresses (Type 2)"),
             ("Hot data?", "same layers, run faster")]
    for i, (n, s) in enumerate(notes):
        x = 20 + i * 330
        d += f'<g transform="rotate({(-2, 1.5, -1)[i]} {x + 140} 310)">' + b(x, 272, 290, 76, n, s, "bxs") + '</g>'
    d += t(500, 378, "three questions every interviewer asks about this hop", "sm", "middle")
    return figure(1000, 390, d,
                  "Bronze rows go through a check. Rows that pass are merged into silver; rows that fail go to quarantine with the reason. Three sticky notes: run it twice, history, hot data.",
                  "Board, minute 40. One hop drawn in detail, with the three follow-up questions pinned below it.")


def drawing_dp45_full():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 20, 600, 62, "Control plane", "manifest, metadata, generators, a log of every run", "bx")
    d += b(660, 20, 320, 62, "Agents", "may only suggest, by pull request", "bxm")
    d += a(658, 51, 624, 51)
    row = [("Sources", "bxm"), ("Bronze", "bx"), ("Silver", "bx"), ("Gold", "bxs"), ("Semantic", "solid"), ("Uses", "bxm")]
    for i, (n, k) in enumerate(row):
        x = 20 + i * 162
        d += b(x, 110, 140, 66, n, [], k)
        if i < 5:
            d += a(x + 142, 143, x + 160, 143)
    for x1, x2, lbl in [(20, 484, "A · Acquire: get it in, clean"), (506, 808, "B · Model: shape and define"),
                        (830, 970, "C · Serve")]:
        d += f'<path class="ln" d="M{x1},190 L{x1},200 L{x2},200 L{x2},190"/>'
        d += t((x1 + x2) / 2, 224, lbl, "bd", "middle")
    d += b(20, 248, 950, 70, "Built in on every hop, from day one", "quality, lineage, freshness, cost, access, replay", "bxs")
    d += t(500, 348, "each part is a trade-off you can name: cost against freshness, speed against safety", "sm", "middle")
    return figure(1000, 360, d,
                  "The full board: a control plane and an agents box on top, the row from sources to uses in the middle, three services (acquire, model, serve) bracketed under it, and a band of built-in concerns at the bottom.",
                  "Board, minute 45. The same row, now with owners, built-in jobs and agents that may only suggest.")


DRAWINGS = {"dp45-clock": drawing_dp45_clock, "dp45-edges": drawing_dp45_edges, "dp45-layers": drawing_dp45_layers,
            "dp45-hop": drawing_dp45_hop, "dp45-full": drawing_dp45_full}
