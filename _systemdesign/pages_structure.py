"""Group "Structure and change": separation, coupling, SOLID, inversion, abstraction, monolith vs microservices.

kit, figure and E are injected by principles.py before this file runs.
"""


def _b():
    return kit.box, kit.arrow, kit.text


# ---------------------------------------------------------------- page 1: separation and coupling

def d_sep():
    b, a, t = _b()
    d = t(220, 22, "mixed together", "tt", "middle") + t(740, 22, "separated", "tt", "middle")
    d += b(40, 40, 360, 150, "One big file", ["screen, rules, SQL, emails", "all in the same functions"], "bxs")
    d += b(520, 40, 220, 44, "Screen", [], "bx") + b(520, 100, 220, 44, "Business rules", [], "solid") + b(520, 160, 220, 44, "Data access", [], "bx")
    d += a(630, 86, 630, 98) + a(630, 146, 630, 158)
    d += t(220, 215, "change the screen, risk the rules", "sm", "middle") + t(630, 230, "change one layer, the others stay put", "sm", "middle")
    return figure(1000, 250, d, "Left: one box holding screen, rules and data code together. Right: three stacked boxes, each doing one job.",
                  "Separation of concerns: one job per part.")


def d_cross():
    b, a, t = _b()
    d = t(250, 22, "scattered", "tt", "middle") + t(750, 22, "kept at the edge", "tt", "middle")
    for i, x in enumerate((30, 190, 350)):
        d += b(x, 45, 140, 60, "Feature " + "ABC"[i], ["log, check, catch"], "bxs")
    d += t(250, 135, "the same four chores copied everywhere", "sm", "middle")
    d += b(520, 40, 460, 34, "Shared layer: log, check access, catch errors, read config", [], "bxm")
    for i, x in enumerate((540, 700, 860)):
        d += b(x, 100, 120, 56, "Feature " + "ABC"[i], ["rules only"], "solid") + a(x + 60, 76, x + 60, 98)
    d += t(750, 185, "features hold only business rules", "sm", "middle")
    return figure(1000, 205, d, "Left: three features each repeating logging, checks and error handling. Right: one shared layer above three features that hold only rules.",
                  "Cross-cutting concerns live in one shared place, not inside every feature.")


def d_coupling():
    b, a, t = _b()
    d = t(250, 22, "tight", "tt", "middle") + t(750, 22, "loose", "tt", "middle")
    d += b(40, 45, 160, 70, "Orders", ["reads Billing's", "private table"], "bxs") + b(300, 45, 160, 70, "Billing", ["table layout", "changes often"], "bxs")
    d += a(202, 80, 298, 80) + t(250, 150, "Billing changes, Orders breaks", "sm", "middle")
    d += b(520, 45, 130, 70, "Orders", [], "bx") + b(660, 55, 100, 50, "Contract", ["pay(order)"], "solid") + b(850, 45, 130, 70, "Billing", [], "bx")
    d += a(652, 80, 658, 80) + a(762, 80, 848, 80)
    d += t(750, 150, "Billing changes inside, Orders never notices", "sm", "middle")
    return figure(1000, 170, d, "Left: Orders reaching into Billing's private table. Right: Orders talking to Billing through a small contract.",
                  "Loose coupling: parts know each other's contract, not each other's insides.")


def d_cohesion():
    b, a, t = _b()
    d = t(250, 22, "low cohesion", "tt", "middle") + t(750, 22, "high cohesion", "tt", "middle")
    d += b(60, 40, 380, 130, "Utils", ["tax, send email, resize image,", "parse date, hash password"], "bxs")
    d += t(250, 195, "things that share only a folder", "sm", "middle")
    d += b(520, 40, 210, 130, "Invoice", ["total, tax, due date", "everything about invoices"], "solid")
    d += b(770, 40, 210, 130, "Email", ["templates, send, retry", "everything about email"], "solid")
    d += t(750, 195, "things that change for the same reason sit together", "sm", "middle")
    return figure(1000, 215, d, "Left: one Utils box holding unrelated chores. Right: an Invoice box and an Email box, each holding one topic.",
                  "Cohesion: what lives together belongs together.")


