"""Team talks: twelve short talks and a book summary section, at /how-we-work/talks/.

    python3 _guides/team_talks.py      (writes the pages with menu and footer already applied)

Agreed with the owner on 8 Dec 2026: a main page first, then one page per talk (practical approach,
diagrams, traps drawn as pictures) and one page per book, linked both ways. No speaker names, ever.
Add a talk page by giving its TALKS entry a slug and a builder in PAGES; add a book to BOOKS.
Reuses the drawing helpers of learn_to_learn.py.
"""
import json
import re
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
sys.path.insert(0, str(ROOT / "_site"))
import learn_to_learn as L  # noqa: E402
import nav  # noqa: E402

C, DT, wb, SITE = L.C, L.DT, L.wb, L.SITE
BLUE, MINT, BUTTER, ROSE, LAV = L.BLUE, L.MINT, L.BUTTER, L.ROSE, L.LAV
svg, box, text, arrow, fig = L.svg, L.box, L.text, L.arrow, L.fig
BASE = "/how-we-work/talks/"
DATE = "2026-12-08"

# group, [(number, title, question, slug or None while the page is not written)]
TALKS = [
    ("Opening", [(0, "The Lion Mindset: Take the First Step", "How do we meet change by acting early?", None)]),
    ("How to Learn", [(1, "Learn to Learn: Self-Driven and Consistent", "How do I keep learning when nobody asks me to?", None)]),
    ("How to Think", [
        (2, "Think Big", "What makes us think small, and how do we stop?", None),
        (3, "Stay Curious: Expand Your Context", "How do I enlarge what I can see?", None),
        (4, "Thinking Frameworks and System Thinker", "Which tool fits, and what else does my change affect?", None),
        (5, "Test Before You Build", "How do I find out early that I am wrong?", None)]),
    ("How to Build", [
        (6, "Product Thinking: Escape the Builder Trap", "Is this problem worth solving, and for whom?", "product-thinking"),
        (7, "Ideas and Patterns: What YC Companies Teach Us", "What repeats across companies that grew and companies that closed?", None),
        (8, "Why Products and Startups Fail", "What usually goes wrong?", None),
        (9, "Selling and Money Basics", "How do we get a yes, and stay alive?", None),
        (10, "Building a Startup Culture and Focus", "What do we do differently from Monday, and what do we stop?", None)]),
    ("How to Lead", [
        (11, "Effective Leader: Debriefs and Feedback", "How do I help others grow?", None),
        (12, "Effective Communicator", "How do I explain clearly so people act?", None)]),
]


# ---- drawing parts -----------------------------------------------------------

def person(x, y, mood="smile"):
    """A stick person whose head is centred at (x, y)."""
    mouth = {"smile": f"M{x - 7},{y + 5} q7,7 14,0", "worry": f"M{x - 7},{y + 10} q7,-7 14,0", "flat": f"M{x - 6},{y + 7} l12,0"}[mood]
    return (f'<g fill="none" stroke="#111" stroke-width="1.8"><circle cx="{x}" cy="{y}" r="17" fill="#fff"/>'
            f'<path d="{mouth}"/><path d="M{x},{y + 17} v40 M{x - 22},{y + 32} h44 M{x},{y + 57} l-17,30 M{x},{y + 57} l17,30"/></g>'
            f'<circle cx="{x - 6}" cy="{y - 4}" r="2" fill="#111"/><circle cx="{x + 6}" cy="{y - 4}" r="2" fill="#111"/>')


def shape(d, fill="none", dash=False):
    return (f'<path d="{d}" fill="{fill}" stroke="#111" stroke-width="1.8"' + (' stroke-dasharray="6 4"' if dash else "") + "/>")


# ---- talk 6 drawings ---------------------------------------------------------

