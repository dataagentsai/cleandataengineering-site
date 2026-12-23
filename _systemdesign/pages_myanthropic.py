"""MyAnthropic section: what it takes to build an AI lab. Public information only, no claims about internals."""


def _flow(items, y, w=150, h=60, gap=50, x0=20, kinds=None):
    """A row of boxes joined by arrows. items: list of (title, [sub lines])."""
    b, a = kit.box, kit.arrow
    d = ""
    for i, (title, sub) in enumerate(items):
        x = x0 + i * (w + gap)
        k = kinds[i] if kinds else "bx"
        d += b(x, y, w, h, title, sub, k)
        if i:
            d += a(x - gap + 2, y + h // 2, x - 2, y + h // 2)
    return d


# ------------------------------------------------------------------ page 1: the map

def d_map():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(100, 22, "money and people", "tt", "middle") + t(500, 22, "the systems", "tt", "middle") + t(900, 22, "policy and company", "tt", "middle")
    d += b(15, 40, 170, 60, "1 Money", ["pays for all"], "bxm")
    d += b(15, 130, 170, 60, "4 Research talent", ["who decides what"], "bxm")
    d += b(200, 40, 280, 60, "9 Products", ["what customers see"], "solid")
    d += b(520, 40, 280, 60, "10 Distribution", ["how customers find it"], "bxs")
    d += b(200, 130, 280, 60, "8 Inference platform", ["serves the model"], "bx")
    d += b(520, 130, 280, 60, "7 Evaluation", ["measures the model"], "bx")
    d += b(200, 220, 280, 60, "6 Alignment, safety", ["shapes behaviour"], "bx")
    d += b(520, 220, 280, 60, "5 Training platform", ["makes the model"], "bx")
    d += b(200, 310, 280, 60, "3 Data", ["what it learns from"], "bxs")
    d += b(520, 310, 280, 60, "2 Compute", ["chips and network"], "bxs")
    d += b(815, 40, 170, 60, "11 Trust", ["and compliance"], "bxm")
    d += b(815, 130, 170, 60, "12 Policy", ["and legal"], "bxm")
    d += b(815, 220, 170, 60, "13 Company", ["and governance"], "bxm")
    d += a(482, 70, 518, 70)
    d += a(340, 128, 340, 102)
    d += a(518, 160, 482, 160)
    d += a(340, 218, 340, 192)
    d += a(660, 218, 660, 192)
    d += a(660, 308, 660, 282)
    d += a(340, 308, 340, 282)
    d += t(500, 400, "solid arrows: what feeds what. Dashed boxes: money, people and policy, which wrap around everything", "sm", "middle")
    return figure(1000, 420, d,
                  "Thirteen layers. In the middle, products and distribution on top, then inference and evaluation, then alignment and training, then data and compute at the bottom. Money and research talent on the left. Trust, policy and company on the right.",
                  "The 13 layers. Numbers match the table below.")


def d_buildable():
    b, t = kit.box, kit.text
    d = t(250, 24, "described here, no recipe", "tt", "middle") + t(750, 24, "can be built by a small team", "tt", "middle")
    d += b(30, 45, 200, 50, "1 Money", [], "bxm") + b(260, 45, 200, 50, "2 Compute (scale)", [], "bxm")
    d += b(30, 110, 200, 50, "3 Data (scale)", [], "bxm") + b(260, 110, 200, 50, "4 Research talent", [], "bxm")
    d += b(30, 175, 200, 50, "10 Distribution", [], "bxm") + b(260, 175, 200, 50, "11 Trust", [], "bxm")
    d += b(30, 240, 200, 50, "12 Policy", [], "bxm") + b(260, 240, 200, 50, "13 Company", [], "bxm")
    d += b(520, 45, 220, 50, "8 Inference platform", [], "bx") + b(760, 45, 220, 50, "9 Products", [], "bx")
    d += b(520, 110, 220, 50, "7 Evaluation", [], "bx") + b(760, 110, 220, 50, "6 Safety checks", [], "bx")
    d += b(520, 175, 460, 50, "5 Training platform (small scale, last)", [], "bxs")
    d += t(500, 330, "money, people and policy decide who can start; the systems on the right are the part this site can teach", "sm", "middle")
    return figure(1000, 350, d, "Left: layers that are money, people and policy, described but not given a recipe. Right: layers a small team can build.",
                  "Where this section can help and where it cannot.")


MAP = dict(
    slug="myanthropic", group="MyAnthropic", order=10,
    title="MyAnthropic: what it takes to build an AI lab",
    summary="A map of the thirteen layers someone would need to do what an AI lab does, from money and chips to products and policy.",
    blocks=[
        ("p", "This section asks one question: if someone wanted to do what an AI lab such as Anthropic does, what would they need? Everything here comes from public information only: published papers, public product pages, public documentation and general engineering knowledge. It makes no claim about how any company works inside, and it does not say what any company spends or decides."),
        ("p", "A lab is not one thing. It is a stack of thirteen layers. Customers see only the top one, the products. Below it sit the platforms that serve and make the model, and around all of it sit money, people and rules. If one layer is missing, the rest cannot carry the load."),
        ("h", "The thirteen layers in one picture"),
        ("f", d_map),
        ("p", "Read the picture from the bottom. Data and compute go into the training platform, which makes a model. Alignment and safety work shapes how the model behaves. Evaluation measures it and decides whether it may leave. The inference platform serves it, products wrap it, and distribution puts it in front of customers."),
        ("h", "The table of layers"),
        ("t", ["Layer", "What is required", "Why it is hard", "Which page teaches it"], [
            ("1 Money", "Very large, patient funding, years before revenue", "The cost comes first and the payoff is uncertain", "This page, honest paragraph below"),
            ("2 Compute", "Thousands of chips joined by fast networks, plus storage and a scheduler", "Chips are scarce, and one broken chip can stall a whole run", "MyAnthropic: compute, data, training"),
            ("3 Data", "Large, legal, cleaned and mixed text, code and feedback data", "Quality and rights matter more than size", "MyAnthropic: compute, data, training"),
            ("4 Research talent", "People who can design, run and judge experiments", "Few exist, and results are hard to predict", "MyAnthropic: compute, data, training"),
            ("5 Training platform", "Software that runs and restarts long jobs across many chips", "Runs last weeks, and failure is normal", "MyAnthropic: compute, data, training"),
            ("6 Alignment and safety", "Methods and tests that shape and check behaviour", "Good behaviour is hard to define and hard to prove", "MyAnthropic: safety and evals"),
            ("7 Evaluation", "Test suites, graders and release gates", "Tests get stale, and models can be tuned to the test", "MyAnthropic: safety and evals"),
            ("8 Inference platform", "Servers that answer many requests fast and cheaply", "Memory and cost per answer set the limits", "MyAnthropic: serving and products"),
            ("9 Products", "Model family, API and console, chat app, coding agent, agent SDK, enterprise plans", "Each product has its own users, failures and support", "MyAnthropic: serving and products"),
            ("10 Distribution", "Direct sales, self-serve sign-up, cloud marketplaces", "Customers must trust it and find it", "MyAnthropic: trust, policy, company"),
            ("11 Trust and compliance", "Security, privacy, audits, data handling promises", "Promises must be kept and proved", "MyAnthropic: trust, policy, company"),
            ("12 Policy and legal", "Usage rules, contracts, law in many countries", "Rules differ by country and change", "MyAnthropic: trust, policy, company"),
            ("13 Company and governance", "Structure, leadership, who can say stop", "Speed, safety and money pull in different directions", "MyAnthropic: trust, policy, company"),
        ]),
        ("h", "An honest paragraph"),
        ("p", "Layers 1 to 4 and layers 10 to 13 are money, people and policy. A system design site can describe them and explain why they are hard, but it cannot give a build recipe for them. Nobody can follow steps to raise funding, hire a research team or win trust. What a small team can build is in the middle of the stack: serving a model, an API, a chat app, a coding agent and an evaluation platform. The last page, MyAnthropic: what a small team can do, gives the order."),
        ("f", d_buildable),
        ("h", "How to read the rest of the section"),
        ("l", [
            "MyAnthropic: compute, data, training covers layers 2 to 5.",
            "MyAnthropic: safety and evals covers layers 6 and 7, and why release gates exist.",
            "MyAnthropic: serving and products covers layers 8 and 9. The deep builds are in MyLLMServer and MyClaudeCode.",
            "MyAnthropic: trust, policy, company covers layers 10 to 13.",
            "MyAnthropic: what a small team can do gives a build order.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Pick a layer you could start on this month. Which layers does it depend on?",
            "Which layer would you guess is cheapest to get wrong early and fix later? Which is the most expensive?",
            "Why does the picture put money and policy around the stack and not inside it?",
        ]),
    ],
)


# ------------------------------------------------------------------ page 2: compute, data, training

def d_compute():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(380, 15, 240, 56, "One training run", ["weeks long"], "solid")
    for x, title, sub in [(20, "Chips", ["accelerators"]), (210, "Fast network", ["chips talk often"]), (400, "Storage", ["data, checkpoints"]),
                          (590, "Scheduler", ["who gets what"]), (780, "Monitoring", ["spot bad chips"])]:
        d += b(x, 130, 180, 60, title, sub, "bx") + a(x + 90, 128, 500, 73)
    d += t(500, 225, "if any one of these is slow or broken, all the chips wait for it", "sm", "middle")
    return figure(1000, 245, d, "A training run depends on chips, a fast network, storage, a scheduler and monitoring.",
                  "Compute is a system of five parts, not just chips.")


def d_data():
    d = _flow([("Sources", ["web, books, code"]), ("Clean", ["drop junk"]), ("Remove copies", ["dedupe"]),
               ("Mix", ["choose the blend"]), ("Training set", ["ready to use"])], 30, kinds=["bxs", "bx", "bx", "bx", "solid"])
    d += kit.text(500, 125, "each step throws data away; what is left decides what the model can do", "sm", "middle")
    return figure(1000, 145, d, "Data goes from sources through cleaning, removing duplicates and mixing to a training set.",
                  "Data work is mostly choosing what to keep.")


def d_training():
    d = _flow([("Pretrain", ["learn language"]), ("Fine-tune", ["learn tasks"]), ("Preference", ["learn what is good"]),
               ("Checkpoint", ["save, resume"]), ("Evaluate", ["is it better?"])], 30, kinds=["solid", "bx", "bx", "bxs", "bx"])
    d += kit.text(500, 125, "after every stage the model is saved, so a crash costs hours and not weeks", "sm", "middle")
    return figure(1000, 145, d, "Training stages: pretrain, fine-tune, learn from preferences, checkpoint, evaluate.",
                  "Public descriptions of modern training follow stages like these.")


COMPUTE = dict(
    slug="myanthropic-compute-data-training", group="MyAnthropic", order=20,
    title="MyAnthropic: compute, data, training and research talent",
    summary="The four hardest and most expensive layers: chips and networks, data, the software that runs training, and the people who steer it.",
    blocks=[
        ("p", "These layers make the model itself. They are the part of an AI lab that costs the most and teaches the least to outsiders, because each piece needs scale to matter. This page explains what each layer is and why it is hard, using only public ideas. It gives no recipe, because the main inputs are money and people."),
        ("h", "Compute: chips, network, storage"),
        ("f", d_compute),
        ("p", "Training a large model means splitting the work across thousands of chips that must constantly share results. So the network between chips matters as much as the chips. Storage must feed data in and save progress out. A scheduler decides which job gets which chips. Monitoring finds chips that are failing. Chips do fail during long runs, so the software must expect it."),
        ("h", "Data: what the model learns from"),
        ("f", d_data),
        ("p", "More data helps only if it is good, legal and varied. Teams clean out junk, remove copies so the model does not memorise them, and choose a blend of text, code and other sources. They also need the right to use the data, which is a policy question as much as an engineering one. The same data, mixed differently, gives a different model."),
        ("h", "Training platform: the software that runs the job"),
        ("f", d_training),
        ("p", "The training platform starts the job, spreads it over chips, saves checkpoints and restarts after a failure. Training usually has stages: first a long phase that learns general language, then smaller phases that teach tasks and what people prefer. Each stage needs its own data and its own checks. See the queues and reliability pages for the general ideas of retry and recovery."),
        ("h", "Research talent"),
        ("p", "People decide what to try, read the results and notice when a number looks wrong. Experiments are expensive, so a good researcher saves a team many failed runs. This is a hiring and culture problem. No page can give a recipe for it, and the later pages assume you cannot buy it."),
        ("h", "The layers side by side"),
        ("t", ["Layer", "Ask yourself", "Warning sign"], [
            ("Compute", "What happens to the run when one chip fails?", "The whole job restarts from the beginning"),
            ("Data", "Can we say where each source came from and that we may use it?", "Nobody can name the sources"),
            ("Training platform", "How much work is lost if we crash now?", "Checkpoints are rare or untested"),
            ("Research talent", "Who can say a result is wrong?", "Everyone trusts every chart"),
        ]),
        ("p", "There is a trade-off between size and speed of learning. A bigger run may give a better model, but it gives feedback weeks later. Small runs give quick answers but may not predict big-run behaviour."),
        ("h", "Check yourself"),
        ("l", [
            "If a chip fails once a week and you use a thousand, how often does your run see a failure?",
            "Why can mixing the same data differently change the model?",
            "What would you save at a checkpoint, and how would you test that it restores?",
        ]),
    ],
)


# ------------------------------------------------------------------ page 3: safety and evals

def d_safety_layers():
    b, t = kit.box, kit.text
    d = b(20, 20, 960, 230, "", [], "bxm") + t(500, 42, "Rules and law", "tt", "middle")
    d += b(60, 60, 880, 170, "", [], "bxs") + t(500, 82, "Monitoring and enforcement after release", "tt", "middle")
    d += b(100, 100, 800, 110, "", [], "bx") + t(500, 122, "Filters and system instructions around the model", "tt", "middle")
    d += b(400, 140, 200, 56, "The model", ["trained to behave"], "solid")
    d += t(500, 275, "no single ring is enough; each catches what the ring inside it missed", "sm", "middle")
    return figure(1000, 295, d, "Nested rings: the model in the centre, filters around it, monitoring around that, rules and law outside.",
                  "Safety is layers, not a switch.")


def d_eval_loop():
    d = _flow([("Test sets", ["tasks, risks"]), ("Run model", ["same tests each time"]), ("Score", ["graders, people"]),
               ("Gate", ["pass or hold"]), ("Release", ["or fix first"])], 30, kinds=["bx", "bx", "bx", "solid", "bxs"])
    d += kit.text(500, 125, "the same tests on every new model make results comparable", "sm", "middle")
    return figure(1000, 145, d, "Evaluation loop: test sets, run the model, score, gate, release or fix.",
                  "An evaluation is a loop that ends in a decision.")


def d_gate():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 70, 180, 60, "New model", ["candidate"], "bx") + a(202, 100, 258, 100)
    d += b(260, 70, 200, 60, "Release gate", ["agreed limits"], "solid")
    d += a(462, 85, 538, 45) + a(462, 115, 538, 155)
    d += b(540, 15, 200, 60, "Passes", ["ship it"], "bx") + b(540, 125, 200, 60, "Fails", ["fix, test again"], "bxs")
    d += a(742, 150, 778, 118) + b(780, 70, 200, 60, "Log the result", ["so we can compare"], "bxm")
    d += t(500, 225, "the limits are agreed before the test, so nobody can move them after seeing the score", "sm", "middle")
    return figure(1000, 245, d, "A new model meets a release gate with limits agreed in advance. It either passes and ships, or fails and goes back for fixes.",
                  "A gate works only if the limits are set first.")