SEP = dict(
    slug="separation-and-coupling", group="Structure and change", order=10,
    title="Separation of concerns, cross-cutting concerns, coupling and cohesion",
    summary="Split a system so each part has one job, keep the chores that touch everything out of the business rules, and let parts depend on each other as little as possible.",
    blocks=[
        ("p", "A concern is one thing a system has to care about, such as showing a screen, applying a business rule, or saving data. When many concerns sit in the same place, every change risks breaking something unrelated. AI tools make this worse in a quiet way: they happily write one long function that does everything, and it works on the first day. The ideas on this page are how you keep a system changeable after the first day."),
        ("h", "Separation of concerns"),
        ("f", d_sep),
        ("p", "Separation of concerns means each part of the system deals with one kind of concern. The screen shows things, the business rules decide things, and the data layer stores things. Break it and a small change, like moving a button, can alter how a price is calculated, because both live in the same function."),
        ("p", "A tiny example: a function that reads a form, checks the discount rule, writes to the database and sends the email. To test the discount rule you now need a database and a mail server. Split it into four small parts and the rule can be tested alone."),
        ("h", "Cross-cutting concerns"),
        ("f", d_cross),
        ("p", "Some concerns do not belong to any one part. They cut across all of them: logging, security checks, error handling and configuration. Every feature needs them, so it is tempting to paste them into every feature. Then the business rules get buried under chores, and changing how you log means editing a hundred places."),
        ("p", "The usual fix is to put these chores at the edge or in one shared layer that every request passes through. The feature code asks for what it needs and does not do the chore itself. For example, a web request first passes through a shared step that checks who the caller is, writes a log line and catches errors. Only then does it reach the feature, which holds only business rules. Configuration is read once, in one place, and handed in."),
        ("h", "Loose coupling"),
        ("f", d_coupling),
        ("p", "Coupling is how much one part needs to know about another. Tight coupling means one part reaches into the insides of another, such as reading its private table. Then a change inside Billing breaks Orders, even though nobody meant to touch Orders. Loose coupling means the parts talk through a small, stable contract, and each can change inside without the other noticing."),
        ("p", "Loose coupling limits the blast radius of a change or a failure: the set of things that break when one thing breaks. It is not free. A contract takes effort to design and keep stable, and a call across a contract is a little slower than reaching in directly."),
        ("h", "Cohesion"),
        ("f", d_cohesion),
        ("p", "Cohesion is the other half of coupling. It asks whether the things inside one part belong together. A part with high cohesion has one clear topic, and its pieces tend to change for the same reason. A folder called Utils that holds unrelated chores has low cohesion: a change to tax rules and a change to image resizing both land in the same place, for different reasons."),
        ("p", "Aim for high cohesion inside parts and loose coupling between parts. They help each other: when related things sit together, fewer links need to cross between parts."),
        ("h", "At a glance"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Separation of concerns", "Can I change the screen without touching the rules?", "One function reads input, decides, saves and emails."),
            ("Cross-cutting concerns", "Is each chore done in one place?", "The same logging or access check is pasted into many features."),
            ("Loose coupling", "If this part changes inside, what else breaks?", "A part reads another part's private data."),
            ("Cohesion", "Do the things in this part change for the same reason?", "A catch-all folder named Utils or Helpers."),
        ]),
        ("h", "Where they pull against each other"),
        ("p", "Splitting more finely gives cleaner parts but more contracts to keep stable, and a reader must follow more hops to see what happens. Ten tiny parts for a small app is its own mess. Separate when two things change for different reasons or are owned by different people, not just because they can be separated. See the page on keeping things simple for the other side of this trade-off."),
        ("h", "Check yourself"),
        ("l", [
            "Pick one function in your code. How many different kinds of concern does it handle, and could a test run without a database?",
            "Where do you write logs and check permissions today? Is it one place or many?",
            "If you renamed a column in one table, how many parts would need to change?",
        ]),
    ],
)


# ---------------------------------------------------------------- page 2: SOLID

def d_srp():
    b, a, t = _b()
    d = t(250, 22, "many reasons to change", "tt", "middle") + t(750, 22, "one reason each", "tt", "middle")
    d += b(60, 40, 380, 90, "Report", ["format it, calculate it,", "save it, email it"], "bxs")
    d += t(250, 155, "four different people ask for changes", "sm", "middle")
    for i, (x, s) in enumerate(((520, "Calculate"), (640, "Format"), (760, "Save"), (880, "Email"))):
        d += b(x, 40, 100, 50, s, [], "solid")
    d += t(750, 125, "each part answers to one reason to change", "sm", "middle")
    return figure(1000, 175, d, "Left: one Report box doing four jobs. Right: four small boxes, one job each.",
                  "S: a part should have one reason to change.")


