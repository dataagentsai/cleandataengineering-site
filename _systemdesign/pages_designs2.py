"""The My series, part 2: worked designs for a coding agent, a knowledge graph, a model server and a model."""

GROUP = "The My series: worked designs"


# ================================================================ MyClaudeCode

def c_loop():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 40, 170, 70, "Model", ["reads context,", "picks next step"], "solid")
    d += b(280, 40, 170, 70, "Tool call", ["name + arguments"], "bx")
    d += b(530, 40, 170, 70, "Tool runs", ["read, edit, run"], "bx")
    d += b(780, 40, 190, 70, "Result", ["text added to context"], "bxs")
    d += a(202, 75, 278, 75) + a(452, 75, 528, 75) + a(702, 75, 778, 75)
    d += a(875, 112, 875, 150) + a(875, 150, 115, 150) + a(115, 150, 115, 112)
    d += t(500, 175, "repeat until the model answers in words instead of calling a tool, or a limit stops it", "sm", "middle")
    return figure(1000, 195, d, "Loop: the model picks a tool call, the tool runs, the result goes back into context, and the model decides again.",
                  "The whole agent is a loop. Everything else is what we put around it.")


def c_tools():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(380, 20, 240, 60, "Project folder", ["code, tests, config"], "bxs")
    for x, n, s in [(30, "Read", "open a file"), (270, "Search", "find text, names"), (510, "Edit", "change exact text"), (750, "Run", "tests, commands")]:
        d += b(x, 150, 220, 64, n, [s], "bx") + a(x + 110, 148, 500, 82)
    d += t(140, 240, "safe: changes nothing", "sm", "middle") + t(380, 240, "safe: changes nothing", "sm", "middle")
    d += t(620, 240, "changes files", "sm", "middle") + t(860, 240, "can change anything", "sm", "middle")
    return figure(1000, 260, d, "Four tools around a project folder: read, search, edit, run. Read and search are safe; edit and run change things.",
                  "Four small tools are enough. Two only look. Two can do damage.")


def c_context():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(150, 24, "what fits in one call", "tt", "middle")
    d += b(30, 40, 240, 40, "Rules and tool list", [], "solid")
    d += b(30, 84, 240, 40, "The task", [], "solid")
    d += b(30, 128, 240, 60, "Files read so far", ["biggest, grows fast"], "bxs")
    d += b(30, 192, 240, 60, "Past results", ["old output, can shrink"], "bxs")
    d += b(30, 256, 240, 40, "Room for the answer", [], "bxm")
    d += t(640, 24, "what we do about it", "tt", "middle")
    d += b(380, 50, 520, 50, "Read parts of files, not whole files", [], "bx")
    d += b(380, 110, 520, 50, "Cut long command output to the first and last lines", [], "bx")
    d += b(380, 170, 520, 50, "Summarise old turns when nearly full", [], "bx")
    d += b(380, 230, 520, 50, "Keep rules short and always at the top", [], "bx")
    d += a(272, 150, 378, 150)
    return figure(1000, 320, d, "A stack showing the parts of one model call, and four ways to keep it from filling up.",
                  "The context is a small desk. Choose what is on it every turn.")


def c_gate():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 90, 170, 70, "Proposed action", ["edit file, run command"], "bx")
    d += b(250, 90, 170, 70, "Check", ["rules, not the model"], "solid")
    d += a(192, 125, 248, 125)
    d += b(520, 20, 200, 56, "Allow", ["read, search, tests"], "bx") + a(422, 105, 518, 55)
    d += b(520, 100, 200, 56, "Ask a person", ["delete, install, push"], "bxs") + a(422, 125, 518, 128)
    d += b(520, 180, 200, 56, "Refuse", ["outside the folder"], "bxm") + a(422, 145, 518, 200)
    d += b(800, 60, 180, 70, "Run the tests", ["the real check"], "bx") + a(722, 48, 798, 90)
    d += a(722, 128, 798, 110)
    d += t(890, 160, "pass: done", "sm", "middle") + t(890, 178, "fail: result goes back", "sm", "middle")
    return figure(1000, 255, d, "Each proposed action passes a rule check that allows, asks a person, or refuses. Allowed actions end in a test run.",
                  "Checks sit before risky actions. Tests sit after the change.")


def c_fail():
    b, a, t = kit.box, kit.arrow, kit.text
    rows = [("Loops", "same call again and again", "stop after N repeats"),
            ("Wrong edit", "text not found, or wrong place", "edit fails if no exact match"),
            ("Runaway cost", "hundreds of calls", "cap calls and tokens"),
            ("Fake success", "says done, tests fail", "trust the test run, not the claim")]
    d = t(130, 22, "what goes wrong", "tt", "middle") + t(465, 22, "what it looks like", "tt", "middle") + t(835, 22, "the guard", "tt", "middle")
    for i, (n, s, g) in enumerate(rows):
        y = 40 + i * 70
        d += b(30, y, 200, 54, n, [], "bxs") + b(290, y, 350, 54, s, [], "bx") + b(690, y, 290, 54, g, [], "solid")
        d += a(232, y + 27, 288, y + 27) + a(642, y + 27, 688, y + 27)
    return figure(1000, 330, d, "Four failure cases with how each looks and the guard against it.",
                  "Every failure has a cheap guard. Build the guards first.")


