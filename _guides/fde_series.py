"""The FDE series: one roadmap page at /forward-deployed/series/.

    python3 _guides/fde_series.py      (writes the page with menu and footer applied)

Owner's brief, 24 Dec 2026: show the roadmap and high-level pictures first; Part 1 is common (AI first: become
AI native, with 'using AI to build, test' and 'agentic development'), Part 2 is specific (the streams). For each
area, list the essentials (the pond, not the ocean) and the questions a forward deployed engineer must answer.
Every internal link is checked against the built site at generation time.
"""
import sys
from html import escape as E
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fde_t_shape as F
import fde_training as T
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, svg, text

C, fig, ROOT = F.C, F.fig, F.ROOT
URL = "/forward-deployed/series/"

# id, short name, colour, essentials (the pond), left in the ocean (for now), questions, links
AREAS = [
    ("ai", "AI native", LAV,
     ["Use an AI coding assistant daily: ask, review the diff, never paste blind", "Prompt with context: the goal, the files, the constraints, the test that must pass",
      "Write the spec first, then let the agent build against it", "The agent loop: model, tools, memory, a stop condition", "Evaluate on agreed cases before trusting any answer",
      "Guardrails, human approval and cost per case"],
     ["Training or fine-tuning models", "Model architecture and maths", "Every framework and every new model release"],
     ["Which parts of my work can an AI do today, and which must I still do myself?", "How do I check AI-written code, tests and SQL before it ships?", "What do I give the assistant so it does not guess: spec, examples, tests?",
      "When is a workflow enough, and when does it need an agent?", "Which tools may the agent call, and which actions need a human to approve?", "How will I know it works: what are the evaluation cases and the pass mark?",
      "What does one run cost, and what stops a runaway loop?", "What happens when the input tries to hijack the agent (prompt injection)?"],
     [("Learning path: AI engineering", "/paths/ai-engineering/"), ("Spec-driven development", "/concepts/spec-driven-development/"), ("Software factories and the AI SDLC", "/learn/software-factories/ai-sdlc/"),
      ("Agent harness: intro course", "/learn/agent-harness-intro/"), ("The agent loop", "/concepts/agent-loop/"), ("Tool calling", "/concepts/tool-calling/"), ("Human approval", "/concepts/human-approval/"),
      ("Evals", "/concepts/evals/"), ("Context engineering", "/concepts/context-engineering/"), ("Eval harness", "/learn/eval-harness/"), ("Agent guardrails", "/learn/agent-guardrails/"),
      ("Which model for which job", "/learn/which-model/")]),
    ("se", "Software engineering", BUTTER,
     ["Git: branch, commit, review, merge", "Read code you did not write", "Tests: unit, integration, and one end-to-end check", "APIs: call them, design a small one, handle failure",
      "CI/CD: every change builds, tests and deploys the same way", "Logs, metrics and alerts: know it broke before the customer does", "Packaging, config and secrets"],
     ["Design-pattern catalogues", "Algorithm contests", "Several languages and frameworks: one is enough"],
     ["Can someone else read, run and change this code in a day?", "What test fails if I break the main behaviour?", "How does this change reach production, and how do I roll it back?",
      "What happens when the other system is down, slow or sends rubbish?", "Is it safe to run twice (idempotent)? What retries, and how often?", "Where are the secrets, and who can read them?",
      "What alert wakes someone, and what does the runbook say?"],
     [("Learning path: software engineering", "/paths/software-engineering/"), ("Version control", "/concepts/version-control/"), ("Testing", "/concepts/testing/"), ("APIs", "/concepts/apis/"),
      ("CI/CD", "/concepts/ci-cd/"), ("Observability", "/concepts/observability/"), ("Idempotency", "/concepts/idempotency/"), ("Ports and adapters", "/concepts/ports-adapters/")]),
    ("data", "Data", MINT,
     ["Sources: files, APIs, databases, and what each promises", "Batch vs streaming: choose by how fresh the answer must be", "Layers: raw, cleaned, business-ready (medallion)",
      "Modelling: facts, dimensions, keys and history", "Quality checks and reconciliation to a number the business trusts", "File layout, partitions and why a query is slow", "Contracts, lineage and who owns what"],
     ["Every database engine's internals", "All streaming frameworks", "Tool-by-tool certification content"],
     ["Where does each number come from, and who owns the source?", "What does one row mean, and what is its key?", "How late can data arrive, and what happens to it when it does?",
      "How do I prove the totals match the source or finance?", "What changes when the source changes a column?", "Why is this job slow or costly: which bucket is the time in?", "Who may see which columns?"],
     [("Data engineering hub", "/data-engineering/"), ("Fundamentals: six mind-map guides", "/learn/fundamentals/"), ("Data systems, end to end", "/learn/data-systems/"), ("Medallion architecture", "/learn/medallion-architecture/"),
      ("Data quality", "/concepts/data-quality/"), ("Data contracts", "/concepts/data-contracts/"), ("Lineage", "/concepts/lineage/"), ("Shift left", "/learn/shift-left/")]),
    ("ba", "Domain and business analysis", ROSE,
     ["Interview the people who feel the pain", "Write the problem in one paragraph they agree with", "Agree the measure of success before building", "Write down what the system will not do",
      "Map data and owners", "Know how this customer's industry makes money"],
     ["Formal BA certifications", "Heavy requirement templates", "Every industry at once: learn the customer's one"],
     ["What is the problem, in their words?", "Who decides, who uses it, who is affected?", "How will we measure success, and who signs it off?", "What is out of scope, and have they agreed?",
      "Which data do we need, who owns it, and when can we get access?", "What does a wrong answer cost them?"],
     [("Discovery", "/concepts/discovery/"), ("Agree the measure of success", "/concepts/success-measure/"), ("Scope by what it will not do", "/concepts/scope-out/"), ("Data map and owners", "/concepts/data-map/"),
      ("Business analysis", "/how-we-work/#ba"), ("Technical anchor", "/learn/technical-anchor/")]),
    ("run", "Run it: cloud, cost, security", BLUE,
     ["One cloud and one data platform, deeply enough to deploy", "Environments: dev, test, prod", "Infrastructure as code", "Least privilege, masking and audit",
      "Cost: what drives the bill, and a run-cost estimate before building", "Hand over: runbook, monitoring, their team runs it"],
     ["Multi-cloud comparisons", "Cloud certifications as a goal", "Network design beyond the basics"],
     ["Does it run in their account, with their rules?", "Who has access, and is it the least needed?", "What does it cost per day, per run, per user, and what alerts on a spike?",
      "What is in the audit trail?", "How do we recover from a failure or a bad release?", "Can their team run it without us?"],
     [("Deploy in their cloud", "/concepts/deploy-their-cloud/"), ("Least privilege", "/concepts/least-privilege/"), ("Cost fundamentals", "/learn/fundamentals/cost/"), ("Security fundamentals", "/learn/fundamentals/security/"),
      ("Infrastructure as code", "/concepts/iac/"), ("Hand-over and runbooks", "/concepts/handover/"), ("Evidence, not demos", "/concepts/evidence/")]),
    ("cust", "Customer and thinking", BUTTER,
     ["Discovery calls, demos and a short weekly update", "Estimate honestly and say what is at risk", "Think critically: ask 'is it true?' of every claim", "Explain without jargon, in one page",
      "Fail fast: do the riskiest thing first"],
     ["Sales methodologies", "Management theory", "Long frameworks you will not use this month"],
     ["Can I explain this to the person who pays for it in five minutes?", "What is the riskiest assumption, and how do I test it this week?", "What can I show working by Friday?",
      "What do I not know yet, and have I said so?", "Where does my job stop and the commercial owner's begin?"],
     [("Customer-facing skills", "/forward-deployed/customer-facing/"), ("Critical thinking", "/how-we-work/critical-thinking/"), ("Thinking frameworks", "/how-we-work/thinking-frameworks/"),
      ("Estimation", "/how-we-work/estimation/"), ("Learn to learn", "/how-we-work/learn-to-learn/")]),
]