SAFETY = dict(
    slug="myanthropic-safety-evals", group="MyAnthropic", order=30,
    title="MyAnthropic: alignment, safety, evaluation and release gates",
    summary="How a lab shapes a model's behaviour, measures it, and decides whether it may be released.",
    blocks=[
        ("p", "A trained model is not yet a product. It can be wrong, rude, unsafe or easy to trick. Alignment means shaping a model so it does what people actually want and avoids harm. Safety work checks that this held. Evaluation is the measuring that both depend on. This page uses public ideas only and makes no claim about how any lab does it inside."),
        ("h", "Alignment and safety are layers"),
        ("f", d_safety_layers),
        ("p", "Training can teach good habits, such as declining harmful requests. Around the model sit filters and written instructions. After release, monitoring looks for misuse and for new failures. Outside all of it are rules and law. If you depend on one ring only, the first clever trick gets through. The reliability page has the general idea of defence in layers."),
        ("h", "Evaluation: measure before you trust"),
        ("f", d_eval_loop),
        ("p", "An evaluation is a fixed set of tasks with a way to score the answers. Scoring may use exact answers, another model as a grader, or people. Run the same tests on every new model and you can see if it got better or worse. A test that never changes goes stale, and a model tuned to the test can pass it without being better. So teams keep refreshing tests and keep some hidden."),
        ("h", "Why release gates exist"),
        ("f", d_gate),
        ("p", "Everyone wants to ship, and a late-found problem costs more than an early one. A release gate is a rule that says the model may not go out until named checks pass. It exists to make the decision calmly, in advance, instead of under pressure on release day. Gates should be few, clear and written down with who may override them."),
        ("h", "The ideas side by side"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Layers of safety", "If this ring fails, what catches the problem?", "One filter is the whole plan"),
            ("Evaluation", "Would this test notice if the model got worse?", "Scores only ever go up"),
            ("Hidden tests", "Could the model have seen these questions?", "Same questions for a year"),
            ("Release gate", "Who can override it, and is that written down?", "Limits change after the score"),
        ]),
        ("p", "There is a trade-off between caution and usefulness. A model that refuses too much is safe but not helpful. A model that never refuses is helpful but risky. Evaluation should measure both sides."),
        ("h", "Check yourself"),
        ("l", [
            "Name two ways a model could pass your tests and still be bad.",
            "Who in your team may override a failed gate, and what must they write down?",
            "How would you measure that a model refuses too much?",
        ]),
    ],
)