P1 = dict(
    slug="myclaudecode", group=GROUP, order=40,
    title="MyClaudeCode: a small coding agent",
    summary="A coding agent is a loop around a model and a few tools; the design is in the limits, the checks and the context.",
    blocks=[
        ("p", "A coding agent is a program that reads your project, makes changes and runs your tests, with a language model deciding each next step. It looks like magic from outside. Inside it is a short loop and a handful of tools, and almost all of the engineering goes into keeping that loop safe, affordable and pointed at the right thing. This page designs a small one from zero. For the wider picture of harnesses around agents, see the Agent harness course at /learn/agent-harness/."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Given a task in plain words, such as fix this failing test, the agent changes files in one project folder until the tests pass.",
            "It must not touch anything outside the folder, delete things, or send anything over the network without asking a person.",
            "It must stop on its own: when done, when stuck, or when it has spent its budget.",
            "Out of scope: running many agents at once, working on several repositories, a graphical editor, and training the model itself.",
        ]),
        ("h", "The estimate"),
        ("p", "A model has a context window, which is the most text it can read in one call, measured in tokens. A token is a small piece of a word; a line of code is about 10 to 15 tokens. Windows are often tens of thousands to a few hundred thousand tokens. A small fix may take 10 to 30 calls. A larger one may take 100 or more. Each call sends the whole context again, so if the context averages 50,000 tokens and the task takes 40 calls, the agent reads about 2 million tokens in total, even though the project itself is small. Providers often charge less for text they have just seen, which is why keeping the start of the context stable saves money. See the estimation page for the habit of doing this sum first."),
        ("h", "The simple version: one loop"),
        ("f", c_loop),
        ("p", "Send the model the task and a list of tools it may call. If the model answers with a tool call, run it, add the result to the conversation, and ask again. If it answers in plain words, the loop ends. That is the whole design. Everything below is about what can go wrong with it."),
        ("h", "The tools: read, search, edit, run"),
        ("f", c_tools),
        ("p", "Read opens a file or a range of lines. Search finds text or names across the folder. Edit replaces an exact piece of text with new text, and fails loudly if the old text is not found exactly once; that one rule prevents most wrong edits. Run starts a command such as the test suite and returns its output. Keep the list small. Each tool you add costs tokens in every call and gives the model one more way to choose badly."),
        ("h", "The hard part one: the context budget"),
        ("f", c_context),
        ("p", "Every call has a fixed desk. The rules and tools take a fixed share. The task is small. Files and past results grow every turn, and they are what fills the desk. A good agent reads only the lines it needs, cuts long output, and summarises old turns when space runs low. The cost of summarising is that detail is lost, so keep exact things such as file names and error messages, and drop the chatter."),
        ("h", "The hard part two: permissions and the real check"),
        ("f", c_gate),
        ("p", "Do not ask the model whether an action is safe. Use plain rules in ordinary code. Reading and searching inside the folder is allowed. Editing inside the folder is allowed, perhaps with a log. Deleting, installing packages, using the network and anything outside the folder needs a person to say yes, or is refused outright. After a change, run the tests. A passing test run is the only evidence of success the agent should accept; the model saying it is done is not evidence."),
        ("h", "Failure: what breaks first"),
        ("f", c_fail),
        ("p", "The first thing to break is usually a loop: the model tries the same failing command again and again, and each try costs a full context. Count repeats and stop. The second is a wrong edit, which the exact match rule catches. The third is cost. Set a ceiling on calls, on tokens and on minutes, and tell the person when it is hit rather than quietly stopping. The reliability page covers timeouts and retries that apply here too."),
        ("h", "Cost"),
        ("p", "Cost is the number of calls multiplied by the size of each context. The levers are fewer calls, a smaller context, a cheaper model for easy steps such as search, and keeping the front of the context identical between calls so cached text is cheaper. Measure tokens per finished task and watch it as a number over time; a rising number means the agent is getting lost."),
        ("h", "Trade-offs"),
        ("t", ["Choice", "Gain", "Give up"], [
            ["Ask a person often", "Safe", "Slow, and people start clicking yes without reading"],
            ["Allow many things automatically", "Fast", "One bad command can do real harm"],
            ["Summarise old turns", "Longer tasks fit", "Lost detail, repeated mistakes"],
            ["Few tools", "Cheap and predictable", "Some jobs take more steps"],
            ["Strict exact-match edits", "Few silent errors", "More failed edits to retry"],
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Why does the agent trust a test run more than the model saying it is finished?",
            "Name two things that fill the context fastest, and one way to shrink each.",
            "Your agent keeps running the same command. Which limit should have stopped it, and what should the person see?",
        ]),
    ],
)