def d_ocp():
    b, a, t = _b()
    d = t(250, 22, "edit old code", "tt", "middle") + t(750, 22, "add new code", "tt", "middle")
    d += b(60, 40, 380, 100, "Price()", ["if kid ... if senior ...", "if student ... (edit again)"], "bxs")
    d += t(250, 165, "every new case reopens tested code", "sm", "middle")
    d += b(520, 40, 200, 60, "Price()", ["uses any Discount"], "solid")
    for i, (x, s) in enumerate(((760, "Kid"), (850, "Senior"), (940, "New"))):
        pass
    d += b(760, 30, 100, 36, "Kid", [], "bx") + b(760, 74, 100, 36, "Senior", [], "bx") + b(880, 52, 100, 36, "Student", [], "bxm")
    d += a(722, 70, 758, 48) + a(722, 80, 758, 90) + a(722, 75, 878, 72)
    d += t(750, 165, "a new case is a new piece, not an edit", "sm", "middle")
    return figure(1000, 185, d, "Left: a pricing function with a growing list of if statements. Right: pricing uses any discount piece, and a new discount is added beside the others.",
                  "O: add behaviour by adding code, not by editing working code.")


def d_lsp():
    b, a, t = _b()
    d = b(30, 40, 200, 56, "Bird", ["can fly()"], "bx")
    d += b(330, 20, 200, 44, "Sparrow", ["flies: ok"], "solid") + b(330, 84, 200, 44, "Penguin", ["fly() fails"], "bxs")
    d += a(232, 62, 328, 44) + a(232, 76, 328, 104)
    d += t(790, 50, "code that expects any Bird", "sm", "middle") + t(790, 72, "to fly is now surprised", "sm", "middle")
    d += t(790, 112, "fix: split into Bird and FlyingBird", "sm", "middle")
    return figure(1000, 150, d, "A Bird box with two children. Sparrow flies. Penguin cannot, so code that trusts every Bird to fly is surprised.",
                  "L: a substitute must behave like what it replaces.")


def d_isp():
    b, a, t = _b()
    d = t(250, 22, "one fat interface", "tt", "middle") + t(750, 22, "small interfaces", "tt", "middle")
    d += b(30, 40, 170, 120, "Machine", ["print, scan,", "fax, staple"], "bxs") + b(290, 40, 170, 90, "Simple printer", ["forced to fake", "scan and fax"], "bx")
    d += a(292, 85, 202, 85)
    d += b(520, 40, 130, 44, "Print", [], "solid") + b(520, 94, 130, 44, "Scan", [], "solid") + b(520, 148, 130, 44, "Fax", [], "solid")
    d += b(820, 40, 160, 56, "Simple printer", ["takes only Print"], "bx")
    d += a(652, 62, 818, 66)
    d += t(750, 220, "no one is made to depend on what they do not use", "sm", "middle")
    return figure(1000, 240, d, "Left: one big Machine interface forcing a simple printer to fake scan and fax. Right: separate Print, Scan and Fax interfaces; the printer takes only Print.",
                  "I: prefer several small interfaces to one large one.")


def d_dip():
    b, a, t = _b()
    d = t(250, 22, "depends on the detail", "tt", "middle") + t(750, 22, "depends on a promise", "tt", "middle")
    d += b(60, 45, 160, 56, "Checkout", [], "bx") + b(60, 140, 160, 56, "Vendor X API", [], "bxs") + a(140, 103, 140, 138)
    d += t(250, 225, "change vendor, rewrite Checkout", "sm", "middle")
    d += b(520, 45, 130, 56, "Checkout", [], "bx") + b(700, 45, 130, 56, "Pay promise", ["pay(order)"], "solid")
    d += b(660, 140, 120, 56, "Vendor X", [], "bxs") + b(800, 140, 120, 56, "Vendor Y", [], "bxm")
    d += a(652, 73, 698, 73) + a(740, 138, 760, 103) + a(860, 138, 800, 103)
    d += t(750, 225, "change vendor, write one new adapter", "sm", "middle")
    return figure(1000, 245, d, "Left: Checkout calls Vendor X directly. Right: Checkout calls a Pay promise, and Vendor X or Vendor Y plug in underneath.",
                  "D: depend on a promise, not on a particular detail.")


def d_demeter():
    b, a, t = _b()
    d = t(250, 22, "long reach", "tt", "middle") + t(750, 22, "ask a friend", "tt", "middle")
    d += b(30, 40, 90, 50, "You", [], "bx") + b(150, 40, 90, 50, "Order", [], "bxs") + b(270, 40, 90, 50, "Buyer", [], "bxs") + b(390, 40, 90, 50, "Address", [], "bxs")
    d += a(122, 65, 148, 65) + a(242, 65, 268, 65) + a(362, 65, 388, 65)
    d += t(250, 125, "order.buyer.address.city", "tx", "middle") + t(250, 148, "you know the whole chain", "sm", "middle")
    d += b(520, 40, 100, 50, "You", [], "bx") + b(700, 40, 100, 50, "Order", [], "solid")
    d += a(622, 65, 698, 65) + t(660, 105, "order.city()", "tx", "middle")
    d += t(750, 148, "Order knows how to find its own city", "sm", "middle")
    return figure(1000, 170, d, "Left: code reaching through Order, Buyer and Address to get a city. Right: code asking Order for its city directly.",
                  "Law of Demeter: talk to your neighbour, not your neighbour's neighbour.")


