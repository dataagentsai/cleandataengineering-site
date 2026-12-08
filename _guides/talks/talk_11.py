"""Talk 11: effective leader, debriefs and feedback. Content only; _guides/team_talks.py renders it."""
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, person, shape, svg, text


def d_both():
    b = person(500, 82) + text(500, 198, "you, in one week", 16)
    b += box(30, 40, 300, 70, BUTTER, ["When you lead:", "give room and back people"], 16)
    b += box(670, 40, 300, 70, BLUE, ["When you follow:", "say what you see, then help"], 16)
    b += arrow("M462,104 C420,110 390,100 336,82") + arrow("M538,104 C580,110 610,100 664,82")
    b += box(230, 216, 540, 46, MINT, ["Both ways: keep the door open for the next person"], 16)
    return svg(276, "The same person leads at some moments and follows at others. When leading, give room and back people. "
                    "When following, say what you see and help. Both ways, keep the door open for the next person.", b)


def d_three():
    b = box(340, 16, 320, 62, MINT, ["Control", "who decides"], 17)
    b += box(40, 138, 340, 62, BLUE, ["Competence", "do they know enough?"], 17)
    b += box(620, 138, 340, 62, BUTTER, ["Clarity", "do they know what it is for?"], 17)
    b += arrow("M250,136 L360,82") + arrow("M750,136 L640,82")
    b += text(500, 232, "hand over control only as the two supports grow", 16)
    return svg(246, "Control, meaning who decides, rests on two supports: competence and clarity of purpose.", b)


def d_debrief():
    cards = [("1. Meant", "What did we intend?", BUTTER), ("2. Happened", "What did happen?", BLUE),
             ("3. Why", "Why the difference?", LAV), ("4. Next", "What will we change?", MINT)]
    b = ""
    for i, (n, q, fill) in enumerate(cards):
        x = 20 + i * 250
        b += box(x, 20, 210, 80, fill, [n, q], 14)
        if i < 3:
            b += arrow(f"M{x + 212},60 L{x + 246},60")
    b += arrow("M875,104 C750,170 250,170 125,106", dash=True)
    b += text(500, 182, "next time, start by reading the last change", 16)
    return svg(196, "A short debrief in four questions: what we meant to happen, what happened, why, and what we will change. "
                    "The next piece of work starts by reading that change.", b)


def d_queue():
    b = person(110, 100, "worry") + shape("M50,150 H200 V164 H50 Z", BUTTER) + shape("M62,164 V196 M188,164 V196")
    b += box(20, 14, 270, 48, "#fff", ["\"Leave it, I will decide.\""], 15)
    for x in (420, 560, 700, 840):
        b += person(x, 100, "flat") + box(x - 38, 44, 76, 32, BUTTER, ["? ? ?"], 15)
    b += text(630, 222, "waiting for the one person who decides", 17)
    return svg(236, "A tired leader sits at a desk saying leave it, I will decide, while four people with questions wait in a line.", b)


def d_switch():
    b = person(110, 90, "flat") + person(890, 90, "flat")
    b += box(20, 12, 340, 48, BUTTER, ["\"Your change broke the report.\""], 15)
    b += box(640, 12, 340, 48, ROSE, ["\"You never tell me anything!\""], 15)
    for x, fill, label in ((250, BUTTER, "the report"), (590, ROSE, "being told")):
        b += box(x, 116, 160, 48, fill, [label], 16)
        for wx in (x + 35, x + 125):
            b += f'<circle cx="{wx}" cy="176" r="11" fill="#fff" stroke="#111" stroke-width="1.8"/>'
    b += shape("M180,189 H820") + arrow("M244,100 H180") + arrow("M756,100 H820")
    b += text(500, 224, "two trains leaving in opposite directions", 17)
    return svg(238, "One person says your change broke the report. The other answers you never tell me anything. "
                    "Two trains labelled the report and being told drive away from each other.", b)


