"""Testing and Data design pages. Loaded by build.py; kit, figure, E are injected."""


# ---------------------------------------------------------------- testing thinking drawings

def d_pyramid():
    b, t = kit.box, kit.text
    d = b(380, 20, 240, 60, "Few end-to-end", ["slow, whole system"], "bxs")
    d += b(280, 100, 440, 60, "Some integration tests", ["parts talking to each other"], "bx")
    d += b(160, 180, 680, 60, "Many unit tests", ["one function, fast, thousands per minute"], "solid")
    d += t(500, 270, "wide base is cheap and quick; narrow top is slow and costly, so keep it small", "sm", "middle")
    return figure(1000, 290, d, "A pyramid of three layers: many unit tests at the bottom, some integration tests in the middle, few end-to-end tests at the top.",
                  "The test pyramid: more tests where they are cheap.")


def d_testable():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "hard to test", "tt", "middle") + t(750, 22, "easy to test", "tt", "middle")
    d += b(60, 45, 150, 60, "Order code", ["builds its own"], "bxs") + a(212, 75, 262, 75)
    d += b(265, 45, 150, 60, "Real payment", ["charges real cards"], "bxs")
    d += b(560, 45, 140, 60, "Order code", ["is handed one"], "solid") + a(702, 60, 752, 45) + a(702, 90, 752, 105)
    d += b(755, 25, 200, 40, "Real payment", [], "bx") + b(755, 90, 200, 40, "Fake payment (test)", [], "bxm")
    d += t(500, 165, "if the code receives its dependencies, a test can hand it a fake one", "sm", "middle")
    return figure(1000, 185, d, "Left: order code creates a real payment service itself. Right: order code is handed either a real or a fake payment service.",
                  "Design for testability: pass dependencies in.")


def d_failure_tests():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 50, 150, 60, "Your service", ["under test"], "solid")
    d += a(182, 80, 262, 80) + b(265, 50, 160, 60, "Dependency", ["database, API"], "bx")
    d += b(500, 20, 220, 44, "Slow: wait 30 seconds", [], "bxs") + b(500, 76, 220, 44, "Down: refuse calls", [], "bxs")
    d += b(500, 132, 220, 44, "Wrong: send bad data", [], "bxs")
    d += a(498, 98, 427, 82) + b(760, 50, 220, 60, "Did we cope?", ["retry, fallback, error"], "bxm") + a(722, 98, 758, 85)
    d += t(500, 210, "break the dependency on purpose in a test, and watch what your code does", "sm", "middle")
    return figure(1000, 230, d, "A service calling a dependency. Test faults are injected into the dependency: slow, down, wrong data. The question is whether the service copes.",
                  "Fault injection: cause the failure, then check the reaction.")


def d_contract():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 200, 70, "Consumer", ["expects field price"], "bx") + b(770, 40, 200, 70, "Provider", ["sends field price"], "bx")
    d += b(360, 40, 280, 70, "The contract", ["agreed shape of messages"], "solid")
    d += a(232, 75, 358, 75) + a(768, 75, 642, 75)
    d += t(130, 140, "tested alone against the contract", "sm", "middle") + t(870, 140, "tested alone against the contract", "sm", "middle")
    d += t(500, 175, "each side checks the contract on its own, with no shared test environment", "sm", "middle")
    return figure(1000, 195, d, "A consumer and a provider on either side of a contract box. Each is tested against the contract separately.",
                  "Contract tests: both sides test against one agreed shape.")


def d_evals():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "fixed assertion", "tt", "middle") + t(760, 22, "eval", "tt", "middle")
    d += b(30, 45, 130, 56, "Input", ["same each time"], "bx") + a(162, 73, 192, 73)
    d += b(195, 45, 130, 56, "Output", ["must equal X"], "bxs") + a(327, 73, 357, 73)
    d += b(360, 45, 120, 56, "Pass/fail", [], "bx")
    d += b(530, 45, 130, 56, "Many inputs", ["a test set"], "bx") + a(662, 73, 692, 73)
    d += b(695, 45, 130, 56, "Scored", ["rubric, checks"], "solid") + a(827, 73, 857, 73)
    d += b(860, 45, 120, 56, "Pass rate", ["track it"], "bx")
    d += t(500, 140, "AI answers vary in wording; so score many cases against a rubric and watch the rate", "sm", "middle")
    return figure(1000, 160, d, "Left: a single input compared to one exact expected output. Right: many inputs scored by rubric into a pass rate.",
                  "Evals replace exact matching with scored sets.")