# the two halves of AI native
AI_SPLIT = [
    ("1a", "Use AI to build, test and review", ["Ask, plan and explain code", "Write and fix code with review", "Generate tests and test data", "Review and refactor", "Write docs and runbooks", "Data work: SQL, schemas, checks"],
     ["What did I give it?", "What did I check myself?", "What must never be pasted in?"],
     [("Spec-driven development", "/concepts/spec-driven-development/"), ("The AI SDLC", "/learn/software-factories/ai-sdlc/"), ("Context engineering", "/concepts/context-engineering/"), ("Testing", "/concepts/testing/")]),
    ("1b", "Agentic development", ["The loop: plan, act, observe", "Tools and MCP", "Memory and context", "Evaluation on agreed cases", "Guardrails and human approval", "Cost, tracing and run it for a customer"],
     ["Which tools may it call?", "Where does a human approve?", "What does a run cost, and how do I know it works?"],
     [("Agent harness: intro", "/learn/agent-harness-intro/"), ("The agent loop", "/concepts/agent-loop/"), ("MCP", "/concepts/mcp/"), ("Agent guardrails", "/learn/agent-guardrails/"), ("Eval harness", "/learn/eval-harness/")]),
]

STREAM_ROW = [("DE", MINT), ("DS", LAV), ("ML · AI", MINT), ("BI", LAV), ("SE", MINT), ("Pre-sales", ROSE)]