# ------------------------------------------------------------------ page 4: serving and products

def d_serving():
    d = _flow([("Client", ["app or SDK"]), ("API gateway", ["keys, limits"]), ("Router", ["pick a server"]),
               ("Model servers", ["GPUs, batching"]), ("Stream back", ["token by token"])], 30, kinds=["bx", "bx", "bx", "solid", "bx"])
    d += kit.text(500, 125, "cost is set by memory on the chips and by how well requests are packed together", "sm", "middle")
    return figure(1000, 145, d, "A request goes from a client through an API gateway and a router to model servers and streams the answer back.",
                  "The inference platform, simply.")


def d_products():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(400, 120, 200, 70, "Model family", ["small to large"], "solid")
    items = [(20, 20, "API and console", "bx"), (390, 20, "Chat app", "bx"), (760, 20, "Coding agent", "bx"),
             (20, 230, "Agent SDK, tool protocol", "bx"), (390, 230, "Enterprise plans", "bxs"), (760, 230, "Cloud distribution", "bxs")]
    for x, y, s, k in items:
        d += b(x, y, 220, 56, s, [], k)
    d += a(130, 78, 410, 118) + a(500, 78, 500, 118) + a(870, 78, 590, 118)
    d += a(130, 228, 410, 192) + a(500, 228, 500, 192) + a(870, 228, 590, 192)
    d += t(500, 330, "one model family, many ways in; each way is a product with its own users", "sm", "middle")
    return figure(1000, 350, d, "A model family in the centre with six ways in: API and console, chat app, coding agent, agent SDK and tool protocol, enterprise plans, cloud distribution.",
                  "Public product pages show this shape: one model family behind several products.")


