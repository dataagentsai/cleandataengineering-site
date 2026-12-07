"""Video analytics, edge AI and IoT AI, learned by building: six pages and a code download.

    python3 _guides/edge_video_ai.py && python3 _site/nav.py

The code lives in learn/edge-video-ai/code/ and is edited there. Facts checked on vendor pages on
7 December 2026; recheck before relying on one.
"""
import zipfile

from azure_agent_patterns import ROOT, e, table, write

BASE = "/learn/edge-video-ai/"
OUT = ROOT / "learn" / "edge-video-ai"
CODE = OUT / "code"
SITE = "https://cleandataengineering.ai"


def flow(label, boxes, note=""):
    """A row of boxes joined by arrows. boxes: (title, [lines], fill)."""
    n, gap = len(boxes), 34
    w = (940 - gap * (n - 1)) / n
    s = (f'<svg viewBox="0 0 960 {170 if note else 140}" role="img" aria-label="{e(label)}">'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')
    for i, (title, lines, fill) in enumerate(boxes):
        x = 10 + i * (w + gap)
        s += f'<rect x="{x}" y="10" width="{w}" height="120" rx="14" fill="var({fill})" stroke="#1F1F1F" stroke-width="1.6"/>'
        s += f'<text x="{x + w / 2}" y="38" text-anchor="middle" font-size="15" font-weight="700">{e(title)}</text>'
        for k, ln in enumerate(lines):
            s += f'<text x="{x + w / 2}" y="{64 + k * 19}" text-anchor="middle" font-size="12.5" fill="#3D3D3D">{e(ln)}</text>'
        if i < n - 1:
            a = x + w + 4
            s += f'<path d="M{a} 70 h{gap - 10} m-8 -6 l8 6 l-8 6" fill="none" stroke="#555" stroke-width="2.2"/>'
    if note:
        s += f'<text x="480" y="158" text-anchor="middle" font-size="13.5" font-weight="700" fill="#2E7D4F">{e(note)}</text>'
    return s + "</g></svg>"


def fig(svg, caption):
    return f'<figure class="ap-fig">{svg}<figcaption>{caption}</figcaption></figure>'


def sec(eyebrow, title, inner):
    return f'<section><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{inner}</section>'


def steps(items):
    return '<ol class="ap-steps">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def cmd(text):
    return f'<pre class="ap-box" style="overflow-x:auto;font-size:14px">{e(text)}</pre>'


PAGE_LIST = [("", "Start here"), ("video-analytics/", "Video analytics"), ("edge-ai/", "Edge AI"),
             ("iot-ai/", "IoT AI"), ("use-cases/", "Use cases"), ("projects/", "Reference projects"), ("hard-problem/", "The hard problem")]


def strip(current):
    items = []
    for i, (slug, name) in enumerate(PAGE_LIST):
        text = f"{i}. {e(name)}"
        items.append(f'<span class="ap-badge ap-yes">{text}</span>' if slug == current else f'<a class="ap-badge" href="{BASE}{slug}">{text}</a>')
    return '<p style="display:flex;flex-wrap:wrap;gap:8px">' + "".join(items) + "</p>"


def page(slug, h1, thesis, *sections):
    nxt = ""
    i = [s for s, _ in PAGE_LIST].index(slug)
    if i + 1 < len(PAGE_LIST):
        nxt = f'<section><p><b>Next:</b> <a href="{BASE}{PAGE_LIST[i + 1][0]}">{e(PAGE_LIST[i + 1][1])}</a></p></section>'
    return (f'<main class="wrap"><div class="hero"><p class="eyebrow">AI Engineering · video, edge and IoT AI</p><h1>{h1}</h1>'
            f'<p class="thesis">{thesis}</p></div>{strip(slug)}{"".join(sections)}{nxt}</main>\n')


def start():
    title = "Video analytics, edge AI and IoT AI: learn by building"
    desc = "A practical track: three small runnable projects and one hard problem, a private home fall watch with very few false alarms."
    pic = flow("A camera and sensors feed a small computer at home, which sends only an alert out",
               [("See", ["A camera and", "cheap sensors"], "--butter-wash"), ("Think at home", ["A small computer", "runs the model"], "--mint-wash"),
                ("Decide", ["Rules combine", "what each saw"], "--peri-wash"), ("Tell someone", ["Only a short alert", "leaves the house"], "--rose-wash")],
               "The video never leaves the house")
    body = page("", "Video, edge and IoT AI, learned by building",
                "Three skills are easiest to learn on one real problem: <em>noticing that someone at home has fallen</em>, without sending video to anyone.",
                sec("The whole thing", "One picture", fig(pic, "Each page of this track builds one part of this picture.")),
                sec("Three words", "What you are learning", table(["Skill", "In plain words", "The question it answers"], [
                    ("Video analytics", "Turning moving pictures into facts.", "What is happening in front of the camera?"),
                    ("Edge AI", "Running the model on a small computer near the camera.", "How do we do it here, fast and cheaply?"),
                    ("IoT AI", "Using many small sensors that send messages.", "What can we know where there is no camera?")])),
                sec("The path", "Eight weeks, a few hours a week", table(["Week", "Do this", "You are done when"], [
                    ("1", "Run the code with no hardware", "You can explain every line of the scoreboard"),
                    ("2", "Video analytics and project 1", "Your webcam writes posture to a file"),
                    ("3", "Record your own safe clips", "You have 30 normal clips and 10 staged falls"),
                    ("4", "Edge AI and project 2", "You have a table of speed against picture size"),
                    ("5", "IoT AI and project 3", "A message crosses a broker and raises an alert"),
                    ("6", "Join camera and sensors", "One scoreboard covers both"),
                    ("7", "Move it to a small board", "It runs for a day without you"),
                    ("8", "Measure and write up", "You can state what it misses and why")])),
                sec("What you need", "Start with what you own",
                    table(["Item", "When", "Note"], [
                        ("A laptop with Python 3.9 or later", "From week 1", "Week 1 needs nothing else installed."),
                        ("A webcam or a phone to record clips", "From week 2", "Record only people who agreed."),
                        ("A thick mat", "Week 3", "For staged falls. Never ask an older person to act out a fall."),
                        ("A small board and two or three sensors", "Week 7", "Buy only after the laptop version works.")])),
                sec("Honest limits", "Read this first",
                    '<div class="ap-note"><p><b>This is a learning project, not a safety or medical device.</b> Do not rely on it to protect anyone. The code has been tested on invented scenarios and blank frames, not on real falls.</p></div>'))
    return title, desc, body


def video():
    title = "Video analytics from zero"
    desc = "How video becomes facts: frames, body points, posture, events over time, and how to measure misses and false alarms."
    pic = flow("A frame becomes body points, then a posture, then an event over time",
               [("Frame", ["One still picture", "30 each second"], "--butter-wash"), ("Body points", ["A model finds", "shoulders and hips"], "--mint-wash"),
                ("Posture", ["Upright or down,", "from the torso angle"], "--peri-wash"), ("Event", ["Down fast, hips drop,", "stays down"], "--rose-wash")])
    body = page("video-analytics/", "Video analytics",
                "A model describes <em>one frame</em>. Your code decides what <em>happened over time</em>.",
                sec("The pipeline", "From pixels to an event", fig(pic, "Only the second box uses an AI model. The rest is ordinary code you can test.")),
                sec("The ideas", "Six words you need", table(["Word", "Meaning"], [
                    ("Frame rate", "Pictures per second. Fewer saves power but can miss a fast fall."),
                    ("Detection", "Finding where a thing is in a frame."),
                    ("Pose estimation", "Finding points on a body. MediaPipe gives 33 of them."),
                    ("Tracking", "Knowing it is the same person in the next frame."),
                    ("Occlusion", "Something hides part of the body. The honest answer is then 'unknown'."),
                    ("Temporal logic", "Rules over time, such as 'down for three seconds'.")])),
                sec("The rule", "When is it a fall?", steps([
                    "The person was upright a moment ago.",
                    "The torso is now closer to flat than to upright.",
                    "That change took under 1.5 seconds.",
                    "The hips moved down the picture.",
                    "The person stayed down for 3 seconds."]) + "<p>Each line removes a false alarm: exercising slowly, leaning, or bending to pick something up. These numbers are starting values. Tune them on your own clips.</p>"),
                sec("Where it breaks", "Why this is hard", table(["Situation", "What goes wrong", "What to try"], [
                    ("A fall towards the camera", "The torso does not look flat.", "Add hip speed, or a second camera angle."),
                    ("Dim light", "Body points jump or vanish.", "A night light, or an infrared camera."),
                    ("Furniture hides the legs or hips", "The posture is unknown.", "Move the camera higher. Lean on sensors."),
                    ("A pet or a second person", "The model follows the wrong body.", "Track several people and test it."),
                    ("A bed or sofa", "Lying down looks like a fall.", "A bed sensor, or a zone drawn on the picture.")])),
                sec("Measure", "Two numbers, never one", table(["Number", "Meaning"], [
                    ("Missed falls", "Falls it did not report. The dangerous error."),
                    ("False alarms per day", "Alerts with no fall. Too many and people switch it off.")]) + "<p>Accuracy alone misleads. Falls are rare, so a system that never alerts is almost always 'right'.</p>"),
                sec("Data and licences", "Check before you use", table(["Item", "Terms as read"], [
                    ("MediaPipe", "Apache 2.0 licence."),
                    ("Ultralytics YOLO, a popular detector", "AGPL-3.0. Using it in a service can oblige you to share your source. Read the licence first."),
                    ("UR Fall Detection dataset", "30 falls and 40 daily activities. CC BY-NC-SA 4.0: non-commercial use only.")]) +
                    '<p class="ap-fine">Sources: <a href="https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker/python">Pose Landmarker</a>, <a href="https://github.com/ultralytics/ultralytics/blob/main/LICENSE">Ultralytics licence</a>, <a href="https://fenix.ur.edu.pl/~mkepski/ds/uf.html">UR Fall Detection</a>.</p>'))
    return title, desc, body


def edge():
    title = "Edge AI from zero"
    desc = "Running a vision model on a small computer: why, the four costs, what to try to make it fit, and how to measure it."
    pic = flow("Cloud design sends video out; edge design keeps it local and sends only an alert",
               [("Camera", ["Records the room"], "--butter-wash"), ("Small computer", ["Runs the model", "next to the camera"], "--mint-wash"),
                ("Throw away", ["The frame is not", "saved or sent"], "--peri-wash"), ("Send", ["A few bytes:", "'fall, 10:42'"], "--rose-wash")])
    body = page("edge-ai/", "Edge AI",
                "Edge AI means <em>moving the model to the data</em> instead of sending the data to the model.",
                sec("The idea", "Keep the video here", fig(pic, "Privacy, delay, network cost and working through an internet cut all point the same way.")),
                sec("The trade", "Edge or cloud", table(["Question", "On the edge", "In the cloud"], [
                    ("Privacy", "Video stays home", "Video leaves home"),
                    ("Internet down", "Detection continues", "Detection stops"),
                    ("Model size", "Small", "As large as you like"),
                    ("Updating many devices", "Your problem", "Easy"),
                    ("Verdict", "Right for this problem", "Useful for training and reviewing agreed clips")])),
                sec("The costs", "Four numbers to watch", table(["Number", "Why it matters"], [
                    ("Time per frame", "Sets how many frames a second you can handle."),
                    ("The slowest 5 percent", "Stutters happen here, not in the average."),
                    ("Memory", "A small board runs out sooner than your laptop."),
                    ("Heat and power", "A hot board slows itself down after some minutes.")])),
                sec("Make it fit", "Try in this order", steps([
                    "Use the smallest model that still finds the person.",
                    "Shrink the picture.",
                    "Process fewer frames each second, and check you still catch fast falls.",
                    "Run the model only when something moves.",
                    "Then try a faster runtime, such as LiteRT or ONNX Runtime, or lower-precision weights.",
                    "Buy an accelerator last."])),
                sec("A first measurement", "On the machine used to write this",
                    "<p>The lite pose model took about <b>15 milliseconds per frame</b> on an 8-core Apple Silicon Mac with 8 GB of memory, on blank frames at three picture sizes. Blank frames contain no person, so treat this as a check that it runs. Measure with your own clips.</p>"),
                sec("Hardware", "When the laptop version works", table(["Board", "What the vendor page says", "Note"], [
                    ("Raspberry Pi 5", "MediaPipe offers a ready package for 64-bit Raspberry Pi OS.", "The natural first board."),
                    ("Raspberry Pi AI HAT+", "13 or 26 TOPS accelerator, from $70.", "Models must be converted for its chip. Confirm yours can be."),
                    ("NVIDIA Jetson Orin Nano Super", "67 TOPS, 8 GB, 7 to 25 watts.", "Sold through partners. Check the price locally.")]) +
                    '<p class="ap-fine">TOPS is trillions of simple operations per second. It does not tell you how fast your model will be. Sources: <a href="https://developers.google.com/edge/mediapipe/solutions/setup_python">MediaPipe setup</a>, <a href="https://www.raspberrypi.com/products/ai-hat/">AI HAT+</a>, <a href="https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/">Jetson</a>.</p>'))
    return title, desc, body


def iot():
    title = "IoT AI from zero"
    desc = "Sensors, messages and a broker, and how cheap sensors cover the places a camera must not go."
    pic = flow("Sensors publish messages to a broker, and a watcher subscribes and decides",
               [("Sensors", ["Motion, bed, door"], "--butter-wash"), ("Publish", ["A short message", "on a named topic"], "--mint-wash"),
                ("Broker", ["Passes messages", "to whoever listens"], "--peri-wash"), ("Watcher", ["Remembers and", "decides to alert"], "--rose-wash")])
    body = page("iot-ai/", "IoT AI",
                "A camera should not go in a bathroom. <em>Simple sensors can</em>, and silence is a signal.",
                sec("The pipes", "Publish and subscribe", fig(pic, "MQTT is the common protocol for this. Mosquitto is a common open-source broker.")),
                sec("The words", "What you need to know", table(["Word", "Meaning"], [
                    ("Topic", "The address of a message, such as home/motion."),
                    ("Payload", "The content, here a time and a value."),
                    ("Quality of service", "How hard to try to deliver. Level 1 means at least once, so expect repeats."),
                    ("Heartbeat", "A regular 'I am alive' message. Without it, a dead sensor looks like a quiet house."),
                    ("Gateway", "The home computer that collects everything.")])),
                sec("The sensors", "What each can and cannot say", table(["Sensor", "Tells you", "Cannot tell you"], [
                    ("Motion (PIR)", "Something warm moved in a room.", "Who, or what they are doing. A still person is invisible."),
                    ("Bed pressure", "Someone is on the bed.", "Whether they are asleep or unwell."),
                    ("Door contact", "The door opened.", "Whether they went out or someone came in."),
                    ("Wearable button or motion", "A press, or a hard jolt.", "Anything, if it is left on the table.")])),
                sec("Where AI fits", "Rules first, learning later", table(["Stage", "Method", "Use it when"], [
                    ("1", "Fixed limit: quiet in the bathroom for 20 minutes", "From the first day. Easy to explain."),
                    ("2", "Limits learned from this home's own habits", "After weeks of data."),
                    ("3", "A model that spots unusual days", "Only if it beats stage 2 on measured false alarms.")])),
                sec("What can go wrong", "Test these on purpose", table(["Failure", "Defence"], [
                    ("Battery dies", "Heartbeat, and an alert when it stops."),
                    ("Message arrives twice or late", "Use the time inside the message and ignore repeats."),
                    ("Visitor in the house", "Expect confusion, and let the person pause the watch."),
                    ("Anyone can publish to the broker", "Require a password and encryption. Never expose it to the internet.")]) +
                    '<p class="ap-fine">The reference code does not yet do heartbeats, repeat removal or broker security. They are yours to add.</p>'))
    return title, desc, body


def uses():
    title = "Use cases: video analytics, edge AI and IoT AI"
    desc = "Practical examples of video analytics, edge AI, IoT AI and all three together, with the hard part of each and which make good learning projects."
    head = ["Use case", "What it does", "The hard part", "To learn with"]
    video_rows = [
        ("Retail: queue length", "Counts people waiting and says when to open another till.", "People hide each other. Counting one person twice.", "Good first project: easy to check by eye."),
        ("Factory: product defects", "Spots scratches or missing parts on a moving line.", "Defects are rare and varied, and light changes.", "Good: photograph your own objects."),
        ("Road: vehicle counting", "Counts and classes vehicles at a junction.", "Rain, night, glare and crowded mixed traffic.", "Good: clear to measure against a hand count."),
        ("Sport: exercise form", "Counts repetitions and flags poor posture.", "One camera angle hides depth.", "Easiest start from project 1."),
        ("Security: person in a closed area", "Alerts when someone enters a drawn zone.", "Shadows, animals and weather cause false alarms.", "Good: teaches zones and false alarms."),
        ("Face recognition of the public", "Names people from their faces.", "Consent, law and wrong matches that harm people.", "Avoid."),
    ]
    edge_rows = [
        ("Factory: reject a part on the line", "Decides in a fraction of a second, beside the machine.", "A fixed time limit on every single item.", "Good: teaches the slowest 5 percent."),
        ("Farm: crop disease on a phone", "Checks a leaf photo with no signal.", "Field photos differ from training photos.", "Good: phone only."),
        ("Vehicle: drowsy driver", "Watches eyes and head, and warns in the cab.", "Night, glasses and heat in the vehicle.", "Moderate: test only when parked."),
        ("Wildlife: animal near a village", "A solar-powered camera warns when a large animal appears.", "Power budget, darkness and rare sightings.", "Hard and worthwhile."),
        ("Shop: offline voice commands", "Understands a few words without the internet.", "Noise and accents on a very small chip.", "Good: shows edge AI is not only vision."),
    ]
    iot_rows = [
        ("Machine health", "Vibration and temperature warn before a motor fails.", "Failures are rare, so 'normal' must be learned.", "Good: a fan and a cheap sensor will do."),
        ("Cold chain", "Alerts when a fridge or truck gets too warm.", "Door openings look like faults. Gaps in signal.", "Best first IoT project."),
        ("Water tank and leaks", "Notices flow at night when none is expected.", "Each building has its own habits.", "Good: simple data, real value."),
        ("Building energy", "Finds rooms heated or cooled while empty.", "Telling empty from still.", "Good: motion and temperature only."),
        ("Soil and irrigation", "Waters only when the soil is dry and no rain is due.", "Sensors drift and corrode outdoors.", "Moderate: slow to test."),
    ]
    all_rows = [
        ("Home fall watch", "Camera, sensors and a home computer notice a fall.", "Few false alarms with no video leaving home.", "This track's hard problem."),
        ("Worker safety on a site", "Cameras check helmets; wearable tags warn near moving machines.", "Dust, distance, and workers feeling watched.", "Hard. Needs a site and consent."),
        ("Smart level crossing", "Camera and track sensors warn of an obstacle.", "A miss can kill, so it needs formal safety engineering.", "Study only. Never build for real use."),
        ("Parking guidance", "Bay sensors and cameras show where space is free.", "Occlusion, weather and many cheap devices.", "Good second project: safe and measurable."),
        ("Cattle health", "Collar sensors and cameras flag an animal that eats or moves less.", "Telling animals apart, and harsh conditions.", "Hard. Needs a willing farm."),
    ]
    pic = flow("Choosing a use case: is there an event, can it be checked, what does an error cost, who is watched",
               [("Name the event", ["One sentence:", "'a queue of five'"], "--butter-wash"), ("Can you check it?", ["Count it by hand", "to know the truth"], "--mint-wash"),
                ("Cost of an error", ["Miss and false", "alarm, each"], "--peri-wash"), ("Who is watched?", ["Consent, or", "do not build it"], "--rose-wash")])
    body = page("use-cases/", "Use cases",
                "The same three skills fit many places. <em>Pick one where you can check the truth yourself.</em>",
                sec("Choosing", "Four questions first", fig(pic, "If you cannot answer all four, choose a different use case.")),
                sec("Video analytics", "Turning pictures into facts", table(head, video_rows)),
                sec("Edge AI", "Deciding near where the data is made", table(head, edge_rows)),
                sec("IoT AI", "Many small sensors", table(head, iot_rows)),
                sec("All three together", "Where the skills meet", table(head, all_rows) +
                    '<p class="ap-fine">These are example ideas to learn from. We have not built them, apart from the small fall-watch reference code, and we make no claim about their market or accuracy.</p>'))
    return title, desc, body


def projects():
    title = "Reference projects: video, edge and IoT AI"
    desc = "Small runnable Python projects with table-driven tests: pose-based fall logic, a speed benchmark, simulated home sensors and a combined scoreboard."
    files = [("posture.py", "From body points to posture to a fall"), ("sensors.py", "Bed, door, motion and silence"),
             ("fusion.py", "Combine them and score the result"), ("scenarios.py", "Ten scripted situations"),
             ("capstone.py", "Compare two designs"), ("test_logic.py", "Table-driven tests"),
             ("p1_video.py", "Project 1: camera to events"), ("p2_edge_bench.py", "Project 2: speed table"),
             ("p3_iot.py", "Project 3: sensor messages"), ("get_model.py", "Download the pose model"), ("README.md", "How to run"), ("requirements.txt", "What to install")]
    rows = "".join(f'<tr><td><a href="{BASE}code/{f}">{f}</a></td><td>{e(d)}</td></tr>' for f, d in files)
    body = page("projects/", "Reference projects",
                "Small enough to read in an evening. <em>The thinking is in plain functions</em> that you can test without a camera.",
                sec("Download", "Get the code",
                    f'<p><a href="{BASE}edge-video-ai-code.zip"><b>Download all of it (zip)</b></a>, or open single files.</p><div class="ap-table"><table><thead><tr><th>File</th><th>What it does</th></tr></thead><tbody>{rows}</tbody></table></div>'),
                sec("First", "No hardware, nothing to install", cmd("python3 -m unittest -v\npython3 capstone.py\npython3 p3_iot.py") +
                    "<p>The scoreboard on the ten scripted situations:</p>" + table(["Design", "Falls caught", "Missed", "False alarms"], [
                        ("Camera only", "1 of 2", "1 (the bathroom)", "1 (the bed)"),
                        ("Camera and sensors", "2 of 2", "0", "0")]) +
                    "<p>The sensors raise the bathroom case after about 20 minutes, not in seconds. That gap is worth improving.</p>"
                    '<div class="ap-note"><p><b>The situations are invented, and were written alongside the rules.</b> A perfect score shows the code does what it says. It says nothing about real homes. Your first real job is to break it with your own clips.</p></div>'),
                sec("Project 1", "Video analytics",
                    cmd("python3 -m venv .venv && source .venv/bin/activate\npip install -r requirements.txt\npython3 get_model.py lite\npython3 p1_video.py            # webcam\npython3 p1_video.py clip.mp4   # a recorded clip") +
                    "<p><b>Try next:</b> record yourself sitting, lying down slowly and bending. Which one fools it? Change one number in posture.py, add a test for the case, and run again.</p>"),
                sec("Project 2", "Edge AI", cmd("python3 get_model.py full\npython3 p2_edge_bench.py clip.mp4") +
                    "<p><b>Try next:</b> make it skip frames, then find the lowest frame rate that still catches your staged falls.</p>"),
                sec("Project 3", "IoT AI", cmd("python3 p3_iot.py\npip install paho-mqtt   # then, with a broker running on this machine:\npython3 p3_iot.py --mqtt") +
                    "<p><b>Try next:</b> add a heartbeat and alert when a sensor goes silent.</p>"),
                sec("Tested", "What has been checked", table(["Part", "Checked how"], [
                    ("Logic, scoreboard, project 3 without a broker", "Run, with table-driven tests passing."),
                    ("Projects 1 and 2", "Run on a generated blank clip. Not tested on a real person."),
                    ("The MQTT path", "Not run.")])))
    return title, desc, body


def hard():
    title = "The hard problem: a private home fall watch"
    desc = "A measurable challenge: catch falls, raise at most one false alarm a week, keep video at home and keep working when the internet does not."
    pic = flow("Camera and sensors feed a home gateway that alerts family and sounds locally",
               [("Rooms", ["Camera in the hall", "Sensors elsewhere"], "--butter-wash"), ("Home gateway", ["Pose model and rules", "on a small board"], "--mint-wash"),
                ("Ask first", ["'Are you all right?'", "Person can cancel"], "--peri-wash"), ("Escalate", ["Sound at home,", "then tell family"], "--rose-wash")],
               "Every step is logged without any picture")
    body = page("hard-problem/", "The hard problem",
                "Catch a fall at home, <em>almost never cry wolf</em>, and never send video anywhere.",
                sec("The design", "Where you are heading", fig(pic, "'Ask first' and 'Escalate' are not in the reference code. They are part of the challenge.")),
                sec("Success", "Six targets", table(["Target", "Goal", "How you prove it"], [
                    ("Falls caught where the camera sees", "At least 9 of 10", "Staged falls on a mat, by consenting adults"),
                    ("False alarms", "At most 1 a week", "Leave it running through ordinary weeks and count"),
                    ("Time to alert, camera rooms", "Under 30 seconds", "Timestamps in the log"),
                    ("Time to alert, other rooms", "Under 25 minutes at first, then shorter", "Timestamps in the log"),
                    ("Privacy", "No frame stored or sent", "Inspect the disk and the network traffic"),
                    ("Failures", "Says when it is blind", "Unplug the camera, a sensor and the internet")]) +
                    '<p class="ap-fine">These goals are ours, chosen to be hard. They are not results.</p>'),
                sec("Why it is hard", "The traps", table(["Trap", "Why"], [
                    ("Falls are rare", "You cannot collect many real ones, and staged falls look different."),
                    ("Proving few false alarms takes time", "One quiet week is weak evidence. You need several."),
                    ("Every home differs", "Rules tuned in your room may fail in the next."),
                    ("Quieter or safer", "Each change that removes false alarms can also miss a fall."),
                    ("Dignity", "People switch off what watches them. Let them see, pause and refuse.")])),
                sec("Milestones", "Build it in this order", table(["Step", "Build", "Exit test"], [
                    ("M1", "Run the reference code", "All tests pass"),
                    ("M2", "Your own clips with a label file", "At least 30 normal and 10 falls"),
                    ("M3", "Score project 1 on your clips", "A table of misses and false alarms"),
                    ("M4", "Improve one rule at a time", "Each change has a test and a before and after"),
                    ("M5", "Move to a small board", "24 hours without a restart"),
                    ("M6", "Real sensors with heartbeats", "A dead sensor is reported"),
                    ("M7", "Ask first, then escalate", "Works with the internet unplugged for the local sound"),
                    ("M8", "Weeks of ordinary life", "A written report, including what it misses")])),
                sec("Stretch", "When the targets are met", steps([
                    "Train a small model on body-point sequences and compare it with the rules on clips it has never seen.",
                    "Learn each home's normal quiet times to shorten the bathroom delay.",
                    "Try a radar sensor, which can sense a body without taking pictures.",
                    "Add an AI assistant that writes a weekly summary from the event log. It should never decide an alarm."])),
                sec("Care", "Before anyone else is watched", steps([
                    "Get clear agreement from everyone in the home, and tell visitors.",
                    "Check the privacy law where you live.",
                    "Never ask an older or unwell person to act out a fall.",
                    "Keep saying what it is: an experiment, not a medical or safety device."])))
    return title, desc, body


def main():
    for slug, build in (("", start), ("video-analytics/", video), ("edge-ai/", edge), ("iot-ai/", iot), ("use-cases/", uses),
                        ("projects/", projects), ("hard-problem/", hard)):
        write(OUT / slug if slug else OUT, f"{SITE}{BASE}{slug}", *build())
    with zipfile.ZipFile(OUT / "edge-video-ai-code.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(CODE.iterdir()):
            if f.is_file() and f.suffix in (".py", ".md", ".txt"):
                info = zipfile.ZipInfo(f"edge-video-ai-code/{f.name}", date_time=(2026, 12, 7, 0, 0, 0))
                z.writestr(info, f.read_bytes(), zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    main()
