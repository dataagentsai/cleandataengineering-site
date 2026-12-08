"""Talk 8: why products and startups fail. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_roots():
    b = box(380, 12, 240, 54, ROSE, ["\"We ran out of money\""], 16)
    b += shape("M500,66 V120") + shape("M60,120 H940", dash=True) + text(60, 108, "what we see", 15, "start")
    b += text(60, 142, "underneath", 15, "start")
    for i, (a, c, fill) in enumerate([("wrong people", "or partners", LAV), ("built before", "learning", BLUE),
                                       ("early fans taken", "for the market", BUTTER), ("grew faster than", "it could bear", MINT)]):
        x = 40 + i * 240
        b += shape(f"M500,120 Q{x + 100},130 {x + 100},176") + box(x, 176, 200, 62, fill, [a, c], 15)
    return svg(250, "Running out of money is what we see above ground. Underneath are roots: wrong people, building before "
                    "learning, taking early fans for the market and growing too fast.", b)


def d_timeline():
    b = text(20, 28, "Getting started", 17, "start") + text(520, 28, "Growing", 17, "start")
    for i, (t, fill) in enumerate([("Bad bedfellows", BLUE), ("False start", BLUE), ("False positive", BLUE),
                                    ("Speed trap", LAV), ("Help wanted", LAV), ("Cascading miracles", LAV)]):
        b += box(20 + (i % 3) * 156 + (500 if i > 2 else 0), 44, 148, 62, fill, t.split(" ", 1), 15)
    b += arrow("M20,132 H975") + shape("M495,16 V132", dash=True)
    return svg(148, "Six failure patterns on a timeline. While getting started: bad bedfellows, false start, false positive. "
                    "While growing: speed trap, help wanted, cascading miracles.", b)


def d_stop_line():
    b = shape("M60,20 V200 H760") + shape("M60,130 H760", dash=True) + text(770, 134, "stop line, agreed early", 15, "start")
    b += shape("M80,60 L200,85 L320,80 L440,110 L560,140 L680,165")
    b += shape("M560,140 m-9,0 a9,9 0 1,0 18,0 a9,9 0 1,0 -18,0", ROSE)
    b += box(560, 46, 220, 56, BUTTER, ["here we meet and", "decide, calmly"], 15) + arrow("M610,104 L568,130")
    b += text(70, 220, "time", 15, "start") + text(76, 36, "the number we watch", 15, "start")
    return svg(232, "A line of results falls over time and crosses a stop line agreed in advance. At the crossing the team "
                    "meets and decides calmly.", b)


def d_ready_fire():
    b = shape("M40,40 H330 V210 H40 Z", "none") + person(130, 90) + box(190, 120, 120, 70, LAV, ["month 4:", "building"], 14)
    b += text(185, 28, "door closed", 15)
    b += person(460, 100, "flat") + box(380, 14, 250, 50, BUTTER, ["\"No time to ask.", "We are shipping!\""], 15)
    b += person(780, 100, "worry") + box(680, 14, 290, 50, "#fff", ["\"That is not my", "problem at all.\""], 15)
    b += arrow("M530,150 H720") + text(625, 138, "launch day", 15)
    b += shape("M20,210 H980")
    return svg(224, "A team builds for months behind a closed door, says there is no time to ask, and on launch day the "
                    "customer says that is not their problem at all.", b)


def d_loud_fans():
    b = ""
    for x in (80, 160, 240):
        b += person(x, 100) + shape(f"M{x + 6},60 l14,-12 M{x - 6},60 l-14,-12 M{x},58 v-14")
    b += box(60, 4, 220, 34, MINT, ["\"We LOVE it!\""], 16)
    b += person(390, 100) + box(320, 4, 230, 46, BUTTER, ["\"Everyone wants this.", "Order 10,000!\""], 14)
    for x in (620, 690, 760, 830, 900):
        b += person(x, 100, "flat")
    b += box(640, 20, 250, 40, "#fff", ["\"Why would I?\""], 16)
    b += shape("M570,20 V210", dash=True)
    b += text(160, 216, "three early fans", 16) + text(760, 216, "everyone else", 16)
    return svg(230, "Three excited early fans cheer and a founder decides everyone wants the product. Beyond them, five other "
                    "people ask why they would use it.", b)


def d_bucket():
    b = person(150, 90) + shape("M172,122 L270,92") + box(270, 62, 80, 50, BLUE, ["more", "ads"], 14)
    b += arrow("M352,90 C400,80 430,100 450,130")
    b += shape("M390,130 H540 L515,220 H415 Z", "#fff")
    for x, y in ((425, 195), (465, 205), (505, 190)):
        b += shape(f"M{x},{y} a6,6 0 1,0 1,0 Z", ROSE) + arrow(f"M{x},{y + 8} L{x + (x - 465) / 2},250", dash=True)
    b += text(465, 272, "customers leave through the holes", 16)
    b += box(30, 8, 250, 46, BUTTER, ["\"Pour in faster!\""], 16)
    b += box(660, 90, 300, 70, MINT, ["Ask: does each new", "customer pay back", "what we spent?"], 15)
    return svg(286, "A person pours new customers into a bucket with holes and says pour in faster. A sign asks whether each "
                    "new customer pays back what was spent.", b)


def d_miracles():
    b = shape("M20,230 H980") + person(80, 142) + box(20, 14, 290, 46, BUTTER, ["\"It only needs five things", "to go right.\""], 14)
    for i, t in enumerate(["new law", "huge funding", "new habit", "new factory", "big partner"]):
        x = 220 + i * 150
        b += shape(f"M{x},90 a40,52 0 1,0 1,0 Z", "none") + shape(f"M{x},194 V230") + text(x, 252, t, 15)
        if i < 4:
            b += arrow(f"M{x + 46},142 H{x + 102}", dash=True)
    b += text(500, 276, "miss one hoop and the jump fails", 16) + text(660, 40, "made-up odds: 5 hoops at 50% each = about 3%", 15)
    return svg(290, "A person plans to jump through five hoops in a row: new law, huge funding, new habit, new factory and big "
                    "partner. With even odds on each, all five happen about three times in a hundred.", b)


TALK = {
    "n": 8, "slug": "why-products-fail", "title": "Why products and startups fail",
    "description": "Six patterns of failure from Tom Eisenmann's research, with warning signs, traps drawn as pictures and a way to decide when to stop.",
    "lede": "Failure is rarely one bad day or one bad person. It tends to follow patterns that can be noticed early. Knowing them helps us ask better questions while there is still time and money to act.",
    "sections": [
        {"h": "Message 1: look under \"we ran out of money\"", "draw": d_roots, "cap": "The empty bank account is usually the last event, not the first cause.", "paras": [
            "When something closes, the first explanation is often money, the market or a person. Ask what led to that. Several causes usually act together.",
            "This applies to a product inside a company too. \"The budget was cut\" may mean that nobody was using it."]},
        {"h": "Message 2: know the six patterns", "draw": d_timeline, "cap": "The six patterns named by Tom Eisenmann.",
         "table": (["Pattern", "What happens", "Early question"], [
             ["Good idea, bad bedfellows", "A real need, but the wrong team, investors or partners", "Who knows this field, and who decides?"],
             ["False start", "Building before learning what people need", "Whom did we watch or ask before coding?"],
             ["False positive", "Early fans are taken for the whole market", "How are these first users unusual?"],
             ["Speed trap", "Growth costs more than it brings", "Does the next customer pay back?"],
             ["Help wanted", "Missing senior skill or sudden loss of funding", "Which key role is empty or struggling?"],
             ["Cascading miracles", "Many unlikely things must all go right", "What must be true, all at once?"]])},
        {"h": "Message 3: decide early how you would stop", "draw": d_stop_line, "cap": "A stop line is easier to draw before you are attached.", "paras": [
            "Agree what result, by what date, would make you change course or stop. Closing early and carefully protects people, money and trust. Stopping a test that failed is a result, not a disgrace."]},
    ],
    "steps_title": "A failure check, before it happens",
    "steps": ["Imagine it is a year from now and the product has failed. Each person writes down why.",
              "Match each reason to a pattern.", "Pick the two most likely reasons.",
              "For each, name one warning sign you can watch and a cheap test you can run now.",
              "Agree the date and the result at which you will decide to continue, change or stop."],
    "example": [("The product", "Made up: a tool that warns shop managers before stock runs out."),
                ("Imagined failure", "\"Managers never opened it.\""),
                ("Pattern", "False start: nobody watched a manager's morning."),
                ("Cheap test", "Send three managers a warning by message for two weeks and see what they do."),
                ("Stop line", "If fewer than two act on a warning by the end of the month, rethink before building.")],
    "traps": [("Ready, fire, aim", d_ready_fire, "Speed feels like progress even in the wrong direction.", "Spend the first weeks with users, then build."),
              ("Our fans are the market", d_loud_fans, "The first people to love something are often not typical.", "Test with ordinary users who were not looking for you."),
              ("The leaky bucket", d_bucket, "More users hide the fact that they do not stay or do not pay back.", "Check that they stay before you push for more."),
              ("A chain of miracles", d_miracles, "Each step may sound possible while the whole chain is very unlikely.", "List every must-happen and test the doubtful one first.")],
    "action": "Take one thing you are building. Write the sentence \"It failed because ...\" three times, and choose one warning sign to watch.",
    "plan": [("2", "Ask for a product people have seen fail, without blaming anyone"), ("2", "Look under \"we ran out of money\""),
             ("5", "The six patterns, with two stories: one early, one during growth"), ("2", "The traps"),
             ("3", "Imagine our failure, set a stop line and give the action")],
    "free": [("Stanford eCorner: talk with Tom Eisenmann", "https://stvp.stanford.edu/av/why-startups-fail-entire-talk"),
             ("Underscore VC: the six patterns", "https://underscore.vc/?p=1389"),
             ("Paul Graham: Default Alive or Default Dead?", "https://paulgraham.com/aord.html"),
             ("Ben Horowitz: The Struggle", "https://a16z.com/the-struggle/")],
}

BOOKS = {
    "why-startups-fail": {
        "title": "Why Startups Fail",
        "author": "Tom Eisenmann",
        "one": "Six patterns behind the failure of promising startups, how to notice them early, and how to end a venture well.",
        "why": [
            "Tom Eisenmann teaches entrepreneurship at Harvard Business School. He has said that the research began when a startup run by former students failed and he could not explain why, although they had followed good modern advice. His book appeared in 2021.",
            "It draws on a survey of about 470 founders, interviews with founders of failed companies and detailed cases. By \"failure\" he means that early investors did not, or never will, get more money back than they put in. By that measure he says about two in three venture backed startups fail, and about one in three still fail even after reaching a later stage.",
            "His main point is that the usual explanations are too quick. People blame the idea or the founder, as in the old question of whether to bet on the horse or the jockey. He finds that causes combine, and that some combinations repeat often enough to be called patterns.",
            "Most of us are not running venture funded startups. The patterns still make good questions for a new product, a platform or an internal tool, as long as we remember that this is our use of the book and not what the research tested.",
        ],
        "ideas": [
            ("Check the opportunity and the resources together", [
                "Eisenmann uses a simple frame with two shapes. The diamond describes the opportunity: what you offer and to whom, the technology and operations, the marketing, and how money is made. The square describes who gives you the means: founders, team, investors and partners. Trouble comes when one corner does not fit the others.",
                "In a data team, a good design with no owner for daily operation has a missing corner. So does a skilled team with no user who asked for the thing."]),
            ("Good idea, bad bedfellows", [
                "The need is real, but the people around it cannot deliver. Founders may lack knowledge of the field or disagree about who leads. Early staff may have skills but not suit work that changes weekly. Investors may want a pace the business cannot support. A partner may not care whether you succeed.",
                "Industry knowledge matters more in some fields than others. He names clothing and food and drink as places where it matters a great deal. In a data team, ask who understands the business process, who decides when two people disagree and which outside team you depend on."]),
            ("False start", [
                "The founders rush to build and sell before studying the customer: is there an unmet need, and of the many ways to meet it, is ours the right one? In an interview he compares it to a runner who leaves the line early. The cost is time. If you have money for 12 to 18 months and spend four of them on the wrong first version, you have fewer chances left.",
                "He points out that popular advice can make this worse. \"Launch early\" and \"fail fast\" are useful for testing, but can be heard as \"build first\". His remedy is a short stretch of customer discovery and trying several rough designs before writing much code. He suggests this can often be done in about a month.",
                "In a data team, the false start is the pipeline and dashboard built from a one line request, before anyone watched how the decision is made today."]),
            ("False positive", [
                "A test seems to say yes when the answer is no. Almost any product has a few very keen early users. They may be power users with unusual needs, or their situation may be special. If you shape the product around them, hire and expand, you may find that ordinary customers want something else, or want the same thing much less.",
                "The way to guard against it is to ask why these people are keen, and whether the next group shares the reason. One example from the same discussions is Dropbox, whose founder aimed to make it simple enough for his non-technical mother while still satisfying engineers.",
                "In a data team, the first friendly department is rarely typical. Their manager may be your biggest supporter. Try the second department before you call the product proven."]),
            ("Speed trap", [
                "This one strikes after early success. Investors and founders push for fast growth. The keenest customers have already joined, so the next ones cost more to win and are worth less. Two words help here: lifetime value is what a customer earns you over time, and acquisition cost is what you spent to get them. When the second approaches or passes the first, growth loses money. Rivals arrive, and new staff outrun the company's ways of working.",
                "Before speeding up, he offers a test with four words. Ready: do we have a product people want and healthy margins? Able: can we get the people and money, and organise them? Willing: do the founders want what growth will cost them, including some control? Impelled: do rivals force the pace? A \"no\" deserves a long pause.",
                "In a data team, this is a platform opened to ten teams before support, cost control and access rules can cope."]),
            ("Help wanted", [
                "Some companies keep their customers and still fail during growth because they lack something needed to run a larger organisation. It may be a senior manager for a key area, or one hired badly. It may also be money: investors can turn away from a whole sector at once.",
                "The people who suited a ten person firm may not suit a hundred person one. In a data team, look for the single person who understands a system, or the missing owner for operations."]),
            ("Cascading miracles", [
                "A very ambitious venture may need several unlikely things at once: customers must change their habits, new technology must work, partners must cooperate, regulators must allow it and investors must keep paying. Fail one and the whole fails.",
                "As our own illustration with made-up odds, five separate steps with an even chance each all succeed only about three times in a hundred. Real steps are not independent coin tosses, but the warning holds. This is not a rule against large aims: FedEx and Tesla are given as ventures of this kind that succeeded. It is a reason to name each miracle and test the weakest one early."]),
            ("Be careful with advice that is usually right", [
                "Founders are told to be fast, persistent and hungry for growth. Eisenmann says such advice is right often enough to feel right, and can be harmful in the wrong moment. A bias for action feeds the false start. Persistence can delay a needed ending. He also suggests that more founders should consider ways of funding other than venture capital, which expects very large outcomes.",
                "For a team: when someone quotes a slogan to end a discussion, ask what would show that it does not apply here."]),
            ("Deciding to stop", [
                "He found that closing is usually slow. There are good and bad weeks, people depend on the founder, and admitting the end hurts. Many failed founders told him they had waited too long. Questions he suggests include: are we out of moves, and am I miserable doing this? Others are whether you still believe in the aim and whether the chance of closing cleanly is slipping away.",
                "A graceful ending means keeping enough money to pay staff, suppliers and customers who are owed, telling people honestly, helping staff find work and moving customers to other options.",
                "In a data team, retiring a product well means telling users early, giving them another route, handing over or deleting data properly and writing down what was learned."]),
            ("Recovering and learning", [
                "Failure can hit a founder hard. Eisenmann describes a period of going over events again and again, and advises mixing reflection with distraction instead of hiding. Then comes the harder part: an honest account. Some blame everything on others and learn little. Others blame only themselves and give up. A useful review sits between the two.",
                "In a team review, ask what each of us would do differently and also what was outside our control."]),
        ],
        "stories": [
            ("Clothes that had to fit", [
                "Quincy Apparel set out to sell well fitting work clothes to young professional women. The two founders, former students of Eisenmann, ran early tests that looked encouraging and raised about 1 million dollars. But neither had worked in clothing, they lacked ties with designers and factories, they both led and decided everything together, and some early hires did not suit the pace. Production problems followed, the cash ran down and the company closed in early 2013.",
                "Eisenmann files it under bad bedfellows. One write-up also notes that pressure to launch cut short the research on production, so more than one pattern was at work."]),
            ("A dating site built too soon", [
                "Triangulate began as an engine for matching people. It tried to license it, then launched its own dating site, Wings, and later another approach. Its founder had assumed each user would bring in 0.8 more; the real figure was 0.03. The clever matching turned out to matter little to users. He later said he wished he had spent months talking to possible users before writing code. He closed the company, and by his account staff found new jobs."]),
            ("One building is not a market", [
                "Baroo offered pet care to residents of apartment buildings. In its first Boston building, about seven in ten target households reportedly signed up. Accounts of the case say conditions there were unusual: many residents were new and did not yet know other services, some had moving allowances that made price matter less, and a very hard winter kept people from walking their own dogs. The company expanded to other cities, where demand was weaker and costs high, and it closed in 2018."]),
            ("Fast up, fast down", [
                "Fab sold design goods online and grew with great speed from 2011. It raised about 335 million dollars. The excitement of its first customers did not carry over to later ones, while spending on growth and expansion abroad was heavy. Staff were cut in 2013, and in 2015 it was sold for a reported sum of about 15 million dollars, although reports of the price differ."]),
            ("Many miracles at once", [
                "Better Place planned a network where electric car drivers would swap batteries. It needed new cars, new stations, partners, governments and drivers all to move together. Eisenmann says it raised about 900 million dollars and sold only about 1,500 cars in its two markets."]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("How soon can we start building?", "What do we need to learn before building?"),
            ("Did the pilot users like it?", "How are the pilot users different from the next ones?"),
            ("How fast can we grow?", "Does each new user cost more than they bring?"),
            ("Whose fault was it?", "Which causes combined, and what could we have seen earlier?"),
            ("Can we survive one more month?", "Do we have a real move left, and can we still close properly?"),
        ],
        "limits": [
            "The research is mainly about startups funded by investors, much of it in the United States. Failure is defined by investor returns, which is not the same as failing users, staff or founders.",
            "Founders explain their own failures after the event, and memory is tidy. The cases are chosen to show the patterns. The material we saw describes no controlled test showing that avoiding a pattern improves the outcome.",
            "The six patterns overlap. One company can fit several, and a pattern that is clear afterwards may be unclear at the time. Some failures come from shocks such as a pandemic or a recession.",
            "In an interview, the author agreed that the book does not stress investor pressure for growth as much as it deserves. He has also said that ventures inside large companies can fail in different ways from funded startups.",
            "We found little serious published criticism. One reader's review says it is heavy on warnings, light on a way forward and often common sense. Many reviews are warm.",
            "Some details above, especially in the Baroo, Triangulate, Quincy and Fab stories, come from secondary write-ups and not from the book. Check them before you quote them.",
        ],
        "week": [
            "Pick one product or project and read the six patterns beside it.",
            "Name the one that worries you most, and write the warning sign you would expect to see.",
            "Run one small check: talk to a user who is not a supporter.",
            "Write a stop line: the result and the date at which you will decide again.",
        ],
        "links": [
            ("The book's own site", "https://www.whystartupsfail.com/book"),
            ("Stanford eCorner: talk with Tom Eisenmann", "https://stvp.stanford.edu/av/why-startups-fail-entire-talk"),
            ("Reboot: transcript of an interview on closing and recovery", "https://www.reboot.io/wp-content/uploads/2021/06/Edited-Tom-Eisenmann-Transcript.docx.pdf"),
            ("Product Thinking podcast with the author", "https://productinstitute.com/resources/podcast/why-startups-fail-tom-eisenmann"),
            ("Underscore VC: the six patterns", "https://underscore.vc/?p=1389"),
            ("Triangulate: a write-up of the founder's lessons", "https://why-start-ups-fail.com/2023/03/06/case-study-a-date-with-destiny-triangulate-part-3/"),
        ],
    },
}
