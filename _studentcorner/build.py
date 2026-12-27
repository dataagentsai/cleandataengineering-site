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
SRC_BS = Path(sys.argv[2]).expanduser() if len(sys.argv) > 2 else None
SRC_AC = Path(sys.argv[3]).expanduser() if len(sys.argv) > 3 else None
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
def convert(srcfile, path, label, title, desc, extra_crumb, src=None, sub=None):
    src = src or SRC; sub = sub or SUB_CRUMBS
    s = (src / srcfile).read_text()
    h1 = re.search(r"<h1>(.*?)</h1>", s).group(1)
    tags = re.findall(r'<(?:span|a)[^>]*class="tag"[^>]*?(?:href="(#[^"]*)")?[^>]*>(.*?)</(?:span|a)>', s)
    tagline = "".join((f'<a class="tag" href="{h}">{t}</a>' if h else f'<span class="tag">{t}</span>') for h, t in tags)
    body = s[s.index('<div class="wrap">'): s.rindex("</body>")]
    main = (crumbs(*sub, (extra_crumb, None)) + f'\n<p class="eyebrow" style="margin-top:22px">{label}</p>\n<h1>{h1}</h1>\n<p>{tagline}</p>\n' + AI_NOTE + "\n" + body)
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
PT = '<span class="pt2">In PT-2</span>'
NO = '<span class="extra">Not in PT-2</span>'

def card(href, name, text, status, soon=False, badge=""):
    cls = "soon" if soon else "live"
    tag = "div" if soon else "a"
    h = "" if soon else f' href="{href}"'
    return (f'<{tag} class="card {cls}"{h}><h3>{name}</h3><p>{text}</p><span class="pill{" soon" if soon else ""}">{status}</span>{badge}</{tag}>')

subject = (crumbs(*SUB_CRUMBS[:-1], ("Economics", None)) + '''
<p class="eyebrow" style="margin-top:22px">CBSE · Class 11</p>
<h1>Economics: Introductory Microeconomics</h1>
<p class="lede">Every chapter is taught in the same five steps, so you always know where you are: <b>Story</b> (the idea like you are 5), <b>Picture</b> (a drawing or mind map), <b>Play</b> (a simulation with a slider), <b>Maths</b> (the same idea as equations and graphs), <b>Check</b> (questions with hidden answers). Each chapter ends with a <b>minimum-notes table</b>: similar questions grouped on the left, the key words to write on the right.</p>
''' + AI_NOTE + '''
<div class="focus"><h3 style="margin-top:0">Periodic Test 2 (PT-2): what to study</h3>
<p>The CBSE Class 11 PT-2 portion for 2026-27 has one Economics micro unit: <b>Unit 5, Consumers Equilibrium and Demand</b>. Study these, in this order:</p>
<ol>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#utility">Utility, marginal utility, law of diminishing marginal utility</a></li>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#mu-equilibrium">Consumer equilibrium using marginal utility analysis</a></li>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#budget">Budget set and budget line</a></li>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#indifference">Preferences, indifference curve and map</a>, then <a href="''' + BASE + '''ch2-consumer-behaviour/#demand">equilibrium and demand</a> (schedule, market demand, shifts)</li>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#elasticity">Price elasticity: factors, percentage method, total expenditure method</a></li>
<li><a href="''' + BASE + '''ch2-consumer-behaviour/#exam">Minimum notes for exam answers</a></li>
<li><a href="''' + BASE + '''practice-paper-unit5-consumers-demand/">Practice paper for PT-2</a></li></ol>
<p style="margin-bottom:0"><b>Not in PT-2:</b> Chapter 1, and Chapters 3 to 5. <b>Also in the portion, not built here yet:</b> Statistics Unit 3 (mean, median, mode, correlation).</p></div>
<h2>Study material</h2>
<div class="cards">
''' + card(BASE + "ch1-introduction/", "1. Introduction", "Scarcity, choice, opportunity cost, central problems of an economy, the PPC.", "ready", badge=NO)
    + card(BASE + "ch2-consumer-behaviour/", "2. Theory of Consumer Behaviour", "Utility, budget line, indifference curves, demand, elasticity.", "ready", badge=PT)
    + card("", "3. Production and Costs", "Product curves, returns, cost curves.", "soon", True)
    + card("", "4. Firm under Perfect Competition", "Revenue, MR = MC, supply.", "soon", True)
    + card("", "5. Market Equilibrium", "Demand meets supply, price controls.", "soon", True) + '''
</div>
<h2>Exam notes</h2>
<p>The minimum-notes table is at the end of each chapter: <a href="''' + BASE + '''ch1-introduction/#exam">Chapter 1</a> · <a href="''' + BASE + '''ch2-consumer-behaviour/#exam">Chapter 2</a>.</p>
<h2>Practice papers</h2>
<div class="cards">
''' + card(BASE + "practice-paper-unit5-consumers-demand/", "Consumers Equilibrium and Demand", "30 marks, 45 minutes. Utility, indifference curves, market demand, elasticity (both methods).", "ready", badge=PT) + card(BASE + "practice-paper-ch1-2/", "Chapters 1–2", "40 marks, 60 minutes. MCQs, short and long answers, with marking points.", "ready", badge=NO) + '''
</div>
<h2>About the syllabus</h2>
<p>The chapters follow the NCERT book <i>Introductory Microeconomics</i> (older printings label it Class 12). CBSE teaches this micro content in Class 11 in the current syllabus, but schools differ, so check yours.</p>
''')
shell(BASE, "Economics, CBSE Class 11: study material and practice papers",
      "CBSE Class 11 Introductory Microeconomics explained simply, with mind maps, simulations, exam notes and a practice paper with answers.", subject)

