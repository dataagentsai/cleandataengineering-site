"""Drawings for 'Text-to-SQL vs a semantic layer: we asked 50 questions both ways'.
Scores and failure numbers come from _writing/bench/text_to_sql.json (one run, 50 questions).
kit, figure, E and ROOT arrive as globals from build.py."""


def _db(cx, top):
    """A small database cylinder."""
    return (f'<path class="hz" d="M{cx - 55},{top} L{cx - 55},{top + 60} Q{cx},{top + 82} {cx + 55},{top + 60} L{cx + 55},{top} Z"/>'
            f'<ellipse class="hz" cx="{cx}" cy="{top}" rx="55" ry="14"/>'
            f'<path class="ln" d="M{cx - 55},{top + 22} Q{cx},{top + 44} {cx + 55},{top + 22}"/>')


def drawing_t2s_setup():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(300, 15, 400, 75, "One business question", "\"web revenue by category, FY 2024-25?\"", "bxm")
    d += a(400, 92, 250, 133) + a(600, 92, 750, 133)
    d += b(40, 135, 420, 90, "Way A: the model writes SQL", ["SELECT ... FROM orders JOIN ...", "written fresh for every question"], "bx")
    d += b(540, 135, 420, 90, "Way B: the model picks", ["{ metric: revenue, by: category,", "filters: channel, financial year }"], "solid")
    d += a(750, 227, 750, 258)
    d += b(540, 260, 420, 70, "Plain code builds the SQL", "formulas and joins fixed, never guessed", "bx")
    d += a(340, 227, 450, 368) + a(680, 332, 555, 368)
    d += _db(500, 365) + t(500, 465, "the same sales database", "sm", "middle")
    d += b(40, 250, 240, 75, "49 of 50 right", "text-to-SQL", "bxs")
    d += b(730, 360, 240, 75, "44 of 50 right", "semantic layer", "bxs")
    d += t(160, 410, ["both got the same table list", "and the same business glossary"], "sm", "middle")
    return figure(1000, 480, d,
                  "One business question goes two ways. Way A: the model writes SQL itself; 49 of 50 answers right. Way B: the model picks a metric, a group-by and filters as JSON, and plain code builds the SQL; 44 of 50 right. Both query the same sales database and got the same table list and business glossary.",
                  "The test in one picture. Same model, same data, same glossary; only what the model may produce differs. Scores from one run of 50 questions.")


def drawing_t2s_scoreboard():
    t = kit.text
    # question number: kind of miss (r = confident wrong, y = empty or half an answer, w = refused)
    miss = {"a": {18: "r"}, "b": {16: "r", 33: "y", 44: "y", 45: "y", 46: "w", 47: "w"}}
    d = ""
    for way, x0, head in (("a", 40, "Way A, text-to-SQL: 49 of 50"), ("b", 560, "Way B, semantic layer: 44 of 50")):
        d += t(x0 + 198, 40, head, "tt", "middle")
        for n in range(1, 51):
            col, row = (n - 1) % 10, (n - 1) // 10
            x, y = x0 + col * 40, 65 + row * 42
            k = miss[way].get(n)
            if k is None:
                d += f'<rect class="hz" x="{x}" y="{y}" width="34" height="34" rx="5"/>'
                d += f'<path class="ln" d="M{x + 9},{y + 18} L{x + 15},{y + 25} L{x + 26},{y + 10}"/>'
            else:
                cls = {"r": "zr", "y": "zy", "w": "zg"}[k]
                d += f'<rect class="{cls}" x="{x}" y="{y}" width="34" height="34" rx="5"/>'
                d += f'<rect class="hz" x="{x}" y="{y}" width="34" height="34" rx="5" style="fill:none"/>'
                d += t(x + 17, y + 23, str(n), "bd", "middle")
    ly = 300
    d += f'<rect class="zr" x="150" y="{ly}" width="22" height="22" rx="4"/>' + t(180, ly + 17, "confident wrong number", "sm")
    d += f'<rect class="zy" x="420" y="{ly}" width="22" height="22" rx="4"/>' + t(450, ly + 17, "empty, or half an answer", "sm")
    d += f'<rect class="zg" x="690" y="{ly}" width="22" height="22" rx="4"/>' + t(720, ly + 17, "refused to answer", "sm")
    return figure(1000, 335, d,
                  "Two grids of 50 squares, one per question. Way A, text-to-SQL, has 49 ticks and one red square, question 18, a confident wrong number. Way B, semantic layer, has 44 ticks: question 16 is red, a confident wrong number; 33, 44 and 45 are yellow, empty or half an answer; 46 and 47 are green, refused.",
                  "Every question, both ways. Each square is one question; the numbered ones are the seven misses, coloured by what the person asking would have seen.")