# ---------------------------------------------------------------- regression and A/B drawings

def d_bug_to_row():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 40, 150, 60, "Bug found", ["in production"], "bxs") + a(172, 70, 202, 70)
    d += b(205, 40, 150, 60, "Add a row", ["that fails today"], "bx") + a(357, 70, 387, 70)
    d += b(390, 40, 150, 60, "Fix the code", ["row now passes"], "bx") + a(542, 70, 572, 70)
    d += b(575, 40, 190, 60, "Row stays forever", ["runs on every change"], "solid") + a(767, 70, 797, 70)
    d += b(800, 40, 180, 60, "Bug cannot", ["return unseen"], "bxm")
    d += t(500, 140, "each bug fixed makes the suite a little stronger", "sm", "middle")
    return figure(1000, 160, d, "A bug becomes a failing test row, then a fix, then a permanent row that runs on every change.",
                  "A bug turns into a permanent test row.")


def d_golden():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 170, 60, "Golden file", ["saved good output"], "solid")
    d += b(30, 130, 170, 60, "New output", ["from today's code"], "bx")
    d += a(202, 70, 332, 100) + a(202, 160, 332, 130)
    d += b(335, 85, 150, 60, "Compare", ["line by line"], "bxs")
    d += a(487, 115, 547, 70) + a(487, 115, 547, 160)
    d += b(550, 40, 200, 60, "Same: pass", [], "bx") + b(550, 130, 200, 60, "Differs: review", ["bug, or intended?"], "bxm")
    d += t(870, 70, "if intended,", "sm", "middle") + t(870, 90, "save as new golden", "sm", "middle")
    return figure(1000, 215, d, "A saved golden output and the new output are compared. If equal the test passes. If different, a person decides whether it is a bug or an intended change.",
                  "Snapshot or golden tests: compare to a saved good answer.")


def d_ab():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 75, 150, 60, "All users", ["same time"], "bx")
    d += a(182, 95, 272, 55) + a(182, 115, 272, 155)
    d += b(275, 25, 200, 60, "Group A: 50%", ["current version"], "bxs") + b(275, 125, 200, 60, "Group B: 50%", ["new version"], "solid")
    d += a(477, 55, 567, 95) + a(477, 155, 567, 115)
    d += b(570, 75, 180, 60, "One metric", ["picked in advance"], "bx") + a(752, 105, 802, 105)
    d += b(805, 75, 175, 60, "Decide", ["after enough users"], "bxm")
    d += t(500, 215, "run both at once so time of day and season hit both groups the same way", "sm", "middle")
    return figure(1000, 235, d, "All users are split at random into group A with the current version and group B with the new version. One metric chosen in advance decides the outcome after enough users.",
                  "An A/B test: split, measure one metric, then decide.")


def d_guardrail():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 200, 60, "Main metric", ["sign-ups go up 4%"], "bx")
    d += b(30, 120, 200, 60, "Guardrail", ["page speed, errors, cost"], "bxs")
    d += a(232, 70, 322, 100) + a(232, 150, 322, 120)
    d += b(325, 80, 200, 60, "Ship only if", ["main up, guardrails ok"], "solid") + a(527, 110, 587, 110)
    d += b(590, 25, 390, 56, "Feature flag: switch off in seconds", [], "bxm")
    d += b(590, 95, 390, 56, "Ramp: 1%, then 10%, then 50%", [], "bxm")
    d += t(500, 215, "a win on one number can hide damage somewhere else; watch that something", "sm", "middle")
    return figure(1000, 235, d, "A main metric and guardrail metrics feed a ship decision. Feature flags allow instant switch-off and a gradual ramp.",
                  "Guardrails and flags make an experiment safe.")


# ---------------------------------------------------------------- data design drawings

def d_domain():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 30, 270, 56, "Orders team", [], "bx") + b(365, 30, 270, 56, "Billing team", [], "bx") + b(700, 30, 270, 56, "Shipping team", [], "bx")
    d += b(30, 110, 270, 56, "Orders data", ["they own it, they fix it"], "solid") + b(365, 110, 270, 56, "Billing data", ["they own it, they fix it"], "solid")
    d += b(700, 110, 270, 56, "Shipping data", ["they own it, they fix it"], "solid")
    d += a(165, 88, 165, 108) + a(500, 88, 500, 108) + a(835, 88, 835, 108)
    d += t(500, 200, "the people who know the data best are the ones who look after it", "sm", "middle")
    return figure(1000, 220, d, "Three teams, each owning and looking after its own data.",
                  "Idea 1: domain ownership.")