def d_silent():
    b = ""
    for x in (100, 240, 380):
        b += person(x, 66)
    b += shape("M40,118 H440 V134 H40 Z", BUTTER) + shape("M52,134 V164 M428,134 V164")
    b += box(120, 4, 240, 34, MINT, ["\"Agreed.\"  \"Yes.\""], 15)
    b += text(240, 188, "in the meeting", 17)
    b += shape("M500,10 V200", dash=True)
    b += person(650, 66, "worry") + person(840, 66, "worry")
    b += box(560, 4, 380, 34, ROSE, ["\"That plan will never work.\""], 15)
    b += text(745, 188, "in the corridor afterwards", 17)
    return svg(202, "Three people around a table say agreed and yes. Afterwards two of them say in the corridor that the plan will never work.", b)


def d_culprit():
    b = person(180, 90, "flat") + person(460, 90, "flat") + person(760, 90, "worry")
    b += arrow("M215,122 L720,108") + arrow("M492,134 L715,134")
    b += box(40, 12, 280, 48, BUTTER, ["\"Who did this?\""], 16)
    b += box(640, 12, 300, 48, "#fff", ["\"Next time I hide it.\""], 15)
    b += text(460, 214, "one name found, the cause still there", 17)
    return svg(228, "Two people point at a third and ask who did this. The third person thinks that next time they will hide it.", b)


TALK = {
    "n": 11, "slug": "effective-leader", "title": "Effective leader: debriefs and feedback",
    "description": "Build a curious team: hand over decisions with care, take feedback well, disagree openly, still deliver and hold a short debrief.",
    "lede": "A leader's work is to help other people grow. That means a positive, curious and energetic place to learn, where you give, keep the door open for others, and back each other. You are a leader at some moments and a follower at others, often on the same day.",
    "sections": [
        {"h": "Leader and follower, both", "draw": d_both, "cap": "Leadership is something you do, with or without the title.", "paras": [
            "You may lead a review in the morning and follow someone newer than you in the afternoon. Both roles need practice, and both can make others stronger."]},
        {"h": "Message 1: make a place where people want to learn", "paras": [
            "Bring energy and curiosity. Ask before you judge. Treat a question as welcome, and an honest \"I do not know\" as the start of something."],
         "bullets": [
             "Give first: time, an explanation, credit by name, an introduction.",
             "Keep the door open: invite the quiet person, the newcomer and the person outside the team.",
             "Back each other: when someone takes a fair risk and it goes wrong, stand beside them and learn from it together.",
             "Grow each other: each person teaches one thing and learns one thing."]},
        {"h": "Message 2: hand over decisions, and let people disagree", "draw": d_three,
         "cap": "The three supports in David Marquet's account of leading a submarine.", "paras": [
             "Replace \"may I?\" with \"I intend to, because\". The person thinks the decision through, and you can still say stop.",
             "Ask for disagreement before the decision, hear the least comfortable view first, and write it down. Once the decision is made, support it and do the work well, even if you argued for something else. If new facts appear, raise them openly."]},
        {"h": "Message 3: learn together, through feedback and debriefs", "paras": [
            "Before you give or ask for feedback, say which kind it is. A person who hoped for thanks and receives a grade will hear neither.",
            "After a piece of work, hold a short debrief. A 2013 review of earlier studies by Tannenbaum and Cerasoli (46 samples, 2,136 people) found that debriefs improved effectiveness by about 25% on average. That is an average, and how a debrief is run matters."],
         "table": (["Kind of feedback", "What it does", "You might ask"], [
             ("Appreciation", "Shows that effort was seen", "What did you notice that helped?"),
             ("Coaching", "Helps you improve", "What is one thing I should do differently?"),
             ("Evaluation", "Tells you where you stand", "How am I doing against what is expected?")])},
    ],
    "steps_title": "A ten-minute debrief",
    "steps": ["Say that the aim is to learn, not to blame. The most senior person speaks last.",
              "What did we mean to happen?",
              "What did happen? Stick to what people saw.",
              "Why was there a difference? Look at the system as well as the person.",
              "What changes next? Name one change, one owner and one date."],
    "steps_draw": (d_debrief, "Four questions. Use it after good results too."),
    "example": [("Meant", "The new daily load would finish before the 7 a.m. report."),
                ("Happened", "It finished at 8.20 on two days, and a manager saw old figures."),
                ("Why", "One source file arrived late, and nothing told anyone it was missing."),
                ("Next", "A newer engineer says: \"I intend to add an alert at 6 a.m., because we then have an hour to act.\" Owner and date written down."),
                ("Follow-up", "Next week, two minutes: did the alert work?")],
    "traps": [("The answer machine", d_queue, "Quick answers feel helpful and teach the team to wait.", "Ask \"what do you intend to do, and why?\" before giving your view."),
              ("Two conversations at once", d_switch, "A reply with a different complaint leaves both unsolved.", "Name both topics, then take one at a time."),
              ("Yes in the room, no outside it", d_silent, "Silence is not agreement.", "Ask for the risks before deciding, and invite the lowest vote to speak first."),
              ("Hunting the culprit", d_culprit, "If a debrief finds someone to blame, people stop telling you things.", "Ask what made the mistake easy to make.")],
    "action": "Ask one colleague: \"What is one thing I could do that would help you more?\" Thank them, try it for a week, and tell them what happened.",
    "plan": [("2", "Ask who helped each person grow, and what that person did"), ("3", "Leader and follower, and the learning atmosphere"),
             ("4", "Handing over decisions, disagreement and the three kinds of feedback"), ("2", "The traps"),
             ("3", "Debrief one small recent event together"), ("1", "The one action")],
    "free": [("David Marquet: resources on intent-based leadership", "https://davidmarquet.com/intent-based-leadership-resources/"),
             ("Sheila Heen's talk on using feedback to learn (video)", "https://www.youtube.com/watch?v=FQNbaKkYk_Q"),
             ("Heen and Stone: Find the Coaching in Criticism", "https://www.triadconsultinggroup.com/perspectives/find-the-coaching-in-criticism"),
             ("Tannenbaum and Cerasoli: the debrief research (summary)", "https://pubmed.ncbi.nlm.nih.gov/23516804/")],
}

