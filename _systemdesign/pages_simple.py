"""Keep it simple pages (and the learning ladder). PAGES is read by principles.py; kit, figure, E are injected."""

b, a, t = kit.box, kit.arrow, kit.text


# ---------------------------------------------------------------- kiss-yagni-dry drawings

def d_kiss():
    d = t(250, 22, "complicated", "tt", "middle") + t(750, 22, "simple", "tt", "middle")
    for x, y in ((40, 45), (190, 45), (340, 45), (115, 120), (265, 120)):
        d += b(x, y, 100, 44, "Part", [], "bxs")
    d += a(142, 90, 142, 118) + a(292, 90, 292, 118) + a(390, 90, 315, 120)
    d += a(215, 142, 263, 142) + a(190, 90, 280, 118)
    d += b(540, 60, 120, 60, "Request", [], "bx") + a(662, 90, 722, 90)
    d += b(725, 60, 120, 60, "One job", [], "solid") + a(847, 90, 907, 90)
    d += b(910, 60, 80, 60, "Result", [], "bx")
    d += t(500, 200, "same result; the simple one has fewer places to be wrong and is quicker to read", "sm", "middle")
    return figure(1000, 220, d, "Left: five parts joined by many crossing arrows. Right: a request, one step, a result.",
                  "Pick the plainest design that does the job.")


def d_yagni():
    d = b(40, 40, 200, 70, "Needed today", ["built"], "solid")
    for i, s in enumerate(("Maybe plugins", "Maybe 10 regions", "Maybe a rules engine")):
        d += b(330 + i * 220, 40, 200, 70, s, ["not built"], "bxm")
    d += t(500, 150, "you are not going to need it: build what is asked for now, and add the rest when it is real", "sm", "middle")
    d += t(500, 172, "guessed features cost time now and often guess wrong", "sm", "middle")
    return figure(1000, 192, d, "One solid box for the feature needed today and three dashed boxes for guessed future features that are not built.",
                  "Do not pay today for a future that may not come.")


def d_dry():
    d = t(250, 22, "copied three times", "tt", "middle") + t(750, 22, "written once", "tt", "middle")
    for i, s in enumerate(("Checkout", "Invoice", "Refund")):
        d += b(30 + i * 150, 45, 130, 56, s, ["tax rule copy"], "bxs")
    d += t(250, 140, "change the rule: fix it in three places", "sm", "middle")
    for i, s in enumerate(("Checkout", "Invoice", "Refund")):
        d += b(530 + i * 150, 45, 130, 44, s, [], "bx") + a(595 + i * 150, 91, 745, 128)
    d += b(645, 130, 200, 50, "Tax rule", ["one place"], "solid")
    d += t(750, 205, "change the rule: fix it once", "sm", "middle")
    return figure(1000, 225, d, "Left: three boxes each hold a copy of the tax rule. Right: three boxes all use one shared tax rule.",
                  "One fact, one home.")


def d_verbose():
    d = t(250, 22, "verbose", "tt", "middle") + t(750, 22, "short", "tt", "middle")
    for i in range(6):
        d += b(60, 38 + i * 24, 380, 20, "", [], "bxs")
    for i in range(2):
        d += b(560, 38 + i * 24, 380, 20, "", [], "bx")
    d += t(250, 200, "same behaviour, six lines to read", "sm", "middle") + t(750, 200, "same behaviour, two lines to read", "sm", "middle")
    d += t(500, 232, "short means fewer lines to understand, not clever tricks; if it is hard to read, it is not shorter", "sm", "middle")
    return figure(1000, 250, d, "Left: six long bars. Right: two bars. Both do the same job.",
                  "Less code is less to read, test and break, until it turns cryptic.")


def d_order():
    d = b(30, 40, 250, 80, "1. Make it work", ["ugly is fine, prove it"], "bx") + a(282, 80, 342, 80)
    d += b(345, 40, 250, 80, "2. Make it right", ["clean, tested, clear"], "solid") + a(597, 80, 657, 80)
    d += b(660, 40, 310, 80, "3. Make it fast", ["only where measured"], "bxs")
    d += t(500, 160, "do not skip ahead: tuning code that does not work yet, or is not clear yet, is wasted effort", "sm", "middle")
    return figure(1000, 180, d, "Three boxes in order: make it work, make it right, make it fast.",
                  "Speed comes last, and only where you measured a problem.")


