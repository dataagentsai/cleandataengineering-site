"""Drawings for 'Your SQL warehouse is awake at 3 a.m.: the idle tax'.
All rupee figures are an illustrative example (about Rs 1,000 an hour), not a measurement or a price.
Product facts (auto-stop defaults and minimums, start times) come from learn/databricks-compute/.
kit, figure, E and ROOT arrive as globals from build.py."""


def _bed(x, y):
    """A sleeping stick person in a bed; x, y is the bed's top-left corner."""
    return (f'<rect class="hz" x="{x}" y="{y}" width="150" height="34" rx="6"/>'
            f'<line class="lnc" x1="{x}" y1="{y - 22}" x2="{x}" y2="{y + 50}"/><line class="lnc" x1="{x + 150}" y1="{y}" x2="{x + 150}" y2="{y + 50}"/>'
            f'<circle class="hz" cx="{x + 24}" cy="{y - 8}" r="13"/>'
            f'<path class="pf pf-bx" d="M{x + 40},{y - 10} Q{x + 95},{y - 24} {x + 148},{y - 6} L{x + 148},{y} L{x + 40},{y} Z"/>'
            f'<path class="hz" d="M{x + 40},{y - 10} Q{x + 95},{y - 24} {x + 148},{y - 6} L{x + 148},{y} L{x + 40},{y} Z" style="fill:none"/>')


def drawing_idle_night():
    b, a, t = kit.box, kit.arrow, kit.text
    # moon and stars
    d = '<circle class="pf pf-bxs" cx="80" cy="60" r="32"/><circle class="hz" cx="80" cy="60" r="32" style="fill:none"/>'
    d += '<circle cx="96" cy="50" r="28" style="fill:#fff;stroke:none"/>'
    for sx, sy in ((180, 40), (250, 80), (330, 30), (680, 40), (760, 85)):
        d += f'<path class="ln" d="M{sx - 6},{sy} L{sx + 6},{sy} M{sx},{sy - 6} L{sx},{sy + 6}"/>'
    # a clock
    d += ('<circle class="hz" cx="900" cy="65" r="34"/><line class="lnc" x1="900" y1="65" x2="900" y2="42"/>'
          '<line class="lnc" x1="900" y1="65" x2="918" y2="65"/>') + t(900, 122, "3:00 a.m.", "bd", "middle")
    # the warehouse building with its lights on
    d += '<path class="hz" d="M380,130 L500,75 L620,130 Z"/><rect class="hz" x="390" y="130" width="220" height="180" rx="4"/>'
    for r in range(3):
        for c in range(3):
            x, y = 412 + c * 66, 148 + r * 50
            d += f'<rect class="pf pf-bxs" x="{x}" y="{y}" width="44" height="34" rx="3"/><rect class="hz" x="{x}" y="{y}" width="44" height="34" rx="3" style="fill:none"/>'
    d += t(500, 335, "the SQL warehouse: lights on", "bd", "middle")
    # who keeps it awake
    d += b(20, 170, 270, 80, "Sales dashboard", "refreshes every 10 minutes", "bx")
    d += a(292, 210, 386, 210)
    d += b(710, 170, 270, 80, "BI tool", "a test query every few minutes", "bxm")
    d += a(708, 210, 614, 210)
    # asleep, and the meter
    d += _bed(70, 330) + t(160, 412, "the analysts: asleep", "sm", "middle") + t(235, 315, "z z z", "sm")
    d += b(730, 300, 240, 80, "The meter runs", "₹1,000 an hour, say", "bxs")
    return figure(1000, 425, d,
                  "A night scene at 3 a.m. with a moon and stars. In the middle, the SQL warehouse building with all its lights on. A sales dashboard refreshing every 10 minutes and a BI tool sending a test query every few minutes both point at it. Below, the analysts are asleep in bed, and a meter runs at an example 1,000 rupees an hour.",
                  "Who keeps the warehouse awake at night: two small, regular queries. Nobody is looking, and the meter runs anyway. Rupee figure is an example.")


