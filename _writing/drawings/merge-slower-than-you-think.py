"""Drawings for 'MERGE is slower than you think: 4 ways to make upserts fast'.
kit, figure, E and ROOT are injected by build.py."""


def drawing_mrg_hero():
    b, a, t, n = kit.box, kit.arrow, kit.text, kit.num
    d = b(10, 60, 190, 100, "The changes", ["28,572 updates", "+ 5,000 new orders"], "bxs")
    d += a(202, 110, 250, 110)
    # the target: 30 day-files in a row
    d += t(610, 40, "THE TARGET TABLE: 3,000,000 ORDERS, ONE FOLDER PER DAY", "lbl", "middle")
    for i in range(30):
        x = 258 + i * 24
        hit = i >= 28
        d += f'<rect class="{"pf pf-bxs" if hit else "pf pf-bx"}" x="{x}" y="62" width="19" height="96" rx="3"/><rect class="ln" x="{x}" y="62" width="19" height="96" rx="3"/>'
    d += t(262, 180, "1 Nov", "sm") + t(966, 180, "30 Nov", "sm", "end")
    # step 1: the magnifier sweeps every file
    d += n(262, 228, 1) + t(285, 233, "find the matching rows: a join that, by default, reads every file of the target", "tx")
    d += '<path class="lnd" d="M268,252 L960,252"/>'
    d += '<circle class="hz" cx="600" cy="252" r="14"/><line class="lnc" x1="610" y1="262" x2="624" y2="278"/>'
    # step 2: rewrite the files that matched
    d += n(262, 313, 2) + t(285, 318, "rewrite every file that holds a match: the two newest days, 200,000 rows,", "tx")
    d += t(285, 340, "to change 28,572 of them", "tx")
    d += n(262, 383, 3) + t(285, 388, "commit: one new entry in the log removes the old files and adds the new ones", "tx")
    return figure(1000, 410, d,
                  "A box of changes points at a target table drawn as thirty daily files, the last two highlighted. Step 1, a magnifier sweeps across all thirty files to find matches. Step 2, the two files with matches are rewritten, 200,000 rows to change 28,572. Step 3, a commit in the log.",
                  "What one MERGE does. The slow parts are step 1, reading the whole target to find matches, and step 2, rewriting whole files to change a few rows.")


def drawing_mrg_bars():
    t = kit.text
    rows = [("Baseline", "ON t.id = s.id", 11.31, "bxm"), ("Date in the condition", "skips 28 of 30 days", 7.17, "bx"),
            ("Deletion vectors", "no rows copied", 7.91, "bx"), ("Broadcast the source", "target not shuffled", 4.49, "bx"),
            ("All three together", "slower than broadcast alone", 5.23, "solid")]
    X0, S = 260, 55
    d = t(500, 22, "seconds for the same MERGE, each on a fresh copy of the same table (shorter is better)", "sm", "middle")
    for i, (n, sub, secs, k) in enumerate(rows):
        y = 45 + i * 62
        d += t(20, y + 20, n, "bd") + t(20, y + 40, sub, "sm")
        cls = {"bxm": "pf pf-bxs", "bx": "pf pf-bx", "solid": "pf pf-solid"}[k]
        d += f'<rect class="{cls}" x="{X0}" y="{y + 6}" width="{secs * S}" height="30" rx="4"/><rect class="ln" x="{X0}" y="{y + 6}" width="{secs * S}" height="30" rx="4"/>'
        d += t(X0 + secs * S + 10, y + 27, f"{secs:.2f} s", "bd")
    d += f'<line class="ln" x1="{X0}" y1="40" x2="{X0}" y2="358"/>'
    return figure(1000, 370, d,
                  "Five bars. Baseline 11.31 seconds. Date in the condition 7.17. Deletion vectors 7.91. Broadcast the source 4.49. All three together 5.23, slower than broadcast alone.",
                  "Measured on a laptop with local Spark and Delta Lake, one run each. Every fix helped; together they did not add up.")


def drawing_mrg_fixes():
    b, t = kit.box, kit.text
    d = ""
    panels = [(10, 20, "1. Date in the condition", ["only open the days", "that can match"], "bx"),
              (510, 20, "2. Deletion vectors", ["mark old rows, don't", "copy whole files"], "bx"),
              (10, 205, "3. Broadcast the source", ["send the small side;", "the big side stays put"], "bx"),
              (510, 205, "4. Cluster by the key", ["matches sit together", "in a few files (not run)"], "bxm")]
    for x, y, n, s, k in panels:
        d += b(x, y, 250, 90, n, s, k)
    # 1: a fence around the last two days
    d += "".join(f'<rect class="hz" x="{285 + j * 16}" y="30" width="12" height="60" rx="2"/>' for j in range(10))
    d += '<rect class="lnd" x="406" y="22" width="40" height="76" rx="6" style="fill:none"/>'
    d += t(426, 118, "look here only", "sm", "middle")
    # 2: a page with a sticky note
    d += '<rect class="hz" x="800" y="25" width="70" height="88" rx="4"/>'
    d += "".join(f'<line class="ln" x1="810" y1="{40 + j * 14}" x2="860" y2="{40 + j * 14}"/>' for j in range(5))
    d += '<line class="lnc" x1="806" y1="68" x2="864" y2="68"/><rect class="zy" x="845" y="88" width="34" height="28" rx="2"/><rect class="ln" x="845" y="88" width="34" height="28" rx="2"/>'
    d += t(930, 70, ["a note,", "not a", "reprint"], "sm", "middle")
    # 3: one small parcel copied to three workers
    d += '<rect class="pf pf-bxs" x="290" y="225" width="26" height="20" rx="3"/><rect class="ln" x="290" y="225" width="26" height="20" rx="3"/>'
    for j in range(3):
        x = 350 + j * 52
        d += f'<rect class="hz" x="{x}" y="255" width="40" height="44" rx="5"/><rect class="pf pf-bxs" x="{x + 10}" y="262" width="20" height="14" rx="2"/><rect class="ln" x="{x + 10}" y="262" width="20" height="14" rx="2"/>'
        d += f'<line class="ln" x1="316" y1="240" x2="{x + 18}" y2="254"/>'
    # 4: ids in order, matches together
    for j in range(8):
        cls = "pf pf-bxs" if j in (2, 3) else "pf pf-bx"
        d += f'<rect class="{cls}" x="{785 + j * 24}" y="230" width="19" height="58" rx="3"/><rect class="ln" x="{785 + j * 24}" y="230" width="19" height="58" rx="3"/>'
    d += t(880, 312, "ids sorted: matches in 2 files", "sm", "middle")
    return figure(1000, 325, d,
                  "Four panels. One: a dashed fence around the last two of ten files, look here only. Two: a page with one line struck through and a sticky note. Three: one small parcel copied to three workers. Four: files sorted by id with the matches together in two of them; this one was not run.",
                  "Fixes 1 and 4 make finding cheaper, fix 2 makes rewriting cheaper, fix 3 stops the big table moving.")


DRAWINGS = {"mrg-hero": drawing_mrg_hero, "mrg-bars": drawing_mrg_bars, "mrg-fixes": drawing_mrg_fixes}