def d_comp():
    b, a, t = _b()
    d = t(250, 22, "inheritance", "tt", "middle") + t(750, 22, "composition", "tt", "middle")
    d += b(160, 36, 160, 40, "Animal", [], "bx") + b(40, 120, 140, 40, "Dog", [], "bxs") + b(300, 120, 140, 40, "RobotDog", [], "bxs")
    d += a(110, 118, 200, 78) + a(370, 118, 280, 78)
    d += t(250, 190, "deep family trees lock you in", "sm", "middle")
    d += b(560, 30, 200, 80, "RobotDog", ["has a Walk part", "has a Bark part"], "solid")
    d += b(820, 24, 140, 36, "Walk", [], "bx") + b(820, 72, 140, 36, "Bark", [], "bx")
    d += a(762, 60, 818, 42) + a(762, 80, 818, 88)
    d += t(750, 190, "snap parts together, swap one later", "sm", "middle")
    return figure(1000, 210, d, "Left: a family tree where Dog and RobotDog both inherit from Animal. Right: a RobotDog built from separate Walk and Bark parts.",
                  "Prefer building from parts over inheriting from parents.")


SOLID = dict(
    slug="solid", group="Structure and change", order=20,
    title="SOLID, the Law of Demeter and composition over inheritance",
    summary="Five habits for shaping parts so they can change safely, plus two rules of thumb about how parts should reach each other.",
    blocks=[
        ("p", "SOLID is a set of five habits, one per letter, for building parts that can change without breaking their neighbours. They were written down for object-oriented code, but the ideas apply to services and modules as well. They matter more when AI writes the code, because an assistant will cheerfully extend a messy part again and again, and each extension makes the next change harder."),
        ("h", "S: Single Responsibility (one reason to change)"),
        ("f", d_srp),
        ("p", "A part should have one reason to change. If a Report both calculates figures and sends emails, then the finance team and the mail team both ask for changes to the same file, and each change risks the other. The sign you broke it is a part whose description needs the word and several times."),
        ("h", "O: Open for extension, closed for modification"),
        ("f", d_ocp),
        ("p", "You should be able to add a new behaviour without editing code that already works. A price calculator with a growing list of if statements must be reopened and retested for every new discount. If it instead uses any Discount piece, a new discount is a new piece next to the others. The risk of this habit is guessing wrongly about what will vary and building hooks nobody uses."),
        ("h", "L: Liskov substitution (a substitute behaves like the original)"),
        ("f", d_lsp),
        ("p", "If code works with one kind of thing, it should work with any replacement for that thing, without surprises. If a Bird promises to fly and a Penguin is allowed to be a Bird, code that tells every Bird to fly will fail on penguins. The fix is usually to make the promise smaller or to split the family so each promise is true."),
        ("h", "I: Interface segregation (small interfaces)"),
        ("f", d_isp),
        ("p", "Do not force a part to depend on things it does not use. A big Machine interface with print, scan, fax and staple forces a simple printer to pretend it can scan. Give each ability its own small interface, and each part takes only the ones it needs."),
        ("h", "D: Dependency inversion (depend on a promise)"),
        ("f", d_dip),
        ("p", "Important code should not depend on a particular vendor or tool directly. It should depend on a small promise, and the vendor fits under that promise. Then swapping vendors means writing one new adapter instead of rewriting the code that uses it. The next page on inversion and abstraction covers this in more depth."),
        ("h", "Law of Demeter (talk to your neighbour only)"),
        ("f", d_demeter),
        ("p", "A part should talk to its direct neighbours, not reach through them to their neighbours. Code that writes order.buyer.address.city knows how three different things are built, so a change to any of them breaks it. Ask the Order for its city instead, and let the Order decide how to find it. The cost is a few small forwarding methods, so do not follow the rule into silly extremes."),
        ("h", "Composition over inheritance"),
        ("f", d_comp),
        ("p", "Inheritance means a child type takes on everything from a parent type. It is quick at first, but deep family trees lock you in: a RobotDog that inherits from Animal also inherits eating and sleeping it never needs. Composition builds a thing from separate parts it has, such as a Walk part and a Bark part. You can swap or add a part later without disturbing the others."),
        ("h", "At a glance"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Single Responsibility", "How many different people could ask me to change this part?", "The description needs the word and several times."),
            ("Open and closed", "Can I add a new case without editing old code?", "A long chain of if statements that grows with each new case."),
            ("Liskov substitution", "Can any replacement go in without surprises?", "A child that refuses or breaks what the parent promises."),
            ("Interface segregation", "Does every user of this interface need all of it?", "Methods that are empty or throw not supported."),
            ("Dependency inversion", "Could I swap this vendor in one place?", "A vendor name appears all through the business code."),
            ("Law of Demeter", "How many dots long is my chain of calls?", "a.b.c.d.e in the middle of business logic."),
            ("Composition over inheritance", "Am I inheriting only to reuse a few lines?", "A family tree three or more levels deep."),
        ]),
        ("h", "Where they pull against each other"),
        ("p", "Each rule adds small parts and indirection. Followed strictly on a small program, they produce a maze of tiny classes for a problem that needed one function. The rules are a response to pain: use them when a part keeps changing for several reasons, not before. The page on keeping things simple makes the case for waiting."),
        ("h", "Check yourself"),
        ("l", [
            "Pick your biggest file. List the different reasons someone would change it. Is it more than one?",
            "Where is the last place you added an if statement for a new case? What would have let you add a piece instead?",
            "Find a long chain of dots in your code. Who would you ask instead?",
        ]),
    ],
)


