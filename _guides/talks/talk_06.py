"""Talk 6: product thinking. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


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


TALK = {
    "n": 6, "slug": "product-thinking", "title": "Product thinking: escape the builder trap",
    "description": "Find the pain, know the customer's job and check four risks before building, with traps drawn as pictures and a practical approach.",
    "lede": "We love to build, so we build before we check that the problem is worth solving. Product thinking puts the person and their pain first. Building skill stays a strength; the trap is using it too early.",
    "sections": [
        {"h": "Two ways to start", "draw": d_two_paths, "cap": "Same team, same skill, different first step."},
        {"h": "Message 1: find the pain", "paras": [
            "Look for workarounds (spreadsheets, copying by hand), repeated complaints, waiting and rework, and money or time already spent on a fix.",
            "Judge each pain: how often, how much it hurts, how many people, and what they have tried."]},
        {"h": "Message 2: know the job", "draw": d_job, "cap": "The idea behind \"jobs to be done\".", "paras": [
            "Ask what the person is trying to get done, in what situation, and what they use today."]},
        {"h": "Message 3: check four risks before building", "draw": d_risks, "cap": "The four risks described by Marty Cagan.", "paras": [
            "Value, usability, feasibility and business fit. A product can pass three and still fail on the fourth."]},
    ],
    "steps_title": "Five questions before any build",
    "steps": ["Who has this problem?", "How do they handle it today?", "What does it cost them?", "Would they use or pay for a fix?",
              "What is the smallest way to find out without building?"],
    "steps_draw": (d_ladder, "Start on the lowest step."),
    "example": [("The request", "\"We need a stock dashboard.\""),
                ("The pain", "Each morning a planner phones three depots to learn what is in stock."),
                ("The job", "Decide which depot to send goods to, before the trucks leave."),
                ("Smallest test", "Send the planner a daily list by hand for one week."),
                ("What we learn", "Whether the list changes any decision, before anything is built.")],
    "traps": [("The bridge with no river", d_bridge, "Building well is not the same as building something needed.", "Name the person and the problem before the design."),
              ("\"Everyone loved it\"", d_praise, "Praise is cheap. Past behaviour is evidence.", "Ask about the last time it happened."),
              ("One more feature", d_pile, "More can make the product worse.", "Remove one thing before adding one."),
              ("We have come too far", d_sunk, "Money and months already spent do not make the next month worth it.", "Agree in advance what would make you stop.")],
    "action": "Take something you are building now and answer the five questions. Every blank answer is a conversation you need to have.",
    "plan": [("2", "Open with the bridge picture and ask who has built one"), ("3", "Two ways to start"),
             ("5", "Pain, job and four risks, on one example from your own work"), ("3", "The other traps, and one you fell into"), ("2", "The five questions and the action")],
    "free": [("Paul Graham: How to Get Startup Ideas", "https://paulgraham.com/startupideas.html"),
             ("Marty Cagan: The Four Big Risks", "https://www.svpg.com/four-big-risks/"),
             ("Y Combinator: How To Talk To Users", "https://www.youtube.com/watch?v=z1iF1c8w5Lg")],
}

BOOKS = {}

BOOKS["the-mom-test"] = {
    "title": "The Mom Test",
    "author": "Rob Fitzpatrick",
    "one": "How to talk to people so that you learn the truth, even when they want to be kind to you.",
    "why": [
        "Almost anyone will say nice things about your idea if you ask them to. Your mother certainly will. The name of the book points at a test for your questions: they should be so grounded in facts that even someone who loves you cannot mislead you by being polite.",
        "The usual advice is to talk to customers. The book's warning is that talking is not enough. A badly run conversation is worse than none, because it leaves you confident and wrong. You come back saying that everyone liked it, the team builds for months, and then nobody uses it. Nobody meant to deceive you. You asked questions that were easy to answer kindly and hard to answer truthfully.",
        "The responsibility therefore sits with the person asking. Other people know their problems. They are not obliged to tell you that your idea is weak, and most will not. Fitzpatrick writes as a technical founder for other technical people, and the advice is practical. It applies as much to a colleague in the next department as to a paying customer.",
    ],
    "ideas": [
        ("Talk about their life, not your idea", [
            "This is the first of three simple rules. Once you describe your idea, the other person starts reacting to you. They judge your enthusiasm, look for something encouraging to say and stop describing their own difficulty. Ask about their work, their day and what gets in the way. The idea can wait.",
            "The division of labour is useful to remember: they own the problem, and you own the solution. People are good witnesses to what happens to them. They are much less reliable as designers of your product.",
            "Sentences that put your pride on the table are especially harmful. \"I have been working on this for six months, what do you think?\" almost forces a kind answer. In a data team, begin with \"walk me through how you prepare the monthly figures\" and not with a demonstration of the new tool.",
        ]),
        ("Ask about the past, not the future", [
            "The second rule is to ask about specific events that happened, not general habits or future intentions. \"Would you use this?\" asks for a guess, and guesses are generous. \"Tell me about the last time this happened\" asks for something that took place.",
            "A real occasion carries detail. What started it? What did they do first? Who else was involved? How long did it take? What happened if it was not done? These answers show how the work is really done, which may differ from the process written down.",
            "The same applies to money. Instead of asking what they would pay, ask what the problem costs them now and what they have already spent on fixing it.",
        ]),
        ("Listen more than you talk", [
            "The third rule is the hardest for people who like to explain. Every minute you spend explaining is a minute in which you learn nothing. If the other person asks about your idea early, you can say that you will show it later, and that you want to understand their situation first, so that you do not lead them.",
            "Silence helps. After an answer, wait a little before the next question. When something surprising appears, follow it and leave your list. Two useful questions near the end are \"is there anything else I should have asked?\" and \"who else should I talk to?\".",
        ]),
        ("Recognise bad data", [
            "Three things feel like information and are not. The first is the compliment. \"Great idea\" costs the speaker nothing. Even a sincere compliment moves attention away from how they work, which is what you came to learn. Thank them and return to facts.",
            "The second is fluff: general claims such as \"I usually\", promises such as \"I would\" and possibilities such as \"I might\". Bring each one back to an occasion. If someone says they always check the report, ask when they last did.",
            "The third is the feature idea. It is not useless, but it is not an instruction either. Ask what they want it for, what they do today without it and how much that matters. Often a different and simpler thing meets the need.",
        ]),
        ("Check that they care at all", [
            "A problem can be real and still not matter enough. Someone may agree that it is annoying, because you asked, and never lift a finger about it. Before exploring the details, find out whether they have tried to solve it. Have they searched for a tool, built a spreadsheet, asked for help or paid anyone? If they have done nothing, be careful.",
            "The same trap hides in \"why\" questions. Ask someone who never exercises what stops them going to the gym, and they will supply reasons, because you asked for reasons. The truer answer may be that they do not much care.",
            "Hearing that people are not excited is a good result. It arrives while changing course is still cheap.",
        ]),
        ("Ask the question that could sink the idea", [
            "It is easy to fill a meeting with safe questions. Fitzpatrick asks us to look for the ones that could show the idea to be wrong. Imagine that the project has failed: what is the most likely reason? That is something to ask about now.",
            "Decide before the meeting the three most important things you need to learn. Remove anything you could find out by reading. If no possible answer to a question would change what you do next, drop it.",
            "Remember also what conversations cannot settle. There is a risk that people will not want the thing, and a risk that you cannot build it or make it work. Talking helps with the first. It does little for the second, which needs a technical trial.",
        ]),
        ("Keep it casual and ask honestly", [
            "Learning does not always need a formal interview. A short chat where the person already is can teach more than a booked hour with slides. If they feel they are sitting an examination, or doing you a large favour, they answer more carefully and less truthfully. Meeting in person also lets you see hesitation and irritation that a call may hide.",
            "When you do need to arrange a meeting, say plainly what problem you are trying to understand, how early you are, what you do not yet know and why this person can help. Then ask for the help. This is much clearer than \"can I get your opinion?\".",
            "Look for a pattern within a group. If each person describes a completely different need, the group is probably too broad. Describe a narrower one, including where such people can be found, and notice who uses the thing, who approves it and who pays.",
        ]),
        ("End with a commitment", [
            "A meeting can feel warm and lead nowhere. The book's test is whether the person gives something that has a cost to them. It may be time, such as a second session with a clear purpose or a trial on real work. It may be reputation, such as an introduction to their manager or to a colleague with the same problem. It may be money, such as a deposit, a pre-order or a signed letter saying they intend to buy.",
            "The matching idea is advancement: after the meeting, are you a step further on? People who stay friendly and never commit can occupy a team for months. If you ask for a next step and they decline, you have still learned something real.",
            "In an internal team, money rarely changes hands. A fair commitment is that the person gives you an hour with their real files, or agrees to stop using the old spreadsheet for one week.",
        ]),
        ("Make it a team habit", [
            "If one person holds all the conversations and reports conclusions, that person decides what the customer \"said\". The others cannot check, and arguments end with \"but I spoke to them\". Anyone who makes important product decisions should attend some conversations.",
            "Two people is a good number: one asks, the other takes notes and notices what was missed. Three or more can overwhelm. Write down exact words where you can. Soon afterwards, share the notes where the team can read them, keeping what was said apart from what you think it means. Then ask which questions worked and which did not.",
        ]),
    ],
    "stories": [
        ("The dashboard nobody needed", [
            "A customer asks for analytics. Later they ask for exports as spreadsheet files, then as PDF files. A builder hears three features and plans a flexible dashboard with many settings.",
            "Asking what the customer is trying to do shows something else. They want good-looking charts to show their own clients each week. A few well-made charts do the job, and the configurable dashboard is not needed. Each request was honest, but each was the customer's own attempt at design. The need underneath was smaller than the features.",
        ]),
        ("The same conversation, run two ways (made up by us)", [
            "A developer asks a colleague in finance, \"Would a tool that checks your figures be useful?\" The colleague says it sounds very useful. The developer leaves happy and knows nothing new.",
            "On another day the developer asks, \"When did you last find a wrong figure?\" The colleague describes the end of last month: a total did not match, two people spent an afternoon comparing files, and the report went out a day late. Asked what they changed afterwards, the colleague opens a checking sheet they now fill in by hand. Now there is an occasion, a cost and a workaround. Asked for a next step, the colleague agrees to share the sheet and to sit down again after the next month end.",
        ]),
    ],
    "swaps": [("Do you think this is a good idea?", "How do you handle this today?"),
              ("Would you use it?", "When did this last happen? What did you do?"),
              ("Would you pay for it?", "What has this problem cost you? Have you paid for anything to fix it?"),
              ("What features do you want?", "What are you trying to get done when you ask for that?"),
              ("Do you usually check this?", "When did you last check it?")],
    "limits": [
        "One reviewer, who still rated the book well, notes that few women appear in its examples and that the title leans on a stereotype about mothers.",
        "The same reviewer points out a tension: the book warns against pitching and also asks for commitment, which is hard without describing the idea. In practice, learn first, and describe your idea in a later and clearly separate part of the work.",
        "It assumes the people you want to learn from are easy to meet. Many teams reach users only through layers of managers, across time zones or through a sales team.",
        "It suggests getting an interview under a pretext, such as saying you are writing a book. We do not recommend that: say honestly why you are asking. A relationship that starts with a false story is hard to repair, and people give their time on the strength of what you told them.",
        "The advice rests on the author's experience. We found no study testing whether following it leads to better products.",
        "Doing nothing about a problem is a warning sign, not proof that it does not matter. One reader notes that people often leave real problems unsolved.",
        "Past behaviour tells you most about problems people already have. It says less about how they would respond to something quite new.",
    ],
    "week": [
        "Pick one person who has the problem, and tell them honestly why you are asking.",
        "Write the three things you most need to learn, including one that could sink the idea.",
        "Turn each into a question about the last time it happened.",
        "Hold a 20-minute conversation without describing your solution, with a colleague taking notes if the person agrees.",
        "Ask for one small, real next step.",
        "Write down facts, workarounds and any commitment. Leave out compliments.",
    ],
    "links": [("The book's own site", "https://www.momtestbook.com/"),
              ("A reader's detailed report, with criticisms", "https://mtlynch.io/book-reports/the-mom-test/"),
              ("Another reader's summary and doubts", "https://www.lesswrong.com/posts/fuktKYSvzFMTfPpeT/the-mom-test-summary-and-thoughts"),
              ("Y Combinator video: How To Talk To Users", "https://www.youtube.com/watch?v=z1iF1c8w5Lg")],
}

BOOKS["competing-against-luck"] = {
    "title": "Competing Against Luck",
    "author": "Clayton Christensen, Taddy Hall, Karen Dillon and David Duncan (2016)",
    "one": "Customers \"hire\" a product to do a job in their lives. Understand the job and you have less need to guess.",
    "why": [
        "Many organisations treat new products as a matter of luck. They try many things and hope that a few succeed. The authors point to a McKinsey poll in which most executives called innovation very important and nearly all were unhappy with how well their organisation did it.",
        "Teams often know a great deal about who buys, such as their age, company size or industry, and little about why. Two people with the same age, income and city may buy for entirely different reasons, and two very different people may buy for the same one. Facts about the buyer show patterns and not causes. Ice cream sales and forest fires both rise in summer, but one does not cause the other.",
        "The book argues that the cause is the progress a person is trying to make in a particular situation, which it calls a job. The thought has older roots. The marketing writer Theodore Levitt is often quoted as saying that people want a hole, not a drill. The authors' complaint is that companies repeat the line and then go on measuring the features of the drill.",
    ],
    "ideas": [
        ("People hire products to do jobs", [
            "A purchase is an attempt to make some progress. We \"hire\" something to help. If it does the job badly we \"fire\" it and hire something else. A job, in this sense, is not a task on a list. It is the change a person wants, and it often continues over time.",
            "A job has to be more specific than a broad need or value. \"I need to eat\" and \"I want to be a good parent\" are true, but too general to tell you what someone will choose this afternoon.",
            "In a data team, nobody wants a pipeline for its own sake. A manager may want to walk into the Monday meeting able to defend the numbers. A pipeline is one of the things that might be hired to help.",
        ]),
        ("The situation shapes the job", [
            "Where the person is, the time, who is with them, their stage of life and how much money they have all change what counts as progress. The same person may hire different things for the same activity on different days. So the book asks us to describe the circumstance, not only the person.",
            "It helps to write the job as a sentence: when I am in this situation, I want to make this progress, so that this follows. This pattern is a common way of putting the idea into practice. A made-up example of ours: when the month closes and figures disagree, I want to find the difference quickly, so that I can send the report on time.",
        ]),
        ("Jobs have feelings and other people in them", [
            "A job has a functional side, meaning the practical result. It also has an emotional side, meaning how the person wants to feel, and a social side, meaning how they wish to be seen. Choosing who will look after your child is an obvious case where the practical side is only a part.",
            "Work tools are no exception. This is our observation: an analyst may keep an old spreadsheet because they understand every cell and will not be embarrassed when asked about it. A new system that is faster but cannot be explained does the practical job and fails the other two.",
        ]),
        ("Your rival may not look like you", [
            "The alternative to your product may be a different kind of product, asking a colleague, a spreadsheet or doing nothing. The authors note that Netflix's chief executive has spoken of competing with video games and wine. A list of similar products therefore misses much of the competition.",
            "It also changes what \"better\" means. If your real rival is a phone call to someone who knows the answer, adding charts will not win. Being as quick and as trusted as that call might.",
        ]),
        ("People using nothing are an opportunity", [
            "Some people have the job and find every current option too costly or too awkward, so they go without. The book calls this non-consumption. They do not appear in sales figures or market share, which count only those who already buy.",
            "Two examples are given. Southern New Hampshire University saw that for many working adults the alternative to its online courses was no further study at all. Airbnb is reported to have found that about 40 percent of its guests would not otherwise have travelled, or would have stayed with family.",
        ]),
        ("Look for workarounds, dislikes and odd uses", [
            "When people bend a tool to a use it was not made for, or build their own fix, they are showing you the job. One father in the book set up his own \"bank\" at home to teach his children about saving, because ordinary accounts did not serve that purpose.",
            "There are also jobs that people wish to avoid, which the authors call negative jobs. A parent with a child who has a sore throat does not want to lose half a day waiting for a doctor. Walk-in clinics for simple illnesses grew around that wish.",
            "In a data team, the exported file that someone reworks by hand every Friday is worth an hour of watching.",
        ]),
        ("Understand what pushes and what holds back", [
            "Changing to something new involves opposing forces. Frustration with the present way pushes a person away from it. The appeal of the new way pulls them. Against these stand habit, and worry about the unfamiliar. A change happens only when the first two are stronger than the last two.",
            "Teams spend most of their effort on the pull, by adding features. Sometimes it is cheaper to reduce the worry: move the old data across, run both systems for a month, or let people return if they need to. Every new thing asks someone to give up something else, even if that something is doing nothing.",
        ]),
        ("Buying is not the same as using", [
            "The book separates the \"Big Hire\", the moment of purchase, from the \"Little Hire\", each later moment of use. A company's records often celebrate the first and are silent about the second. Many apps are downloaded and never opened again.",
            "In a data team, the sign-off of a project is the Big Hire. Whether someone opens the report on an ordinary day in the fourth month is the Little Hire. Only repeated use shows that the job is being done.",
        ]),
        ("Design the whole experience and measure the job", [
            "Finding the product, buying it, learning it, using it and getting help are all part of the job. The authors suggest writing a job spec: the progress wanted, the situation, the obstacles, the trade-offs a person will accept and what competes. A competitor can copy a feature more easily than a well-joined set of experiences. American Girl is their example, where books, shops and packaging surround the doll.",
            "Then measure what the customer cares about. Internal measures such as features shipped can improve while the job is still not done. The book praises measures such as whether a delivery has reached the customer, not merely left the warehouse. This is awkward for organisations arranged by function, because no single department sees the whole of a person's progress.",
        ]),
    ],
    "stories": [
        ("The milkshake in the morning", [
            "A fast food chain wanted to sell more milkshakes. It asked people who fitted its picture of a milkshake buyer what a better shake would be like, and changed the product accordingly. Sales did not improve.",
            "A researcher then watched in a restaurant and noticed that many shakes were bought early in the morning, by people alone, who took them away. Interviews suggested a shared job. They faced a long, dull drive, had one free hand and wanted something to occupy them and hold off hunger until later in the morning. The rivals were bananas, doughnuts, bagels and chocolate bars. A thick shake lasted longer and made less mess.",
            "Parents buying shakes for children in the afternoon had a different job, closer to giving a treat, and a thick shake that takes a long time to finish did not suit it. One product, two jobs: an average design for both would serve neither well.",
        ]),
        ("The homes that did not sell", [
            "A builder of homes for people moving to a smaller place was struggling to sell, and changing features did not help. Interviews showed that buyers were anxious about parting with a lifetime of home and belongings. Questions such as what to do with the family dining table were holding them back.",
            "The builder simplified its choices, made room for a dining table and added help with moving and storage. According to one account, sales rose by 25 percent in 2007, when the industry fell sharply. The thing holding buyers back was not a missing feature of the house. It was the difficulty of leaving the old one.",
        ]),
        ("Software for the home, used for the business", [
            "Intuit noticed that owners of small businesses were using Quicken, its program for personal money, to keep their business accounts. The company built QuickBooks for them. According to the account we read, it offered about half the functions of rival accounting software at about twice the price. These owners were not looking for an accountant's tool. They wanted their books handled without hiring a bookkeeper.",
        ]),
        ("The student who could not wait", [
            "Southern New Hampshire University looked at its typical online student: an adult of around 30, with work and family. This person's job was different from that of a school leaver choosing a campus. The university began telephoning people who asked about financial aid within minutes, and gave decisions on aid and on credit for earlier study within days instead of weeks or months. Much of the improvement was in the experience around the courses.",
        ]),
    ],
    "swaps": [("Who is our customer?", "What is this person trying to get done, and in what situation?"),
              ("What features are competitors adding?", "What would the person use instead of us, including nothing?"),
              ("How can we make the product better?", "What makes it hard to start using it, or to give up the old way?"),
              ("How many people signed up?", "How many came back and used it again?"),
              ("How many features did we ship?", "Did the person get the job done?")],
    "limits": [
        "The examples are mostly success stories told afterwards and chosen to fit the idea. That is our judgement. They illustrate the theory more than they test it.",
        "One critic argues that the theory is hard to disprove: when a predicted job fails, an analyst can describe the job again until it fits. That critic promotes a competing framework of his own.",
        "The same critic notes that the method relies on people explaining their past choices, and people are not always reliable about their own motives. Check what they say against what they do.",
        "People use \"jobs to be done\" in different senses. Another school, associated with Tony Ulwick, defines and measures jobs differently, so ask what someone means by the term.",
        "Some argue the idea is less new than it sounds. Our research found no controlled evidence for it, although it did not search hard.",
        "The job does not say whether you can build the solution or afford to run it. Those risks need their own checks.",
    ],
    "week": [
        "Choose one thing your team makes.",
        "Write the job in one line: \"When ... I want to ... so that ...\".",
        "List what people use instead, including doing nothing.",
        "Ask one user about the last time they started or stopped using it: what pushed them, what attracted them, what worried them and what habit held them.",
        "Pick one measure that shows the job being done, not only the thing being delivered.",
    ],
    "links": [("Knowledge at Wharton on jobs to be done", "https://knowledge.wharton.upenn.edu/article/marketers-often-miss-mark-product-innovations/"),
              ("Harvard Business School: the milkshake story", "https://www.library.hbs.edu/working-knowledge/clay-christensens-milkshake-marketing"),
              ("HBR IdeaCast with Christensen", "https://hbr.org/podcast/2016/12/the-jobs-to-be-done-theory-of-innovation"),
              ("A reader's long summary of the book", "https://manassaloi.com/booksummaries/2017/07/22/competing-against-luck-christensen.html"),
              ("A critique, by the maker of a rival framework", "https://yukaichou.com/gamification-analysis/jobs-to-be-done-christensen-consumer-hiring/"),
              ("Harvard Business Review: Know your customers' jobs to be done (may be paywalled)", "https://hbr.org/2016/09/know-your-customers-jobs-to-be-done")],
}
