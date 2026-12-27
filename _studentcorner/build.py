"""Student Corner: study material and practice papers by board, grade and subject.

    python3 _studentcorner/build.py SOURCE_DIR

SOURCE_DIR is the private working folder (CBSE Class 11 Introductory Microeconomics: index.html, assets/style.css,
ch1-introduction/, ch2-consumer-behaviour/, sample-papers/). It is not in this repo.
Writes /student-corner/ (hub), /student-corner/cbse/class-11/economics/ (subject page), one page per chapter and
the practice paper. The source pages are re-wrapped in the site header and footer, their stylesheet is scoped
under .sc so it cannot leak into the site, and any personal name is removed. Tree: board > grade > subject > type.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_site"))
sys.path.insert(0, str(ROOT / "_paths"))
import nav  # noqa: E402

SRC = Path(sys.argv[1]).expanduser()
SITE = "https://cleandataengineering.ai"
BASE = "/student-corner/cbse/class-11/economics/"
import os
BLOCKED = [x for x in os.environ.get("BLOCKED_NAMES", "").split(",") if x]  # private names that must never reach the public site

# ---------- scoped CSS ----------
def scope_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r":root\s*\{.*?\}", "", css, flags=re.S)
    media = ""
    m = re.search(r"@media[^{]*\{(.*)\}\s*$", css, re.S)
    if m:
        media = m.group(0); css = css[:m.start()]
    def pre(block):
        out = []
        for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", block):
            sels = [x.strip() for x in sel.split(",")]
            keep = []
            for x in sels:
                if x in ("*", "html", "body") or x.startswith(("html", "body", "header.page", "a ")) or x == "a":
                    continue
                keep.append(".sc " + x)
            if keep:
                out.append(", ".join(keep) + " {" + body.strip() + "}")
        return "\n".join(out)
    res = pre(css)
    if media:
        head = media[:media.index("{") + 1]
        inner = media[media.index("{") + 1: media.rindex("}")]
        res += "\n" + head + pre(inner) + "}"
    res += "\n.sc .tag { display:inline-block; font-size:11.5px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; background:var(--butter); color:var(--ink); border:1.5px solid var(--ink); padding:1px 12px; border-radius:999px; margin:0 6px 4px 0; text-decoration:none; }"
    res += "\n.sc .wrap { max-width:none; padding:0 0 40px; margin:0; }\n.sc a { color:var(--accent); }\n.sc table { table-layout:auto; }\n.sc table.notes { table-layout:fixed; }"
    return res

CSS = scope_css((SRC / "assets" / "style.css").read_text())

def clean(text):
    for b in BLOCKED:
        assert b not in text, "blocked name left in page: " + b
    return text

# ---------- page shell ----------
ABOUT = (ROOT / "about" / "index.html").read_text()
HEAD_TPL = ABOUT[:ABOUT.index("</head>")]

def shell(path, title, desc, main):
    head = re.sub(r"<title>.*?</title>", f"<title>{title} · Clean Data Engineering</title>", HEAD_TPL, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', head, count=1)
    head = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{SITE}{path}">', head, count=1)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title}">', head, count=1)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{desc}">', head, count=1)
    head = re.sub(r'<script type="application/ld\+json" data-seo="auto">.*?</script>', "", head, flags=re.S)
    html = (head + "<style>" + CSS + "\n.sc .crumbs { margin:22px 0 0; }</style>\n</head><body>\n" + nav.header() + "\n"
            '<main class="wrap sc" id="skip-target">\n' + main + "\n</main>\n" + nav.footer() + "\n</body></html>\n")
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(clean(html))
    print("wrote", out.relative_to(ROOT))

def crumbs(*items):
    parts = ['<a href="/">Home</a>', '<a href="/student-corner/">Student Corner</a>']
    for name, href in items:
        parts.append(f'<a href="{href}">{name}</a>' if href else name)
    return '<p class="crumbs">' + " › ".join(parts) + "</p>"

SUB_CRUMBS = [("CBSE", None), ("Class 11", None), ("Economics", BASE)]
AI_NOTE = ('<div class="warn"><b>How this was made.</b> Written by the site author with AI help (Claude). The practice questions are '
           '<b>new questions in the CBSE style, not real past papers</b>. Check answers with your teacher and your textbook.</div>')

# ---------- chapter and paper pages ----------
def convert(srcfile, path, label, title, desc, extra_crumb):
    s = (SRC / srcfile).read_text()
    h1 = re.search(r"<h1>(.*?)</h1>", s).group(1)
    tags = re.findall(r'<(?:span|a)[^>]*class="tag"[^>]*?(?:href="(#[^"]*)")?[^>]*>(.*?)</(?:span|a)>', s)
    tagline = "".join((f'<a class="tag" href="{h}">{t}</a>' if h else f'<span class="tag">{t}</span>') for h, t in tags)
    body = s[s.index('<div class="wrap">'): s.rindex("</body>")]
    main = (crumbs(*SUB_CRUMBS, (extra_crumb, None)) + f'\n<p class="eyebrow" style="margin-top:22px">{label}</p>\n<h1>{h1}</h1>\n<p>{tagline}</p>\n' + AI_NOTE + "\n" + body)
    shell(path, title, desc, main)

convert("ch1-introduction/index.html", BASE + "ch1-introduction/", "CBSE · Class 11 · Economics · Study material",
        "Introduction to Microeconomics: scarcity, choice, PPC (CBSE Class 11 Economics)",
        "Chapter 1 of introductory microeconomics explained like you are 5, then with the maths: scarcity, opportunity cost, central problems, PPC, with a mind map, simulation and exam notes.",
        "Chapter 1: Introduction")
convert("ch2-consumer-behaviour/index.html", BASE + "ch2-consumer-behaviour/", "CBSE · Class 11 · Economics · Study material",
        "Theory of Consumer Behaviour: utility, budget line, demand, elasticity (CBSE Class 11 Economics)",
        "Chapter 2 of introductory microeconomics explained simply: utility, budget line, indifference curves, demand and elasticity, with simulations and exam notes.",
        "Chapter 2: Consumer Behaviour")
convert("sample-papers/ch1-2.html", BASE + "practice-paper-ch1-2/", "CBSE · Class 11 · Economics · Practice paper",
        "Practice paper: Chapters 1-2, with answers (CBSE Class 11 Economics)",
        "A 40-mark, 60-minute practice paper on Introduction and Consumer Behaviour with MCQs, short and long answers, and marking points.",
        "Practice paper")

convert("sample-papers/pt2-unit5.html", BASE + "practice-paper-unit5-consumers-demand/", "CBSE · Class 11 · Economics · Practice paper",
        "Practice paper: Consumers Equilibrium and Demand, with answers (CBSE Class 11 Economics)",
        "A 30-mark, 45-minute practice paper on utility, consumer equilibrium, indifference curves, market demand and elasticity, with marking points.",
        "Practice paper: Consumers Equilibrium and Demand")

# ---------- subject page ----------
def card(href, name, text, status, soon=False):
    cls = "soon" if soon else "live"
    tag = "div" if soon else "a"
    h = "" if soon else f' href="{href}"'
    return (f'<{tag} class="card {cls}"{h}><h3>{name}</h3><p>{text}</p><span class="pill{" soon" if soon else ""}">{status}</span></{tag}>')

subject = (crumbs(*SUB_CRUMBS[:-1], ("Economics", None)) + '''
<p class="eyebrow" style="margin-top:22px">CBSE · Class 11</p>
<h1>Economics: Introductory Microeconomics</h1>
<p class="lede">Every chapter is taught in the same five steps, so you always know where you are: <b>Story</b> (the idea like you are 5), <b>Picture</b> (a drawing or mind map), <b>Play</b> (a simulation with a slider), <b>Maths</b> (the same idea as equations and graphs), <b>Check</b> (questions with hidden answers). Each chapter ends with a <b>minimum-notes table</b>: similar questions grouped on the left, the key words to write on the right.</p>
''' + AI_NOTE + '''
<h2>Study material</h2>
<div class="cards">
''' + card(BASE + "ch1-introduction/", "1. Introduction", "Scarcity, choice, opportunity cost, central problems of an economy, the PPC.", "ready")
    + card(BASE + "ch2-consumer-behaviour/", "2. Theory of Consumer Behaviour", "Utility, budget line, indifference curves, demand, elasticity.", "ready")
    + card("", "3. Production and Costs", "Product curves, returns, cost curves.", "soon", True)
    + card("", "4. Firm under Perfect Competition", "Revenue, MR = MC, supply.", "soon", True)
    + card("", "5. Market Equilibrium", "Demand meets supply, price controls.", "soon", True) + '''
</div>
<h2>Exam notes</h2>
<p>The minimum-notes table is at the end of each chapter: <a href="''' + BASE + '''ch1-introduction/#exam">Chapter 1</a> · <a href="''' + BASE + '''ch2-consumer-behaviour/#exam">Chapter 2</a>.</p>
<h2>Practice papers</h2>
<div class="cards">
''' + card(BASE + "practice-paper-unit5-consumers-demand/", "Consumers Equilibrium and Demand", "30 marks, 45 minutes. Utility, indifference curves, market demand, elasticity (both methods).", "ready") + card(BASE + "practice-paper-ch1-2/", "Chapters 1–2", "40 marks, 60 minutes. MCQs, short and long answers, with marking points.", "ready") + '''
</div>
<h2>About the syllabus</h2>
<p>The chapters follow the NCERT book <i>Introductory Microeconomics</i> (older printings label it Class 12). CBSE teaches this micro content in Class 11 in the current syllabus, but schools differ, so check yours.</p>
''')
shell(BASE, "Economics, CBSE Class 11: study material and practice papers",
      "CBSE Class 11 Introductory Microeconomics explained simply, with mind maps, simulations, exam notes and a practice paper with answers.", subject)

# ---------- hub ----------
hub = (crumbs() .replace('<a href="/student-corner/">Student Corner</a>', "Student Corner") + '''
<p class="eyebrow" style="margin-top:22px">Student Corner</p>
<h1>Study material and practice papers</h1>
<p class="lede">Free, simple and picture-first. Find what you need by <b>board</b>, then <b>grade</b>, then <b>subject</b>. Inside each subject you will find study material, exam notes and practice papers.</p>
<h2>Find your subject</h2>
<table>
<tr><th>Board</th><th>Grade</th><th>Subject</th><th>What is there</th></tr>
<tr><td><b>CBSE</b></td><td>Class 11</td><td><a href="''' + BASE + '''">Economics (Introductory Microeconomics)</a></td><td>Study material (chapters 1–2) · Exam notes · Practice papers: <a href="''' + BASE + '''practice-paper-unit5-consumers-demand/">Consumers Equilibrium and Demand</a>, <a href="''' + BASE + '''practice-paper-ch1-2/">Chapters 1–2</a></td></tr>
<tr><td>CBSE</td><td>Class 11</td><td>Applied Mathematics</td><td>Coming</td></tr>
<tr><td>ICSE, State boards, IB</td><td>–</td><td>–</td><td>Coming, after CBSE</td></tr>
</table>
<h2>How the Student Corner is organised</h2>
<ol><li><b>Board</b>: CBSE first, others later.</li><li><b>Grade</b>: starting with Class 11.</li><li><b>Subject</b>: one page per subject, listing every chapter.</li><li><b>Type</b>: study material, exam notes, practice papers.</li></ol>
''' + AI_NOTE)
shell("/student-corner/", "Student Corner: study material and practice papers by board, grade and subject",
      "Free study material, exam notes and practice papers organised by board, grade and subject. Starting with CBSE Class 11 Economics.", hub)