# ================================================================ MyKnowledgeGraph

def k_model():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(40, 40, 170, 60, "Service: billing", ["entity type: service"], "bx")
    d += b(400, 40, 190, 60, "Table: invoices", ["entity type: table"], "bx")
    d += b(790, 40, 190, 60, "Document: runbook", ["entity type: doc"], "bx")
    d += b(400, 180, 190, 60, "Column: amount", ["entity type: column"], "bxs")
    d += a(212, 70, 398, 70) + t(305, 62, "reads", "sm", "middle")
    d += a(790, 70, 592, 70) + t(690, 62, "describes", "sm", "middle")
    d += a(495, 102, 495, 178) + t(540, 145, "has column", "sm", "start")
    d += t(500, 275, "an entity is a thing with a name; a relation is a labelled arrow between two things", "sm", "middle")
    return figure(1000, 295, d, "Boxes for a service, a table, a document and a column, joined by labelled arrows reads, describes and has column.",
                  "Things and the labelled links between them.")


def k_ingest():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 20, 170, 56, "Code", ["imports, calls"], "bx")
    d += b(20, 100, 170, 56, "Tables", ["schemas, lineage"], "bx")
    d += b(20, 180, 170, 56, "Documents", ["pages, tickets"], "bx")
    d += b(280, 90, 190, 70, "Extractors", ["one per source"], "solid")
    d += b(560, 90, 190, 70, "Resolve", ["same thing? merge"], "bxs")
    d += b(830, 90, 150, 70, "Store", ["nodes, edges"], "bx")
    for y in (48, 128, 208):
        d += a(192, y, 278, 125)
    d += a(472, 125, 558, 125) + a(752, 125, 828, 125)
    d += t(500, 275, "code and tables give exact facts; documents give loose facts that need a person or model to read", "sm", "middle")
    return figure(1000, 295, d, "Code, tables and documents feed extractors, then entity resolution, then a store of nodes and edges.",
                  "Many sources, one pipeline, one store.")


def k_resolve():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(30, 20, 220, 50, "billing-svc", ["found in code"], "bx")
    d += b(30, 90, 220, 50, "Billing Service", ["found in a wiki page"], "bx")
    d += b(30, 160, 220, 50, "billing_service", ["found in a table owner field"], "bx")
    for y in (45, 115, 185):
        d += a(252, y, 398, 115)
    d += b(400, 85, 210, 60, "Match rules", ["name, owner, link"], "solid")
    d += a(612, 115, 718, 115)
    d += b(720, 70, 260, 90, "One node: billing", ["aliases: three names", "sources: three"], "bxs")
    d += t(500, 245, "wrongly merging two things is worse than leaving them apart: keep the alias list so a merge can be undone", "sm", "middle")
    return figure(1000, 265, d, "Three spellings of one service from three sources are matched by rules into a single node that keeps its aliases.",
                  "Entity resolution: many names, one thing.")


def k_answer():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 60, 170, 60, "Question", ["who reads invoices?"], "bx")
    d += b(250, 60, 170, 60, "Find start", ["match names"], "bx")
    d += b(480, 60, 170, 60, "Walk graph", ["follow edges"], "solid")
    d += b(710, 60, 270, 60, "Answer with sources", ["each fact has a link"], "bxs")
    d += a(192, 90, 248, 90) + a(422, 90, 478, 90) + a(652, 90, 708, 90)
    d += b(480, 170, 170, 56, "Model writes", ["only from facts"], "bxm") + a(565, 122, 565, 168) + a(652, 198, 780, 122)
    d += t(500, 265, "the model words the answer, but every sentence must point to an edge and its source; no source, no claim", "sm", "middle")
    return figure(1000, 285, d, "A question finds a starting node, walks edges, and returns an answer where each fact links to its source.",
                  "Queries walk edges. Answers carry their evidence.")


def k_fresh():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 40, 190, 60, "Change event", ["commit, table altered"], "bx")
    d += b(280, 40, 190, 60, "Re-read one thing", ["not everything"], "solid")
    d += b(540, 40, 190, 60, "Diff edges", ["added, removed"], "bxs")
    d += b(800, 40, 180, 60, "Update store", ["stamp time + source"], "bx")
    d += a(212, 70, 278, 70) + a(472, 70, 538, 70) + a(732, 70, 798, 70)
    d += b(280, 150, 450, 50, "Nightly full rebuild of a copy, compared with live", [], "bxm")
    d += t(500, 240, "events keep it fresh cheaply; the rebuild catches what the events missed", "sm", "middle")
    return figure(1000, 260, d, "A change event triggers a re-read of one item, a diff of edges and a store update, plus a nightly rebuild check.",
                  "Update by change, and check by rebuild.")


