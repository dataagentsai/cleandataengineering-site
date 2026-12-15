"""Build a startup culture in a team: one page at /how-we-work/startup-culture/.

    python3 _guides/startup_culture.py

Teach first: what a "mini Y Combinator" is (a short batch with a deadline, weekly check-ins, talk to users, a demo
at the end), the weekly loop drawn as one picture, "this, not this" maps, how to run a batch inside a company,
a weekly rhythm, guardrails against hustle theatre, mistakes, a verdict table for which practices to adopt, a
30-day start, and a FAQ. Reuses de_time.py for CSS, fig() and the drawing palette.

Facts about Y Combinator are limited to what it says publicly: batches that end in a Demo Day, "make something
people want", talk to users, launch early, and Paul Graham's essays "Do Things That Don't Scale" (2013) and
"Startup = Growth" (a good rate during YC is 5 to 7 percent a week, 10 percent is exceptional). Not affiliated
with Y Combinator. No other figures are quoted.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import components as C  # noqa: E402
import de_time as DT  # noqa: E402

wb = C.wb
SITE = wb.SITE
URL_PATH = "/how-we-work/startup-culture/"
DATE = "2026-12-15"
TITLE = "Build a startup culture in your team: a mini Y Combinator"
DESC = ("How to build a startup culture and entrepreneurial thinking inside a team: a short batch with a deadline, weekly check-ins, "
        "talking to users every week, shipping small and a demo day, with guardrails so it does not become hustle theatre.")

BLUE, MINT, BUTTER, ROSE, LAV = DT.BLUE, DT.MINT, DT.BUTTER, DT.ROSE, DT.LAV
ARROW = DT.ARROW
fig = DT.fig


def box(x, y, w, h, fill, lines, size=18):
    d = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#111" stroke-width="1.5"/>'
    n = len(lines)
    for i, t in enumerate(lines):
        yy = y + h / 2 + (i - (n - 1) / 2) * (size + 4) + size * 0.35
        d += f'<text x="{x + w / 2}" y="{yy:.0f}" text-anchor="middle" font-size="{size}">{E(t)}</text>'
    return d


def drawing_loop():
    """The weekly loop: talk, choose, build, ship, measure, back to talk."""
    steps = [("1", "Talk to", "users", BUTTER), ("2", "Choose the", "one thing", BLUE), ("3", "Build a", "small piece", MINT),
             ("4", "Ship it", "this week", ROSE), ("5", "Measure and", "learn", LAV)]
    d = ('<svg viewBox="0 0 1000 280" role="img" aria-label="The weekly loop in five boxes: one, talk to users; two, choose the one thing; '
         'three, build a small piece; four, ship it this week; five, measure and learn. An arrow runs from box five back to box one.">' + ARROW)
    for i, (n, a, b, fill) in enumerate(steps):
        x = 12 + i * 196
        d += box(x, 40, 164, 110, fill, [a, b], 23)
        d += f'<circle cx="{x + 22}" cy="40" r="17" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="{x + 22}" y="46" text-anchor="middle" font-size="18">{n}</text>'
        if i < 4:
            d += f'<line x1="{x + 166}" y1="95" x2="{x + 194}" y2="95" stroke="#111" stroke-width="2" marker-end="url(#dta)"/>'
    d += '<path d="M894,152 C894,236 94,236 94,156" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#dta)"/>'
    d += '<text x="494" y="268" text-anchor="middle" font-size="22">repeat every week</text>'
    return d + "</svg>"


THIS_NOT_THIS = [
    ("What we work on", "A problem a named person has", "A list of features from a plan"),
    ("Who we listen to", "Users, every week", "The steering group, every quarter"),
    ("How often we ship", "Something small each week", "One big release at the end"),
    ("What a result is", "A number that moved", "A status that is green"),
    ("What we do with a failure", "Write it down and learn", "Explain it away"),
]


def drawing_this_not_this():
    d = ('<svg viewBox="0 0 1000 410" role="img" aria-label="Five rows comparing a startup-style team with a plain project team. '
         'Work on a problem a named person has, not a feature list. Listen to users weekly, not a steering group quarterly. '
         'Ship small each week, not one big release. Count a number that moved, not a green status. Write failures down and learn, not explain them away.">')
    d += '<text x="415" y="32" text-anchor="middle" font-size="26">Startup-style team</text><text x="805" y="32" text-anchor="middle" font-size="26">Plain project team</text>'
    for i, (k, a, b) in enumerate(THIS_NOT_THIS):
        y = 50 + i * 72
        d += f'<text x="8" y="{y + 38}" font-size="22">{E(k)}</text>'
        d += box(250, y, 330, 58, MINT, [a], 21) + box(640, y, 340, 58, ROSE, [b], 21)
        d += f'<text x="610" y="{y + 39}" text-anchor="middle" font-size="22">not</text>'
    return d + "</svg>"


def drawing_batch():
    """A ten-week batch: pitch, weekly check-ins, a mid-way review, demo day."""
    d = ('<svg viewBox="0 0 1000 290" role="img" aria-label="A ten-week batch on a line. Week zero: one-page pitch. Weeks one to ten: a weekly check-in. '
         'Week five: a mid-way review where some projects are stopped or changed. Week ten: demo day, then a decision to continue, change or stop.">')
    x0, step = 60, 86
    d += f'<line x1="{x0}" y1="120" x2="{x0 + 10 * step}" y2="120" stroke="#111" stroke-width="2"/>'
    for w in range(0, 11):
        x = x0 + w * step
        fill = BUTTER if w == 0 else ROSE if w == 10 else LAV if w == 5 else MINT
        d += f'<circle cx="{x}" cy="120" r="15" fill="{fill}" stroke="#111" stroke-width="1.5"/><text x="{x}" y="126" text-anchor="middle" font-size="18">{w}</text>'
    d += f'<text x="{x0}" y="66" text-anchor="middle" font-size="25">One-page</text><text x="{x0}" y="92" text-anchor="middle" font-size="25">pitch</text>'
    d += f'<text x="{x0 + 5 * step}" y="66" text-anchor="middle" font-size="25">Mid-way</text><text x="{x0 + 5 * step}" y="92" text-anchor="middle" font-size="25">review</text>'
    d += f'<text x="{x0 + 10 * step}" y="66" text-anchor="middle" font-size="25">Demo day</text><text x="{x0 + 10 * step}" y="92" text-anchor="middle" font-size="25">and decision</text>'
    d += '<text x="500" y="190" text-anchor="middle" font-size="27">Every week in between: a short check-in with three questions</text>'
    d += '<text x="500" y="222" text-anchor="middle" font-size="24">What did you ship? What did users tell you? What is your number?</text>'
    d += '<text x="500" y="266" text-anchor="middle" font-size="19">Week numbers are a suggestion. A batch of 8 to 12 weeks works.</text>'
    return d + "</svg>"


def drawing_week():
    days = [("Mon", "Pick the", "one thing", BUTTER), ("Tue", "Talk to", "users", BLUE), ("Wed", "Build", "", MINT),
            ("Thu", "Office", "hours", LAV), ("Fri", "Demo and", "write-up", ROSE)]
    d = ('<svg viewBox="0 0 1000 190" role="img" aria-label="A week in five days. Monday: pick the one thing. Tuesday: talk to users. '
         'Wednesday: build. Thursday: office hours. Friday: demo and write-up.">')
    for i, (day, a, b, fill) in enumerate(days):
        x = 12 + i * 196
        d += f'<rect x="{x}" y="14" width="164" height="156" rx="14" fill="#fff" stroke="#111" stroke-width="1.5"/>'
        d += f'<rect x="{x}" y="14" width="164" height="42" rx="14" fill="{fill}" stroke="#111" stroke-width="1.5"/>'
        d += f'<text x="{x + 82}" y="43" text-anchor="middle" font-size="26">{day}</text>'
        d += f'<text x="{x + 82}" y="104" text-anchor="middle" font-size="27">{E(a)}</text>'
        if b:
            d += f'<text x="{x + 82}" y="134" text-anchor="middle" font-size="27">{E(b)}</text>'
    return d + "</svg>"


# habit, what it looks like in a team, how to start on Monday
HABITS = [
    ("Make something people want", "Every project names the person who has the problem and what they do about it today.", "Put a name and a one-line problem at the top of each project page."),
    ("Talk to users every week", "Team members speak to users or sit in on support. Notes are shared, not kept private.", "Book five user conversations a week for the team. Rotate who goes."),
    ("Small team, one owner", "A project has one person who answers for the outcome, and a team of two to four.", "Name one owner per project. Remove approval steps that do not add information."),
    ("Ship every week", "Something real reaches a real user every week, even if it is tiny.", "Agree a Friday cut-off. Anything not shipped is cut smaller, not moved to next week."),
    ("One number", "Each project watches one number that shows people use it, such as weekly active users or tasks completed.", "Pick the number in week one. Show its graph at every check-in."),
    ("Do things that don't scale", "Do the job by hand for the first customers, so you learn what to automate.", "Before building a pipeline, run the process once manually for three users."),
    ("Fail fast, write it down", "A stopped project is a result. The team keeps a short log of what it learned.", "Hold a five-minute 'what did we learn' at each stop. Keep the log in the project folder."),
    ("Help each other", "Peers and seniors give short, direct advice on request. Nobody presents to impress.", "Hold weekly office hours: ten minutes, one question, one next step."),
]

# practice, verdict, why
VERDICT = [
    ("Fixed-length batch with a deadline", "Adopt", "A deadline forces small steps and an honest decision at the end."),
    ("Weekly three-question check-in", "Adopt", "It takes fifteen minutes and shows drift in a week, not a quarter."),
    ("Weekly user conversations", "Adopt", "The cheapest way to find out you are wrong."),
    ("Demo day with leadership watching", "Adopt", "Gives the team a real audience and the sponsor a real decision."),
    ("Office hours with seniors", "Adopt", "Spreads experience without adding approval steps."),
    ("A written growth target per project", "Adopt later", "Only once a project has users. Before that, track learning, not growth."),
    ("Internal pitch competitions with prizes", "Skip", "Rewards a good pitch, not a good result. Reward shipped work and learning."),
    ("Always-on hustle and long hours", "Skip", "Burns the team out and hides weak decisions behind effort."),
]

MISTAKES = [
    ("Copying the surface", "Demo day and stickers, but no user conversations and no stop decision.", "Start with the weekly loop. Add ceremony only after the habits work."),
    ("Calling it 'agile' and changing nothing", "The same quarterly plan, with stand-ups.", "Shorten the horizon to one batch, and make stopping a normal outcome."),
    ("No safe way to fail", "People hide bad news because stopping a project looks like a personal failure.", "Leaders thank a team for a clear stop, and say so in public."),
    ("Measuring effort", "Hours, commits or slide counts are reported.", "Report the one number and what users said."),
    ("Ignoring the customer's rules", "Moving fast on a client's data or a regulated system.", "Keep security, privacy and change control. Make the safe path the fast path."),
    ("A founder with no authority", "The owner must ask three people to ship a one-line change.", "Give the owner the decision rights the project needs, and write them down."),
]

START30 = [
    "Week 1: pick two or three projects as the first batch. Name an owner and a user for each. Write the one-page pitch: who has the problem, what they do today, the smallest test, and what would make you stop.",
    "Week 2: hold the first check-in with the three questions. Book the first user conversations. Start the learning log.",
    "Week 3: hold the first office hours. Ship the first small piece to a real user, even if it is rough.",
    "Week 4: review the numbers. Stop, change or continue each project, in public, and write down why.",
]

QA = [
    ("Is this just a rebrand of agile?",
     "It overlaps with agile, but it adds three things agile teams often skip: a fixed deadline for the whole bet, talking to users every week, and a normal, respected way to stop a project."),
    ("Can this work in a regulated or client-facing team?",
     "Yes, if you keep the controls and speed up inside them. Run the batch on internal tools or a small pilot with consenting users, keep security and privacy review in the loop, and make the compliant path the easy one."),
    ("What did Y Combinator actually do that we can copy?",
     "Publicly, it runs short batches that end in a Demo Day, tells founders to make something people want, to talk to users and to launch early, and Paul Graham wrote that a good growth rate during YC is 5 to 7 percent a week. The mechanics you can copy are the deadline, the weekly rhythm and the honest review. The funding and the hypergrowth target do not transfer to a team inside a company."),
    ("How many projects should one batch hold?",
     "Few. Two to four, each with a small team and one owner. If every project is a priority, the check-ins turn into status meetings."),
    ("How do we know it is working?",
     "Look at behaviour, not mood: more user conversations per week, smaller releases, projects stopped on evidence, and numbers that moved. If none of these change after one batch, the habits did not take."),
    ("What does a leader do?",
     "Sets the batch's deadline and budget, attends demo day, thanks teams for clear stops, and removes blockers. A leader who overrules the owner in week three has ended the experiment."),
]


def page():
    url = f"{SITE}{URL_PATH}"
    habits = C.table(["Habit", "What it looks like in a team", "How to start on Monday"], HABITS)
    verdict = ('<div class="tw"><table class="t"><tr><th>Practice</th><th>Verdict</th><th>Why</th></tr>'
               + "".join(f"<tr><td><b>{E(a)}</b></td><td><b>{E(v)}</b></td><td>{E(w)}</td></tr>" for a, v, w in VERDICT) + "</table></div>")
    mistakes = C.table(["Mistake", "What it looks like", "What to do instead"], MISTAKES)
    start = "".join(f"<li>{E(x)}</li>" for x in START30)
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/how-we-work/">How we work</a> › Startup culture</p>
<p class="eyebrow" style="margin-top:22px">How we work · free guide · one page</p>
<h1>{E(TITLE)}</h1>
<p class="lede">A startup is a small group that has to find out quickly whether anyone wants what it is making. Most teams inside companies are set up the other way: a plan, a long build, a review at the end. You can borrow the startup way of working without becoming a startup. This page shows how, using the public ideas of Y Combinator as the model.</p>
<div class="tf">
<div class="box"><b>The idea in one line:</b> give a small team a short deadline and one owner, make them talk to users every week, have them ship something small every week, and decide at the end whether to continue, change or stop. Everything below is that line, spelled out.</div>

<section id="loop"><p class="eyebrow">The core</p><h2>The weekly loop</h2>
<p>Y Combinator's own advice to founders is short: make something people want, talk to users, launch early. A team can run that as a loop that repeats every week. Each turn is small. The speed comes from the number of turns.</p>
{fig(drawing_loop(), "Five steps a week: talk, choose, build, ship, measure. Then back to talking.")}
<p>The second step matters most. Choosing the one thing means saying no to everything else this week. A team that can say no is a team that can ship.</p></section>

<section id="shift"><p class="eyebrow">The shift</p><h2>A startup-style team, and a plain project team</h2>
<p>Neither is wrong. Plain project teams are right for work that is well understood. A startup-style team is right when you do not yet know whether people want the result. These five rows show what changes.</p>
{fig(drawing_this_not_this(), "Five differences between a startup-style team and a plain project team.")}</section>

<section id="habits"><p class="eyebrow">Eight habits</p><h2>What the team does differently</h2>
<p>Each habit is small. None needs permission from a committee. Start with the first three and add the rest as they settle.</p>
{habits}
<p>The phrase "do things that don't scale" comes from a 2013 essay by Paul Graham. Early on, do by hand what you plan to automate later. You learn what users really need, and you avoid automating the wrong thing.</p></section>

<section id="batch"><p class="eyebrow">The mini batch</p><h2>Run a batch inside your company</h2>
<p>Y Combinator works in batches: a group of startups starts together, works for a fixed number of weeks and ends with a Demo Day. You can copy that shape. Pick two to four projects, give each a small team and one owner, and run them side by side for about ten weeks.</p>
{fig(drawing_batch(), "A ten-week batch: pitch, weekly check-ins, a mid-way review, demo day and a decision.")}
<h3>The one-page pitch</h3>
<p>Each project starts with a page that answers four questions: who has the problem, what do they do about it today, what is the smallest test that would show they want a fix, and what result would make us stop.</p>
<h3>The weekly check-in</h3>
<p>Fifteen minutes per project, three questions: what did you ship, what did users tell you, and what is your number. Paul Graham wrote that during Y Combinator a good growth rate is 5 to 7 percent a week, and 10 percent is exceptional. You do not need that target. You need one number that shows whether people use the thing, shown every week.</p>
<h3>Demo day and the decision</h3>
<p>At the end each team shows what it built and what users said, to the people who control the budget. The audience then makes one of three decisions in the room: continue, change direction, or stop. Writing the reason down is part of the decision.</p></section>

<section id="week"><p class="eyebrow">The rhythm</p><h2>A week in five days</h2>
{fig(drawing_week(), "Monday pick, Tuesday users, Wednesday build, Thursday office hours, Friday demo and write-up.")}
<p><b>Office hours</b> are ten-minute slots with a senior person or a peer. The team brings one question and leaves with one next step. They replace long review meetings. <b>The Friday write-up</b> is five lines: what shipped, what users said, the number, what we will do next, and what we learned.</p></section>

<section id="think"><p class="eyebrow">Entrepreneur thinking</p><h2>Five questions to ask of any idea</h2>
<ol>
<li><b>Who has this problem?</b> A named person or role, not "customers".</li>
<li><b>What do they do about it today?</b> If the answer is nothing, the problem may not hurt enough.</li>
<li><b>Why now?</b> What has changed that makes a fix possible or urgent?</li>
<li><b>What is the smallest test?</b> Something a user can try this week, even by hand.</li>
<li><b>What would make us stop?</b> Decide it before you start, so that stopping is a plan and not a defeat.</li>
</ol>
<p>The same questions fit an internal tool, a client project and a product idea. They connect to <a href="/how-we-work/data-essentials/fail-fast/">fail fast</a> and to <a href="/how-we-work/critical-thinking/">critical thinking</a>: both are ways of finding out cheaply that you are wrong.</p></section>

<section id="adopt"><p class="eyebrow">What to adopt</p><h2>Which practices to take, and which to leave</h2>
{verdict}</section>

<section id="mistakes"><p class="eyebrow">Traps</p><h2>Six ways it goes wrong</h2>
<p>The most common failure is copying the look of a startup and none of the habits. These are the others.</p>
{mistakes}
<div class="box"><b>Guardrails:</b> speed is not a reason to skip security, privacy or a client's rules. Protect time off: a startup culture that depends on long hours measures effort, not results. Make it safe to stop a project, or people will hide bad news until it is expensive.</div></section>

<section id="start"><p class="eyebrow">Your turn</p><h2>Start in 30 days</h2>
<ol>{start}</ol></section>

<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(QA)}</section>
<section id="next"><p class="eyebrow">Related</p><h2>Where it connects</h2>
<p><a href="/how-we-work/">How we work</a> · <a href="/how-we-work/data-essentials/fail-fast/">Fail fast</a> · <a href="/how-we-work/critical-thinking/">Critical thinking</a> · <a href="/how-we-work/thinking-frameworks/">Thinking frameworks</a> · <a href="/forward-deployed/training/">FDE training in 12 weeks</a></p>
<p class="small" style="font-size:13px;color:var(--faint)">Sources: Y Combinator's public guidance (make something people want, talk to users, launch early); Paul Graham, "Do Things That Don't Scale" (2013) and "Startup = Growth". Independent guide. Not affiliated with or endorsed by Y Combinator.</p></section>
</div>"""
    crumbs = [("How we work", f"{SITE}/how-we-work/"), ("Startup culture", url)]
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]
    head = DT.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(TITLE, DESC, url, body, head)


def main():
    out = ROOT / "how-we-work" / "startup-culture"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("startup culture ->", out / "index.html")


if __name__ == "__main__":
    main()