MISTAKES = [
    ("Learning the whole ocean", "Reading everything in a field before building anything.", "Study only the essentials list, then build."),
    ("Tutorials without a build", "Following along feels like progress and leaves no skill.", "Close the video and rebuild it from a blank page."),
    ("Chasing every new tool", "A new model or framework every week, none learnt well.", "Pick one per area. Switch only for a stated reason."),
    ("Trusting AI output blind", "It compiles, so it ships. The bug arrives at the customer.", "You own every line: read it, test it, explain it."),
    ("Skipping the common part", "Jumping to a stream, then stuck on git, tests or the customer's words.", "Common first. Streams are depth on top."),
    ("Depth everywhere", "Trying to be an expert in all areas at once.", "A T: deep in one, working skill in the rest."),
    ("No customer, no questions", "Studying in a vacuum, with no real problem pulling the learning.", "Keep one real case and answer the area's questions on it."),
    ("Never teaching it back", "Reading feels like knowing until someone asks.", "Explain it in one page to a colleague."),
]


# company-written and analyst sources, all already used on the industry and Claude-path pages (company, title, url)
READ = [
    ("Palantir", "Dev versus Delta: how its two engineering roles differ", "https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87"),
    ("Palantir", "Forward Deployed Software Engineer: current posting", "https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0"),
    ("Palantir", "Deployment Strategist: current posting", "https://jobs.lever.co/palantir/79c3f906-622b-4261-8fc6-8af0028caa27"),
    ("OpenAI", "Forward Deployed Engineer: current posting", "https://openai.com/careers/forward-deployed-engineer-(fde)-nyc-new-york-city/"),
    ("Anthropic", "Claude FDE path (partner training)", "https://anthropic-partners.skilljar.com/path/claude-fde"),
    ("Gartner, via The Register", "Vendors asking FDEs to make good on the AI bet", "https://www.theregister.com/ai-and-ml/2026/10/22/vendors-asking-forward-deployed-engineers-to-make-good-on-trillion-dollar-ai-bet/5304366"),
    ("Silicon Valley Product Group", "Forward deployed engineers (Marty Cagan)", "https://www.svpg.com/forward-deployed-engineers"),
    ("First Round Review", "So you want to hire a forward deployed engineer", "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"),
    ("Pragmatic Engineer", "Forward deployed engineers", "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"),
]


def sec(anchor, title, inner):
    return F.section(anchor, title, inner)


def d_pond():
    b = box(6, 6, 300, 130, BLUE, ["The ocean", "all of software,", "data and AI"], 24) + arrow("M312,70 H350")
    b += box(356, 6, 290, 130, MINT, ["The pond", "the essentials", "of each area"], 24) + arrow("M652,70 H690")
    b += box(696, 6, 298, 130, ROSE, ["An FDE who", "can answer the", "questions"], 24)
    return svg(150, "From the ocean to a pond: the whole field, then the essentials of each area, then an engineer who can answer the questions.", b)