def drawing_idle_clock():
    t = kit.text
    x0, px, y0, py = 110, 13.5, 250, 3.8  # x: minutes since a refresh, y: idle minutes
    X = lambda m: x0 + m * px  # noqa: E731
    Y = lambda v: y0 - v * py  # noqa: E731
    d = f'<line class="ln" x1="{x0}" y1="{y0}" x2="{X(62)}" y2="{y0}"/><line class="ln" x1="{x0}" y1="{y0}" x2="{x0}" y2="{Y(50)}"/>'
    d += t(x0 - 10, Y(45) + 5, "45", "sm", "end") + t(x0 - 10, Y(10) + 5, "10", "sm", "end") + t(x0 - 10, y0 + 5, "0", "sm", "end")
    d += t(60, 140, ["idle", "minutes"], "sm", "middle")
    d += f'<line class="lnd" x1="{x0}" y1="{Y(45)}" x2="{X(62)}" y2="{Y(45)}"/>'
    d += t(X(31), Y(45) - 10, "auto-stop: shut down after 45 quiet minutes", "bd", "middle")
    pts = []
    for k in range(6):
        pts += [f"{X(k * 10)},{Y(0)}", f"{X(k * 10 + 10)},{Y(10)}"]
    d += f'<polyline class="lnc" fill="none" points="{" ".join(pts)}"/>'
    for k in range(7):
        d += f'<line class="lnd" x1="{X(k * 10)}" y1="{Y(10)}" x2="{X(k * 10)}" y2="{y0}"/>'
        d += f'<rect class="pf pf-bx" x="{X(k * 10) - 14}" y="{y0 + 10}" width="28" height="20" rx="3"/><rect class="hz" x="{X(k * 10) - 14}" y="{y0 + 10}" width="28" height="20" rx="3" style="fill:none"/>'
        d += t(X(k * 10), y0 + 50, f"{k * 10} min", "sm", "middle")
    d += t(X(31), y0 + 75, "a dashboard refresh every 10 minutes resets the timer to zero", "sm", "middle")
    d += t(X(31), Y(26), "the timer never climbs past 10, so the warehouse never stops", "sm", "middle")
    return figure(1000, 340, d,
                  "A chart over one hour. The idle timer climbs from 0 to 10 minutes, then drops back to 0 at each dashboard refresh, every 10 minutes, in a sawtooth. A dashed line at 45 idle minutes marks the auto-stop. The sawtooth never reaches it.",
                  "Why it never sleeps. Auto-stop waits for 45 quiet minutes, the default on Pro and classic warehouses; a refresh every 10 minutes never lets it get there.")


def drawing_idle_week():
    t, b = kit.text, kit.box
    x0, w = 110, 600
    H = lambda h: x0 + w * h / 24  # noqa: E731
    d = ""
    for h in (0, 3, 6, 9, 12, 15, 18, 21, 24):
        d += t(H(h), 38, f"{h:02d}:00", "sm", "middle")
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for i, day in enumerate(days):
        y = 50 + i * 38
        d += t(x0 - 15, y + 20, day, "tx", "end")
        d += f'<rect class="zr" x="{x0}" y="{y}" width="{w}" height="28" rx="4"/>'
        if i < 5:
            d += f'<rect class="pf pf-bx" x="{H(9)}" y="{y + 3}" width="{H(19) - H(9)}" height="22" rx="4"/>'
            d += f'<rect class="hz" x="{H(9)}" y="{y + 3}" width="{H(19) - H(9)}" height="22" rx="4" style="fill:none"/>'
        d += f'<rect class="hz" x="{x0}" y="{y}" width="{w}" height="28" rx="4" style="fill:none"/>'
    d += f'<line class="lnc" x1="{H(3)}" y1="45" x2="{H(3)}" y2="{50 + 7 * 38}"/>'
    d += t(H(3), 50 + 7 * 38 + 20, "3 a.m.: awake", "sm", "middle")
    d += t(H(14), 50 + 7 * 38 + 20, "people at work, 9 to 7", "sm", "middle")
    d += b(745, 50, 240, 70, "Awake: 720 hours", "about ₹7.2 lakh a month", "bx")
    d += b(745, 135, 240, 70, "Used: 220 hours", "about ₹2.2 lakh", "bx")
    d += b(745, 220, 240, 85, "Idle tax: 500 hours", ["about ₹5 lakh, for", "nobody"], "solid")
    return figure(1000, 365, d,
                  "One week as seven strips of 24 hours. Every strip is red: the warehouse is awake all day and night, weekends included. Only 9 a.m. to 7 p.m. on weekdays is marked as people at work. Monthly totals at the right: awake 720 hours, about 7.2 lakh rupees; used 220 hours, about 2.2 lakh; idle tax 500 hours, about 5 lakh, for nobody.",
                  "Kavya's week. Red is awake, blue is when someone was actually working. Example rate of ₹1,000 an hour; your rate will differ.")


