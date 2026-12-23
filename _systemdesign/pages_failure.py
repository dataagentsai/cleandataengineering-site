"""Group: Failure and operations. Four pages."""

b, a, t = kit.box, kit.arrow, kit.text


# ============================================================ page 1: blast radius and failure

def f_cells():
    d = t(250, 22, "one big pool", "tt", "middle") + t(750, 22, "cells", "tt", "middle")
    d += b(40, 40, 420, 100, "All users on one system", ["one bad release hits everyone"], "bxs")
    d += t(250, 165, "everyone is affected", "sm", "middle")
    for i, x in enumerate((530, 645, 760, 875)):
        d += b(x, 40, 100, 100, "Cell " + str(i + 1), ["25% of users"], "solid" if i == 2 else "bx")
    d += t(750, 165, "a failure in cell 3 hurts one quarter", "sm", "middle")
    d += t(500, 195, "split the system so one failure stays inside one small box", "sm", "middle")
    return figure(1000, 215, d, "Left: all users on one system. Right: users split into four cells, one of them failing.",
                  "Cells keep a failure small.")


def f_bulkhead():
    d = b(30, 40, 200, 70, "Slow report job", ["uses its own 10 workers"], "bxs")
    d += b(30, 140, 200, 70, "Checkout", ["uses its own 20 workers"], "bx")
    d += a(232, 75, 300, 75) + a(232, 175, 300, 175)
    d += b(302, 40, 200, 70, "Report pool", ["full and stuck"], "bxm")
    d += b(302, 140, 200, 70, "Checkout pool", ["still has room"], "solid")
    d += t(750, 80, "Separate pools, like the sealed", "sm", "middle") + t(750, 100, "compartments in a ship.", "sm", "middle")
    d += t(750, 150, "A leak in one compartment", "sm", "middle") + t(750, 170, "does not sink the ship.", "sm", "middle")
    return figure(1000, 235, d, "Two jobs with separate worker pools. The report pool is full but checkout still has room.",
                  "A bulkhead gives each job its own pool.")


def f_release():
    d = ""
    for i, (x, s, k) in enumerate(((20, "1% of users", "solid"), (260, "10% of users", "bx"), (500, "50% of users", "bx"), (740, "everyone", "bx"))):
        d += b(x, 50, 200, 60, s, ["watch the graphs"] if i < 3 else ["done"], k)
        if i < 3:
            d += a(x + 202, 80, x + 236, 80)
    d += b(20, 150, 440, 56, "Feature flag: switch the change off in seconds", [], "bxs")
    d += t(500, 240, "small steps and an off switch mean a mistake reaches few people and ends fast", "sm", "middle")
    return figure(1000, 260, d, "A release growing from one percent of users to everyone, with a feature flag that can switch it off.",
                  "Small releases and flags limit the damage of a bad change.")


def f_fail_fast():
    d = t(250, 22, "fail slow", "tt", "middle") + t(750, 22, "fail fast", "tt", "middle")
    d += b(30, 40, 130, 60, "Request", [], "bx") + a(162, 70, 212, 70)
    d += b(215, 40, 130, 60, "Waits 60 s", ["then fails"], "bxs") + a(347, 70, 397, 70)
    d += b(400, 40, 90, 60, "Broken", [], "bxm")
    d += t(250, 130, "threads pile up, everything slows", "sm", "middle")
    d += b(530, 40, 130, 60, "Request", [], "bx") + a(662, 70, 712, 70)
    d += b(715, 40, 130, 60, "Checks first", ["says no in 1 s"], "solid")
    d += t(750, 130, "the caller knows early and can choose", "sm", "middle")
    return figure(1000, 155, d, "Left: a request waits sixty seconds on a broken part. Right: a check says no within a second.",
                  "Failing early frees resources and lets the caller decide.")


