"""Talk 3: stay curious. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def _circle(cx, cy, r, fill, dash=False):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#111" stroke-width="1.8"'
            + (' stroke-dasharray="6 4"' if dash else "") + "/>")


def d_context():
    b = _circle(250, 150, 96, BLUE) + text(250, 140, "what I have met", 16) + text(250, 168, "my ideas come from here", 13)
    b += arrow("M360,150 H560") + text(460, 134, "go and meet more", 16)
    b += _circle(750, 150, 140, MINT) + _circle(750, 150, 96, BLUE, True)
    b += text(750, 40, "a new workplace", 14) + text(750, 156, "what I had", 16) + text(750, 270, "a new person", 14)
    return svg(302, "A small circle labelled what I have met, where my ideas come from. After going to meet more, the circle is "
                    "larger and includes a new workplace and a new person around what I had before.", b)


def d_seats():
    seats = [("CEO", "\"What does this", "change for us?\"", BUTTER), ("Customer", "\"Can I get on", "with my day?\"", MINT),
             ("New joiner", "\"Why is it done", "this way?\"", BLUE), ("Support", "\"Who gets the call", "when it breaks?\"", LAV)]
    b = ""
    for i, (who, l1, l2, fill) in enumerate(seats):
        x = 20 + i * 245
        b += box(x, 8, 225, 66, fill, [l1, l2], 15) + person(x + 80, 112)
        b += shape(f"M{x + 135},130 V200 M{x + 135},168 H{x + 180} V200", "none") + text(x + 112, 232, who, 17)
    return svg(254, "Four chairs, four people and four questions about one problem. The CEO asks what it changes, the customer "
                    "whether they can get on with their day, the new joiner why it is done this way, and support who gets the call.", b)


def d_rhythm():
    rows = [("Every day", "borrow a seat", "5 minutes"), ("Every week", "study a field far from yours", "one hour"),
            ("Every two weeks", "meet someone new", "a coffee"), ("Every month", "see a real workplace", "half a day"),
            ("Every quarter", "take a stretch project", "some weeks")]
    b = ""
    for i, (when, what, cost) in enumerate(rows):
        y = 10 + i * 56
        b += box(20, y, 210, 46, [BUTTER, BLUE, MINT, ROSE, LAV][i], [when], 15) + box(250, y, 440, 46, "#fff", [what], 15)
        b += text(710, y + 29, cost, 14, "start")
    b += box(850, 40, 130, 220, BUTTER, ["\"did not", "know that\"", "list"], 15, True) + arrow("M810,150 H844")
    return svg(296, "A routine. Every day borrow a seat, every week study a far field, every two weeks meet someone new, every "
                    "month see a real workplace, every quarter take a stretch project. What you learn goes on a did not know that list.", b)


def d_room():
    b = box(20, 8, 230, 46, "#fff", ["\"A dashboard.\""], 16) + box(280, 8, 230, 46, "#fff", ["\"Yes, a dashboard.\""], 16)
    b += box(540, 8, 230, 46, "#fff", ["\"Dashboard!\""], 16)
    for x in (135, 395, 655):
        b += person(x, 90)
    b += shape("M800,0 V230") + shape("M10,230 H800")
    b += person(900, 90, "flat") + box(815, 8, 175, 46, BUTTER, ["\"I only phone.\""], 15) + text(900, 210, "the user,", 15) + text(900, 232, "never asked", 15)
    b += text(400, 215, "same job, same books, same answer", 16)
    return svg(244, "Three people in one room agree on a dashboard. Outside the wall stands the user, who says they only phone and was never asked.", b)


def d_pile():
    b = person(130, 90, "worry") + box(20, 6, 240, 48, BUTTER, ["\"Saved for later.\""], 16)
    for i, t in enumerate(["courses: 14", "videos: 86", "articles: 230", "tabs: 61"]):
        b += box(420 - i * 6, 168 - i * 40, 220 + i * 12, 36, ["#fff", BLUE, "#fff", LAV][i], [t], 14)
    b += arrow("M180,125 C260,100 320,90 372,70")
    b += box(720, 100, 260, 70, "#fff", ["things tried: 0"], 16, True)
    return svg(224, "A person keeps adding to a tall pile of saved courses, videos, articles and open tabs. The box of things tried says zero.", b)


def d_guess():
    b = person(150, 100) + box(20, 8, 290, 52, BUTTER, ["\"As the customer,", "I would love this.\""], 15)
    b += shape("M128,88 L150,63 L172,88 Z", ROSE) + text(150, 220, "wearing a paper hat", 16)
    b += shape("M500,10 V230", dash=True)
    b += person(700, 100, "flat") + person(870, 100, "worry")
    b += box(560, 8, 200, 52, "#fff", ["\"When did this", "last happen?\""], 15) + box(780, 8, 205, 52, MINT, ["\"I never open it", "on a phone.\""], 15)
    b += text(785, 220, "the real customer", 16)
    return svg(236, "On the left a person in a paper hat pretends to be the customer and says they would love it. On the right "
                    "someone asks the real customer, who says they never open it on a phone.", b)


def d_holes():
    b = shape("M10,110 H990")
    for x in (80, 220, 360, 500):
        b += shape(f"M{x},110 Q{x + 35},160 {x + 70},110", BUTTER)
    b += person(630, 23, "worry") + shape("M650,50 L690,100", "none")
    b += box(20, 8, 330, 46, "#fff", ["\"A new subject every week!\""], 16)
    b += text(290, 200, "many scratches, no water", 16)
    b += shape("M830,110 V215 H900 V110", BLUE) + text(865, 240, "one deep well", 16)
    return svg(254, "A person has scratched many shallow holes, starting a new subject every week, and found no water. Beside them is one deep well.", b)


TALK = {
    "n": 3, "slug": "stay-curious", "title": "Stay curious: expand your context",
    "description": "Our ideas are limited by what we have met. A simple routine, five stretch questions and a team exercise to widen it on purpose.",
    "lede": "We can only think with what we have been exposed to. Someone who has never watched a warehouse at six in the morning will not think of its problems. The good news: we can enlarge what we have met, on purpose.",
    "sections": [
        {"h": "Message 1: your ideas come from what you have met", "draw": d_context, "cap": "Here \"context\" means the people, places, problems and fields you know.", "paras": [
            "When we are asked for an idea, we search our memory. What is not there cannot come out. A team that shares one background tends to search the same memory.",
            "This is not about being clever. It is about what you have seen. A new joiner often notices something odd simply because they have worked somewhere else."]},
        {"h": "Message 2: borrow another seat", "draw": d_seats, "cap": "One problem, four seats, four different questions.", "paras": [
            "Take a problem and look at it as the CEO, then the customer, then a new joiner. Each seat shows something the others hide.",
            "A borrowed seat gives you a question, not an answer. Go and ask the person who really sits there."]},
        {"h": "Message 3: stretch the question", "paras": [
            "Five questions that push a problem past the edge of what you already know. They are thinking exercises, not targets."],
         "table": (["Stretch question", "What it makes you look for"], [
             ("How would we serve a million?", "Steps that need a person, and would not survive the volume"),
             ("How would it cost a tenth?", "Work and machinery that nobody would miss"),
             ("Who does this best, in any field?", "Methods that already exist somewhere else"),
             ("If we started from zero, what would we build?", "Choices we keep only because they are old"),
             ("Who says it is impossible, and why?", "Whether the limit is a law, a rule, a habit or an old fact")])},
        {"h": "A 30-minute team exercise", "paras": [
            "Use one real problem. It ends with a named person going to find the real answer, because a room full of guesses is still guessing."],
         "table": (["Minutes", "What the team does"], [
             ("3", "One person states the problem in one sentence"),
             ("2", "Hand out seats: CEO, customer, new joiner, support person, finance person"),
             ("7", "Alone and in silence, each writes what they see and two questions from their seat"),
             ("10", "Each seat reads out. Nobody argues yet. Write down every \"did not know that\""),
             ("5", "Pick the one question whose answer would change the most"),
             ("3", "Name who will find the real answer, from whom, and by when. They report next week")])},
    ],
    "steps_title": "A routine to widen your context (our own method, not taken from a book or a study)",
    "steps": ["Every day: borrow a seat. See one problem as a CEO, a customer or a new joiner.",
              "Every week: study a field far from yours.",
              "Every two weeks: meet someone new and ask about their work.",
              "Every month: see a real workplace where people use what you build, or something like it.",
              "Every quarter: take a stretch project that you do not yet know how to do.",
              "All the time: keep a \"did not know that\" list, and read it once a month."],
    "steps_draw": (d_rhythm, "Start with the daily and weekly rows. Add the others when those two are a habit."),
    "example": [("The problem", "\"Depot managers do not use our stock report.\""),
                ("Borrowed seat", "As a new joiner: \"When in the day would I read this?\""),
                ("Real workplace", "A visit shows that managers decide at the loading bay, away from their desks."),
                ("Did not know that", "The truck list is fixed before the report arrives."),
                ("What changes", "The team first asks about timing and phone screens, and leaves the new charts for later.")],
    "traps": [("The room that agrees", d_room, "People with the same experience can agree quickly and all miss the same thing.", "Before deciding, name who is not in the room and ask one of them."),
              ("Saved for later", d_pile, "Collecting feels like learning. Nothing is learned until something is used or tried.", "For each thing you save, write one line on what you will try, or delete it."),
              ("The paper hat", d_guess, "Imagining the customer is a good start and a poor finish.", "Turn each guess into a question and ask a real person."),
              ("A hole a week", d_holes, "Breadth with no depth gives opinions about everything and skill in nothing.", "Keep one field you go deep in, and take your wide reading back to it.")],
    "action": "Start a \"did not know that\" list today. This week, ask one person outside your team about their work and write down three entries.",
    "plan": [("2", "Ask who has visited the place where their work is used"), ("3", "Message 1, with one thing you learned late"),
             ("3", "Borrow a seat: try it on a live problem"), ("2", "The five stretch questions"), ("2", "The traps"),
             ("2", "The routine, the action and a date for the 30-minute exercise")],
    "free": [("David Epstein, TEDx talk: why specialising early does not always mean career success",
              "https://www.ted.com/talks/david_epstein_why_specializing_early_doesn_t_always_mean_career_success"),
             ("Steven Johnson, TED talk: Where good ideas come from", "https://www.ted.com/talks/steven_johnson_where_good_ideas_come_from"),
             ("David Epstein: How to get better at learning from experience", "https://davidepstein.substack.com/p/how-to-get-better-at-learning-from-experience"),
             ("On this site: Learn to learn", "/how-we-work/learn-to-learn/")],
}


RANGE = {
    "title": "Range: Why Generalists Triumph in a Specialized World",
    "author": "David Epstein",
    "one": "A case for trying widely, thinking across fields and choosing your speciality after you have seen more than one.",
    "why": [
        "A popular story about success goes like this. Start early, pick one thing, practise it for thousands of hours, and do not wander. The story is attractive because it is simple and because a few famous people fit it. Epstein, a journalist who had written about sport and science, asks how far it really travels.",
        "His answer is that it travels well in some kinds of work and badly in others. Where the rules are fixed and the results come back quickly, early and narrow practice pays. Where the rules are unclear and the results come late, people who have seen more kinds of problem often have an advantage. He calls that breadth \"range\".",
        "The book matters to a team like ours because most software and data work is of the second kind. Requirements move, we may not learn for months whether a design was right, and the next problem rarely looks exactly like the last. It also matters to anyone who feels late: the person who changed field, studied something unrelated or took a long road. The book argues that the road may have been useful.",
    ],
    "ideas": [
        ("Kind and wicked places to learn", [
            "Epstein borrows two words from the psychologist Robin Hogarth. A kind learning environment has clear rules, patterns that repeat, and feedback that is quick and accurate. Chess and golf are examples. In such places, more practice reliably makes you better.",
            "A wicked environment has hidden or changing rules. Feedback is late, partial or even misleading. Business and politics are examples. Here experience can teach the wrong lesson, and years of it do not guarantee skill. Epstein's sharpest case is a New York doctor, described below, whose confidence grew from exactly the evidence that should have worried him.",
            "In a data team, writing a query that returns the right rows is fairly kind: you run it and you know. Choosing how to model a business is wicked: the cost of a poor choice may appear two years later, when someone asks a question the model cannot answer. So it is worth asking of any skill: how would I find out that I am wrong, and how soon?",
        ]),
        ("Sample before you commit", [
            "Epstein opens by comparing two athletes. Tiger Woods was trained in golf from a very young age. Roger Federer played many sports as a child and settled on tennis later than many of his rivals. Epstein argues that the second path is more common among top performers than the stories suggest.",
            "A sampling period is a stretch of trying several things lightly before committing to one. It gives two benefits. You collect skills that can combine later, and you learn which activity suits you. A person who has tried only one thing cannot know whether it was a good choice.",
        ]),
        ("Match quality matters, not only grit", [
            "Match quality is the fit between a person and their work: what they are good at and what they care about. Grit, meaning the habit of pushing on, is widely praised. Epstein says that leaving a poorly fitting path can be a good decision rather than a weakness, and that people who fit their work tend to look gritty.",
            "He cites an economist, Ofer Malamud, who compared two school systems. Students in England and Wales had to choose a subject early, while students in Scotland could sample for longer. Those who chose early started ahead on income, but were more likely to change field later, and the late choosers caught up.",
            "Quitting well needs honesty. One useful practice, which Epstein mentions in an interview and credits to the writer Seth Godin, is to decide in advance what would make you stop, so that a bad week does not decide for you.",
        ]),
        ("Hard learning that lasts", [
            "Some ways of practising feel slow and give better results later. Mixing different kinds of problem, spacing practice over time, and trying to answer before being told the answer are examples. Researchers call these desirable difficulties.",
            "The warning is that the feeling of progress is a poor guide. A lesson that feels smooth may leave little behind. A lesson full of struggle may be the one you can use in a new situation. The ability to use knowledge somewhere it was not taught is called transfer, and breadth of practice helps to build it.",
            "In a data team, if a senior person fixes every problem at the keyboard while a junior watches, the day goes faster and the junior learns less. Letting them state a guess first costs ten minutes and teaches more.",
        ]),
        ("Look far away for a likeness", [
            "An analogy is a likeness between two situations that look different on the surface. The astronomer Johannes Kepler, trying to understand what moves the planets, tried one comparison after another: spheres, whirlpools, a force like light from the sun. Each was wrong in part, and each brought him closer.",
            "Epstein's point is that distant analogies help most when nothing near at hand solves the problem. The more fields you know something about, the more comparisons you can try. Using several, rather than the first that comes to mind, protects you from being captured by one.",
            "In a data team, a queue of failing jobs may resemble a hospital emergency room, where someone must decide what to treat first. The comparison will not be exact. It may still suggest a rule for priority that nobody had written down.",
        ]),
        ("Outsiders and old parts", [
            "A person outside a field can sometimes see what insiders miss, because they carry different knowledge. Epstein also tells of research literatures that never read each other, so that two halves of an answer sit in different places waiting to be joined.",
            "Range also helps with making things. Gunpei Yokoi, a designer at Nintendo, took technology that was already cheap, mature and well understood, and found new uses for it. The Game Boy is the famous result. The skill was not in having the newest part but in knowing what an old part could do somewhere else.",
        ]),
        ("Foxes, hedgehogs and old tools", [
            "Epstein draws on Philip Tetlock's studies of forecasting. Experts with one big theory, called hedgehogs, were often poor at predicting events, partly because they could explain away any miss. Foxes, who drew on many sources, stayed curious and changed their minds, did better.",
            "A related idea is that skilled people can hold on to familiar tools when the situation has changed. Epstein's example is firefighters who did not drop heavy equipment while fleeing a fire. In ordinary work the tool may be a favourite database, language or process. Ask of a favourite: what would make me stop using it here?",
        ]),
    ],
    "stories": [
        ("The doctor who was sure", [
            "A well-known doctor in New York had a gift for predicting typhoid fever. He would feel a patient's tongue with his hands and announce, before there were other signs, that the patient would fall ill. Time after time he was right.",
            "The reason was grim. He was carrying the disease on his hands from one patient to the next. Every correct prediction strengthened his belief in his method. His feedback was fast and frequent, and it taught him the opposite of the truth. When you feel sure from experience, ask whether your own actions could be producing the results you are reading.",
        ]),
        ("The orchestra of many instruments", [
            "In Venice, in the seventeenth and eighteenth centuries, girls raised in charitable institutions formed musical groups that became famous across Europe. Vivaldi wrote for them.",
            "Many of these musicians learned several instruments rather than one. Epstein uses them to question the belief that excellence needs one instrument from the first day. Breadth gave them flexibility and a chance to find the instrument that suited them.",
        ]),
        ("The calculus teachers", [
            "A study at the United States Air Force Academy is useful because students were assigned to teachers at random and all followed a sequence of mathematics courses. Researchers could see how a teacher's students did in that course and also in later ones.",
            "Teachers who raised scores most in their own course tended to leave students weaker afterwards. Teachers whose classes felt harder, and who taught wider concepts, produced students who did better later. What looks like good teaching, or good training at work, on the day it happens may not be what helps a year on.",
        ]),
        ("Two shelves that never met", [
            "Don Swanson, who studied information, noticed that research is split into groups of papers that do not read or cite each other. An answer can sit in public view with one half in each group.",
            "By reading across them he proposed a link between magnesium and migraine that specialists in neither group had put together. He needed no new experiment to form the question, only a willingness to read in two places. A team has such shelves too: support tickets in one tool and pipeline logs in another, read by different people.",
        ]),
        ("Officers who left", [
            "The US Army was losing officers it had trained. It was tempting to say they lacked commitment. Paying them to stay did not work well. Giving them more choice over their branch or posting did better.",
            "Epstein reads this as a problem of fit rather than of grit. People had learned more about themselves, and the organisation had given them no way to act on it. A team can take a practical lesson from this: before someone looks outside for different work, make it possible to try different work inside.",
        ]),
    ],
    "swaps": [
        ("What is my five-year plan?", "What small experiment would teach me something about myself this month?"),
        ("Who in our field has solved this?", "Where has a problem of this shape been solved in another field?"),
        ("How many years of experience do they have?", "How many kinds of problem have they seen, and how did they learn they were wrong?"),
        ("Did the training feel good?", "Can people use it on a new problem a month later?"),
    ],
    "limits": [
        "Much of the case is built from stories. Reviewers point out that stories of generalists who succeeded do not tell us about those who wandered and did not. This is called survivorship bias.",
        "Several reviewers say the studies show that breadth and success appear together more clearly than they show that breadth causes success.",
        "A detailed review at Commoncog finds the links between chapters weak: good ideas about learning and forecasting are not all evidence for being a generalist.",
        "One reviewer who teaches educational psychology notes that mixing kinds of practice works best after the basics are fluent. Breadth does not remove the need to learn the fundamentals well.",
        "In sport, a large review of studies partly supports the book: world-class adults had more childhood practice in other sports than national-class adults. Among juniors the pattern was the other way round, and these are associations, not proof. Do not stretch sport findings to office careers.",
        "Reviewers also note that early specialisation does suit some fields, and that the book says less about the risks of being a generalist. Read it as a correction to one story, not as a rule that wide is always better.",
    ],
    "week": [
        "Write one problem you are stuck on in a single sentence, without technical words.",
        "Think of three fields where something similar happens. Ask or read how one of them handles it.",
        "Choose one skill and ask how you would know you were wrong, and how long that would take.",
        "Pick one small experiment in a kind of work you have never tried, and decide what you hope to learn from it.",
    ],
    "links": [
        ("David Epstein's TEDx talk", "https://www.ted.com/talks/david_epstein_why_specializing_early_doesn_t_always_mean_career_success"),
        ("Epstein on kind and wicked learning environments", "https://davidepstein.substack.com/p/kind-and-wicked-learning-environments"),
        ("An interview with Epstein", "https://www.artofmanliness.com/character/manhood/generalist-specialist-david-epstein-interview/"),
        ("A chapter-by-chapter summary with criticism", "https://commoncog.com/range-book-summary/"),
        ("A critical review", "https://benjaminpacini.substack.com/p/review-david-epsteins-range"),
        ("The sport research, in plain language", "https://www.psychologicalscience.org/observer/making-champions"),
    ],
}


IDEAS = {
    "title": "Where Good Ideas Come From",
    "author": "Steven Johnson",
    "one": "Good ideas are rarely flashes from nowhere. They grow where existing pieces, people and half-formed hunches can meet.",
    "why": [
        "We often picture an idea as a moment: an apple falls, a light bulb comes on, someone shouts \"eureka\". If that were true, there would be little to do except wait. Johnson, a writer on science and technology, looks across the history of inventions, living systems, cities and the web, and argues that the surroundings matter a great deal.",
        "His question is not \"who is a genius?\" but \"what kind of place produces more good ideas?\". That question is useful for a team, because a team can change its place. It can change who talks to whom, what gets written down, how mistakes are treated and what others are allowed to build on.",
        "The book describes seven patterns. They are not steps to follow in order. Think of them as conditions that make a useful accident more likely.",
    ],
    "ideas": [
        ("The adjacent possible", [
            "This phrase comes from the biologist Stuart Kauffman. It means the set of new things that can be made from what exists right now. Picture a house where you stand in one room. You can open only the doors of that room. Once you walk through one, new doors appear that you could not reach before.",
            "An idea that needs a door three rooms away usually fails, however clever it is. In the 1830s Charles Babbage designed a programmable computer made of mechanical parts. The thought was far ahead, but the pieces needed to make it practical did not yet exist. The same idea explains why different people sometimes invent the same thing at about the same time: they were standing in the same room.",
            "In a data team, \"we should predict which orders will be late\" may be two doors away if nobody records when orders actually arrive. The next possible step is to record the arrival time. That is less exciting and it opens the next door.",
        ]),
        ("Liquid networks", [
            "Johnson says an idea is itself a network: a new arrangement of connections. So new ideas are more likely where many different things can connect. A liquid network is one with enough order to keep ideas and enough movement for them to bump into each other. A group that never talks is too rigid. A crowd with no way to remember anything is too loose.",
            "His examples include cities and the coffee houses of the Enlightenment, where people of different trades sat at the same tables. He also cites the researcher Kevin Dunbar, who filmed scientists at work. Many important breakthroughs happened not alone at the microscope but at the regular lab meeting, where people described results and problems to each other.",
            "For us this suggests that a meeting where people show unfinished work and odd results can be more fertile than a meeting where each person reports that all is well.",
        ]),
        ("The slow hunch", [
            "A hunch is half an idea: a sense that something here matters, without knowing what. Johnson argues that many important ideas spent years in this state. They needed time, and often they needed the other half, which sat in someone else's head.",
            "The practical danger is that a hunch is easy to lose. Writing it down keeps it available for the day when the missing piece appears. So does reading old notes. Johnson also points to company schemes that give people time for their own projects, such as the well-known 20 percent time at Google, as a way of keeping hunches alive.",
            "In a data team, a line such as \"the numbers always look strange on the first Monday\" is a hunch. Put it in a shared list with a date. Six weeks later a colleague may know why.",
        ]),
        ("Serendipity", [
            "Serendipity means finding something valuable that you were not looking for. It cannot be ordered, but it can be given more chances. Johnson mentions walks and baths, which let the mind wander, and wide reading in a short period, so that different subjects are in your head at the same time. He also describes keeping a searchable collection of his own notes and quotations, where a search can bring up an unexpected neighbour.",
            "The accident only helps a prepared person. If you have no question in mind, a useful fact passes by. So carry a few open questions with you, and notice what touches them.",
        ]),
        ("Error", [
            "Many discoveries began with something going wrong. Penicillin is the best-known case: a mould that should not have been in the dish led somewhere important. An error can show that an assumption was false, which a success never does.",
            "Johnson also describes experiments by the psychologist Charlan Nemeth, in which planted members of a group deliberately named colours wrongly. The other members then produced more original word associations. A little disagreement or noise can push people off their usual track.",
            "This is not praise for carelessness. The value comes from examining the error. In a data team, a failed load that is rerun and forgotten teaches nothing. The same failure written up with \"what did we believe that was not so?\" can change a design.",
        ]),
        ("Exaptation", [
            "This word comes from evolutionary biology. It means that something that developed for one use is taken over for another. Feathers are the classic example: they are thought to have helped keep animals warm before they helped them fly.",
            "In human work, Gutenberg's printing press borrowed from the screw press used to make wine, and joined it with other techniques. Nothing in a wine press says \"books\". Someone had to know both worlds well enough to see it.",
            "Exaptation is a reason to learn how things work, not only what they are for. A person who knows how a version control system records changes might see a use for the same idea in tracking changes to business definitions.",
        ]),
        ("Platforms", [
            "A platform is a foundation that others can build on without asking how it works inside. A coral reef is Johnson's picture from nature: the structure built by one kind of life makes room for many others. In technology, an open standard or an open data service does the same.",
            "A platform widens the adjacent possible for everyone who uses it. In a data team, a well-named, documented and trusted table is a small platform. People you have never met can build on it. A table that only its author understands is not.",
        ]),
    ],
    "stories": [
        ("An incubator from car parts", [
            "Incubators keep premature babies warm and save lives. But an expensive machine sent to a village may work for a year or two, break, and stay broken, because there are no spare parts and nobody trained to repair it.",
            "A group called Design that Matters asked what could already be repaired in such places. The answer was cars. Their design used headlights to give warmth, a car fan to move air and a door chime as an alarm. Someone who can fix a car could fix much of it. Johnson uses it to show that new things are usually assembled from the parts within reach. Treat it as a story about design; we did not check how widely the device was used.",
        ]),
        ("Listening to Sputnik", [
            "In October 1957 the Soviet Union launched Sputnik, the first artificial satellite. At a research laboratory in the United States, two young physicists, William Guier and George Weiffenbach, wondered whether they could hear its radio signal. They could.",
            "They recorded it. The pitch of the signal shifted as the satellite approached and moved away, which is called the Doppler effect, and from that they worked out its path. Their manager then asked the reverse question: if you know where the satellite is, can you work out where you are? That led to a satellite navigation system for the US Navy, a forerunner of today's GPS. A lunchtime curiosity, shared with colleagues and then turned around, became a foundation others built on.",
        ]),
        ("A table in a coffee house", [
            "Johnson's talk begins with an English coffee house of the 1650s. He points out that before coffee and tea spread, many people drank alcohol through the day, partly because water was often unsafe, and he suggests that a stimulant in place of a depressant did thinking no harm.",
            "His larger point is about the room. People with different work and different knowledge sat together and talked without a fixed agenda. An idea from one trade could meet a problem from another. The useful question for a team is where such a table exists now, and who never sits at it.",
        ]),
        ("Darwin's notebooks", [
            "In his life story Charles Darwin remembered the theory of natural selection arriving suddenly in 1838, while he was reading an essay by Thomas Malthus on population.",
            "The scholar Howard Gruber studied the notebooks Darwin kept at the time and found that much of the theory was already there months before. The moment remembered as a flash had been growing slowly. Notes let us see this. Memory tends to tidy it away.",
        ]),
        ("The filter that did not fit", [
            "In the film about the Apollo 13 space mission, engineers on the ground must make a square air filter work where a round one is needed. Someone tips onto a table the items the astronauts have on board. Those items, and nothing else, are what the answer can be made from.",
            "Johnson uses the scene as a picture of the adjacent possible. It is also a good habit for a planning meeting: before asking what we would like to build, list what is actually on the table: data we collect, skills we have, systems we can change.",
        ]),
    ],
    "swaps": [
        ("Who will come up with the big idea?", "Where do people with different half-ideas meet?"),
        ("Is this idea good enough yet?", "Where do we keep it until the missing piece turns up?"),
        ("How do we stop this error happening?", "How do we stop it, and what did it show us that we believed wrongly?"),
        ("What new tool do we need?", "What do we already have that could do a second job?"),
    ],
    "limits": [
        "The reviewer Cosma Shalizi, who still judged it a good book, notes that Johnson really studies ideas that became influential. He does not say what makes an idea good. Open networks can spread bad ideas too.",
        "The same review says the book gives too little weight to deep work inside one discipline. Mixing fields depends on someone having done the slow work in each of them.",
        "Following every hunch and tolerating every error has a cost. Shalizi argues that it is easier on the web, where a false lead is cheap, than in places where acting on a wrong hunch does harm. A fair rule for a team: generate freely, then test before relying on anything.",
        "The closing chapter counts several hundred innovations and sorts them by whether they came from individuals or networks, and from markets or elsewhere. Shalizi questions how the cases were chosen and counted.",
        "The seven patterns are found by looking back at successes. We did not find a controlled study showing that adopting them produces more good ideas.",
    ],
    "week": [
        "Open a shared note called \"hunches and did not know that\". Add three lines, each with a date.",
        "Choose one recent failure and write what it showed was not true.",
        "Show a piece of unfinished work to someone from another team.",
        "Pick one wish of the team and list the doors in between: what must exist before it becomes possible?",
    ],
    "links": [
        ("Steven Johnson's TED talk", "https://www.ted.com/talks/steven_johnson_where_good_ideas_come_from"),
        ("A transcript of that talk", "https://singjupost.com/steven-johnson-good-ideas-come-transcript/"),
        ("A short overview of the book", "https://www.shortform.com/blog/where-good-ideas-come-from-by-steven-johnson/"),
        ("Cosma Shalizi's critical review", "https://bactra.org/reviews/where-good-ideas-come-from/"),
    ],
}

BOOKS = {"range": RANGE, "where-good-ideas-come-from": IDEAS}