# ---------- Business Studies ----------
BASE_BS = "/student-corner/cbse/class-11/business-studies/"
if SRC_BS:
    SUB_BS = [("CBSE", None), ("Class 11", None), ("Business Studies", BASE_BS)]
    for f, slug, ttl, d, cr in [
        ("ch7-sources-of-business-finance/index.html", "ch7-sources-of-business-finance/", "Unit 7: Sources of Business Finance (CBSE Class 11 Business Studies)", "Owners' funds, debentures, bank loans, public deposits, trade credit and inter-corporate deposits explained simply, with exam notes.", "Unit 7: Sources of Business Finance"),
        ("ch8-small-business-and-enterprises/index.html", "ch8-small-business-and-enterprises/", "Unit 8: Small Business and Enterprises (CBSE Class 11 Business Studies)", "Entrepreneurship development, Start-up India, funding, IPR, the MSMED Act, small business in rural India, NSIC and DIC, explained simply.", "Unit 8: Small Business and Enterprises"),
        ("ch9-internal-trade/index.html", "ch9-internal-trade/", "Unit 9: Internal Trade (CBSE Class 11 Business Studies)", "Wholesalers, retailers, itinerant and fixed shops, departmental and chain stores, and GST explained simply, with exam notes.", "Unit 9: Internal Trade")]:
        convert(f, BASE_BS + slug, "CBSE · Class 11 · Business Studies · Study material", ttl, d, cr, src=SRC_BS, sub=SUB_BS)
    convert("sample-papers/pt2-units-7-8-9.html", BASE_BS + "practice-paper-pt2-units-7-8-9/", "CBSE · Class 11 · Business Studies · Practice paper",
            "Practice paper: Business Studies Units 7, 8 and 9, with answers (CBSE Class 11)", "A 30-mark, 45-minute practice paper on sources of business finance, small business and internal trade, with marking points.",
            "Practice paper (PT-2)", src=SRC_BS, sub=SUB_BS)
    bs_page = (crumbs(("CBSE", None), ("Class 11", None), ("Business Studies", None)) + '''
<p class="eyebrow" style="margin-top:22px">CBSE · Class 11</p>
<h1>Business Studies</h1>
<p class="lede">Each unit is taught in plain words with pictures and comparison tables, then ends with a <b>minimum-notes table</b>: similar questions grouped on the left, the key words to write on the right.</p>
''' + AI_NOTE + '''
<div class="focus"><h3 style="margin-top:0">Periodic Test 2 (PT-2): what to study</h3>
<p>The CBSE Class 11 PT-2 portion for 2026-27 has three Business Studies units. Study these, in this order:</p>
<ol>
<li><a href="''' + BASE_BS + '''ch7-sources-of-business-finance/">Unit 7: Sources of Business Finance</a> (owners\' funds, debentures and bonds, bank and institution loans, public deposits, trade credit, ICD)</li>
<li><a href="''' + BASE_BS + '''ch8-small-business-and-enterprises/">Unit 8: Small Business and Enterprises</a> (entrepreneurship development, Start-up India, IPR, MSMED Act 2006, role of small business, NSIC and DIC)</li>
<li><a href="''' + BASE_BS + '''ch9-internal-trade/">Unit 9: Internal Trade</a> (wholesaler and retailer services, itinerant and fixed shops, departmental and chain stores, GST)</li>
<li><a href="''' + BASE_BS + '''practice-paper-pt2-units-7-8-9/">Practice paper for PT-2</a></li></ol></div>
<h2>Study material</h2>
<div class="cards">
''' + card(BASE_BS + "ch7-sources-of-business-finance/", "Unit 7: Sources of Business Finance", "Equity and preference shares, debentures, loans, deposits, trade credit.", "ready", badge=PT)
    + card(BASE_BS + "ch8-small-business-and-enterprises/", "Unit 8: Small Business and Enterprises", "Entrepreneurship, Start-up India, MSMED Act, NSIC and DIC.", "ready", badge=PT)
    + card(BASE_BS + "ch9-internal-trade/", "Unit 9: Internal Trade", "Wholesalers, retailers, store types, GST.", "ready", badge=PT) + '''
</div>
<h2>Practice papers</h2>
<div class="cards">
''' + card(BASE_BS + "practice-paper-pt2-units-7-8-9/", "Units 7, 8 and 9", "30 marks, 45 minutes, with marking points.", "ready", badge=PT) + '''
</div>
<p style="font-size:.9em;color:#6b6b6b">Lists and wording can differ between textbooks and teachers. Where your book words something differently, write the book\'s version.</p>
''')
    shell(BASE_BS, "Business Studies, CBSE Class 11: study material and practice paper",
          "CBSE Class 11 Business Studies Units 7, 8 and 9 explained simply, with exam notes and a practice paper with answers.", bs_page)

