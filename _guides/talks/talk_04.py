"""Talk 4: thinking frameworks and system thinking. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_solve():
    steps = [("1. State it", "in one sentence", BUTTER), ("2. Find the cause", "not the symptom", BLUE),
             ("3. Break it down", "into small parts", LAV), ("4. Check the fix", "did it work?", MINT)]
    b = ""
    for i, (a, c, fill) in enumerate(steps):
        x = 14 + i * 252
        b += box(x, 20, 212, 82, fill, [a, c], 16)
        if i < 3:
            b += arrow(f"M{x + 214},61 H{x + 248}")
    b += arrow("M880,106 C820,170 220,170 130,108", dash=True) + text(500, 180, "if it did not work, state the problem again", 15)
    return svg(194, "Four steps: state the problem in one sentence, find the cause, break it down, check the fix. If the fix "
                    "did not work, go back and state the problem again.", b)


def d_loops():
    b = text(250, 28, "Reinforcing: more makes more", 17) + text(750, 28, "Balancing: pulls back to a goal", 17)
    b += box(150, 46, 200, 46, ROSE, ["more failed jobs"], 15) + box(300, 150, 190, 46, "#fff", ["more manual fixes"], 14)
    b += box(10, 150, 220, 46, "#fff", ["less time to repair"], 14)
    b += arrow("M352,70 C420,90 420,120 410,146") + arrow("M300,180 H236") + arrow("M90,146 C80,120 80,90 146,70")
    b += shape("M500,20 V220", dash=True)
    b += box(650, 46, 200, 46, MINT, ["the queue grows"], 15) + box(785, 150, 200, 46, "#fff", ["someone notices"], 14)
    b += box(515, 150, 200, 46, "#fff", ["more help is added"], 14)
    b += arrow("M852,70 C915,90 915,120 905,146") + arrow("M782,180 H720") + arrow("M610,146 C590,120 590,90 646,70")
    return svg(224, "Left, a reinforcing loop: more failed jobs cause more manual fixes, which leave less time to repair, which "
                    "causes more failed jobs. Right, a balancing loop: the queue grows, someone notices, help is added and the queue shrinks.", b)


def d_andthen():
    b = box(20, 70, 220, 74, BUTTER, ["We add a retry", "to a failing job"], 15)
    b += arrow("M242,107 H282") + box(286, 70, 200, 74, MINT, ["The night", "is quiet"], 15)
    b += arrow("M488,107 H528") + box(532, 70, 200, 74, "#fff", ["Nobody looks", "at the cause"], 15)
    b += arrow("M734,107 H774") + box(778, 70, 205, 74, ROSE, ["It fails harder", "weeks later"], 15)
    b += text(264, 52, "and then?", 14) + text(510, 52, "and then?", 14) + text(756, 52, "and then?", 14)
    b += text(386, 180, "first effect: good", 15) + text(880, 180, "later effect: bad", 15)
    return svg(194, "We add a retry to a failing job. The night is quiet, then nobody looks at the cause, then it fails harder weeks later.", b)


def d_ask():
    qs = ["What is the problem, in one sentence?", "What is causing it? How do we know?", "Which part can we work on first?",
          "If we change it, and then what?", "How and when will we check?"]
    b = ""
    for i, q in enumerate(qs):
        x, y = 20 + i * 120, 10 + i * 56
        b += box(x, y, 430, 46, [BUTTER, BLUE, LAV, ROSE, MINT][i], [f"{i + 1}. {q}"], 14)
    return svg(292, "A staircase of five questions: the problem in one sentence, its cause, the part to work on first, and then what, and how to check.", b)


def d_shower():
    b = shape("M560,213 V20 H440 V38", "none") + shape("M425,38 H455 L478,58 H402 Z", BLUE)
    b += shape("M415,66 l-8,32 M440,66 l0,32 M465,66 l8,32", "none") + shape("M548,130 H572 M560,118 V142", "none")
    b += person(440, 123, "worry") + shape("M330,213 H560")
    b += box(20, 20, 250, 52, BLUE, ["\"Still cold!\"", "turns it up more"], 15) + arrow("M270,60 L380,130")
    b += shape("M620,30 V213", dash=True)
    b += person(760, 123, "worry") + shape("M700,100 q12,-22 0,-44 M790,100 q12,-22 0,-44 M820,115 q12,-22 0,-44", "none")
    b += box(850, 20, 140, 52, ROSE, ["\"Too hot!\""], 16)
    b += text(310, 245, "the warm water is still in the pipe", 15) + text(800, 245, "a minute later", 15)
    return svg(258, "A person in a cold shower turns the tap up again because the warm water has not arrived yet. A minute later it is far too hot.", b)


def d_hammer():
    b = person(150, 100) + shape("M172,132 L250,100") + shape("M232,76 L286,98 L274,122 L222,100 Z", LAV)
    b += box(20, 8, 330, 48, BUTTER, ["\"My favourite tool!\""], 16)
    b += shape("M330,200 H920")
    for x, label in ((420, "screw"), (590, "glass"), (760, "egg")):
        if label == "screw":
            b += shape(f"M{x},200 V140 M{x - 18},140 H{x + 18} M{x - 10},155 L{x + 10},162 M{x - 10},172 L{x + 10},179", "none")
        elif label == "glass":
            b += shape(f"M{x - 28},130 L{x - 18},200 H{x + 18} L{x + 28},130 Z", BLUE) + shape(f"M{x - 8},140 L{x + 6},165 L{x - 4},190", "none")
        else:
            b += shape(f"M{x},145 C{x + 32},150 {x + 34},200 {x},200 C{x - 34},200 {x - 32},150 {x},145 Z", "#fff")
        b += text(x, 228, label, 16)
    return svg(242, "A cheerful person raises a hammer, their favourite tool, towards a screw, a glass and an egg.", b)


def d_mop():
    b = shape("M300,40 H780", "none") + shape("M300,62 H780", "none") + shape("M540,62 l-6,16 l12,0 Z", BLUE)
    b += shape("M540,100 l-6,16 l12,0 Z", BLUE) + shape("M540,140 l-6,16 l12,0 Z", BLUE)
    b += shape("M440,196 C460,172 640,172 670,196 C640,214 470,214 440,196 Z", BLUE)
    b += person(300, 105, "worry") + shape("M322,137 L430,195 M418,205 L446,185", "none")
    b += box(20, 20, 240, 52, BUTTER, ["\"I mopped it", "again today.\""], 15)
    b += box(790, 22, 195, 52, ROSE, ["the leak"], 16) + arrow("M788,50 L560,60")
    return svg(226, "A tired person mops a puddle again while a pipe above keeps leaking into it.", b)


def d_blame():
    b = shape("M20,200 H980")
    for i, (x, label) in enumerate([(100, "Monday: A"), (340, "March: B"), (580, "June: C")]):
        b += person(x, 80, "worry") + text(x + 30, 224, label, 15) + shape(f"M{x + 28},200 V172 H{x + 90} V200 Z", ROSE)
        b += text(x + 59, 160, "bump!", 14)
    b += box(20, 6, 300, 46, "#fff", ["\"Be more careful!\""], 16)
    b += person(860, 80, "flat") + box(700, 6, 285, 46, MINT, ["\"Why is the step there?\""], 15)
    return svg(238, "Three different people trip over the same step in three different months. One voice says be more careful. "
                    "Another asks why the step is there.", b)


TALK = {
    "n": 4, "slug": "frameworks-and-systems", "title": "Thinking frameworks and system thinking",
    "description": "Solve a problem in four steps, see feedback loops and delays, and ask what happens next before you change anything.",
    "lede": "A framework is a good question that you remember to ask. System thinking is remembering that your change lands in something connected, which will answer back. We need both.",
    "sections": [
        {"h": "Message 1: solve the problem in four steps", "draw": d_solve, "cap": "A simple loop. Most trouble starts when step 1 is skipped.", "paras": [
            "State the problem in one sentence that names who is affected and what happens. \"The pipeline is bad\" is not yet a problem. \"The finance team gets yesterday's sales after their morning meeting\" is.",
            "Then find the cause, split the work into parts small enough to try, and decide before the fix how you will know it worked."]},
        {"h": "Message 2: look for loops and delays", "draw": d_loops, "cap": "A feedback loop is a chain of effects that comes back to where it started.", "paras": [
            "A reinforcing loop makes a change bigger and bigger. A balancing loop pushes things back towards a level or a goal.",
            "A delay is the time between an action and its result. With a delay, we often act again before the first action has shown anything, and then we overshoot."]},
        {"h": "Message 3: ask \"and then what?\"", "draw": d_andthen, "cap": "Made-up example. The first effect is the one we planned.", "paras": [
            "Before a change, ask who will behave differently because of it, and then what happens. Ask it two or three times.",
            "Our page of eight thinking frameworks covers this and seven other questions, each with a picture. It is listed under free reading below."]},
    ],
    "steps_title": "Five questions on one sheet of paper",
    "steps": ["What is the problem, in one sentence?", "What is causing it, and how do we know?", "Which part can we work on first?",
              "If we change it, and then what?", "How and when will we check that it worked?"],
    "steps_draw": (d_ask, "Write the answers down. A blank line shows what to find out next."),
    "example": [("The complaint", "\"The morning report is always late.\""),
                ("One sentence", "The depot planner gets stock figures after the trucks have been assigned."),
                ("The cause", "One source file often arrives late, and the whole load waits for it."),
                ("And then what?", "Loading without that file would be on time, but some depots would show old figures that look new."),
                ("Fix and check", "Load the rest, mark the late depots clearly, and count for two weeks how often the planner had what was needed.")],
    "traps": [("The cold shower", d_shower, "When results are delayed, pushing harder overshoots.", "Make one change, wait as long as the delay, then judge."),
              ("The favourite hammer", d_hammer, "A tool we know well starts to look right for every problem.", "Say the problem first, then name two possible tools."),
              ("Mopping every morning", d_mop, "A quick fix that works makes it easier never to repair the cause.", "Each time you patch, write down the cause and give it a date."),
              ("\"Be more careful\"", d_blame, "If different people make the same mistake, look at the setup around them.", "Ask what made the mistake easy, and change that.")],
    "action": "Pick one problem that keeps coming back. Draw the loop that brings it back on one sheet, mark any delay, and show it to one colleague.",
    "plan": [("2", "Ask who has been scalded or frozen by a slow shower tap"), ("3", "The four steps, on a real problem"),
             ("4", "Loops and delays, and draw one together"), ("2", "And then what?"), ("2", "The other traps"), ("2", "The five questions and the action")],
    "free": [("On this site: eight thinking frameworks, one picture each", "/how-we-work/thinking-frameworks/"),
             ("Donella Meadows: Dancing with Systems", "https://donellameadows.org/archives/dancing-with-systems/"),
             ("Donella Meadows: Leverage Points, places to intervene in a system",
              "https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/"),
             ("Farnam Street: mental models", "https://fs.blog/mental-models/")],
}


SYSTEMS = {
    "title": "Thinking in Systems: A Primer",
    "author": "Donella H. Meadows",
    "one": "Behaviour that keeps coming back is usually produced by the way things are connected, so look at the structure before you blame an event or a person.",
    "why": [
        "When something goes wrong we tend to look for the last event and the nearest person. The job failed because of a bad file. The release was late because someone was slow. Often that is true and still not useful, because next month a different file and a different person produce the same result.",
        "Meadows was a scientist who worked on models of environment and economy, and a lead author of The Limits to Growth in 1972. This primer, meaning a first introduction, was published in 2008, after her death, from a draft edited by Diana Wright. It explains with little mathematics how connected things behave over time.",
        "A system, in her sense, is a set of parts, connected in some way, that produces its own pattern of behaviour. It has three things: the parts, the connections and a purpose. We usually notice the parts. The connections and the purpose often matter more. Replace every member of a football team and it is still a football team. Change the rules or the aim and it is something else. A data platform is a system too, and so is the team that runs it.",
    ],
    "ideas": [
        ("Stocks and flows", [
            "A stock is anything that builds up and can be counted at a moment: water in a tub, money in an account, open tickets, trust. A flow is what fills it or drains it: the tap and the drain, tickets opened and tickets closed.",
            "Two plain facts follow, and both are easy to forget. A stock rises when more comes in than goes out, so you can lower it by draining faster or by filling more slowly. And a stock changes gradually, because flows take time. That makes stocks into buffers that protect us from shocks, and also the reason that problems built up over a year do not disappear in a week.",
            "In a data team, the backlog of data quality problems is a stock. Hiring someone to close issues widens the drain. Checking data where it enters narrows the tap. It is worth asking which one a proposal does.",
        ]),
        ("Two kinds of feedback loop", [
            "A feedback loop exists when the level of a stock affects its own flows. A balancing loop tries to keep the stock near a goal. A thermostat is the usual example: the room cools, the heating starts, the room warms, the heating stops.",
            "A reinforcing loop adds more of what is already there. Money earning interest, a growing population and a spreading rumour are examples. Reinforcing loops give growth, and also runaway decline.",
            "Real systems have many loops at once, and which one is in charge can change. A new product may grow quickly through word of mouth until support cannot keep up, and then a balancing loop takes over.",
        ]),
        ("Delays and overshoot", [
            "Information takes time to arrive, decisions take time to make, and actions take time to work. In a balancing loop these delays cause swings: we correct, see nothing, correct again, and then receive both corrections at once.",
            "Meadows works through a car dealer who orders new cars according to recent sales. Because noticing a change, ordering and delivery all take time, stock on the lot swings up and down. The natural response is to react faster and harder. In her example that makes the swings worse. Responding more gently calms them.",
            "In a data team, adding compute again and again while a slow cause is still working its way through, or changing a metric definition before the last change has been understood, are the same pattern.",
        ]),
        ("Why systems surprise us", [
            "We see events, but the useful picture is the behaviour over time. A graph of the last year tells more than the story of last night. We also tend to expect effects in proportion to causes. Traffic shows otherwise: more cars change little for a while, and then speed falls sharply.",
            "We draw boundaries around the part we know, and the surprise arrives from outside the line. Meadows also stresses limits. At any moment one thing is the scarcest, and adding more of anything else does not help. When that limit is removed, another takes its place.",
            "Finally there is bounded rationality: people act sensibly on what they can see, and the total can still be harmful. Her kind of example is fishers who do not know how many fish are left or how many others will catch today. Replacing the people rarely helps. Changing what they can see often does.",
        ]),
        ("What makes systems work well", [
            "Meadows names three strengths. Resilience is the ability to recover after a shock, which usually depends on spare capacity and on more than one way of correcting. Self-organisation is the ability to learn and to build new structure. Hierarchy, meaning smaller systems nested inside larger ones, lets each part manage itself without drowning in information.",
            "Each can be damaged by short-term tidiness. Removing every spare hour and every second way of doing something looks efficient until the day something breaks. And a part that does well for itself while harming the whole is a fault in the hierarchy: a team that meets its own target by passing bad data to the next team is an example of ours.",
        ]),
        ("Traps that repeat, and ways out", [
            "Some structures appear again and again. In policy resistance, several groups pull towards different goals and each push is cancelled by the others; the way out is to look for a goal they can share. In the tragedy of the commons, a shared resource is worn out because each user gains fully and pays only part of the cost; ways out include agreed rules, quotas or charges.",
            "In drift to low performance, the standard is set by recent results, so it slides; keep the standard fixed, or set it from your best results. In escalation, each side tries to outdo the other; stop, or agree limits. In success to the successful, winners get the means to win more; level the field from time to time.",
            "In shifting the burden, a helper's quick fix weakens the system's own ability to cope; rebuild that ability and then withdraw the help. In rule beating, people satisfy the wording and defeat the purpose; treat it as a message that the rule needs rethinking. In seeking the wrong goal, the system delivers exactly what you measure; measure what you really want.",
        ]),
        ("Leverage points: where to push", [
            "A leverage point is a place where a small change can alter much. In a well-known essay Meadows ranks twelve of them. Near the weak end are numbers: budgets, thresholds, targets. We spend most of our argument there.",
            "Stronger are changes to feedback and information: who learns what, and how soon. Stronger still are the rules, then the ability of the system to change its own structure, then its goal. At the top is the mindset from which the goal comes, and the ability to hold any mindset lightly. The higher the lever, the more resistance to expect. She calls the order tentative, with exceptions.",
        ]),
        ("Living with systems", [
            "Meadows does not promise control. Her essay Dancing with Systems advises watching how a system really behaves before changing it, saying your model of it out loud so that others can challenge it, protecting the flow of honest information, and learning through small experiments.",
            "She also asks us to attend to what matters and not only to what can be counted, and to work for the good of the whole. Systems thinking can show where to look. It cannot decide what we ought to want.",
        ]),
    ],
    "stories": [
        ("The meter in the hall", [
            "Meadows passes on a story, and tells it as a story that was going round, about a group of identical houses. In some the electricity meter was in the basement. In others it was in the front hall, where people could see it as they came and went.",
            "In the story, the houses with the visible meter used 30 percent less electricity. No price changed and nobody was ordered to do anything. A missing piece of feedback had been put where the people who acted could see it.",
            "A team version, which is our own and made up: show each team the running cost of its jobs on the page where it changes them.",
        ]),
        ("Publishing the emissions", [
            "From 1986 the United States required factories releasing hazardous air pollutants to report them publicly every year. There was no new limit and no fine, only information. Meadows says that by 1990 emissions had dropped by 40 percent.",
            "A list of the ten largest polluters appeared, and she mentions a chemical company that cut its emissions sharply in order to get off it. The change was in who could see what.",
        ]),
        ("The college thermostats", [
            "Meadows describes a college that moved control of room temperature from the rooms to a central point. Temperatures then swung more, and corrections became slower.",
            "The people who felt the heat or cold could no longer act on it directly. When a decision moves far from the person who sees its effect, the feedback loop becomes longer and weaker. A central team that owns every data fix can face the same difficulty.",
        ]),
        ("The market sellers", [
            "An aid worker in Guatemala, Nathan Gray, looked at what market sellers were already doing before deciding what help to offer. They were creating work for themselves.",
            "What they needed was small affordable loans and classes in reading and accounts, rather than outside factories. Meadows draws the lesson that we should understand what already keeps a system going before we override it. For a new joiner: find out why the odd manual step exists before removing it.",
        ]),
    ],
    "swaps": [
        ("Who made this mistake?", "What in the setup makes this mistake likely?"),
        ("How do we clear the backlog?", "What fills it, what drains it, and which can we change?"),
        ("Why is nothing happening yet? Shall we do more?", "How long is the delay, and have we waited that long?"),
        ("What should the target number be?", "Who cannot see the result of their own actions?"),
    ],
    "limits": [
        "Meadows herself says that her list of leverage points is tentative, that its order can be argued, and that each item has exceptions. It is a prompt for thought, not a measured ranking.",
        "It is a primer. At least one commentator notes that it gives no firm procedure for deciding where a system's boundary lies or for testing whether a drawing of loops is correct. A neat diagram can be wrong, so check it against what really happened.",
        "One review found it somewhat dated, because it does not engage with later research on resilience.",
        "Her trap names are helpful, but our own caution is that once you know them you may see them everywhere. Describe what is actually happening before you give it a name.",
        "Many of the examples come from environment, economy and public policy. Applying them to software teams, as we do here, is our own step.",
    ],
    "week": [
        "Choose one number your team watches. Name what flows into it and what flows out.",
        "Draw one loop that affects it, with arrows, and mark where there is a delay.",
        "Find one person who acts without seeing the result of the action, and show them the result.",
        "Ask a colleague to say what is wrong with your drawing.",
    ],
    "links": [
        ("Meadows: Leverage Points", "https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/"),
        ("Meadows: Dancing with Systems", "https://donellameadows.org/archives/dancing-with-systems/"),
        ("A summary of the book's ideas and traps", "https://howtoes.blog/2025/06/27/thinking-in-systems-complete-book-summary-all-key-ideas/"),
        ("A short review", "https://anthroecology.org/thinking-systems/"),
        ("About the book", "https://en.wikipedia.org/wiki/Thinking_In_Systems:_A_Primer"),
    ],
}


MODELS = {
    "title": "The Great Mental Models, Volume 1: General Thinking Concepts",
    "author": "Shane Parrish and Rhiannon Beaubien",
    "one": "Nine general tools for seeing a problem more clearly, drawn from several fields and explained with stories.",
    "why": [
        "A mental model is a simple picture of how something works that you carry in your head and use to decide. Everyone has them. The trouble is that we often have only a few, learned in our own trade, and we use them on everything.",
        "The book comes from Farnam Street, the site and company associated with Parrish. It takes up an idea made popular by the investor Charlie Munger: collect the big ideas from many fields and connect them, so that you can look at one situation in more than one way. Volume 1 covers nine general ones.",
        "Treat them as questions, not as laws. None of them solves a problem alone. Each one makes you look at a part of the problem you might have passed over. The page of eight frameworks on this site overlaps with some of them; the two lists are different and can be used together.",
    ],
    "ideas": [
        ("The map is not the territory", [
            "Every description leaves things out. That is what makes it useful: a map as detailed as the land would be no help. The London Underground map is excellent for a passenger and of little use to the person driving the train.",
            "The danger is forgetting that it is a map. A map can be out of date, and it reflects what its maker cared about. So ask who made it, for what purpose, and when it was last compared with reality.",
            "In a data team, a dashboard, an architecture diagram and a data model are all maps. A report may say that all loads succeeded while a user is looking at last week's figures.",
            "Maps can also change the land. If people are judged by what a dashboard shows, they will work on what it shows, and what it leaves out may be neglected.",
        ]),
        ("Circle of competence", [
            "This is the area where you have real, tested knowledge. Its size matters less than knowing where its edge is. Outside the edge, confidence often stays high after competence has gone.",
            "Staying inside does not mean never learning. It means saying \"I do not know this yet\", asking someone who does, and widening the circle slowly with practice and feedback.",
            "The book contrasts someone who has lived in a place all their life with a stranger passing through. The stranger can learn a few facts quickly and mistake them for knowledge of the place. In a team, the person who has run a system through several bad nights knows things that are not in its documentation.",
        ]),
        ("First principles", [
            "Separate what must be true from what is merely usual. Then build your answer up from the first group. Two simple tools help: keep asking why, and ask for the evidence behind each assumption.",
            "Farnam Street's essay on this uses the high jumper Dick Fosbury. Jumpers went over the bar facing it. Fosbury asked what the rules actually required, found that nothing required that, went over backwards and won Olympic gold in 1968.",
            "In a data team, \"this report must be real-time\" is often a habit of speech. What must be true may be only that the figures are correct before a meeting.",
        ]),
        ("Thought experiments", [
            "Test an idea in the imagination when a real test is impossible, costly or dangerous. State the situation clearly, change one thing and follow the consequences with care.",
            "The philosopher John Rawls asked people to design the rules of a society without knowing what place they would have in it. A team version of ours: design the on-call rota as if you did not know whether you would be the new joiner.",
        ]),
        ("Second-order thinking", [
            "The first effect of an action is what you intended. The second-order effects are what follows from the first. Ask \"and then what?\", and think about how it looks after ten days, ten months and ten years.",
            "The book's cases include giving antibiotics to farm animals to help them grow, which also encourages bacteria that resist antibiotics. Farnam Street adds that some choices are unpleasant first and good later, such as paying down technical debt, which is our example.",
        ]),
        ("Probabilistic thinking", [
            "Most decisions are made without certainty. Estimate how likely each outcome is, and change the estimate when you learn something. Start from the base rate, meaning how often such a thing happens in general. A risk that doubles from very small may still be very small.",
            "Also watch the rare, very large event. An average can hide it. And two things that move together may not cause each other.",
            "In a data team, \"this will probably work\" is hard to check. \"About seven chances in ten, and here is what would change my number\" can be discussed.",
        ]),
        ("Inversion", [
            "Turn the question round. Instead of \"how do we make this launch succeed?\", ask \"what would surely make it fail?\" and avoid those things. The mathematician Carl Jacobi is remembered for advising: invert, always invert.",
            "It works because listing ways to fail is often easier and more concrete than describing success. Removing a cause of trouble can also be safer than adding a clever improvement.",
        ]),
        ("Occam's razor", [
            "When several explanations fit the facts, begin with the one that needs the fewest assumptions. Doctors have a saying for this: when you hear hoofbeats, think of horses before zebras.",
            "It is a rule for where to look first, not a proof. Some things really are complicated. In a data team, when a total is suddenly wrong, check for a duplicated or missing load before suspecting a fault in the database engine.",
        ]),
        ("Hanlon's razor", [
            "Do not explain by bad intention what can be explained by a mistake, haste or not knowing. A driver who cut in front of you most likely did not see you.",
            "It keeps people talking. \"They changed the column to break our report\" ends a conversation; \"they may not know we use that column\" starts one. It does not mean that nobody ever acts badly.",
        ]),
    ],
    "stories": [
        ("Using several together", [
            "This one is made up and is ours. A team plans to move its nightly loads to a new tool. The map: the list of jobs they hold is three months old, so they compare it with what actually ran last week and find two jobs nobody listed.",
            "Inversion: what would surely make the move fail? Switching everything on one night with no way back. And then what: if both old and new run for a while, the numbers can be compared, but someone must be named to look at the differences and to switch the old one off.",
            "Circle of competence: nobody has run the new tool in production, so they ask someone who has. Probability: they say the first month will probably bring surprises and plan time for them. None of this needed all nine models. It needed three or four, used before the work started rather than after.",
        ]),
        ("The nurse who counted", [
            "Florence Nightingale worked in military hospitals during the Crimean War. Her figures showed that disease linked to poor conditions was killing far more soldiers than battle wounds.",
            "The book places her under inversion. Alongside the question of how to cure people sits the reverse one: what is killing them that we could remove? Better sanitation reduced deaths. In our work, the matching question is what we could stop doing before we ask what to add.",
        ]),
        ("The stomach that was supposed to be clean", [
            "For a long time, doctors held that bacteria could not live in the acid of the stomach, and ulcers were blamed on things such as stress.",
            "Robin Warren and Barry Marshall questioned that assumption and showed that a bacterium, Helicobacter pylori, causes most ulcers. They received a Nobel Prize in 2005. The book uses this to show first principles: something everyone knew was an assumption that had not been properly tested.",
        ]),
        ("The shop owner who knew her edge", [
            "Rose Blumkin came to the United States from Russia, spoke little English, and built a very large furniture business in Nebraska. Warren Buffett has told her story.",
            "She understood cash, furniture and property. She did not claim to understand shares, and stayed away from them. Knowing where her knowledge stopped was part of her strength.",
        ]),
        ("The officer who did not assume the worst", [
            "In 1962, during the Cuban Missile Crisis, a Soviet submarine was out of contact and under pressure from American ships. Officers on board considered firing a nuclear torpedo.",
            "One officer, Vasily Arkhipov, did not agree to the launch. The book uses his story under Hanlon's razor: the signals above did not have to mean that war had begun. His part became known only decades later. Accounts of events on board vary, so retell it with that care.",
        ]),
        ("The call centre and the data", [
            "Farnam Street's essay on maps tells of Amazon. Reports showed that customers waited less than a minute for help, while customers complained of long waits.",
            "During a review of those reports, Jeff Bezos phoned the line himself and waited more than ten minutes. The measurement was at fault. When a number and many people disagree, check how the number is made.",
        ]),
        ("The bounty on snakes", [
            "A story often told, and used in the book for second-order thinking: a government in colonial Delhi paid for dead cobras, people began breeding cobras to collect the money, and the problem grew.",
            "It is a clear picture of how a reward can produce the opposite of its aim. It is also poorly documented, and historians treat it as doubtful. Tell it as a parable. A better recorded case of the same pattern is a rat-tail bounty in Hanoi in 1902, studied by the historian Michael Vann.",
        ]),
    ],
    "swaps": [
        ("What does the dashboard say?", "How is that number made, and who has checked it against what people see?"),
        ("Can we make this succeed?", "What would surely make it fail, and are we doing any of it?"),
        ("Will it work?", "How likely is it, and what would change our estimate?"),
        ("Why did they do this to us?", "What did they know, and what did they not know, when they did it?"),
    ],
    "limits": [
        "Cedric Chin, writing about mental model lists in general, argues that the models experts rely on are largely learned by practice and cannot be passed on fully in writing. Reading about a model is not the same as being able to use it.",
        "The stories are chosen to show each model working. They do not show how often it misleads, or which model to pick when two disagree.",
        "A reviewer who liked the book notes that much of the material is free on the Farnam Street website, so buy it if you want it in one printed place.",
        "Some stories are tidier than the history, the snake bounty above being the clearest case. Check a story before you repeat it as fact.",
        "We did not find a controlled study showing that learning these models improves decisions.",
    ],
    "week": [
        "Take one decision you must make this week and try just two models on it: inversion and \"and then what?\".",
        "Write one thing inside your circle of competence and one just outside it. Ask someone about the second.",
        "Pick one report you trust and compare one of its numbers with what you can observe directly.",
        "When something annoys you, write two explanations that involve no bad intention.",
    ],
    "links": [
        ("Farnam Street: the mental models explained", "https://fs.blog/mental-models/"),
        ("Farnam Street: the map is not the territory", "https://fs.blog/map-and-territory/"),
        ("Farnam Street: second-order thinking", "https://fs.blog/second-order-thinking/"),
        ("A reader's review", "https://rationalwalk.com/farnam-streets-great-mental-models/"),
        ("A critical essay on learning mental models", "https://commoncog.com/the-mental-model-fallacy/"),
    ],
}

BOOKS = {"thinking-in-systems": SYSTEMS, "the-great-mental-models": MODELS}
