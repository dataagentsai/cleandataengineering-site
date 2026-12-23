"""Principles and thinking inside System design: one page per idea under /system-design/.

    python3 _systemdesign/build.py        (calls this; then python3 _site/nav.py and python3 _site/seo.py)

PAGES is the list the hub shows. Raw ideas the owner dictates go to _systemdesign/principles-notes.md first;
they are grouped and drawn later. Each page: lede, drawings (kit, same hand-drawn style), plain text.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def _load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


wb = _load(ROOT / "_writing" / "build.py", "writing_build_pr")
kit, figure, E = wb.kit, wb.figure, wb.E
BASE = "/system-design/"


# ---------------------------------------------------------------- drawings for "why it matters in the AI era"

def d_cheap_code():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 24, "before AI", "tt", "middle") + t(750, 24, "with AI", "tt", "middle")
    d += b(20, 50, 130, 70, "Decide", ["what and how"], "bx") + a(152, 85, 182, 85)
    d += b(185, 50, 130, 70, "Write code", ["slow, costly"], "bxs") + a(317, 85, 347, 85)
    d += b(350, 50, 130, 70, "A system", ["that runs"], "bx")
    d += b(520, 50, 130, 70, "Decide", ["what and how"], "solid") + a(652, 85, 682, 85)
    d += b(685, 50, 90, 70, "Code", ["minutes"], "bxm") + a(777, 85, 807, 85)
    d += b(810, 50, 170, 70, "A system", ["that runs, maybe wrong"], "bx")
    d += t(500, 160, "typing code got cheap; deciding what to build, and whether it holds together, did not", "sm", "middle")
    return figure(1000, 180, d, "Before AI the slow step was writing code. With AI the slow step is deciding what to build and whether the parts hold together.",
                  "The scarce step moves from typing to deciding.")


def d_arrows():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 150, 60, "Service A", ["written by AI"], "bx") + b(250, 40, 150, 60, "Service B", ["written by AI"], "bx")
    d += b(470, 40, 150, 60, "Queue", ["written by AI"], "bx") + b(690, 40, 150, 60, "Database", ["written by AI"], "bx")
    d += a(182, 70, 248, 70) + a(402, 70, 468, 70) + a(622, 70, 688, 70)
    for x, s in ((215, "timeout?"), (435, "twice?"), (655, "full?")):
        d += t(x, 128, "?", "tt", "middle") + t(x, 150, s, "sm", "middle")
    d += t(500, 195, "each part works alone; the failures live in the arrows, and nobody asked the AI about the arrows", "sm", "middle")
    return figure(1000, 215, d, "Four parts each written by AI, joined by arrows labelled with open questions: timeout, delivered twice, disk full.",
                  "Parts are cheap now. The questions between the parts are the design.")


def d_agent_is_system():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(400, 20, 200, 80, "The model", ["one box"], "solid")
    for x, s in [(60, "Tools"), (250, "Data"), (440, "Checks"), (630, "Memory"), (820, "Cost limits")]:
        d += b(x, 150, 130, 56, s, [], "bx") + a(x + 65, 148, 500, 102)
    d += b(250, 250, 200, 56, "Retries and timeouts", [], "bxs") + b(550, 250, 200, 56, "Logs and traces", [], "bxs")
    d += t(500, 335, "an AI product is a system with a model inside it; the system decides if it is safe, fast and affordable", "sm", "middle")
    return figure(1000, 355, d, "A model box in the centre, surrounded by tools, data, checks, memory, cost limits, retries and traces.",
                  "The model is one part. Everything around it is system design.")


def d_speed():
    b, t = kit.box, kit.text
    d = t(250, 22, "without a design", "tt", "middle") + t(750, 22, "with a design", "tt", "middle")
    for i, x in enumerate((30, 130, 230, 330)):
        d += b(x, 50 + (i % 2) * 14, 80, 56, "Fast", [], "bxs")
    d += t(250, 150, "ship quickly, rebuild often", "sm", "middle")
    d += b(530, 40, 440, 30, "One design: where things go, what talks to what", [], "solid")
    for x in (540, 640, 740, 840):
        d += b(x, 90, 90, 56, "Fast", [], "bx")
    d += t(750, 170, "ship quickly, and it still fits", "sm", "middle")
    d += t(500, 205, "AI makes you faster in whatever direction you point it; the design is the direction", "sm", "middle")
    return figure(1000, 225, d, "Left: four fast pieces scattered and misaligned. Right: four fast pieces lined up under one design.",
                  "Speed multiplies a good design and a bad one equally.")


# ---------------------------------------------------------------- pages

WHY = dict(
    slug="why-it-matters",
    title="Why system design and systems thinking matter more in the AI era",
    summary="AI makes code cheap. What stays scarce is knowing what to build, how the parts fit, and what happens when they break.",
    blocks=[
        ("p", "For a long time, being able to write the code was the hard part. Today an AI assistant writes a working function, a service or a whole app in minutes. That sounds like the end of the need for design. It is the opposite. When the typing is cheap, the thinking is all that is left, and it matters more, because mistakes now arrive faster."),
        ("h", "1. Code got cheap. Judgment did not."),
        ("f", d_cheap_code),
        ("p", "AI is very good at the step in the middle. It does not know your users, your load, your budget or your rules unless you tell it. Deciding what to build and how it should hold together is still a human job, and it is now the main job."),
        ("h", "2. AI writes the parts. Someone owns the whole."),
        ("f", d_arrows),
        ("p", "Each piece an AI writes can be correct on its own. Trouble lives between pieces: what happens on a timeout, when a message arrives twice, when a disk fills, when two services disagree. These are system questions. A model asked for \"a function\" will not raise them. A person who thinks in systems will."),
        ("h", "3. An AI product is a system, with a model inside"),
        ("f", d_agent_is_system),
        ("p", "An AI agent or chatbot is not just a model. It is tools, data, checks, memory, limits on cost, retries and logs, joined together. Whether it is safe, fast and affordable depends on that system, not on the model alone. Building AI products is system design with a new kind of component."),
        ("h", "4. Speed multiplies whatever direction you point it"),
        ("f", d_speed),
        ("p", "With AI you can build the wrong thing very quickly, then build it again. A short design step, a page of requirements, a rough estimate and a picture of the parts, saves the rework. The faster the tools get, the more a clear design is worth."),
        ("h", "What systems thinking adds"),
        ("t", ["Habit", "In one line"], [
            ("See the whole", "Look at the parts, the links between them and the world around them, not one piece alone."),
            ("Ask about failure", "What happens when it is slow, down, full, wrong or attacked?"),
            ("Name the trade-off", "Every choice gives something up. Say what, out loud."),
            ("Use numbers", "Estimate users, load, size and cost before choosing a tool."),
            ("Keep it explainable", "If the design cannot be drawn on one page, nobody can own it, and AI cannot fix that."),
        ]),
        ("h", "What this means for you"),
        ("l", [
            "Use AI for the typing. Keep the thinking for yourself: requirements, trade-offs, failure cases.",
            "Review AI output as you would a new colleague's design, by asking about the arrows, not just the boxes.",
            "Learn the building blocks (caches, queues, replicas, retries) so you can tell a good suggestion from a plausible one.",
            "Practise explaining a design on one page. That is how you check you understand it.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Pick something an AI wrote for you. What happens if the service it calls is slow for ten minutes?",
            "Which part of your current project could you not redraw from memory? That part is not yet yours.",
            "What number would change your design most if it were ten times bigger?",
        ]),
    ],
)

WHY["group"] = "Why and the ladder"

GROUP_ORDER = ["Why and the ladder", "Keep it simple", "Structure and change", "Failure and operations", "Testing",
               "Data design", "The My series: worked designs", "MyAnthropic"]


def _collect():
    """WHY plus every pages_*.py next to this file. Each module defines PAGES (dicts: slug, title, summary, group, blocks)."""
    pages = [WHY]
    for f in sorted(HERE.glob("pages_*.py")):
        sp = importlib.util.spec_from_file_location(f"sd_{f.stem}", f)
        mod = importlib.util.module_from_spec(sp)
        mod.kit, mod.figure, mod.E = kit, figure, E  # injected, like the blog drawings
        sp.loader.exec_module(mod)
        pages += mod.PAGES
    pages.sort(key=lambda p: (GROUP_ORDER.index(p["group"]), p.get("order", 50)))
    return pages


PAGES = _collect()


def linkify(text):
    """On the ladder page: turn page slugs written in plain text into links to those pages."""
    import re
    for pg in sorted(PAGES, key=lambda x: -len(x["slug"])):
        text = re.sub(rf'(?<![\w/-]){re.escape(pg["slug"])}(?![\w-])', f'<a href="{BASE}{pg["slug"]}/">{E(pg["title"])}</a>', text)
    return text


def render(blocks, links=False):
    out = ""
    for blk in blocks:
        k, v = blk[0], blk[1]
        if k == "p":
            out += f"<p>{linkify(E(v)) if links else E(v)}</p>"
        elif k == "h":
            out += f"<h2>{E(v)}</h2>"
        elif k == "f":
            out += v()
        elif k == "c":  # code block: ("c", [lines])
            out += "<pre><code>" + E("\n".join(v)) + "</code></pre>"
        elif k == "l":
            out += "<ul>" + "".join(f"<li>{E(x)}</li>" for x in v) + "</ul>"
        elif k == "t":
            out += ('<div class="tw"><table><tr>' + "".join(f"<th>{E(h)}</th>" for h in v) + "</tr>"
                    + "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in row) + "</tr>" for row in blk[2]) + "</table></div>")
    return out


def write_pages(crumbs, pager, write):
    for i, p in enumerate(PAGES):
        prev = (PAGES[i - 1]["title"], f"{BASE}{PAGES[i - 1]['slug']}/") if i else None
        nxt = (PAGES[i + 1]["title"], f"{BASE}{PAGES[i + 1]['slug']}/") if i + 1 < len(PAGES) else None
        body = (crumbs(("Home", "/"), ("System design", BASE), ("Principles and thinking", None))
                + f'<div class="hero" style="padding-top:28px"><h1>{E(p["title"])}</h1><p class="lede">{E(p["summary"])}</p></div>'
                + '<div class="page">' + render(p["blocks"], links=p["slug"] == "zero-to-hero") + "</div>" + pager(prev, nxt))
        write(f"{BASE}{p['slug']}/", p["title"], p["summary"], body)