def f_degrade():
    d = b(30, 40, 180, 70, "Product page", ["normal day"], "bx")
    d += b(230, 40, 150, 70, "Reviews", ["working"], "bx") + b(400, 40, 150, 70, "Recommends", ["working"], "bx") + b(570, 40, 150, 70, "Buy button", ["working"], "bx")
    d += b(30, 150, 180, 70, "Product page", ["bad day"], "bxs")
    d += b(230, 150, 150, 70, "Reviews", ["down: hidden"], "bxm") + b(400, 150, 150, 70, "Recommends", ["down: popular"], "bxm") + b(570, 150, 150, 70, "Buy button", ["working"], "solid")
    d += t(860, 90, "the core job survives", "sm", "middle") + t(860, 190, "extras fall away", "sm", "middle")
    return figure(1000, 245, d, "A product page on a normal day and on a bad day, where reviews and recommendations are hidden but the buy button works.",
                  "Graceful degradation drops the extras and keeps the core.")


def f_assume():
    d = b(400, 20, 200, 70, "Your service", ["the thing you build"], "solid")
    for x, s in ((40, "Database"), (240, "Other service"), (440, "Network"), (640, "Disk"), (840, "AI model API")):
        d += b(x, 150, 130, 56, s, ["will fail"], "bxm") + a(x + 65, 148, 500, 92)
    d += t(500, 245, "for each arrow, decide ahead of time: what do we do when this one breaks?", "sm", "middle")
    return figure(1000, 265, d, "A service in the middle with arrows to a database, another service, the network, a disk and an AI model API, each marked as will fail.",
                  "Every arrow gets a written answer for its failure.")


BLAST = dict(
    slug="blast-radius-and-failure",
    title="Blast radius and design for failure",
    summary="Parts will break. Good design keeps a break small, fast to notice, and survivable.",
    group="Failure and operations", order=10,
    blocks=[
        ("p", "Everything you depend on will fail at some point: disks, networks, other teams' services, and now hosted AI models. You cannot prevent all of it. What you can choose is how much a failure hurts. These ideas are about making failures small and survivable. AI-written code is usually written for the happy path, so these questions need to come from you."),
        ("p", "The Reliability page already covers the tools that handle a single call: retries, timeouts, idempotency and circuit breakers. This page is about the bigger shape: how far a failure can spread, and what the product does while something is broken."),
        ("h", "1. Limit the blast radius"),
        ("f", f_cells),
        ("p", "The blast radius is how much is damaged when something goes wrong. A cell is a full copy of the system that serves only a slice of users, so a failure stays in one cell. The same thinking applies to regions (a whole data centre area), and to loosely coupled parts that do not need each other to run."),
        ("p", "Break it and you get the classic outage: one bad change or one noisy customer takes down everyone. A tiny example: a system with four cells, where a bad release reaches one cell first, loses about a quarter of traffic at worst, and is stopped before the rest."),
        ("h", "2. Bulkheads: separate pools for separate jobs"),
        ("f", f_bulkhead),
        ("p", "A bulkhead is a wall inside a ship that stops water from filling every compartment. In software it means giving each job its own limited pool of workers, connections or memory. Without it, a slow report job can use every worker and checkout stops, even though checkout itself is fine."),
        ("h", "3. Small releases and feature flags"),
        ("f", f_release),
        ("p", "A feature flag is a switch in configuration that turns a feature on or off without a new release. Roll a change out to a small share of users, watch, then widen. If it goes wrong, flip the switch. The cost is extra code paths to keep tidy, so remove flags once a feature is settled."),
        ("h", "4. Fail fast"),
        ("f", f_fail_fast),
        ("p", "Failing fast means noticing a problem early and saying so at once, instead of waiting and hoping. Check inputs and dependencies at the start, and return a clear error. Break it and slow failures hold threads and connections, so one broken part makes the whole system feel slow."),
        ("h", "5. Graceful degradation"),
        ("f", f_degrade),
        ("p", "Graceful degradation means that when a part is down, the product does less, not nothing. Decide which features are core and which are extras. If the recommendation service is down, show popular items. If the AI summary fails, show the plain text. The user still gets the main job done."),
        ("h", "6. Design for failure"),
        ("f", f_assume),
        ("p", "Design for failure means you start by assuming every dependency will break, and write down what happens each time. Do this for each arrow in your design drawing. If the honest answer is that nobody knows, that arrow is a risk."),
        ("h", "Summary"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Limit blast radius", "If this fails, who is hurt?", "One change or one customer can affect everyone"),
            ("Bulkheads", "Does each job have its own pool?", "A slow background job stalls the main path"),
            ("Small releases and flags", "Can we stop this in seconds?", "Big releases and rollbacks that take hours"),
            ("Fail fast", "Do we notice early and say so?", "Long waits before an error appears"),
            ("Graceful degradation", "What still works when this part is down?", "A missing extra breaks the whole page"),
            ("Design for failure", "What do we do when each dependency breaks?", "The answer is that it should not happen"),
        ]),
        ("h", "Where these pull against each other"),
        ("p", "Isolation costs money. Four cells mean four copies of the system, often with lower use of each, and more to operate. Fallback paths are extra code that is rarely run, so they can rot unnoticed. Decide how much isolation the cost of an outage justifies, and test the fallback paths on purpose."),
        ("h", "Check yourself"),
        ("l", [
            "Pick one failure in your system. Name every user it would reach. Can you make that number smaller?",
            "Which feature on your main page is an extra? What does the page show if it is down?",
            "Which dependency has no written answer for what happens when it breaks?",
        ]),
    ],
)


