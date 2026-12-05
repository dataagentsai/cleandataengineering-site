"""Drawings for 'One slow task holds 199 others hostage: data skew and the supermarket queue'.
kit, figure, E and ROOT are injected by build.py. Bar lengths in skq-bars are the measured task times in _writing/bench/skew.json."""


def _person(cx, top, s=1.0):
    """A small stick person; top is the top of the head."""
    r = 11 * s
    hy = top + r
    return (f'<circle class="hz" cx="{cx}" cy="{hy}" r="{r}"/>'
            f'<line class="lnc" x1="{cx}" y1="{hy + r}" x2="{cx}" y2="{hy + r + 30 * s}"/>'
            f'<line class="lnc" x1="{cx}" y1="{hy + r + 10 * s}" x2="{cx - 13 * s}" y2="{hy + r + 22 * s}"/>'
            f'<line class="lnc" x1="{cx}" y1="{hy + r + 10 * s}" x2="{cx + 13 * s}" y2="{hy + r + 22 * s}"/>')


def drawing_skq_queue():
    t = kit.text
    d = t(500, 26, "200 tills open: 199 finished in two minutes, one is still scanning", "sm", "middle")
    for i, n in enumerate([1, 2, 3, 17, 198, 199, 200]):
        x0 = 30 + i * 138
        busy = n == 17
        d += _person(x0 + 55, 118)
        d += f'<rect class="{"bxs" if busy else "hz"}" x="{x0}" y="170" width="110" height="40" rx="5"/>'
        d += t(x0 + 55, 196, f"Till {n}", "tx", "middle")
        d += t(x0 + 55, 104, "still scanning" if busy else "done, idle", "bd" if busy else "sm", "middle")
        if busy:
            # a trolley piled high
            d += (f'<path class="hz" d="M{x0 + 8},280 L{x0 + 104},280 L{x0 + 92},332 L{x0 + 20},332 Z"/>'
                  f'<line class="lnc" x1="{x0 + 104}" y1="280" x2="{x0 + 118}" y2="266"/>'
                  f'<circle class="hz" cx="{x0 + 30}" cy="342" r="8"/><circle class="hz" cx="{x0 + 84}" cy="342" r="8"/>')
            for r in range(3):
                for c in range(5 - r):
                    d += f'<rect class="bxs" x="{x0 + 16 + r * 8 + c * 16}" y="{266 - r * 13}" width="13" height="12" rx="2"/>'
            d += t(x0 + 55, 374, "400 items", "bd", "middle")
    d += t(500, 405, "the shop cannot close until till 17 is done", "sm", "middle")
    return figure(1000, 420, d, "Seven of 200 supermarket tills. Six cashiers stand idle with the label 'done, idle'. At till 17 the cashier is still scanning a trolley piled with 400 items.",
                  "One trolley, 400 items, one till. The other 199 cashiers are finished and can't help, because each customer stays at one till.")


def drawing_skq_bars():
    t = kit.text
    s = 0.46  # pixels per millisecond
    x0 = 250
    runs = [("Skewed", 29, 1578), ("Salted, 32 buckets", 35, 207), ("AQE skew join", 26, 252)]
    d = t(x0, 28, "join stage task times, measured; bars drawn to scale", "sm")
    for i, (name, med, mx) in enumerate(runs):
        y = 55 + i * 95
        d += t(20, y + 34, name, "bd")
        for k, (lab, ms, cls) in enumerate([("median task", med, "pf pf-bx"), ("slowest task", mx, "pf pf-bxs")]):
            yy = y + k * 34
            w = ms * s
            d += f'<rect class="{cls}" x="{x0}" y="{yy}" width="{w}" height="24" rx="4"/><rect class="ln" x="{x0}" y="{yy}" width="{w}" height="24" rx="4"/>'
            label = f"{lab}: {ms:,} ms"
            if w > 300:
                d += t(x0 + w - 10, yy + 18, label, "tx", "end")
            else:
                d += t(x0 + w + 10, yy + 18, label, "tx")
    return figure(1000, 335, d, "Bar chart of measured join-stage task times. Skewed: median task 29 ms, slowest task 1,578 ms. Salted with 32 buckets: median 35 ms, slowest 207 ms. AQE skew join: median 26 ms, slowest 252 ms.",
                  "From one run on a laptop. Skewed, one task took over fifty times as long as the median one. Salting and AQE both cut the slowest task to about a quarter of a second.")