def drawing_idle_settings():
    b, t = kit.box, kit.text
    d = b(15, 30, 310, 100, "1. A short auto-stop", ["Pro and classic: 10-minute minimum;", "serverless: 10 default, 5 in the UI"], "bxs")
    d += b(345, 30, 310, 100, "2. Refresh when read", ["working hours, hourly is plenty;", "no nights, no weekends"], "bxs")
    d += b(675, 30, 310, 100, "3. Right size, or serverless", ["start small, cap the clusters;", "serverless starts in seconds"], "bx")
    # a dial turned from 45 to 10
    d += ('<path class="hz" d="M90,250 A80,80 0 0 1 250,250 Z"/>'
          '<line class="lnc" x1="170" y1="250" x2="120" y2="196"/><line class="lnd" x1="170" y1="250" x2="230" y2="200"/>'
          '<circle class="hk" cx="170" cy="250" r="6"/>')
    d += t(110, 185, "10", "bd", "middle") + t(240, 190, "45", "sm", "middle") + t(170, 280, "idle minutes before it stops", "sm", "middle")
    # a week calendar: five days ticked, two crossed
    for i, day in enumerate("MTWTFSS"):
        x = 390 + i * 32
        d += f'<rect class="hz" x="{x}" y="170" width="28" height="70" rx="4"/>' + t(x + 14, 190, day, "sm", "middle")
        if i < 5:
            d += f'<path class="ln" d="M{x + 7},{218} L{x + 13},{226} L{x + 22},{208}"/>'
        else:
            d += f'<path class="ln" d="M{x + 7},{208} L{x + 21},{228} M{x + 21},{208} L{x + 7},{228}"/>'
    d += t(500, 280, "refresh on days people read it", "sm", "middle")
    # three sizes, the small one picked
    for i, (s, side) in enumerate((("S", 40), ("M", 56), ("L", 72))):
        x = 730 + i * 75
        y = 250 - side
        cls = "pf pf-bxs" if i == 0 else "pf pf-bx"
        d += f'<rect class="{cls}" x="{x}" y="{y}" width="{side}" height="{side}" rx="5"/><rect class="hz" x="{x}" y="{y}" width="{side}" height="{side}" rx="5" style="fill:none"/>'
        d += t(x + side / 2, y + side / 2 + 6, s, "bd", "middle")
    d += t(830, 280, "grow only when a query is slow", "sm", "middle")
    return figure(1000, 295, d,
                  "Three settings with small drawings. One: a short auto-stop, a dial turned from 45 to 10 idle minutes; Pro and classic have a 10-minute minimum, serverless defaults to 10 with 5 possible in the settings screen. Two: refresh when read, a week calendar with weekdays ticked and the weekend crossed out. Three: the right size or serverless, three squares small, medium and large with small picked; start small, cap the clusters, serverless starts in seconds.",
                  "The three settings that stop the idle tax. Defaults and minimums from the Databricks compute guide on this site; check the current documentation before you rely on them.")


DRAWINGS = {"idle-night": drawing_idle_night, "idle-clock": drawing_idle_clock, "idle-week": drawing_idle_week,
            "idle-settings": drawing_idle_settings}