# ============================================================ page 2: observability and automation

def o_questions():
    d = b(20, 40, 290, 90, "Logs", ["what happened, in detail", "one event at a time"], "bx")
    d += b(355, 40, 290, 90, "Metrics", ["how much, how often", "numbers over time"], "bx")
    d += b(690, 40, 290, 90, "Traces", ["where did this request go", "and where was it slow"], "bx")
    d += t(165, 160, "Why did this one fail?", "sm", "middle") + t(500, 160, "Is it getting worse?", "sm", "middle") + t(835, 160, "Which part is slow?", "sm", "middle")
    d += t(500, 200, "observability means you can ask new questions of a running system without changing it", "sm", "middle")
    return figure(1000, 220, d, "Three boxes: logs, metrics and traces, each with the question it answers.",
                  "Logs, metrics and traces answer different questions.")


def o_loop():
    d = b(20, 50, 160, 60, "Change", ["release"], "bx") + a(182, 80, 232, 80)
    d += b(235, 50, 160, 60, "Watch", ["metrics, alerts"], "solid") + a(397, 80, 447, 80)
    d += b(450, 50, 160, 60, "Notice", ["before users"], "bx") + a(612, 80, 662, 80)
    d += b(665, 50, 160, 60, "Find cause", ["logs, traces"], "bx") + a(827, 80, 877, 80)
    d += b(880, 50, 100, 60, "Fix", [], "bx")
    d += t(500, 150, "without these signals you hear about problems from your customers", "sm", "middle")
    return figure(1000, 170, d, "A loop from change to watch, notice, find the cause and fix.",
                  "Observability closes the loop between a change and its effect.")


def o_code():
    d = b(20, 40, 130, 70, "Policy", ["rules as files"], "bx") + b(165, 40, 130, 70, "Infra", ["servers as files"], "bx")
    d += b(310, 40, 130, 70, "Config", ["settings as files"], "bx") + b(455, 40, 130, 70, "Tests", ["checks as files"], "bx")
    for x in (85, 230, 375, 520):
        d += a(x, 112, 700, 160)
    d += b(600, 162, 380, 70, "Version control and CI", ["review, history, automatic checks"], "solid")
    d += t(250, 200, "same review and history", "sm", "middle") + t(250, 220, "as the application code", "sm", "middle")
    return figure(1000, 250, d, "Policy, infrastructure, configuration and tests all stored as files that feed into version control and automatic checks.",
                  "Everything as code means everything is reviewed and repeatable.")