def d_layers_api():
    d = _flow([("Console", ["keys, usage, bills"]), ("API", ["messages, tools"]), ("Model", ["one family"]), ("Meter", ["count tokens"])],
              30, w=200, gap=50, kinds=["bx", "solid", "bx", "bxs"])
    d += kit.text(500, 125, "the console and the meter are what make the API a business and not a demo", "sm", "middle")
    return figure(1000, 145, d, "Console, API, model and usage meter in a row.", "What sits around the API.")


SERVING = dict(
    slug="myanthropic-serving-products", group="MyAnthropic", order=40,
    title="MyAnthropic: the inference platform and the products customers see",
    summary="How a model is served at scale, and the set of products that wrap one model family.",
    blocks=[
        ("p", "Everything before this page is invisible to customers. They meet only two layers: the inference platform that answers their requests, and the products built on it. This is also where a small team can do real work. This page uses public product descriptions and general engineering only."),
        ("h", "The inference platform"),
        ("f", d_serving),
        ("p", "Inference means running the trained model to answer a request. A gateway checks keys and limits, a router picks a server, and the server runs the model on chips, sending words back as they are made. Because chips and memory are expensive, servers pack many requests together. The load-balancing, caching and rate-limiting pages cover the general ideas. The deep build is MyLLMServer."),
        ("h", "The products customers see"),
        ("f", d_products),
        ("p", "Public information shows a family of models in several sizes, and several ways to reach them. The API and console let developers build their own things. A chat app serves everyday users. A coding agent works inside a developer's project. An agent SDK and a tool protocol help others build agents that use tools. Enterprise plans add controls for large organisations. Cloud distribution offers the same models through large cloud providers."),
        ("h", "The API and console in more detail"),
        ("f", d_layers_api),
        ("p", "The API takes messages and returns answers, with support for tools the model may call. Around it sit keys, limits, usage counts and billing. That wrapper is ordinary system design, and it is easy to underrate. The coding agent has its own design, covered in MyClaudeCode."),
        ("h", "Products side by side"),
        ("t", ["Product", "Who uses it", "What breaks first"], [
            ("Model family", "Everyone, indirectly", "Quality drops on a task nobody tested"),
            ("API and console", "Developers", "Rate limits, bills, key leaks"),
            ("Chat app", "Everyday users", "Long chats, slow answers, wrong answers stated confidently"),
            ("Coding agent", "Developers in a project", "A tool call that changes the wrong file"),
            ("Agent SDK and tool protocol", "Teams building agents", "Tools that return too much or are unsafe"),
            ("Enterprise", "Organisations", "Access control and audit gaps"),
            ("Cloud distribution", "Cloud customers", "Versions differ between channels"),
        ]),
        ("p", "There is a trade-off between one product that does everything and several that each do one thing well. Many products give focus but multiply support and testing."),
        ("h", "Check yourself"),
        ("l", [
            "What limits how many requests one server can answer at once?",
            "Why is a usage meter needed even if you do not charge anyone?",
            "Which product above would you build first, and which layers does it need?",
        ]),
    ],
)