def d_two_paths():
    b = text(20, 36, "Builder path", 18, "start")
    for i, t in enumerate(["Cool idea", "Build for months", "Launch", "Nobody uses it"]):
        x = 20 + i * 250
        b += box(x, 50, 210, 62, ROSE if i == 3 else "#fff", [t], 16)
        if i < 3:
            b += arrow(f"M{x + 212},81 L{x + 246},81")
    b += text(20, 158, "Problem solver path", 18, "start")
    for i, t in enumerate(["A person's pain", "Talk and watch", "Smallest test", "Build what helps"]):
        x = 20 + i * 250
        b += box(x, 172, 210, 62, MINT if i == 3 else BLUE, [t], 16)
        if i < 3:
            b += arrow(f"M{x + 212},203 L{x + 246},203")
    b += arrow("M875,236 C760,292 250,292 130,238", dash=True) + text(500, 300, "learn, then go round again", 15)
    return svg(312, "Two paths. The builder path goes from a cool idea to months of building, a launch and nobody using it. "
                    "The problem solver path starts from a person's pain, talks and watches, runs the smallest test, "
                    "builds what helps and goes round again.", b)


def d_bridge():
    b = shape("M20,210 H980", "none")
    b += shape("M250,210 C300,90 640,90 690,210", "none") + shape("M250,170 H690", "none")
    for x in (310, 390, 470, 550, 630):
        b += shape(f"M{x},{130 if x in (390, 470, 550) else 150} V170")
    b += person(150, 123) + box(20, 20, 250, 54, BUTTER, ["\"Look what I built!\""], 16)
    b += text(470, 244, "a very good bridge, and no river under it", 17)
    b += person(860, 123, "worry") + box(740, 20, 240, 54, "#fff", ["\"I only needed", "a footpath.\""], 15)
    return svg(258, "A proud builder stands beside a large well-made bridge on dry flat ground with no river. "
                    "Another person says they only needed a footpath.", b)


def d_praise():
    b = person(110, 90) + person(330, 90)
    b += box(20, 8, 200, 44, BUTTER, ["\"Like my idea?\""], 16) + box(240, 8, 200, 44, "#fff", ["\"Love it!\""], 16)
    b += text(220, 212, "later: never uses it", 16)
    b += shape("M500,10 V220", dash=True)
    b += person(630, 90, "flat") + person(870, 90, "flat")
    b += box(520, 8, 220, 44, BUTTER, ["\"What did you do", "last time?\""], 14) + box(760, 8, 220, 44, MINT, ["\"Two hours in", "spreadsheets.\""], 14)
    b += text(750, 212, "now you know the pain is real", 16)
    return svg(226, "Left: asked if they like the idea, a person says love it and never uses it. Right: asked what they did "
                    "last time, a person says two hours in spreadsheets, which shows a real pain.", b)


def d_pile():
    b = person(110, 110, "worry")
    for i, (w, t) in enumerate([(300, "the one thing they need"), (280, "export"), (260, "themes"), (240, "chat"), (220, "one more setting")]):
        x, y = 330 + (300 - w) / 2, 170 - i * 36
        b += box(x, y, w, 32, MINT if i == 0 else "#fff", [t], 13)
    b += arrow("M190,150 C240,200 280,196 322,188")
    b += text(110, 230, "cannot find it", 16) + text(820, 110, "each addition hides", 16) + text(820, 134, "the useful part", 16)
    return svg(244, "A tall pile of features sits on top of the one thing the user needs, and the user cannot find it.", b)


def d_sunk():
    b = shape("M20,170 H700") + shape("M700,170 V230 H980 V170", ROSE)
    b += person(560, 83, "flat") + arrow("M600,120 H690")
    b += box(20, 20, 340, 70, BUTTER, ["\"We spent six months.", "We cannot stop now.\""], 16)
    b += text(840, 214, "more months", 16) + text(300, 204, "months already spent", 16)
    b += box(720, 30, 260, 70, MINT, ["Ask: would we", "start this today?"], 16)
    return svg(244, "A person walks towards a drop because six months are already spent. A sign asks: would we start this today?", b)


def d_job():
    b = person(110, 60) + text(110, 178, "a person", 16)
    b += arrow("M170,104 H330") + text(250, 90, "hires", 16)
    b += box(336, 70, 250, 70, BLUE, ["a product, a person,", "or doing nothing"], 16)
    b += arrow("M590,105 H750") + text(670, 90, "to get", 16)
    b += box(756, 70, 224, 70, MINT, ["a job done in", "their life"], 16)
    return svg(190, "A person hires a product, another person, or doing nothing, to get a job done in their life.", b)