def o_pipeline():
    d = ""
    for x, s, sub in ((20, "Commit", ["small change"]), (205, "Check", ["tests, lint, policy"]), (390, "Build", ["same way each time"]),
                      (575, "Deploy", ["few users first"]), (760, "Watch", ["roll back if bad"])):
        d += b(x, 50, 170, 70, s, sub, "solid" if s == "Check" else "bx")
    for x in (192, 377, 562, 747):
        d += a(x, 85, x + 12, 85)
    d += t(500, 165, "boring steps done by a machine are done the same way every time", "sm", "middle")
    return figure(1000, 185, d, "A pipeline from commit to check, build, deploy to few users, and watch.",
                  "Automate the steps that are boring or risky.")


OBS = dict(
    slug="observability-and-automation",
    title="Observability, everything as code, and automation",
    summary="You cannot fix what you cannot see, and you cannot repeat what lives only in someone's head.",
    group="Failure and operations", order=20,
    blocks=[
        ("p", "A system you cannot see inside, and cannot rebuild from files, is a system that only its builder understands. These three ideas turn running a system from a craft into a routine. They matter more with AI: code arrives faster, so you need faster ways to see what it does and safer ways to ship it."),
        ("h", "1. Observability"),
        ("f", o_questions),
        ("p", "Observability is how well you can tell what a running system is doing from the outside. Logs are written records of events. Metrics are numbers counted over time, such as requests per second. Traces follow one request through every service it touched, with the time spent in each."),
        ("f", o_loop),
        ("p", "Break it and you learn about outages from users. A tiny example: if checkout slows down, a metric shows it started at 14:05, a trace shows the payment call is slow, and a log shows the error message from that call. Write logs that include a request identifier so you can join the three."),
        ("h", "2. Everything as code, including best practices"),
        ("f", o_code),
        ("p", "Everything as code means the system is described in files that live in version control: infrastructure, configuration, policies, and tests. A best practice that exists only as a wiki page gets forgotten. The same rule written as a check in the pipeline is applied every time."),
        ("p", "Examples of best practices as code: a check that fails the build if a storage bucket is public, a rule that every service must have an owner label, a test that every new endpoint requires a login. Break it and two environments quietly drift apart, and nobody can say why production behaves differently."),
        ("h", "3. Automate the boring and risky steps"),
        ("f", o_pipeline),
        ("p", "Do by machine anything that is repeated often or easy to get wrong by hand. Continuous integration (CI) runs checks on every change. Continuous delivery (CD) ships changes in small, frequent steps. Small releases are easier to review and to undo, and feature flags let you separate shipping code from turning it on. See the blast radius page for how this limits damage."),
        ("p", "Break it and releases become rare, large and frightening, which makes them riskier still. Do not automate a step you do not yet understand, since you will only repeat the mistake faster."),
        ("h", "Summary"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Observability", "Can I tell what is wrong without guessing?", "Users report problems before we notice"),
            ("Everything as code", "Could I rebuild this from files alone?", "Settings changed by hand in a console"),
            ("Best practices as code", "Is each rule checked automatically?", "Rules live in a document nobody reads"),
            ("Automate boring and risky steps", "Is any release step done by hand?", "Releases are rare and need a hero"),
        ]),
        ("h", "Where these pull against each other"),
        ("p", "Collecting every log and trace is costly, so record what answers real questions and sample the rest. Pipelines and checks take time to build and can slow people down if they are too strict. Start with the few checks that prevent your worst past mistakes."),
        ("p", "A tiny example of a check written as a table of cases, which suits table-driven tests: a bucket named for logs and set private passes, a bucket set public fails, a bucket with no owner label fails. One table, one loop, and each new rule adds one row."),
        ("h", "Check yourself"),
        ("l", [
            "If the site were slow right now, which three things would you look at first, and where would you find them?",
            "Which setting in your system was changed by hand and exists nowhere in a file?",
            "Which step in your release is done by a person and could be done by a machine?",
        ]),
    ],
)


