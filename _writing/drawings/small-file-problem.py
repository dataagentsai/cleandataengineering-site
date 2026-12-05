"""Drawings for 'The small file problem in one picture: 10,000 files vs 40'.
kit, figure, E and ROOT are injected by build.py."""


def _envelope(x, y, w=22, h=15):
    return (f'<rect class="hz" x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5"/>'
            f'<path class="ln" d="M{x},{y} L{x + w / 2},{y + h * 0.6} L{x + w},{y}" style="fill:none"/>')


def _parcel(x, y, w=120, h=88):
    return (f'<rect class="pf pf-bxs" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/><rect class="ln" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
            f'<line class="ln" x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}"/>'
            f'<line class="ln" x1="{x}" y1="{y + 22}" x2="{x + w}" y2="{y + 22}"/>')


def _person(cx, top):
    return (f'<circle class="hz" cx="{cx}" cy="{top}" r="12"/><line class="lnc" x1="{cx}" y1="{top + 12}" x2="{cx}" y2="{top + 46}"/>'
            f'<line class="lnc" x1="{cx}" y1="{top + 46}" x2="{cx - 11}" y2="{top + 66}"/><line class="lnc" x1="{cx}" y1="{top + 46}" x2="{cx + 11}" y2="{top + 66}"/>'
            f'<line class="lnc" x1="{cx}" y1="{top + 24}" x2="{cx + 20}" y2="{top + 14}"/><line class="lnc" x1="{cx}" y1="{top + 24}" x2="{cx - 18}" y2="{top + 34}"/>')


def drawing_sf_hero():
    t = kit.text
    d = t(250, 30, "10,000 FILES OF ABOUT 32 KB", "lbl", "middle") + t(760, 30, "40 FILES OF ABOUT 7 MB", "lbl", "middle")
    d += '<line class="lnd" x1="505" y1="15" x2="505" y2="380"/>'
    # a heap of envelopes, drawn as a tumbling grid
    for r in range(9):
        for c in range(14):
            x = 20 + c * 31 + (r % 2) * 9
            y = 55 + r * 24 + ((c * 7 + r * 3) % 5)
            d += _envelope(x, y)
    d += _person(90, 290) + t(125, 300, ["open, read, close,", "10,000 times"], "sm")
    for i in range(2):
        for j in range(2):
            d += _parcel(600 + j * 150, 60 + i * 112)
    d += _person(920, 290) + t(885, 300, ["open, read, close,", "40 times"], "sm", "end")
    d += f'<rect class="zr" x="290" y="300" width="180" height="56" rx="8"/>' + t(380, 337, "19.15 s", "bd", "middle")
    d += f'<rect class="zg" x="560" y="300" width="180" height="56" rx="8"/>' + t(650, 337, "0.65 s", "bd", "middle")
    d += t(505, 405, "the same 4,000,000 rows, the same query, on the same laptop", "sm", "middle")
    return figure(1000, 420, d,
                  "Left, a heap of tiny envelopes: 10,000 files of about 32 KB, read in 19.15 seconds. Right, four big parcels: 40 files of about 7 MB, read in 0.65 seconds. A stick person on each side opens, reads and closes each one.",
                  "The same data, packed two ways. Every envelope has to be found, opened and read on its own.")


def drawing_sf_cost():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "what the engine does for every single file, before it reads a row", "sm", "middle")
    steps = [("1. List it", ["find it in the", "folder listing"], "bx"), ("2. Open it", ["a request to the", "disk or the cloud"], "bx"),
             ("3. Read its footer", ["the file's own", "metadata"], "bxs"), ("4. Give it work", ["plan it into a task", "and track it"], "bx")]
    for i, (n, s, k) in enumerate(steps):
        x = 10 + i * 205
        d += b(x, 50, 172, 96, n, s, k)
        if i < 3:
            d += a(x + 174, 98, x + 203, 98)
    d += a(789, 98, 828, 98) + b(830, 50, 160, 96, "× 10,000", ["or × 40"], "solid")
    d += t(500, 185, "the rows themselves are the same either way; only this per-file overhead changes", "sm", "middle")
    return figure(1000, 200, d,
                  "Four steps repeated for every file: list it, open it, read its footer of metadata, give it work as part of a task. Multiplied by 10,000 or by 40.",
                  "Small files don't hold more data. They hold more overhead per row.")