def d_risks():
    cards = [("Value", "will they want it?", BUTTER), ("Usability", "can they use it?", BLUE),
             ("Feasibility", "can we build it?", LAV), ("Business", "does it pay off?", MINT)]
    b = ""
    for i, (n, q, fill) in enumerate(cards):
        b += box(20 + i * 245, 20, 220, 90, fill, [n, q], 17)
    return svg(130, "Four checks before building: value, usability, feasibility and business viability.", b)


def d_ladder():
    rungs = [("Talk about past behaviour", "an hour"), ("Watch them work", "half a day"),
             ("Do it by hand for one user", "a week"), ("Build the smallest version", "weeks")]
    b = ""
    for i, (t, cost) in enumerate(rungs):
        x, y = 20 + i * 160, 200 - i * 58
        b += box(x, y, 330, 48, [MINT, BLUE, BUTTER, ROSE][i], [t], 15) + text(x + 345, y + 30, cost, 15, "start")
    b += text(20, 40, "climb only when the step below says yes", 17, "start")
    return svg(262, "A ladder of tests from cheap to costly: talk about past behaviour, watch them work, do it by hand "
                    "for one user, then build the smallest version.", b)


# ---- books --------------------------------------------------------------------

# slug: title, author, talk number, one line, [(idea, explanation)], story title, story, [limits], [do this week], [(label, url)]
BOOKS = {
    "the-mom-test": {
        "title": "The Mom Test", "author": "Rob Fitzpatrick", "talk": 6,
        "one": "How to talk to people so that you learn the truth, even when they want to be kind to you.",
        "why": ("Almost anyone will say nice things about your idea if you ask them to. Your mother certainly will. "
                "The name of the book points at a test for your questions: they should be so grounded in facts that "
                "even someone who loves you cannot mislead you by being polite."),
        "ideas": [
            ("Talk about their life, not your idea", "Once you describe your idea, the other person starts reacting to you. Ask about their work, their day and their difficulty. The idea can wait."),
            ("Ask about the past, not the future", "\"Would you use this?\" asks for a guess, and guesses are generous. \"Tell me about the last time this happened\" asks for something that took place."),
            ("Listen more than you talk", "Every minute you spend explaining is a minute you learn nothing."),
            ("Treat compliments as a warning", "\"Great idea\" feels like progress and carries no information. The same goes for vague words such as usually, always and maybe."),
            ("Look under the feature request", "People ask for features. Ask what they would do with it, and what happens today without it."),
            ("Check that they care at all", "A problem can be real and still not matter enough. Find out whether they have tried to solve it."),
            ("End with a next step", "A good conversation ends with the other person giving something: time, an introduction, a trial or money."),
        ],
        "story_title": "The dashboard nobody needed",
        "story": ("A customer asks for analytics. Later they ask for exports, then for PDF files. A builder hears three "
                  "features and plans a flexible dashboard. Asking why shows something else: the customer wants good-looking "
                  "charts to show their own clients. A few well-made charts do the job, and the dashboard is not needed."),
        "swaps": [("Do you think this is a good idea?", "How do you handle this today?"),
                  ("Would you use it?", "When did this last happen? What did you do?"),
                  ("Would you pay for it?", "What has this problem cost you? Have you paid for anything to fix it?"),
                  ("What features do you want?", "What are you trying to get done when you ask for that?")],
        "limits": [
            "One reviewer, who still rated the book well, notes that few women appear in its examples and that the title leans on a stereotype about mothers.",
            "It warns against pitching and also asks for commitment, which is hard without describing the idea.",
            "It assumes the people you want to learn from are easy to meet.",
            "It suggests getting an interview under a pretext. We do not recommend that: say honestly why you are asking.",
        ],
        "week": ["Pick one person who has the problem.", "Write three questions about the last time it happened.",
                 "Hold a 20-minute conversation without describing your solution.", "Write down facts, workarounds and any commitment. Leave out compliments."],
        "links": [("A reader's detailed report, with criticisms", "https://mtlynch.io/book-reports/the-mom-test/"),
                  ("The book's own site", "https://www.momtestbook.com/"),
                  ("Y Combinator video: How To Talk To Users", "https://www.youtube.com/watch?v=z1iF1c8w5Lg")],
    },
    "competing-against-luck": {
        "title": "Competing Against Luck", "author": "Clayton Christensen, Taddy Hall, Karen Dillon and David Duncan", "talk": 6,
        "one": "Customers \"hire\" a product to do a job in their lives. Understand the job and you stop guessing.",
        "why": ("Teams often know a great deal about who buys, such as their age, size or industry, and little about why. "
                "The book argues that facts about the buyer show patterns and not causes. The cause is the progress a "
                "person is trying to make in a particular situation, which the book calls a job."),
        "ideas": [
            ("People hire products to do jobs", "A purchase is an attempt to make some progress. If the product does the job badly, it gets fired and something else is hired."),
            ("A pattern is not a cause", "Data can show that two things move together. It does not tell you why someone chose."),
            ("Your rival may not look like you", "The alternative may be a different kind of product, asking a colleague, a spreadsheet or doing nothing."),
            ("People using nothing are an opportunity", "Some have the job and find every current option too costly or too awkward."),
            ("Workarounds point to unmet jobs", "When people bend a tool to a use it was not made for, or build their own fix, they are showing you the job."),
            ("The whole experience counts", "Finding it, buying it, starting to use it and giving up the old way are all part of the job."),
            ("Measure what the customer cares about", "Internal measures such as features shipped can improve while the job is still not done."),
        ],
        "story_title": "The homes that did not sell",
        "story": ("A builder of homes for people moving to a smaller place was struggling to sell. It turned out that buyers "
                  "were anxious about parting with a lifetime of belongings. The builder added help with moving and storage, "
                  "and sales rose during a downturn. The thing holding buyers back was not a feature of the home."),
        "swaps": [("Who is our customer?", "What is this person trying to get done, and in what situation?"),
                  ("What features are competitors adding?", "What would the person use instead of us, including nothing?"),
                  ("How can we make the product better?", "What makes it hard to start using it, or to give up the old way?"),
                  ("How many features did we ship?", "Did the person get the job done?")],
        "limits": [
            "The examples are success stories chosen to fit the idea.",
            "Our research found no controlled evidence for the jobs idea, although it did not search hard for it.",
            "Some argue the idea is less new than it sounds.",
        ],
        "week": ["Choose one thing your team makes.", "Write the job in one line: \"When ... I want to ... so that ...\".",
                 "List what people use instead, including doing nothing.", "Ask one user whether your line is right."],
        "links": [("Knowledge at Wharton on jobs to be done", "https://knowledge.wharton.upenn.edu/article/marketers-often-miss-mark-product-innovations/"),
                  ("Harvard Business School: the milkshake story", "https://www.library.hbs.edu/working-knowledge/clay-christensens-milkshake-marketing"),
                  ("Harvard Business Review: Know your customers' jobs to be done (may be paywalled)", "https://hbr.org/2016/09/know-your-customers-jobs-to-be-done")],
    },
}