def d_product():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 30, 200, 130, "Data product", ["name, owner", "documented", "quality checked", "clear support"], "solid")
    d += a(232, 95, 332, 60) + a(232, 95, 332, 125)
    d += b(335, 35, 200, 50, "Analyst", [], "bx") + b(335, 100, 200, 50, "Another team", [], "bx")
    d += b(620, 40, 360, 110, "Like a shop item", ["has a label and a fixed shape", "customers find it themselves", "the owner answers when it breaks"], "bxs")
    return figure(1000, 180, d, "A data product with an owner, documentation, quality checks and support, used by an analyst and another team.",
                  "Data as a product: owner, label, quality, support.")


def d_platform():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 20, 940, 56, "Shared self-serve platform: storage, pipelines, catalog, access, monitoring", [], "solid")
    for x, s in ((30, "Orders"), (270, "Billing"), (510, "Shipping"), (750, "Marketing")):
        d += b(x, 120, 220, 50, s + " team", [], "bx") + a(x + 110, 118, x + 110, 78)
    d += t(500, 205, "one team builds the tools once; every domain team uses them without waiting in a queue", "sm", "middle")
    return figure(1000, 225, d, "Four domain teams each using one shared self-serve platform.",
                  "Idea 3: a self-serve platform.")


def d_governance():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(300, 20, 400, 56, "Few shared rules, set together", ["naming, privacy, quality bar"], "solid")
    for x, s in ((30, "Orders"), (270, "Billing"), (510, "Shipping"), (750, "Marketing")):
        d += b(x, 120, 220, 50, s + " follows them", [], "bx") + a(500, 78, x + 110, 118)
    d += t(500, 205, "rules are agreed by the teams and checked by tools, not enforced by one gatekeeper", "sm", "middle")
    return figure(1000, 225, d, "A small set of shared rules agreed by all, followed by four domain teams.",
                  "Idea 4: federated governance.")


def d_central_fed():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "centralized", "tt", "middle") + t(750, 22, "federated", "tt", "middle")
    d += b(160, 45, 180, 56, "One data team", ["owns everything"], "bxs")
    for x, s in ((20, "Orders"), (180, "Billing"), (340, "Shipping")):
        d += b(x, 150, 140, 44, s, [], "bx") + a(250, 103, x + 70, 148)
    d += t(250, 225, "simple and consistent, but a queue forms", "sm", "middle")
    d += b(520, 45, 130, 44, "Orders", ["owns its data"], "solid") + b(670, 45, 130, 44, "Billing", ["owns its data"], "solid") + b(820, 45, 130, 44, "Shipping", ["owns its data"], "solid")
    d += b(600, 150, 280, 44, "Shared rules and tools", [], "bxm")
    d += a(585, 91, 640, 148) + a(735, 91, 735, 148) + a(885, 91, 830, 148)
    d += t(750, 225, "fast and close to the work, but needs discipline", "sm", "middle")
    return figure(1000, 245, d, "Left: one data team in the middle serving three domains. Right: three domains each owning their data, joined by shared rules and tools.",
                  "The real question: who owns the data.")


def d_source_truth():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "many copies", "tt", "middle") + t(750, 22, "one source of truth", "tt", "middle")
    for i, (x, y) in enumerate(((60, 45), (200, 45), (130, 120))):
        d += b(x, y, 120, 50, "Customer", ["address v" + str(i + 1)], "bxs")
    d += t(250, 200, "three addresses; which is right?", "sm", "middle")
    d += b(640, 45, 220, 56, "Customer store", ["the one owner"], "solid")
    for x, s in ((540, "Billing"), (680, "Shipping"), (820, "Support")):
        d += b(x, 150, 130, 44, s, ["reads it"], "bx") + a(750, 103, x + 65, 148)
    d += t(750, 225, "others read it or hold a labelled copy", "sm", "middle")
    return figure(1000, 245, d, "Left: three copies of a customer record with different addresses. Right: one customer store read by billing, shipping and support.",
                  "One source of truth.")


