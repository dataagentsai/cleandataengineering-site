"""Physical AI (crawl, walk, fly) and Local LLM (desktop, mobile, offline device), 8 pages.

    python3 _guides/edge_ai_pages.py

Writes /learn/physical-ai/ (hub, crawl, walk, fly) and /learn/local-llm/ (hub, desktop, mobile, offline-device).
Written 22 Dec 2026 from the authors' knowledge. Product names, model names, sizes and prices change fast and were not
all tested; every page says so and ends with what to verify. Public page: no employer, no account, no personal names.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("data_systems_edge", ROOT / "_guides" / "data_systems.py")
ds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ds)
E, wb, SITE = ds.E, ds.wb, ds.SITE

CSS = """<style>
  .tw { overflow-x:auto; } table.t { border-collapse:collapse; width:100%; font-size:14.5px; margin:10px 0 18px; }
  table.t td, table.t th { border:1.5px solid var(--ink); padding:7px 10px; text-align:left; vertical-align:top; } table.t th { background:var(--peri-wash); }
  .box { background:var(--butter-wash); border:1.5px solid var(--ink); border-radius:var(--wob); padding:14px 20px; margin:16px 0; }
  .steps { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:12px; margin:14px 0; }
  .steps div, .steps a { border:1.5px solid var(--ink); border-radius:var(--wob); padding:12px 16px; background:var(--peri-wash); color:var(--ink); text-decoration:none; }
  .steps b { display:block; font-family:var(--hand); font-weight:400; font-size:23px; }
  .proj { border:1.5px solid var(--ink); border-radius:var(--wob); padding:10px 18px 12px; margin:12px 0; background:#fff; }
  .proj h3 { margin:6px 0 4px; } .proj p { margin:4px 0; }
</style>"""

NOTE = ("Written 22 December 2026 from the authors' knowledge. Product and model names, sizes, prices and versions change quickly and were not "
        "all tested. Treat figures as rough, and check the last section before you buy or build.")


def tbl(head, rows, first_bold=True):
    out = '<div class="tw"><table class="t"><tr>' + "".join(f"<th>{E(h)}</th>" for h in head) + "</tr>"
    for r in rows:
        out += "<tr>" + "".join((f"<td><b>{E(c)}</b></td>" if i == 0 and first_bold else f"<td>{E(c)}</td>") for i, c in enumerate(r)) + "</tr>"
    return out + "</table></div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def emit(base, slug, title, desc, crumbs, eyebrow, lede, inner):
    path = f"/learn/{base}/" + (f"{slug}/" if slug else "")
    url = SITE + path
    trail = ['<a href="/">Home</a>'] + [f'<a href="{h}">{E(t)}</a>' for t, h in crumbs]
    body = (f'<p class="crumbs">{" › ".join(trail)} › {E(title)}</p>\n<p class="eyebrow" style="margin-top:22px">{E(eyebrow)}</p>\n<h1>{E(title)}</h1>\n'
            f'<p class="lede">{lede}</p>\n<p class="note">{E(NOTE)}</p>\n{inner}')
    ld = ds.ld(title, desc, url, [(t, h) for t, h in crumbs] + [(title, path)])
    out = ROOT / "learn" / base / (slug or "") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(wb.page(title, desc, url, body, ds.CSS + CSS + ld))
    print("->", out)


# ───────────────────────── Physical AI ─────────────────────────
PA = "physical-ai"
PA_HUB = ("Physical AI", f"/learn/{PA}/")

STAGES = {
    "crawl": dict(
        title="Crawl: basics of Physical AI",
        weeks="About 8 to 12 weeks, 6 to 8 hours a week",
        goal="Make one real thing sense the world and move, on purpose, with code you wrote and understand. No machine learning needed yet.",
        can=["Wire a sensor and a motor to a small computer and read and drive them from code.",
             "Explain the loop every robot runs: sense, decide, act, repeat, and why timing matters.",
             "Simulate a robot before touching hardware.",
             "Read a robot's data (sensor values, camera frames) and plot it."],
        skills=[("Python and Linux command line", "Every later step is scripted on Linux", "Free tutorials; write small scripts daily"),
                ("Electronics basics: voltage, current, resistors, power", "Most early failures are power and wiring", "Beginner electronics course; build with a breadboard"),
                ("Microcontrollers (Arduino, ESP32)", "Real-time control of motors and sensors", "Blink, read a sensor, drive a motor, then combine"),
                ("Sensors: distance, camera, IMU (motion), encoders", "A robot only knows what it senses", "Log each one and look at the noise"),
                ("Control basics: on/off, then PID", "How to move smoothly and hold a target", "Make a motor hold a speed or a servo hold an angle"),
                ("Geometry for robots: coordinates, frames, angles", "Everything is 'where is X relative to Y'", "Draw it by hand; then compute it in Python"),
                ("Computer vision basics (OpenCV)", "Cheapest, richest sensor", "Find a coloured object in a camera frame"),
                ("Simulation first", "Free, safe, and repeatable", "A simple simulator such as MuJoCo, Gazebo or PyBullet")],
        kit=[("Starter robot car or small arm kit", "Roughly 50 to 150 USD", "Pick one with a published tutorial"),
             ("Microcontroller board (Arduino or ESP32)", "Roughly 5 to 30 USD", "ESP32 adds Wi-Fi"),
             ("Single-board computer (Raspberry Pi class)", "Roughly 60 to 120 USD", "Runs Linux, a camera and Python"),
             ("Sensors: ultrasonic, IMU, camera", "Roughly 20 to 50 USD together", ""),
             ("Your laptop, for simulation", "Already owned", "No GPU required at this stage")],
        projects=[("Line follower or wall avoider", "A small car that follows a line or keeps its distance from a wall.", "Sensing, a control loop, tuning.", "It completes the course three times in a row."),
                  ("Colour-seeking camera car", "Camera finds a coloured ball and the car drives toward it.", "Vision, steering from an image, latency.", "It reaches the ball from five starting spots."),
                  ("Simulated arm reaches a target", "In a simulator, move a two-joint arm's tip to a point.", "Angles, frames, simple kinematics, simulation.", "Error under one centimetre in the simulator."),
                  ("Sensor logger and dashboard", "Record sensor data to a file and plot it.", "Data capture, timestamps, noise. This is where data engineering starts.", "A plot that shows a problem you then fix.")],
        concepts=["The sense-decide-act loop and loop rate", "Open loop vs closed loop (feedback)", "Coordinate frames", "Why sensors are noisy and wrong in different ways", "Simulation vs reality: the gap you will meet again later"],
        gate=["You can build a small robot that works without help from a tutorial video.",
              "You can say what happens to the robot if a sensor reading is late or wrong.",
              "You have one project that runs in simulation and one on real hardware."],
        pitfalls=["Buying an expensive robot first. A cheap one teaches the same basics.", "Skipping simulation, then breaking hardware.", "Jumping to deep learning before a plain control loop works."]),
    "walk": dict(
        title="Walk: intermediate Physical AI",
        weeks="About 3 to 6 months, 6 to 10 hours a week",
        goal="Make a robot do a useful task in a messy room by combining a standard robot framework with learned perception and learned behaviour.",
        can=["Run a robot on ROS 2 and read its topics, transforms and logs.",
             "Make a mobile robot map a room and navigate to a goal.",
             "Train a vision model for your own objects and run it on a small device.",
             "Teach an arm a task by demonstration (imitation learning) and measure how often it works.",
             "Train a policy in simulation and say honestly how it fares on hardware."],
        skills=[("ROS 2: nodes, topics, services, transforms, launch files", "The common plumbing for robots", "Official tutorials; rebuild your crawl projects on it"),
                ("Mapping and navigation (SLAM, Nav2)", "A mobile robot that finds its way", "Run on a simulator first, then on a real robot"),
                ("Perception with deep learning: detection, segmentation, depth", "Seeing objects, not just colours", "Fine-tune a small detector on photos you take"),
                ("Running models on an edge computer (GPU or NPU board)", "Latency and power limit what is possible", "Export a model, measure frames per second"),
                ("Imitation learning from demonstrations", "The fastest route to a working arm skill", "Low-cost open arm and an open library; record 50 episodes"),
                ("Reinforcement learning in simulation", "Learn behaviour that is hard to program", "Physics simulators and open RL libraries"),
                ("Sim-to-real: domain randomisation, calibration", "Most sim-trained policies fail on first contact", "Vary lighting, friction and delay in simulation"),
                ("Data for robots: episodes, labels, versions", "Robot data is the new bottleneck", "Keep every episode with sensor logs, a version and a result"),
                ("Safety basics: stops, limits, speed caps", "Real machines can hurt people", "Add a physical stop and software limits before any autonomy")],
        kit=[("Mobile robot base with lidar or depth camera", "Roughly 300 to 1,500 USD", "Or a well-documented kit"),
             ("Low-cost robot arm (open design)", "Roughly 250 to 800 USD", "Plus a leader arm for teaching by demonstration"),
             ("Edge AI computer (GPU class)", "Roughly 250 to 700 USD", "For running vision models on the robot"),
             ("A PC or cloud GPU for training", "Rent by the hour or use a gaming GPU", "Training is not done on the robot")],
        projects=[("Room mapper and delivery bot", "A mobile robot maps a room, then drives to named spots on request.", "ROS 2, SLAM, Nav2, goals, recovery when stuck.", "It reaches 9 of 10 goals without help, and recovers when a chair is moved."),
                  ("Your-objects detector on the robot", "Fine-tune a detector for five objects on your desk and run it live.", "Data collection, labelling, training, edge deployment.", "Meets a speed target and a hit-rate target you set beforehand."),
                  ("Teach an arm to pick and place", "Record demonstrations, train a policy, run it, and measure success.", "Imitation learning, data quality, evaluation.", "A success rate over 20 trials, reported with the failures shown."),
                  ("Walk or balance in simulation, then try the real thing", "Train a small simulated robot to stay up or move, then transfer.", "RL, reward design, sim-to-real gap.", "A written gap report: what transferred and what did not."),
                  ("Robot data pipeline", "Store episodes, sensor logs and results with versions, and compare runs.", "Data engineering for robots: schemas, lineage, quality checks.", "You can reproduce any past run from its record.")],
        concepts=["Transforms and the tf tree", "Localisation vs mapping", "Behaviour cloning and why it drifts", "Reward design and reward hacking", "Latency budgets from camera to motor", "Evaluation: success rate with confidence, not one lucky run"],
        gate=["You have a robot that does one useful task in a real room.",
              "You report success as a rate over many trials, with the failures.",
              "You can name three reasons a policy that works in simulation fails on hardware, and what you did about each.",
              "You have a physical stop and software limits that you tested."],
        pitfalls=["Reporting a single good demo as success.", "Training on too few or too uniform demonstrations.", "No safety stop 'because it is small'.", "Hand-built data with no versions, so you cannot tell what changed."]),
    "fly": dict(
        title="Fly: advanced Physical AI",
        weeks="Ongoing, 6 to 18 months for the first full cycle",
        goal="Build and run robot intelligence at scale: general models that follow instructions, large datasets, fleets, and evidence that it is safe and works.",
        can=["Fine-tune a vision-language-action model on your own task data and evaluate it fairly.",
             "Design a data engine: collect, clean, label, train, deploy, and learn from failures.",
             "Run many robots with monitoring, updates and rollback.",
             "Build a safety case and an evaluation suite that a third party can follow.",
             "Decide what to build, buy or borrow across models, simulators, hardware and data."],
        skills=[("Vision-language-action (VLA) and robot foundation models", "One model, many tasks, steered by language", "Open VLA models; fine-tune on your own demonstrations"),
                ("World models and learned simulators", "Practise and test without real robots", "Read the papers, reproduce a small one"),
                ("Large-scale simulation and synthetic data", "Cheap volume for rare cases", "GPU simulators, randomisation, scene generation"),
                ("Teleoperation and demonstration at scale", "Data quality is the product", "Operator tooling, review queues, quality scores"),
                ("Fleet operations: telemetry, OTA updates, rollback", "Robots in the field must be managed like servers", "Treat each robot as an edge node with a version"),
                ("Evaluation at scale", "Without it you cannot tell progress from luck", "Fixed task suites, holdout environments, repeat runs, confidence bounds"),
                ("Safety engineering and standards", "Needed to deploy near people", "Hazard analysis, safe-stop design, relevant machinery and AI rules for your region"),
                ("Cost and unit economics", "A robot must pay for itself", "Cost per task, uptime, human intervention rate"),
                ("Humanoids, manipulation and mobile manipulation", "Where the field is heading", "Pick one hard task and stay with it")],
        kit=[("A capable arm or mobile manipulator, or access to one", "Several thousand USD upward", "Or use a lab, a partner or a hosted robot"),
             ("GPU training capacity", "Cloud rental is usually the sensible start", "Budget for repeat runs, not one run"),
             ("Data and experiment tracking", "Open tools are enough to begin", "Version every episode and every model")],
        projects=[("Fine-tune a VLA on your task", "Collect 200 or more demonstrations of one task, fine-tune an open VLA, compare to your imitation baseline.", "Data scale, fine-tuning, fair evaluation.", "A table: baseline vs VLA on unseen objects and layouts, with confidence ranges."),
                  ("A data engine", "Failures from deployment automatically flow back into labelling, training and a new release.", "The loop that makes robot AI improve.", "Two full cycles, each with a measured gain."),
                  ("Fleet of three or more", "Run several robots with remote monitoring, staged updates and rollback.", "Operations, observability, release safety.", "A bad update is caught on one robot and rolled back before reaching the rest."),
                  ("A safety case", "Document hazards, controls and test evidence for one deployment.", "Risk analysis and how to show it.", "A reviewer can follow the argument and find the evidence."),
                  ("A public benchmark entry", "Run your system on an open robot benchmark and publish the result and the failures.", "Honest measurement.", "Reproducible by someone else.")],
        concepts=["Generalisation: new objects, new rooms, new instructions", "Scaling laws and where robot data differs from text data", "Closed-loop vs open-loop evaluation", "Human intervention rate as the real metric", "Failure taxonomies", "Regulation and liability near people"],
        gate=["Your system works on tasks and places it was not trained on, and you can say how often.",
              "You can show cost per task and intervention rate.",
              "You can show someone else's team a safety case and results they can reproduce."],
        pitfalls=["Demos that cannot be repeated.", "Chasing a general model before one task works reliably.", "Ignoring cost per task.", "Treating safety as paperwork added at the end."]),
}


def stage_page(key):
    s = STAGES[key]
    order = ["crawl", "walk", "fly"]
    i = order.index(key)
    nxt = f'<a href="/learn/{PA}/{order[i + 1]}/">Next stage: {STAGES[order[i + 1]]["title"].split(":")[0]} →</a>' if i < 2 else ""
    prv = f'<a href="/learn/{PA}/{order[i - 1]}/">← Previous stage: {STAGES[order[i - 1]]["title"].split(":")[0]}</a>' if i > 0 else f'<a href="/learn/{PA}/">← The whole roadmap</a>'
    projs = "".join(f'<div class="proj"><h3>{E(n)}</h3><p>{E(w)}</p><p><b>You learn:</b> {E(l)}</p><p><b>Done when:</b> {E(d)}</p></div>' for n, w, l, d in s["projects"])
    inner = f"""<p><b>Time:</b> {E(s['weeks'])}.</p>
<div class="box"><b>Goal of this stage.</b> {E(s['goal'])}</div>
<h2>By the end you can</h2>{ul([E(x) for x in s['can']])}
<h2>Skills to build, in order</h2>{tbl(["Skill", "Why it matters", "How to learn it"], s["skills"])}
<h2>What you need</h2>{tbl(["Item", "Rough cost", "Note"], s["kit"])}
<h2>Projects</h2>{projs}
<h2>Concepts to be able to explain</h2>{ul([E(x) for x in s['concepts']])}
<h2>Ready for the next stage when</h2>{ul([E(x) for x in s['gate']])}
<h2>Common mistakes</h2>{ul([E(x) for x in s['pitfalls']])}
<h2>Check before you rely on this</h2>{ul(["Current prices and availability of kits and boards.", "That the open libraries and robot arms named in tutorials still work with current software versions.", "Safety rules for your region before running any robot near people."])}
<p>{prv} · {nxt}</p>"""
    emit(PA, key, s["title"], f"{s['title']}: {s['goal']}", [PA_HUB], "AI · Physical AI", E(s["goal"]), inner)


def pa_hub():
    cards = "".join(f'<a href="/learn/{PA}/{k}/"><b>{E(k.title())}</b>{E(STAGES[k]["weeks"])}.<br>{E(STAGES[k]["goal"])}</a>' for k in STAGES)
    ladder = tbl(["", "Crawl", "Walk", "Fly"], [
        ("Robot does", "Moves and senses on purpose", "Does a useful task in a real room", "Follows instructions on new tasks and places"),
        ("Intelligence", "Hand-written rules and control loops", "Learned perception, learned skills", "General models plus a data engine"),
        ("Data", "Sensor logs", "Versioned episodes", "Data engine, fleet telemetry"),
        ("Proof", "It works three times in a row", "Success rate over many trials", "Generalisation, cost per task, safety case"),
        ("Where it runs", "Microcontroller, small computer, simulator", "Edge GPU board plus a training PC", "Training cluster plus managed fleet"),
        ("Main risk", "Wiring and power faults", "Sim-to-real gap, thin data", "Unrepeatable demos, safety, cost")])
    inner = f"""<h2>What Physical AI is</h2>
<p>Physical AI is intelligence that acts in the physical world: robots, drones, vehicles, machines and devices with sensors and motors. A chat model works with text. A Physical AI system has to see, decide and move in real time, with noise, delay, wear and people nearby. That makes it slower to build, more expensive to test and far more careful about safety.</p>
<h2>The roadmap: crawl, walk, fly</h2>
<p>Start small and real, then add learning, then add scale. Each stage ends with a test you must pass before the next. Skipping a stage is the most common reason people stall.</p>
<div class="steps">{cards}</div>
{ladder}
<h2>The layers of a Physical AI system</h2>
{tbl(["Layer", "The job", "Where you meet it"], [
    ("Body", "Frame, motors, joints, power", "Crawl: kits and wiring"),
    ("Sensors", "Camera, depth, lidar, motion, touch", "Crawl and Walk"),
    ("Low-level control", "Fast loops that move motors safely", "Crawl: PID; Walk: ROS 2 controllers"),
    ("Perception", "Turn sensor data into objects and places", "Walk: detection, SLAM"),
    ("Planning and policy", "Decide what to do next", "Walk: navigation, imitation, RL; Fly: VLA models"),
    ("Simulation", "Practise and test without risk", "All stages"),
    ("Data and training", "Collect, version and learn from episodes", "Walk and Fly: the data engine"),
    ("Compute on the robot", "Run models within power and speed limits", "Walk: edge boards"),
    ("Operations", "Monitor, update, roll back, support", "Fly: fleets"),
    ("Safety and evaluation", "Prove it works and is safe", "All stages, heavier each time")])}
<h2>How this connects to data and AI work</h2>
<p>Robots produce data: sensor logs, camera frames, demonstration episodes, results. Collecting it with timestamps, versioning it, checking its quality and tracing it from a deployed robot back to the exact data it learned from is data engineering applied to machines. It is where people from a data background have a real head start.</p>
<h2>Where to go next</h2>
<ul><li><a href="/learn/{PA}/crawl/">Start with Crawl</a>.</li>
<li><a href="/learn/edge-video-ai/">Edge video AI</a>, camera AI on small devices.</li>
<li><a href="/learn/local-llm/">Local LLM: a language model on your own device</a>, useful for robots that must talk or reason without internet.</li>
<li><a href="/problems/">Hard problems</a>.</li></ul>"""
    emit(PA, "", "Physical AI: a roadmap from crawl to fly",
         "Physical AI roadmap: crawl, walk, fly. Skills, kits, projects and tests that take you from basics to intermediate to advanced robot intelligence.",
         [], "AI · Physical AI",
         "A staged route into robots and machines that sense and act, from your first sensor to general robot models and fleets. Each stage has skills, a kit, projects and a test to pass before you move on.", inner)


# ───────────────────────── Local LLM ─────────────────────────
LL = "local-llm"
LL_HUB = ("Local LLM", f"/learn/{LL}/")

LAYERS = [
    ("1. Hardware", "Memory holds the model; memory speed sets the speed.", "Pick a device with enough fast memory. Memory is the limit, not the processor.",
     "Laptop or PC with 16 GB or more; Apple silicon with unified memory; a GPU with 12 GB or more of video memory",
     "Recent phone with 8 GB or more of RAM", "Mini PC, Mac mini, Raspberry Pi 5 (8 or 16 GB), Jetson-class board"),
    ("2. Model", "The weights: a file that holds what the model learned.", "Choose a size that fits your memory, a licence you may use, and a language and skill that fit the job.",
     "7 to 14 billion parameters on 16 GB; 30 billion and up on 32 GB or more", "1 to 4 billion parameters", "1 to 8 billion on small boards; larger on a mini PC"),
    ("3. Compression (quantisation)", "Store the numbers in fewer bits so the model fits and runs faster.", "Pick a 4-bit version first; go higher if quality is poor and memory allows.",
     "GGUF files at 4 or 5 bits; MLX 4-bit on Apple silicon", "4-bit, often a format the phone runtime prefers", "GGUF 4-bit; or the runtime's own format on a Jetson"),
    ("4. Runtime (inference engine)", "Software that loads the file and produces words.", "Choose one engine for your device and learn its settings (context length, threads, offload).",
     "Ollama, LM Studio, llama.cpp, MLX, llamafile", "Apple Foundation Models and MLX Swift (iPhone); Google AI Edge and ExecuTorch, MLC LLM (Android); llama.cpp apps",
     "llama.cpp server, Ollama, TensorRT-LLM or similar on Jetson"),
    ("5. Local API", "A local web address your apps call, shaped like a cloud model API.", "Start the engine's server on localhost so tools written for a cloud API can switch with one setting.",
     "OpenAI-compatible server in Ollama, LM Studio or llama.cpp", "An in-app call, or a small local server inside the app", "OpenAI-compatible server on the box, reachable only on its own network"),
    ("6. Interface", "How a person talks to it.", "Decide chat, voice, command line, or embedded in another app.",
     "LM Studio, Open WebUI, Jan, editor plugins", "Chat apps built on the runtimes above, or your own app", "A kiosk screen, a local web page, or voice with local speech-to-text and text-to-speech"),
    ("7. Knowledge (retrieval)", "Let the model use your documents without sending them anywhere.", "Split documents, make embeddings with a small local model, store them, search, and pass the best passages in.",
     "A local embedding model plus SQLite, Chroma, LanceDB or FAISS", "A small on-device index; keep it modest", "The same, pre-built on a stronger machine and copied across"),
    ("8. Tools and agents", "Let the model do things: read files, run searches, call programs.", "Expose a few safe tools with narrow permissions. Local models call tools less reliably, so test each one.",
     "Local MCP servers, function calling in the runtime", "App functions the model may call; keep few", "A short list of fixed tools; no free-form shell access"),
    ("9. Security and privacy", "Prove nothing leaves, and protect what is stored.", "Encrypt the disk, keep prompts and logs local, block outgoing connections you do not need, and check that apps do not phone home.",
     "Disk encryption, firewall rules, offline mode in the app", "Device encryption, app permissions", "Disk encryption, firewall with no outbound rule, physical access control"),
    ("10. Updates and operations", "Getting new models and fixes on without internet.", "Decide how files arrive, verify them with checksums, keep versions, and keep a way back.",
     "Download, verify, keep the old file", "App store updates; models bundled or downloaded once", "A signed bundle on a USB drive, with a written update and rollback routine"),
    ("11. Testing and monitoring", "Know it still works and is good enough.", "Keep a small fixed test set. Run it after every model or setting change. Record speed, memory and answer quality.",
     "Script with 20 to 50 test prompts", "The same set, run on the target phone, warm and hot", "The same set, run with the network cable pulled"),
]

SIZE = [("8 GB", "Up to about 3 to 4 billion parameters at 4-bit", "Short chats, summaries, simple extraction"),
        ("16 GB", "About 7 to 9 billion; some 12 to 14 billion with a short context", "Everyday assistant, coding help, retrieval over notes"),
        ("32 GB", "About 14 to 32 billion at 4-bit", "Stronger writing and coding, longer documents"),
        ("64 GB or more", "About 70 billion at 4-bit, or several smaller models at once", "Close to a good cloud model for many tasks, slower")]


def ll_hub():
    lay = tbl(["Layer", "The job", "What you must do", "Desktop", "Mobile", "Offline box"], LAYERS)
    inner = f"""<h2>The idea</h2>
<p>A local LLM is a language model that runs entirely on hardware you hold: your desktop, your phone, or a small box with no internet connection at all. The model is a file. A program called a runtime loads the file and produces text. Nothing is sent to anyone.</p>
<div class="steps"><div><b>Why do it</b>Privacy, working with no signal, no per-use bill, steady speed, and full control of the version.</div>
<div><b>What you give up</b>The very best quality, easy scaling, and automatic updates. You become the operator.</div>
<div><b>Who it fits</b>Private notes and records, field and remote work, factories, ships, clinics, and anything that must work when the network does not.</div></div>
<h2>The one rule that decides most things: memory</h2>
<p>A model must sit in memory to run. As a rough guide, a 4-bit model needs a little over half a gigabyte for each billion parameters, plus one to four gigabytes for the context and the system. Speed depends mostly on how fast that memory is. Use this table to start, then test.</p>
{tbl(["Memory for the model", "Comfortable model size (estimate)", "What it is good for"], SIZE)}
<h2>The full stack, layer by layer</h2>
<p>Eleven layers. For each: the concept, what you must actually do, and the options for each place you may run it. Read across for your target; the pages below go deeper.</p>
{lay}
<h2>Choose your target</h2>
<div class="steps"><a href="/learn/{LL}/desktop/"><b>Desktop or laptop</b>The easiest start and the best quality. Begin here whatever your goal.</a>
<a href="/learn/{LL}/mobile/"><b>Mobile</b>A phone or tablet. Small models, tight memory, heat and battery.</a>
<a href="/learn/{LL}/offline-device/"><b>Offline device</b>A box with no internet at all. Everything must be brought in and checked first.</a></div>
<h2>A sensible order</h2>
<ol><li>Run a model on a desktop with an easy app, to see what is possible. An afternoon.</li>
<li>Switch to a runtime you can script, and call it through its local API.</li>
<li>Add your documents with retrieval, and write a test set.</li>
<li>Only then shrink to a phone or a small offline box, and re-run the same tests. Quality will drop; the tests tell you how much.</li></ol>
<h2>Questions</h2>
<div class="qa"><p><b>Can a local model match a cloud model?</b> For many everyday tasks a good 7 to 30 billion model is enough. For the hardest reasoning and long tasks the best cloud models are still ahead. Measure on your own tasks.</p>
<p><b>Is it really private?</b> Only if the app is. Some apps send usage data. Use offline mode, block the network for that app, and test with the cable out.</p>
<p><b>Do I need a GPU?</b> No. A modern laptop runs small models on the CPU. A GPU or Apple silicon makes larger models usable.</p>
<p><b>Where do local models fit with cloud ones?</b> Often side by side: local for private or offline work, cloud for the hardest tasks, behind one interface so you can switch. See <a href="/learn/ai-gateways/">AI gateways</a>.</p></div>
<h2>Check before you rely on this</h2>
{ul(["Current model names, sizes and licences. They change every few months; read the licence before commercial use.", "That your chosen runtime supports your device and model format today.", "Real memory and speed on your own device, with your own prompts.", "That the app you pick really sends nothing out."])}
<h2>Where to go next</h2>
{ul(['<a href="/learn/which-model/">Which AI model for which job</a>.', '<a href="/learn/ai-universe/">The AI Universe</a>, where every layer above sits on the map.', '<a href="/learn/physical-ai/">Physical AI</a>, for robots that must reason with no internet.'])}"""
    emit(LL, "", "Local LLM: a language model on your own device, with no internet",
         "Run a large language model locally on desktop, mobile or a fully offline device. The concept, the eleven layers of the stack, what to do at each, and the options for each target.",
         [], "AI · Local models",
         "A language model that runs on your own hardware, so nothing leaves it and it works with no internet. This page gives the idea, then the full stack: for each layer, what it is, what you must do, and what to choose on desktop, mobile and a fully offline box.", inner)


def ll_desktop():
    steps = [("1. Check your memory", "Find your RAM (or video memory on a GPU). Use the size table on the main page to choose a model size."),
             ("2. Install an easy app", "Install Ollama or LM Studio. Both download a model and run it with one click."),
             ("3. Download a 4-bit model", "Pick a well-known family at a size that fits. Start small and go larger only if it is too weak."),
             ("4. Test it with your own prompts", "Write 20 real questions from your work. Note speed and quality. This becomes your test set."),
             ("5. Turn on the local server", "Both apps can serve an OpenAI-compatible API on localhost. Point a script or tool at it."),
             ("6. Add a better interface", "Open WebUI or Jan give chat history, documents and multiple models."),
             ("7. Add your documents", "Chunk, embed with a small local embedding model, store in a local index, and retrieve into the prompt."),
             ("8. Add one or two tools", "A file reader or a local search, behind a narrow permission. Test each."),
             ("9. Lock it down", "Encrypt the disk, keep logs local, and check the app makes no outside calls.")]
    opts = tbl(["Layer", "Easiest start", "More control", "Notes"], [
        ("Runtime", "Ollama, LM Studio", "llama.cpp; MLX on Apple silicon", "MLX is fast on Apple chips; llama.cpp runs almost anywhere"),
        ("Model file", "Whatever the app downloads", "GGUF files from a public model hub", "Choose 4-bit first; check the licence"),
        ("Local API", "Built in to Ollama and LM Studio", "llama.cpp server", "OpenAI-compatible, so cloud-ready tools work"),
        ("Interface", "LM Studio, Jan", "Open WebUI, editor plugins", "Pick what your team already uses"),
        ("Retrieval", "App's built-in document chat", "Your own: embedding model plus SQLite, Chroma, LanceDB or FAISS", "Own pipeline gives you control over quality"),
        ("Tools", "Few built-in options", "Local MCP servers", "Keep the list short"),
        ("Speed", "Defaults", "GPU offload, context length, batch size, flash attention", "Longer context costs more memory")])
    inner = f"""<h2>Why start here</h2><p>A desktop or laptop has the most memory, the best cooling and the easiest tools. Whatever your final target is, learn on a desktop first, then shrink.</p>
<h2>Do this, in order</h2><ol>{"".join(f"<li><b>{E(a)}.</b> {E(b)}</li>" for a, b in steps)}</ol>
<h2>Options for each layer</h2>{opts}
<h2>What good looks like</h2>{ul(["First words appear within a second or two, then steady output.", "Your 20-prompt test set gives answers you would accept at least most of the time.", "An app on your machine calls the local API with only a setting changed.", "With the network off, everything still works."])}
<h2>Common problems</h2>{ul(["Too slow: the model is too big for memory and is swapping. Use a smaller or more compressed one.", "Odd or poor answers: the model is too small or too compressed for the task, or the context is too short.", "Document answers are wrong: the fault is usually in chunking and search, not in the model.", "The machine gets hot or loud: lower the context length, use a smaller model."])}
<p><a href="/learn/{LL}/">← The whole stack</a> · <a href="/learn/{LL}/mobile/">Next: mobile →</a></p>"""
    emit(LL, "desktop", "Local LLM on a desktop or laptop", "Run a local LLM on a desktop or laptop: steps, options for each layer, what good looks like, common problems.",
         [LL_HUB], "AI · Local models", "The easiest place to begin, and the best quality you can run locally. Steps in order, then the options for each layer of the stack.", inner)


def ll_mobile():
    opts = tbl(["Layer", "iPhone and iPad", "Android", "Notes"], [
        ("Runtime", "Apple's on-device model framework on devices that support it; MLX Swift; llama.cpp-based apps; Core ML", "Google AI Edge and MediaPipe LLM Inference; Gemini Nano through the system service on supported phones; ExecuTorch; MLC LLM; llama.cpp", "Support depends on the device model and operating system version"),
        ("Model", "1 to 4 billion parameters; the system's built-in model where available", "1 to 4 billion parameters; the system's built-in model where available", "Smaller models answer faster and heat less"),
        ("Compression", "4-bit, in the format the runtime wants", "4-bit, often a runtime-specific format", "Convert once on a computer, then ship the result"),
        ("Interface", "Your own app, or an off-the-shelf local chat app", "Your own app, or an off-the-shelf local chat app", "Voice is natural on a phone; use on-device speech-to-text"),
        ("Retrieval", "Small index in the app; modest document count", "Small index in the app; modest document count", "Build the index on a computer and copy it over"),
        ("Distribution", "App plus a model downloaded once, or bundled", "App plus a model downloaded once, or bundled", "Model files are large; plan storage and first-run download")])
    inner = f"""<h2>What is different on a phone</h2>
{tbl(["Limit", "What it means"], [("Memory", "Phones share RAM with the system and other apps. Expect room for a model of about 1 to 4 billion parameters, not more."),
    ("Heat and battery", "Long generation makes the phone hot and slows it down. Test when warm, not just cold."),
    ("Storage and app size", "A 4-bit 3 billion model is a couple of gigabytes. Plan how it arrives."),
    ("Operating system rules", "Apps are stopped in the background and limited in memory. Test with other apps open."),
    ("Choice of models", "Fewer ready options, and each runtime accepts only certain formats.")])}
<h2>Two routes</h2>
<div class="steps"><div><b>Use what the phone already has</b>Newer phones ship an on-device model with an official programming interface. Least work, best battery, but you accept its model and its limits.</div>
<div><b>Bring your own model</b>Pick a small open model, convert it for a mobile runtime, and ship it in your app. More work, full control, and you own the heat and memory problems.</div></div>
<h2>Do this, in order</h2>
<ol><li><b>Decide the job.</b> Short, narrow tasks work best: rewrite, summarise, classify, extract, answer from a small set of notes.</li>
<li><b>Prove it on a desktop first</b> with a 1 to 4 billion model and your test set. If it fails there it will fail on the phone.</li>
<li><b>Pick the route</b> (built-in or your own) and the runtime from the table below.</li>
<li><b>Compress and convert</b> the model on a computer; check quality against the test set again.</li>
<li><b>Build a thin app</b> that loads the model, streams words to the screen, and can be cancelled.</li>
<li><b>Measure on the real phone:</b> first-word time, words per second, memory, battery drain per task and temperature after ten minutes.</li>
<li><b>Handle the real world:</b> low-memory kills, interrupted downloads, model updates, and a clear message when the phone is too old.</li></ol>
<h2>Options for each layer</h2>{opts}
<h2>Common problems</h2>{ul(["The app is killed by the system: the model is too large for the memory budget. Use a smaller one.", "Fast at first, then slow: heat. Shorten outputs, lower the context, pace the work.", "Works on your phone, not on customers': test across memory sizes and chip generations.", "Answers are weak: narrow the task, add retrieval, or move heavier work to a nearby computer you control."])}
<p><a href="/learn/{LL}/desktop/">← Desktop</a> · <a href="/learn/{LL}/offline-device/">Next: offline device →</a></p>
<h2>Check before you rely on this</h2>{ul(["Which phones and operating system versions your chosen runtime and any built-in model support. This changes every release.", "Each runtime's accepted model formats and licence terms.", "Store rules about shipping or downloading large model files."])}"""
    emit(LL, "mobile", "Local LLM on a phone or tablet", "Run a local LLM on iPhone and Android: limits, two routes, steps in order and options for each layer.",
         [LL_HUB], "AI · Local models", "A small language model inside your phone, working with no signal. What is different from a desktop, and what to choose at each layer.", inner)


def ll_offline():
    parts = tbl(["Part", "Options", "Notes"], [
        ("Computer", "Mini PC with 32 GB or more; Mac mini; Raspberry Pi 5 with 8 or 16 GB; Jetson-class board", "Bigger memory beats a faster chip. A Pi suits 1 to 4 billion models."),
        ("Storage", "A fast SSD of 500 GB or more", "Models and documents are large; SD cards wear out."),
        ("Power", "Mains with a small UPS, or a battery pack for portable use", "A clean shutdown saves the disk."),
        ("Screen and input", "A touchscreen, a keyboard, or a microphone and speaker", "Decide the way people will use it."),
        ("Speech in", "A local speech-to-text engine (whisper.cpp or similar)", "Works with no internet."),
        ("Speech out", "A local text-to-speech engine (Piper or similar)", "Pick a voice in your language."),
        ("Case and cooling", "A fanless case for quiet; a fan for speed", "Heat decides sustained speed.")])
    stack = tbl(["Layer", "Choice for an offline box", "Why"], [
        ("Operating system", "A long-term-support Linux, installed from a local image", "Stable; no surprise updates"),
        ("Runtime", "llama.cpp server or Ollama, run as a system service that starts on boot", "Self-contained, works with no network"),
        ("Model", "One or two 4-bit models, version-pinned, with checksums recorded", "You can reproduce and roll back"),
        ("Embeddings and index", "Small local embedding model; SQLite or LanceDB; index built ahead of time", "No outside calls"),
        ("Interface", "A local web page on the device, or a kiosk app, or voice", "Needs only the box"),
        ("Tools", "A short fixed list; no open shell", "Limits damage from a bad answer"),
        ("Security", "Disk encryption, no outbound network rule, locked ports, physical access control", "Offline is a policy, not just a cable"),
        ("Updates", "A signed bundle on a USB drive, checksum check, a written procedure, and the previous bundle kept", "The only path in")])
    inner = f"""<h2>What 'no internet at all' changes</h2>
<p>Everything the box will ever need must be brought in and checked beforehand: the operating system, the runtime, the model, the embedding model, speech models, the software libraries, and your documents. There is no download later, no cloud fallback and no quick search for an error message. So the work moves earlier: choose, collect, verify, then test with the network gone.</p>
<h2>Parts</h2>{parts}
<h2>The software stack</h2>{stack}
<h2>Build it, in order</h2>
<ol><li><b>Write the job and the test set.</b> What must it do with no help? Twenty to fifty real prompts, with what a good answer is.</li>
<li><b>Prove the stack on a desktop with the internet on.</b> Same runtime, same model, same test set.</li>
<li><b>Make the offline bundle.</b> Collect every file: operating-system packages, runtime binaries, Python wheels or containers, models, embedding model, speech models, documents. Record each file's checksum and version in a manifest.</li>
<li><b>Prepare the device from the bundle only.</b> Install from local media. If anything tries to reach the internet, you have found a missing piece; add it to the bundle.</li>
<li><b>Pull the cable and test.</b> Turn Wi-Fi and Ethernet off, run the whole test set, restart the box, run it again.</li>
<li><b>Lock it down.</b> Disk encryption, no outbound traffic rule, closed ports, off-by-default remote access, a physical lock where it matters.</li>
<li><b>Write the update and recovery routine.</b> How a new bundle arrives, how it is checked, how to roll back, what to do if the disk fails.</li>
<li><b>Run a soak test.</b> A day of continuous use; watch heat, memory and disk.</li></ol>
<h2>Things people forget</h2>{ul(["The clock: with no network the time drifts. Add a battery-backed clock.", "Licences: some model and software licences have terms about use and distribution. Read them before shipping a device.", "Logs: keep them local, rotate them, and decide who may read them (prompts can hold private information).", "Support: you cannot log in remotely. Write a one-page recovery guide for the person who owns the box.", "Dependencies pulled at start-up: some tools quietly fetch files the first time. Test from a clean install."])}
<h2>When this is the right answer</h2>
<p>Clinics, ships, farms, factories, field offices, courtrooms and homes where data must not leave and the network is poor or forbidden. It is not the right answer if you need the strongest model or want it to update itself.</p>
<p><a href="/learn/{LL}/mobile/">← Mobile</a> · <a href="/learn/{LL}/">The whole stack</a></p>
<h2>Check before you rely on this</h2>{ul(["Current board and model availability, and the memory they really give you.", "Model and software licences for your use.", "That a clean install from your bundle works with the network physically removed.", "Any rules for storing the kind of data your users will type into it."])}"""
    emit(LL, "offline-device", "Local LLM on an offline device: no internet at all",
         "Build a fully offline local LLM device: parts, the software stack, an offline bundle, step-by-step build, lock-down, updates and common misses.",
         [LL_HUB], "AI · Local models", "A box that runs a language model with no internet connection, ever. What to choose, how to bring everything in beforehand, and how to prove it works with the cable pulled.", inner)


def main():
    pa_hub()
    for k in STAGES:
        stage_page(k)
    ll_hub()
    ll_desktop()
    ll_mobile()
    ll_offline()


if __name__ == "__main__":
    main()