# ---- pages --------------------------------------------------------------------

def ul(items):
    return "<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def links(pairs):
    return "<ul>" + "".join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in pairs) + "</ul>"


def book_url(slug):
    return f"{BASE}books/{slug}/"


def wrap(path, title, desc, trail, body):
    """The full page: structured data, then the site's own header and footer."""
    url = SITE + path
    crumbs = [("How we work", "/how-we-work/")] + trail
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    head = DT.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    crumb = " › ".join(['<a href="/">Home</a>'] + [f'<a href="{u}">{E(n)}</a>' for n, u in crumbs[:-1]] + [E(crumbs[-1][0])])
    html = wb.page(title, desc, url, f'<p class="crumbs">{crumb}</p>{body}', head)
    h, f = nav.header(), nav.footer()
    html = nav.HEAD_RE.sub(lambda m: h, html, count=1)
    return nav.FOOT_RE.sub(lambda m: f, html, count=1)


def hub():
    secs = ""
    for group, talks in TALKS:
        rows = ""
        for n, title, question, slug in talks:
            name = f'<a href="{BASE}{slug}/"><b>{E(title)}</b></a>' if slug else f"<b>{E(title)}</b>"
            rows += f"<tr><td>{n or 'Start'}</td><td>{name}</td><td>{E(question)}</td><td>{'Ready' if slug else 'Coming'}</td></tr>"
        secs += (f"<section><h2>{E(group)}</h2><div class=\"tw\"><table class=\"t\"><tr><th>Talk</th><th>Topic</th>"
                 f"<th>The question it answers</th><th>Page</th></tr>{rows}</table></div></section>")
    shelf = links([(f"{b['title']}, {b['author']}", book_url(s)) for s, b in BOOKS.items()])
    boxes = box(20, 30, 220, 80, BUTTER, ["How to Learn"], 18) + box(266, 30, 220, 80, BLUE, ["How to Think"], 18)
    boxes += box(512, 30, 220, 80, MINT, ["How to Build"], 18) + box(758, 30, 220, 80, ROSE, ["How to Lead"], 18)
    boxes += arrow("M242,70 H262") + arrow("M488,70 H508") + arrow("M734,70 H754")
    pic = svg(130, "Four groups in order: how to learn, how to think, how to build, how to lead.", boxes)
    body = f"""<p class="eyebrow" style="margin-top:22px">How we work · short talks for teams</p>
<h1>Stay curious. Think big. Be consistent.</h1>
<p class="lede">Short talks that a team gives to itself. One person researches one topic, presents it in 10 to 15 minutes and ends with one thing everyone tries that week.</p>
<div class="tf">{fig(pic, "An opening talk, then four groups.")}
{secs}
<section><h2>How each talk works</h2>
{C.table(["Part", "What happens"], [("Open", "A story or a question"), ("Messages", "Two or three, each with a real example"),
         ("The trap", "How we fall into it, and one way out"), ("My try", "What the speaker did themselves"),
         ("One action", "Something small for everyone this week"), ("Next week", "Two minutes: did we do it?")])}</section>
<section><h2>Book summaries</h2><p>Written in our own words from published summaries and reviews.</p>{shelf}</section>
</div>"""
    return wrap(BASE, "Team talks: learn, think, build, lead",
                "Short team talks on learning, thinking, building products and leading, with practical steps, pictures, traps and book summaries.",
                [("Team talks", BASE)], body)