def d_contract_data():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 230, 80, "Producer team", ["publishes the table"], "bx")
    d += b(360, 25, 280, 110, "Data contract", ["columns and types", "what null means", "freshness: hourly", "owner, how to change"], "solid")
    d += b(740, 40, 230, 80, "Consumers", ["reports, models, apps"], "bx")
    d += a(262, 80, 358, 80) + a(642, 80, 738, 80)
    d += t(500, 165, "a change that breaks the contract is caught before release, not after the dashboard breaks", "sm", "middle")
    return figure(1000, 185, d, "A producer team and its consumers on either side of a data contract listing columns, meaning, freshness and owner.",
                  "A data contract is a written promise.")


def d_schema():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 20, 180, 56, "Table today", ["id, name, email"], "bx")
    d += a(202, 48, 252, 30) + a(202, 48, 252, 90) + a(202, 48, 252, 150)
    d += b(255, 5, 300, 50, "Add column phone", ["old readers still work: safe"], "bx")
    d += b(255, 65, 300, 50, "Rename email to mail", ["old readers fail: breaks"], "bxs")
    d += b(255, 125, 300, 50, "Drop column name", ["old readers fail: breaks"], "bxs")
    d += b(640, 5, 340, 170, "Safe way to break", ["1. add the new column", "2. write to both for a while", "3. move readers over", "4. only then drop the old one"], "solid")
    return figure(1000, 195, d, "A table with three changes: adding a column is safe, renaming and dropping break old readers. A four step safe path for breaking changes.",
                  "Schema evolution: add is safe, rename and drop break.")


# ---------------------------------------------------------------- pages

TESTING = dict(
    slug="testing-thinking",
    title="Testing thinking: what to test, how, and how to test AI",
    summary="Good testing is a design habit: build things that are easy to test, test the failures as well as the successes, and score AI output instead of matching it.",
    group="Testing",
    order=10,
    blocks=[
        ("p", "A test is a small program that checks another program does what you meant. Testing matters more when AI writes code, because the code arrives fast and looks right. Tests are how you find out if it is right. They also let you change the system later without fear."),
        ("h", "The test pyramid"),
        ("f", d_pyramid),
        ("p", "A unit test checks one small piece, such as a single function, and runs in a blink. An integration test checks that two or more real parts work together, such as your code and a database. An end-to-end test walks through the whole system the way a user would. Lower layers are fast and cheap, so write many. Upper layers catch what the lower ones cannot, but they are slow and break often, so write few. If you flip the pyramid and have mostly end-to-end tests, the suite becomes slow and nobody trusts it."),
        ("h", "Design for testability"),
        ("f", d_testable),
        ("p", "Code is easy to test when it is handed what it needs instead of creating it. If an order function builds its own real payment client, every test would charge a real card. If the payment client is passed in, a test hands in a fake one. This is the same idea as inversion of control, which has its own page in the principles section. The side effect is good design: the parts are loosely joined, so they are easy to change as well as to test."),
        ("h", "Test failure, not only success"),
        ("f", d_failure_tests),
        ("p", "Most tests check the happy path, where everything works. Real systems spend their bad days on the other paths. Fault injection means causing a failure on purpose during a test. Make the dependency slow, make it refuse calls, make it return nonsense, and check that your code retries, falls back or fails cleanly. Chaos testing does the same thing in a running system, for example by switching off one server at random during working hours to prove the rest copes. See the reliability page for what good behaviour looks like."),
        ("h", "Contract tests"),
        ("f", d_contract),
        ("p", "When two services talk, a full test with both running is slow and flaky. A contract test writes down what the messages look like, then tests each side alone against that. The consumer checks that it can read the agreed shape. The provider checks that it produces the agreed shape. If the provider changes a field name, its own test fails before anyone else is hurt."),
        ("h", "Table-driven tests"),
        ("p", "A table-driven test lists the cases as rows of data and runs one loop over them. Here is a whole test for a discount rule, in Python."),
        ("c", [
            "cases = [",
            "    (0, 0), (99, 0), (100, 10), (250, 25),",
            "]",
            "for amount, want in cases:",
            "    assert discount(amount) == want",
        ]),
        ("p", "Why this style? It is less verbose, since each case is one short row, not a new function. It is easy to extend: a new case is one more row. And it becomes the regression suite, because every bug you meet later is added as another row. A reader also sees the whole rule at a glance, including the edge at 99 and 100."),
        ("h", "Testing AI output: evals, not fixed assertions"),
        ("f", d_evals),
        ("p", "An AI model may answer the same question in different words each time, so an exact match fails for good answers. An eval is a set of test cases with a way to score each answer: a rubric, a checklist of facts that must appear, or a second model acting as judge. You run the whole set and track the pass rate over time. A drop after a prompt or model change is your alarm, in the same way a failing test is for code. Keep a small table of cases you have collected from real mistakes, and grow it. The harder checks, such as tool use and safety, have their own place in the evaluation and agent pages."),
        ("h", "The ideas side by side"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Test pyramid", "Do most of my tests run in seconds?", "Whole suite takes an hour, people skip it"),
            ("Testability", "Can I swap each dependency for a fake?", "Tests need the real database or a real card"),
            ("Failure tests", "What did I do when the dependency was slow?", "Only the happy path has tests"),
            ("Contract tests", "Does each side test the agreed shape?", "Breaks found only in shared environment"),
            ("Table-driven", "Is a new case just one more row?", "Copy-pasted test functions"),
            ("Evals", "Do I know my pass rate this week?", "Judged by trying three prompts by hand"),
        ]),
        ("p", "A trade-off: more tests give more safety, and also more to maintain. A test that checks how the code works inside, not what it does, breaks on every harmless change. Test behaviour, and keep the suite small enough that people still run it."),
        ("h", "Check yourself"),
        ("l", [
            "Pick a function you wrote. What would you have to fake to test it in one second?",
            "What happens in your system when its slowest dependency takes thirty seconds to answer? Is there a test for it?",
            "How would you know that a new prompt made your AI feature worse?",
        ]),
    ],
)