# ------------------------------------------------------------------ page 5: trust, policy, company

def d_trust():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 50, 180, 60, "Customer data", ["prompts, files"], "bx") + a(202, 80, 258, 80)
    d += b(260, 50, 200, 60, "Handled by rules", ["who sees, how long"], "solid") + a(462, 65, 538, 45) + a(462, 95, 538, 115)
    d += b(540, 15, 220, 60, "Kept or deleted", ["as promised"], "bx") + b(540, 85, 220, 60, "Checked by others", ["audits, reports"], "bxs")
    d += a(762, 115, 818, 115) + b(820, 85, 160, 60, "Customer trust", [], "bxm")
    d += t(500, 190, "a promise about data is only worth what you can show: logs, audits and access limits", "sm", "middle")
    return figure(1000, 210, d, "Customer data flows through handling rules, is kept or deleted as promised and is checked by auditors, which builds customer trust.",
                  "Trust is a promise plus proof.")


def d_policy():
    d = _flow([("Usage rules", ["what is allowed"]), ("Contracts", ["with each customer"]), ("Enforcement", ["detect, warn, block"]),
               ("Law", ["differs by country"]), ("Review", ["rules get updated"])], 30, kinds=["bx", "bx", "solid", "bxs", "bx"])
    d += kit.text(500, 125, "rules that are written but never enforced are only words", "sm", "middle")
    return figure(1000, 145, d, "Usage rules, contracts, enforcement, law and review.", "Policy is a loop, not a document.")