P2 = dict(
    slug="myknowledgegraph", group=GROUP, order=50,
    title="MyKnowledgeGraph: a knowledge graph over code and data",
    summary="A knowledge graph stores things and the links between them, so questions about how a system fits together get answers with sources.",
    blocks=[
        ("p", "Big systems hold knowledge in many places: code, database tables, tickets and documents. A question such as which services read this table, and who owns them, needs several of those places at once. A knowledge graph is a store of things and the labelled links between them, built so that kind of question can be answered by following links. This page designs a small one."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Answer questions about how code, tables and documents relate, and show where each answer came from.",
            "Stay reasonably fresh: a change in code or a table shows up in the graph within about a day, ideally within minutes.",
            "Never state a link that has no source behind it.",
            "Out of scope: general world knowledge, reasoning that needs facts nobody wrote down, and editing the sources themselves.",
        ]),
        ("h", "The estimate"),
        ("p", "Suppose 500 code repositories, 20,000 tables with about 15 columns each, and 50,000 documents. That is about 300,000 columns, a few hundred thousand code items worth keeping, and 50,000 documents: roughly a million entities. Each entity has a handful of links, so about 5 million relations. At about 200 bytes each, that is on the order of a gigabyte or two. This is small. It fits on one ordinary database server, which is an important fact: the hard part is accuracy and freshness, not size."),
        ("h", "The data model: entities and relations"),
        ("f", k_model),
        ("p", "An entity is a thing with a type and a name, such as a service, a table or a column. A relation is a labelled link between two entities, such as reads or describes. Store each relation with where it came from and when it was seen. That one habit, a source on every link, is what makes the answers checkable later."),
        ("h", "Ingestion from code, tables and documents"),
        ("f", k_ingest),
        ("p", "Each source gets its own extractor. From code, read import lines and calls to find which service uses which library or table. From a database, read the catalog of tables and columns, plus query logs if you have them to see who reads what. These give exact facts. Documents are looser. A person or a model can read a page and propose links, but those links should be marked as proposed with a lower trust level, and kept apart from the exact ones."),
        ("h", "The hard part one: entity resolution"),
        ("f", k_resolve),
        ("p", "The same service will be spelled three ways across three sources. Entity resolution is deciding which names are the same thing. Start with simple rules: lower-case, strip punctuation, compare owners and links. Merge only when sure, and keep every alias on the merged node. When two things are wrongly merged, queries return confident nonsense, so it is better to leave doubtful pairs apart and queue them for a person to check."),
        ("h", "Storage choices"),
        ("t", ["Choice", "Good for", "Watch out for"], [
            ["Relational tables: one table of nodes, one of edges", "Small to medium graphs, joins you already know, easy backups", "Long chains of links need recursive queries that get slow"],
            ["A graph database", "Many-step walks, such as everything within four links", "Another system to run; fewer people know it"],
            ["Search index beside either", "Finding the starting node from a loose name", "Must be kept in step with the store"],
        ]),
        ("p", "At a gigabyte or two, begin with the relational option and a search index for names. Move to a graph database only when many-step walks become the common question and are measurably slow. See the replication and sharding page if the size ever grows beyond one machine."),
        ("h", "The hard part two: queries with citations"),
        ("f", k_answer),
        ("p", "Find the starting entity by name, walk the links the question needs, and gather the facts. A language model may turn those facts into a readable sentence, but it is given only the facts, each with its source, and must cite them. If the walk returns nothing, the answer is that nothing is known, not a guess. See the caching page for keeping common walks fast."),
        ("h", "Schema evolution and keeping it fresh"),
        ("f", k_fresh),
        ("p", "The model will change: a new entity type, a renamed relation. Keep a version on the schema, add new types without breaking old ones, and rename by adding the new name first and retiring the old one later. For freshness, react to change events instead of rebuilding everything: re-read only the changed repository or table, compare its links with what is stored, and update the difference. Rebuild a full copy every night and compare it with the live one, because events are sometimes missed."),
        ("h", "Failure and what breaks first"),
        ("l", [
            "Stale links: the graph says a service reads a table it stopped reading last month. The timestamp on each link lets you show age and hide old links.",
            "Wrong merges: two services with similar names become one. Keep aliases and a merge log so you can split them.",
            "A source goes down: mark its links as unchecked instead of deleting them.",
            "Invented links from documents: keep them labelled as proposed.",
        ]),
        ("h", "Cost"),
        ("p", "Storage is cheap at this size. The real costs are the extractors, which need updating whenever a source format changes, and any model calls used to read documents. Run model reading only on documents that changed, and record the result so it is not repeated."),
        ("h", "Trade-offs"),
        ("t", ["Choice", "Gain", "Give up"], [
            ["Merge aggressively", "Fewer duplicates, tidier answers", "Wrong merges that look confident"],
            ["Merge cautiously", "Trustworthy links", "A person must review the leftovers"],
            ["Event-driven updates", "Fresh within minutes", "More moving parts, missed events"],
            ["Nightly rebuild only", "Simple", "Answers up to a day old"],
            ["Include document links", "Richer answers", "Less certain facts mixed in"],
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Why store a source and a time on every relation?",
            "When is a relational store enough, and what would make you add a graph database?",
            "A document says service A calls service B, but the code shows no such call. What should the graph show?",
        ]),
    ],
)