REGRESSION = dict(
    slug="regression-and-ab",
    title="Regression testing and A/B testing, for code and for AI features",
    summary="Regression tests make sure old bugs stay fixed; A/B tests find out whether a change really helps real users.",
    group="Testing",
    order=20,
    blocks=[
        ("p", "These two ideas answer two different questions. Regression testing asks: did my change break something that used to work? A/B testing asks: does my change actually help people, or only look as if it should? Both matter more with AI, because models and prompts change often and their effects are hard to predict by reading."),
        ("h", "Regression testing"),
        ("f", d_bug_to_row),
        ("p", "A regression is something that worked before and is now broken. A regression test is any test kept to catch that. The best source of them is real bugs. When a bug is found, first add a test row that reproduces it and fails. Then fix the code until the row passes. The row stays for good and runs on every change, so the same bug cannot come back unnoticed. If your tests are table-driven, as in the testing thinking page, this costs one new row."),
        ("h", "Snapshot and golden tests"),
        ("f", d_golden),
        ("p", "Sometimes the output is large, such as a report, a web page or a generated file, and writing every expected value by hand is painful. A snapshot or golden test saves one known good output, then compares every new output with it. If they differ, a person decides: is it a bug, or an intended change? If intended, save the new output as the new golden file. The risk is people approving changes without looking, so keep golden files small and review the differences."),
        ("h", "A/B testing and experiments"),
        ("f", d_ab),
        ("p", "An A/B test shows two versions of something to different groups of real users at the same time, then compares one number. The traffic split is random, so the two groups are alike apart from the change. Before you start, decide three things. Pick one main metric, such as the share of visitors who sign up. Work out the sample size, which means how many users each group needs for a difference to be believable and not luck. A small gain needs many users. Decide how long to run, and write it down."),
        ("h", "Guardrails, flags and common mistakes"),
        ("f", d_guardrail),
        ("p", "A guardrail metric is a number that must not get worse while you chase the main one, such as page speed, error rate, refunds or cost. A feature flag is a switch in the code that turns the new version on for a chosen share of users, so you can ramp up slowly and turn it off in seconds without a release."),
        ("l", [
            "Peeking: checking results daily and stopping the moment B looks ahead. Early swings are often noise, so decide the end date first.",
            "Too small a sample: a result from 200 users proves little.",
            "Many metrics, one winner: if you watch twenty numbers, one will look good by chance. Choose one in advance.",
            "Changing two things at once, so you cannot tell which one worked.",
            "Ending on a short window: a week-long cycle, such as weekends, needs at least a full week.",
        ]),
        ("h", "Applying both to AI features"),
        ("p", "For regression, keep an eval set of questions with known good answers, plus every case where the AI once failed badly. Run it whenever the prompt, the model or the retrieved data changes. This is the AI form of the golden test, scored by rubric as the testing thinking page explains, because exact wording changes. For A/B, test the new prompt or model on a small share of live traffic. Besides the main metric, such as tasks completed or thumbs up, set guardrails for cost per request, response time and rate of unsafe answers. AI answers vary, so you often need more users than for a button colour."),
        ("h", "The ideas side by side"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Regression test", "Did every fixed bug leave a test behind?", "The same bug returns twice"),
            ("Golden test", "Do I review each difference?", "Everyone clicks approve on changes"),
            ("A/B test", "Did I pick one metric and a sample size first?", "The metric was chosen after the result"),
            ("Guardrails", "What must not get worse?", "Win on sign-ups, but cost doubled"),
            ("Feature flag", "Can I turn it off in a minute?", "Rollback needs a full release"),
        ]),
        ("p", "A trade-off: careful experiments take time, and for a tiny user base they may never reach a believable sample. With few users, use regression tests, careful release and direct feedback instead of a formal A/B test."),
        ("h", "Check yourself"),
        ("l", [
            "Think of the last bug you fixed. What single row would have caught it?",
            "You ran an A/B test for three days and B is ahead. What do you still need to know before shipping it?",
            "Name two guardrail metrics for a change to an AI support chatbot.",
        ]),
    ],
)