def d_roadmap():
    b = text(500, 28, "PART 1 · COMMON · everyone, in this order", 26)
    labs = [("1 · AI", "native"), ("2 · Software", "engineering"), ("3 · Data", ""), ("4 · Domain", "and BA"), ("5 · Run it", "cost, safety"), ("6 · Customer", "and thinking")]
    fills = [a[2] for a in AREAS]
    for i, (l1, l2) in enumerate(labs):
        x = 6 + i * 166
        b += box(x, 42, 144, 110, fills[i], [l1] + ([l2] if l2 else []), 20)
        if i < 5:
            b += arrow(f"M{x + 146},97 H{x + 164}")
    b += arrow("M500,158 V196")
    b += text(500, 224, "PART 2 · SPECIFIC · one stream, for depth", 26)
    for i, (t, fill) in enumerate(STREAM_ROW):
        b += box(6 + i * 166, 238, 158, 90, fill, [t], 26) + arrow(f"M{85 + i * 166},332 V362")
    b += box(150, 370, 700, 80, ROSE, ["A shared case, mixed teams"], 28)
    return svg(462, "Roadmap: Part 1 common to all, in order: AI native, software engineering, data, domain and BA, run it, customer and thinking. "
               "Part 2 specific: one of six streams, then a shared case.", b)


def d_ai():
    b = box(250, 6, 500, 84, LAV, ["Become AI native"], 30) + arrow("M360,94 L240,130") + arrow("M640,94 L760,130")
    for i, (n, name, *_ ) in enumerate(AI_SPLIT):
        x = 6 + i * 506
        b += box(x, 136, 482, 110, MINT if i == 0 else BLUE, [n, name] if len(name) < 26 else [n] + name.split(" ", 3)[:3] and [n, name[:name.rfind(" ", 0, 24)], name[name.rfind(" ", 0, 24) + 1:]], 24)
    return svg(256, "Become AI native has two parts: 1a, use AI to build, test and review; 1b, agentic development.", b)



# Gantt rows: label, first week, last week, colour (our proposal; AI native moved to the front)
GANTT = [
    ("1a Use AI to build, test", 1, 2, LAV), ("1b Agentic development", 3, 4, LAV), ("2 Software engineering", 2, 5, BUTTER), ("3 Data, end to end", 4, 6, MINT),
    ("4 Domain and BA", 5, 6, ROSE), ("5 Run: cloud, cost, security", 7, 7, BLUE), ("Customer-facing group", 2, 9, ROSE), ("Thinking group", 3, 10, BUTTER),
    ("Stream: your depth", 8, 11, MINT), ("Shared case", 12, 12, ROSE),
]


def d_gantt():
    x0, cw, rh = 330, 55, 48
    b = ""
    for w in range(12):
        b += box(x0 + w * cw, 6, cw - 4, 40, "#fff", [str(w + 1)], 20)
    b += text(160, 34, "Week", 22)
    for i, (name, a, z, fill) in enumerate(GANTT):
        y = 54 + i * rh
        b += text(6, y + 31, name, 21, "start") + box(x0 + (a - 1) * cw, y + 4, (z - a + 1) * cw - 4, rh - 12, fill, [""], 20)
    y = 54 + len(GANTT) * rh
    b += text(6, y + 31, "Use AI in every area", 21, "start") + box(x0, y + 4, 12 * cw - 4, rh - 12, LAV, [""], 20)
    return svg(y + rh + 6, "Twelve-week plan: " + "; ".join(f"{n}: weeks {a} to {z}" for n, a, z, _ in GANTT) + "; use AI in every area, all 12 weeks.", b)


def d_mistakes():
    b = ""
    for i, (m, _, fix) in enumerate(MISTAKES):
        y = 6 + i * 92
        b += box(6, y, 440, 80, ROSE, [m], 25) + arrow(f"M450,{y + 40} H534") + box(540, y, 454, 80, MINT, [fix.split(".")[0]], 22)
    return svg(len(MISTAKES) * 92 + 6, "Common learning mistakes and the fix: " + "; ".join(f"{m}: {f}" for m, _, f in MISTAKES), b)