# ================================================================ MyLLMServer

def s_path():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 50, 130, 70, "Clients", ["send prompts"], "bx")
    d += b(200, 50, 150, 70, "Gateway", ["auth, limits"], "bx")
    d += b(400, 50, 150, 70, "Queue", ["waiting requests"], "bxs")
    d += b(600, 50, 170, 70, "Scheduler", ["picks what runs"], "solid")
    d += b(820, 50, 160, 70, "GPU workers", ["hold the model"], "bx")
    d += a(152, 85, 198, 85) + a(352, 85, 398, 85) + a(552, 85, 598, 85) + a(772, 85, 818, 85)
    d += a(900, 122, 900, 160) + a(900, 160, 85, 160) + a(85, 160, 85, 122)
    d += t(500, 185, "tokens stream back as they are made; the client does not wait for the whole answer", "sm", "middle")
    return figure(1000, 205, d, "Clients, a gateway, a queue, a scheduler and GPU workers, with generated tokens streaming back to the client.",
                  "A request waits in a queue, runs on a GPU, and streams back.")


def s_phases():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "one request over time", "tt", "middle")
    d += b(30, 50, 260, 60, "Prefill", ["read the whole prompt at once"], "bxs")
    for i in range(6):
        d += b(310 + i * 110, 50, 100, 60, "token", [str(i + 1)], "bx")
    d += t(160, 135, "heavy on compute, one big burst", "sm", "middle")
    d += t(650, 135, "decode: one token at a time, each needs the whole model read from memory", "sm", "middle")
    d += a(30, 160, 288, 160) + a(310, 160, 970, 160)
    d += t(160, 182, "time to first token", "sm", "middle") + t(640, 182, "time per token after that", "sm", "middle")
    return figure(1000, 205, d, "A prefill block followed by a row of one-token decode steps, labelled time to first token and time per token.",
                  "Two phases with different costs. Users feel each one differently.")


def s_batch():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "static batch", "tt", "middle") + t(750, 22, "continuous batching", "tt", "middle")
    for i, w in enumerate((380, 200, 280, 120)):
        d += b(30, 40 + i * 44, w, 36, "request " + "ABCD"[i], [], "bxs")
    d += t(250, 232, "the batch waits for the longest one; slots sit idle", "sm", "middle")
    for i, (x, w, n) in enumerate(((530, 380, "A"), (530, 200, "B"), (530, 280, "C"), (530, 120, "D"))):
        d += b(x, 40 + i * 44, w, 36, "request " + n, [], "bx")
    d += b(740, 84, 180, 36, "request E", [], "solid") + b(660, 172, 260, 36, "request F", [], "solid")
    d += t(750, 232, "when one finishes, a waiting request takes its slot at once", "sm", "middle")
    return figure(1000, 255, d, "Left: four requests of different lengths in one batch with idle gaps. Right: finished requests replaced immediately by new ones.",
                  "Continuous batching keeps the GPU busy by refilling slots every step.")


def s_mem():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "one 80 GB GPU, a model of about 7 billion parameters", "tt", "middle")
    d += b(30, 45, 190, 70, "Weights", ["about 14 GB"], "bxs")
    d += b(230, 45, 600, 70, "KV cache: saved attention per token, per request", ["about 60 GB left"], "solid")
    d += b(840, 45, 130, 70, "Spare", ["working room"], "bxm")
    d += t(500, 150, "each token of each request keeps about half a megabyte; a 2,000 token request holds about 1 GB", "sm", "middle")
    d += t(500, 172, "so about 60 requests fit at once; longer prompts mean fewer", "sm", "middle")
    return figure(1000, 195, d, "A GPU memory bar split into weights, a large KV cache area, and spare room.",
                  "Memory, not speed, usually limits how many requests run together.")


def s_overload():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 50, 170, 70, "Queue length", ["and wait time"], "bxs")
    d += b(280, 20, 220, 56, "Add GPU workers", ["slow: minutes"], "bx")
    d += b(280, 100, 220, 56, "Shed load", ["fast: refuse early"], "solid")
    d += a(192, 70, 278, 48) + a(192, 100, 278, 128)
    d += b(590, 20, 380, 56, "Queue under a limit: 429 try later", [], "bx")
    d += b(590, 100, 380, 56, "Cancel work if the client left", [], "bx")
    d += a(502, 128, 588, 48) + a(502, 128, 588, 128)
    d += t(500, 195, "scale on queue wait, not on CPU; new workers need time to load the model", "sm", "middle")
    return figure(1000, 215, d, "Queue length triggers either adding GPU workers slowly or shedding load quickly, by refusing and cancelling.",
                  "Overload is handled by saying no early, while capacity catches up.")