MESH = dict(
    slug="data-mesh",
    title="Data Mesh in plain words",
    summary="Data Mesh is four ideas about who owns data and how it is shared, and the real question inside it is central or federated ownership.",
    group="Data design",
    order=10,
    blocks=[
        ("p", "In many companies one central data team collects data from everywhere and serves everyone. At first this works. As the company grows, that team becomes a queue: every request waits for them, and they do not know the meaning of every table. Data Mesh is a way of organising data work to fix this. It is an organising idea, not a product you buy. AI makes it matter more, because AI features need trustworthy data from many parts of the business."),
        ("h", "Idea 1: domain ownership"),
        ("f", d_domain),
        ("p", "A domain is an area of the business, such as orders, billing or shipping. Domain ownership means the team that runs that area also owns its data, including fixing it when it is wrong. They know what the columns mean. Broken, this looks like a central team guessing what a status code means. For example, the orders team, not a distant data team, owns the orders table."),
        ("h", "Idea 2: data as a product"),
        ("f", d_product),
        ("p", "Treat a dataset like something you ship to customers. It has a name, an owner, a description, quality checks and a promise about freshness. Other teams can find it and use it without asking anyone. Broken, this looks like a table nobody dares touch because nobody knows who built it or who uses it."),
        ("h", "Idea 3: a self-serve platform"),
        ("f", d_platform),
        ("p", "If every domain team had to build its own storage, pipelines and access control, the work would be repeated and much of it done badly. So a small platform team builds shared tools once, and domain teams use them on their own, without filing a ticket. Broken, this looks like each team inventing its own way to load and publish data."),
        ("h", "Idea 4: federated governance"),
        ("f", d_governance),
        ("p", "Governance means the rules about data: naming, privacy, quality, who may see what. Federated means the rules are agreed by representatives of all the domains, kept few, and checked automatically by tools. Broken, either nothing is agreed and every team does its own thing, or one gatekeeper team approves everything and becomes the queue again."),
        ("h", "The real question: centralized or federated ownership"),
        ("f", d_central_fed),
        ("p", "Underneath the four ideas sits one question: who owns the data? In the centralized model one team does, which gives consistency and simplicity but creates a queue. In the federated model each domain does, which gives speed and meaning but needs shared rules and tools or it falls into chaos. Most real setups sit between the two. See the principles on separation of concerns and loose coupling for the same trade-off in code."),
        ("h", "When it helps, when it is too heavy"),
        ("t", ["Situation", "Mesh helps?", "Why"], [
            ("Many domains, many data consumers, a central team that is a bottleneck", "Yes", "Ownership moves to people who know the data"),
            ("Several hundred engineers, data owned by dozens of teams", "Yes", "One team cannot know everything"),
            ("One team, a handful of sources", "No", "Everyone already talks to everyone"),
            ("No platform skills, no one to build shared tools", "Not yet", "Each domain would rebuild the basics"),
            ("Teams that will not take ownership", "No", "The idea needs real owners"),
        ]),
        ("h", "A recommendation for small teams"),
        ("p", "Do not adopt the whole mesh. Take the cheap parts. Name an owner for every important table. Write a short description and a freshness promise for it, which is the data-as-a-product habit at small scale. Keep one shared place and one set of tools. If the team grows and a queue forms, then move ownership out to the domains, one domain at a time. See the data products and contracts page for the next step."),
        ("h", "The ideas side by side"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Domain ownership", "Who fixes this table when it is wrong?", "Nobody knows"),
            ("Data as a product", "Could a stranger use it without asking me?", "Questions in chat every week"),
            ("Self-serve platform", "Can a team publish data without a ticket?", "Weeks of waiting for pipelines"),
            ("Federated governance", "Are the rules few, agreed and automatic?", "Either no rules or one gatekeeper"),
        ]),
        ("p", "These ideas pull against each other. More freedom for domains means less consistency, and more shared rules mean less freedom. There is no best setting; pick by how big you are and where the pain is."),
        ("h", "Check yourself"),
        ("l", [
            "For your most important table, who is the named owner today?",
            "Is your data team a bottleneck, or is the real problem unclear meaning? Mesh fixes one of those better than the other.",
            "Which one of the four ideas would help your team most this quarter, and at what cost?",
        ]),
    ],
)