def lis(items):
    return "<ul>" + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"


def links(pairs):
    return "<p>" + " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in pairs) + "</p>"


def area(n, a):
    aid, name, _, ess, ocean, qs, ls = a
    body = f"<h3>The pond: learn this</h3>{lis(ess)}<h3>The ocean: leave for now</h3>{lis(ocean)}<h3>Questions an FDE must answer</h3><ol>" + "".join(f"<li>{E(q)}</li>" for q in qs) + f"</ol><h3>Go deeper</h3>{links(ls)}"
    if aid == "ai":
        halves = "".join(f"<h3>{n} · {E(name_)}</h3>{lis(items)}<p><i>Ask: {E(' / '.join(qs_))}</i></p>{links(ls_)}" for n, name_, items, qs_, ls_ in AI_SPLIT)
        body = fig(d_ai(), "Two parts. Do 1a first, then 1b.") + halves + body
    return sec(aid, f"{n}. {name}", body)


def all_questions():
    return C.table(["Area", "Questions (full list in each section)"], [(f"{i + 1}. {a[1]}", " · ".join(a[5][:3]) + " …") for i, a in enumerate(AREAS)])


def stream_questions():
    qs = {"de": ["Does every load reconcile to the source?", "What is the model, and its history rule?", "What does a failure at 2 a.m. look like?"],
          "ds": ["Which decision will this change?", "Is the effect real, or noise?", "How sure are we, in plain words?"],
          "ml": ["Is a rule, a model or an LLM the right tool?", "What is the evaluation set and pass mark?", "What does it cost per case, and who reviews it?"],
          "bi": ["Which decision does this metric serve?", "Where is the one definition?", "Who uses it, and how do we know?"],
          "se": ["How does it integrate with their systems?", "Who can do what in it?", "How is it tested, released and observed?"],
          "presales": ["What is the customer's real problem?", "What can I honestly promise?", "What does the delivery team inherit?"]}
    rows = [(f'<a href="{T.stream_url(slug)}">{E(name)}</a>', "; ".join(qs[slug])) for slug, name, *_ in T.ALL_ROLES]
    return "<p>Each stream asks its own questions on top of the common ones.</p>" + C.table(["Stream", "Three of its questions"], rows) if False else \
        "<p>Each stream asks its own questions on top of the common ones.</p><table>" + "<tr><th>Stream</th><th>Three of its questions</th></tr>" + "".join(f"<tr><td>{a}</td><td>{E(b)}</td></tr>" for a, b in rows) + "</table>"


EXISTING = [
    ("Where it fits in the series", "Page"),
]
FITS = [
    ("Series roadmap (this page)", "Start here", URL),
    ("The FDE T", "Why: depth, breadth, ownership", "/forward-deployed/t-shape/"),
    ("Training: 12 weeks", "When: the week-by-week plan", "/forward-deployed/training/"),
    ("Customer-facing skills", "Area 6", "/forward-deployed/customer-facing/"),
    ("Six streams", "Part 2", "/forward-deployed/streams/de/"),
    ("What the industry says", "Evidence for the role", "/forward-deployed/industry/"),
    ("Claude FDE path", "Anthropic's route, AI area", "/forward-deployed/claude-fde-path/"),
    ("Eight-track roadmap (earlier)", "Longer growth after the 12 weeks", "/forward-deployed/"),
]


def body():
    toc = " · ".join(f'<a href="#{a[0]}">{i + 1}. {E(a[1])}</a>' for i, a in enumerate(AREAS))
    jump = " · ".join(f'<a href="#{a}">{n}</a>' for a, n in [("role", "The role"), ("pond", "Ocean to pond"), ("roadmap", "Roadmap"), ("gantt", "Gantt"), ("part1", "Common"), ("part2", "Specific"), ("groups", "Thinking and customer"), ("mistakes", "Learning mistakes"), ("read", "Read more")])
    fits = C.table(["Page", "Role in the series"], [(f'<a href="{u}">{E(n)}</a>', r) for n, r, u in FITS])
    fits = fits.replace("&lt;a ", "<a ").replace("&lt;/a&gt;", "</a>").replace("&quot;", '"').replace("&gt;", ">") if "&lt;a" in fits else fits
    mist = C.table(["Mistake", "What happens", "Instead"], MISTAKES)
    return f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · the series</p>
