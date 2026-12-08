"""Talk 2: think big. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_two_loops():
    b = text(20, 34, "The shrinking loop", 18, "start")
    for i, t in enumerate(["\"Not for me\"", "Try nothing", "Nothing happens", "\"I was right\""]):
        x = 20 + i * 250
        b += box(x, 48, 210, 60, ROSE if i == 3 else "#fff", [t], 16)
        if i < 3:
            b += arrow(f"M{x + 212},78 L{x + 246},78")
    b += text(20, 156, "The growing loop", 18, "start")
    for i, t in enumerate(["\"It may be possible\"", "One small step", "Some evidence", "A larger step"]):
        x = 20 + i * 250
        b += box(x, 170, 210, 60, MINT if i == 3 else BLUE, [t], 15)
        if i < 3:
            b += arrow(f"M{x + 212},200 L{x + 246},200")
    b += arrow("M875,232 C760,288 520,288 390,234", dash=True) + text(640, 300, "each step feeds belief", 15)
    return svg(312, "Two loops. In one, a person says not for me, tries nothing and feels proved right. In the other, "
                    "it may be possible leads to a small step, some evidence and a larger step.", b)


def d_flag():
    b = shape("M20,250 H980")
    for i, (t, fill) in enumerate([("this week", MINT), ("this month", BLUE), ("this year", LAV)]):
        x = 150 + i * 190
        b += box(x, 196 - i * 52, 180, 50 + i * 52, fill, [t], 16)
    b += person(80, 163)
    b += shape("M800,250 V40") + shape("M800,40 H970 L940,66 L970,92 H800 Z", BUTTER) + text(878, 72, "the large aim", 16)
    b += arrow("M108,150 C140,130 200,150 226,190")
    return svg(266, "A person at ground level steps onto a low first step marked this week, then this month, then this year, "
                    "towards a flag marked the large aim.", b)


def d_aim():
    b = box(20, 36, 290, 90, BUTTER, ["Large aim", "who is better off, and how"], 17)
    b += arrow("M314,81 H350")
    b += box(354, 36, 290, 90, BLUE, ["Next proof", "what would show progress"], 17)
    b += arrow("M648,81 H684")
    b += box(688, 36, 292, 90, MINT, ["First step", "small enough for this week"], 17)
    return svg(150, "A large aim says who is better off and how; the next proof says what would show progress; the first step "
                    "is small enough for this week.", b)


def d_excuse_wall():
    b = ""
    for row, words in enumerate([("too young", "too old"), ("no degree", "no time"), ("bad luck", "not clever")]):
        for i, w in enumerate(words):
            b += box(380 + i * 124 + (row % 2) * 30, 80 + row * 46, 120, 42, ROSE, [w], 14)
    b += person(180, 115, "flat") + box(20, 12, 320, 50, "#fff", ["\"I would, but look at this.\""], 15)
    b += shape("M20,218 H980")
    b += shape("M850,205 V90") + shape("M850,90 H960 V130 H850 Z", MINT) + text(905, 116, "the aim", 15)
    b += text(500, 248, "every brick was laid by the person standing behind it", 16)
    return svg(262, "A person stands behind a wall of bricks labelled too young, too old, no degree, no time, bad luck and not "
                    "clever, with the aim on the other side.", b)


def d_sofa():
    b = shape("M80,190 H340 V150 H80 Z", LAV) + shape("M80,150 V110 H110 V150", LAV)
    b += shape("M210,97 V150 H255 V186 M188,115 H232") + shape("M210,63 a17,17 0 1 0 0.1,0", "#fff")
    b += shape("M202,85 q8,8 16,0") + shape("M204,76 a2,2 0 1 0 0.1,0 M216,76 a2,2 0 1 0 0.1,0", "#111")
    b += shape("M390,20 h200 a30,30 0 0 1 0,90 h-200 a30,30 0 0 1 0,-90 z", "#fff") + text(490, 60, "me, holding a", 16) + text(490, 84, "big trophy", 16)
    b += shape("M300,80 a9,9 0 1 0 1,0 M335,68 a12,12 0 1 0 1,0")
    b += shape("M720,170 H940 V196 H720 Z", "#fff") + text(830, 150, "first step:", 16) + text(830, 224, "untouched", 16)
    b += text(250, 240, "enjoys the ending", 16)
    return svg(254, "A person sits on a sofa dreaming of holding a big trophy, while the first step stays untouched.", b)


def d_leap():
    b = shape("M20,160 H250 V240 H20 Z", "#fff") + shape("M750,160 H980 V240 H750 Z", MINT)
    b += person(180, 73, "worry") + box(20, 2, 300, 44, "#fff", ["\"All of it, in one jump.\""], 15)
    b += text(865, 200, "the aim", 17)
    for x, y in ((300, 168), (430, 156), (560, 144)):
        b += shape(f"M{x},{y} H{x + 90} V{y + 18} H{x} Z", BUTTER)
    b += text(500, 214, "stepping stones nobody has looked at", 16)
    return svg(250, "A worried person at the edge of a wide gap plans to jump all of it at once, without noticing the stepping stones.", b)


def d_number():
    b = person(150, 90) + box(30, 8, 260, 46, BUTTER, ["\"Target reached!\""], 16)
    b += box(330, 70, 220, 90, MINT, ["tickets closed", "this week: 100"], 17)
    b += person(850, 90, "worry") + box(710, 8, 270, 46, "#fff", ["\"My problem is still here.\""], 15)
    for i in range(3):
        b += box(600, 178 - i * 34, 150, 30, ROSE, ["reopened"], 13)
    b += shape("M20,214 H580")
    return svg(226, "A person celebrates a board showing one hundred tickets closed, while a user says the problem is still "
                    "there and reopened tickets pile up.", b)


TALK = {
    "n": 2, "slug": "think-big", "title": "Think big",
    "description": "Why we think small, how belief and action feed each other, and how to hold a large aim while taking a small first step this week.",
    "lede": "Many of us decide the size of our aim before we have tested anything. Thinking big means allowing a larger aim to be considered, and then doing something small and real towards it.",
    "sections": [
        {"h": "Two loops", "draw": d_two_loops, "cap": "Belief affects what we try, and what we try changes what we believe."},
        {"h": "Message 1: notice what keeps the aim small", "paras": [
            "Thinking small often sounds sensible. We compare ourselves with the most able person in the room, we wait to be invited, or we name a reason before we have tried. Some limits are real. The question is which ones you have actually tested."],
         "table": (["What we say", "What may be behind it", "A test"], [
             ["\"I am not senior enough.\"", "Waiting for permission", "Write the proposal anyway and ask one person to criticise it."],
             ["\"People like us do not do that.\"", "No example nearby", "Find one person from a similar start who did, and read how."],
             ["\"It will probably fail.\"", "Fear of being seen to fail", "Choose a first step where failing is cheap and private."],
             ["\"There is no time.\"", "The aim is still too vague to schedule", "Name one task that takes one hour."]])},
        {"h": "Message 2: belief, then action, then more belief", "paras": [
            "You do not need to be certain. \"There may be a way, and I will look\" is enough to start. Action then gives you evidence, which changes belief far more than telling yourself to be confident.",
            "Pleasant daydreaming is not the same thing. Research by Gabriele Oettingen and colleagues finds that enjoying a wished-for future can lower the effort people put in. It helps to picture the obstacle as well, and to plan what you will do when you meet it."]},
        {"h": "Message 3: a large aim with a small first step", "draw": d_aim, "cap": "Think large about direction and small about the next move.", "paras": [
            "A large aim gives direction. A small step gives something to do on Tuesday. Keep both written down.",
            "Be careful with targets. Studies of goal setting find that clear, difficult goals often raise performance when people are committed and able, and that for new and complex work a goal about learning can serve better than a goal about results. Other researchers warn that narrow stretch targets can encourage shortcuts."]},
    ],
    "steps_title": "Five steps from a wish to a start",
    "steps": ["Write the version of your aim that feels slightly too large.",
              "Say who would be better off if it happened.",
              "Write the reason you usually give for not starting, and one way to test it.",
              "Name the most likely obstacle and what you will do when it appears.",
              "Choose a step for this week that takes a few hours at most, and tell one person."],
    "steps_draw": (d_flag, "The flag can be far away. The first step must be near."),
    "example": [("The aim", "\"Nobody in our company waits until noon to learn that last night's data is wrong.\""),
                ("The excuse", "\"Fixing that is the platform team's job, not mine.\""),
                ("The obstacle", "No list of which reports matter most."),
                ("First step", "Add one freshness check to one table that a real person reads each morning."),
                ("What follows", "That person hears of a delay early once, and asks for the same check on a second table.")],
    "traps": [("The wall of excuses", d_excuse_wall, "A reason said often enough starts to look like a fact.", "Pick one brick and test it this week."),
              ("The pleasant daydream", d_sofa, "Imagining success can feel like progress.", "Picture the obstacle too, and write what you will do about it."),
              ("One giant jump", d_leap, "A large aim treated as a single task stops people from starting.", "Find the nearest stepping stone and take only that one."),
              ("The number eats the aim", d_number, "A big target can be met while the people it was for are no better off.", "Write down what must not get worse, and ask the person affected.")],
    "action": "Write one aim that feels a little too large, take one step towards it this week that lasts no more than a few hours, and tell a colleague what happened.",
    "plan": [("2", "Ask: what did you once think you could not do, and later did?"), ("2", "The two loops"),
             ("5", "The three messages, with a story from one of the books"), ("3", "The four traps, and one you know well"), ("2", "Each person writes an aim and a first step")],
    "free": [("Goals Gone Wild: a short article on the harm targets can do", "https://knowledge.wharton.upenn.edu/article/goals-gone-wild-how-goal-setting-can-lead-to-disaster/"),
             ("Locke and Latham on 35 years of goal-setting research (long)", "https://goal-lab.psych.umn.edu/orgpsych/2020/readings/5.%20Motivation/Locke%20&%20Latham%20(2002).pdf"),
             ("The research behind picturing the obstacle too (WOOP)", "https://woopmylife.org/en/science")],
}

BOOKS = {
    "the-magic-of-thinking-big": {
        "title": "The Magic of Thinking Big",
        "author": "David J. Schwartz",
        "one": "The size of what you attempt depends partly on what you believe is possible, and belief can be practised.",
        "why": [
            "David Schwartz, a professor at Georgia State University who taught marketing, published this book in 1959. It has stayed in print for decades, with more than six million copies sold by 2015. Its claim is simple. Many people have more ability than they use, and what holds them back is often the way they think: what they assume about themselves, the reasons they give for not trying, and the company they keep.",
            "Read it with the right expectation. The book rests on stories, personal observation and the author's advice. It is not a research study, and it does not test its claims against people who thought big and got nowhere. It is useful as a set of prompts for looking at your own habits of thought. It is not proof that believing causes success.",
        ],
        "ideas": [
            ("Belief is different from wishing", [
                "A wish says it would be nice. Belief says it can be done, and sets the mind to looking for how. Schwartz compares belief to a thermostat that sets the level of what a person goes on to do. If you expect to be second best, you prepare and act as second best.",
                "His advice is to think about how you will succeed more than how you might fail, not to underrate yourself, and to aim large, since a large aim costs no more effort to imagine than a small one.",
                "In a data team, \"we could never make this pipeline reliable\" ends the search. \"What would have to be true for it to be reliable?\" starts one.",
            ]),
            ("Excusitis, the habit of ready-made reasons", [
                "Schwartz invents the word excusitis for the habit of explaining failure in advance. He names four common forms: health, intelligence, age and luck. My health is not good enough. I am not clever enough. I am too young, or too old. Others are simply lucky.",
                "His replies, in brief: attitude counts for much; how you use your mind matters more than how much of it you think you have, and interest matters more than a memory full of facts; count the working years still ahead of you, not the ones gone; and look for preparation behind what seems to be luck.",
                "Some of this needs care, as we say below. Health, age and chance do limit people. The useful part is to ask whether a reason has been tested or only repeated.",
            ]),
            ("Action reduces fear", [
                "Fear grows while we wait. Schwartz advises two moves: first say exactly what you are afraid of, then do something about that specific thing. \"I am afraid of presenting\" is large. \"I am afraid I cannot answer a question about the numbers\" can be prepared for.",
                "He also holds that behaviour can lead feeling. His suggestions are small and physical: sit near the front, make eye contact, walk a little faster with your head up, speak up in meetings, smile. You may not feel confident when you start. Acting that way may bring some of the feeling after.",
                "On fear of other people, he suggests a balanced view: the other person is important, and so are you.",
            ]),
            ("Do not sell yourself short", [
                "We are quick to list our weaknesses. Schwartz asks the reader to write down their main strengths, and to turn them into a short statement about themselves that they read aloud and look at again before something that takes courage.",
                "He also pays attention to words. Phrases such as \"it is hopeless\" create a picture of defeat in the speaker and the listeners. \"We have not found the way yet\" keeps the door open. In a review after a failed release, the wording changes whether people look for causes or for cover.",
            ]),
            ("See what something could become", [
                "A big thinker, in his account, looks past the present state of a thing to its possible state, and asks how to add value: to things, to people and to oneself. One of his daily questions is how he could make himself more valuable today.",
                "He adds a warning against being swallowed by small matters. Before a quarrel or a complaint, ask whether it is really important.",
                "In a data team, a messy table can be seen as a chore, or as the first source that everyone could trust if someone gave it checks and an owner.",
            ]),
            ("Creative thinking starts by assuming there is a way", [
                "When you believe something is impossible, you collect reasons why. When you allow that it can be done, you collect ways. Schwartz advises dropping the quick \"it will not work\", treating tradition with some doubt, trying experiments, and asking regularly how a thing could be done better.",
                "He values listening. People who do all the talking learn little. Ask others, and let their answers feed your own thinking.",
            ]),
            ("Your surroundings shape the size of your thought", [
                "The mind takes in what is around it, much as the body is affected by what we eat. Schwartz describes three kinds of people: those who give up completely, those who try for a while and then settle, and those who keep going. He advises spending time with people who encourage serious effort, getting advice from people who know the subject, and mixing with groups whose views differ from your own.",
                "Our reading: choose company that tells you the truth and also expects something of you. That is not the same as avoiding everyone who disagrees.",
            ]),
            ("Attitude towards work and towards people", [
                "To care about something, learn more about it; interest often follows knowledge. Believe your work matters, and it will change how you do it. Make others feel important in sincere ways: use their names correctly, thank them, share credit.",
                "He asks readers to give service before expecting reward, and to leave others room in conversation by being curious about their work and problems.",
            ]),
            ("Get the action habit", [
                "Conditions will not be perfect. Expect obstacles and deal with them when they come. Do not wait to feel inspired: begin the mechanical part of the task, and the thinking often follows. Be someone who volunteers and takes the first step. An idea that is never acted on has no effect.",
            ]),
            ("Use defeat", [
                "Setbacks come to anyone who attempts much. Study what happened instead of blaming luck. Be your own fair critic. Combine persistence with experiment: keep the aim, change the method. Sometimes step away and return with a fresh mind.",
            ]),
            ("Set goals, and walk towards them in steps", [
                "Schwartz suggests picturing yourself ten years ahead in three areas: work, home and social life. Then work backwards into short periods, such as thirty days, and treat each task as one stone in a building. When something blocks the road, take another route instead of dropping the destination.",
                "He lists things people use to talk themselves out of a goal, among them running themselves down, holding on to safety and fear of competition.",
            ]),
            ("Keep trivial things trivial", [
                "Part of thinking big is deciding what not to spend yourself on. Schwartz describes an executive who was so upset at being given a smaller office than his peers that he damaged his relations at work and, within months, lost his job. The man had been measuring the wrong thing.",
                "In a data team, a long argument about naming style while nobody owns the failing nightly load is the same mistake. Settle the small question with a simple rule and return to the one that affects users.",
            ]),
            ("Think like a leader", [
                "The last part offers four habits. Look at a matter from the other person's side. Ask what the humane way to handle it is. Believe in improvement and push for it. And take time alone to think, which busy people rarely do unless they plan it.",
            ]),
        ],
        "stories": [
            ("The farm that became something else", [
                "Schwartz tells of a man who sold run-down rural property. A neglected farm, shown as it was, attracted little interest. He asked what the land could be good for, with a growing city nearby, and worked out a plan for it as a riding stable. Presented that way, it sold for far more than expected. The land was the same. What buyers were shown was a possibility with a plan.",
            ]),
            ("Three bricklayers", [
                "The book repeats an old parable. Three bricklayers are asked what they are doing. The first says he is laying bricks. The second names his hourly wage. The third says he is building a great cathedral. The work is the same, and the third sees what it is for. It is a parable, not a record of real people.",
            ]),
            ("The angry guest and the calm clerk", [
                "Waiting at a hotel desk, Schwartz watched the man ahead of him abuse the clerk over a mistake that was the guest's own. The clerk then greeted Schwartz warmly. Asked how, he explained that the man was probably not angry with him at all; something else might be wrong in his life, and the clerk happened to be near. Seeing it that way let him stay steady.",
            ]),
            ("The man who thought forty was too late", [
                "A student of forty said he was too old to begin a new career. Schwartz asked him to count differently. If working life runs to about seventy, he still had thirty years, more than half of it. The sum does not remove the difficulty of changing, but it changes the question from whether there is time to what to do with it.",
            ]),
        ],
        "swaps_title": "Change the question",
        "swaps": [
            ("Is this too big for us?", 
             "What is the first part of it we could show to someone this month?"),
            ("Can it be done?", "What would have to be true for it to be done?"),
            ("Why can I not do this?", "Which of my reasons have I actually tested?"),
            ("How do I stop being afraid?", "What exactly am I afraid of, and what can I do about that part?"),
            ("Who is to blame for the setback?", "What does this teach us to change next time?"),
        ],
        "limits": [
            "The evidence is anecdote. The stories are chosen to fit the advice, and we do not hear from people who followed it and did not succeed.",
            "Our view: it gives too little weight to money, health, discrimination, family duties and chance. Do not use it to judge someone whose limits are real.",
            "It dates from 1959. Its examples come from the American business life of that time, and some readers find its attitudes, including towards women, badly out of date.",
            "Our view: the advice to distrust people who say something cannot be done is risky. Sometimes they know a fact you need. Ask for their reason before you set it aside.",
            "Some readers find that the many lists across thirteen chapters are hard to remember. Choose one or two.",
            "Research on goals, which is separate from this book, supports clear and difficult goals under some conditions, and also warns of harm when targets are narrow. Thinking big is a start, not a method for judging whether the aim is good.",
        ],
        "week": [
            "Write your favourite reason for not starting something. Next to it, write one test of that reason.",
            "Write five strengths you can give an example of.",
            "Name one fear precisely and do one thing about it.",
            "Choose a goal one year away and a step that fits into this week.",
            "Take half an hour alone, without a screen, to think about one question.",
        ],
        "links": [
            ("The publisher's page for the book", "https://www.penguinrandomhouse.com/books/318482/the-magic-of-thinking-big-by-david-j-schwartz-phd/"),
            ("A chapter by chapter summary", "https://www.theinvestorspodcast.com/billionaire-book-club-executive-summary/the-magic-of-thinking-big/"),
            ("A short summary of three of its ideas", "https://actionablebooks.com/summaries/the-magic-of-thinking-big/"),
            ("Wikipedia on the book and its reach", "https://en.wikipedia.org/wiki/The_Magic_of_Thinking_Big"),
            ("For balance: Goals Gone Wild", "https://knowledge.wharton.upenn.edu/article/goals-gone-wild-how-goal-setting-can-lead-to-disaster/"),
        ],
    },
    "wings-of-fire": {
        "title": "Wings of Fire",
        "author": "A. P. J. Abdul Kalam with Arun Tiwari",
        "one": "The life of a boy from an island town who went on to lead rocket and missile projects, told with its teachers and its failures.",
        "why": [
            "A. P. J. Abdul Kalam was born in 1931 in Rameswaram, an island town in what is now Tamil Nadu. He became an aerospace engineer, led India's first satellite launch vehicle project, later headed a guided missile programme, and was President of India from 2002. Wings of Fire, written with Arun Tiwari and published in 1999, is his account of his life up to that period. It has been translated into many languages, and part of its childhood chapter appears in a school English textbook.",
            "For a talk on thinking big, its value is that the large aim does not arrive complete. It grows, from a boy's interest in how birds fly, through studies and jobs, some of which he did not choose, to projects far larger than one person. Along the way there are people who help and attempts that fail.",
            "It is one man's telling of his own life, not a method book. The lessons below are our own reading of episodes in it and around it. The book does not set them out as a list.",
        ],
        "ideas": [
            ("A modest start does not fix the size of the aim", [
                "Kalam describes his father as a man with neither much formal education nor much wealth, but with wisdom and generosity, and his mother as someone who fed many people besides her own family. He calls his childhood secure. It was not a childhood that pointed to rockets.",
                "As a boy he earned small sums, first by gathering tamarind seeds to sell and later by helping a cousin who distributed newspapers. The starting point matters, and it does not by itself decide the destination.",
            ]),
            ("Large thinking is often lent by someone else", [
                "His science teacher, Sivasubramania Iyer, told him that he wanted him to develop until he stood level with highly educated people in the big cities. A child may not form such a picture alone. Someone says it first.",
                "In a data team, this is a task anyone senior can do: tell a junior colleague, specifically, what you think they could become and why.",
            ]),
            ("Going away to grow", [
                "When Kalam asked to leave Rameswaram to study at the district headquarters, his father agreed, saying that he knew his son had to go away in order to grow. His mother was hesitant. Growth often asks for leaving something comfortable: a town, a team, a tool you know well.",
            ]),
            ("An aim gets sharper as you learn", [
                "Interest in birds became interest in flight. At college he studied physics, saw that physics alone would not take him to aircraft, and moved to aeronautical engineering at the Madras Institute of Technology. Later the aim moved again, from aircraft to rockets.",
                "You do not need the final form of your aim before starting. You need a direction, and the willingness to correct it.",
            ]),
            ("Learn from whoever knows", [
                "After his studies, Kalam trained at Hindustan Aeronautics Limited in Bangalore, working on the overhaul of aircraft engines. There he learned important lessons from workers who had no university degree but long practical experience. A person with a large aim cannot afford to learn only from people with impressive titles.",
                "In a data team, the support engineer who reads the failure messages every morning, or the person in operations who knows which report is really used, may know what no design document says.",
            ]),
            ("A closed door is not the end of the road", [
                "Kalam wanted to be an air force pilot. In the selection he came ninth, and there were eight places. It was a hard blow to a long wish. His work continued in engineering for the defence establishment and then in space research, where he made the contribution he is remembered for.",
                "The lesson is not that every disappointment turns out well. It is that missing one form of an aim, here flying the aircraft, may leave the wider aim, a life in flight, still open.",
            ]),
            ("Large aims belong to teams and institutions", [
                "A satellite launcher is not one person's work. Kalam was project director of the first Indian satellite launch vehicle, known as SLV-3, inside India's space organisation, with many engineers and with leaders above him. Thinking big at work usually means learning to gather people around a problem and to depend on parts you did not build.",
            ]),
            ("Failure belongs inside the plan", [
                "The first SLV-3 flight failed. The next one succeeded, eleven months later. A large aim that cannot survive a public failure will not last long. In engineering terms: expect the first attempt to teach you something, and arrange for there to be a second.",
            ]),
            ("A leader makes ambition safe", [
                "Kalam often spoke of what he learned from Satish Dhawan, the chairman of the space organisation: when there was failure, the leader took it on himself, and when there was success, he gave it to the team. People attempt hard things more readily when one failure will not be used against them.",
                "In a data team, when a bold migration goes wrong, who stands up first in the review, and what do they say?",
            ]),
            ("Aim and character together", [
                "The childhood chapter spends much of its space on people crossing social lines: friends from different religious families, a priest who defends a Muslim boy's place in class, a teacher who shares a meal across a barrier of custom. Kalam says he took honesty and self-discipline from his father and kindness from his mother. A large aim in this telling is carried by ordinary conduct.",
            ]),
        ],
        "stories": [
            ("The birds on the shore", [
                "In an interview as President, Kalam recalled being about ten. His teacher drew a bird on the blackboard and explained flight, and Kalam said that he had not understood. It turned out that the others had not either. That evening the teacher took the class to the sea shore, where they watched birds flying and the movement of their wings. Kalam said that after that day he knew his future had to be about flight.",
                "Two things made the difference: a pupil willing to say he did not understand, and a teacher who answered by taking the class to look.",
            ]),
            ("The back bench", [
                "In the fifth standard, a new teacher would not accept a Muslim boy sitting next to a Hindu priest's son, and moved Kalam to the back. Both children were upset and told their parents. The priest, Lakshmana Sastry, called the teacher and told him not to spread inequality and intolerance among children, and asked him to apologise or leave. The teacher apologised, and Kalam writes that he was changed by it.",
            ]),
            ("A meal in the kitchen", [
                "His science teacher invited him home to eat. The teacher's wife refused to serve a Muslim boy in her kitchen, so the teacher served him himself and sat beside him. He invited the boy again for the following week, saying that once you decide to change a system, such problems have to be faced. On that second visit, the wife took Kalam into her kitchen and served him with her own hands.",
            ]),
            ("The jewellery and the three days", [
                "Admission to the Madras Institute of Technology cost a thousand rupees, which his father could not provide. His sister Zohara raised it by mortgaging her gold jewellery, and Kalam resolved to redeem it from his earnings. An aim that looks personal often rests on someone else's sacrifice.",
                "At the institute he was working on an aircraft design project when his professor, Srinivasan, found the progress too slow and gave him three days to produce the design, with his scholarship at stake. He worked through the weekend and delivered, and the professor was satisfied. We tell this as a story about what he did under pressure, not as advice on how to manage people.",
            ]),
            ("1979 and 1980", [
                "On 10 August 1979 the first SLV-3 lifted off from Sriharikota and did not reach orbit; it came down in the Bay of Bengal. Kalam later recounted that shortly before launch the computer had put the countdown on hold, that experts advised going ahead, and that as mission director he decided to launch.",
                "At the press conference Dhawan faced the reporters, took responsibility and backed the team to succeed the following year. On 18 July 1980 the next vehicle placed the Rohini satellite in orbit. This time Dhawan asked Kalam to hold the press conference. Kalam retold this many times as his lesson in leadership.",
            ]),
        ],
        "swaps_head": ["Instead of asking", "Ask"],
        "swaps_title": "Change the question",
        "swaps": [
            ("Is someone like me allowed to aim at that?", "What is the next thing I would need to learn?"),
            ("I did not get the thing I wanted. Is it over?", "What was I really after, and where else does that road go?"),
            ("How do I avoid failing?", "If the first attempt fails, how will we get a second?"),
            ("Who will get the credit?", "Who will stand in front if it goes wrong?"),
        ],
        "limits": [
            "It is an autobiography written with a co-author who had worked with Kalam. It gives one view of events, and people and institutions are mostly remembered warmly.",
            "We found no substantial scholarly criticism of the book, which is not the same as there being none. Some readers say the later parts become heavy with technical and project detail, and that there is more gratitude than sharp self-criticism.",
            "One life, however admired, cannot show what causes success. Many people work as hard, with teachers as good, and do not reach such positions.",
            "Missile and nuclear programmes are matters on which people disagree. A team talk can draw lessons about learning and teamwork without asking everyone to agree about weapons.",
            "The story covers his life only up to the 1990s. It was written before he became President.",
        ],
        "week": [
            "Write down who first told you that you could do something larger than you had assumed.",
            "Tell one person, specifically, what you think they are capable of.",
            "Take one thing you say you understand, and be the one who says which part you do not.",
            "Choose one step towards your own larger aim that takes a few hours.",
            "In the next review of something that failed, begin with what you yourself could have done.",
        ],
        "links": [
            ("My Childhood: an extract from the book in a school textbook", "https://www.ssgopalganj.in/online/Class%20IX/Eng/Beehive/ch6.pdf"),
            ("Kalam on the 1979 launch failure, as reported by DNA", "https://www.dnaindia.com/india/report-chandrayaan-2-remembering-dr-kalam-s-poignant-speech-on-failure-about-1979-launch-2788120"),
            ("His student years, from a children's biography extract", "https://scroll.in/article/1077326/for-children-what-apj-abdul-kalams-years-as-an-aeronautical-engineering-student-were-like"),
            ("The SLV-3 flights", "https://en.wikipedia.org/wiki/Satellite_Launch_Vehicle"),
            ("Wikipedia on the book", "https://en.wikipedia.org/wiki/Wings_of_Fire_(autobiography)"),
        ],
    },
}
