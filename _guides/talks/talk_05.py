"""Talk 5: test before you build. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_loop():
    b = text(20, 32, "Build first", 18, "start")
    for i, t in enumerate(["We feel sure", "Build it all", "Show it", "Find out we were wrong"]):
        x = 20 + i * 250
        b += box(x, 46, 210, 60, ROSE if i == 3 else "#fff", [t], 15)
        if i < 3:
            b += arrow(f"M{x + 212},76 L{x + 246},76")
    b += text(20, 152, "Test first", 18, "start")
    for i, t in enumerate(["Name the guess", "Set the pass mark", "Run a small test", "Decide and write it"]):
        x = 20 + i * 250
        b += box(x, 166, 210, 60, MINT if i == 3 else BLUE, [t], 15)
        if i < 3:
            b += arrow(f"M{x + 212},196 L{x + 246},196")
    b += arrow("M875,228 C760,284 250,284 130,230", dash=True) + text(500, 294, "then the next riskiest guess", 15)
    return svg(306, "Two ways of working. Build first: we feel sure, build it all, show it and then find out we were wrong. "
                    "Test first: name the guess, set the pass mark, run a small test, decide and write it down, then take the "
                    "next riskiest guess.", b)


def d_map():
    b = shape("M180,20 H900 V300 H180 Z", "#fff") + shape("M540,20 V300", dash=True) + shape("M180,160 H900", dash=True)
    b += shape("M540,20 H900 V160 H540 Z", ROSE)
    b += text(720, 80, "TEST THESE FIRST", 19) + text(720, 108, "matters a lot, little proof", 15)
    b += text(360, 80, "matters a lot,", 15) + text(360, 104, "good proof: keep watching", 15)
    b += text(360, 232, "matters little, good proof", 15) + text(720, 232, "matters little, little proof: wait", 15)
    b += arrow("M160,300 V24") + text(90, 150, "matters", 16) + text(90, 174, "more", 16)
    b += arrow("M180,320 H896") + text(540, 346, "less proof", 16)
    return svg(360, "A two by two map of guesses. One direction shows how much the guess matters, the other how little proof we "
                    "have. Test first the guesses that matter a lot and have little proof.", b)


def d_card():
    rows = [("We believe that", "the guess, in one sentence", BUTTER), ("To check, we will", "the smallest honest test", BLUE),
            ("We will measure", "something people do", LAV), ("We are right if", "the pass mark, set now", MINT),
            ("We will spend", "money and days, at most", ROSE)]
    b = ""
    for i, (left, right, fill) in enumerate(rows):
        y = 14 + i * 56
        b += box(160, y, 260, 46, fill, [left], 16) + box(430, y, 410, 46, "#fff", [right], 16)
    return svg(300, "A test card with five lines: we believe that, to check we will, we will measure, we are right if, and "
                    "we will spend at most.", b)


def d_mirror():
    b = person(250, 100) + box(60, 12, 380, 48, BUTTER, ["\"See? Everyone I asked agrees!\""], 16)
    for x in (360, 430):
        b += person(x, 100)
    b += text(340, 214, "me and two friends", 16)
    b += shape("M520,20 V220", dash=True)
    for x in (640, 760, 880):
        b += person(x, 100, "flat")
    b += box(590, 12, 340, 48, "#fff", ["\"Nobody asked us.\""], 16)
    b += text(760, 214, "the people who would use it", 16)
    return svg(228, "A person says everyone agrees, standing with friends. On the other side of a line, the real users say "
                    "nobody asked them.", b)


def d_goalposts():
    b = shape("M20,200 H980")
    b += shape("M180,200 V80 H320 V200", dash=True) + text(250, 66, "where the goal was", 15)
    b += '<circle cx="250" cy="182" r="17" fill="#fff" stroke="#111" stroke-width="1.8"/>'
    b += text(250, 228, "the ball (our result)", 15)
    b += shape("M640,200 V80 H800 V200") + person(598, 113) + arrow("M420,130 H540", dash=True)
    b += box(470, 12, 300, 46, BUTTER, ["\"Ten users was always fine.\""], 15)
    b += text(720, 228, "where we moved it", 15)
    return svg(240, "The ball stops where the goal used to be. A person carries the goal posts to a new place and says ten "
                    "users was always fine.", b)


def d_giant():
    b = shape("M20,230 H980")
    b += shape("M450,230 V70 C450,30 480,12 500,8 C520,12 550,30 550,70 V230", LAV)
    b += shape("M450,180 L412,230 H450 Z", ROSE) + shape("M550,180 L588,230 H550 Z", ROSE)
    b += person(250, 123) + box(80, 30, 300, 48, BUTTER, ["\"It is only a quick test.\""], 15)
    b += person(750, 123, "worry") + box(630, 30, 300, 48, "#fff", ["\"This is month nine.\""], 15)
    return svg(244, "A person calls a huge rocket only a quick test, while a worried colleague says this is month nine.", b)


def d_bin():
    b = shape("M20,220 H980")
    b += shape("M430,110 H570 L550,220 H450 Z", "#fff")
    for x, y in [(465, 104), (505, 92), (540, 106), (600, 205), (385, 206)]:
        b += f'<circle cx="{x}" cy="{y}" r="14" fill="{BUTTER}" stroke="#111" stroke-width="1.8"/>'
    b += person(230, 113) + box(90, 24, 280, 46, MINT, ["\"Failed fast! Next!\""], 16)
    b += person(780, 113, "worry") + box(640, 24, 310, 46, "#fff", ["\"What did we learn?\""], 16)
    b += shape("M850,150 H920 V210 H850 Z", "#fff") + text(885, 240, "empty page", 15)
    return svg(250, "One person throws ideas into a bin and cheers failing fast. Another, holding an empty page, asks what "
                    "was learned.", b)


TALK = {
    "n": 5, "slug": "test-before-you-build", "title": "Test before you build",
    "description": "Separate facts from guesses, test the riskiest one first, and set cost, time and pass mark in advance, with traps drawn as pictures.",
    "lede": "Every plan rests on guesses. Some of them are wrong, and we do not yet know which. A small test made early costs far less than a finished product that nobody needs.",
    "sections": [
        {"h": "Two ways to find out", "draw": d_loop, "cap": "Both paths find the truth. One finds it much earlier."},
        {"h": "Message 1: separate facts from assumptions",
         "paras": [
             "Critical thinking here means one habit: for each sentence in a plan, ask how we know it. A fact is something we have seen or measured. An assumption is something we are treating as true without having checked.",
             "Both can sound equally confident in a meeting. Mark each one, and say where each fact came from."],
         "table": (["Sentence in a plan (made up)", "Fact or assumption?"],
                   [("Support logged 40 tickets about late reports last month.", "Fact, if someone counted them"),
                    ("Users want a faster dashboard.", "Assumption"),
                    ("The nightly load finished after 7 am on six days.", "Fact, from the job log"),
                    ("They will switch to the new tool.", "Assumption")])},
        {"h": "Message 2: ask what would prove us wrong",
         "paras": [
             "It is easy to collect reasons why we are right. It is more useful to say, before we look, what we would see if we were wrong. If no possible result could change our mind, we are not testing.",
             "Rewrite a hope as a sentence that can fail. \"People will like the report\" cannot fail. \"At least 3 of 5 planners open the report on 4 of the next 5 mornings\" can."]},
        {"h": "Message 3: fail fast, and fail carefully", "draw": d_map, "cap": "The idea behind assumption mapping, as taught by David Bland.",
         "paras": [
             "Take the riskiest guess first: the one that matters most and has the least proof. Before the test starts, set the most money and time you will spend, and the result that counts as a pass.",
             "Carefully means that a failed test should cost little and hurt nobody. Do not experiment on live data, money or safety without protection, and do not mislead the people who take part. Afterwards, write down what you learned, so that the team does not pay for the same lesson twice."]},
    ],
    "steps_title": "Six steps for one test",
    "steps": ["List what must be true for the idea to work.", "Mark each line: fact or assumption.",
              "Pick the assumption that matters most and has the least proof.",
              "Before starting, write the test, the cost limit, the time limit and the pass mark.",
              "Run it and record what people did, not only what they said.",
              "Decide to continue, change or stop, and write down what you learned."],
    "steps_draw": (d_card, "One test card. It follows the Strategyzer idea, with a spending line added by us."),
    "example": [("The idea", "A tool that warns a finance team when a data load is late."),
                ("Riskiest assumption", "A warning at 7 am would change what they do."),
                ("Set in advance", "Two weeks, one person, two hours. Pass: they act on at least 3 warnings."),
                ("The test", "Check the job log by hand each morning and send a message when a load is late."),
                ("What is written down", "How many warnings were sent, what the team did after each, and the decision.")],
    "traps": [("Asking only those who agree", d_mirror, "Friendly answers feel like proof.", "Test with the people who would use it, including a doubter."),
              ("Moving the goal posts", d_goalposts, "A pass mark chosen after the result is not a pass mark.", "Write it down and share it before the test starts."),
              ("The test that grew", d_giant, "A test with no limit turns into the project it was meant to check.", "Fix the days and money first. Stop when they are used up."),
              ("Failing fast, learning nothing", d_bin, "Speed is useful only if something is learned.", "Write one line: we believed, we saw, we now think.")],
    "action": "Take one plan you are working on. Mark each claim as fact or assumption, choose the riskiest assumption, and write its test card before Friday.",
    "plan": [("2", "Ask who has built something that turned out not to be needed"), ("3", "Facts, assumptions and what would prove us wrong, on a real plan"),
             ("4", "Riskiest assumption first, limits and pass mark, with the map and the card"), ("3", "The traps, and one you fell into"),
             ("3", "Everyone writes one test card")],
    "free": [("Y Combinator: How to Build An MVP (video)", "https://www.youtube.com/watch?v=QRZ_l7cVzzU"),
             ("Y Combinator: Michael Seibel, How to Plan an MVP (video)", "https://www.youtube.com/watch?v=1hHMwLxN6EM"),
             ("Paul Graham: Do Things that Don't Scale", "https://paulgraham.com/ds.html"),
             ("Strategyzer: assumptions mapping", "https://www.strategyzer.com/library/how-assumptions-mapping-can-focus-your-teams-on-running-experiments-that-matter")],
}


LEAN = {
    "title": "The Lean Startup",
    "author": "Eric Ries (2011)",
    "one": "When nobody knows yet what customers will do, treat the work as a series of experiments and count progress by what you learn.",
    "why": [
        "A team can plan well, build well, deliver on time and still produce something that nobody uses. Every task was finished, and the effort was wasted, because the plan rested on a belief about customers that was never checked. This is the problem the book sets out to solve.",
        "Ries uses the word startup widely. He means any group making something new under great uncertainty, including a team inside a large organisation. A data team building a new internal product fits this description: it has users who might not come, and a plan that is mostly guesses. Such work still needs management, but a different kind from running a service whose demand is already known. A plan with fixed features and dates answers the question \"are we building it as agreed?\". It does not answer \"should we be building this?\".",
        "The method borrows from lean manufacturing, which tries to remove waste. The waste Ries worries about most is building what nobody wants.",
    ],
    "ideas": [
        ("Count learning, not output", [
            "Ries calls the real unit of progress validated learning. Validated means shown by evidence from real people, not argued in a meeting. \"We learned that users prefer email\" is only a story until something they did supports it.",
            "This changes what counts as a good week. A team that shipped five features and still cannot say whether anyone needs them has moved less than a team that shipped nothing and found out that its main belief was false. The second result saves months.",
            "The word learning can also become an excuse, because after any failure a team can say that it learned something. The protection is to say beforehand what you are trying to find out, and what result would count as a yes or a no. In a data team, \"find out whether the sales leads will open a daily forecast\" is a learning goal. \"Explore forecasting\" is not.",
        ]),
        ("Find the leap of faith", [
            "Every new idea contains assumptions that the whole venture depends on. Ries calls these leap of faith assumptions. If they are true, the opportunity may be large. If they are false, the rest of the plan does not matter.",
            "Two of them come first. The value hypothesis says that the product really helps people once they use it. The growth hypothesis says how new people will find it. A hypothesis is simply a statement that a test could show to be wrong. Facebook's early signs are the book's kind of evidence: a large share of users came back every day, which spoke for value, and use spread quickly across the first college campuses, which spoke for growth.",
            "In a data team, the two questions might be: does anyone make a different decision after seeing this table, and how will the second and third team hear that it exists? We often test neither, and test only whether the pipeline runs.",
        ]),
        ("Go round the loop: build, measure, learn", [
            "The basic activity is a loop. Turn an idea into something people can respond to, measure what they do, learn from it, and decide what to do next. The aim is to get round this loop quickly, because each turn replaces a guess with something observed.",
            "Although the loop is spoken as build, measure, learn, it helps to plan it backwards. Decide what you need to learn. Then decide what you would measure to learn it. Only then decide what to build. This is our way of putting it, and it prevents a common mistake, which is building first and searching afterwards for something to measure.",
        ]),
        ("Make the smallest thing that can teach you", [
            "The minimum viable product, usually shortened to MVP, is the best known and most misunderstood term in the book. It is the version that takes you through the loop with the least effort. Its purpose is to test a belief. It does not have to be a product in the usual sense: it can be a short video, a page that describes an offer, or a service done by hand behind a simple front. A service done by hand for a few people is often called a concierge MVP.",
            "Ries argues that teams usually overestimate how many features are needed. Early users with a pressing problem will put up with something rough. So remove any feature or process that does not add to the learning you want.",
            "Small does not mean careless. An MVP that loses data, shows wrong numbers or exposes private records teaches you only that people dislike being harmed. In a data team, a spreadsheet that one person fills in by hand each morning can be a fair MVP. A dashboard with numbers nobody has checked is not.",
        ]),
        ("Measure so that you can be proved wrong", [
            "Ries warns against vanity metrics. These are totals such as registered users or all queries ever run. They tend to rise over time whatever you do, and they do not show what caused what. A chart of totals can look healthy while each new group of users behaves no better than the last.",
            "He prefers measures that can guide action. One is cohort analysis: group people by when they started, and compare how each group behaves. Another is a split test: give two groups different versions and compare. He calls the wider system innovation accounting. In simple words: measure where you stand today, try to improve that number, and then judge honestly whether it moved enough.",
            "One company in the book, Grockit, kept changing which overall numbers it watched, so the team could not connect cause with effect. Choose the measure before the work, and keep it long enough to see a change. In a data team, \"number of dashboards published\" is a vanity measure. \"Share of invited users who opened it again in their second week\" can disappoint you, which is why it is useful.",
        ]),
        ("Decide: continue or change direction", [
            "At agreed moments the team has to choose between persevering and pivoting. A pivot is a planned change to one basic belief about the product, the customer or the business, while the larger aim usually stays. Changing a colour is not a pivot. Neither is jumping to an unrelated idea every month.",
            "A pivot can narrow the product to the one feature people use, widen it, serve a different kind of customer, or solve a different problem for the same customer. It is not a failure. Ries describes the time a startup has left as the number of pivots it can still make, which is a good reason to learn quickly and cheaply.",
            "The decision is hard because people have grown attached. Putting the date of the decision in the calendar before the work starts helps, and so does writing the numbers that would lead to each choice.",
        ]),
        ("Work in small batches and look for root causes", [
            "A batch is the amount of work that moves from one step to the next at once. Large batches hide mistakes, because the feedback arrives after everything is done. Small batches bring it early. Ries describes his own company reaching a state where large releases made it very hard to ship at all.",
            "When something goes wrong, the book borrows the \"five whys\" from Toyota: ask why, then ask why of the answer, about five times. A technical fault often turns out to have a cause in training or process. The exercise is for fixing the system, and it fails if it turns into a search for someone to blame.",
            "In a data team, this means releasing one source and one table to one user, in place of all twelve sources at the end of the quarter.",
        ]),
    ],
    "stories": [
        ("The product that users would not install", [
            "Ries co-founded IMVU, which made three dimensional characters, called avatars, as an add-on to the instant messaging programs people already used. The reasoning seemed sound: people would not leave the networks where their friends were, so IMVU would sit on top of them. The team spent about six months building it, and wrote a great deal of code to connect with many messaging networks.",
            "People did not take it up. The team then brought likely users in and watched them. The users enjoyed shaping their avatars, but they did not want an add-on, and they would not invite friends to something they did not yet know was fun. When the team offered a button that matched them with a stranger to chat with, they liked it, and wanted to keep the new contacts. They were happy to run yet another messaging program. One teenager said she already used eight. The team's picture of how people used software was out of date.",
            "The connecting code, much of it written by Ries, was thrown away. He later asked the question at the centre of the book: could the same lesson have been learned with far less work? A few conversations and a very rough trial might have shown the problem before six months of effort.",
        ]),
        ("Shoes without a warehouse", [
            "The founder of Zappos, Nick Swinmurn, wanted to know whether people would buy shoes online. He did not begin by stocking a warehouse. He photographed shoes in local shops and put the pictures on a website. When somebody ordered a pair, he bought it from the shop and sent it.",
            "This could not make money in that form, and it did not need to. It tested one belief with real orders. A survey would have collected opinions about buying shoes unseen. The website collected purchases.",
        ]),
        ("A washing machine on a truck", [
            "A team in India behind the Village Laundry Service wanted to know whether people would pay to have laundry washed and returned quickly. Few homes had a washing machine. An early trial used a washing machine mounted on the back of a truck. Later experiments led to a small kiosk with a washer and a dryer.",
            "Note the order: a rough version first, then changes.",
        ]),
    ],
    "swaps_title": "Change the sentence",
    "swaps_head": ["Instead of saying", "Say"],
    "swaps": [("We shipped it, so we are done.", "What did we learn about whether it helps?"),
              ("Total users keep going up.", "Do the people who joined this month behave better than last month's?"),
              ("We need all the features before anyone sees it.", "What is the least we can show to test the main belief?"),
              ("Let us give it a few more months.", "What number, on what date, would make us change direction?")],
    "limits": [
        "Cheap tests are not always possible. A 2019 article in The Conversation, as summarised on Wikipedia, points to three cases: prototypes that are very costly or risky, testing that costs more than it returns, and a team too inexperienced to read its own results.",
        "Ethan Mollick of Wharton supports experimentation but doubts how much early customers can tell you about a truly new technology.",
        "Felin and co-authors argue that relying on feedback that is easy to see pushes teams towards small improvements, and that founders need their own theory to know which evidence matters. This is an argument rather than a study.",
        "\"MVP\" is often used to excuse poor quality. Ben Silbermann, a founder of Pinterest, has been quoted as saying the approach might have led him to give up too early. A weak first version can fail for reasons that say nothing about the idea.",
        "The stories are told after the outcome is known. They show that the method can work, not how often.",
        "Related evidence: randomised trials with 759 firms, published by Camuffo and co-authors in 2024, found that founders taught to test ideas in a scientific way were more likely to drop weak ones. The trials did not test this book.",
    ],
    "week": [
        "Take one piece of work in progress and write the belief that would make it pointless if false.",
        "Write what you could show or do by hand within a week to test that belief.",
        "Choose one measure that could go the wrong way, and record today's value.",
        "Put a date in the calendar to decide: continue, change or stop.",
    ],
    "links": [("The principles, from the book's own site", "https://theleanstartup.com/principles"),
              ("Eric Ries tells the early story (interview)", "https://mixergy.com/interviews/ries-lean/"),
              ("Derek Sivers: notes on the book", "https://sive.rs/book/LeanStartup"),
              ("Wikipedia: the book and its critics", "https://en.wikipedia.org/wiki/The_Lean_Startup"),
              ("Reforge: problems with the method", "https://www.reforge.com/blog/lean-startup-methodology-problems"),
              ("Camuffo and co-authors: the trials", "https://openaccess.city.ac.uk/id/eprint/32437/")],
}


TBI = {
    "title": "Testing Business Ideas",
    "author": "David J. Bland and Alexander Osterwalder (2019)",
    "one": "A field guide for turning the guesses inside an idea into small experiments, and for judging how much their results can be trusted.",
    "why": [
        "\"Test your ideas\" is easy to agree with and hard to do. Which part of the idea should be tested? With what kind of test? How much should one result be believed? Teams that stop at these questions often fall back on what they know, which is asking a few people for their opinion or building the whole thing.",
        "The book tries to fill that gap. Bland has said he saw teams that could sketch a business model but struggled to move from the sketch to an experiment. Osterwalder has said that many practitioners were stuck at a beginner level, running weak interviews and never moving to stronger tests. The result is a practical guide with a catalogue of 44 experiments.",
        "The words \"business ideas\" should not put off a software or data team. An internal platform, a new report or an automated check also rests on guesses about who needs it, whether it can be built and whether it is worth its cost.",
    ],
    "ideas": [
        ("Three kinds of risk", [
            "The book sorts the guesses behind an idea into three groups. Desirability asks whether people want it. Feasibility asks whether we can make and run it. Viability asks whether it is worth doing, which for a business means whether it will earn more than it costs. A later article from the same company adds a fourth, adaptability: can the idea cope with a changing environment?",
            "Bland has observed that teams often look at feasibility first and find out too late that the idea is not wanted or does not pay. This is natural for engineers, because feasibility is the question we enjoy and know how to answer. In a data team, building a proof that the stream can handle the volume feels like testing. It leaves open whether anyone needs the numbers within seconds.",
        ]),
        ("Write guesses so that they can fail", [
            "A hypothesis here is an assumption written down openly. A good one is testable, precise and about one thing. \"Managers want better visibility\" is none of these. What is visibility? Which managers? What would show that it is false?",
            "Starting each line with \"We believe that\" helps, because it reminds everyone that the statement is a belief and may be wrong. A made-up example of ours: \"We believe that depot managers will check stock levels on their phones before 8 am at least three days a week.\" It names who, what and how often, so a week of observation can contradict it.",
            "Long lists are normal. The question to put to the team is: what are all the things that need to be true for this to work?",
        ]),
        ("Map the assumptions", [
            "Not every guess deserves a test. Assumption mapping places each one on a square with two directions. One runs from unimportant to important. The other runs from having evidence to having none. Evidence here means something observed. An opinion does not count, and neither does the seniority or the volume of the person holding it.",
            "Work goes first to the corner where a guess is important and has no evidence. A useful question for importance is: which of these, if wrong, would make the whole idea fail? Guesses that are unimportant, or already well supported, can wait, however pleasant they would be to test.",
            "The map is not finished once. As tests report back, notes move, and a different guess may become the riskiest. Doing the exercise together also helps with a confident leader, because the disagreement is now about where a note sits and what proof exists, and not about who is right.",
        ]),
        ("Set the card before the test", [
            "Strategyzer, Osterwalder's company, uses a Test Card with four parts: the hypothesis, the test that will check it, the thing to be measured, and the level that counts as success. Osterwalder has written that they made it because their own early experiments lacked focus, even though they held many customer conversations.",
            "The fourth part matters most. If the level is chosen after the result, almost any result can be read as success. Three sign-ups become \"promising interest\". Writing \"we are right if at least 10 of 30 invited people sign up\" in advance removes that comfort.",
            "In a data team, add the most days you will spend. This is our addition. A test without a limit tends to grow into the thing it was supposed to check.",
        ]),
        ("Not all evidence weighs the same", [
            "What people do is stronger evidence than what they say they will do, and that is stronger than a general opinion. A purchase, repeated use or an hour of someone's time costs the person something. A compliment costs nothing.",
            "Osterwalder and Bland give a plain contrast. Asking \"what would you pay?\" gets an opinion. Asking when the person last bought such a thing, and for how much, gets a fact. In a data team, \"would you use an alert?\" gets an opinion. \"What did you do the last time the load was late?\" gets a fact.",
            "Weak evidence is still worth having if it is labelled as weak. The mistake is to treat five friendly interviews as proof.",
        ]),
        ("Start cheap, then ask for stronger proof", [
            "The book separates discovery from validation. Discovery asks whether you are looking in the right direction, using quick and cheap methods such as interviews or looking at existing traffic and usage records. Validation asks for firmer proof that the direction holds, using methods such as a minimum viable product or asking people to pay before the thing exists.",
            "Each experiment in the catalogue can be compared by what it costs, how long it takes to set up and run, and how strong its evidence is. Early on, when you may well be wrong, choose cheap and fast. Spend more only after the cheap test has not stopped you.",
            "Osterwalder also stresses that testing is not simply building a smaller product. Often you can learn whether anyone wants something, and would pay for it, before any product exists.",
        ]),
        ("One test is rarely enough", [
            "A single experiment can mislead, because the result may come from how it was run. Bland advises running more than one test for an important hypothesis. At the same time he warns against running too many at once and letting them drag on. Limit the work in progress, finish a test, and read it.",
            "Evidence also grows old. The authors compare a business model to yogurt in the fridge: it has an expiry date. What users did two years ago may not describe what they do now.",
            "After each test, ask what was supported or contradicted, how strong the evidence is, what new questions appeared and what to test next. Strategyzer records this on a companion Learning Card.",
        ]),
        ("The team needs room to test", [
            "Testing needs conditions that a team cannot always create alone. Osterwalder names three: freedom to act, tolerance for failure with different measures for new work than for running work, and access to resources such as customers and legal advice. Bland adds that leaders should protect teams from doing too many things at once and from being starved of money, and should set goals and limits without managing every step.",
            "For groups that fund new ideas, they suggest a small committee that judges the evidence rather than how much its members like the idea.",
            "Bland has also spoken about experimenting with customers rather than on them. People who take part should not be harmed or tricked. In a data team, that includes care with personal data, and not showing someone a made-up number that they might act on.",
        ]),
    ],
    "stories": [
        ("Testing a book about testing", [
            "Bland has described how the book itself was tested while it was being written. Parts of it were published as articles, ideas were discussed with other writers, and feedback from publishers was taken in.",
            "The cover went through three main ideas. The first used arrows pointing different ways, meant to suggest testing. Readers linked them with making decisions and were unsure what they had to do with testing. The second showed binoculars, and people could not tell what they were looking at. The third showed overlapping light bulbs. It worked once an unintended eye in the overlap, which looked rather sinister, had been toned down.",
            "Bland also said what he would change: he should have set a time limit, because testing that goes on and on ends in a forced decision anyway. Notice both halves. The authors learned things they could not have guessed, and they could have paid less for them.",
        ]),
        ("The same advertisement, a different result", [
            "In an interview, Bland gave an example of why one experiment is not enough. Advertisements on Facebook and Twitter did not work, but the same advertisement on Google search performed well.",
            "A team that had stopped after the first attempts might have concluded that nobody wanted the offer. The failure was at least partly in the channel. When a test fails, ask whether the idea failed or the test did. Then ask this just as hard when a test succeeds.",
        ]),
        ("Many conversations, little focus", [
            "Strategyzer's own account of the Test Card begins with a difficulty. Its early experiments were unfocused although the people running them talked to many customers.",
            "Activity is not the same as testing. Twenty meetings in which nobody had said what result would change the plan may leave a team where it began, only more tired. The card is a small remedy: four lines written before the meeting.",
        ]),
    ],
    "swaps_title": "Turn a weak test into a better one",
    "swaps_head": ["Instead of", "Try"],
    "swaps": [("Asking \"would you pay for this?\"", "Asking when they last paid for something like it"),
              ("Testing whatever is easiest to build", "Testing what matters most and has the least proof"),
              ("Deciding afterwards whether the result is good", "Writing the pass level before the test"),
              ("Treating one result as the answer", "Checking an important belief in a second way")],
    "limits": [
        "We found no independent study showing that using this catalogue of experiments leads to better outcomes. The authors' company sells training and tools around the method.",
        "We found little detailed criticism of the book. That is a gap in our research, not a sign that there is none to make.",
        "The team places its own assumptions on the map. A group that shares a blind spot can rank a dangerous guess as safe. Invite someone who doubts the idea.",
        "Asking about past behaviour is harder for something truly new, where people have no past action to describe.",
        "The approach depends on time, access to users and support from leaders. A team without these may be able to use only a small part of it.",
        "Setting a pass level involves judgement. A number can look precise and still be a guess, and a small number of users can mislead in either direction.",
    ],
    "week": [
        "With two colleagues, write what must be true for one current idea, each line starting \"We believe that\".",
        "Place the lines on the map: how much each matters, and how much proof you have.",
        "For the riskiest line, write the test, the measure, the pass level and the most days you will spend.",
        "Run it, then write what you saw, how strong it is and what you will do next.",
    ],
    "links": [("The publisher's summary, from Strategyzer", "https://www.strategyzer.com/library/testing-business-ideas-book-summary"),
              ("Assumptions mapping, explained", "https://www.strategyzer.com/library/how-assumptions-mapping-can-focus-your-teams-on-running-experiments-that-matter"),
              ("The Test Card", "https://www.strategyzer.com/library/validate-your-ideas-with-the-test-card"),
              ("InfoQ: questions to the two authors", "https://www.infoq.com/articles/book-review-testing-business-ideas"),
              ("Mind the Product: Bland on testing the book", "https://www.mindtheproduct.com/testing-business-ideas-by-david-bland/")],
}

BOOKS = {"the-lean-startup": LEAN, "testing-business-ideas": TBI}