# ---------- Accountancy ----------
BASE_AC = "/student-corner/cbse/class-11/accountancy/"
if SRC_AC:
    SUB_AC = [("CBSE", None), ("Class 11", None), ("Accountancy", BASE_AC)]
    for f, slug, ttl, d, cr in [
        ("ch6-depreciation-provisions-reserves/index.html", "ch6-depreciation-provisions-reserves/", "Chapter 6: Depreciation, Provisions and Reserves (CBSE Class 11 Accountancy)", "Depreciation, SLM and WDV methods with a simulator, recording and disposal, provisions and reserves, explained simply with exam notes.", "Chapter 6: Depreciation, Provisions and Reserves"),
        ("ch7-trial-balance-and-errors/index.html", "ch7-trial-balance-and-errors/", "Chapter 7: Trial Balance and Rectification of Errors (CBSE Class 11 Accountancy)", "Trial balance, the four types of errors with a quiz, rectifying entries and the suspense account, explained simply.", "Chapter 7: Trial Balance and Errors"),
        ("ch8-financial-statements-i/index.html", "ch8-financial-statements-i/", "Chapter 8: Financial Statements of a Sole Proprietorship I (CBSE Class 11 Accountancy)", "Revenue and capital items, trading and profit and loss account, balance sheet and every adjustment, with a worked example and simulator.", "Chapter 8: Financial Statements (I)")]:
        convert(f, BASE_AC + slug, "CBSE · Class 11 · Accountancy · Study material", ttl, d, cr, src=SRC_AC, sub=SUB_AC)
    convert("sample-papers/pt2-chapters-6-7-8.html", BASE_AC + "practice-paper-pt2-chapters-6-7-8/", "CBSE · Class 11 · Accountancy · Practice paper",
            "Practice paper: Accountancy Chapters 6, 7 and 8, with answers (CBSE Class 11)", "A 30-mark, 45-minute practice paper on depreciation, trial balance and errors, and financial statements, with worked answers.",
            "Practice paper (PT-2)", src=SRC_AC, sub=SUB_AC)
    ac_page = (crumbs(("CBSE", None), ("Class 11", None), ("Accountancy", None)) + '''
<p class="eyebrow" style="margin-top:22px">CBSE · Class 11</p>
<h1>Accountancy</h1>
<p class="lede">Each chapter is taught with a story, worked numbers and a simulation, then ends with a <b>minimum-notes table</b>: similar questions grouped on the left, the key words to write on the right.</p>
''' + AI_NOTE + '''
<div class="focus"><h3 style="margin-top:0">Periodic Test 2 (PT-2): what to study</h3>
<p>The CBSE Class 11 PT-2 portion for 2026-27 has three Accountancy chapters. Study these, in this order:</p>
<ol>
<li><a href="''' + BASE_AC + '''ch6-depreciation-provisions-reserves/">Chapter 6: Depreciation, Provisions and Reserves</a> (SLM and WDV, recording, disposal, types of reserves)</li>
<li><a href="''' + BASE_AC + '''ch7-trial-balance-and-errors/">Chapter 7: Trial Balance and Rectification of Errors</a> (types of errors, rectifying entries, suspense account)</li>
<li><a href="''' + BASE_AC + '''ch8-financial-statements-i/">Chapter 8: Financial Statements of a Sole Proprietorship (I)</a> (trading and P&amp;L account, balance sheet, all the adjustments)</li>
<li><a href="''' + BASE_AC + '''practice-paper-pt2-chapters-6-7-8/">Practice paper for PT-2</a></li></ol></div>
<h2>Study material</h2>
<div class="cards">
''' + card(BASE_AC + "ch6-depreciation-provisions-reserves/", "6. Depreciation, Provisions and Reserves", "SLM, WDV, recording, disposal, provisions, reserves. With a depreciation simulator.", "ready", badge=PT)
    + card(BASE_AC + "ch7-trial-balance-and-errors/", "7. Trial Balance and Errors", "Trial balance, four types of errors with a quiz, suspense account.", "ready", badge=PT)
    + card(BASE_AC + "ch8-financial-statements-i/", "8. Financial Statements (I)", "Trading and P&amp;L account, balance sheet, adjustments, worked example.", "ready", badge=PT) + '''
</div>
<h2>Practice papers</h2>
<div class="cards">
''' + card(BASE_AC + "practice-paper-pt2-chapters-6-7-8/", "Chapters 6, 7 and 8", "30 marks, 45 minutes, with worked answers.", "ready", badge=PT) + '''
</div>
<p style="font-size:.9em;color:#6b6b6b">Wording and layouts can differ between textbooks and teachers. Where your book does it differently, follow the book.</p>
''')
    shell(BASE_AC, "Accountancy, CBSE Class 11: study material and practice paper",
          "CBSE Class 11 Accountancy: depreciation, trial balance and errors, financial statements, explained simply with simulators, exam notes and a practice paper.", ac_page)

