"""Drawings for 'The Spark interview question everyone fumbles: explain a shuffle on a whiteboard'.
kit, figure, E and ROOT are injected by build.py. Five drawings that build the whiteboard answer step by step."""

_KEYS = ["A", "B", "C"]
_FILL = {"A": "pf pf-bx", "B": "pf pf-bxs", "C": "pf pf-solid"}


def _chip(x, y, key, w=26):
    """A small row card coloured by its key."""
    return (f'<rect class="{_FILL[key]}" x="{x}" y="{y}" width="{w}" height="20" rx="4"/>'
            f'<rect class="ln" x="{x}" y="{y}" width="{w}" height="20" rx="4"/>'
            f'<text class="tx" x="{x + w / 2}" y="{y + 15}" text-anchor="middle" style="font-size:14px">{key}</text>')


def _part(x, y, keys, w=150):
    d = f'<rect class="hz" x="{x}" y="{y}" width="{w}" height="40" rx="8"/>'
    for i, k in enumerate(keys):
        d += _chip(x + 10 + i * 34, y + 10, k)
    return d


def drawing_wb_narrow_wide():
    t = kit.text
    d = kit.num(30, 30, 1) + t(55, 36, "narrow or wide?", "bd")
    # narrow: each partition goes straight down
    d += t(250, 80, "NARROW: filter, select", "lbl", "middle")
    rows = [["A", "C", "B", "A"], ["B", "B", "C", "A"], ["C", "A", "B", "C"]]
    kept = [["A", "B", "A"], ["B", "B", "A"], ["A", "B"]]
    for i in range(3):
        x = 30 + i * 150
        d += _part(x, 100, rows[i], 140) + _part(x, 230, kept[i], 140)
        d += kit.arrow(x + 70, 144, x + 70, 226)
    d += t(250, 300, "each row stays in its partition", "sm", "middle")
    # wide: every partition sends to every partition
    d += '<line class="lnd" x1="500" y1="70" x2="500" y2="305"/>'
    d += t(750, 80, "WIDE: group by, join", "lbl", "middle")
    for i in range(3):
        x = 540 + i * 150
        d += _part(x, 100, rows[i], 140)
        d += _part(x, 230, [_KEYS[i]] * 4, 140)
    for i in range(3):
        for j in range(3):
            d += f'<line class="ln" x1="{610 + i * 150}" y1="144" x2="{610 + j * 150 + (i - 1) * 14}" y2="226" marker-end="url(#ar)"/>'
    d += t(750, 300, "rows move to the partition that owns their key", "sm", "middle")
    return figure(1000, 315, d, "Step 1. Left, narrow: three partitions of coloured rows each go straight down to a smaller partition, because a filter keeps rows where they are. Right, wide: three partitions each send rows to all three new partitions, one per key A, B and C.",
                  "Step 1: start with this. A narrow step keeps rows where they are. A wide step, like a group-by, needs every row of a key in one place, and that move is the shuffle.")