P3 = dict(
    slug="myllmserver", group=GROUP, order=60,
    title="MyLLMServer: serving a language model",
    summary="Serving a model means turning a few very expensive GPUs into many fast, fair, streamed answers.",
    blocks=[
        ("p", "Training a language model is a one-time cost. Serving it is the cost you pay every day. A server must accept many requests at once, share a few GPUs fairly among them, send words back as they are made, and stay up when traffic spikes. GPUs are costly and slow to add, so waste matters more here than in an ordinary web service. This page designs a small model server."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Accept text prompts and stream back generated text.",
            "First word within about one second for most requests; after that, a steady flow of words.",
            "Fair sharing among users, and a clear refusal when full.",
            "Out of scope: training, fine-tuning, and the quality of the answers themselves.",
        ]),
        ("h", "The estimate"),
        ("p", "A token is a small piece of a word; a page of text is about 700 tokens. Say 100 requests per second at peak, each with a 1,000 token prompt and a 300 token answer. That is about 100,000 prompt tokens and 30,000 generated tokens per second. A single GPU generating for one user makes perhaps 30 to 100 tokens per second, but when many requests share it in a batch the total can reach thousands per second. So the estimate is not one GPU per user. It is a handful to dozens of GPUs, depending on the model size and the batch size. Do the sum with your own numbers; see the estimation page."),
        ("h", "The simple version"),
        ("f", s_path),
        ("p", "A gateway checks who is calling and applies rate limits; see the rate-limiting page. Requests wait in a queue; see the queues page. A scheduler decides which waiting requests join the GPU next. GPU workers hold a copy of the model in memory and generate tokens. Tokens stream back to the client over a long-lived connection as they are produced, which makes the answer feel fast even when it is long."),
        ("h", "Prefill and decode"),
        ("f", s_phases),
        ("p", "Generating text has two phases. Prefill reads the whole prompt in one go; it uses the GPU's compute well and sets the time to first token. Decode then makes one token at a time; every step must read the whole model from memory, so it is limited by memory speed and sets the time per token. Long prompts hurt the first number. Long answers hurt the total time. Measure and set targets for both separately."),
        ("h", "The hard part one: continuous batching"),
        ("f", s_batch),
        ("p", "A GPU is wasteful if it serves one request at a time, because each decode step reads the whole model to make just one token. Serving many requests together shares that read. The simple way is a static batch, where all start together and the batch ends when the longest one finishes. Short requests then sit idle. Continuous batching instead refills a slot the moment a request finishes, at every step. It is the main reason modern servers get several times more work from the same GPU."),
        ("h", "The hard part two: GPU memory and the KV cache"),
        ("f", s_mem),
        ("p", "While generating, the model keeps a saved note for every earlier token of every running request, called the KV cache, short for key and value cache. Without it, each new token would recompute the whole past. The notes take memory, and the memory left after loading the model decides how many requests can run at once. A 7 billion parameter model in 16 bit numbers needs about 14 GB for weights, and each token of context costs about half a megabyte, so these figures are rough and depend on the model. Smaller number formats, shared prefixes between requests, and limits on prompt length all stretch the memory."),
        ("h", "Overload, autoscaling and failure"),
        ("f", s_overload),
        ("p", "New GPU workers take minutes, because the model weights must load into memory, so scaling cannot rescue a sudden spike. Do three things. Scale on how long requests wait in the queue, not on CPU use. Put a ceiling on the queue and answer with a polite try-later error when it is full; refusing in milliseconds beats timing out in a minute. Cancel work when the client disconnects, so the GPU does not finish answers nobody reads. If a worker dies, requests it held fail; let the client retry once, and use a health check to remove the worker. See the reliability and load-balancing pages."),
        ("h", "Cost per token"),
        ("p", "Cost per token is the hourly price of the GPUs divided by tokens produced per hour. Everything above is a way to raise the denominator: bigger batches, a smaller number format, shorter prompts, caching repeated prompt starts, and sending easy requests to a smaller model. A GPU that is half idle doubles your cost per token, so track utilisation next to latency."),
        ("h", "Trade-offs"),
        ("t", ["Choice", "Gain", "Give up"], [
            ["Larger batches", "Lower cost per token", "Slower time per token for each user"],
            ["Small batches", "Snappy answers", "Higher cost per token"],
            ["Long queue allowed", "Fewer refusals", "Long waits, wasted work"],
            ["Short queue limit", "Fast failure, predictable waits", "More refusals at peak"],
            ["Keep spare workers warm", "Absorb spikes", "Paying for idle GPUs"],
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Which phase decides time to first token, and which decides time per token?",
            "Why can you not fix a sudden spike by adding GPU workers when it starts?",
            "What happens to the number of requests that fit if every prompt becomes four times longer?",
        ]),
    ],
)


# ================================================================ MyLLM

