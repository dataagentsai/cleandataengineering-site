"""Talk 7: ideas and patterns. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_baby_steps():
    steps = [("One annoyance", "why does this take so long?", "#fff"), ("The same one again", "who else has it?", BLUE),
             ("Many people", "what do they pay today?", LAV), ("A bigger question", "why is it still done like this?", MINT)]
    b = ""
    for i, (name, question, fill) in enumerate(steps):
        x, y = 20 + i * 245, 190 - i * 52
        b += box(x, y, 225, 70, fill, [name, question], 14)
        if i < 3:
            b += arrow(f"M{x + 110},{y - 4} Q{x + 150},{y - 44} {x + 240},{y - 24}")
    b += text(980, 244, "small steps, written down", 16, "end")
    return svg(272, "Four rising steps: notice one annoyance, notice it again and ask who else has it, find many people "
                    "and ask what they pay today, then ask the bigger question of why it is still done this way.", b)


def d_both_sides():
    b = box(330, 10, 340, 48, BUTTER, ["one pattern, two kinds of ending"], 16)
    b += arrow("M330,40 L200,78") + arrow("M670,40 L800,78")
    b += box(40, 82, 320, 44, MINT, ["companies that grew"], 16) + box(640, 82, 320, 44, ROSE, ["companies that shut down"], 16)
    for x in (80, 160, 240, 320):
        b += shape(f"M{x - 20},180 V150 L{x},134 L{x + 20},150 V180 Z", MINT)
    for x in (680, 760, 840, 920):
        b += shape(f"M{x - 20},180 V150 L{x},134 L{x + 20},150 V180 Z", "#fff") + shape(f"M{x - 14},148 L{x + 14},178 M{x + 14},148 L{x - 14},178")
    b += person(500, 112, "flat") + text(500, 226, "\"What was different?\"", 17)
    return svg(240, "A person stands between four companies that grew and four that shut down, all using one pattern, "
                    "and asks what was different.", b)


def d_funnel():
    cards = [("45 companies", "30 top, 15 shut down", "#fff"), ("One row each", "seven columns", BLUE),
             ("5 to 7 patterns", "count both endings", LAV), ("1 pattern to try", "as a question to test", MINT)]
    b = ""
    for i, (name, small, fill) in enumerate(cards):
        h = 150 - i * 30
        b += box(20 + i * 250, 90 - h / 2, 205, h, fill, [name, small], 15)
        if i < 3:
            b += arrow(f"M{228 + i * 250},90 H{266 + i * 250}")
    return svg(180, "A funnel: 45 companies become one table row each, then 5 to 7 patterns with both outcomes counted, "
                    "then one pattern to try.", b)


def d_winners_only():
    b = ""
    for x in (60, 150, 240):
        b += shape(f"M{x},60 h44 q0,40 -22,44 q-22,-4 -22,-44 Z", BUTTER) + shape(f"M{x + 22},104 v18 M{x + 8},122 h28")
    b += shape("M30,124 H320") + person(410, 90)
    b += box(340, 6, 260, 50, "#fff", ["\"All winners did this.", "So it works!\""], 15)
    b += shape("M620,10 V230", dash=True)
    for x in (660, 740, 820, 900):
        b += shape(f"M{x},200 v-46 q24,-30 48,0 v46 Z", "#fff") + text(x + 24, 184, "same", 14)
    b += text(790, 90, "behind the wall:", 16) + text(790, 114, "many did it too, and closed", 16)
    b += text(180, 214, "he only looks here", 16)
    return svg(236, "A person admires a shelf of trophies and says all winners did this, so it works. Behind a wall are "
                    "gravestones of companies that did the same thing.", b)


def d_copy_front():
    b = shape("M60,220 V70 H300 V220", MINT) + shape("M50,70 L180,20 L310,70 Z", MINT)
    b += box(120, 90, 120, 34, "#fff", ["OPEN"], 16) + person(100, 133) + person(260, 133)
    b += text(180, 250, "the company: customers, supply, trust", 15)
    b += shape("M640,220 V70 H880 V220", "#fff") + shape("M630,70 L760,20 L890,70 Z", "#fff")
    b += box(700, 90, 120, 34, BUTTER, ["OPEN"], 16)
    b += shape("M880,90 L950,220 M880,150 L915,155") + person(440, 133)
    b += box(340, 40, 250, 50, "#fff", ["\"Same screens.", "Same company!\""], 15)
    b += text(760, 250, "the copy: a front, held up by a stick", 15)
    return svg(262, "A busy shop with customers stands beside a copy that is only a painted front held up by a stick, "
                    "while its builder says same screens, same company.", b)


def d_label():
    b = person(150, 100) + shape("M172,132 L250,96") + box(250, 66, 70, 44, ROSE, ["stamp"], 14)
    for i, (x, y, t) in enumerate([(380, 40, "a clinic"), (560, 90, "a farm"), (420, 150, "a payroll tool"), (700, 36, "a school bus"), (760, 150, "a bakery")]):
        b += box(x, y, 170, 52, "#fff", [t, "= MARKETPLACE"], 14)
    b += box(20, 14, 270, 46, BUTTER, ["\"Everything is a marketplace!\""], 14)
    return svg(220, "A person holding a stamp marks a clinic, a farm, a payroll tool, a school bus and a bakery all as marketplace.", b)


def d_big_idea():
    b = shape("M180,20 a34,34 0 1 1 -1,0 Z", BUTTER) + shape("M166,86 h28 M170,96 h20")
    b += person(180, 140, "worry") + box(250, 40, 260, 50, "#fff", ["\"I am waiting for", "a big idea.\""], 15)
    b += shape("M520,10 V230", dash=True)
    b += person(620, 100) + box(690, 60, 250, 140, "#fff", ["notebook", "- report takes a day", "- same data typed twice", "- nobody trusts the total"], 14)
    b += text(180, 250, "empty page", 16) + text(780, 230, "three places to start", 16)
    return svg(262, "On the left a person waits under a light bulb with an empty page. On the right a person keeps a notebook "
                    "with three small problems.", b)


TALK = {
    "n": 7, "slug": "ideas-and-patterns", "title": "Ideas and patterns: what YC companies teach us",
    "description": "Collect problems, think in patterns and compare companies that grew with ones that shut down, using a 45 company study.",
    "lede": "A big idea rarely arrives in one piece. It grows from small problems that somebody wrote down and kept asking about. Studying companies helps us see patterns, as long as we look at the ones that closed as well as the ones that grew.",
    "sections": [
        {"h": "Message 1: collect problems and ask bigger questions", "draw": d_baby_steps, "cap": "Baby steps to a big idea.", "paras": [
            "Keep a problem list. Each time something is slow, copied by hand, checked twice or argued about, write one line: who, what happened and what it cost.",
            "Then ask one question larger than the last. Who else has this? What do they do today? Why has nobody fixed it? What would have to be true for a fix to exist now?"]},
        {"h": "Message 2: think in patterns", "paras": [
            "A pattern is a move that shows up in more than one company. Seeing it lets you carry an idea from one field to another.",
            "The list below is a starting point of our own. We have not verified it as a complete or proven set. Rename, merge or drop patterns as your study shows you something better."],
         "table": (["Starter pattern (unverified)", "In plain words", "Ask in your own work"], [
             ["Replace manual work", "Software does a task people do by hand", "What do we copy or retype every week?"],
             ["Marketplace", "Bring buyers and sellers together", "Who spends days finding the other side?"],
             ["Make the hard part simple", "Hide a difficult job behind an easy step", "What can only one expert do today?"],
             ["Built for one industry", "Fit one trade closely instead of everyone", "Which trade bends a general tool to fit?"],
             ["Unbundle", "Take one part of a big product and do it well", "Which one screen does everyone open?"],
             ["Proven elsewhere", "Bring something that works in one market to another", "What works there that is missing here, and why?"],
             ["Cheaper and simpler", "Serve people for whom today's product is too much", "Who has given up because of price or effort?"]])},
        {"h": "Message 3: compare both endings, never only winners", "draw": d_both_sides, "cap": "A pattern that appears on both sides does not explain the difference.", "paras": [
            "If every company you study succeeded, you cannot tell which of their habits mattered. Companies that closed may have had the same habits. Looking only at survivors is called survivorship bias."]},
        {"h": "The speaker's assignment: study 45 companies", "paras": [
            "Open the Y Combinator company directory at https://www.ycombinator.com/companies. Choose 30 companies that you would call top performers and 15 that have shut down. Write down how you chose them.",
            "For each one, fill in one row. Check the status and the facts on the company's own pages or on reporting you trust, and note the source. Where you cannot find an answer, write \"unknown\". Do not guess why a company closed.",
            "Group the rows into 5 to 7 patterns. For each pattern, count how many grew and how many shut down. Finish with one pattern your team could apply, written as a question you can test.",
            "Say this aloud in the talk: 45 hand-picked companies show possibilities, not odds. You chose them, the sample is small, and the share that shut down in your table says nothing about the share in real life."],
         "table": (["Column", "What to write"], [
             ["Company", "Name"], ["Who has the pain", "A person or a role, not a market"], ["The pain", "One sentence"],
             ["Solution", "One sentence"], ["How it earns", "Who pays, and for what. \"Unknown\" is allowed"],
             ["Pattern", "One main pattern"], ["Status", "Still running, acquired or shut down, with your source"]])},
    ],
    "steps_title": "From 45 companies to one idea",
    "steps": ["Write your rule for choosing companies before you choose them.", "Fill one row for each company, with sources.",
              "Group the rows into 5 to 7 patterns.", "Count both endings for every pattern.",
              "Pick one pattern and write it as a question about a real person's problem."],
    "steps_draw": (d_funnel, "Narrow down slowly, and keep the failures in the table."),
    "example": [("A row", "A made-up company, \"FieldNote\": site supervisors retype paper inspection forms at night."),
                ("The pattern", "Replace manual work."),
                ("Both endings", "In the made-up table, 6 companies in this pattern grew and 4 shut down."),
                ("The better question", "Among those 4, did anyone have to change how they worked before they saw any benefit?"),
                ("Our idea", "Which report do we rebuild by hand each Monday, and who would notice if it built itself?")],
    "traps": [("Only the winners", d_winners_only, "A habit shared by winners may be shared by losers too.", "Put the shut-down companies in the same table."),
              ("Copying the front", d_copy_front, "Screens are easy to copy. The reasons people came are not on the screen.", "Write down who pays, why now and what made them trust it."),
              ("One label for everything", d_label, "A favourite pattern starts to appear everywhere.", "Let a second person label ten rows and compare."),
              ("Waiting for the big idea", d_big_idea, "An empty page gives you nothing to improve.", "Write one small problem a day for a week.")],
    "action": "Write down three problems you saw this week. For each, name who has it and ask one bigger question about it.",
    "plan": [("2", "Ask each person for one small thing that annoyed them this week"), ("2", "Baby steps: problem list and bigger questions"),
             ("5", "Your study: the patterns, the counts of both endings and two company rows"), ("3", "The traps, and why 45 companies are not odds"),
             ("2", "One pattern to apply and the action")],
    "free": [("Y Combinator company directory", "https://www.ycombinator.com/companies"),
             ("Paul Graham: How to Get Startup Ideas", "https://paulgraham.com/startupideas.html"),
             ("Knowledge at Wharton: Peter Thiel's notes on startups", "https://knowledge.wharton.upenn.edu/article/peter-thiels-notes-on-startups/"),
             ("TechCrunch: interview with Ali Tamaseb on his startup data", "https://techcrunch.com/2021/05/18/super_founders/")],
}

BOOKS = {
    "zero-to-one": {
        "title": "Zero to One",
        "author": "Peter Thiel with Blake Masters",
        "one": "Make something new instead of one more copy, and build it so that you can keep some of the value you create.",
        "why": [
            "The book grew out of a startup class that Peter Thiel taught at Stanford in spring 2012. Blake Masters, a student, published his notes, they were widely read, and the two turned them into a short book in 2014. Thiel had co-founded PayPal and Palantir and had invested early in Facebook.",
            "Its starting point is a simple split. Going from 1 to n means making more of something that already works: another delivery app, another dashboard tool. Going from 0 to 1 means doing something that was not being done. The first is easier to plan because there is an example to follow. The second has no example, so you have to think for yourself.",
            "For an ideas talk, this is useful because it changes the question. Instead of asking \"what are others building that we could build too?\", it asks \"what do we see that others do not?\" You do not need to agree with all of Thiel's answers to gain from the question. Several of them are strongly stated and have been disputed, and this summary says where.",
        ],
        "ideas": [
            ("New is different from more", [
                "Copying what works spreads existing knowledge. Creating something new adds to it. Thiel argues that the next great founder will not repeat what the last great founder built, so studying a winner in order to copy it misses the lesson.",
                "In a data team, the 1 to n version is moving the same reports to a newer tool. The 0 to 1 version is making possible a decision that nobody could make before, such as seeing a shortage before it happens. Both can be worth doing. It helps to know which one you are doing."]),
            ("Creating value and keeping it are two different problems", [
                "A business can be very useful to the world and still earn almost nothing. In his lecture, Thiel puts it as two separate numbers: how much value you create, and what share of it you keep. A large first number does not promise a large second one.",
                "This explains why a popular product can still be a weak business. In a data team, the same split appears inside the company: a pipeline can save another department many hours while the team that built it gets no budget to maintain it. Ask who benefits, who pays and whether they are the same people."]),
            ("Competition can trap you", [
                "Thiel's most famous claim is that founders should aim for something like a monopoly: being so clearly different that no close substitute exists. Where many firms sell nearly the same thing, price falls until little profit is left. He also argues that watching rivals closely pulls you towards copying them.",
                "He separates two kinds of monopoly. One only collects a toll from a position it already holds. The other creates something people did not have and is rewarded for a while. He defends the second kind.",
                "Our note: a monopoly can also harm customers, and many countries have laws about it. For a team, the safer reading is this: find something you can do clearly better for a particular group, so that you are not competing on price alone."]),
            ("Start with a small market that you can win", [
                "It sounds modest, and it is deliberate. A small group with a sharp need can be reached, served well and learned from. A huge market with many sellers swallows a newcomer. After winning the first group, move to the next group beside it.",
                "Facebook began with students at one university, then other universities, then everyone. Thiel's own example is PayPal, which first went after the busiest sellers on eBay. In a data team, release a tool to the one group that needs it badly, not to the whole company on the first day."]),
            ("Be much better, not a little better", [
                "Thiel suggests that a new technology should be about ten times better than the next best choice on something that matters. A small improvement is easy to ignore, because changing has a cost: learning, moving data, breaking habits.",
                "Besides strong technology, he names other things that help a position last: network effects, where each new user makes the product more useful to the others; economies of scale, where cost per customer falls as you grow; and brand.",
                "Ten times is a rule of thumb and not a measured law. Still, it is a good check. If a new internal tool saves five minutes a week and asks people to learn a new screen, expect them to keep the old way."]),
            ("Aim to be the last mover", [
                "Being first is often praised. Thiel argues that what counts is being the one who still holds the market years later. Value in a young company mostly comes from money it will earn far in the future, so durability matters more than speed of arrival.",
                "For a team, the matching question is: will this still be used in three years, and what would replace it? A quick first version that nobody can maintain wins the start and loses the rest."]),
            ("Look for secrets", [
                "A secret, in the book's sense, is an important truth that few people have noticed or accept. Thiel's well-known interview question asks what important truth very few people agree with you on. He argues that many people have stopped looking, because they assume everything worth finding has been found.",
                "Secrets are usually not grand. Our example, made up: everyone believes warehouse staff will not enter data, but they would if the screen needed one tap. A secret is a belief you can test, and it may turn out to be wrong."]),
            ("Plan with a definite view", [
                "Thiel contrasts two kinds of optimism. A definite optimist has a picture of what should be built and a plan to build it. An indefinite optimist expects things to improve but does not say how, and so keeps options open and builds little. He prefers the first, and warns against treating success as only luck.",
                "This sits uneasily with the popular advice to test small and change often. Our reading is that you can have both: a clear picture of where you are going, and cheap tests of whether the next step is right."]),
            ("Selling and teams are part of the product", [
                "The book asks whether you can deliver the product to people, not only make it. A good product with no route to its users still fails. It also stresses the start of a company: who the founders are, how well they know each other, and how ownership and roles are divided. Mistakes made then are hard to repair.",
                "In the Wharton interview, Thiel says that strong teams often come from people who have worked together for a long time. In a data team, plan how people will find, learn and trust a data product before you call it done."]),
            ("Seven questions for any business", [
                "The book gathers much of its thinking into seven questions. Engineering: is the technology a real step forward? Timing: why now? Monopoly: are you starting with a big share of a small market? People: is this the right team? Distribution: can you deliver it? Durability: will the position hold in 10 and 20 years? Secret: do you see something others do not?",
                "Thiel uses them to explain the wave of clean energy companies that failed, arguing that many could not answer several of them."]),
        ],
        "stories": [
            ("The first customers nobody wanted", [
                "In his Stanford lecture, Thiel says that PayPal started with about 20,000 of eBay's busiest sellers, a group many people did not find attractive. It was small enough to reach and had a real pain: paying by cheque could take 7 to 10 days. PayPal reached something like a quarter or more of that group within a few months. These are Thiel's own figures about his own company."]),
            ("Airlines and a search engine", [
                "To show the gap between creating and keeping value, Thiel compares them. In 2012, he says, American airlines had about 195 billion dollars of domestic revenue, while Google had a little over 50 billion. Yet Google kept a far larger share as profit and was valued far higher than the airlines together. Flying people is very useful. Competing airlines pass most of that value to passengers.",
                "Notice what the story does not show: that the airlines' customers were worse off. They may be the ones who gained."]),
            ("Why so many clean energy firms closed", [
                "The book looks back at a rush of investment in clean energy that ended with many companies closing. Thiel's explanation is that a large and worthy market was not enough: many firms were only slightly better, entered crowded fields, or had no good route to customers. He contrasts them with Tesla, which he presents as answering the seven questions well.",
                "This is the part of the book that looks at failure. Treat it as one reading. Prices, government policy and foreign competition also changed in those years."]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("What are others building?", "What problem do we see that others pass by?"),
            ("How big is the market?", "Which small group needs this badly, and can we reach them?"),
            ("Is ours a bit better?", "Is it so much better that someone will change their habit?"),
            ("How fast can we launch?", "Will people still use it in three years?"),
            ("Is it useful?", "Who gains, who pays, and who keeps it running?"),
        ],
        "limits": [
            "Much of the argument comes from companies that succeeded, several of them linked to the author. Reviewers have called this survivorship bias: we do not see the firms that aimed for a monopoly, held a secret and still failed.",
            "Publishers Weekly found the book too abstract to help would-be founders much. Timothy B. Lee, writing in Vox, said it has some good advice but presents it as more contrary to common opinion than it is, gives little concrete guidance and makes some doubtful claims.",
            "The case for monopoly is disputed. A review published by the Cato Institute argues that whether a firm is a monopoly depends on how you draw the market. Other critics note that dominance can reduce the pressure to improve.",
            "A review in MIT Technology Review grants that the book pushes founders to think originally, and argues that it undervalues steady improvement, public research and large institutions.",
            "The book was published in 2014. Its company examples and market descriptions have aged.",
            "Do not turn it into a rule that competition proves an idea is bad. Paul Graham's essay on startup ideas takes a different view: competitors are rarely fatal if some users need what you make urgently.",
        ],
        "week": [
            "Write one thing you believe about your users or your work that most colleagues would doubt.",
            "Name the cheapest way to find out whether it is true.",
            "Pick one thing you are building and name the smallest group that needs it badly.",
            "Answer the seven questions for it, writing \"we do not know\" where that is the truth.",
        ],
        "links": [
            ("The publisher's page", "https://www.penguinrandomhouse.com/books/234730/zero-to-one-by-peter-thiel-with-blake-masters/"),
            ("Knowledge at Wharton: interview with Peter Thiel", "https://knowledge.wharton.upenn.edu/article/peter-thiels-notes-on-startups/"),
            ("Transcript of Thiel's lecture, Competition is for Losers", "https://rosetta.to/u/ycrootaccess/lecture-5-competition-is-for-losers-peter-thiel"),
            ("A long, critical reader's review", "https://slatestarcodex.com/2019/01/31/book-review-zero-to-one/"),
            ("MIT Technology Review: a critical review", "https://www.technologyreview.com/2014/10/08/111242/the-contrarians-guide-to-changing-the-world/"),
        ],
    },
    "super-founders": {
        "title": "Super Founders",
        "author": "Ali Tamaseb",
        "one": "A comparison of billion-dollar startups with other funded startups, which questions many popular beliefs about who succeeds.",
        "why": [
            "Most of what we hear about successful founders comes from a few famous stories: the young dropout, the lone visionary, the brand new market. Ali Tamaseb, an investor at the venture firm DCVC, set out to count instead of tell. His book appeared in 2021.",
            "He studied more than 200 American startups, founded between 2005 and 2018, that reached a valuation of 1 billion dollars. People in the industry call these \"unicorns\". He recorded 65 things about each one, such as the founders' ages and past work, the number of competitors at the start and the money raised. By his account this took about four years of evenings and weekends, using archived web pages, public profiles and phone calls.",
            "The important part is that he did the same for a comparison group: startups from the same period that had raised at least about 3 million dollars of venture money and did not reach 1 billion. Without that group, you could notice that many winners had two founders and think it mattered, without seeing that the others did too.",
            "This is why the book belongs in a talk about patterns. It shows the habit we want: before believing a pattern, ask how often it appears among those who did not make it.",
        ],
        "ideas": [
            ("Always ask for the comparison group", [
                "A trait found in winners means little on its own. It matters only if winners have it noticeably more, or less, often than others. Tamaseb says he wrote down what he would measure before analysing anything, which makes it harder to pick out only the pleasing results.",
                "In a data team, this is the habit of keeping a baseline. If a new process was used on every project that went well, check how many projects that went badly used it too."]),
            ("Age and school tell less than the stories suggest", [
                "The median age of the chief executive at founding was 34, with founders ranging from late teens to their sixties. The young dropout exists but is rare; founders with a doctorate were more common than dropouts.",
                "About a third of unicorn founders went to one of the ten highest ranked universities, and about as many went to universities outside the top 100. Among schools that produced several founders in his data, the Indian Institutes of Technology appear alongside American ones. The comparison group also had a wide mix of education."]),
            ("Industry experience is often not required", [
                "Many founders built companies in fields where they had not worked. The sources give different shares, depending on the kind of company and how experience is counted, so we will not give one number. The clear exception is health and biotechnology, where one reviewer reports that about three quarters of founders had relevant experience.",
                "For a team, outsiders can see what insiders have stopped noticing, but they need someone who knows the field. Our advice is to pair the two."]),
            ("Having built something before helps most", [
                "This is the finding behind the title. As a reviewer reports it, about 60 per cent of unicorn founders had started a company before, against about 40 per cent in the comparison group. Counting those whose earlier company did reasonably well, meaning roughly a 10 million dollar sale or revenue, the figures were about 42 per cent against 10 per cent. Tamaseb calls these people super founders.",
                "Earlier attempts did not all succeed, and many lost money. He also reports that successful founders had often built or hacked something before, including side projects and non-profit work.",
                "In a data team, the useful reading is that building and shipping small things is practice. Be careful with the stronger reading: founders with a past success may also find it easier to raise money and hire, so the finding does not show that practice alone made the difference."]),
            ("The shape of the founding team matters less than we think", [
                "Founders are often told that they need a partner, or that the chief executive must be an engineer. About one unicorn in five had a single founder, and Tamaseb reports about the same share in the comparison group. The number of co-founders did not separate the two.",
                "Technical and non-technical chief executives appeared in nearly equal numbers. By his account, many successful solo founders had started a company before, so they were not beginners working alone.",
                "In a data team, this is a reason to judge a small group by what it can do, not by whether it matches a template. A missing skill still has to be found somewhere. The finding only says that there is no single required line-up."]),
            ("Competitors are normal", [
                "Only about 15 per cent of the billion-dollar companies had no competitor when they started. More than half faced large, established firms, and in his data that was a good sign. Facing slow, big companies went better than entering a space already crowded with well funded startups.",
                "Being first was also not needed. Fewer than three in ten were first movers. Companies fighting for a share of a large existing market became, on average, bigger than those that had to create a market.",
                "For a team, \"someone already does this\" should start a question, not end the talk. What do their users still complain about?"]),
            ("Painkillers more often than vitamins, but both", [
                "A painkiller solves a problem that hurts now. A vitamin is something nice to have. In an interview Tamaseb puts the split at about seven unicorns in ten for painkillers, and says painkillers were more likely to reach that size.",
                "The rest were vitamins that succeeded, often through habit, community or brand. So the word vitamin should not end a discussion. It should raise the question of why people would come back."]),
            ("Ideas are often searched for and changed", [
                "The popular story is that a founder suffers a problem and a company follows. Tamaseb found many who did not have the problem themselves. Some chose a field or a trend first and then spent months looking for a problem inside it. Many changed their idea along the way.",
                "He also warns that origin stories get tidied up later, so that a search looks like a vision. When you study companies, treat the story on the website as one account and look for what was said at the time.",
                "In a data team, you can search on purpose: spend a week with one department, list what slows them, and choose from the list."]),
            ("Money, timing and where it comes from", [
                "Unicorns raised larger early rounds than the comparison group, and did so faster. Around nine in ten were backed by venture capital. This may be cause or effect: investors may simply give more to companies already doing well.",
                "On timing, he found no formula. Many successes did line up with an outside change, such as a new rule, or phones gaining front cameras and location data. A good question for any idea is what has changed recently that makes it possible now.",
                "Fewer than 15 per cent of the billion-dollar companies went through an accelerator, which is a short programme that gives young startups money and advice."]),
        ],
        "stories": [
            ("A long road to cancer software", [
                "Flatiron Health is one of the examples Tamaseb tells. Its founders had earlier ventures, including a pizza delivery business at college and an advertising technology company bought by Google. Flatiron began with health insurance, moved to helping with second opinions, and then settled on software for cancer treatment centres. About two years in, they saw that the real value lay in the data about how treatments worked in everyday practice.",
                "One reviewer, David Shaywitz, adds a caution: the neat tale of fresh outsiders leaves out how much the company owed to a medical expert who joined later. Even a book against tidy stories can contain one."]),
            ("A shop with a delivery problem", [
                "By Tamaseb's account, DoorDash's founders were students who went round asking small businesses in Palo Alto about their difficulties. A shop selling macarons described its trouble with delivery orders, and that helped start the idea. He notes that a warmer family origin story told later does not match what the early record shows as the starting point."]),
            ("Entering late against giants", [
                "Zoom came into video meetings when large companies such as Cisco and Microsoft already sold such tools, and still reached a billion-dollar valuation about six years after it was founded. Tamaseb uses it to question the belief that a crowded market is closed. It does not tell us that entering a crowded market is safe."]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("Did successful teams do this?", "Did they do it more often than the ones that did not succeed?"),
            ("Does someone already sell this?", "What do their users still struggle with?"),
            ("Is it only a nice-to-have?", "Why would someone come back to it next week?"),
            ("Do we have the perfect background?", "What have we built before, and who knows this field?"),
            ("Is this our original idea?", "What did we learn since the first version that should change it?"),
        ],
        "limits": [
            "Valuation is not success in every sense. A billion-dollar price is what investors agreed to pay at one moment. It is not profit, and some companies later lose that value. The author himself says it is not the only or best measure.",
            "The comparison group is other venture funded startups, not all businesses and not only failed ones. Findings should not be stretched to small firms, self funded firms or products inside a company.",
            "The data covers American companies from one period, much of it with easy money. Other countries and later years may differ.",
            "A difference between groups is not proof of cause. Larger funding rounds and past success may be results as much as causes.",
            "Much of the data was gathered and judged by hand. A reviewer reports that Tamaseb says the study does not have the rigour of academic research.",
            "The author is an investor and has an interest in how founders and investments are judged. We found no detailed independent check of his methods, and his figures here come from interviews, reviews and publisher pages. One of those is a machine-made transcript, so check numbers in the book before quoting them.",
            "Kirkus Reviews judged the book well, and noted that it reads somewhat like a textbook and that companies of this size are rare.",
        ],
        "week": [
            "Write down one belief your team has about what makes a project succeed.",
            "List three recent cases that went well and three that did not.",
            "Check how often the belief was true in each group. Remember that six cases cannot prove anything.",
            "Change one question you ask about new ideas, using the table above.",
        ],
        "links": [
            ("The publisher's page", "https://www.hachettebookgroup.com/titles/ali-tamaseb/super-founders/9781541768413/"),
            ("TechCrunch: interview with the author", "https://techcrunch.com/2021/05/18/super_founders/"),
            ("The Full Ratchet: podcast with the author", "https://fullratchet.net/289-data-on-the-key-traits-of-billion-dollar-startups-with-the-author-of-super-founders-what-data-reveals-about-billion-dollar-startups-ali-tamaseb/"),
            ("Timmerman Report: a thoughtful review", "https://timmermanreport.com/2021/04/liberating-founders-and-investors-from-narrative-bias/"),
            ("Fortune: what it takes to be a unicorn founder", "https://fortune.com/2021/05/07/what-does-it-really-take-to-be-a-unicorn-founder/amp/"),
        ],
    },
}