# ============================================================ page 3: security

def s_least():
    d = t(250, 22, "broad access", "tt", "middle") + t(750, 22, "least privilege", "tt", "middle")
    d += b(30, 40, 150, 60, "Report job", [], "bx") + a(182, 70, 232, 70) + b(235, 40, 220, 60, "Whole database", ["read, write, delete"], "bxs")
    d += t(250, 130, "one bug or one leaked key can do anything", "sm", "middle")
    d += b(530, 40, 150, 60, "Report job", [], "bx") + a(682, 70, 732, 70) + b(735, 40, 220, 60, "Two tables", ["read only"], "solid")
    d += t(750, 130, "the same bug can do very little", "sm", "middle")
    return figure(1000, 155, d, "Left: a report job with full database access. Right: the same job with read only access to two tables.",
                  "Give each part only the access its job needs.")


def s_default():
    d = t(250, 22, "open by default", "tt", "middle") + t(750, 22, "secure by default", "tt", "middle")
    d += b(30, 40, 200, 60, "New service", ["public, no login"], "bxs") + b(260, 40, 200, 60, "Owner must lock it", ["easy to forget"], "bxm")
    d += b(530, 40, 200, 60, "New service", ["private, login needed"], "solid") + b(760, 40, 210, 60, "Owner opens a door", ["on purpose, reviewed"], "bx")
    d += t(500, 140, "the safe path should be the easy path, and the risky path should take a decision", "sm", "middle")
    return figure(1000, 160, d, "Left: a new service starts public and must be locked. Right: it starts private and must be opened on purpose.",
                  "Defaults decide what happens when nobody thinks about it.")


def s_layers():
    d = ""
    for i, (s, sub) in enumerate((("Network", "who can reach it"), ("Login", "who are you"), ("Permissions", "what may you do"), ("Data", "encrypted, backed up"))):
        d += b(30 + i * 60, 10 + i * 30, 940 - i * 120, 230 - i * 60, "", [], "bx" if i % 2 == 0 else "bxs")
        d += t(52 + i * 60, 32 + i * 30, s + ": " + sub, "sm", "start")
    d += t(500, 268, "if one layer fails or is misconfigured, the next one still holds", "sm", "middle")
    return figure(1000, 285, d, "Nested boxes: network, login, permissions and data, each inside the one before.",
                  "Defence in depth: several layers, not one wall.")


def s_threat():
    d = ""
    for x, s, sub in ((20, "1. Draw", ["the parts, the data,", "where it crosses a line"]), (205, "2. Ask", ["what can go wrong", "at each arrow"]),
                      (390, "3. Rank", ["how likely, how bad"]), (575, "4. Decide", ["fix, reduce,", "or accept"]), (760, "5. Write down", ["and check later"])):
        d += b(x, 40, 175, 80, s, sub, "solid" if s.startswith("2") else "bx")
    for x in (197, 382, 567, 752):
        d += a(x, 80, x + 6, 80)
    d += t(500, 160, "one page, thirty minutes, done at design time when changes are cheap", "sm", "middle")
    return figure(1000, 180, d, "Five steps of threat modelling: draw, ask, rank, decide, write down.",
                  "A simple threat modelling routine.")