# ---------------------------------------------------------------- page 3: inversion and abstraction

def d_ioc():
    b, a, t = _b()
    d = t(250, 22, "you call the library", "tt", "middle") + t(750, 22, "the framework calls you", "tt", "middle")
    d += b(40, 50, 180, 60, "Your code", ["decides the flow"], "solid") + b(300, 50, 160, 60, "Library", ["a helper"], "bx")
    d += a(222, 80, 298, 80)
    d += t(250, 140, "your code is in charge", "sm", "middle")
    d += b(520, 50, 180, 60, "Framework", ["owns the flow"], "bx") + b(800, 50, 180, 60, "Your code", ["a plug-in piece"], "solid")
    d += a(702, 80, 798, 80)
    d += t(750, 140, "you hand over control, the framework decides when to call you", "sm", "middle")
    return figure(1000, 160, d, "Left: your code calls a library. Right: a framework owns the flow and calls your code.",
                  "Inversion of control: who decides when your code runs.")


def d_di():
    b, a, t = _b()
    d = t(250, 22, "builds its own", "tt", "middle") + t(750, 22, "is handed one", "tt", "middle")
    d += b(40, 45, 200, 80, "Checkout", ["creates Vendor X", "inside itself"], "bxs")
    d += t(250, 155, "hard to test, hard to swap", "sm", "middle")
    d += b(520, 100, 200, 56, "Checkout", ["takes a Payer"], "solid")
    d += b(520, 30, 100, 40, "Real", [], "bx") + b(640, 30, 100, 40, "Fake", [], "bxm")
    d += a(570, 72, 600, 98) + a(690, 72, 650, 98)
    d += t(850, 120, "whoever builds Checkout", "sm", "middle") + t(850, 140, "chooses which Payer", "sm", "middle")
    return figure(1000, 180, d, "Left: Checkout creates its own Vendor X inside. Right: Checkout is handed a Payer from outside, either a real one or a fake for tests.",
                  "Dependency injection: a part is handed what it needs.")


def d_abs():
    b, a, t = _b()
    d = b(30, 40, 220, 70, "Send message", ["to this person"], "solid")
    d += b(340, 20, 160, 36, "Email", [], "bx") + b(340, 66, 160, 36, "SMS", [], "bx") + b(340, 112, 160, 36, "Chat app", [], "bx")
    d += a(252, 66, 338, 40) + a(252, 76, 338, 84) + a(252, 90, 338, 128)
    d += t(750, 60, "the caller says what it wants", "sm", "middle") + t(750, 84, "and not how it is done", "sm", "middle")
    d += t(750, 120, "details hide behind one simple name", "sm", "middle")
    return figure(1000, 165, d, "One Send message box in front of Email, SMS and Chat app boxes. The caller sees only the simple name.",
                  "Abstraction: show the idea, hide the detail.")