BOOKS = {
    "turn-the-ship-around": {
        "title": "Turn the Ship Around!",
        "author": "L. David Marquet",
        "one": "A submarine captain stops giving all the orders and works to make leaders at every level.",
        "why": [
            "Most of us learned a simple picture of leadership. One person knows, decides and tells. Others carry it out. Marquet calls this leader-follower. It can work for simple, repeated tasks, but it wastes most of what people can think of, and it makes the whole group only as good as the person at the top.",
            "He offers another picture, which he calls leader-leader: people at every level think, decide within their area and take responsibility. The book is his account of trying this on the USS Santa Fe, a nuclear submarine he commanded from 1999. By the account of Marquet and his publisher, the ship had poor morale, performance and retention when he arrived, and later ranked among the best.",
            "A submarine looks like an odd place to look for freedom at work. That is partly why the story is useful. Mistakes there can be deadly, rules are many, and rank is clear. If some control could move down in such a place, it is worth asking what could move down in a software or data team.",
        ],
        "ideas": [
            ("Followers wait, and that is a risk", [
                "People who are trained to follow tend to stop checking. They assume that someone above has thought about it. The leader, in turn, becomes the only safety check. This is tiring for the leader and dangerous for the work.",
                "A leader can also make this worse by being very good. If every hard question goes to one expert, the team looks strong while the expert is there and weak when they leave. Marquet asks whether you are building the unit for your own time in charge or for after it.",
                "In a data team, this looks like one person who approves every change to production, while the author of the change no longer reads it carefully because \"the reviewer will catch it\".",
            ]),
            ("Move the decision to where the information is", [
                "The usual habit is to send information up until it reaches someone with authority. Marquet suggests the reverse: give authority to the person who already has the information.",
                "He treats this as a change to written rules, not only to attitudes. Find the exact line in a procedure that says who may decide, and change it. A speech about empowerment changes little if the approval form still needs the same signatures. He reports that his own early speeches changed nothing while he was still the one controlling everything.",
                "One exercise from the book asks senior people to finish the sentence \"When I think about handing over this decision, I worry that...\". The worries are then handled one by one. Readers' notes say they usually turn out to be about skill or about unclear goals, which are the next two ideas.",
                "In a data team, you might write down who may roll back a failed release, who may rerun a pipeline, and who may change an alert threshold.",
            ]),
            ("Say \"I intend to\"", [
                "On the Santa Fe, officers stopped asking \"request permission to\" and began saying \"I intend to\", followed by the reasons. In a podcast, Marquet describes a full statement as the action, why it is safe or technically sound, and why it serves the mission. The captain could still object. If he did not, the officer went ahead.",
                "The words are small and the effect is large. To state an intention with reasons, you must think about what the person above you would check. You practise their job before you have it. The listener also learns something: where the reasoning is weak, and where more teaching is needed.",
                "It helps to see this as a scale rather than a switch. A new person may start by saying what they see. Later they recommend an action. Later still they state an intention and act unless stopped. Different people, and different decisions, can sit at different points.",
                "In a data team: \"I intend to backfill last week's data tonight, because the fix is tested on a copy, the run can be repeated safely, and finance needs correct figures on Monday.\"",
            ]),
            ("Control needs competence", [
                "Handing over decisions to people who cannot yet make them is not kindness. It creates risk and sets them up to fail. Marquet pairs control with competence, and this half of the book is easy to skip.",
                "One practice is deliberate action. Before touching anything important, the operator pauses, says what they are about to do, points at it, and then does it, even when alone. The aim is to stop people acting on habit.",
                "A second practice is \"do not brief, certify\". In a briefing, one person talks and the rest can drift. In a certification, the person in charge asks each member questions about their part and the risks. If the answers show that the team is not ready, the work does not start. Preparation moves from the speaker to everyone.",
                "A third is steady learning, so that more decisions can safely move down. In a data team, a certification might be five minutes before a migration: each person says what they will do, what could go wrong and how they would undo it.",
            ]),
            ("Control needs clarity", [
                "A skilled person who does not know what the work is for can make a skilled wrong choice. People need to understand the goal well enough to choose between two reasonable actions when no rule covers the case.",
                "Marquet repeats the purpose often, links daily tasks to it, uses a few guiding principles as tests for decisions, and states goals rather than methods. He also recommends praising good behaviour at once instead of waiting for a formal process.",
                "He warns that following the process can slowly become the goal, replacing the result the process was meant to produce. In a data team, a pipeline that passes all its checks and still feeds a wrong number to a decision has followed the method and missed the goal.",
            ]),
            ("Think out loud, and talk early", [
                "The captain began saying what he was thinking: where the ship needed to go, why, and what he was unsure about. Officers did the same. Others could then notice a gap or a risk before it mattered.",
                "Alongside this he asks for short, early conversations about unfinished work. A five-minute talk about a rough plan can save days spent perfecting the wrong thing. The aim of the talk is to make the goal clearer, not to take the work back.",
                "Marquet also says that admitting doubt is a strength. In a data team, a senior person who says \"I am about 60% sure the problem is in the join\" invites others to check. One who sounds certain invites them to stop looking.",
            ]),
            ("Make disagreement safe, then act together", [
                "A group in which everyone agrees too fast has lost information. In a podcast about the book, Marquet describes voting on a scale from 1 to 5 before discussing, then hearing the lowest and highest votes first. The unusual view gets space before the group settles.",
                "Once a decision was made, he expected people to act in support of it, even if they still disagreed. These two halves belong together. Open argument without follow-through is noise, and follow-through without open argument is silent obedience.",
                "In a data team, a person might say, \"I would choose the other design, and I have written down why. I will build this one properly, and let us check the worry in a month.\"",
            ]),
        ],
        "stories": [
            ("The order that could not be carried out", [
                "During a drill that simulated a reactor fault, the ship was running on its electric motor. Marquet ordered \"ahead two thirds\", a speed setting. On this ship there was no such setting in that mode. He did not know this, because he had prepared for a different class of submarine.",
                "The officer on duty passed the order on anyway, although he knew it was impossible. Nothing happened. Marquet saw the danger: a crew that repeats a wrong order will, one day, carry out a wrong order that can be carried out. His answer was not to become a captain who never errs. It was to build a crew that thinks.",
            ]),
            ("An earlier attempt that failed", [
                "Marquet has written that this was not his first try. As the engineer officer on another submarine, the Will Rogers, he gave his team intent instead of orders. Their decisions led to errors, and he went back to the old way.",
                "The story matters because it is honest about the difficulty. Giving room to people who have not been prepared, in a system that does not support them, can fail quickly. We read the Santa Fe account partly as a second attempt with more attention to skill and purpose.",
            ]),
            ("One word on the leave form", [
                "Summaries of the book describe a leave request from a junior sailor that needed seven signatures, and could sit for weeks. The senior enlisted leaders, called chiefs, proposed changing the rules so that the most senior chief, and not the second officer in command, gave the final approval for enlisted leave. Marquet agreed, and removed several steps.",
                "With the authority came the responsibility: the chiefs now had to make sure their teams could cover the work. One summary adds that some later used the new power to their own advantage, and rules for sharing work fairly had to be set. Handing over control is not a one-time act.",
            ]),
            ("\"Sit in my chair\"", [
                "In an interview, Marquet tells of an officer who proposed a plan to repair a torpedo tube. Marquet thought it would disrupt other work. He was tired and did not want to argue. Instead he asked the officer to sit in the captain's chair and say what he would do from there.",
                "Marquet came back about half a minute later to a different and better plan. Nobody had given the officer new facts. He had been asked to look from one level up.",
            ]),
            ("Three names at the door", [
                "Crew members were asked to greet a visitor with three names: the visitor's, their own and the ship's. It is a small, almost trivial habit. Marquet's point is that people can act their way into a new way of thinking. Behaving like someone who belongs and takes charge came first, and the feeling could follow.",
            ]),
        ],
        "swaps": [("May I deploy this?", "I intend to deploy this, because it is tested and we can roll it back."),
                  ("What should I do about the failed job?", "I intend to rerun it after checking the source file, unless you see a risk."),
                  ("Does everyone understand? (leader)", "What will you do first, and what could go wrong? (leader)"),
                  ("Here is how to fix it. (leader)", "What do you see, and what would you do? (leader)"),
                  ("Any objections? (leader)", "Rate this plan from 1 to 5. Let us hear the lowest first. (leader)")],
        "swaps_head": ["Instead of saying", "Try"],
        "swaps_title": "Change the words",
        "limits": [
            "It is one case, told by the person who led it. The results come from the author and publisher, and our research found no independent check against Navy records.",
            "We found no study that tests Marquet's method itself. Wider research links empowering leadership with better performance, but one laboratory study found such teams started more slowly, and other work warns that it can add strain.",
            "The shift took time and needed support from above. A manager who changes alone inside a strict organisation may have less room.",
            "Some readers find the submarine setting inspiring but hard to apply, and some dislike the chapter-end summaries and questions.",
            "Our own caution: \"I intend to\" can become a new form of asking permission if the leader still rewrites every plan.",
        ],
        "week": [
            "Pick one decision that comes to you again and again.",
            "Agree what a person needs to know to make it, and what it is for.",
            "Ask them to bring it as \"I intend to ..., because ...\".",
            "Hold back your own answer. Ask questions until the reasoning is clear.",
            "After a month, look at the results together and decide whether to hand over more.",
        ],
        "links": [("The author's own short account", "https://davidmarquet.com/my-story/"),
                  ("Podcast transcript: Marquet on the book", "https://www.dvidshub.net/news/373385/transcript-leadership-list-podcast-l-david-marquet-turn-ship-around-episode-two"),
                  ("A reader's chapter notes", "https://dev.to/danlebrero/book-notes-turn-the-ship-around-4l0c"),
                  ("A look at the evidence behind the book", "https://unfreeze.us/books/turn-the-ship-around/")],
    },
    "thanks-for-the-feedback": {
        "title": "Thanks for the Feedback",
        "author": "Douglas Stone and Sheila Heen",
        "one": "How to receive feedback well, even when it is clumsy, unfair or badly timed.",
        "why": [
            "Organisations spend much effort teaching managers to give feedback. Stone and Heen, who teach at Harvard Law School's negotiation project, look at the other end. Whatever the giver says, the receiver decides what to take in and what to do with it.",
            "Receiving is hard for a good reason. We want to learn and improve. We also want to be accepted as we are now. A single comment can press on both wishes at once, so we feel curious and attacked in the same moment.",
            "This does not mean that you must agree with everything. It means understanding a comment properly before you accept or reject it. It is a skill, and it can be practised at any level of seniority. It also gives you something useful when you cannot change how others speak to you.",
        ],
        "ideas": [
            ("Three kinds of feedback", [
                "Appreciation says \"I see you\" and \"thank you\". Coaching helps you get better. Evaluation tells you where you stand, often against a standard or against others, and may carry consequences. We need all three.",
                "Trouble comes when the two people have different kinds in mind. You stay late and hope someone noticed. Your colleague offers a tip on working faster. They think they helped; you feel unseen.",
                "Coaching and evaluation also get mixed. When we are not sure which we are hearing, we tend to hear a verdict. The remedy is to ask: \"Are you helping me improve this, or telling me how I am rated?\" In a data team, it helps to say at the start of a code review whether comments are suggestions or must be fixed before release.",
            ]),
            ("The truth trigger: \"that is wrong\"", [
                "The authors describe three kinds of reaction that block listening, which they call triggers. The first is about content. The comment seems false, unfair or useless, and we start looking for the part that is wrong. There is almost always something wrong to find, and once we find it we feel free to drop the whole message.",
                "The way out is to understand before judging. Much feedback arrives as a label: \"be more proactive\", \"be more assertive\", \"your code is messy\". A label hides two things. One is where it came from: what the person saw and what worried them. The other is where it is going: what they want you to do.",
                "Ask for both. \"When did you notice this? What did you see? What would better look like?\" You may still disagree, but now you disagree with the real point. A good pair of questions, in order, is: what might be wrong with this, and then what might be right?",
            ]),
            ("Blind spots: others see what you cannot", [
                "You cannot see your own face or hear your tone as others do. You judge yourself by what you meant; others judge you by what happened to them. When you fail, you notice the circumstances; others may blame your character. You may think your irritation was mild, while the room felt it strongly.",
                "So a comment that sounds nothing like you may still be accurate. Look for patterns across several people. Ask someone you trust, \"What do I do that gets in my own way?\" A recording of your own talk or meeting can also surprise you.",
                "In a data team, you may believe you wrote a helpful, thorough review. The newer author may have read twenty short comments as proof that they do not belong.",
            ]),
            ("The relationship trigger: \"who are you to say?\"", [
                "The second trigger is about the giver. We may doubt their skill, their timing or their motive, or feel that they have not noticed our effort. We would accept the same advice from someone else.",
                "Often this leads to what the authors call switchtracking. Someone raises one topic, and we answer with another one about them. \"You did not test this.\" \"You gave me the task at the last minute.\" Both may be true and both may matter. But two conversations are now running, and each person thinks theirs is the real one.",
                "Say it aloud: \"There are two things here, the missing test and how late the task came. Let us take both, one at a time.\" It also helps to step back and ask whether roles, handovers or processes are creating the friction. In a data team, repeated blame between the people who produce data and the people who use it is often about an unclear agreement between them.",
            ]),
            ("The identity trigger: \"what does this say about me?\"", [
                "The third trigger is about the story you tell about yourself. A small comment on a design can become \"I am not a real engineer\". Then you cannot hear the comment, because you are busy defending your worth.",
                "People differ here. The authors describe a starting mood, how far a comment pushes you from it, and how long it takes to return. One person forgets a criticism by lunch; another loses a week. Telling a sensitive person to toughen up does not help, and neither does assuming that a calm person has heard you.",
                "To get the comment back to its real size, ask what it is about and what it is not about. One weak presentation is not a weak career. One reviewer is not everyone. Ask what you would tell a friend who received the same words, or how much it will matter in a few years. Seeing yourself as someone who is still learning makes each comment less final.",
            ]),
            ("Ask for one thing, then experiment", [
                "\"Any feedback for me?\" usually gets \"No, all good\". A better question, suggested by Heen, is narrow: \"What is one thing you see me doing, or not doing, that holds me back?\" It is easier to answer, and it shows that you really want an answer.",
                "Ask often and ask more than one person, so that themes appear. Then try the advice as a small experiment, especially when the cost of trying is low. Keep it, change it or drop it. You do not have to be convinced first.",
                "In a data team, a person could ask after a handover, \"What is one thing that would have made this easier to take over?\"",
            ]),
            ("Your second score, and your limits", [
                "Suppose you receive a poor rating. That is the first score. The authors suggest giving yourself a second one for how you handle it: did you listen, ask, and learn something? You can do well on the second even when the first is bad, and it is largely in your control.",
                "Good receiving also includes boundaries. You may ask for a different time or manner. You may say that you have heard the view and will not act on it. Feedback that never stops, or that is used to put someone down, is harmful, and nobody is obliged to keep absorbing it.",
                "End a feedback talk by agreeing what happens next: who does what, how you will know, and when you will look again.",
            ]),
            ("When you are the giver, or the leader", [
                "The ideas also change how you give. Say which kind of feedback you are offering. Replace a label with what you saw and what you would like to see. Expect that a first reaction may be about you, or about the person's sense of themselves, and give them time before you decide they are not listening.",
                "A team learns to receive by watching its senior people receive. A lead who asks for one thing to change, thanks the person and reports back a week later teaches more than a slide about openness. In our view, this matters most where juniors have been taught that questioning a senior is rude. Invite it more than once, and make the first honest answer safe.",
            ]),
        ],
        "stories": [
            ("\"Be more assertive\"", [
                "In their Harvard Business Review article, the authors describe Kara, a salesperson, whose colleague told her to be more assertive. The words could mean several things: speak more often, or speak with more conviction. She needed to find out what he had seen and what he wanted.",
                "Even after understanding him, she might still disagree. The salespeople she admired were quiet and curious about customers. Understanding a comment and accepting it are two separate steps.",
            ]),
            ("The team leader with two sets of reviews", [
                "Another case in the same article is Janet, who received warm reviews from her bosses and peers and negative ones from the people who reported to her. Her first explanation was that they were not used to being held to a high standard.",
                "That explanation let her ignore what they said. Later she saw that there were two problems worth solving, theirs and hers, and asked her team what she was doing that made things hard and what would help.",
            ]),
            ("One thing, every quarter", [
                "Roberto, a fund manager in the article, found an 18-page review from many colleagues too much to use. He began asking two or three people each quarter for one thing to work on. Over time themes appeared, and his working relationships improved.",
            ]),
            ("The dirty kitchen", [
                "A simple example used to explain switchtracking: your housemate says she is tired of you leaving the kitchen dirty. You reply, \"Why are you always so critical of me?\" There are now two topics, the kitchen and her way of speaking. Unless someone names both, you can argue for an hour and wash nothing.",
            ]),
            ("Silver that felt like losing", [
                "In a talk, Heen uses the gymnast McKayla Maroney. At the 2012 London Olympics she was strongly expected to win the vault, fell on her second attempt and took silver. A photograph of her unimpressed face spread widely. Heen reads it as disappointment with herself.",
                "The point is that the same result can feel very different depending on what we compare it with. Our reaction to feedback is not set by the words alone.",
            ]),
        ],
        "swaps": [("Any feedback for me?", "What is one thing I could do differently in these reviews?"),
                  ("That is not true.", "Can you tell me what you saw?"),
                  ("What do you mean, I am not proactive?", "What would being proactive have looked like last week?"),
                  ("Well, you do it too.", "That is a second topic. Can we finish this one first?"),
                  ("So you think I am bad at this?", "Is this advice for next time, or a rating of how I am doing?")],
        "limits": [
            "The weight falls on the receiver. A reasonable worry is that poor givers are let off too lightly.",
            "One reviewer found it repetitive, with too many previews and recaps.",
            "A summary site notes that the view is largely Western, mainly American, and says little about differences in power. In many workplaces, questioning a senior person's comment needs care.",
            "Wider research is a caution for anyone giving feedback: Kluger and DeNisi's 1996 review found that it helped on average, but over a third of feedback efforts made performance worse.",
            "The book is mainly about receiving. For giving feedback you will want other sources too.",
        ],
        "week": [
            "Choose one person whose work touches yours.",
            "Ask them for one thing you could do differently.",
            "Say only \"thank you\" and ask for an example. Do not explain yourself yet.",
            "Notice your reaction: is it about the content, the person or your idea of yourself?",
            "Try one small change and tell them in a week.",
        ],
        "links": [("Heen and Stone: Find the Coaching in Criticism", "https://www.triadconsultinggroup.com/perspectives/find-the-coaching-in-criticism"),
                  ("Sheila Heen's talk (video)", "https://www.youtube.com/watch?v=FQNbaKkYk_Q"),
                  ("A review with praise and criticism", "https://www.strategy-business.com/article/14202a"),
                  ("Another reader's review", "https://www.eyrie.org/~eagle/reviews/books/1-101-61427-7.html"),
                  ("The Kluger and DeNisi research (summary)", "https://scholars.huji.ac.il/node/1802")],
    },
}