def d_boring():
    d = t(250, 22, "boring and proven", "tt", "middle") + t(750, 22, "new and exciting", "tt", "middle")
    d += b(60, 45, 380, 56, "Known tool", ["years of use, known failures"], "bx")
    d += t(250, 130, "when it breaks, someone has seen it before", "sm", "middle")
    d += b(560, 45, 380, 56, "Brand new tool", ["few users, unknown failures"], "bxm")
    d += t(750, 130, "when it breaks, you are the first to see it", "sm", "middle")
    d += t(500, 175, "spend your surprises on the thing that makes your product different, not on the plumbing", "sm", "middle")
    return figure(1000, 195, d, "Left: a known tool with known failures. Right: a brand new tool with unknown failures.",
                  "Every new tool costs a surprise budget.")


# ---------------------------------------------------------------- why-software-gets-complex drawings

def d_growth():
    d = t(500, 22, "how hard a change feels over the years", "tt", "middle")
    for i in range(6):
        h = 20 + i * 28
        d += b(60 + i * 75, 230 - h, 55, h, "", [], "bxs")
        d += b(540 + i * 75, 230 - 40, 55, 40, "", [], "bx")
        d += t(87 + i * 75, 250, f"yr {i + 1}", "sm", "middle") + t(567 + i * 75, 250, f"yr {i + 1}", "sm", "middle")
    d += t(260, 285, "left alone: every year adds a bit more", "sm", "middle")
    d += t(740, 285, "managed: cleaned as you go, stays level", "sm", "middle")
    return figure(1000, 305, d, "Left: six bars rising year by year. Right: six equal low bars. The left is unmanaged complexity, the right is managed.",
                  "Complexity grows by default. Staying level takes steady, small effort.")


def d_causes():
    d = b(370, 20, 260, 56, "Software", ["gets harder every year"], "solid")
    xs = [(20, "Special cases"), (210, "Copy and paste"), (400, "Nobody deletes"), (590, "Tight coupling"), (780, "Unclear owner")]
    for x, s in xs:
        d += b(x, 140, 190, 56, s, [], "bxs") + a(x + 95, 138, 500, 78)
    d += t(500, 235, "each cause is small and sensible on the day it happens", "sm", "middle")
    return figure(1000, 255, d, "Five boxes feeding one: special cases, copy and paste, nobody deletes, tight coupling, unclear owner.",
                  "Complexity is rarely one bad decision. It is many reasonable ones.")