def d_ports():
    b, a, t = _b()
    d = b(380, 30, 240, 120, "The core", ["business rules", "knows nothing of vendors"], "solid")
    d += b(190, 70, 120, 40, "Port: Pay", [], "bxm") + b(690, 70, 130, 40, "Port: Store", [], "bxm")
    d += a(312, 90, 378, 90) + a(622, 90, 688, 90)
    d += b(20, 20, 130, 36, "Adapter: X", [], "bxs") + b(20, 70, 130, 36, "Adapter: Y", [], "bxs") + b(20, 120, 130, 36, "Test fake", [], "bx")
    d += a(152, 38, 188, 82) + a(152, 88, 188, 90) + a(152, 138, 188, 98)
    d += b(850, 20, 130, 36, "Adapter: SQL", [], "bxs") + b(850, 70, 130, 36, "Adapter: files", [], "bxs") + b(850, 120, 130, 36, "Test memory", [], "bx")
    d += a(848, 38, 822, 82) + a(848, 88, 822, 90) + a(848, 138, 822, 98)
    d += t(500, 190, "a port is the promise the core defines; an adapter is the plug that fits a vendor to it", "sm", "middle")
    return figure(1000, 210, d, "A core in the middle with a Pay port on the left and a Store port on the right. Vendor adapters and test fakes plug into each port.",
                  "Ports and adapters: swap a vendor by swapping the plug.")


def d_overabs():
    b, a, t = _b()
    d = t(250, 22, "too little", "tt", "middle") + t(750, 22, "too much", "tt", "middle")
    d += b(40, 35, 160, 76, "Checkout", ["vendor calls", "everywhere"], "bxs") + b(300, 45, 150, 56, "Vendor X", [], "bxs") + a(202, 73, 298, 73)
    d += t(250, 130, "swap = hunt through the code", "sm", "middle")
    xs = (520, 612, 704, 796, 888)
    labs = ("Call", "Factory", "Manager", "Wrapper", "Vendor")
    for i, (x, s) in enumerate(zip(xs, labs)):
        d += b(x, 45, 80, 50, s, [], "bxm" if i < 4 else "bxs")
        if i:
            d += a(x - 11, 70, x - 1, 70)
    d += t(750, 130, "five hops to do one thing; no second vendor ever came", "sm", "middle")
    return figure(1000, 150, d, "Left: Checkout calling a vendor directly from many places. Right: a chain of five layers between the call and the vendor.",
                  "Abstraction has a price, and so does skipping it.")


INV = dict(
    slug="inversion-and-abstraction", group="Structure and change", order=30,
    title="Inversion of control, dependency injection and abstraction",
    summary="Who decides when code runs, how a part gets what it needs, how to hide a vendor behind a promise, and when hiding too much costs more than it saves.",
    blocks=[
        ("p", "Systems last longer than the tools they are built on. Vendors change, prices change, and a better library appears. The ideas here keep the important part of a system, your rules, from being tied to any one tool. This is also the safest way to use AI-written code: let it write adapters to vendors, while the core stays yours."),
        ("h", "Inversion of control"),
        ("f", d_ioc),
        ("p", "Normally your code is in charge: it decides the steps and calls a library when it needs help. Inversion of control flips this. You write small pieces, and a framework owns the flow and calls your pieces at the right time. A web framework works this way: you write what happens for one URL, and the framework decides when a request arrives and calls you."),
        ("p", "The gain is that the framework handles the repeated plumbing. The cost is that you no longer see the whole flow in your own code, so when something goes wrong you must understand how the framework calls you."),
        ("h", "Dependency injection"),
        ("f", d_di),
        ("p", "A dependency is something a part needs in order to work, such as a payment service or a database. If the part builds its own, it is welded to that choice and cannot be tested without the real thing. Dependency injection means the part is handed what it needs from outside. In production it is handed the real payer, in a test it is handed a fake one that answers instantly and costs nothing."),
        ("p", "A tiny example with a table-driven test: list rows such as card declined, vendor timeout, and success, hand Checkout a fake payer that returns each answer in turn, and check the outcome in each row. This is only easy because the payer was handed in."),
        ("h", "Abstraction"),
        ("f", d_abs),
        ("p", "Abstraction means showing the idea and hiding the detail. The caller says send a message to this person. It does not care whether that goes by email, text or a chat app. A good abstraction lets people use a thing without learning how it works, and lets the inside change without the outside noticing."),
        ("h", "Ports and adapters: swapping a vendor"),
        ("f", d_ports),
        ("p", "Put the first three ideas together and you get ports and adapters, also called hexagonal architecture. The core of the system defines the promises it needs, such as pay an order or store a record. Each promise is a port. For every real vendor you write an adapter, a thin piece that fits the vendor to the port. Swapping vendors means writing a new adapter and nothing else changes. Tests plug in a fake adapter."),
        ("p", "For example, a system stores documents through a Store port. Today the adapter writes to a cloud bucket. Next year the company moves clouds, so only the adapter is rewritten, and the business rules are untouched. This is the same point as the dependency inversion letter on the SOLID page."),
        ("h", "The cost of too much abstraction"),
        ("f", d_overabs),
        ("p", "Abstraction is not free. Every layer is one more thing to read, name and keep in step with the real thing. A chain of five layers between the call and the vendor, built for a second vendor that never came, makes every bug harder to find and every change slower. Wrapping a vendor so tightly that you cannot use its best features also means you pay for a tool and use only a corner of it."),
        ("p", "A useful rule: abstract at the places where change is likely or where a vendor is expensive to leave, such as storage, payments and model providers. Leave the rest direct, and add the layer when the second case actually appears. Duplication is cheaper than the wrong abstraction."),
        ("h", "At a glance"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Inversion of control", "Do I know who calls my code and when?", "Surprise behaviour you cannot trace to any line you wrote."),
            ("Dependency injection", "Can I run this part in a test without the real vendor?", "Parts that build their own database or API client inside."),
            ("Abstraction", "Does the caller need to know how this works?", "Callers that depend on details of the inside."),
            ("Ports and adapters", "What would it take to change this vendor?", "A vendor name that appears across the business code."),
            ("Too much abstraction", "Is anyone using the flexibility I paid for?", "Layers that only forward calls to the next layer."),
        ]),
        ("h", "Where they pull against each other"),
        ("p", "Abstraction buys freedom to change and costs simplicity today. If you are unsure, start direct, keep the vendor calls in one small place, and add a port when a second implementation or a test needs it. See the page on keeping things simple, and the page on separation and coupling for the reasons parts should depend on contracts."),
        ("h", "Check yourself"),
        ("l", [
            "Name one vendor your system depends on. How many files would change if it were replaced?",
            "Can you test your most important rule without a network or a database?",
            "Find a layer that only passes calls through. What would break if you removed it?",
        ]),
    ],
)


