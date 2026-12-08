"""Talk 1: learn to learn, self-driven and consistent. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_two_ways():
    b = text(20, 34, "Read it again", 18, "start")
    for i, t in enumerate(["Read", "Read again", "\"I know this\"", "Gone next week"]):
        x = 20 + i * 250
        b += box(x, 48, 210, 62, ROSE if i == 3 else "#fff", [t], 16)
        if i < 3:
            b += arrow(f"M{x + 212},79 L{x + 246},79")
    b += text(20, 158, "Pull it out of memory", 18, "start")
    for i, t in enumerate(["Read", "Close the page", "Try to recall", "Check the gaps"]):
        x = 20 + i * 250
        b += box(x, 172, 210, 62, MINT if i == 3 else BLUE, [t], 16)
        if i < 3:
            b += arrow(f"M{x + 212},203 L{x + 246},203")
    b += arrow("M875,236 C760,292 510,292 392,238", dash=True) + text(640, 304, "again, a few days later", 15)
    return svg(316, "Two ways to study. Reading again and again feels like knowing and fades within a week. "
                    "Reading, closing the page, trying to recall and checking the gaps, then doing it again days later, lasts.", b)


def d_spacing():
    b = shape("M60,30 V230 H970") + text(70, 24, "what you can recall", 15, "start") + text(940, 258, "time", 15)
    b += shape("M60,60 C100,150 160,170 250,180")
    b += shape("M250,60 V180", dash=True) + shape("M250,60 C310,120 390,136 480,146")
    b += shape("M480,60 V146", dash=True) + shape("M480,60 C580,96 700,106 940,118")
    for x, t in ((60, "learn"), (250, "recall: next day"), (480, "recall: some days later")):
        b += text(x if x > 60 else 80, 258, t, 15)
    b += text(780, 88, "it fades more slowly", 16)
    return svg(272, "A sketch of memory over time. After first learning it falls quickly. Each time it is recalled after a gap, "
                    "it comes back to the top and then falls more slowly.", b)


def d_own_question():
    cards = [("Choose", "a question you care about", BUTTER), ("Get better", "at something you can see", BLUE),
             ("Belong", "show one other person", MINT)]
    b = ""
    for i, (n, q, fill) in enumerate(cards):
        b += box(20 + i * 330, 20, 300, 92, fill, [n, q], 17)
    return svg(132, "Three things that help us keep going without being told: choosing our own question, getting visibly "
                    "better, and sharing it with another person.", b)


def d_stack():
    b = box(40, 40, 260, 80, "#fff", ["Something you", "already do daily"], 17)
    b += arrow("M304,80 H366")
    b += box(370, 40, 260, 80, MINT, ["A start so small", "it takes two minutes"], 17)
    b += arrow("M634,80 H696")
    b += box(700, 40, 260, 80, BUTTER, ["A mark on a", "calendar"], 17)
    b += text(170, 152, "after my first tea,", 16) + text(500, 152, "I answer one question from memory,", 16)
    b += text(830, 152, "and I tick today.", 16)
    return svg(172, "A habit chain: after something you already do daily, such as the first tea, start something that takes two "
                    "minutes, then mark it on a calendar.", b)


def d_highlighter():
    b = person(110, 90) + box(20, 8, 220, 46, BUTTER, ["\"I know this page.\""], 16)
    b += shape("M250,62 H430 V200 H250 Z", "#fff")
    for y in (80, 104, 128, 152, 176):
        b += shape(f"M262,{y - 8} H418 V{y + 8} H262 Z", BUTTER)
    b += shape("M500,10 V230", dash=True)
    b += shape("M560,62 H740 V200 H560 Z", "#fff") + text(650, 138, "page closed", 16)
    b += person(860, 90, "worry") + box(755, 8, 225, 46, "#fff", ["\"Um... what was it?\""], 15)
    b += text(250, 232, "five colours, third reading", 16) + text(750, 232, "the first real test", 16)
    return svg(244, "Left: a happy person beside a page covered in highlighter says they know it. Right: with the page closed, "
                    "the same person cannot say what was on it.", b)


def d_waiting():
    b = shape("M130,107 V160 H182 V210 M106,128 H154") + shape("M130,73 a17,17 0 1 0 0.1,0", "#fff")
    b += shape("M123,98 H137") + shape("M124,86 a2,2 0 1 0 0.1,0 M136,86 a2,2 0 1 0 0.1,0", "#111")
    b += box(20, 8, 330, 46, "#fff", ["\"Nobody has asked me to learn it.\""], 15)
    b += shape("M105,100 V210 M105,166 H165 M165,166 V210")
    b += shape("M330,100 H420 V190 H330 Z", "#fff") + text(375, 140, "course", 15) + text(375, 164, "unopened", 15)
    b += person(760, 90) + box(640, 8, 340, 46, MINT, ["\"I picked one thing and tried it.\""], 15)
    b += shape("M850,140 H940 V190 H850 Z", BLUE) + text(895, 170, "try", 16)
    b += arrow("M792,128 L846,150") + shape("M500,10 V230", dash=True)
    b += text(250, 232, "waits for a plan from someone", 16) + text(750, 232, "has already started", 16)
    return svg(244, "Left: a person sits beside an unopened course and says nobody asked them to learn it. Right: another "
                    "person says they picked one thing and tried it.", b)


def d_mountain():
    b = person(130, 100, "worry") + box(20, 10, 260, 46, "#fff", ["\"From Monday: 3 hours!\""], 15)
    titles = ["new language", "two courses", "one book a week", "certificate", "side project"]
    for i, t in enumerate(titles):
        w = 340 - i * 40
        b += box(360 + i * 20, 188 - i * 40, w, 36, ROSE if i == 4 else "#fff", [t], 13)
    b += text(850, 150, "Tuesday:", 18) + text(850, 178, "nothing", 18)
    b += text(500, 252, "the plan is too heavy to lift on a normal day", 16)
    return svg(266, "A worried person says from Monday three hours a day, beside a tall pile of plans. On Tuesday nothing happens.", b)


def d_streak():
    b = ""
    for i, mark in enumerate(["done", "done", "done", "missed", "", "", ""]):
        x = 300 + i * 96
        b += box(x, 96, 84, 70, MINT if mark == "done" else (ROSE if mark == "missed" else "#fff"), [mark or " "], 14)
    b += person(120, 80, "worry") + box(20, 6, 340, 46, "#fff", ["\"I broke it. Why bother now?\""], 15)
    b += text(636, 204, "one gap turns into many", 16) + text(636, 80, "one calendar week", 15)
    return svg(220, "A calendar shows three days done, one missed and the rest empty, while a person says they broke the run "
                    "and why bother now.", b)


TALK = {
    "n": 1, "slug": "learn-to-learn", "title": "Learn to learn: self-driven and consistent",
    "description": "Learn well by testing yourself and spacing it, start without being told, and stay consistent with a tiny start tied to a habit.",
    "lede": "Much of what we study fades because we only read it. Learning well is a skill that can be practised: pull ideas out of memory, return to them later, choose your own questions and make the daily start small.",
    "sections": [
        {"h": "Two ways to study", "draw": d_two_ways, "cap": "The second way feels harder. That is part of why it works."},
        {"h": "Message 1: learn well", "draw": d_spacing, "cap": "A sketch of the idea, not measured data.", "paras": [
            "Test yourself. Close the page and say, write or draw what you remember. Then check. This is called retrieval practice, and it strengthens memory more than another reading does.",
            "Space it. Come back after a day, then after several days. A little forgetting between sessions makes the next recall harder and more useful."]},
        {"h": "Message 2: drive yourself", "draw": d_own_question, "cap": "Based on the three needs in self-determination theory.", "paras": [
            "Nobody needs to give you permission to be curious. Self-determination theory, a long line of research on motivation, says people stay engaged more when they have some choice, feel themselves getting better and feel connected to others.",
            "So write your own question, such as \"why was last night's job slow?\", find a way to see progress, and tell one person what you found."]},
        {"h": "Message 3: stay consistent", "paras": [
            "Make the start tiny, about two minutes: open your notes and answer one question. Tie it to something you already do every day, so that the old habit reminds you.",
            "Do not expect a habit in three weeks. A 2024 review of health habits found typical times of about two months or more, with very large differences between people. If you miss a day, return the next day."]},
    ],
    "steps_title": "Five steps for this week",
    "steps": ["Write one question you want to be able to answer.",
              "Pick a daily moment you never miss, and say: after that, I will spend two minutes on my question.",
              "Study a little, close everything, and write what you remember.",
              "Check, mark the gaps, and try those gaps again two or three days later.",
              "At the end of the week, explain the answer to one colleague without notes."],
    "steps_draw": (d_stack, "Old habit, tiny start, visible mark."),
    "example": [("The question", "\"Why do some of our queries scan the whole table?\""),
                ("The habit", "After opening the laptop in the morning, answer one card from memory."),
                ("First recall", "Remembers partitioning, but cannot explain when it fails to help."),
                ("Three days later", "Tries again, then tests it on a small copy of a table."),
                ("End of week", "Draws it for a colleague, who asks one question that shows the next gap.")],
    "traps": [("The highlighter feeling", d_highlighter, "A familiar page feels like knowledge.", "Close it and explain it before you decide that you know it."),
              ("Waiting to be told", d_waiting, "If learning starts only when someone asks, it starts late.", "Choose one small question yourself and tell someone about it."),
              ("The mountain on Monday", d_mountain, "A large plan depends on a perfect week.", "Shrink the start until it fits your worst day."),
              ("The broken run", d_streak, "Missing one day matters far less than stopping.", "Decide in advance: never miss twice if you can help it.")],
    "action": "Choose one question, tie two minutes a day to a habit you already have, and at the end of the week explain your answer to one person without notes.",
    "plan": [("2", "Ask everyone to name something they studied last month and can still explain"), ("2", "Two ways to study, then a one-minute recall exercise"),
             ("5", "The three messages, with one example of your own"), ("3", "The four traps, and one you fell into"), ("2", "Each person writes a question and a daily moment")],
    "free": [("Learn to learn: eleven principles for technology, one picture each", "/how-we-work/learn-to-learn/"),
             ("Make It Stick: study tips from the book's own site", "https://www.makeitstick.com/learning-strategies"),
             ("James Clear: summary of Atomic Habits", "https://jamesclear.com/atomic-habits-summary"),
             ("John Dunlosky: which study methods work", "https://www.aft.org/ae/fall2013/dunlosky"),
             ("About self-determination theory", "https://selfdeterminationtheory.org/theory/")],
}

BOOKS = {
    "atomic-habits": {
        "title": "Atomic Habits",
        "author": "James Clear",
        "one": "Large change usually comes from small actions repeated for a long time, so design the small action well.",
        "why": [
            "Most people who want to learn something already know what to do: read the documentation, practise, build something. The difficulty is doing it on an ordinary Wednesday, when work is busy and nobody is checking. Atomic Habits, published in 2018, is about that gap between knowing and doing.",
            "The book is practical advice that draws on research. It is not a tested programme. Read it as a box of tools, try the ones that fit your life, and drop the rest.",
        ],
        "ideas": [
            ("Small gains add up", [
                "Clear's best-known picture is arithmetic. If something improved by one per cent every day for a year, it would end about 37 times larger than it began. If it lost one per cent every day, it would shrink to almost nothing.",
                "Take this as a picture and not as a promise. No skill improves by a neat one per cent a day. The useful part is the shape: a single day's effort is almost invisible, and so is a single day's neglect. Because we cannot see the difference today, we conclude that today does not matter. Over months it does.",
                "In a data team, one test added to one pipeline changes nothing that anyone notices. One test added every time you touch a pipeline gives you, after a year, a system you are less afraid to change.",
            ]),
            ("Look after the system, not only the goal", [
                "A goal names the result you want. A system is what you actually do, day after day, that may produce it. Two people can have the same goal, such as passing an examination or finishing a project, and get different results because their weeks are arranged differently.",
                "Clear points out some weaknesses of relying on goals alone. People who succeed and people who fail often wanted the same thing. A goal reached once does not stay reached: a tidy room becomes untidy again if the habits that made the mess are unchanged. And someone who runs only to finish a race may stop running the day after it.",
                "This does not make goals useless. Use the goal to choose a direction, then spend your attention on the weekly routine. \"Understand how our scheduler retries failed jobs\" is a goal. \"Twenty minutes with its logs on Tuesday and Friday mornings\" is a system.",
            ]),
            ("Start from who you want to be", [
                "The book describes three layers of change: what you get, what you do, and what you believe about yourself. Many attempts start at the outside layer. Clear suggests starting from the inside: decide what kind of person you want to be, then collect small proofs.",
                "He calls each action a vote for that person. One page of reading does not make you well read, but it is evidence for \"I am someone who reads about my craft\". Enough votes, and the belief starts to feel true, which makes the next action easier. His examples are modest on purpose: the person who wants to write begins with one paragraph a day.",
                "In a data team, \"I want to know streaming\" is vague. \"I am the kind of engineer who reads the incident report to the end\" tells you what to do tomorrow.",
            ]),
            ("A habit has four parts", [
                "Clear describes a loop. A cue catches your attention. It creates a craving, which is the wish for something. You respond with an action. A reward follows, and teaches you to notice the cue next time. Repeat the loop often and the action needs less and less decision.",
                "From this he draws four rules for building a good habit: make it obvious, make it attractive, make it easy and make it satisfying. To weaken a bad habit, turn each one round: make it invisible, unattractive, difficult and unsatisfying. When a habit fails, you can ask which of the four is missing instead of blaming your character.",
            ]),
            ("Make the cue obvious: plan and stack", [
                "One tool is to decide the time and place in advance: \"At nine on weekdays, at my desk, I will review one query plan.\" Researchers call this an implementation intention, a plain if-then or when-then plan.",
                "A second tool is habit stacking, which Clear credits to earlier work by BJ Fogg on tiny habits. You attach the new action to one you already do without thinking: \"After I pour my morning tea, I will answer one question from memory.\" The old habit becomes the reminder. A good anchor is precise. \"After lunch\" is loose. \"When I close my laptop for lunch\" is a moment you cannot mistake. The anchor should also happen as often as you want the new habit to happen.",
            ]),
            ("Make it attractive: join it to something you enjoy", [
                "Clear suggests temptation bundling: pair something you need to do with something you want to do. Listen to a favourite podcast only while exercising, or keep the good coffee for the study session.",
                "He also stresses the pull of other people. We copy the habits of those around us. If your group treats reading and asking questions as normal, you will do more of both with less effort. In a data team, a half hour each week where people show something they learned gives learning a place and an audience.",
            ]),
            ("Make it easy: two minutes", [
                "The two-minute rule says that a new habit, at the start, should take less than two minutes. Reading before bed becomes reading one page. A study session becomes opening your notes. A run becomes tying your shoes.",
                "This sounds too small to matter. The point is to practise arriving. Once you have started, you often continue, and if you stop after two minutes you have still kept the habit alive. A habit has to exist before it can be improved. Clear tells of a reader who lost a great deal of weight and began by allowing himself only five minutes at the gym each day; after some weeks he started to stay longer.",
                "In a data team, \"learn the new orchestration tool\" is too large to begin. \"Open the tutorial and run the first command\" is not.",
            ]),
            ("Change the room, not only your will", [
                "We often choose what is in front of us. So arrange surroundings to make the good action the easy one and the bad action slightly awkward. Leave the book open on the desk. Keep a practice project one click away. Put the phone in another room for the study half hour.",
                "In a data team, a ready-made sandbox with sample data removes the setup that stops many experiments before they begin.",
            ]),
            ("Make it satisfying: track, and never miss twice", [
                "The reward for learning often arrives months later, which is too late to keep you going. A simple tracker, such as a mark on a calendar, gives a small reward today and shows how far you have come.",
                "You will miss days. Clear's rule is to avoid missing twice: one miss is an accident, while two in a row is how a new, worse habit begins. Tracking can itself become a burden, and one blank day can feel like failure. Track one or two habits, not ten.",
            ]),
            ("Keep it just hard enough", [
                "Once a habit is settled, boredom becomes a danger. Clear's advice is to work at the edge of your ability, where success is possible but not certain. A tennis match against a much weaker player is dull, one against a champion is hopeless, and an even match holds your attention.",
                "So when two minutes has become easy, raise the difficulty a little: from reading about indexes to predicting how a query will run, and then checking.",
            ]),
        ],
        "stories": [
            ("The cyclists and the small improvements", [
                "Clear opens the book with British Cycling. By 2003 British riders had won only one Olympic gold medal since 1908. A new performance director, Dave Brailsford, looked for small improvements everywhere. The team changed seats and clothing and tested in a wind tunnel, and also paid attention to things few would think of: how riders washed their hands to avoid colds, which pillow they slept on, and a white floor and walls inside the team truck so that dust would show.",
                "At the 2008 Beijing Olympics the team won 8 of the 14 road and track cycling gold medals, and in 2012 a British rider won the Tour de France for the first time. Clear's lesson is that many small gains together can be large. Be careful with it: a team's success has many causes, and the story shows what happened, not that small changes alone produced it. The limits section below says more.",
            ]),
            ("The plan with a day, a time and a place", [
                "Clear reports a study of 248 people over two weeks. One group simply recorded how often they exercised. A second also read material about why exercise protects health. A third did that and then wrote down the day, time and place where they would exercise. In the first two groups, roughly 35 to 38 per cent exercised at least once a week. In the third, 91 per cent did.",
                "Information and motivation added little in this study. A specific plan made a large difference. It was a short study of one behaviour, so do not expect the same numbers for yours.",
            ]),
            ("The water in the cafeteria", [
                "A doctor, Anne Thorndike, and colleagues changed a hospital cafeteria without asking anyone to try harder. They added water to the fridges by the tills and placed baskets of bottles near food counters. Over the first three months, sales of soft drinks fell by about 11 per cent and sales of bottled water rose by about 26 per cent. People picked up more of what was easy to reach.",
            ]),
            ("The comedian who added a minute at a time", [
                "Clear uses the comedian Steve Martin to show the value of manageable difficulty. Martin started in small clubs with acts of a minute or two and lengthened them slowly, keeping enough material that worked while adding a little that might not. It took many years before he became widely known. The steady stretch mattered more than any single evening.",
            ]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("How do I find more motivation?", "How can I make the first step smaller and easier to reach?"),
            ("What do I want to achieve this year?", "What will I do on Tuesday, at what time, in what place?"),
            ("Why do I have no discipline?", "Which is missing: an obvious cue, appeal, ease or a reward?"),
            ("I missed a day, so have I failed?", "How do I make sure I do not miss tomorrow as well?"),
        ],
        "limits": [
            "A writer in The Guardian called the book pseudoscientific, with weak method and circular reasoning. We have this only as reported on Wikipedia.",
            "The one per cent figure is arithmetic. Real progress is uneven, sometimes flat for weeks, and in some activities more effort stops helping.",
            "Habits do not form on a fixed timetable, whatever number you have heard. A 2024 review of health habits found medians of about two months and individual values from a few days to most of a year. The timing figures rested on only a few studies.",
            "British cycling is a complicated example. In 2018 a committee of the UK Parliament said that Team Sky, the professional team Brailsford led, had crossed an ethical line in its use of a permitted medicine, although no anti-doping rule was found to be broken. The rider and team disputed the findings.",
            "Some readers say the book is one central idea with a collection of techniques, and that people who already have good methods will gain less.",
            "A habit helps you show up. It does not make sure you practise the right thing. Pair this book with one about how learning works.",
            "Our view: the advice assumes you control your day. Someone with caring duties, long shifts or poor health may need smaller steps and more kindness towards themselves.",
        ],
        "week": [
            "Write one sentence: I am the kind of person who ...",
            "Write one plan: after (something you already do), I will (an action under two minutes).",
            "Prepare the night before, so the first step needs no setup.",
            "Mark each day on paper. If you miss one, do the two-minute version the next day.",
            "On the last day, ask which of the four rules was weakest, and change that one thing.",
        ],
        "links": [
            ("The author's summary of the book", "https://jamesclear.com/atomic-habits-summary"),
            ("The British cycling story, from the author", "https://jamesclear.com/marginal-gains"),
            ("The author on habit stacking", "https://jamesclear.com/habit-stacking"),
            ("A conversation between Adam Grant and James Clear (transcript)", "https://www.ted.com/podcasts/rethinking-with-adam-grant/building-atomic-habits-with-james-clear-transcript"),
            ("A reader's review with some reservations", "https://www.lesswrong.com/posts/zPnayKuf5JjR27dra/book-review-atomic-habits"),
            ("Research review: how long habits take to form", "https://pubmed.ncbi.nlm.nih.gov/39685110/"),
        ],
    },
    "make-it-stick": {
        "title": "Make It Stick",
        "author": "Peter C. Brown, Henry L. Roediger III and Mark A. McDaniel",
        "one": "The study methods that feel easiest are often the weakest. Learning that takes effort tends to last.",
        "why": [
            "Ask people how they study and many will say that they read the material again, highlight it and, before a deadline, go through it in one long sitting. These methods feel productive. The text becomes familiar and the page looks worked on. Then, a few weeks later, little is left.",
            "Make It Stick, published in 2014, is by two psychologists who have spent their careers on memory and learning, Roediger and McDaniel, working with a writer, Brown. It mixes research with stories of people learning in classrooms and at work. Its message is that our feeling about how well we are learning is a poor guide, and that a few habits, which cost nothing, do much better.",
            "It matters in software and data work because the material never stops arriving. If you read about a tool today and cannot recall it next month, you pay for the same learning twice.",
        ],
        "ideas": [
            ("Familiar is not the same as known", [
                "When you read a page for the third time, it goes down smoothly. The mind treats that smoothness as mastery. The authors call such mistakes illusions of knowing. The test is simple: close the page and explain it. Often the explanation stops after one sentence.",
                "The same happens when you watch a skilled colleague debug. Each step makes sense while you watch. Making the steps yourself, with an empty terminal, is a different ability.",
            ]),
            ("Retrieve to learn", [
                "This is the central idea. Retrieval practice means pulling something out of memory: answering a question, writing a summary with the source closed, drawing a design from memory, using a flash card and saying the answer before turning it over.",
                "We usually think of a test as a way to measure learning. The book argues that it is also a way to cause learning. Each time you bring something back, it becomes easier to bring back again, and the gaps show themselves.",
                "The test should be low in stakes. It is a study tool and not a judgement. Questions that make you produce an answer tend to help more than questions where you only choose one from a list. Feedback matters: check what you produced, so that errors do not settle in.",
                "In a data team, after reading how a table format handles two writers at once, close the page and write the steps. Then compare.",
            ]),
            ("Space it out", [
                "Massed practice means doing it all in one go. It gives quick gains that fade quickly. Spaced practice spreads the same time across several sessions with gaps between them.",
                "The gap lets some forgetting happen. Recalling after a gap is harder, and that effort is what strengthens the memory. A reasonable start is the next day, then a few days later, then after a few weeks. These intervals are a habit to begin with, not a law.",
                "In a data team, instead of a full day of training on a new platform followed by nothing, hold a short session and return to it with questions in the following weeks.",
            ]),
            ("Mix the problems", [
                "Textbooks often give ten problems of one kind, then ten of the next. This is blocked practice. Interleaved practice mixes the kinds. It feels slower and produces more mistakes during practice, yet in many studies it gives better results later.",
                "One reason is that real work does not arrive labelled. Before you can apply a method, you must recognise which kind of problem you have. Blocked practice removes that step; mixed practice trains it.",
                "In a data team, practise a slow query, a skewed join, a late file and a schema change in random order, instead of a month on one kind of fault.",
            ]),
            ("Vary the practice", [
                "Related to mixing is variation: practising a skill under changing conditions. A person who has written the same pipeline five times from one template knows the template. A person who has built it for a daily file, a stream and an API with limits knows more about what stays the same.",
            ]),
            ("Try before you are shown", [
                "The authors call this generation. Attempt to solve a problem before you are told the method, even if you get it wrong. The attempt prepares you to understand the answer when it comes, because you now know which part was difficult.",
                "This works when you then receive the correct answer or find it. Struggling alone without end is not the aim, and in some work, where an error is dangerous, you should not learn by blundering.",
                "In a data team, before opening the runbook, spend ten minutes writing what you think is wrong and how you would check.",
            ]),
            ("Welcome the right kind of difficulty", [
                "Some difficulties slow you down and help; researchers call them desirable difficulties. Recalling, spacing, mixing and generating all feel less comfortable than rereading. Learners often take the discomfort as a sign that the method is failing and go back to the easy one.",
                "Not every difficulty is useful. A badly written document, or material far beyond your background, is only hard. The difficulty helps when, with effort, you can overcome it.",
            ]),
            ("Connect and reflect", [
                "Say the idea in your own words. Ask how it links to something you already know, and give your own example. After a piece of work, reflect: what happened, what went well, what would I do differently? Reflection is retrieval too, with your own experience as the material.",
            ]),
            ("Check your judgement against something outside you", [
                "Since the feeling of knowing misleads, use outside checks: a quiz, a prediction you can verify, a colleague's question, code that either runs or does not. The book notes that people who know little of a subject are often the least able to see what they are missing. This applies to all of us when we are new to something.",
            ]),
            ("Leave learning styles behind", [
                "Many of us have heard that we are visual or auditory learners and should be taught in our own style. The authors say the evidence does not support the claim that matching teaching to a preferred style improves learning. Preferences are real, but choose the form that suits the subject, such as a diagram for an architecture, and use more than one.",
            ]),
            ("Build a picture of how the parts fit", [
                "Facts recalled one by one are not yet understanding. The authors encourage learners to draw out the underlying rule from examples and to build a mental model, which means an inner picture of how the parts of something work together. Someone with a good model can meet a case they have not seen and still reason about it.",
                "In a data team, after studying three incidents, ask what they share. \"A slow consumer lets work pile up until something upstream runs out of room\" is a model. The three ticket numbers are not.",
            ]),
            ("Ability can grow", [
                "The book also argues that effort and good strategy can develop ability, and it encourages treating a setback as information. It favours goals about getting better over goals about looking good. Treat the stronger claims in this part with care, as the limits below explain.",
            ]),
        ],
        "stories": [
            ("The students who reread and the students who recalled", [
                "In a study published in 2006, Roediger and Jeffrey Karpicke gave students short passages to learn. Some kept studying the passage. Others studied it less and then wrote down what they could remember, without feedback. Five minutes later the rereaders did better, 81 per cent against 75. One week later the order had turned round: the group that had practised recalling remembered 61 per cent and the rereading group 40 per cent.",
                "This explains why rereading is so tempting. If you judge a method by how it feels today, you will pick the one that loses next week.",
            ]),
            ("The surgeon who replayed his operations", [
                "The book tells of Mike Ebersold, a neurosurgeon, who describes going over difficult cases afterwards: what happened, what he might do differently, and how a step could be done better, such as the way a stitch was placed. Rehearsing in this way helped him respond quickly when a similar situation came again. Experience taught him more because he returned to it.",
            ]),
            ("Four solid shapes", [
                "Students learned to calculate the volumes of four kinds of solid. Some practised one shape at a time; others practised them mixed together. The blocked group looked better during practice. On a test a week later, those who had mixed the problems did about three times as well. The mixed group had practised choosing the method, not only using it.",
                "Mixing does not help everything equally. A summary of the research notes that it did not help students memorise French vocabulary by category or learn comma rules.",
            ]),
            ("Beanbags from different distances", [
                "A study from 1978, often retold when varied practice is discussed, had children throw beanbags at a target. Over twelve weeks, one group of younger children practised from three feet. Another practised from two feet and from four feet, and never from three. In the final test at three feet, the group with the varied practice did better. It was a small study of a physical skill, so treat it as an illustration.",
            ]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("Have I read it?", "Can I explain it with the page closed?"),
            ("Did the session feel smooth?", "What can I still do after a week?"),
            ("How many hours should I put in at once?", "On which days will I come back to it?"),
            ("Can someone show me how first?", "What would I try, and what do I expect to happen?"),
        ],
        "limits": [
            "Much of the evidence comes from students learning facts and school subjects. Less of it studies adults learning complex technical work, so apply it with judgement.",
            "Independent reviews support the core. A large 2013 review of study techniques rated practice testing and spaced practice as highly useful, mixing as moderately useful, and rereading and highlighting as low. A review of 29 studies found a clear advantage for spaced over massed recall practice.",
            "The same 2013 review said these methods are no cure for everything and help most when learners are motivated and able to use them.",
            "A reviewer who liked the book still felt that it presses the case against massed practice too hard, and that some examples and explanations could be shorter.",
            "A teacher writing about the book argued that it does not show testing to be better than discussion or writing as ways to learn in real classrooms.",
            "The chapter on increasing abilities leans partly on growth mindset, the belief that ability can be developed. A large 2018 review found its average effect on school achievement to be weak.",
            "The book is about learning and remembering. It says less about how to choose what is worth learning, or how to keep going. Pair it with a book on habits.",
        ],
        "week": [
            "Pick one topic you read about recently. Without looking, write what you remember on half a page.",
            "Compare with the source and mark what was missing or wrong.",
            "Set a reminder for two days later and write the half page again.",
            "Before reading the next topic, write your guess about how it works.",
            "Explain one idea to a colleague and ask them to question you.",
        ],
        "links": [
            ("Study tips from the book's website", "https://www.makeitstick.com/learning-strategies"),
            ("Chapter notes from a retrieval practice researcher's site", "https://www.retrievalpractice.org/make-it-stick"),
            ("Washington University on the book", "https://source.washu.edu/2014/04/science-of-learning-book-offers-tips-to-make-it-stick/"),
            ("The 2006 reading and testing study, explained", "https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying-research-shows/"),
            ("John Dunlosky: which study methods work", "https://www.aft.org/ae/fall2013/dunlosky"),
            ("A book review in the Journal of NELTA", "https://nepjol.info/index.php/NELTA/article/view/20059/16462"),
        ],
    },
}