def s_ai():
    d = b(20, 40, 170, 70, "AI writes code", ["fast, fluent"], "bx") + a(192, 75, 242, 75)
    d += b(245, 40, 170, 70, "Same review", ["as any new hire"], "solid") + a(417, 75, 467, 75)
    d += b(470, 40, 170, 70, "Checks in CI", ["scan, test, policy"], "bx") + a(642, 75, 692, 75)
    d += b(695, 40, 285, 70, "Ships", ["only when it passes"], "bx")
    d += t(500, 150, "readable and confident is not the same as safe", "sm", "middle")
    return figure(1000, 170, d, "AI written code passes through human review and automatic checks before it ships.",
                  "AI-written code gets the same gate as any other code.")


SEC = dict(
    slug="security-least-privilege",
    title="Security: least privilege, secure by default, defence in depth",
    summary="Assume something will go wrong or be stolen, and make sure it cannot do much.",
    group="Failure and operations", order=30,
    blocks=[
        ("p", "Security is a design property, not a feature added at the end. Mistakes and attacks are certain over time, so the question is how much damage one of them can do. This matters more in the AI era: AI tools also write code, call tools and hold keys, and every one of those is a new place where access can be too wide."),
        ("h", "1. Least privilege"),
        ("f", s_least),
        ("p", "Least privilege means every person, service and AI agent gets only the access its job needs, and no more. Break it and one leaked key or one bug in a small part reaches everything. A tiny example: a job that builds a daily report needs to read two tables. It does not need to delete data."),
        ("h", "2. Secure by default"),
        ("f", s_default),
        ("p", "Secure by default means the safe setting is what you get if you do nothing. People are busy and forget. If a new storage area starts public, some will stay public by accident. Make the safe path the easy path, and make the risky path need a clear decision."),
        ("h", "3. Defence in depth"),
        ("f", s_layers),
        ("p", "Defence in depth means several layers of protection, so that no single mistake is enough. A firewall is not a reason to skip a login. A login is not a reason to skip checking permissions. Break it and one misconfigured setting becomes a breach."),
        ("h", "4. Threat modelling in one simple routine"),
        ("f", s_threat),
        ("p", "Threat modelling is thinking, before you build, about what could go wrong and who might cause it. Draw the parts and where data crosses from one trust level to another. At each crossing ask three things: who could pretend to be someone else, who could change the data, and what could leak. Rank, decide, and write it down. Do it again when the design changes."),
        ("h", "5. AI-written code needs the same review"),
        ("f", s_ai),
        ("p", "AI-written code can look clean and still contain a hard-coded key, a missing permission check, or a package that does not exist. It also does not know your rules unless the rules are checked by tools. Review it the way you review a new colleague's work, and let automatic checks catch the repeatable problems. An AI agent that can run tools is given the same least privilege as any service."),
        ("h", "Summary"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Least privilege", "Does it need every right it has?", "Shared admin keys, wildcard permissions"),
            ("Secure by default", "What happens if nobody configures it?", "New things start open"),
            ("Defence in depth", "If this layer fails, what stops it?", "One firewall is the whole plan"),
            ("Threat modelling", "What could go wrong at each arrow?", "Security first looked at before launch"),
            ("Review AI code", "Who checked this, and with what?", "Merged because it ran"),
        ]),
        ("h", "Where these pull against each other"),
        ("p", "More security means more friction: more approvals, more setup, and slower work, and people will route around rules that get in the way. Tight permissions also cause more denied requests, which can look like outages. Balance the control against what you are protecting, and make the safe path convenient."),
        ("h", "Check yourself"),
        ("l", [
            "Pick one service. List every right it has, then cross out the ones it never uses.",
            "If a developer's laptop key leaked today, what is the worst thing it could do?",
            "Which AI-written change in your project was merged without anyone reading it closely?",
        ]),
    ],
)


# ============================================================ page 4: performance and cost