def m_data():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 50, 150, 70, "Collect", ["web, books, code"], "bx")
    d += b(210, 50, 150, 70, "Clean", ["drop junk, markup"], "bxs")
    d += b(400, 50, 150, 70, "Dedupe", ["remove copies"], "bxs")
    d += b(590, 50, 150, 70, "Filter", ["quality, safety"], "bxs")
    d += b(780, 50, 200, 70, "Tokenize", ["text to numbers"], "solid")
    d += a(172, 85, 208, 85) + a(362, 85, 398, 85) + a(552, 85, 588, 85) + a(742, 85, 778, 85)
    d += t(500, 165, "most of the quality of a model comes from this side of the picture", "sm", "middle")
    return figure(1000, 185, d, "Pipeline from collecting text, cleaning, removing duplicates, filtering, to a tokenizer that turns text into numbers.",
                  "The data pipeline decides what the model can ever learn.")


def m_train():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 40, 170, 70, "Batch of text", ["numbers in"], "bx")
    d += b(250, 40, 170, 70, "Predict next", ["token for each place"], "solid")
    d += b(480, 40, 170, 70, "Loss", ["how wrong?"], "bxs")
    d += b(710, 40, 270, 70, "Adjust the weights", ["small step toward less wrong"], "bx")
    d += a(192, 75, 248, 75) + a(422, 75, 478, 75) + a(652, 75, 708, 75)
    d += a(845, 112, 845, 150) + a(845, 150, 105, 150) + a(105, 150, 105, 112)
    d += t(500, 180, "repeat millions of times; save a checkpoint now and then", "sm", "middle")
    return figure(1000, 200, d, "Training loop: a batch goes in, the model predicts the next token, the loss measures error, the weights are adjusted, and it repeats.",
                  "The training loop is simple. Doing it for weeks on many machines is hard.")


def m_ckpt():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "time", "sm", "middle") + a(30, 40, 970, 40)
    for i, x in enumerate((90, 250, 410, 570)):
        d += b(x, 60, 120, 50, "Checkpoint", [str(i + 1)], "bx")
    d += b(730, 60, 120, 50, "Crash", [], "bxm")
    d += a(790, 112, 790, 150) + a(790, 150, 632, 150) + a(632, 150, 632, 112)
    d += t(700, 178, "restart from checkpoint 4; lose only the work since then", "sm", "middle")
    d += t(500, 215, "a checkpoint holds weights and optimizer state: about 12 to 16 bytes per parameter, so about 100 GB for 7 billion", "sm", "middle")
    return figure(1000, 235, d, "A timeline with four checkpoints, then a crash, then an arrow back to the latest checkpoint.",
                  "Machines fail often at scale. Checkpoints cap what a failure costs.")


def m_ladder():
    b, a, t = kit.box, kit.arrow, kit.text
    rows = [("Write better prompts", "minutes, no GPU", "bx"),
            ("Fine-tune an open model", "hours to days, 1 to 8 GPUs", "solid"),
            ("Continue training on your text", "days to weeks, a small cluster", "bxs"),
            ("Train from scratch", "months, thousands of GPUs, a large team", "bxm")]
    d = t(500, 20, "from what a small team can do, down to what it cannot", "tt", "middle")
    for i, (n, s, k) in enumerate(rows):
        d += b(60 + i * 60, 40 + i * 62, 640, 52, n, [s], k)
    d += t(850, 80, "start here", "tt", "middle") + a(790, 85, 745, 85)
    return figure(1000, 300, d, "A staircase of four options from prompting, through fine-tuning, to continued training and training from scratch.",
                  "Pick the lowest step that solves the problem.")


def m_eval():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 50, 190, 70, "Held-out text", ["loss on unseen data"], "bx")
    d += b(270, 50, 190, 70, "Task tests", ["fixed questions"], "bx")
    d += b(520, 50, 190, 70, "Your own cases", ["real, from users"], "solid")
    d += b(770, 50, 210, 70, "People read", ["a sample of answers"], "bxs")
    d += t(500, 165, "run all four after every checkpoint; a falling loss alone does not mean a better model", "sm", "middle")
    d += t(500, 190, "keep the test data out of training, or the scores mean nothing", "sm", "middle")
    return figure(1000, 210, d, "Four kinds of evaluation: held-out loss, task tests, your own cases, and people reading samples.",
                  "Evaluate with more than one ruler.")