def drawing_skq_salt():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 40, 235, 95, "Orders of customer 0", ["1.6 million rows, each", "gets a salt from 0 to 31"], "bxs")
    d += b(20, 205, 235, 95, "Customer 0", ["one row, copied", "once per salt"], "bx")
    d += a(257, 87, 293, 87) + a(257, 252, 293, 252)
    for i, s in enumerate(["0", "1", "...", "31"]):
        x = 295 + i * 160
        if s == "...":
            d += t(x + 65, 95, "...", "tt", "middle") + t(x + 65, 260, "...", "tt", "middle")
            continue
        d += b(x, 55, 135, 65, f"salt {s}", "about 50,000 orders", "bxs")
        d += b(x, 220, 135, 65, f"copy {s}", "customer 0", "bx")
        d += f'<line class="lnd" x1="{x + 67}" y1="122" x2="{x + 67}" y2="218"/>'
    d += t(137, 165, ["join on customer and salt:", "each pair is its own task"], "sm", "middle")
    d += t(500, 330, "one hot key becomes 32 ordinary keys; the answer does not change", "sm", "middle")
    return figure(1000, 345, d, "Salting. The 1.6 million orders of customer 0 each get a salt from 0 to 31, making 32 groups of about 50,000. The one customer row is copied 32 times, once per salt. Each matching pair, salt 0 with copy 0 and so on, joins in its own task.",
                  "Salting splits one huge key into 32 ordinary ones. The big side is split at random; the small side is copied so every piece still finds its customer.")


def drawing_skq_cores():
    b, t = kit.box, kit.text
    d = '<rect class="bxm" x="20" y="20" width="450" height="300" rx="14"/>' + t(40, 48, "OUR LAPTOP: 4 CASHIERS", "lbl")
    for i in range(4):
        d += _person(70 + i * 55, 70, 0.9)
    for r in range(4):
        for c in range(13):
            d += f'<rect class="hz" x="{280 + c * 13}" y="{74 + r * 15}" width="10" height="11" rx="2"/>'
    d += t(365, 150, "200 baskets waiting", "sm", "middle")
    d += b(45, 185, 400, 115, "Time is the total work, shared by 4", ["salting adds work, so here", "it made the query slower"], "bx")
    d += '<rect class="bxm" x="530" y="20" width="450" height="300" rx="14"/>' + t(550, 48, "A CLUSTER: ABOUT 200 CASHIERS", "lbl")
    for i in range(12):
        d += _person(565 + i * 33, 70, 0.55)
    d += t(960, 100, "...", "tt", "end")
    d += t(755, 150, "every basket gets its own cashier", "sm", "middle")
    d += b(555, 185, 400, 115, "Time is the slowest basket", ["salting shrinks the slowest,", "so here it wins"], "solid")
    return figure(1000, 335, d, "Left, our laptop: four cashiers and a queue of 200 baskets; time is the total work shared by four, so salting's extra work made it slower. Right, a cluster: about 200 small cashiers, one per basket; time is the slowest basket, so salting wins.",
                  "The same fix, two answers. With few cores you pay for total work. With a core per task you pay for the slowest task.")


DRAWINGS = {"skq-queue": drawing_skq_queue, "skq-bars": drawing_skq_bars,
            "skq-salt": drawing_skq_salt, "skq-cores": drawing_skq_cores}