# ---------------------------------------------------------------- page 4: monolith, microservices, Conway

def d_mono():
    b, a, t = _b()
    d = t(250, 22, "monolith", "tt", "middle") + t(750, 22, "microservices", "tt", "middle")
    d += b(40, 40, 420, 120, "", [], "bxm") + t(250, 66, "one program, one deployment", "sm", "middle")
    for i, (x, s) in enumerate(((60, "Users"), (190, "Orders"), (320, "Billing"))):
        d += b(x, 95, 110, 50, s, [], "solid")
    d += t(250, 185, "one thing to run; calls are plain function calls", "sm", "middle")
    for i, (x, y, s) in enumerate(((520, 40, "Users"), (660, 40, "Orders"), (800, 40, "Billing"), (590, 120, "Search"), (730, 120, "Email"))):
        d += b(x, y, 110, 50, s, [], "bx")
    d += a(632, 66, 658, 66) + a(772, 66, 798, 66) + a(700, 92, 650, 118) + a(780, 92, 780, 118)
    d += t(750, 205, "many things to run; calls cross a network", "sm", "middle")
    return figure(1000, 225, d, "Left: Users, Orders and Billing inside one program. Right: five separate services talking over a network.",
                  "Same features, packaged one way or the other.")


def d_conway():
    b, a, t = _b()
    d = t(250, 22, "the teams", "tt", "middle") + t(750, 22, "the software", "tt", "middle")
    d += b(40, 40, 130, 56, "Team Web", [], "bx") + b(200, 40, 130, 56, "Team Data", [], "bx") + b(360, 40, 100, 56, "Team Pay", [], "bx")
    d += t(250, 125, "three teams that barely talk", "sm", "middle")
    d += b(520, 40, 130, 56, "Web part", [], "solid") + b(690, 40, 130, 56, "Data part", [], "solid") + b(860, 40, 110, 56, "Pay part", [], "solid")
    d += t(750, 125, "three parts with hard seams between them", "sm", "middle")
    d += t(500, 165, "a system tends to copy the communication lines of the group that builds it", "sm", "middle")
    return figure(1000, 185, d, "Three teams on the left map to three software parts on the right with seams in the same places.",
                  "Conway's Law: the software mirrors the organisation.")


def d_strangler():
    b, a, t = _b()
    d = t(110, 22, "start", "tt", "middle") + t(390, 22, "middle", "tt", "middle") + t(680, 22, "end", "tt", "middle")
    d += b(30, 40, 160, 90, "Old system", ["all traffic"], "bxs")
    d += b(250, 40, 80, 90, "Old", ["still most"], "bxs") + b(340, 40, 90, 90, "New", ["a slice"], "solid")
    d += b(570, 40, 220, 90, "New system", ["old one switched off"], "solid")
    d += b(850, 40, 130, 90, "Facade", ["a front door"], "bxm")
    d += t(500, 165, "a front door sends one slice at a time to the new part, until the old one has nothing left", "sm", "middle")
    return figure(1000, 190, d, "Three stages: an old system takes all traffic, then an old and a new part share it, then only the new system remains. A front door sits ahead of both.",
                  "Strangler fig: replace a system one slice at a time.")