def d_tax():
    d = t(500, 22, "the tax a complex system charges, every week", "tt", "middle")
    items = [("Slower change", "days, not hours"), ("More bugs", "side effects"), ("Slow onboarding", "months to learn"),
             ("Fear of change", "nobody dares"), ("Higher cost", "more servers, more people"), ("More outages", "hard to see why")]
    for i, (s, sub) in enumerate(items):
        d += b(20 + (i % 3) * 325, 45 + (i // 3) * 85, 300, 60, s, [sub], "bxs")
    return figure(1000, 220, d, "Six boxes: slower change, more bugs, slow onboarding, fear of change, higher cost, more outages.",
                  "You pay this whether or not you ever notice the bill.")


def d_debt():
    d = b(40, 40, 200, 60, "Shortcut today", ["saves 1 day"], "bx") + a(242, 70, 302, 70)
    d += b(305, 40, 200, 60, "Debt", ["1 day owed"], "solid") + a(507, 70, 567, 70)
    d += b(570, 40, 200, 60, "Interest", ["every change is slower"], "bxs") + a(772, 70, 832, 70)
    d += b(835, 40, 145, 60, "Later", ["5 days owed"], "bxm")
    d += t(500, 140, "debt is a loan: fine if you chose it and plan to repay it, harmful if you forgot it exists", "sm", "middle")
    return figure(1000, 160, d, "A shortcut becomes a debt, then interest on every later change, then a bigger bill.",
                  "The shortcut saves a day once and costs a little every week after.")


def d_avoid():
    d = b(20, 40, 230, 56, "Small steps", ["clean up as you touch it"], "bx")
    d += b(270, 40, 230, 56, "Delete", ["unused code and options"], "bx")
    d += b(520, 40, 230, 56, "Name owners", ["every part has one"], "bx")
    d += b(770, 40, 210, 56, "Write down why", ["not only what"], "bx")
    d += b(145, 130, 230, 56, "Keep parts apart", ["small, clear edges"], "solid")
    d += b(405, 130, 230, 56, "Pay debt on a plan", ["a slice every cycle"], "solid")
    d += b(665, 130, 230, 56, "Measure change time", ["notice the drift early"], "solid")
    return figure(1000, 210, d, "Seven habits that keep complexity down: small steps, delete, name owners, write down why, keep parts apart, pay debt on a plan, measure change time.",
                  "None of these is hard. They only need to be routine.")


# ---------------------------------------------------------------- trade-offs-and-thinking drawings

def d_tradeoff():
    d = t(500, 22, "every choice moves a slider", "tt", "middle")
    rows = [("Fast to build", "Easy to change later"), ("Cheap to run", "Safe when things fail"), ("Simple", "Flexible")]
    for i, (l, r) in enumerate(rows):
        y = 45 + i * 60
        d += b(40, y, 260, 44, l, [], "bx") + a(302, y + 22, 698, y + 22) + b(700, y, 260, 44, r, [], "bxs")
    d += t(500, 235, "the question is not which is best, but which one you can afford to give up here", "sm", "middle")
    return figure(1000, 255, d, "Three pairs of goals joined by arrows: fast to build against easy to change, cheap against safe, simple against flexible.",
                  "Pulling one end toward you pushes the other away.")


def d_doors():
    d = t(250, 22, "two-way door", "tt", "middle") + t(750, 22, "one-way door", "tt", "middle")
    d += b(40, 45, 140, 56, "Try it", [], "bx") + a(182, 66, 262, 66) + b(265, 45, 140, 56, "Result", [], "bx") + a(262, 86, 182, 86)
    d += t(250, 135, "you can walk back: decide fast", "sm", "middle")
    d += b(540, 45, 140, 56, "Commit", [], "solid") + a(682, 73, 762, 73) + b(765, 45, 200, 56, "No way back", [], "bxm")
    d += t(750, 135, "you cannot undo it: slow down", "sm", "middle")
    d += t(500, 185, "examples: a button colour is two-way; a public API shape, a data format and a deleted backup are one-way", "sm", "middle")
    return figure(1000, 205, d, "Left: a try that can be reversed. Right: a commit that leads to no way back.",
                  "Spend your careful thinking on the one-way doors.")


def d_first_principles():
    d = t(250, 22, "copy what others do", "tt", "middle") + t(750, 22, "first principles", "tt", "middle")
    d += b(60, 45, 380, 56, "Everyone uses this, so we will", [], "bxs")
    d += t(250, 130, "may not fit your problem", "sm", "middle")
    d += b(540, 40, 200, 40, "What must be true?", [], "bx") + a(640, 82, 640, 100)
    d += b(540, 102, 200, 40, "What are the facts?", [], "bx") + a(640, 144, 640, 162)
    d += b(540, 164, 200, 40, "Build from them", [], "solid")
    d += t(870, 120, "start from the facts,", "sm", "middle") + t(870, 140, "not the habit", "sm", "middle")
    return figure(1000, 225, d, "Left: copying what everyone does. Right: ask what must be true, list the facts, then build from them.",
                  "Break the problem down to what you know is true, then build up.")


def d_pareto():
    d = t(500, 22, "80/20: a few causes give most of the effect", "tt", "middle")
    d += b(40, 45, 190, 140, "20% of the work", ["gives 80% of the value"], "solid")
    d += b(260, 100, 700, 85, "80% of the work", ["gives the last 20% of the value"], "bxs")
    d += t(500, 215, "do the first part well; ask hard whether the second part is worth it", "sm", "middle")
    return figure(1000, 235, d, "A small solid box for the twenty percent of work giving eighty percent of value, and a wide box for the rest.",
                  "Find the small part that carries most of the value.")


def d_fence():
    d = b(40, 55, 200, 60, "A strange fence", ["no gate, no reason"], "bxs") + a(242, 85, 302, 85)
    d += b(305, 55, 200, 60, "Ask first", ["why was it built?"], "solid") + a(507, 85, 567, 85)
    d += b(570, 55, 200, 60, "Learn the reason", ["history, owner, notes"], "bx") + a(772, 85, 832, 85)
    d += b(835, 55, 145, 60, "Then decide", ["keep or remove"], "bx")
    d += t(500, 160, "do not tear down what you do not understand; old odd code often guards against a problem you have not met", "sm", "middle")
    return figure(1000, 180, d, "A strange fence, then ask why it was built, learn the reason, then decide to keep or remove it.",
                  "Understand it before you remove it.")


# ---------------------------------------------------------------- ladder

def d_ladder():
    d = t(500, 20, "eight rungs; each one adds a new question to ask", "tt", "middle")
    rungs = [("0 Why", "why design"), ("1 One box", "keep it simple"), ("2 Change", "structure"), ("3 Load", "scale"),
             ("4 Failure", "survive faults"), ("5 Data", "shape and flow"), ("6 Many teams", "split work"), ("7 Hero", "whole systems")]
    for i, (s, sub) in enumerate(rungs):
        x = 15 + i * 121
        y = 270 - i * 28
        k = "solid" if i == 7 else ("bxs" if i % 2 else "bx")
        d += b(x, y, 115, 56, s, [sub], k)
    return figure(1000, 345, d, "A staircase of eight boxes rising left to right: why, one box, change, load, failure, data, many teams, hero.",
                  "Climb in order. Each rung assumes the one before.")


# ---------------------------------------------------------------- pages

KISS_PAGE = dict(
    slug="kiss-yagni-dry",
    title="KISS, YAGNI, DRY and the habit of staying simple",
    summary="Six small rules that keep software easy to read and change: keep it simple, do not build it yet, say it once, write less, work then right then fast, and prefer boring tools.",
    group="Keep it simple",
    order=10,
    blocks=[
        ("p", "Simple software is cheaper to change, easier to hand to someone new and has fewer places to hide a bug. AI makes it very easy to produce more code, more options and more tools in an afternoon. Without a habit of keeping things small, the result is a system nobody fully understands. These six rules are that habit."),
        ("h", "KISS: Keep It Simple, Stupid"),
        ("f", d_kiss),
        ("p", "KISS means choose the plainest design that does the job. A design is complicated when the same job needs many parts and many arrows between them. Breaking it looks like a feature that needs five services, three queues and a rules file. A tiny example is a nightly report: a single scheduled script is usually enough before you reach for a workflow engine."),
        ("h", "YAGNI: You Are not Going to Need It"),
        ("f", d_yagni),
        ("p", "YAGNI means do not build something because it might be useful later. Most guesses about the future are wrong, and the unused code still has to be read, tested and kept working. Breaking it looks like configuration options nobody sets and plug-in hooks with no plug-ins. A tiny example is a single country today: store one currency, and add the second when a real customer needs it."),
        ("h", "DRY: Do not Repeat Yourself"),
        ("f", d_dry),
        ("p", "DRY means every fact or rule should live in one place. Breaking it looks like the same tax rule copied into checkout, invoicing and refunds, so a rate change must be found and fixed three times, and one copy is always missed. The rule is about knowledge, not about text that looks alike: two pieces of code that happen to match today but change for different reasons are not a repeat."),
        ("p", "DRY pulls against simplicity. If you merge two things that only look alike, you create a shared piece full of flags and special cases to serve both. That is called the wrong abstraction, an abstraction being a shared piece that hides details. A little copying is often cheaper than the wrong shared piece. A common rule of thumb is to wait until you have seen the same thing three times, and are sure it is the same idea, before you merge it."),
        ("h", "Less verbose code"),
        ("f", d_verbose),
        ("p", "Verbose code says in twenty lines what could be said in five. Every extra line is more to read, test and break. Shorter is better only while it stays clear: a one-line trick that needs a comment to decode has not saved anything. Aim for the fewest lines that a new teammate can still follow. AI tools tend to write long, padded code, so trimming is a real job."),
        ("h", "Make it work, make it right, make it fast"),
        ("f", d_order),
        ("p", "First get a version that works, even if it is rough. Then make it right: clear names, tests, no duplicates. Only then make it fast, and only where you measured a slow part. Breaking the order looks like days spent tuning code that turned out to solve the wrong problem. The performance and cost page and the estimation page help you decide when speed really matters."),
        ("h", "Boring technology"),
        ("f", d_boring),
        ("p", "Boring technology means tools that many people have used for years, such as a relational database or a plain queue. Their failures are known and written down. A new tool may be better, but it comes with surprises, and every team can afford only a few. Use the new thing where it makes your product different, and the boring thing for everything else."),
        ("h", "All six side by side"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("KISS", "Is there a plainer way to do this?", "Many parts and arrows for a small job"),
            ("YAGNI", "Does a real user need this today?", "Options and hooks nobody uses"),
            ("DRY", "Is this the same fact, written twice?", "One change needs edits in many places"),
            ("Less verbose", "Can a teammate follow a shorter version?", "Long padded code, or tricks nobody can read"),
            ("Work, right, fast", "Which of the three am I on?", "Tuning something that is not yet correct"),
            ("Boring technology", "Why must this part be new?", "A new tool used for plumbing"),
        ]),
        ("h", "Where they pull against each other"),
        ("l", [
            "DRY against KISS: merging look-alike code can make the shared piece harder to understand than two copies.",
            "YAGNI against planning ahead: some things are costly to add later, such as a data format, so think about those even if you do not build them. The trade-offs page calls these one-way doors.",
            "Boring against fit: sometimes the boring tool genuinely cannot do the job, and then a new one is right.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Find one place in your code where the same rule is written twice. Is it truly the same idea, or just similar text?",
            "What feature or option in your current project has no user today? What would removing it cost?",
            "Which tool in your design is new to your team, and what do you gain from it that a boring tool would not give?",
        ]),
    ],
)

COMPLEX_PAGE = dict(
    slug="why-software-gets-complex",
    title="Why software gets complex, and how to keep it maintainable",
    summary="Complexity grows on its own through many small, sensible choices; it charges a tax every week, and a few steady habits keep it down.",
    group="Keep it simple",
    order=20,
    blocks=[
        ("p", "Maintainable software is software that a person who did not write it can safely change. Almost every system starts simple, and almost every system gets harder over time unless someone works against that. With AI producing code quickly, systems can pile up complexity faster than before, so it helps to know how it happens."),
        ("h", "How complexity grows over time"),
        ("f", d_growth),
        ("p", "Nobody decides to make software complex. Each change is small and sensible when it is made. Added together over several years, the same change that once took an hour takes a week. The picture shows two systems that started equal. One was left alone. The other was tended a little each cycle."),
        ("h", "Why it happens"),
        ("f", d_causes),
        ("l", [
            "Special cases pile up. A customer asks for an exception, then another, and the clean rule is buried under what-ifs.",
            "Copy and paste. Copying code is quicker than finding the shared piece, so the same logic ends up in many places that drift apart.",
            "No one deletes. Old features, options and code stay because removing them feels risky and earns no thanks.",
            "Coupling grows. Coupling means how much one part depends on the insides of another. When parts reach into each other, touching one breaks three. The separation and coupling page goes deeper.",
            "Unclear ownership. When nobody owns a part, nobody tidies it, and it only gets worse.",
        ]),
        ("h", "The tax a complex system charges"),
        ("f", d_tax),
        ("p", "A tax is paid regularly whether or not you look at the bill. A complex system charges it in slower changes, because each edit needs careful checking, and in more bugs, because side effects are hard to predict. New people take months to be useful. The team grows afraid to change things, so problems stay. Costs rise as people and machines work around the mess, and outages become longer because nobody can quickly see the cause."),
        ("h", "Technical debt: the tax with interest"),
        ("f", d_debt),
        ("p", "Technical debt is a shortcut taken now that you must pay back later. Like money debt, it has interest: until you repay it, every later change is a little slower. Taking on debt on purpose can be wise, for example to hit a real deadline, if you write it down and plan to repay it. Debt becomes dangerous when it is hidden and the interest silently grows."),
        ("h", "How to keep software simple and maintainable"),
        ("f", d_avoid),
        ("l", [
            "Clean as you go. Leave each area a little tidier than you found it, in small steps, rather than waiting for a giant rewrite.",
            "Delete on purpose. Remove unused code, options and features, and trust version history to bring them back if needed.",
            "Name an owner for every part, so there is always someone who cares.",
            "Write down why a decision was made, not only what it is. Future readers will ask.",
            "Keep parts apart with small, clear edges, so a change stays inside one part.",
            "Track debt openly and pay a slice each cycle, instead of a big bill later.",
            "Measure how long a typical change takes. If it creeps up, complexity is growing; act early.",
        ]),
        ("h", "Summary"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Special cases", "Can the rule absorb this exception?", "Code full of if statements for single customers"),
            ("Coupling", "Can I change this part without opening another?", "One change forces edits in many places"),
            ("Deleting", "What can we remove this month?", "Nobody dares delete anything"),
            ("Ownership", "Who looks after this?", "Nobody can answer"),
            ("Debt", "What did we borrow, and when do we repay?", "Shortcuts nobody wrote down"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "How long does a small change take in your project today, compared with a year ago?",
            "Which part of your system has no clear owner? What would happen if it broke tonight?",
            "Name one piece of technical debt you chose on purpose. Where is the plan to repay it?",
        ]),
    ],
)

TRADEOFF_PAGE = dict(
    slug="trade-offs-and-thinking",
    title="Trade-offs, one-way doors and four ways of thinking",
    summary="There is no best answer in design, only the best answer for these limits, so learn to name what you give up and to slow down only where a choice cannot be undone.",
    group="Keep it simple",
    order=30,
    blocks=[
        ("p", "People new to system design often ask which database or which pattern is best. The honest answer is that it depends on what you are willing to give up. AI tools will cheerfully give a confident answer to that question, so the habit of asking what the answer costs is worth more than ever."),
        ("h", "Trade-offs, not best answers"),
        ("f", d_tradeoff),
        ("p", "A trade-off means you gain one good thing by paying with another. A design that is cheap to run is often less safe when parts fail. A design that is flexible is rarely simple. Breaking this rule looks like a design review where everyone argues for the best option and nobody says what it costs. A good habit is to write, for every choice, one line: we chose this, we gave up that, and here is why that is acceptable."),
        ("h", "Reversible and irreversible decisions"),
        ("f", d_doors),
        ("p", "Some decisions are two-way doors: if you were wrong, you walk back through at small cost. Others are one-way doors: once through, you cannot return, or the cost of returning is huge. Decide quickly on two-way doors, and learn by doing. Slow down on one-way doors, and ask more people. Many teams get this backwards and spend a week debating a colour while rushing a data format that is stored for ten years."),
        ("h", "First principles"),
        ("f", d_first_principles),
        ("p", "Thinking from first principles means breaking a problem down to the facts you are sure of, and building the answer up from there, instead of copying what others do. Breaking it looks like adopting a famous company's design for a tiny user base. A small example: before choosing a queue, ask how many messages per second you really have. If the answer is ten, the facts point to something much simpler than the popular choice."),
        ("h", "The 80/20 rule"),
        ("f", d_pareto),
        ("p", "The 80/20 rule is a rough observation that a small part of the effort often produces most of the result. In design it means find the few requests, tables or features that carry most of the load or value, and do those well first. The numbers are not exact, and the idea is the point. Do not use it to excuse leaving out the hard but essential part, such as security or backups."),
        ("h", "Chesterton's fence"),
        ("f", d_fence),
        ("p", "Chesterton's fence is a story about a fence across a road. A reformer who sees no use for it wants it removed. A wiser person says to go and find out why it was built first, and then you may remove it. In software, odd code, old settings and strange rules often protect against a failure that you have not met yet. Look at the history, the notes and the owner before you delete."),
        ("p", "These habits sit alongside the Thinking frameworks page, found at /how-we-work/thinking-frameworks/, which covers first principles, 80/20 and others in more detail from the working side."),
        ("h", "All together"),
        ("t", ["Idea", "Ask yourself", "Warning sign"], [
            ("Trade-offs", "What are we giving up?", "Only benefits are listed"),
            ("One-way doors", "Can we undo this cheaply?", "A hard-to-undo choice made in one meeting"),
            ("First principles", "What are the facts here?", "We do it because someone else does"),
            ("80/20", "Which small part carries the value?", "Equal effort on everything"),
            ("Chesterton's fence", "Why does this exist?", "Deleting something nobody can explain"),
        ]),
        ("h", "Where they pull against each other"),
        ("l", [
            "First principles takes time. For a small, reversible choice, copying a proven pattern is the faster and wiser path.",
            "80/20 says skip the long tail, while Chesterton's fence says be careful about what looks unused. Remove something only after you know why it is there.",
            "Moving fast on two-way doors and slowly on one-way doors means you must first be honest about which kind each choice is.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Pick your last big design choice. What did you give up, and did you write it down?",
            "List three decisions in your project. Which are one-way doors?",
            "Find something odd in your code that you are tempted to delete. Who could tell you why it is there?",
        ]),
    ],
)

LADDER_PAGE = dict(
    slug="zero-to-hero",
    title="System design from zero to hero: the learning ladder",
    summary="An eight-rung path from why design matters to designing whole systems, with a small system to design at each rung and the pages on this site that teach it.",
    group="Why and the ladder",
    order=20,
    blocks=[
        ("p", "System design is easier when you climb it in order. Each rung adds one new question and one small system to design with it. You do not need to finish a rung perfectly before moving on, but each rung assumes you have met the one below. Interactive simulators, where you change a number and watch a design bend, are coming next. For now the ladder is read, draw and think."),
        ("f", d_ladder),
        ("h", "Rung 0: Why"),
        ("p", "What you learn: why design matters when AI writes the code, and how to approach a design problem step by step. The small system: none yet. Instead, take one app you use and draw its boxes on a page. Pages for this rung: Why system design matters more in the AI era, How to approach a design problem, and Estimation."),
        ("h", "Rung 1: One box"),
        ("p", "What you learn: keep a single program simple, and decide with trade-offs rather than a hunt for the best. The small system: a to-do list service in one process with one database. Pages for this rung: kiss-yagni-dry, why-software-gets-complex and trade-offs-and-thinking."),
        ("h", "Rung 2: Change"),
        ("p", "What you learn: how to arrange code so that change stays cheap, with clear edges between parts. The small system: the same to-do list, now with reminders and sharing added without a rewrite. Pages for this rung: separation-and-coupling, solid, inversion-and-abstraction and testing-thinking."),
        ("h", "Rung 3: Load"),
        ("p", "What you learn: what happens when many users arrive, and how to spread the work. The small system: a link shortener that must handle a thousand times more traffic. Pages for this rung: scalability, load-balancing, caching, queues, rate-limiting, performance-and-cost, plus the url-shortener design."),
        ("h", "Rung 4: Failure"),
        ("p", "What you learn: parts will fail, so limit how far a failure spreads, see it quickly and recover. The small system: a news feed that stays up when one part is down. Pages for this rung: reliability, blast-radius-and-failure, observability-and-automation, security-least-privilege, regression-and-ab, plus the news-feed design."),
        ("h", "Rung 5: Data"),
        ("p", "What you learn: how data is copied, split and kept in agreement, and what you give up for each. The small system: a key-value store across several machines. Pages for this rung: replication-sharding, consistency-cap, consistent-hashing, plus the key-value-store design."),
        ("h", "Rung 6: Many teams"),
        ("p", "What you learn: how a system is split so several teams can work in parallel, and how data is shared as a product. The small system: a shop split into services owned by separate teams. Pages for this rung: api-and-services, monolith-microservices-conway, data-mesh and data-products-and-contracts, plus the chat-system and rate-limiter-design designs."),
        ("h", "Rung 7: Hero"),
        ("p", "What you learn: put it all together on a large, open-ended problem, state your assumptions and defend your trade-offs. The small system: you choose, from the My designs. Pages for this rung: myyoutube, myuber, mykafka, myclaudecode, myknowledgegraph, myllmserver and myllm. The MyAnthropic map is myanthropic, a single picture of the layers a large AI company needs, with a note on which can be built by a small team."),
        ("h", "The ladder at a glance"),
        ("t", ["Rung", "New question", "Small system"], [
            ("0 Why", "Why design at all?", "Draw an app you use"),
            ("1 One box", "How do I keep it simple?", "To-do list, one process"),
            ("2 Change", "How do I keep change cheap?", "To-do list with reminders"),
            ("3 Load", "What if many users come?", "Link shortener at scale"),
            ("4 Failure", "What if a part breaks?", "News feed that stays up"),
            ("5 Data", "How do copies stay in agreement?", "Key-value store"),
            ("6 Many teams", "How do teams work in parallel?", "Shop split into services"),
            ("7 Hero", "Can I design a whole system?", "Pick a My design"),
        ]),
        ("h", "How to use the ladder"),
        ("l", [
            "At each rung, read the pages, then close them and draw the small system from memory.",
            "Write down at least one trade-off and one failure case for every drawing.",
            "Do not skip rungs 1 and 2. They look easy and they are what makes the later rungs make sense.",
            "If you already work in the field, test yourself at each rung and move up when the check yourself questions feel easy.",
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Which rung do you feel least sure of? What small system would you draw to test it?",
            "Pick one rung and name the one new question it adds.",
            "Why does rung 4 come after rung 3 and not before?",
        ]),
    ],
)

PAGES = [KISS_PAGE, COMPLEX_PAGE, TRADEOFF_PAGE, LADDER_PAGE]