# ---------- hub ----------
hub = (crumbs() .replace('<a href="/student-corner/">Student Corner</a>', "Student Corner") + '''
<p class="eyebrow" style="margin-top:22px">Student Corner</p>
<h1>Study material and practice papers</h1>
<p class="lede">Free, simple and picture-first. Find what you need by <b>board</b>, then <b>grade</b>, then <b>subject</b>. Inside each subject you will find study material, exam notes and practice papers.</p>
<h2>Find your subject</h2>
<table>
<tr><th>Board</th><th>Grade</th><th>Subject</th><th>What is there</th></tr>
<tr><td><b>CBSE</b></td><td>Class 11</td><td><a href="''' + BASE + '''">Economics (Introductory Microeconomics)</a></td><td>Study material (chapters 1–2) · Exam notes · Practice papers: <a href="''' + BASE + '''practice-paper-unit5-consumers-demand/">Consumers Equilibrium and Demand</a>, <a href="''' + BASE + '''practice-paper-ch1-2/">Chapters 1–2</a></td></tr>
<tr><td><b>CBSE</b></td><td>Class 11</td><td><a href="''' + BASE_BS + '''">Business Studies</a></td><td>Study material (Units 7–9) · Exam notes · <a href="''' + BASE_BS + '''practice-paper-pt2-units-7-8-9/">Practice paper</a></td></tr>
<tr><td><b>CBSE</b></td><td>Class 11</td><td><a href="''' + BASE_AC + '''">Accountancy</a></td><td>Study material (chapters 6–8) · Exam notes · <a href="''' + BASE_AC + '''practice-paper-pt2-chapters-6-7-8/">Practice paper</a></td></tr>
<tr><td>CBSE</td><td>Class 11</td><td>Applied Mathematics, English</td><td>Coming</td></tr>
<tr><td><b>English tests</b></td><td>Class 11 to 12 (applying abroad)</td><td><a href="/student-corner/english-tests/ielts/">IELTS Academic: preparation and roadmap</a></td><td>Test format · Score targets · 8-week plan · Tips for each part · IELTS or PTE</td></tr>
<tr><td>ICSE, State boards, IB</td><td>–</td><td>–</td><td>Coming, after CBSE</td></tr>
</table>
<h2>How the Student Corner is organised</h2>
<ol><li><b>Board</b>: CBSE first, others later.</li><li><b>Grade</b>: starting with Class 11.</li><li><b>Subject</b>: one page per subject, listing every chapter.</li><li><b>Type</b>: study material, exam notes, practice papers.</li></ol>
''' + AI_NOTE)
shell("/student-corner/", "Student Corner: study material and practice papers by board, grade and subject",
      "Free study material, exam notes and practice papers organised by board, grade and subject. Starting with CBSE Class 11 Economics.", hub)