def talk_product_thinking():
    traps = [("The bridge with no river", d_bridge, "Building well is not the same as building something needed.", "Name the person and the problem before the design."),
             ("\"Everyone loved it\"", d_praise, "Praise is cheap. Past behaviour is evidence.", "Ask about the last time it happened."),
             ("One more feature", d_pile, "More can make the product worse.", "Remove one thing before adding one."),
             ("We have come too far", d_sunk, "Money and months already spent do not make the next month worth it.", "Agree in advance what would make you stop.")]
    trap_html = "".join(f"<h3>{E(n)}</h3>{fig(d(), cap)}<p><b>Way out:</b> {E(out)}</p>" for n, d, cap, out in traps)
    shelf = links([(f"{b['title']}, {b['author']} (summary)", book_url(s)) for s, b in BOOKS.items() if b["talk"] == 6])
    body = f"""<p class="eyebrow" style="margin-top:22px">Team talk 6 · How to Build</p>
<h1>Product thinking: escape the builder trap</h1>
<p class="lede">We love to build, so we build before we check that the problem is worth solving. Product thinking puts the person and their pain first. Building skill stays a strength; the trap is using it too early.</p>
<div class="tf">
<section><h2>Two ways to start</h2>{fig(d_two_paths(), "Same team, same skill, different first step.")}</section>
<section><h2>Message 1: find the pain</h2>
<p>Look for <b>workarounds</b> (spreadsheets, copying by hand), <b>repeated complaints</b>, <b>waiting and rework</b>, and <b>money or time already spent</b> on a fix.</p>
<p>Judge each pain: how often, how much it hurts, how many people, and what they have tried.</p></section>
<section><h2>Message 2: know the job</h2>{fig(d_job(), "The idea behind \"jobs to be done\".")}
<p>Ask what the person is trying to get done, in what situation, and what they use today.</p></section>
<section><h2>Message 3: check four risks before building</h2>{fig(d_risks(), "The four risks described by Marty Cagan.")}
<p>Source: <a href="https://www.svpg.com/four-big-risks/">The Four Big Risks</a>.</p></section>
<section><h2>The practical approach</h2>
<h3>Five questions before any build</h3>
<ol><li>Who has this problem?</li><li>How do they handle it today?</li><li>What does it cost them?</li><li>Would they use or pay for a fix?</li><li>What is the smallest way to find out without building?</li></ol>
{fig(d_ladder(), "Start on the lowest step.")}
<h3>An example (made up)</h3>
{C.table(["Step", "What the team finds"], [("The request", "\"We need a stock dashboard.\""),
         ("The pain", "Each morning a planner phones three depots to learn what is in stock."),
         ("The job", "Decide which depot to send goods to, before the trucks leave."),
         ("Smallest test", "Send the planner a daily list by hand for one week."),
         ("What we learn", "Whether the list changes any decision, before anything is built.")])}</section>
<section><h2>Traps, in pictures</h2>{trap_html}</section>
<section><h2>One action this week</h2><p>Take something you are building now and answer the five questions. Every blank answer is a conversation you need to have.</p></section>
<section><h2>Run the talk in 15 minutes</h2>
{C.table(["Minutes", "What to do"], [("2", "Open with the bridge picture and ask who has built one"), ("3", "Two ways to start"),
         ("5", "Pain, job and four risks, on one example from your own work"), ("3", "The other traps, and one you fell into"), ("2", "The five questions and the action")])}</section>
<section><h2>Research it</h2><h3>Book summaries</h3>{shelf}
<h3>Free reading and video</h3>{links([("Paul Graham: How to Get Startup Ideas", "https://paulgraham.com/startupideas.html"),
                                     ("Marty Cagan: The Four Big Risks", "https://www.svpg.com/four-big-risks/"),
                                     ("Y Combinator: How To Talk To Users", "https://www.youtube.com/watch?v=z1iF1c8w5Lg")])}</section>
<section><p><a href="{BASE}">All team talks</a></p></section>
</div>"""
    return wrap(f"{BASE}product-thinking/", "Product thinking: escape the builder trap",
                "Find the pain, know the customer's job and check four risks before building, with traps drawn as pictures and a practical approach.",
                [("Team talks", BASE), ("Product thinking", f"{BASE}product-thinking/")], body)