def drawing_wb_map_write():
    b, t = kit.box, kit.text
    d = kit.num(30, 30, 2) + t(55, 36, "the map side writes", "bd")
    d += ('<rect class="pf pf-bx" x="34" y="74" width="218" height="158" rx="12"/><rect class="bx" x="30" y="70" width="220" height="160" rx="12"/>'
          + t(140, 102, "Map task 1", "tt", "middle") + t(140, 126, "reads 8 rows, keys mixed", "sm", "middle"))
    for i, k in enumerate(["A", "C", "B", "A", "B", "C", "A", "B"]):
        d += _chip(48 + (i % 4) * 48, 160 + (i // 4) * 28, k, 40)
    d += kit.arrow(254, 150, 350, 150)
    d += t(302, 118, ["key picks", "the block"], "sm", "middle") + t(302, 176, ["hash(key)", "mod 3"], "sm", "middle")
    # the shuffle file on local disk with three blocks
    d += '<rect class="hz" x="355" y="70" width="330" height="160" rx="10"/>' + t(520, 98, "SHUFFLE FILE, LOCAL DISK", "lbl", "middle")
    for j, k in enumerate(_KEYS):
        x = 372 + j * 103
        d += f'<rect class="hz" x="{x}" y="112" width="92" height="100" rx="6"/>' + t(x + 46, 132, f"block {j + 1}", "sm", "middle")
        for r in range({"A": 3, "B": 3, "C": 2}[k]):
            d += _chip(x + 26, 140 + r * 23, k, 40)
    d += b(720, 90, 250, 120, "Plus a small index", ["where each block", "starts in the file"], "bxm")
    d += t(500, 262, "every map task does this: one file, one block per reducer", "sm", "middle")
    return figure(1000, 280, d, "Step 2. Map task 1 reads eight rows with mixed keys A, B and C. hash of the key mod 3 decides the block. It writes one shuffle file on local disk with block 1 holding the A rows, block 2 the B rows and block 3 the C rows, plus a small index of where each block starts.",
                  "Step 2: each map task sorts its rows into one block per reducer and writes them to its own local disk. Nothing has crossed the network yet.")


def drawing_wb_reduce_fetch():
    b, t = kit.box, kit.text
    d = kit.num(30, 30, 3) + t(55, 36, "the reduce side fetches", "bd")
    for i in range(3):
        y = 60 + i * 80
        d += f'<rect class="hz" x="30" y="{y}" width="300" height="62" rx="10"/>' + t(42, y + 22, f"map task {i + 1}'s file", "sm")
        for j, k in enumerate(_KEYS):
            cls = _FILL[k]
            d += (f'<rect class="{cls}" x="{45 + j * 92}" y="{y + 30}" width="80" height="24" rx="4"/><rect class="ln" x="{45 + j * 92}" y="{y + 30}" width="80" height="24" rx="4"/>'
                  + t(85 + j * 92, y + 47, f"block {j + 1}", "sm", "middle"))
        d += _chip(340, y + 32, "B", 30).replace(">B<", ">2<")
        d += f'<path class="ln" d="M{372},{y + 42} Q{500},{y + 42 + (1 - i) * 10} 628,{152 + (i - 1) * 22}" marker-end="url(#ar)"/>'
    d += t(470, 60, "over the network", "sm", "middle")
    d += b(632, 95, 200, 115, "Reducer 2", ["fetches block 2", "from every map task"], "bxs")
    d += kit.arrow(834, 152, 870, 152)
    d += b(872, 95, 113, 115, "Merge", ["sort, add", "up, write"], "solid")
    d += t(500, 300, "3 maps times 3 reducers is 9 fetches; 16 maps times 200 reducers would be 3,200", "sm", "middle")
    return figure(1000, 315, d, "Step 3. Three map task files, each with block 1, 2 and 3. Curved arrows carry block 2 from all three files over the network to reducer 2, which then merges: sorts, adds up and writes.",
                  "Step 3: each reducer pulls its own block from every map task, then merges what it got. This is the all-to-all part, and it starts only after every map task has finished.")


def drawing_wb_receipt():
    t = kit.text
    d = kit.num(30, 30, 4) + t(55, 36, "why it is expensive", "bd")
    # a long till receipt
    d += ('<path class="hz" d="M300,55 L700,55 L700,300 L686,312 L672,300 L658,312 L644,300 L630,312 L616,300 L602,312 L588,300 '
          'L574,312 L560,300 L546,312 L532,300 L518,312 L504,300 L490,312 L476,300 L462,312 L448,300 L434,312 L420,300 L406,312 '
          'L392,300 L378,312 L364,300 L350,312 L336,300 L322,312 L308,300 L300,306 Z"/>')
    d += t(500, 84, "THE SHUFFLE BILL", "lbl", "middle")
    items = [("turn rows into bytes", "every row"), ("write to local disk", "every byte"),
             ("send over the network", "most bytes"), ("read and turn back into rows", "every byte"),
             ("wait at the stage boundary", "slowest map task")]
    for i, (what, how) in enumerate(items):
        y = 118 + i * 34
        d += t(325, y, what, "tx") + t(675, y, how, "sm", "end")
    d += t(200, 140, ["and if one key", "is huge: skew"], "sm", "middle")
    d += t(830, 140, ["and if memory", "runs out: spill"], "sm", "middle")
    return figure(1000, 330, d, "Step 4. A till receipt titled 'the shuffle bill': turn rows into bytes, for every row; write to local disk, every byte; send over the network, most bytes; read and turn back into rows, every byte; wait at the stage boundary, for the slowest map task. Side notes: skew if one key is huge, spill if memory runs out.",
                  "Step 4: the shuffle bill. Your code did not change, but every byte was handled four times and every reducer waited for the slowest map task.")


def drawing_wb_shrink():
    b, t = kit.box, kit.text
    d = kit.num(30, 30, 5) + t(55, 36, "avoid it or shrink it", "bd")
    items = [("Broadcast join", ["copy the small table", "to every task; the big", "side never moves"], "solid"),
             ("Filter and prune first", ["fewer rows and columns", "cross the network"], "bx"),
             ("Combine on the map side", ["send partial sums,", "not every row"], "bxs"),
             ("Partition once, reuse", ["data already split by", "the join key, as when", "stored in buckets"], "bx")]
    for i, (n, s, k) in enumerate(items):
        x = 15 + i * 245
        d += b(x, 65, 228, 130, n, s, k)
    d += t(500, 230, "and let adaptive query execution merge tiny partitions and split skewed ones after the shuffle", "sm", "middle")
    return figure(1000, 250, d, "Step 5. Four boxes: broadcast join, copying the small table to every task so the big side never moves; filter and prune first; combine on the map side, sending partial sums; partition once and reuse, as with bucketed tables. A note below: let adaptive query execution merge tiny partitions and split skewed ones.",
                  "Step 5: end on how you avoid or shrink it. This is the part that tells an interviewer you have tuned a real job.")


DRAWINGS = {"wb-narrow-wide": drawing_wb_narrow_wide, "wb-map-write": drawing_wb_map_write,
            "wb-reduce-fetch": drawing_wb_reduce_fetch, "wb-receipt": drawing_wb_receipt, "wb-shrink": drawing_wb_shrink}
