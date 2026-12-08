"""Talk 10: startup culture and focus. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_habits():
    b = text(20, 28, "A startup culture is a set of habits, at any company size", 17, "start")
    cards = [("Own it", "one name, from", "problem to result", BLUE), ("Try small", "cheap and", "easy to undo", BUTTER),
             ("Show weekly", "working things,", "also unfinished", MINT), ("Notice", "thank people", "where others see", LAV)]
    for i, (a, c, d, fill) in enumerate(cards):
        b += box(20 + i * 245, 44, 220, 100, fill, [a, c, d], 17)
    return svg(160, "Four habits: own it, try small, show work weekly, and notice good work where others can see.", b)


def d_loop():
    names = [("Small bet", BUTTER), ("Cheap test", BLUE), ("Weekly demo", MINT), ("Keep, change or stop", LAV)]
    b = ""
    for i, (n, fill) in enumerate(names):
        x = 20 + i * 250
        b += box(x, 20, 210, 62, fill, [n], 17)
        if i < 3:
            b += arrow(f"M{x + 212},51 L{x + 246},51")
    b += arrow("M875,84 C760,150 250,150 130,86", dash=True) + text(500, 160, "next week", 16)
    return svg(176, "A weekly loop: a small bet, a cheap test, a demo, then keep, change or stop, and go round again.", b)


def d_order():
    steps = ["1 Question", "2 Delete", "3 Simplify", "4 Speed up", "5 Automate"]
    b = ""
    for i, t in enumerate(steps):
        x, y = 20 + i * 196, 20 + i * 24
        b += box(x, y, 176, 50, [ROSE, BUTTER, MINT, BLUE, LAV][i], [t], 17)
    b += text(20, 168, "in this order: do not automate what should not exist", 17, "start")
    return svg(184, "Five steps in order: question the requirement, delete, simplify, speed up, automate.", b)


def d_poster():
    b = box(360, 14, 280, 90, BUTTER, ["WE TAKE", "OWNERSHIP"], 20)
    b += person(150, 100, "worry") + box(20, 20, 270, 50, "#fff", ["\"Can I fix this bug?\""], 16)
    b += person(840, 100, "flat") + box(700, 20, 280, 50, "#fff", ["\"Raise a form. Wait.\""], 16)
    b += shape("M20,190 H980")
    return svg(204, "Under a poster saying we take ownership, one person asks to fix a bug and is told to raise a form and wait.", b)


def d_shiny():
    b = person(110, 110) + box(20, 10, 220, 48, BUTTER, ["\"All green!\""], 16)
    b += box(250, 70, 260, 130, MINT, ["lovely demo", "slides"], 18)
    b += shape("M540,20 V210", dash=True) + text(560, 40, "behind the screen", 16, "start")
    b += person(630, 100, "worry") + box(720, 80, 240, 110, ROSE, ["nightly job", "failed on Monday"], 17)
    return svg(220, "A smiling presenter shows lovely slides saying all green, while behind the screen a job has been failing since Monday.", b)


def d_juggle():
    b = person(500, 130, "worry")
    for x, y, t in [(250, 90, "new app"), (330, 20, "migration"), (500, 8, "that report"), (670, 20, "demo"), (750, 90, "urgent!")]:
        b += box(x - 65, y, 130, 36, "#fff", [t], 15)
    b += shape("M478,162 L446,128") + shape("M522,162 L554,128") + shape("M330,130 C380,50 620,50 670,130", dash=True)
    b += person(110, 130) + box(10, 60, 150, 40, BUTTER, ["\"One more?\""], 16)
    b += box(790, 160, 195, 60, ROSE, ["finished this", "week: nothing"], 16)
    return svg(232, "A worried person juggles five tasks while someone offers one more. Nothing is finished this week.", b)


def d_rail():
    b = shape("M20,170 H640") + shape("M640,170 V230 H980 V170", ROSE)
    b += shape("M570,118 H638 M576,118 V170 M632,118 V170", dash=True)
    b += person(420, 83) + shape("M442,115 H540 M458,115 V150 M524,115 V150")
    b += box(150, 10, 380, 50, BUTTER, ["\"This rail was not used all year!\""], 16)
    b += person(110, 83, "worry") + text(430, 205, "carrying the guard rail away", 16) + text(810, 214, "the drop", 16)
    b += box(680, 40, 300, 70, MINT, ["Ask: what does this", "protect us from?"], 16)
    return svg(244, "A cheerful person carries away the guard rail from the edge of a drop because it was not used all year, "
                    "while a colleague looks worried. A sign asks what the rail protects against.", b)


TALK = {
    "n": 10, "slug": "culture-and-focus", "title": "Building a startup culture, and focus",
    "description": "Habits that help a team act like a good startup: ownership, safe experiments, weekly demos, recognition, and saying no.",
    "lede": "A startup culture is not late nights or a games table. It is a few repeated habits: people own results, test ideas cheaply, show work early and stop doing what does not matter. A team inside a large company can practise all of them.",
    "sections": [
        {"h": "Habits, not slogans", "draw": d_habits, "cap": "Our own list. Choose one to start."},
        {"h": "Message 1: give real ownership", "paras": [
            "Ownership means one named person answers for a result and has the room to act on it. Giving the name without the room is only blame.",
            "For each piece of work, say who decides, what they may decide alone, what they must check, and how they will ask for help. Others can give advice. The owner still chooses."]},
        {"h": "Message 2: try cheaply, show weekly, notice good work", "draw": d_loop, "cap": "Short loops make mistakes small.", "paras": [
            "A safe experiment costs little, uses no data it should not, can be undone and has a question it will answer. Say beforehand what would make you stop.",
            "A weekly demo shows something working, or honestly not working. Ten minutes is enough. No special slides.",
            "Recognise good work where others can see it, and name the behaviour: \"Asha asked about the old report before we rebuilt it, and saved us a week.\" (A made-up example.) Include quiet work such as fixing a flaky test or deleting a dead job."]},
        {"h": "Message 3: focus means saying no, and deleting first", "draw": d_order, "cap": "The order Elon Musk is reported to use.", "paras": [
            "Every yes takes time from something else. When new work arrives, ask what will wait.",
            "A five step order for improving a process is credited to Elon Musk. We know it from secondhand reports, including an account of Walter Isaacson's biography of him, which we have not read ourselves. Use it as a checklist, not as proof that his way of managing is right.",
            "Do not casually delete safety controls, security checks, backups, audit records or legal duties. A control that has not fired for a year may be the reason nothing happened. Find its owner and its purpose first."],
         "table": (["Step", "In a data team, ask"], [
             ("Question the requirement", "Who asked for this, by name, and do they still need it?"),
             ("Delete", "Which report, job, field or meeting can go? Can we bring it back if wrong?"),
             ("Simplify", "Of what remains, what has more parts than it needs?"),
             ("Speed up", "Where does work wait the longest?"),
             ("Automate", "Which stable, well understood step is still done by hand?")])},
    ],
    "steps_title": "A first month",
    "steps": ["Week 1: write every piece of current work with one owner. Mark what has none.",
              "Week 2: stop or pause one thing, and tell the people affected why.",
              "Week 3: start one small experiment with a question and a stop rule.",
              "Week 4: hold a ten minute demo, and thank one person for a named behaviour.",
              "Then keep the habits that helped and drop the rest."],
    "example": [("The situation", "A made-up team of five maintains forty nightly reports and has no time for anything new."),
                ("Question", "They ask each report's reader, by name, what they did with it last month."),
                ("Delete, safely", "Twelve reports have no reader. They are switched off but kept, so they can be restored. Audit reports are left alone."),
                ("Experiment", "One person spends two days testing whether five similar reports can be one."),
                ("Demo", "On Friday it works for three of the five. The team keeps that and stops there.")],
    "traps": [("The poster", d_poster, "A value on the wall means little when daily rules say the opposite.", "Change one rule so that the owner can act."),
              ("The polished demo", d_shiny, "A demo that may only show success teaches people to hide trouble.", "Ask every demo for one thing that is not working yet."),
              ("One more thing", d_juggle, "Starting is easy. Many open tasks can mean nothing finishes.", "Before adding work, name what stops."),
              ("Deleting the guard rail", d_rail, "Deleting is powerful, and some things only look useless.", "Find the owner and the purpose, and make the change easy to undo.")],
    "action": "Name one report, meeting, job or feature your team could stop. Ask who relies on it. If nobody does and it protects nothing, switch it off in a way you can undo.",
    "plan": [("2", "Ask: what would you stop doing tomorrow if you could?"), ("3", "Ownership, with one real piece of work"), ("3", "Experiments, demos and recognition"),
             ("3", "Saying no and the five steps, including what not to delete"), ("2", "The traps"), ("2", "Choose one habit and one thing to stop")],
    "free": [("First Round Review: lessons from Pixar's president", "https://review.firstround.com/spark-creativity-with-these-tips-from-pixars-president/"),
             ("Greg McKeown: The Disciplined Pursuit of Less", "https://gregmckeown.com/the-disciplined-pursuit-of-less-harvard-business-review/"),
             ("Farnam Street: the five step order, as quoted from Isaacson's biography", "https://fs.blog/elon-musk-the-algorithm/"),
             ("CleanTechnica: report of a 2021 interview where Musk describes the steps", "https://cleantechnica.com/2021/08/16/elon-musk-reveals-his-5-step-engineering-protocol/")],
}

BOOKS = {}

BOOKS["creativity-inc"] = {
    "title": "Creativity, Inc.",
    "author": "Ed Catmull, with Amy Wallace",
    "one": "How a company can protect honest talk about unfinished work, written by a co-founder of Pixar.",
    "why": [
        "Ed Catmull is a computer scientist who did early work in computer graphics, joined George Lucas's company, and became a co-founder of Pixar when Steve Jobs bought that graphics group in 1986. He later led Pixar and Disney's animation studio. The book appeared in 2014, with an expanded edition in 2023.",
        "It is partly memoir and partly a management book. Its question is useful to any team: after a success, what stops people from seeing and saying what is going wrong? Catmull's concern is that problems hide, especially from leaders, and that a company has to keep working to find them. In a 2007 talk he pointed to two computer graphics firms that had once led their field and lost that position after a few serious mistakes.",
        "Films are not software. But both are made by teams, both look poor halfway through, and in both a late discovery is expensive. A reviewer notes that the book gives no fixed formula. Its message is that good management is never finished.",
        "Read it knowing who is writing. This is a leader's account of his own company, and there is a serious matter, covered under limits below, that a reader should know about.",
    ],
    "ideas": [
        ("The team matters more than the first idea", [
            "Catmull argues that the right people, working well together, matter more than the right starting idea. A weak team can spoil a good idea. A strong team can repair a modest one or replace it.",
            "He asks audiences which is rarer, good ideas or good people, and says they usually split evenly. He thinks the belief that the idea is everything overrates the first version and misunderstands how the risk of making something new should be managed.",
            "In a data team this means that choosing the right project matters, and so does how people treat each other while the project changes shape.",
        ]),
        ("Candour needs a place", [
            "Pixar's best known habit is the Braintrust: a group that watches a film in progress and says frankly what is not working. It grew by accident, when the director of the first Toy Story kept turning to a few trusted colleagues, and its membership later changed with the need.",
            "The rule that makes it work is that it has no authority over the director. It gives notes. The director and team decide what to do with them. In a 2015 account Catmull also stressed that the talk is between peers and that members share in each other's success.",
            "This separation is easy to miss. When advice comes with power, the person receiving it starts to defend or obey. When it does not, they can listen.",
        ]),
        ("Fear keeps people quiet", [
            "People hold back because they do not want to look foolish, offend someone or seem to be failing. Catmull's point is that a leader cannot simply announce that everyone may speak. The leader has to notice these fears and work to reduce them.",
            "He suggests watching how people interact, where ideas get stuck and which subjects are sensitive. A manager's task is less to supply ideas than to make it possible for many people to offer them.",
        ]),
        ("Show work early", [
            "Fear of failure makes people polish in private until the work seems nearly perfect. By then, changing it is painful and slow. Pixar's practice is to look at rough work often, because its films usually start out far from good.",
            "For a software team the match is close: a draft design, a half finished query or a screen with fake data shown on Tuesday costs far less to change than a finished feature shown at the end of the month.",
        ]),
        ("Protect new ideas, then judge them", [
            "A new idea is fragile. It usually has obvious holes and can be killed in its first five minutes. Catmull advises holding judgement until a decision is really needed, and watching meanwhile whether the team is working well together.",
            "Protection is not the same as keeping an idea for ever. Pixar has rebuilt films from the start when they did not work. Catmull has said he would rather meet the failure inside the studio than release a weak film.",
        ]),
        ("Treat failure as part of the cost", [
            "Catmull describes the cost of failure as an investment in what comes next, while not pretending that many failures are fine. In a McKinsey interview he is reported to say that a company has to try extra hard to make it safe to fail.",
            "Our addition: safe means safe for the customer as well. Try new things where a mistake can be caught and undone, not on live data without a backup.",
        ]),
        ("Anyone may talk to anyone", [
            "Catmull warns against confusing the reporting structure with the communication structure. News should not have to climb the management ladder one step at a time. He argues that people should be able to speak to anyone, at any level, without fear of being told off.",
            "He also learned that saying his door was open did little, because people did not walk through it. What worked was going to find problems himself in open conversations with individuals.",
        ]),
        ("Build review into the calendar", [
            "Honesty is kept alive by repeated practice: daily reviews of work in progress, one to one talks, and a review after each project, even a successful one. Success can hide problems, which is why a hit film still gets looked at.",
            "Pixar also offered classes to all staff, in their own fields and others, and research trips before films.",
        ]),
        ("Slogans prove nothing", [
            "Catmull observes that every studio says story comes first, including studios whose films do not show it. Repeating a value is not doing it. He also keeps returning to old conclusions, since an answer that seemed right years ago may be wrong now.",
            "A quick test for a team: pick one value you state, and find the last time it cost you something. If you cannot, it may only be a poster.",
        ]),
        ("Culture moves with trust, and trust takes time", [
            "After Disney bought Pixar, Catmull and John Lasseter were asked to lead Disney's animation studio too. They told its directors that they did not have to follow anyone's notes, and brought them to see how Pixar's sessions worked.",
            "Catmull's view is that behaviour changes when trust has been earned, and trust is often earned by going through failures together. It cannot be installed by copying a meeting.",
        ]),
    ],
    "stories": [
        ("The meeting table", [
            "For years Pixar held important meetings at a very long rectangular table. People at the ends could not hear well or catch each other's eyes. Seating and name cards showed who counted most, which was the opposite of what the leaders said they wanted. Catmull, sitting near the middle, was slow to see it.",
            "Replacing the table looked like the whole fix. He learned that other problems had grown out of the first one and stayed after it was removed. The lesson for a team: after you remove an obvious barrier, check what habits it left behind.",
        ]),
        ("Copying the Braintrust did not work", [
            "Other groups at Pixar, including technical teams, tried to set up Braintrusts of their own. Catmull has said the copies failed, and that the difference was authority: the original had none over the director, and it was important that it should not.",
            "This is worth telling before anyone in your team proposes an architecture board with the same name. If the board can overrule the owner, it is an approval step. That may be needed, but it is a different thing.",
        ]),
        ("The film that was nearly deleted", [
            "During the making of Toy Story 2, in 1998, someone doing routine file clearing ran a delete command on the film's main folder. Characters began to vanish while staff watched. Accounts based on the book say most of the work, about 90 percent, was removed, and that the studio's backups had not been working properly for some weeks.",
            "Galyn Susman, a technical director working from home with a new baby, had a copy of the film on her computer. It was brought in with great care. A few days of work were lost and the rest was recovered. For a data team the point needs no translation: a backup you have not tested by restoring it is only a hope.",
        ]),
        ("The price of Toy Story 2", [
            "The same film was heavily reworked against a release date that did not move. The work took a physical toll, with reports of repetitive strain injuries among the staff. A report of a 2007 talk by Catmull says that during Toy Story 2 the studio limited working hours and brought in an ergonomics specialist and a masseuse, and that injuries and insurance costs fell.",
            "Tell this one honestly. A rescue that depends on people damaging their health is not a model to copy. It is a sign that something should have been seen earlier.",
        ]),
    ],
    "swaps_title": "Change how you review",
    "swaps_head": ["Instead of", "Try"],
    "swaps": [
        ("\"Show us when it is ready.\"", "\"Show us on Friday, however rough it is.\""),
        ("\"Here is what you must change.\"", "\"Here is what did not work for me. You decide what to do.\""),
        ("\"My door is open.\"", "\"What is getting in your way this week?\""),
        ("\"It shipped, so it went well.\"", "\"What nearly went wrong, and what did we get away with?\""),
        ("\"We value honesty.\"", "\"When did someone last disagree with a leader here, and what followed?\""),
    ],
    "limits": [
        "A wage case: animation workers brought a class action alleging that several studios, including Pixar, had agreed not to recruit each other's staff and had held down pay. The plaintiffs alleged that Catmull was among those who began the arrangement. In early 2017 Disney, Pixar and Lucasfilm agreed to pay 100 million dollars to settle. Other studios settled separately. These were allegations; a settlement is not a court finding. A reader may still reasonably ask how this sits beside a book about trust.",
        "It is one leader's account of a company he helped to build, written after great success. We cannot tell from it which habits caused the success.",
        "One review notes that Cars 2, which the reviewer saw as Pixar's first weak film, gets only one mention. Some readers find the book very upbeat about its own company, repetitive in places, or unsure whether it is a memoir or a business book.",
        "A film studio has long projects and a single director for each. Your team may have neither, so adapt rather than copy.",
        "Candour without care can become permission to be harsh. Notes should be about the work, not the person.",
        "We found no controlled study showing that these habits produce better results elsewhere.",
    ],
    "week": [
        "Ask one person to show unfinished work, and promise that nobody will be asked to defend it.",
        "Give notes as observations, and say out loud that the owner decides.",
        "In one meeting, notice who has not spoken and invite them without pressing.",
        "Restore one backup, or ask when someone last did.",
    ],
    "links": [
        ("First Round Review: Catmull on sparking creativity", "https://review.firstround.com/spark-creativity-with-these-tips-from-pixars-president/"),
        ("Stanford business school: Catmull on seeking out small crises", "https://www.gsb.stanford.edu/insights/ed-catmull-we-constantly-seek-out-small-crises"),
        ("Slack's article on lessons from the book", "https://slack.com/blog/leadership-lessons-from-ed-catmulls-creativity-inc"),
        ("A review with criticisms", "https://gizmodo.com/pixar-didnt-just-change-the-world-of-film-it-transfo-1589749884"),
        ("The story of the deleted film", "https://collider.com/toy-story-2-nearly-lost-forever/"),
        ("TheWrap: the 100 million dollar wage case settlement", "https://www.thewrap.com/disney-reaches-100-million-settlement-with-animation-workers-over-wage-fixing-allegations/"),
        ("Harvard Business Review: How Pixar fosters collective creativity (may be paywalled)", "https://hbr.org/2008/09/how-pixar-fosters-collective-creativity"),
    ],
}

BOOKS["essentialism"] = {
    "title": "Essentialism",
    "author": "Greg McKeown",
    "one": "Do fewer things on purpose: find what matters, remove the rest and make the important work easier to do.",
    "why": [
        "Most overloaded people did not decide to be overloaded. Requests arrived one at a time, each reasonable, and each got a yes. McKeown's book, published in 2014, argues that if you do not choose your priorities, other people and old habits will choose them for you.",
        "In a 2012 article that came before the book, he described a pattern he had seen in successful people and companies. A clear purpose brings success. Success brings more offers and options. The options spread effort thinly. The thin effort wears away the clarity that caused the success. He called this the clarity paradox, and put it strongly: success can be a cause of failure.",
        "A good team meets this exactly. It fixes one painful problem well, becomes known for it, and is soon asked to own six more things.",
        "The book is not about managing time more tightly or fitting more in. It is about selecting. It is arranged in four parts: essence, explore, eliminate and execute.",
    ],
    "ideas": [
        ("You are choosing, even when it does not feel so", [
            "McKeown asks readers to notice the sentence \"I have to\". Often there is a choice, though it has a price. Forgetting that we can choose is how we end up carrying whatever others hand to us.",
            "He is right that choice is often wider than it feels. It is also not equal for everyone, and we return to that under limits.",
        ]),
        ("Trade-offs are real", [
            "Trying to do both usually means doing each less well, or paying with sleep and family. He suggests replacing \"How can I do both?\" with \"Which problem do I want?\"",
            "For a team this is a planning habit. Fast delivery, wide scope and high quality pull against each other. Saying which one gives way is better than finding out later.",
        ]),
        ("A few things matter far more than the rest", [
            "Not all work is equal. A small share of what we do creates much of the value, so the effort of finding that share is worth making.",
            "In a data team, ask which three outputs people would notice within a day if they stopped. The answer is often shorter than the list of things you maintain.",
        ]),
        ("Explore before you commit", [
            "Doing less does not mean looking at less. Before choosing, McKeown wants a wide look: time to think without interruption, listening closely, reading, play and enough sleep. He treats these as part of the work.",
            "He points to leaders who block regular thinking time. You may not control your calendar to that degree, but most people can protect a short block each week and ask what recent activity actually mattered.",
        ]),
        ("Set a high bar", [
            "One tool in the book is often called the 90 percent rule. Choose the most important test for a decision, score the option from 0 to 100 against it, and treat anything below 90 as a no. The aim is to stop merely good options from filling the space meant for excellent ones.",
            "His article gives a related test: do not ask whether you might use something some day, ask whether you really love it. One reviewer thinks such rules can encourage decisions by feeling. Use them to sharpen a discussion, not to end it.",
        ]),
        ("Say no clearly and kindly", [
            "Separate the request from the relationship. You can decline the task and keep your respect for the person. A clear no is often kinder than a vague yes that is never delivered.",
            "The book offers practical forms. Pause before answering. Say \"No, but\" and offer what you can do. Say you will check your calendar and reply. Suggest someone better placed.",
            "The most useful for work: when a manager adds a task, ask which current priority should move down. This is not refusal. It puts the trade-off in front of the person who is able to decide it.",
            "He also advises accepting that a no may cost a little popularity for a while, in exchange for respect. In a data team, a no with a reason and a date (\"not this month, ask me again on the first\") is easier to give and to hear than silence.",
        ]),
        ("Let go of what you already started", [
            "Two habits of mind keep weak commitments alive. Sunk cost: we continue because of what we have already spent. The endowment effect: we value something more simply because it is ours.",
            "Ask: if I were not already doing this, would I take it on today? A related test is to imagine every commitment cancelled and then add back only what you would choose again.",
            "He also suggests a reverse pilot, a small trial of life without something. Pause it quietly and carefully, and see what is actually missed. In a team, tell the owner and keep an easy way back, and never do this with a safety or legal control.",
        ]),
        ("Remove before you add", [
            "Old duties tend to stay for ever. His suggestion is to review commitments regularly, and to remove one existing activity before taking on a new one.",
            "In software this is the habit of retiring a report when a new one replaces it, instead of running both because nobody dared to ask.",
        ]),
        ("Leave a buffer", [
            "People tend to underestimate how long things take. McKeown advises planning spare time and spare resources for what you cannot foresee. One summary of the book states it as adding half again to an estimate.",
            "A sprint filled to the last hour has no room for the incident that will arrive. Spare capacity is not laziness. It is how promises stay kept.",
        ]),
        ("Make the important thing easy", [
            "Deciding is not enough. Find the smallest step that moves the essential work forward, remove the biggest obstacle in its path, notice small wins and build routines so that the right action needs less willpower.",
            "McKeown has described his own routine of a personal review every three months: look at what is working, then choose no more than three goals for the next 90 days and ask which single one matters most to finish.",
            "A team can borrow this cheaply. Once a quarter, spend an hour writing the three goals where everyone sees them, and next to them a short list of things you have agreed not to do for now. The second list is our addition. It saves having the same argument every week.",
        ]),
    ],
    "stories": [
        ("The meeting on the day his daughter was born", [
            "McKeown tells this about himself. A manager or colleague (accounts differ in wording) had signalled that a certain Friday would be a bad time for his wife to have the baby, because there was a client meeting. His daughter had just been born, and he left the hospital to attend.",
            "He has described feeling torn while trying to keep everyone happy, and calls it a poor bargain. He uses it as the starting point of his argument: if you do not decide what is essential, someone else will. Tell it gently. Many listeners have made a similar trade, often with less freedom than he had.",
        ]),
        ("The baby warmer that did not need a plug", [
            "A Stanford design class gave students a challenge: a low cost incubator for small babies in poorer countries. A student, Linus Liang, went to Nepal to see the need. City hospitals had incubators, many of them donated. Rural areas were far worse off, and many births happened at home, often without reliable electricity.",
            "The team stopped trying to build a cheaper box with a plug. They designed a small wrap, like a sleeping bag, with an insert that holds warmth for hours and can be reheated with hot water. The project became an organisation called Embrace.",
            "The lesson for focus: looking carefully before building changed which problem they solved. Dropping the incubator shape was a deletion.",
        ]),
        ("Saying no to good options", [
            "In his article McKeown describes the scientist Enric Sala, who left a university post for work with National Geographic, then moved into a role that still did not fit. He eventually became an explorer for the organisation, diving in remote places and working to protect the ocean.",
            "The point is that the earlier options were not bad. Reaching the work that suited him meant turning down things that many people would have kept.",
        ]),
        ("The team that stopped a weekly report (made up)", [
            "A team spends half a day each week on a report that one department once asked for. Instead of arguing about it, the owner writes to the readers: we plan to pause this for three weeks; tell us if you need it, and we can bring it back the same day.",
            "One person replies that they use a single figure. The team adds that figure to an existing page and retires the report. It also checks that nothing legal or audit related depended on it before doing so.",
        ]),
    ],
    "swaps_title": "Change the question",
    "swaps_head": ["Instead of asking", "Ask"],
    "swaps": [
        ("How can we do all of this?", "Which of these would we choose if we could do only one?"),
        ("Is this a good idea?", "Is it good enough to displace what we are doing now?"),
        ("Can you also take this?", "If I take this, which current work should wait?"),
        ("We have spent so long on it, can we stop?", "Would we start it today?"),
        ("Who might use this some day?", "Who used it last month, and for what?"),
    ],
    "limits": [
        "Many examples feature executives and others with unusual control over their time. Reviewers point out that a junior employee, a carer or someone short of money may not be able to refuse, and may pay for trying.",
        "Reviewers also say the book has many similar anecdotes, repeats itself, and divides people too neatly into those who get it and those who do not.",
        "The support is mostly stories and personal advice. We found no study testing the method as a whole, and some readers find little in it that is new.",
        "Saying no can carry more weight in workplaces and cultures where refusing a senior person is difficult. Offering a choice between priorities is usually safer than a flat no.",
        "Not everything that looks non-essential is. Maintenance, testing, documentation, rest and helping a new colleague rarely feel urgent and often matter a great deal.",
    ],
    "week": [
        "List everything you are committed to. Circle the three that matter most.",
        "Choose one other item to stop, pause or hand over, and agree it with whoever relies on it.",
        "The next time work is added, ask which current item should move down.",
        "Add spare time to one estimate and see whether it was needed.",
    ],
    "links": [
        ("The author's article: The Disciplined Pursuit of Less", "https://gregmckeown.com/the-disciplined-pursuit-of-less-harvard-business-review/"),
        ("Two chapters in audio, on saying no and uncommitting", "https://tim.blog/2018/07/19/essentialism/"),
        ("Mind Tools overview of the four parts", "https://www.mindtools.com/a5sv9y8/essentialism/"),
        ("A reader's review with criticisms", "https://rochizalani.com/essentialism-book-review-greg-mckeown/"),
        ("Stanford Magazine on the baby warmer", "https://stanfordmag.org/contents/baby-it-s-cold-outside"),
        ("Publisher's page for the book", "https://www.penguinrandomhouse.com/books/228364/essentialism-by-greg-mckeown/"),
    ],
}