def p_latency():
    d = t(250, 22, "latency", "tt", "middle") + t(750, 22, "throughput", "tt", "middle")
    d += b(30, 40, 90, 50, "Request", [], "bx") + a(122, 65, 262, 65) + b(265, 40, 90, 50, "Answer", [], "bx")
    d += t(250, 115, "how long one request takes", "sm", "middle") + t(250, 135, "about 100 ms", "sm", "middle")
    for i in range(4):
        d += a(540, 45 + i * 20, 700, 45 + i * 20)
    d += b(705, 40, 130, 90, "System", [], "bx") + t(900, 80, "1000 requests", "sm", "middle") + t(900, 100, "each second", "sm", "middle")
    d += t(750, 160, "how many requests finish per second", "sm", "middle")
    return figure(1000, 185, d, "Latency is the time for one request. Throughput is how many requests finish each second.",
                  "Speed of one versus volume of many.")


def p_cheapest():
    d = ""
    for i, (s, sub) in enumerate((("Measure", ["find the slow part"]), ("Fix the query", ["add an index"]), ("Cache", ["avoid the work"]),
                                  ("Add machines", ["more of the same"]), ("Redesign", ["last resort"]))):
        d += b(20 + i * 195, 130 - i * 22, 180, 60, s, sub, "solid" if i == 0 else "bx")
    d += t(500, 30, "cheapest and least risky first", "sm", "middle") + t(500, 250, "each step to the right costs more time, money and risk", "sm", "middle")
    return figure(1000, 270, d, "A staircase from measure, to fix the query, to cache, to add machines, to redesign, rising in cost.",
                  "Try the cheapest fix first.")


def p_slo():
    d = b(20, 40, 280, 90, "SLI", ["the thing you measure", "share of requests under 300 ms"], "bx") + a(302, 85, 352, 85)
    d += b(355, 40, 280, 90, "SLO", ["the target you promise", "99% over 30 days"], "solid") + a(637, 85, 687, 85)
    d += b(690, 40, 290, 90, "Error budget", ["the 1% you may miss", "spend it on releases"], "bxs")
    d += t(500, 165, "budget left means ship faster; budget gone means fix reliability first", "sm", "middle")
    return figure(1000, 185, d, "A measurement called SLI, a target called SLO, and the allowed misses called the error budget.",
                  "SLI, SLO and error budget in one line.")


def p_cost():
    d = b(30, 40, 200, 70, "Monthly bill", ["about 3,000 dollars"], "bx") + t(265, 80, "divided by", "sm", "middle")
    d += b(300, 40, 200, 70, "Requests", ["about 30 million"], "bx") + t(535, 80, "equals", "sm", "middle")
    d += b(570, 40, 260, 70, "Cost per request", ["about 0.01 cents"], "solid")
    d += t(500, 150, "a single number you can watch, compare, and tie to what a customer pays", "sm", "middle")
    d += t(500, 172, "example numbers only; use your own", "sm", "middle")
    return figure(1000, 195, d, "A monthly bill divided by requests gives the cost per request.",
                  "Cost per request makes spending comparable.")


def p_four():
    d = b(400, 20, 200, 60, "Performance", ["fast"], "bx") + b(400, 270, 200, 60, "Cost", ["cheap"], "bxs")
    d += b(40, 145, 200, 60, "Reliability", ["stays up"], "bx") + b(760, 145, 200, 60, "Security", ["locked down"], "bx")
    d += a(500, 82, 500, 268) + a(242, 175, 758, 175)
    d += b(430, 150, 140, 50, "Your design", [], "solid")
    d += t(300, 60, "Extra copies: more reliable,", "sm", "middle") + t(300, 80, "but higher cost", "sm", "middle")
    d += t(700, 60, "Encrypt everything: safer,", "sm", "middle") + t(700, 80, "but slower", "sm", "middle")
    d += t(300, 300, "Cache more: faster and cheaper,", "sm", "middle") + t(300, 320, "but stale data", "sm", "middle")
    d += t(700, 300, "Tight access: safer,", "sm", "middle") + t(700, 320, "but more work for people", "sm", "middle")
    return figure(1000, 350, d, "Performance, cost, reliability and security at the four points, with your design in the middle pulled in each direction.",
                  "Pushing toward one corner pulls away from another.")