PAGES = {"product-thinking": talk_product_thinking}


def book(slug):
    b = BOOKS[slug]
    talk_slug = next(s for _, ts in TALKS for n, _t, _q, s in ts if n == b["talk"])
    ideas = "".join(f"<h3>{i}. {E(name)}</h3><p>{E(more)}</p>" for i, (name, more) in enumerate(b["ideas"], 1))
    inner = f"""<section><h2>Why it matters</h2><p>{E(b['why'])}</p></section>
<section><h2>The ideas</h2>{ideas}</section>
<section><h2>A story to retell</h2><h3>{E(b['story_title'])}</h3><p>{E(b['story'])}</p></section>
<section><h2>Change the question</h2>{C.table(["Instead of asking", "Ask"], b["swaps"])}<p class="note">These pairs are our own wording of the ideas.</p></section>
<section><h2>Where to be careful</h2>{ul(b['limits'])}</section>
<section><h2>Try it this week</h2>{ul(b['week'])}</section>
<section><h2>Go further</h2>{links(b['links'])}</section>"""
    minutes = max(1, round(len(re.sub(r"<[^>]+>", " ", inner).split()) / 200))
    path = book_url(slug)
    body = f"""<p class="eyebrow" style="margin-top:22px">Book summary · {minutes} minute read</p>
<h1>{E(b['title'])}</h1>
<p>{E(b['author'])}</p>
<p class="lede">{E(b['one'])}</p>
<p class="note">Written in our own words from published summaries and reviews, not from a reading of the full book. Check any story or detail in the book before you quote it.</p>
<div class="tf">{inner}
<section><p><a href="{BASE}{talk_slug}/">Back to the talk</a> · <a href="{BASE}">All team talks</a></p></section></div>"""
    return wrap(path, f"{b['title']}: book summary", f"A short summary of {b['title']}: the main ideas, one story, limits and what to try this week.",
                [("Team talks", BASE), (b["title"], path)], body)


def all_pages():
    """URL path -> HTML, for every page this module owns."""
    out = {BASE: hub()}
    out.update({f"{BASE}{slug}/": build() for slug, build in PAGES.items()})
    out.update({book_url(slug): book(slug) for slug in BOOKS})
    return out


def main():
    for path, html in all_pages().items():
        out = ROOT / path.strip("/")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(html)
        print("team talks ->", path)


if __name__ == "__main__":
    main()