<h1>The FDE series: from ocean to pond</h1>
<p class="lede">Common first, then specific. For each area: the essentials to learn, what to leave in the ocean for now, and the questions a forward deployed engineer must be able to answer.</p>
<p>{jump}</p>
<div class="tf">
{sec("role", "What an FDE is", "<p>A forward deployed engineer works inside a customer's business and owns the result: data and AI that is actually used. Depth in one craft, working skill across the rest, and ownership from first call to handover. The idea comes from Palantir; employers use the title loosely, so this is our teaching view, not an industry standard.</p>" + fig(F.d_changed(), "What changed: agile started it, and one person now holds it all, at the customer."))}
{sec("thisnot", "This, not this", fig(F.d_this_not(), "The same job, done two ways."))}
{sec("t", "The T: depth, breadth, ownership", fig(F.d_formula([r[0] for r in F.ROLES]), "Each role in one line, plus what every role carries.") + "<p>One T per role, drawn on the <a href='/forward-deployed/t-shape/'>T page</a>. Everyone co-owns operations, cost, security, quality and performance.</p>")}
{sec("pond", "Ocean to pond", fig(d_pond(), "Nobody learns a whole field. We name the essentials, so you know exactly what to study."))}
{sec("roadmap", "The roadmap", fig(d_roadmap(), "Part 1 is common to every FDE. Part 2 is the stream you go deep in.") + f"<p>Jump to: {toc}</p>")}
{sec("gantt", "The whole programme on one chart", fig(d_gantt(), "Twelve weeks, part-time. AI native first, and AI used in every area. A proposal: adjust to the group.") + "<p>This chart puts AI native at the front, so it differs from the earlier <a href='/forward-deployed/training/'>12-week training page</a>, which starts with software engineering.</p>")}
{sec("part1", "Part 1: Common", "<p>Six areas, in this order. We start with AI, because it changes how you do every other area.</p>")}
{"".join(area(i + 1, a) for i, a in enumerate(AREAS))}
{sec("part2", "Part 2: Specific", stream_questions() + "<p>Weeks, topics and pictures are on the <a href=\"/forward-deployed/training/\">12-week training page</a>.</p>")}
{sec("groups", "Two groups that run alongside", fig(F.d_thinking(), "The thinking group: one skill a week, weeks 3 to 10.") + fig(T.d_customer(), "The customer-facing group: one skill a week, weeks 2 to 9. Awareness for everyone."))}
{sec("mistakes", "Common learning mistakes", fig(d_mistakes(), "Each one is the ocean in disguise.") + mist)}
{sec("read", "What bigger companies have written", "<p>Company and analyst pieces on the role and its roadmap. Titles are the authors' own; outside links, not our views. <a href='/forward-deployed/industry/'>Our summary of them</a>.</p>" + "<table><tr><th>Source</th><th>Article</th></tr>" + "".join(f"<tr><td>{E(c)}</td><td><a href='{u}' rel='noopener'>{E(t)}</a></td></tr>" for c, t, u in READ) + "</table>")}
{sec("fits", "How the other FDE pages fit", fits)}
</div>"""


def page():
    return F.wrap(URL, "The FDE series: from ocean to pond",
                  "A roadmap for forward deployed engineers: common areas first, starting with becoming AI native, then specific streams, with the essentials and the questions to answer in each area.",
                  [("The series", URL)], body())


def check_links(html):
    import re
    bad = []
    for u in set(re.findall(r'href="(/[^"#]*)', html)):
        p = ROOT / u.strip("/")
        if not (p / "index.html").exists() and not p.is_file() and u != "/":
            bad.append(u)
    return bad


def main():
    html = page()
    out = ROOT / URL.strip("/")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html)
    print(out / "index.html", "missing links:", check_links(html))


if __name__ == "__main__":
    main()
