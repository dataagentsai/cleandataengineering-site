"""Talk 12: effective communicator. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_tune():
    b = person(170, 100) + box(30, 10, 280, 60, BUTTER, ["thinking: a whole song,", "with words and music"], 15)
    b += shape("M300,160 H700") + text(500, 140, "tap . . tap tap . . tap", 18)
    b += person(830, 100, "worry") + box(700, 10, 270, 60, "#fff", ["hearing:", "just some knocking"], 15)
    b += text(500, 224, "what you know does not travel with what you say", 17)
    return svg(238, "One person taps on a table while hearing a whole song in their head. The listener hears only knocking.", b)


def d_pyramid():
    b = box(300, 16, 400, 56, MINT, ["The answer, in one sentence"], 18)
    for i, t in enumerate(["Reason 1", "Reason 2", "Reason 3"]):
        x = 130 + i * 260
        b += box(x, 116, 220, 52, BLUE, [t], 17)
        b += arrow(f"M{x + 110},114 L{440 + i * 60},76")
        b += box(x, 206, 220, 52, "#fff", ["facts and examples"], 15)
        b += arrow(f"M{x + 110},204 L{x + 110},172")
    return svg(272, "A pyramid: the answer at the top, three reasons under it, and facts and examples under each reason.", b)


def d_concrete():
    b = box(20, 26, 400, 90, ROSE, ["\"We should improve", "data quality.\""], 17)
    b += arrow("M430,70 H560") + text(495, 56, "make it", 15) + text(495, 96, "seen", 15)
    b += box(570, 26, 410, 90, MINT, ["\"Last Tuesday 300 orders had no", "city, so vans left late.\""], 16)
    b += text(500, 150, "an example made up for this page", 14)
    return svg(164, "The vague sentence we should improve data quality becomes a concrete one: last Tuesday 300 orders had no city, so vans left late.", b)


def d_story():
    cards = [("Situation", "what we all know", BUTTER), ("Complication", "what changed", ROSE),
             ("Question", "what we must decide", LAV), ("Answer", "what I propose", MINT)]
    b = ""
    for i, (n, q, fill) in enumerate(cards):
        x = 20 + i * 250
        b += box(x, 20, 210, 80, fill, [n, q], 16)
        if i < 3:
            b += arrow(f"M{x + 212},60 L{x + 246},60")
    return svg(120, "A short opening in four parts: situation, complication, question and answer.", b)


def d_jargon():
    b = person(180, 90) + box(20, 8, 410, 52, BUTTER, ["\"The upstream CDC broke our SCD2 merge.\""], 15)
    b += person(780, 90, "worry") + box(640, 8, 330, 52, "#fff", ["\"So... is my number wrong?\""], 15)
    for row in range(5):
        y = 70 + row * 26
        for x in ((420, 500) if row % 2 == 0 else (420, 460, 540)):
            w = 80 if row % 2 == 0 else (40 if x in (420, 540) else 80)
            b += shape(f"M{x},{y} h{w} v26 h-{w} Z", ROSE)
    b += text(500, 222, "a wall made of short words", 17)
    return svg(234, "A speaker says the upstream CDC broke our SCD2 merge. Behind a wall of jargon the listener asks whether their number is wrong.", b)


def d_maze():
    b = person(90, 90) + box(20, 8, 330, 48, BUTTER, ["\"So, first, some background...\""], 15)
    b += shape("M140,170 H300 V110 H420 V190 H540 V90 H660 V170 H780", dash=True)
    b += box(790, 146, 190, 48, MINT, ["the point"], 17)
    b += person(880, 28, "flat") + box(520, 8, 300, 48, "#fff", ["\"Sorry, I have to go.\""], 15) + arrow("M915,72 H980")
    b += text(450, 224, "slide 14 of 15", 16)
    return svg(238, "A speaker starts with background and takes a long winding path to the point, while the listener says they have to go before it arrives.", b)


def d_juggle():
    b = person(250, 100) + box(20, 20, 150, 54, BUTTER, ["\"Catch all", "ten!\""], 16)
    for x, y in [(380, 40), (440, 80), (500, 30), (540, 100), (590, 50), (480, 130), (620, 130), (400, 120), (560, 165), (660, 90)]:
        b += f'<circle cx="{x}" cy="{y}" r="13" fill="{BLUE}" stroke="#111" stroke-width="1.8"/>'
    b += arrow("M290,120 L360,90")
    b += person(800, 100, "worry") + text(800, 214, "catches none", 17)
    b += shape("M20,230 H980")
    return svg(244, "A speaker throws ten balls at once at a listener, who catches none of them.", b)


def d_wall():
    b = shape("M330,20 H700 V180 H330 Z", "#fff")
    for i, row in enumerate(["p50 41  p95 220  err 0.7%", "rows 18.2M  lag 14 min", "cost +12%  retries 311", "SLA 97.4  tickets 26"]):
        b += text(515, 52 + i * 36, row, 17)
    b += person(150, 90) + box(20, 8, 220, 48, BUTTER, ["\"As you can see...\""], 15)
    b += person(860, 90, "worry") + box(740, 8, 220, 48, "#fff", ["\"See what?\""], 16)
    b += text(515, 214, "every number, no meaning", 17)
    return svg(228, "A screen full of numbers. The speaker says as you can see, and the listener asks see what.", b)


TALK = {
    "n": 12, "slug": "effective-communicator", "title": "Effective communicator",
    "description": "Say the answer first, make it concrete and tell a true story, so that people understand, remember and can act.",
    "lede": "Good work that cannot be explained often goes unused. Clear communication is not about fine words. It is knowing your point, saying it early, giving the listener something to picture, and checking what they heard.",
    "sections": [
        {"h": "The tune in your head", "draw": d_tune, "cap": "Chip and Dan Heath call this the curse of knowledge.", "paras": [
            "Once you know something, it is hard to imagine not knowing it. In one experiment, people tapped the rhythm of well-known songs. The tappers expected listeners to name about half. Listeners named 3 of 120."]},
        {"h": "Message 1: say the answer first", "draw": d_pyramid, "cap": "The shape taught by Barbara Minto.", "paras": [
            "Start with the answer, the decision or the request. Then give a few reasons that do not overlap, and put details under each. A busy listener can stop at any level and still have the point."]},
        {"h": "Message 2: make it concrete", "draw": d_concrete, "cap": "A listener can picture the second sentence.", "bullets": [
            "Name a person, a day, a screen or a number that the listener can picture.",
            "Replace a short form or a technical term, or explain it the first time.",
            "Give one number and say what it means. Put the rest in an appendix."]},
        {"h": "Message 3: tell it as a story, and say it clearly", "paras": [
            "A story is someone trying to do something, something getting in the way, and what happened. Use true ones. If you make up an example, say so."],
         "bullets": [
             "One idea in each sentence.",
             "Pause after the main point, and let it land.",
             "Slow down for names and numbers. A clear accent is fine; speed and mumbling are what hide words.",
             "Finish by saying what you need from the listener."]},
    ],
    "steps_title": "Five steps before you speak or write",
    "steps": ["Who is listening, and what do they already know?",
              "What one sentence should they remember?",
              "What do you want them to do?",
              "Which two or three reasons support it, and which example shows it?",
              "Say it aloud to someone outside the work, and ask them to say it back."],
    "steps_draw": (d_story, "An opening that leads the listener to your answer. It comes from Minto's method."),
    "example": [("Before", "A long message that begins with the history of a pipeline."),
                ("Answer first", "\"Please approve one extra day. The sales report would be wrong if we release on Monday.\""),
                ("Reasons", "Some orders are counted twice; the fix is ready; testing it needs one day."),
                ("Concrete", "\"An order paid in two parts appears as two orders.\""),
                ("The ask", "\"Can you reply yes or no by 3 p.m. today?\"")],
    "traps": [("The wall of short words", d_jargon, "Terms that save you time can shut the listener out.", "Use their words, and explain yours."),
              ("The long road to the point", d_maze, "Telling it in the order you discovered it makes the listener wait.", "Move the conclusion to the first line."),
              ("Ten points at once", d_juggle, "Everything cannot be the main thing.", "Choose one point and three supports."),
              ("The wall of numbers", d_wall, "Data does not explain itself.", "Give the meaning first, then the one number that shows it.")],
    "action": "Take the next important message you write. Put the answer and your request in the first two lines, and add one concrete example.",
    "plan": [("3", "Tap a well-known song on the table and let people guess"), ("3", "Answer first, with the pyramid picture"),
             ("4", "Concrete words, stories and clear speech"), ("2", "The traps"), ("2", "Each person says one current task in a single sentence"), ("1", "The one action")],
    "free": [("Stanford Magazine on Chip Heath's work", "https://stanfordmag.org/contents/getting-attention"),
             ("Barbara Minto's own site", "https://barbaraminto.com/"),
             ("Will Larson: notes on the Pyramid Principle for engineers", "https://lethain.com/pyramid-principle/")],
}

BOOKS = {
    "made-to-stick": {
        "title": "Made to Stick",
        "author": "Chip Heath and Dan Heath",
        "one": "Why some ideas are understood and remembered, and others, even good ones, are forgotten.",
        "why": [
            "A false rumour can travel across the world while an important safety rule is forgotten by the next morning. The Heath brothers wanted to know why. Chip, a professor at Stanford, had studied urban legends, rumours, proverbs and jokes. Dan came from work in education and had watched how good teachers made lessons last.",
            "They concluded that ideas which stick often share six traits: they are simple, unexpected, concrete, credible, emotional, and carried by stories. In English the first letters nearly spell the word success, which the authors write as SUCCESs.",
            "The traits are tools, not a score. An idea does not need all six. The book's hopeful claim is that stickiness can be worked on: you do not have to be a born speaker. For a software and data team, whose work is often invisible, that matters. A risk that nobody remembers is a risk that nobody fixes.",
        ],
        "ideas": [
            ("The curse of knowledge", [
                "This is the problem behind the others. Once you know something, you cannot easily remember what it was like not to know it. Words that feel plain to you are empty to someone else, and you cannot feel the gap from inside.",
                "Experts are most at risk. A detail that is a clear sign of a pattern to you is just a detail to others, so you jump to the pattern and speak in general terms. You cannot unlearn what you know. You can only translate it, and the six traits are ways to translate.",
                "In a data team, \"the join fans out\" is a full picture to one person and noise to the person who uses the report. Try your explanation on someone outside the work and listen to what they say back.",
            ]),
            ("Simple: find the core", [
                "Simple does not mean short or childish. It means choosing the most important thing and being willing to push good, true, useful points into second place. This is hard because the others are not wrong.",
                "The authors borrow a military idea called commander's intent: a plain statement of what the operation is meant to achieve. Detailed plans break when events change. People who know the aim can still choose well.",
                "They also recommend building on what people already know. A pomelo, one of their illustrations, is roughly a very large grapefruit. A film studio can pitch a new story by comparing it with a known one. In a data team, \"a feature store is a shared pantry for model inputs\" gives a listener a place to start, as long as you then say where the comparison stops.",
            ]),
            ("Unexpected: get attention, then keep it", [
                "People stop noticing what they can predict. To get attention, break the pattern they expect. But surprise that has nothing to do with your point is only a trick: they remember the trick and lose the message. Find what is surprising inside your message itself.",
                "To keep attention, use curiosity. The authors describe it as a gap between what we know and what we want to know. Open the gap before you fill it. \"One table caused most of last month's failures\" makes people want to know which.",
                "Note a difference with answer-first writing, which this talk also teaches. Our view is that a decision-maker should get the answer at once, while a teaching session can hold a question open a little longer. Choose by what the listener needs.",
            ]),
            ("Concrete: something the senses can catch", [
                "A concrete idea is one you can see, hear or touch, at least in imagination. \"Faster\" is abstract. \"The page loads before you can put your cup down\" is concrete. People remember a word like bicycle more easily than a word like justice.",
                "Concrete language also helps people work together, because they picture the same thing. A team can agree on \"improve the customer experience\" and each mean something different. It is much harder to disagree silently about \"a customer can see where the parcel is without calling us\".",
                "In a data team, bring one real row, one real screen or one real person's morning. Show the actual duplicate record before the chart about duplicate rates.",
            ]),
            ("Credible: give a reason to believe", [
                "People believe experts and people they trust. When you do not have that, the message has to carry its own proof. Sometimes the best source is not an authority at all but someone who has lived through the problem.",
                "Specific, relevant detail helps. So does putting a number on a human scale, so that the listener feels the size of it. The aim of a number is usually to show a relationship, such as how much bigger one thing is than another, and not to be memorised.",
                "The authors also describe the Sinatra test, named after a song line about succeeding anywhere if you succeed in one hard place: a single example so demanding that it settles the question. Another tool is a claim the audience can check for themselves.",
                "Be careful: detail makes false stories believable too. In a data team, say how the number was measured, and invite the listener to run the query.",
            ]),
            ("Emotional: make someone care", [
                "Understanding and believing are not yet caring. People act when something matters to them. This is not a licence to manipulate. It is a reminder to connect the idea to what the listener already values.",
                "The authors offer several routes. Show one person rather than a crowd. Link the idea to something people already care about. Say plainly what is in it for them. Or appeal to who they are: what does someone like me do in a situation like this?",
                "They warn that words lose force through overuse. In a data team, \"critical\" on every ticket soon means nothing. \"Priya in finance rebuilds this sheet by hand every Friday evening\" (a made-up example) may move a team more than \"manual effort is high\".",
            ]),
            ("Stories: practice for action", [
                "A story shows how someone behaved when something happened. The listener runs through it in their own mind, a little like a flight simulator, and is better prepared when something similar occurs.",
                "The authors describe three common shapes. In a challenge story, someone overcomes a hard obstacle. In a connection story, people bridge a gap between them. In a creativity story, someone solves an old problem in a new way.",
                "They advise looking for stories more than inventing them. Good ones are already happening around you; the skill is noticing which of them carries your point. In a data team, keep a short note of each incident: who noticed, what they saw, what they tried and what worked. Those notes teach new members better than a list of rules.",
            ]),
            ("Putting the traits to work", [
                "Use the traits as questions about a draft. What is the one core point? What would the listener not expect? What can they picture? Why should they believe it? Why should they care? Who did what, and what happened? You will rarely have a strong answer to all six, and you do not need one.",
                "A made-up example. A team wants others to stop sending dates as free text. The first draft says that date formats should be standardised. A stronger one shows two real-looking rows, one meaning 4 May and one meaning 5 April but written the same way, says that a payment went out on the wrong day, and asks each sender to use one format from Monday. It is longer by two lines and much harder to ignore.",
            ]),
        ],
        "stories": [
            ("Tappers and listeners", [
                "In an experiment by Elizabeth Newton at Stanford, one person tapped the rhythm of a well-known song on a table and another tried to name it. Tappers expected the listener to succeed about half the time. Listeners named 3 songs out of 120.",
                "While tapping, the tapper hears the tune. The listener hears separate knocks. It is hard for the tapper not to feel that the listener is being slow. Every expert is sometimes the tapper.",
            ]),
            ("The popcorn that outweighed three meals", [
                "A health group in the United States, the Center for Science in the Public Interest, found that cinema popcorn cooked in coconut oil was very high in saturated fat. A figure in grams would have meant little to most people.",
                "In 1992 they said that a medium buttered popcorn had more saturated fat than a bacon and eggs breakfast, a Big Mac and fries, and a steak dinner combined. Newspapers and television picked it up, and cinema chains later stopped using the oil. The fact did not change. It became something people could see.",
            ]),
            ("A salad and a low fare", [
                "Southwest Airlines had a plain core: to be the low-fare airline. The authors describe how it helps settle choices. Suppose passengers say they would like a chicken salad on a flight. The question is not whether the salad is nice. It is whether it helps the airline be the low-fare airline. If not, the answer is no.",
                "A good core idea makes many decisions without a meeting.",
            ]),
            ("The lead of the school newspaper", [
                "The writer Nora Ephron recalled a journalism class in which the teacher gave students the facts about all the school's teachers going away on a coming day for training, with several speakers. Students wrote openings that arranged the facts. The teacher's answer was that the real news was that there would be no school that day.",
                "Listing facts is not the same as finding the point.",
            ]),
            ("One child and many children", [
                "Researchers asked people to give to a charity. Some read about one girl in Mali, named Rokia. Others read statistics about many people in need. As reported, average gifts were about 2.38 dollars for the single child and 1.14 dollars for the statistics. When the child's story and the statistics were shown together, giving fell to about 1.43 dollars.",
                "More information is not always more persuasive. It is also a warning: one vivid case can move people whether or not it is typical.",
            ]),
            ("Drinking the evidence", [
                "Two researchers proposed that stomach ulcers were mainly caused by bacteria, not by stress. Many doctors did not believe them. One of the two swallowed a dose of the bacteria himself to show the effect. The idea was later accepted. Being right had not been enough; people needed a reason to look.",
            ]),
        ],
        "swaps": [("We need to improve observability.", "When the load failed on Sunday, nobody knew until a customer called."),
                  ("The platform enables self-service.", "A planner can get last week's figures without asking us."),
                  ("There are several risks to consider.", "The biggest risk is that old and new totals will not match."),
                  ("Latency improved by 800 ms.", "The screen now appears as you click, not after a pause.")],
        "swaps_head": ["Instead of saying", "Try"],
        "swaps_title": "From vague to concrete (made-up examples)",
        "limits": [
            "The evidence is largely stories and selected cases. We found no study that tests the six traits together as one method.",
            "Some readers call the formula neat to the point of being contrived, or find the examples repetitive and dated.",
            "Sticky is not the same as true. Rumours stick well. Check your facts before you make them memorable.",
            "One well-known story in the book concerns a man who advertised a sandwich chain and was later convicted of serious crimes against children. Do not retell it.",
            "Being memorable does not by itself make people act. Timing, authority and cost also matter.",
        ],
        "week": [
            "Choose one idea your team keeps explaining.",
            "Write its core in one sentence that a new colleague would understand.",
            "Replace each abstract word with something a person could see.",
            "Find one true story that shows why it matters.",
            "Tell it to someone outside the team and ask them to repeat it the next day.",
        ],
        "links": [("The authors' page for the book", "https://heathbrothers.com/books/made-to-stick/"),
                  ("Stanford Magazine: Getting Attention", "https://stanfordmag.org/contents/getting-attention"),
                  ("A detailed summary", "https://engineerguy.com/white-papers/made-to-stick.htm"),
                  ("Another reader's notes", "https://www.shaunabram.com/book-summary-made-to-stick-chip-dan-heath/"),
                  ("A review with criticisms", "https://acxreviews.robennals.org/reviews/made-to-stick-by-chip-heath-and-dan-heath")],
    },
    "the-pyramid-principle": {
        "title": "The Pyramid Principle",
        "author": "Barbara Minto",
        "one": "Sort your thinking before you write, then give the answer first and support it level by level.",
        "why": [
            "Many unclear documents are not badly worded. Their writers have not yet decided what they think. They write in order to find out, and then send the search to the reader. Minto's argument is that the problem is mainly in the thinking and not in the language.",
            "Minto was the first woman with a business degree hired by the consulting firm McKinsey, where she worked from 1963 to 1973, first in the United States and later in London. She worked on how consultants wrote, and then built her own training business around the method. The current edition of her book is called The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving.",
            "It is closer to a textbook than to a light read. The central idea, however, is easy to state. Arrange ideas as a pyramid: one main point at the top, a few supporting points under it, and details under those. Present it from the top down. The method suits memos, reports, proposals, slides and also a spoken update.",
        ],
        "ideas": [
            ("Give the answer first", [
                "We often tell things in the order we found them: what we looked at, what we tried, and at last what we concluded. The reader must hold every detail without knowing why it matters.",
                "Start with the conclusion instead. Now each later fact has a place to go. A reader who already agrees can stop early. A reader who disagrees knows exactly what to question.",
                "The reason is human. We can hold only a few separate things in mind at once, a limit Minto discusses using a well-known paper about the number seven. Grouping items under a point makes the load lighter.",
                "In a data team (made-up example), begin with \"We should delay the release by two days\" and not with \"On Monday we noticed something odd in the logs\".",
            ]),
            ("Every level summarises the one below", [
                "The point at the top of a group must say what the group below it means. A heading such as \"Findings\" or \"Three issues\" only labels a drawer. It tells the reader nothing.",
                "Compare \"Test results\" with \"The new version is safe to release for all but one report\". The second is a sentence that someone could disagree with, and so it is a real point. Summaries of Minto's work use a sharp phrase for the empty kind: intellectually blank assertions.",
                "A good test is to read only your headings or slide titles in order. If they tell the argument, the structure works. If they read like a table of contents, the thinking is still hidden in the body.",
            ]),
            ("Follow the reader's questions downwards", [
                "A statement raises a question in the reader's mind. \"We should move this job to a later hour.\" Why? The level below answers it. Each of those answers may raise a further question, and the level below that answers it.",
                "This gives a simple way to decide what belongs. If a paragraph does not answer a question raised above it, it may be interesting but it is in the wrong place, or it belongs in an appendix. It also warns against raising a question long before you are ready to answer it.",
            ]),
            ("Group ideas of one kind, without overlap or gaps", [
                "Items placed side by side should be the same kind of thing: all reasons, all steps or all problems. A list that mixes two reasons, one task and a complaint cannot be summarised honestly.",
                "Minto's well-known rule for a group is that its parts should not overlap and together should cover the whole. It is written MECE, for mutually exclusive and collectively exhaustive, and she says the word as one syllable, rhyming with niece.",
                "Overlap usually comes from sorting by two rules at once. A made-up example: sorting users into students, retired people and online buyers mixes age with the way of buying. Some people fall into two groups and many into none. In a data team, sorting failures into source problems, transform problems and delivery problems gives each failure one home.",
            ]),
            ("Put each group in a logical order", [
                "A group should have an order the reader can recognise. If the items are steps, use time. If they are parts of a whole, such as regions or layers of a system, follow that structure. If they differ in weight, put the most important first.",
                "There are also two ways of reasoning across a group. In a deductive line, each point builds on the one before: this rule applies to personal data; this table holds personal data; so the rule applies to this table. In an inductive line, several similar facts point to one conclusion: three different reports are late for the same cause.",
                "Our advice for busy readers: at the top level, prefer a set of parallel reasons to a long chain. If one link in a chain is doubted, everything after it falls.",
            ]),
            ("Open with situation, complication and question", [
                "Before the answer, give the reader just enough to care about it. State a situation they already accept. Add the complication: what changed or went wrong. That raises a question. Your main point answers it.",
                "A made-up example. Situation: the sales report is sent every morning at seven. Complication: since the new source was added, it has been late twice a week. Question: how do we make it reliable again? Answer: load the new source separately, so that its delay no longer holds back the rest.",
                "Keep it short. The opening should remind readers of what they know, not argue for things they might doubt. Anything that needs proof belongs in the body. When the question is obvious, you need not write it out, but you should still know it.",
            ]),
            ("Think from the bottom up, present from the top down", [
                "Often you do not know the answer when you start. Then build upwards. List what you have. Group the items that belong together. For each group ask \"so what?\" and write the answer as a sentence. Do the same with those sentences until one remains.",
                "When you present, reverse the order. The reader does not need to walk your path. This separates two jobs that are easy to confuse: working out what you think and explaining it. Drafts written while thinking are useful, but they are usually not the thing to send.",
                "It also saves time where it counts. Changing a one-page outline is cheap. Rearranging ten finished pages is slow and painful. The book also treats problem solving, with questions such as whether there is a problem, where it is, why it happens and what could and should be done.",
            ]),
            ("Use it when you speak", [
                "The shape works aloud as well as on paper. When someone asks how a task is going, begin with the state in one sentence: on track, late or blocked. Then give the reason, and then what you need. Stop there and let them ask for more.",
                "If you are asked a question you did not prepare for, take a breath and decide your answer before your first word. A few seconds of quiet sounds more confident than a long run-up. If you do not know, say that first, and then say when and how you will find out.",
                "A made-up example from a daily meeting: \"The migration is blocked. We do not have access to the old server. I need someone to approve the request today.\" Three sentences give the state, the cause and the request, and a listener can act on them.",
            ]),
        ],
        "stories": [
            ("From secretary to inventor of a method", [
                "In the 1950s Minto was working as a secretary at a railway company in the United States. Worried that her job depended on a boss in poor health, she applied to Harvard Business School, which at that time did not require a first degree. She passed the entrance exam and graduated in 1963, one of eight women in a class of 600.",
                "After her years at McKinsey she started her own training business. The method she is known for came from careful attention to why capable people wrote unclear reports.",
            ]),
            ("\"I invented it\"", [
                "Many people in consulting say MECE as two syllables, \"mee-see\". Minto says \"meece\", and is reported to have remarked that since she invented the term, she gets to say how it is pronounced. She also says that the underlying idea is very old and goes back to Aristotle.",
            ]),
            ("The same update, twice (made up)", [
                "First version: \"We checked the logs on Monday. There were some timeouts. Then Ravi looked at the source system, which had been upgraded. We tried a longer timeout, which helped a bit. We also noticed that the file is bigger now. We might need to discuss.\"",
                "Second version: \"Please approve moving the load to 4 a.m. It has failed three times since the source upgrade. The source is now ready later, the file is larger, and a longer timeout alone did not fix it. Can you decide by Thursday?\"",
                "The facts are the same. In the second, the reader knows what is wanted before reading why.",
            ]),
            ("A writer who uses it", [
                "Will Larson, who writes about leading engineering teams, recommends the book for people whose jobs now depend more on writing. He describes outlining the main points first, improving the structure while it is still cheap to change, and writing in full only when it holds. He also uses its simple checks to give feedback on other people's drafts.",
            ]),
            ("A report that nobody could stop early (made up)", [
                "An analyst spends two weeks on why customers cancel and sends twelve pages in the order of the work: the data sources, the cleaning, six charts and, on page eleven, the finding that most cancellations follow a failed payment. A manager reads three pages and puts it aside.",
                "Rewritten as a pyramid, page one says that fixing failed payments is the first thing to do, gives three reasons and names the decision needed. The other pages remain, but as support that a reader may open when they have a question.",
            ]),
        ],
        "swaps": [("Update on the migration", "The migration will finish a week late; we need one decision from you"),
                  ("Observations", "Most failures come from one source system"),
                  ("Options", "Option B is the best choice, because we can reverse it"),
                  ("Next steps", "Three tasks must finish before Friday")],
        "swaps_head": ["A label", "A point"],
        "swaps_title": "From headings to points (made-up examples)",
        "limits": [
            "Its authority comes mostly from long use, especially in consulting. We found no experiment comparing pyramid documents with other forms.",
            "If the reader rejects the first line, they may dismiss the support too. When the news is sensitive or trust is low, you may need to begin with shared ground or talk privately first.",
            "It suits informing and recommending better than exploring a problem together. In a design discussion, announcing the answer first can close it too early.",
            "One critic argues that logic alone is not enough, because listeners also bring beliefs and feelings. His article also promotes his own alternative.",
            "A tidy structure can hide weak facts. Our own check: ask what evidence would change the top sentence.",
            "Groups of three are a habit, not a law, and a perfectly non-overlapping list is an aim that real problems do not always allow.",
        ],
        "week": [
            "Pick one message or document you must send.",
            "Write the answer in one sentence before anything else.",
            "Add two or three supports of the same kind, and check for overlap and gaps.",
            "Write the situation and the complication in two short lines.",
            "Read only the first line and the headings. Ask a colleague whether the argument is clear.",
        ],
        "links": [("Barbara Minto's own site", "https://barbaraminto.com/"),
                  ("Will Larson: notes for engineers", "https://lethain.com/pyramid-principle/"),
                  ("A summary of the method, with limits", "https://modelthinkers.com/mental-model/minto-pyramid-scqa"),
                  ("What MECE means", "https://strategyu.co/wtf-is-mece-mutually-exclusive-collectively-exhaustive/"),
                  ("A critical view", "https://www.ideasonstage.com/news/2019/04/16/2019-04-16-is-barbara-minto-s-pyramid-principle-outdated/")],
    },
}