P4 = dict(
    slug="myllm", group=GROUP, order=70,
    title="MyLLM: making a language model",
    summary="How a language model is made, how much of that a small team can really do, and where fine-tuning an open model fits.",
    blocks=[
        ("p", "A language model is a very large set of numbers, called weights, tuned so that it predicts the next piece of text well. Making one has three costs: the data, the compute to tune the numbers, and the care to know whether it worked. This page explains the general process and is honest about scale. It makes no claim about how any particular company does it."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Produce a model that follows instructions in one domain and language well enough to be useful.",
            "Be restartable after a failure, and repeatable: the same data and settings give the same kind of model.",
            "Know, with numbers, whether version two is better than version one.",
            "Out of scope: the full training of a frontier-size model, which needs resources beyond a small team.",
        ]),
        ("h", "The estimate: be honest about scale"),
        ("p", "A common rough rule says training takes about six times the number of parameters times the number of training tokens, in arithmetic operations. A model with 7 billion parameters trained on 1 trillion tokens is about 4 times ten to the power 22 operations. On modern GPUs that is tens of thousands of GPU hours, which means weeks on hundreds of GPUs, plus the engineers to keep that running. A well-known rule of thumb is about 20 training tokens per parameter for the best use of a fixed compute budget, though people often train smaller models on far more tokens to make serving cheaper. By contrast, fine-tuning a 7 billion parameter open model with a light method on a few thousand good examples can run on one GPU in hours. That gap, thousands of times, is the key fact for a small team."),
        ("h", "The scale ladder"),
        ("f", m_ladder),
        ("p", "Always start at the lowest step. Many problems are solved by better prompts and examples. If the model needs a style, a format or a domain it does not handle, fine-tune an open model. If you have a very large body of your own text and the base model is weak on it, continued training may help. Training from scratch is rarely right for a small team. It costs the most, and the result is usually weaker than an open model that already exists."),
        ("h", "Data: collect, clean, dedupe, tokenize"),
        ("f", m_data),
        ("p", "Collect text you are allowed to use; check licences and privacy. Cleaning removes page markup, broken text and other junk. Deduplication removes repeated documents and near-copies, since repeats waste compute and make the model memorise. Filtering drops low-quality or unsafe text. A tokenizer then splits text into pieces, the tokens, and maps each to a number. Its vocabulary is fixed before training, so choose it for your languages and keep it with the model, because the model cannot be used without the same tokenizer."),
        ("h", "The training loop and checkpoints"),
        ("f", m_train),
        ("p", "Feed a batch of text. The model predicts the next token at every position. A loss number measures how wrong it was. An optimizer nudges the weights to reduce the loss. Repeat for millions of steps. At large scale the model is split across many GPUs, and some of them will fail during a run that takes weeks. So the run saves checkpoints regularly."),
        ("f", m_ckpt),
        ("p", "A checkpoint stores the weights and the optimizer's own memory, so training can resume exactly. Save to storage that survives the machines, keep the last few, and test the restart before you need it. The trade-off is frequency: saving often costs time and storage, saving rarely loses more work on a crash. See the reliability page for the general idea of recovering from failure."),
        ("h", "Fine-tuning"),
        ("p", "Fine-tuning continues training from an existing model on a small set of example conversations. A light method trains only a small extra set of weights, so it needs far less memory. The data is the product here: a few thousand carefully checked examples usually beat tens of thousands of careless ones. Hold some examples back for testing and never train on them. Fine-tuning changes style and format well; it is a poor way to add new facts, for which a retrieval step that supplies the facts at question time works better."),
        ("h", "Evaluation"),
        ("f", m_eval),
        ("p", "Measure the loss on text the model has not seen. Run fixed task tests. Write your own cases from real use, and keep them stable so versions can be compared. Have people read a sample, because automatic scores miss tone and subtle mistakes. Where another model grades the answers, check its grades against people on a sample first."),
        ("h", "Failure and what breaks first"),
        ("l", [
            "Test data leaks into training, so scores look great and real use disappoints. Keep a clean wall between them.",
            "A loss spike or a crash mid-run. Restart from the last good checkpoint, and lower the learning rate if it repeats.",
            "The fine-tuned model forgets general skills. Mix some general examples in, and compare against the base model.",
            "Bad data in, bad model out. Read samples of the data yourself before every long run.",
        ]),
        ("h", "Cost"),
        ("p", "Cost is GPU hours times the hourly price, plus storage, plus people. For fine-tuning, the GPU time is often small next to the effort of building and checking the data. For training from scratch, compute dominates, and mistakes discovered late are expensive, so run small trial versions first and check that the loss falls as expected before scaling up."),
        ("h", "Trade-offs"),
        ("t", ["Choice", "Gain", "Give up"], [
            ["Fine-tune an open model", "Cheap, quick, good results", "Limited by the base model"],
            ["Train from scratch", "Full control of data and design", "Huge cost and risk"],
            ["Smaller model, more tokens", "Cheaper to serve", "More training compute"],
            ["Aggressive dedupe and filtering", "Cleaner, less memorising", "Less data, risk of removing good text"],
            ["Frequent checkpoints", "Little lost work", "Storage and time"],
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Why is fine-tuning an open model thousands of times cheaper than training from scratch?",
            "What exactly is saved in a checkpoint, and why is saving only the weights not enough to resume?",
            "Your scores rose but users are unhappy. Name two possible reasons.",
        ]),
    ],
)

PAGES = [P1, P2, P3, P4]