MONO = dict(
    slug="monolith-microservices-conway", group="Structure and change", order=40,
    title="Monolith or microservices, Conway's Law and the strangler fig",
    summary="Start as a well-structured monolith and split only when a team or a scaling reason forces it. How to know, and how to leave an old system gradually.",
    blocks=[
        ("p", "Recommendation: start as a well-structured monolith, one program with clear internal parts, and split into services only when a team reason or a scaling reason forces it. The split is easy to do later if the parts inside were kept separate. It is hard to undo if you split too early. This page explains why, and how to move when the time comes."),
        ("h", "Monolith or microservices"),
        ("f", d_mono),
        ("p", "A monolith is one program that is built and run as a single unit. Its parts call each other as ordinary function calls, which are fast and cannot half fail. Microservices split the same features into many small programs, each run and released on its own. They talk to each other over a network, so calls can be slow, can fail, and can arrive twice."),
        ("t", ["", "Monolith", "Microservices"], [
            ("Running it", "One thing to deploy and watch.", "Many things to deploy, watch and keep compatible."),
            ("Speed of a call", "Plain function call.", "Network call, slower and able to fail."),
            ("Data", "One database, easy joins.", "Each service owns its data; no easy joins."),
            ("Scaling", "Scale the whole thing together.", "Scale only the busy part."),
            ("Teams", "Everyone shares one codebase and release.", "Teams release on their own timetable."),
            ("Failure", "A bug can take everything down.", "Failures can be contained, but more things can fail."),
        ]),
        ("p", "Microservices pay off when many teams need to release independently, or when one part needs to scale very differently from the rest. They cost a lot in tooling, monitoring and failure handling. A small team that splits early takes on all this cost with none of the benefit. A well-structured monolith, split into modules that talk through clear contracts, keeps the option open. See the page on APIs, microservices and monoliths for the building-block view of the same choice, and the reliability page for what network calls bring."),
        ("h", "Conway's Law"),
        ("f", d_conway),
        ("p", "Conway's Law is the observation that a system tends to copy the way the group building it communicates. Three teams that barely talk will produce three parts with hard seams between them. Two teams that talk constantly will produce parts that are tightly tangled together."),
        ("p", "This means the shape of your teams is a design choice. If you want a payment part that stands alone, give it a team that owns it end to end. If the teams are arranged by technology, such as one for screens and one for databases, every feature will need both and will be slow. Some people reverse the law on purpose: decide the software shape you want first, then arrange the teams to match."),
        ("h", "Strangler fig"),
        ("f", d_strangler),
        ("p", "When you must leave an old system, a full rewrite is risky: it takes long, delivers nothing until the end and often misses things the old system quietly did. The strangler fig approach, named after a vine that slowly grows around a tree, replaces it one slice at a time. Put a front door, often called a facade, in front. Send one small slice, such as just the search feature, to a new part. When that works, move the next slice. At the end, the old system has no traffic and is switched off."),
        ("p", "The cost is that for a long time you run both systems and keep them in step, and the front door becomes a part you own. The gain is that every step is small, can be undone, and delivers value as it goes."),
        ("h", "At a glance"),
        ("t", ["Principle", "Ask yourself", "Warning sign"], [
            ("Start as a monolith", "Do I have a team or a scaling reason to split yet?", "Many services for a team of three."),
            ("Microservices", "Can each service be released and fail on its own?", "Services that must always be deployed together."),
            ("Conway's Law", "Do my team lines match the parts I want?", "Every feature needs three teams to agree."),
            ("Strangler fig", "Can I move one slice and undo it?", "A rewrite plan with nothing to ship for a year."),
        ]),
        ("h", "Where they pull against each other"),
        ("p", "A monolith is simpler to run but couples teams together as it grows. Microservices free teams but add the failures of a network. Neither is the best answer; each fits a stage. Choose the simpler one now, and keep the internal parts clean so the later move is a matter of cutting along lines that already exist."),
        ("h", "Check yourself"),
        ("l", [
            "What specific reason, a team or a scaling need, would make you split your system today? If you cannot name one, what does that tell you?",
            "Look at your team chart. Do the teams line up with the parts of the software you wish you had?",
            "Pick an old part of your system. What is the smallest slice you could move behind a front door first?",
        ]),
    ],
)

PAGES = [SEP, SOLID, INV, MONO]
