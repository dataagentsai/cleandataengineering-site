"""Drawings for 'Why data projects fail in month 3, and the discovery that prevents it'. Globals kit, figure, E, ROOT are injected."""


def _waves(y, x0=0, x1=1000, step=50):
    d = f"M{x0},{y}"
    for x in range(x0, x1, step):
        d += f" Q{x + step / 4},{y - 8} {x + step / 2},{y} T{x + step},{y}"
    return f'<path class="ln" style="fill:none" d="{d}"/>'


def drawing_fm3_iceberg():
    t, n = kit.text, kit.num
    d = ""
    for x, m, s in [(150, "Month 1", "mock-ups loved"), (400, "Month 2", "every demo green"), (850, "Month 3", "the first real data")]:
        d += t(x, 34, m, "bd", "middle") + t(x, 56, s, "sm", "middle")
    # iceberg below and above the water
    under = "M760,152 L905,152 L985,250 L950,385 L470,385 L430,300 L560,200 Z"
    d += f'<path class="pf pf-bx" d="{under}"/><path class="ln" style="fill:none" d="{under}"/>'
    d += '<path class="hz" d="M790,152 L830,102 L858,118 L905,152 Z"/>'
    d += _waves(152)
    # the boat, sailing towards it
    d += '<path class="hz" d="M540,118 L680,118 L662,150 L558,150 Z"/>'
    d += '<line class="ln" x1="610" y1="118" x2="610" y2="70"/><path class="hz" d="M613,72 L613,113 L656,113 Z"/>'
    d += t(530, 100, "the project", "sm", "end")
    d += t(200, 118, "above the water: green demos, a happy steering committee", "sm", "middle")
    items = ["sources not what anyone thought", "two meanings of revenue", "an owner nobody asked"]
    for i, s in enumerate(items):
        y = 248 + i * 42
        d += n(578, y - 6, i + 1) + t(602, y, s, "bd")
    d += t(220, 300, ["below the water: what discovery", "should have found in week one"], "sm", "middle")
    return figure(1000, 400, d,
                  "A boat labelled the project sails from month 1 to month 3 towards an iceberg. Above the water: green demos. Below the water, three hidden problems: sources not what anyone thought, two meanings of revenue, and an owner nobody asked.",
                  "Months 1 and 2 sail on the surface. Month 3 is when the project reaches what was under the water all along.")


def _cross(x, y):
    return (f'<line class="lnc" x1="{x - 9}" y1="{y - 9}" x2="{x + 9}" y2="{y + 9}"/>'
            f'<line class="lnc" x1="{x + 9}" y1="{y - 9}" x2="{x - 9}" y2="{y + 9}"/>')


def _tick(x, y):
    return f'<path class="lnc" style="fill:none" d="M{x - 10},{y} L{x - 3},{y + 8} L{x + 11},{y - 10}"/>'


def drawing_fm3_missed():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 24, "the nightly load reads only rows whose updated_at moved since last night", "sm", "middle")
    rows = [("Joseph joins", "a new row, updated_at set", "Picked up", "the load sees the new row", "bx", True),
            ("Asha moves, Pune to Mumbai", "changed by a bulk-update script", "Missed", "the script never touched updated_at", "bxm", False),
            ("Ravi is deleted", "the row is simply gone", "Missed", "no row left to find; he stays a customer here", "bxm", False)]
    for i, (c, cs, r, rs, k, ok) in enumerate(rows):
        y = 44 + i * 86
        d += b(10, y, 340, 70, c, cs, "bx")
        d += a(352, y + 35, 428, y + 35)
        d += b(430, y, 560, 70, r, rs, k)
        d += _tick(470, y + 35) if ok else _cross(470, y + 35)
    d += t(500, 316, "the load succeeded, and two of three changes were lost", "bd", "middle")
    return figure(1000, 330, d,
                  "Three changes on a customer table. Joseph joins and is picked up. Asha moves from Pune to Mumbai through a bulk script that never touched updated_at, and is missed. Ravi is hard-deleted and is missed, so he stays a customer in the platform.",
                  "An incremental load trusts one column. Discovery asks who sets that column, and whether rows are ever really deleted.")