PRODUCTS = dict(
    slug="data-products-and-contracts",
    title="Data products, data contracts and schema evolution",
    summary="Treat shared data like something you ship: one owner, one written promise about its shape, and rules for changing it without breaking others.",
    group="Data design",
    order=20,
    blocks=[
        ("p", "Data is shared by many people and programs, and most of them were not there when it was created. If it changes without warning, reports break, models drift and AI features answer wrongly. The remedy is old and simple: treat shared data with the same care as a public interface. This page covers four habits: data as a product, data contracts, one source of truth, and changing a table safely."),
        ("h", "Data as a product"),
        ("f", d_product),
        ("p", "A data product is a dataset with an owner, a description, quality checks and support, made for other people to use. The test is whether a stranger can find it, trust it and use it without asking you. Broken, a table has no description, nobody is sure it is current, and everyone keeps their own copy just in case. The data mesh page describes where this idea comes from."),
        ("h", "Data contracts"),
        ("f", d_contract_data),
        ("p", "A data contract is a written, checkable agreement between the team that produces data and the people that use it. It lists the columns and types, what a missing value means, how fresh the data will be, who owns it and how changes are announced. Because it is checkable, a tool can test every release against it. Broken, the producer renames a column on Friday and the weekly report is empty on Monday. It is the same idea as an API contract, see the API and services page."),
        ("h", "One source of truth"),
        ("f", d_source_truth),
        ("p", "For each fact, such as a customer address, one system is the owner and all others read from it. When copies exist, mark them as copies, say how they are refreshed and never edit them directly. Broken, three tables hold three addresses and nobody knows which is right. Some copies are fine and often needed for speed, as the caching page explains. The problem is copies with no owner."),
        ("h", "Schema evolution and backward compatibility"),
        ("f", d_schema),
        ("p", "A schema is the shape of the data: its columns and their types. It will change, because the business changes. Backward compatible means old readers keep working after the change. Adding a new column is usually safe, since old readers ignore what they do not know. Renaming a column or dropping one is not, because readers still ask for the old name. The safe way to make a breaking change is to add the new thing first, write to both for a while, move every reader over, and only then remove the old one."),
        ("h", "The ideas side by side"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Data as a product", "Does it have an owner and a description?", "Nobody knows who built the table"),
            ("Data contract", "Is the promise written and tested?", "Breakage found by angry users"),
            ("One source of truth", "Which system owns this fact?", "Two numbers for the same thing in two reports"),
            ("Backward compatibility", "Will old readers still work after this change?", "Renames and drops with no warning"),
        ]),
        ("p", "A trade-off: strict contracts slow down changes, because each one needs agreement and a migration. Loose rules are faster until the first big breakage. Be strict about data many people depend on, and relaxed about data only you use."),
        ("h", "Check yourself"),
        ("l", [
            "Pick a table other teams read. Where is its written promise?",
            "You want to rename a column used by five reports. What are the steps, in order?",
            "For one fact in your system, such as a price, which place owns it, and how do the other copies refresh?",
        ]),
    ],
)

PAGES = [TESTING, REGRESSION, MESH, PRODUCTS]