def drawing_sf_how():
    b, t = kit.box, kit.text
    d = t(500, 22, "three common ways a table fills up with small files", "sm", "middle")
    # a dripping tap: streaming
    d += ('<path class="hz" d="M90,60 L190,60 L190,80 L150,80 L150,100 L130,100 L130,80 L90,80 Z"/>'
          '<circle class="pf pf-bx" cx="140" cy="118" r="6"/><circle class="ln" cx="140" cy="118" r="6"/>'
          '<circle class="pf pf-bx" cx="140" cy="140" r="5"/><circle class="ln" cx="140" cy="140" r="5"/>')
    d += "".join(_envelope(85 + j * 26, 160) for j in range(5))
    d += b(20, 200, 290, 90, "Streaming", ["every micro-batch writes", "its own few files"], "bx")
    # a cabinet with too many drawers: over-partitioning
    d += '<rect class="hz" x="415" y="50" width="160" height="130" rx="4"/>'
    for r in range(5):
        for c in range(4):
            d += f'<rect class="hz" x="{422 + c * 38}" y="{57 + r * 24}" width="32" height="18" rx="2"/><line class="ln" x1="{434 + c * 38}" y1="{66 + r * 24}" x2="{442 + c * 38}" y2="{66 + r * 24}"/>'
    d += b(350, 200, 290, 90, "Over-partitioning", ["a folder per date and city,", "a little data in each"], "bxs")
    # a calendar of small appends: frequent small writes
    d += '<rect class="hz" x="745" y="50" width="150" height="130" rx="6"/><line class="ln" x1="745" y1="75" x2="895" y2="75"/>'
    for r in range(4):
        for c in range(5):
            d += _envelope(752 + c * 28, 84 + r * 24, 18, 13)
    d += b(680, 200, 290, 90, "Frequent small writes", ["an append every minute,", "200 files each time"], "bx")
    return figure(1000, 305, d,
                  "Three cartoons: a dripping tap for streaming, where every micro-batch writes a few files; a cabinet with too many drawers for over-partitioning; a calendar full of envelopes for frequent small appends.",
                  "None of these is a mistake on its own. Left alone for a few months, each one ends at 10,000 files.")


def drawing_sf_fix():
    b, a, t = kit.box, kit.arrow, kit.text
    d = ""
    for r in range(5):
        for c in range(6):
            d += _envelope(20 + c * 30 + (r % 2) * 8, 45 + r * 24)
    d += t(110, 185, "many small files", "sm", "middle")
    d += a(230, 100, 330, 100)
    d += b(335, 55, 230, 92, "OPTIMIZE", ["compacts small files", "into big ones"], "solid")
    d += a(567, 100, 667, 100)
    d += _parcel(680, 50) + _parcel(810, 50)
    d += t(810, 185, "a few right-sized files", "sm", "middle")
    d += b(80, 215, 380, 80, "Auto compaction", "small compactions right after writes", "bxs")
    d += b(540, 215, 380, 80, "Fewer write partitions", "write fewer, larger files in the first place", "bx")
    return figure(1000, 310, d,
                  "Many small envelopes go through OPTIMIZE and come out as a few big parcels. Below, two more fixes: auto compaction after writes, and writing fewer, larger files in the first place.",
                  "Fix the files you have with compaction; stop making new small ones at the write.")


DRAWINGS = {"sf-hero": drawing_sf_hero, "sf-cost": drawing_sf_cost, "sf-how": drawing_sf_how, "sf-fix": drawing_sf_fix}