PERF = dict(
    slug="performance-and-cost",
    title="Performance and cost are design trade-offs",
    summary="Fast, cheap, reliable and secure pull against each other. Good design chooses on purpose, with numbers.",
    group="Failure and operations", order=40,
    blocks=[
        ("p", "Performance and cost are not extras you tune at the end. They are consequences of design choices, and the choices trade against each other. AI makes this sharper: a model call can be slow and expensive per request, and generated code can be wasteful without anyone noticing, so you need numbers rather than feelings."),
        ("p", "A reminder from the build-order idea of making it work, then right, then fast: do not tune early, but do know which numbers matter before you choose a design."),
        ("h", "1. Latency and throughput"),
        ("f", p_latency),
        ("p", "Latency is how long one request takes. Throughput is how many requests the system finishes in a given time. They are different goals. Batching many items together raises throughput but makes each one wait, so latency gets worse. Decide which one the users feel. A checkout page needs low latency. A nightly report needs high throughput."),
        ("h", "2. Measure before tuning"),
        ("p", "Guessing where the time goes is wrong more often than not. Measure first: time each step of a request, and find the slowest part. Fixing a step that is only a tenth of the time can at best save a tenth. Break this rule and you spend a week speeding up something nobody waits for."),
        ("h", "3. The cheapest fix first"),
        ("f", p_cheapest),
        ("p", "Once you know the slow part, try the cheap fixes before the big ones. A missing database index or one repeated query is often the whole problem. Caching comes next (see the caching page), then more machines (see the scalability page), and a redesign last. Each step costs more and is harder to undo."),
        ("h", "4. SLIs, SLOs and error budgets in plain words"),
        ("f", p_slo),
        ("p", "A service level indicator (SLI) is a number you measure, such as the share of requests answered in under 300 milliseconds. A service level objective (SLO) is the target for that number, such as 99 percent over 30 days. The error budget is the part you are allowed to miss, here 1 percent. If budget is left, ship changes. If it is spent, put reliability first. This turns a vague argument about being fast enough into a shared number."),
        ("p", "Chasing 100 percent is a trap. Each extra nine costs far more than the last, and users often cannot tell the difference."),
        ("h", "5. Cost per request"),
        ("f", p_cost),
        ("p", "Total spend is hard to reason about. Cost per request, or per user, or per document processed, is easy to compare over time and against what you charge. For AI features it is especially useful, since cost grows with every call. If cost per request rises faster than income per request, the design needs to change before growth makes it worse."),
        ("h", "6. Four forces that pull against each other"),
        ("f", p_four),
        ("p", "Performance, cost, reliability and security cannot all be maximised. Extra copies help reliability and add cost. Encryption and checks help security and add latency. Caches help speed and cost, and risk stale answers. There is no best answer, only a choice that fits your requirements. Write down which one you are putting first and what you gave up. See the estimation page to get the numbers, and the reliability page and the security page for the other corners."),
        ("h", "Summary"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Latency versus throughput", "Does the user wait, or does the volume matter?", "Tuning the wrong one"),
            ("Measure before tuning", "Where does the time go, by number?", "Optimising on a hunch"),
            ("Cheapest fix first", "Have we tried the index and the cache?", "Big rebuild for a small problem"),
            ("SLO and error budget", "What number counts as good enough?", "Arguing about fast enough with no number"),
            ("Cost per request", "What does one unit of work cost?", "A bill that grows faster than use"),
            ("Four-way trade-off", "What are we giving up, and why?", "Claiming to have all four"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "What is the slowest step in your most important request, and how do you know?",
            "What is your SLO for that request, and how much budget is left this month?",
            "If traffic doubled tomorrow, would cost per request go up or down, and which of the four corners would you give up first?",
        ]),
    ],
)

PAGES = [BLAST, OBS, SEC, PERF]