def d_company():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(350, 15, 300, 56, "Who may say stop", ["written down"], "solid")
    for x, title, sub in [(40, "Speed", ["ship sooner"]), (400, "Safety", ["test longer"]), (760, "Money", ["revenue, funding"])]:
        d += b(x, 130, 200, 60, title, sub, "bx") + a(x + 100, 128, 500, 73)
    d += t(500, 230, "the three pull in different directions; governance decides who settles it", "sm", "middle")
    return figure(1000, 250, d, "Speed, safety and money all point to a box that says who may say stop.", "Governance settles the pulls between speed, safety and money.")


def d_distribution():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(380, 100, 240, 60, "The model family", ["one source"], "solid")
    for x, y, s in [(20, 20, "Direct sign-up"), (20, 180, "Sales to enterprises"), (740, 20, "Cloud marketplaces"), (740, 180, "Partner products")]:
        d += b(x, y, 240, 56, s, [], "bx")
    d += a(262, 48, 380, 118) + a(262, 208, 380, 145) + a(738, 48, 620, 118) + a(738, 208, 620, 145)
    d += t(500, 270, "each channel brings its own contracts, support and rules", "sm", "middle")
    return figure(1000, 290, d, "One model family reaching customers through direct sign-up, enterprise sales, cloud marketplaces and partner products.",
                  "Distribution is several doors to the same model.")