def drawing_t2s_conditions():
    b, t = kit.box, kit.text
    d = t(500, 25, "why text-to-SQL did well in this run", "sm", "middle")
    d += b(30, 50, 290, 100, "A strong model", ["open weights, large,", "temperature 0"], "bx")
    d += b(355, 50, 290, 100, "Five clean tables", ["clear names,", "one obvious join path"], "bx")
    d += b(680, 50, 290, 100, "The same glossary", ["revenue, orders and the", "financial year, spelled out"], "bxs")
    # five little tables under the middle box
    for i in range(5):
        x = 395 + i * 44
        d += (f'<rect class="hz" x="{x}" y="175" width="34" height="40" rx="3"/>'
              f'<line class="ln" x1="{x}" y1="187" x2="{x + 34}" y2="187"/><line class="ln" x1="{x}" y1="200" x2="{x + 34}" y2="200"/>')
    # an open book under the glossary box
    d += ('<path class="hz" d="M765,180 Q795,168 825,180 L825,222 Q795,210 765,222 Z"/>'
          '<path class="hz" d="M825,180 Q855,168 885,180 L885,222 Q855,210 825,222 Z"/>')
    # a medal under the model box
    d += ('<path class="ln" d="M160,168 L175,195 M200,168 L185,195"/>'
          '<circle class="pf pf-bxs" cx="180" cy="208" r="16"/><circle class="hz" cx="180" cy="208" r="16" style="fill:none"/>')
    d += b(200, 245, 600, 70, "Not tested here: a big, messy schema", "hundreds of columns, joins nobody wrote down", "bxm")
    return figure(1000, 330, d,
                  "Three reasons text-to-SQL did well in this run: a strong open-weights model at temperature 0; five clean tables with one obvious join path; the same business glossary given to both ways. Below, a dashed box: not tested here, a big messy schema with hundreds of columns.",
                  "The conditions favoured text-to-SQL. The glossary handed it most of what a semantic layer knows, as plain text.")


def drawing_t2s_miss_kinds():
    b, t, a = kit.box, kit.text, kit.arrow
    d = '<rect class="zg" x="20" y="40" width="300" height="200" rx="14"/>'
    d += '<rect class="zy" x="350" y="40" width="300" height="200" rx="14"/>'
    d += '<rect class="zr" x="680" y="40" width="300" height="200" rx="14"/>'
    d += b(45, 65, 250, 90, "Refused: 2", ["semantic layer", "questions 46 and 47"], "bx")
    d += b(375, 65, 250, 90, "Empty or half: 3", ["semantic layer", "questions 33, 44 and 45"], "bx")
    d += b(705, 65, 250, 90, "Confident wrong: 2", ["one each way", "questions 18 and 16"], "solid")
    d += t(170, 200, "\"I can't answer that\"", "sm", "middle")
    d += t(500, 200, "a blank, or two numbers", "sm", "middle")
    d += t(830, 200, "a plausible total, no warning", "sm", "middle")
    d += a(60, 275, 940, 275)
    d += t(500, 300, "harder for the person asking to notice", "sm", "middle")
    d += t(170, 30, "safe", "lbl", "middle") + t(830, 30, "dangerous", "lbl", "middle")
    return figure(1000, 315, d,
                  "Three zones from safe to dangerous. Green: refused, 2 misses, both semantic layer, questions 46 and 47. Yellow: empty or half an answer, 3 misses, all semantic layer, questions 33, 44 and 45. Red: confident wrong number, 2 misses, one each way, questions 18 and 16. An arrow below says: harder for the person asking to notice.",
                  "The seven misses sorted by what the person asking would see. The score counts them all the same; your finance team won't.")


def drawing_t2s_fixes():
    b, a, t, n = kit.box, kit.arrow, kit.text, kit.num
    fixes = [("More metrics", ["fixes 44, 46", "and 47"]), ("Ignore capitals", ["'Web' is 'web'", "fixes 45"]),
             ("Value exists?", ["'store' is a", "channel: fixes 33"]), ("Flag empty", ["no rows is news,", "not zero"]),
             ("Show the reading", ["\"all customers\"", "catches 16"])]
    d = ""
    for i, (title, sub) in enumerate(fixes):
        x = 15 + i * 197
        d += b(x, 40, 180, 100, title, sub, "bxs" if i < 4 else "bx") + n(x + 14, 40, i + 1)
        d += a(x + 90, 142, x + 90, 193)
    d += b(15, 195, 968, 75, "The semantic layer", "plain code around it, no better model needed", "solid")
    d += a(500, 272, 500, 303)
    d += b(300, 305, 400, 65, "A bank of 50 checked questions", "run after every change", "bx")
    return figure(1000, 385, d,
                  "Five numbered fixes feed into the semantic layer: more metrics fixes questions 44, 46 and 47; ignoring capitals fixes 45; checking a value exists in the field fixes 33; flagging empty answers; showing how the question was read catches 16. Below, a bank of 50 checked questions runs after every change.",
                  "Five small pieces of plain code, each pointed at a real miss from this run, and a question bank that keeps them fixed.")


DRAWINGS = {"t2s-setup": drawing_t2s_setup, "t2s-scoreboard": drawing_t2s_scoreboard, "t2s-conditions": drawing_t2s_conditions,
            "t2s-miss-kinds": drawing_t2s_miss_kinds, "t2s-fixes": drawing_t2s_fixes}
