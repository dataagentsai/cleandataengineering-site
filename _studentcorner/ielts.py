"""Student Corner: IELTS Academic preparation and roadmap (generic, no personal details).

    python3 _studentcorner/ielts.py

Writes /student-corner/english-tests/ielts/. Reuses the scoped Student Corner stylesheet from an
already-built subject page, so it needs no private source folder.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_site")); sys.path.insert(0, str(ROOT / "_paths"))
import nav  # noqa: E402

SITE = "https://cleandataengineering.ai"
PATH = "/student-corner/english-tests/ielts/"

built = (ROOT / "student-corner/cbse/class-11/business-studies/index.html").read_text()
CSS = next(m.group(1) for m in re.finditer(r"<style>(.*?)</style>", built, re.S) if ".sc .warn" in m.group(1))
ABOUT = (ROOT / "about" / "index.html").read_text()
HEAD_TPL = ABOUT[:ABOUT.index("</head>")]

TITLE = "IELTS Academic preparation and roadmap: format, scores, 8-week plan"
DESC = "A plain guide to IELTS Academic: what each section tests, what score to aim for, an 8-week study plan, tips for each section, IELTS versus PTE, and test-day advice."

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f"<table><tr>{h}</tr>{r}</table>"

main = '<p class="crumbs"><a href="/">Home</a> › <a href="/student-corner/">Student Corner</a> › English tests › IELTS</p>' + '''
<p class="eyebrow" style="margin-top:22px">English tests · For students applying abroad</p>
<h1>IELTS Academic: preparation and roadmap</h1>
<p class="lede">A plain guide for a student applying to study abroad. It covers what the test is, what score to aim for, an 8-week plan, and what to do in each section. IELTS tests everyday and academic English, not school subjects, so steady practice beats cramming.</p>
<div class="warn"><b>How this was made.</b> Written by the site author with AI help (Claude). Test formats, fees, score rules and which test a college accepts all change. <b>Check the official IELTS site and the college's own page before you book.</b></div>

<h2>1. What the test is</h2>
''' + table(["Part", "Time", "What you do", "Common trouble"], [
    ["Listening", "About 30 minutes, 40 questions", "Four recordings; answer as you listen", "Missing an answer while still thinking about the last one"],
    ["Reading", "60 minutes, 40 questions", "Three long passages, many question types", "Running out of time on the third passage"],
    ["Writing", "60 minutes, 2 tasks", "Task 1: describe a graph or chart (at least 150 words). Task 2: an essay (at least 250 words)", "Planning, structure and time; Task 2 counts for more"],
    ["Speaking", "11 to 14 minutes", "A live interview: about yourself, a short talk, then a discussion", "Short answers, long pauses, nerves"],
]) + '''
<p>Each part is scored from 0 to 9 in half-bands. The overall score is the average of the four parts. Many colleges also ask for a minimum in each part, so one weak section can cost you. The test can be taken on paper or on a computer; results usually come in a few days to about two weeks. A score is usually valid for two years.</p>

<h2>2. What score do you need?</h2>
''' + table(["Typical college requirement", "What it means"], [
    ["Overall 6.0, no part below 5.5 or 6.0", "Common for many business and general degrees; moderate effort"],
    ["Overall 6.5, no part below 6.0", "Common for stronger courses and some US colleges; aim here for safety margin"],
    ["Overall 7.0 and above", "Competitive courses such as law and medicine; needs months of focused work"],
]) + '''
<p>Each college sets its own number, so find it on the course page, then <b>aim half a band above it</b> in case of a bad day.</p>

<h2>3. Roadmap: 8 weeks, about 6 to 8 hours a week</h2>
<p>Start with a full practice test under real timing. The result tells you where to spend the next 8 weeks.</p>
''' + table(["Week", "Focus", "What to do"], [
    ["0", "Baseline", "One full practice test, timed. Mark each part. Note your weakest part"],
    ["1", "Know the test", "Read the official format guide. Learn the question types in Listening and Reading. Start a vocabulary notebook"],
    ["2", "Listening and Reading", "Two sections of each, timed. Review every wrong answer and write why you missed it"],
    ["3", "Writing Task 1", "Learn the structure: overview, key trends, comparisons. Write 3 graph descriptions in 20 minutes each"],
    ["4", "Writing Task 2", "Learn essay types: opinion, discussion, problem and solution. Write 3 essays in 40 minutes each; get feedback"],
    ["5", "Speaking", "Record yourself answering Part 1, 2 and 3 questions. Listen back for pauses and one-word answers"],
    ["6", "Mixed practice", "A full test of all four parts at the weekend; fix the weakest part during the week"],
    ["7", "Second full test", "Another timed full test. Compare to week 0. Focus on small, repeated mistakes"],
    ["8", "Polish and rest", "Light practice only. Check test-day rules, ID and the venue. Sleep"],
]) + '''
<p>If the first practice test is below 5.5, double the plan to 16 weeks and add a daily 20 minutes of reading and listening in English for fun.</p>

<h2>4. Tips for each part</h2>
<div class="cards">
<div class="card live"><h3>Listening</h3><p>Read the questions before the recording. Write while you listen; check spelling and plurals. Only one chance to hear it.</p></div>
<div class="card live"><h3>Reading</h3><p>Skim for the topic, then scan for the answer. Spend about 20 minutes a passage. If stuck, move on and return.</p></div>
<div class="card live"><h3>Writing</h3><p>Plan for 3 minutes. Answer the question asked. Short clear sentences beat long wrong ones. Watch the word count.</p></div>
<div class="card live"><h3>Speaking</h3><p>Give a reason and an example for every answer. Say "let me think" instead of going quiet. Natural beats memorised.</p></div>
</div>

<h2>5. IELTS or PTE?</h2>
''' + table(["", "IELTS Academic", "PTE Academic"], [
    ["Speaking", "Live conversation with an examiner", "Into a microphone; no person"],
    ["Marking", "Examiners for writing and speaking", "Software"],
    ["Results", "Days to about two weeks", "Usually 1 to 3 days"],
    ["Acceptance", "Almost everywhere, including the US and UK visas", "Widely accepted in Australia; fewer US colleges; the UK visa version may be needed"],
]) + '''
<p><b>Rule of thumb:</b> choose IELTS if you want to keep every country open, or PTE if you are heading to Australia and prefer a computer. Take a short practice test of each and keep the one you score better on. Always check the college's accepted-test list first.</p>

<h2>6. Free and official practice</h2>
<ul>
<li>The official IELTS site and the British Council and IDP IELTS pages have free sample tests and the format guide.</li>
<li>Past-paper style books from Cambridge University Press (the "Cambridge IELTS" series) are the standard timed practice.</li>
<li>For Speaking, practise with a friend or teacher; for Writing, ask a teacher to mark two essays.</li>
</ul>

<h2>7. Test-day checklist</h2>
<ol>
<li>Book early; slots fill up near application deadlines.</li>
<li>Carry the same ID you booked with.</li>
<li>Reach the centre 30 minutes early. Leave phones and watches as told.</li>
<li>Sleep well the night before. Do not cram.</li>
<li>If the result is short by half a band, check whether the college allows a retake or a one-section re-mark.</li>
</ol>
'''

head = re.sub(r"<title>.*?</title>", f"<title>{TITLE} · Clean Data Engineering</title>", HEAD_TPL, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{DESC}">', head, count=1)
head = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{SITE}{PATH}">', head, count=1)
head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{TITLE}">', head, count=1)
head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{DESC}">', head, count=1)
head = re.sub(r'<script type="application/ld\+json" data-seo="auto">.*?</script>', "", head, flags=re.S)
html = (head + "<style>" + CSS + "\n.sc .crumbs { margin:22px 0 0; }</style>\n</head><body>\n" + nav.header() + "\n"
        '<main class="wrap sc" id="skip-target">\n' + main + "\n</main>\n" + nav.footer() + "\n</body></html>\n")
out = ROOT / PATH.strip("/") / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html)
print("wrote", out.relative_to(ROOT))