TRUST = dict(
    slug="myanthropic-trust-policy-company", group="MyAnthropic", order=50,
    title="MyAnthropic: trust, policy, company and distribution",
    summary="The non-engineering layers: proving you keep your promises, setting rules, deciding who governs, and reaching customers.",
    blocks=[
        ("p", "These four layers are made of promises, rules and people more than code. They decide whether large customers may use the product and whether the company stays in business. A system design site can describe them but cannot give a recipe. Public information only; no claim about how any company runs."),
        ("h", "Trust and compliance"),
        ("f", d_trust),
        ("p", "Customers ask where their data goes, who can see it and how long it is kept. Compliance means meeting a stated standard and having an outside party check it. The engineering side is access control, logging and deletion that actually works. The reliability page covers part of this. The hard part is that promises must hold even on a bad day."),
        ("h", "Policy and legal"),
        ("f", d_policy),
        ("p", "Usage rules say what customers may and may not do with the model. Contracts make those rules binding. Law adds more, and it differs by country and keeps changing, for example on data and on AI itself. Someone must also watch for misuse and act on it."),
        ("h", "Company and governance"),
        ("f", d_company),
        ("p", "A lab is pulled between shipping fast, testing longer and earning money. Governance is the written answer to who decides when they clash, and who may stop a release. Different companies choose different structures. The point for a builder is to decide this early, in writing, before the first hard case."),
        ("h", "Distribution"),
        ("f", d_distribution),
        ("p", "Customers reach a model in several ways: signing up directly, buying through a sales team, using a cloud provider's marketplace or using a partner's product. Each channel needs its own contracts and support, and the versions must stay in step. This layer is mostly relationships, and it comes after the product works."),
        ("h", "The layers side by side"),
        ("t", ["Layer", "Ask yourself", "Warning sign"], [
            ("Trust and compliance", "Can we prove each promise we made?", "A promise nobody can test"),
            ("Policy and legal", "What do we do when a customer breaks a rule?", "No named owner for misuse"),
            ("Company and governance", "Who can stop a release?", "The answer depends on the day"),
            ("Distribution", "Is every channel on the same version and rules?", "Customers get different answers by channel"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Pick one promise about data. How would you show a customer it holds?",
            "Who decides when safety and speed disagree in your team?",
            "What changes in your design when a customer demands deletion within a day?",
        ]),
    ],
)


# ------------------------------------------------------------------ page 6: small team

def d_ladder():
    b, a, t = kit.box, kit.arrow, kit.text
    steps = [("1 Serve model", "MyLLMServer"), ("2 API, console", "keys, limits, meter"), ("3 Chat app", "sessions, history"),
             ("4 Coding agent", "MyClaudeCode"), ("5 Evaluation", "tests, gates"), ("6 Training", "MyLLM")]
    kinds = ["bx", "bx", "bx", "bx", "bxs", "solid"]
    d = ""
    for i, (s, sub) in enumerate(steps):
        x = 10 + i * 165
        y = 230 - i * 38
        d += b(x, y, 145, 60, s, [sub], kinds[i])
    d += t(500, 330, "each step reuses the one below it; training comes last because it needs the most money and people", "sm", "middle")
    return figure(1000, 350, d, "A staircase of six steps rising from serving an open model to training your own model last.",
                  "The ladder, bottom left to top right.")


def d_reuse():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(380, 15, 240, 56, "Your evaluation platform", ["tests every step"], "bxs")
    for x, s in [(30, "Open model server"), (270, "API and console"), (510, "Chat app"), (750, "Coding agent")]:
        d += b(x, 130, 220, 56, s, [], "bx") + a(x + 110, 128, 500, 73)
    d += t(500, 225, "one evaluation platform watches all of them, so you learn when a change makes things worse", "sm", "middle")
    return figure(1000, 245, d, "An evaluation platform at the top connected to the open model server, API, chat app and coding agent.",
                  "Evaluation is built once and used by every step.")


SMALL = dict(
    slug="myanthropic-small-team", group="MyAnthropic", order=60,
    title="MyAnthropic: what a small team can do today, and in what order",
    summary="A build order for a small team: serve an open model, then the API, chat app, coding agent, evaluation, and only then training.",
    blocks=[
        ("p", "Earlier pages said that money, people and policy cannot be given a recipe. The middle of the stack can. A small team today can start from an open model, meaning one whose weights are published for anyone to run, and build up. The order matters, because each step reuses the one before it and costs more than it. This page uses public information and general engineering only."),
        ("h", "The ladder"),
        ("f", d_ladder),
        ("p", "Start at the bottom. Serving an open model teaches you what inference costs. The API and console turn that into something others can use. A chat app and a coding agent are products on top. An evaluation platform lets you change anything without fear. Training your own model comes last, and only if the earlier steps show you need it."),
        ("h", "Each step and what drives its cost"),
        ("t", ["Step", "What you build", "The cost driver"], [
            ("1 Serve an open model", "A server that runs a published model and answers requests (see MyLLMServer)", "Chip memory and how well requests are packed"),
            ("2 API and console", "Keys, limits, usage counts, a simple dashboard", "Engineering time, then support load"),
            ("3 Chat app", "Sessions, history, streaming answers", "Tokens per conversation, which grow as chats get long"),
            ("4 Coding agent", "A loop that reads files, calls tools and edits safely (see MyClaudeCode)", "Many model calls per task, and the cost of mistakes"),
            ("5 Evaluation platform", "Test sets, graders, release gates, a log of results", "Writing good tests, and the grading calls"),
            ("6 Training", "Fine-tune or train your own model (see MyLLM)", "Chips, data rights and expert people"),
        ]),
        ("h", "Why evaluation comes before training"),
        ("f", d_reuse),
        ("p", "You cannot tell whether training helped without tests you trust. And an evaluation platform pays off at every earlier step too, because it tells you when a new model, prompt or tool made things worse. See the testing pages for the general approach, and write the test cases as tables of inputs and expected results."),
        ("h", "What to expect"),
        ("l", [
            "You will not match an AI lab by following this ladder. You will build real products on someone else's model, and learn what the layers do.",
            "The first three steps are cheap enough to try in weeks. The last step is a different kind of project.",
            "Decide at each step what would make you stop. A step you cannot justify with a user is a step to skip.",
            "Use a published model's licence carefully. It says what you may do with it.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "What would you measure at step 1 so you can price step 2?",
            "What test would tell you your coding agent got worse after a change?",
            "What evidence would make you move from step 5 to step 6?",
        ]),
    ],
)

PAGES = [MAP, COMPUTE, SAFETY, SERVING, TRUST, SMALL]
