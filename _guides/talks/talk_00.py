"""Opening talk: the lion mindset, calm version. The live /mindset/ pages hold the longer story."""
from team_talks_kit import BLUE, BUTTER, MINT, ROSE, arrow, box, person, shape, svg, text


def d_choice():
    b = box(380, 14, 240, 50, BUTTER, ["Something new arrives"], 16)
    b += arrow("M380,48 L240,92") + arrow("M620,48 L760,92")
    b += box(60, 96, 340, 60, ROSE, ["Wait and worry"], 17) + box(600, 96, 340, 60, MINT, ["Learn how it works"], 17)
    b += arrow("M770,158 V190") + box(600, 194, 340, 60, BLUE, ["Build something useful"], 17)
    b += arrow("M770,256 V288") + box(600, 292, 340, 60, BUTTER, ["Help others learn it"], 17)
    return svg(366, "When something new arrives we can wait and worry, or learn how it works, build something useful and help others learn it.", b)


def d_watch():
    b = person(110, 90, "worry") + box(20, 8, 230, 46, "#fff", ["\"I will wait and see.\""], 15)
    b += box(430, 110, 130, 90, BLUE, ["new tool"], 16)
    b += person(660, 90) + arrow("M630,140 H570")
    b += box(690, 8, 290, 46, MINT, ["\"Let me try a small task.\""], 15)
    b += shape("M20,200 H980")
    return svg(214, "One person stands far from a new tool and says they will wait and see. Another walks up and tries a small task.", b)


def d_ready():
    b = person(110, 80, "flat") + shape("M200,170 H320 V140 H440 V110 H560 V80 H680")
    b += box(20, 4, 300, 46, "#fff", ["\"After one more course.\""], 15)
    b += box(720, 56, 240, 50, BUTTER, ["the first step", "is still empty"], 15) + arrow("M720,100 L300,164")
    return svg(190, "A person waits at the foot of a staircase saying after one more course, while the first step stays empty.", b)


def d_alone():
    b = person(150, 90) + box(40, 8, 250, 46, BUTTER, ["\"I figured it out.\""], 15)
    b += shape("M330,20 V200")
    for x in (480, 620, 760):
        b += person(x, 90, "worry")
    b += text(620, 205, "still stuck, on the other side of the wall", 16)
    return svg(220, "One person who has learned something stands behind a wall while three colleagues are still stuck.", b)


TALK = {
    "n": 0, "slug": "lion-mindset", "title": "The lion mindset: take the first step",
    "description": "Meet change by acting early: learn it, build something useful with it and help others along.",
    "lede": "Do not wait for change to settle. Learn it early, use it to build something useful, and help others along. The lion mindset is our short name for taking the initiative.",
    "sections": [
        {"h": "Two responses to change", "draw": d_choice, "cap": "The change is the same. The response is a choice."},
        {"h": "Message 1: start before you feel ready", "paras": [
            "Aim to build, not only to protect what you have. Try the new thing on a small task where a mistake costs little."]},
        {"h": "Message 2: look for new problems", "paras": [
            "New tools make some old work easier. Use the time to solve problems that were too costly to solve before, and choose work that creates something of value."]},
        {"h": "Message 3: be a giver", "paras": [
            "Share what you learn. Teach a colleague, mentor a graduate, and help someone who is worried about their job to take a first step."]},
    ],
    "steps_title": "One hour, five steps",
    "steps": ["Name one change you have been avoiding.", "Pick a small task where it could help.", "Spend one hour trying it.",
              "Write down what worked and what did not.", "Show one other person."],
    "example": [("The change", "A new tool for testing data pipelines."), ("The worry", "\"I will look slow while I learn it.\""),
                ("The small task", "Add one test to one table."), ("After an hour", "One test works, and there is a list of two questions."),
                ("Giving", "A ten-minute demo to the team.")],
    "traps": [("Waiting and seeing", d_watch, "Watching feels safe and teaches little.", "Try the smallest real task."),
              ("Waiting to be ready", d_ready, "Readiness often comes after the first step, not before it.", "Set a date to try, not to finish studying."),
              ("Learning alone", d_alone, "Knowledge that stays with one person helps one person.", "Show one colleague within a week.")],
    "action": "Spend one hour on something new that you have been putting off, then tell the team what you learned.",
    "plan": [("2", "Ask what change each person has been avoiding"), ("2", "Two responses to change"), ("3", "The three messages, with your own example"),
             ("2", "The traps"), ("1", "The one-hour action")],
    "free": [("The longer story: Train the dragon", "/mindset/"), ("Learn to learn", "/how-we-work/learn-to-learn/")],
}

BOOKS = {}