def drawing_fm3_two_revenues():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 115, 220, 100, "October orders", "the same rows", "bx")
    d += a(232, 145, 298, 90) + a(232, 185, 298, 240)
    d += b(300, 40, 300, 100, "The sales team's revenue", ["by order date,", "before returns"], "bx")
    d += b(300, 190, 300, 100, "Finance's revenue", ["by posting date,", "after returns"], "bx")
    d += a(602, 90, 658, 90) + a(602, 240, 658, 240)
    d += b(660, 55, 190, 70, "₹41.2 crore", "on the new dashboard", "bxs")
    d += b(660, 205, 190, 70, "₹38.1 crore", "in finance's report", "bxs")
    d += '<path class="ln" style="fill:none" d="M862,90 L882,90 L882,240 L862,240"/>'
    d += t(940, 160, "₹3.1 crore", "bd", "middle") + t(940, 182, "gap", "sm", "middle")
    d += t(500, 322, "neither number is wrong; nobody wrote down which one the dashboard should show", "sm", "middle")
    return figure(1000, 335, d,
                  "The same October orders feed two definitions of revenue: the sales team's, by order date before returns, and finance's, by posting date after returns. One gives 41.2 crore rupees and the other 38.1 crore, a gap of 3.1 crore.",
                  "Two honest definitions, two numbers, one meeting. Story numbers, not a measurement.")


def drawing_fm3_cost():
    b, t = kit.box, kit.text
    d = b(40, 210, 280, 80, "Found in discovery", "an hour to fix", "bx")
    d += b(340, 130, 280, 160, "Found in testing", "a week to fix", "bxs")
    d += b(640, 50, 320, 240, "Found after go-live", ["the business's trust,", "which takes far longer", "to win back"], "solid")
    d += ('<circle class="bx" cx="130" cy="160" r="13"/><line class="lnc" x1="130" y1="173" x2="130" y2="192"/>'
          '<line class="lnc" x1="130" y1="192" x2="120" y2="208"/><line class="lnc" x1="130" y1="192" x2="142" y2="208"/>'
          '<line class="lnc" x1="130" y1="180" x2="150" y2="168"/><line class="lnc" x1="130" y1="180" x2="114" y2="186"/>')
    d += t(40, 40, ["the same wrong definition", "of revenue, found three times"], "bd")
    return figure(1000, 300, d,
                  "Three stairs going up. A wrong definition of revenue found in discovery costs an hour; found in testing, a week; found after go-live, the business's trust.",
                  "Every mistake gets more expensive the later it is found. Discovery is the cheapest place in the project to be wrong.")


def drawing_fm3_three_weeks():
    b, a, t = kit.box, kit.arrow, kit.text
    weeks = [("Week 1", ["request all access", "pull and profile real", "data from every source", "meet every owner"], "bx"),
             ("Week 2", ["the thin slice: one table", "through every layer", "test the riskiest beliefs", "mid-discovery review"], "bx"),
             ("Week 3", ["re-estimate from the slice", "definitions signed", "by their owners", "full review, then decide"], "bxs")]
    d = ""
    for i, (w, s, k) in enumerate(weeks):
        x = 10 + i * 255
        d += b(x, 40, 240, 150, w, s, k)
        if i < 2:
            d += a(x + 242, 115, x + 253, 115)
    for y, n, k in [(40, "Go", "bx"), (95, "Go with changes", "bxs"), (150, "Stop", "solid")]:
        d += b(790, y, 200, 44, n, [], k)
        d += a(752, 115, 788, y + 22)
    d += t(500, 226, "before each test, write the kill line: the result that would change the plan", "sm", "middle")
    return figure(1000, 240, d,
                  "Three weeks in a row. Week 1: request access, profile real data, meet every owner. Week 2: a thin slice through every layer and tests of the riskiest beliefs. Week 3: re-estimate, signed definitions, a full review. Then a decision: go, go with changes, or stop.",
                  "A three-week discovery for a medium-sized project. Ending with 'stop' is a success: it saves the budget a failed build would have spent.")


DRAWINGS = {"fm3-iceberg": drawing_fm3_iceberg, "fm3-missed": drawing_fm3_missed, "fm3-two-revenues": drawing_fm3_two_revenues,
            "fm3-cost": drawing_fm3_cost, "fm3-three-weeks": drawing_fm3_three_weeks}
