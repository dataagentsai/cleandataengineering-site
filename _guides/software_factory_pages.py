"""Software Factories, pages 2 to 8 (page 1 is software_factory_idea.py, the hub is software_factories.py).

    python3 _guides/software_factory_pages.py && python3 _site/nav.py

Facts come from: the spec-driven pages on this site (agent and data COE), the AgentTwin and DataTwin guides,
and Anthropic's "The AI-native SDLC playbook" (Louis Claxton, 21 Aug 2026) and "The path to an AI-native
SDLC" (17 Dec 2026), read on 20 Dec 2026. Page 5 says plainly that the mapping is our reading, not Anthropic's.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import sf_kit as sd  # noqa: E402
import software_factories as hub  # noqa: E402

box, t, arrow, svg, WASH, INK = sd.box, sd.t, sd.arrow, sd.svg, sd.WASH, sd.INK
BASE = "/learn/software-factories/"
ORDER = [  # slug, title
    ("factory-idea", "The factory idea"), ("specs", "What goes in: the specs"), ("binding", "Binding"),
    ("twins", "Twins"), ("ai-sdlc", "Spec-driven development and the AI SDLC"),
    ("agent-factory", "The Agent Factory"), ("data-platform-factory", "The Data Platform Factory"),
    ("side-by-side", "Side by side, and build your own"),
    ("on-one-page", "The whole thing on one page"),
    ("cost-factory", "A third factory: cost engineering"),
]


def rect(x, y, w, h, fill="#fff", r=12, dash=False):
    d = ' stroke-dasharray="6 6"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"{d}/>'


def page(i, desc, lede, inner):
    """i = index in ORDER (1 = specs ...). Returns (slug, title, html)."""
    slug, title = ORDER[i]
    no = i + 1
    prev_ = (BASE if i == 0 else f"{BASE}{ORDER[i - 1][0]}/", "Software Factories" if i == 0 else ORDER[i - 1][1])
    nxt = (f"{BASE}{ORDER[i + 1][0]}/", ORDER[i + 1][1]) if i + 1 < len(ORDER) else None
    nav = f'<p style="margin-top:28px">← <a href="{prev_[0]}">{prev_[1]}</a>' + (f' &nbsp;·&nbsp; <a href="{nxt[0]}">Next: {nxt[1]}</a> →' if nxt else "") + "</p>"
    html = f"""<main id="main" class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">Software Factories</a> › {title}</p>
<p class="eyebrow" style="margin-top:22px">Software Factories · page {no} of 11</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
{inner}
{nav}
</main>
"""
    return slug, title, desc, html


def fig(svgs, cap):
    return f'<figure class="sd-fig">{svgs}<figcaption>{cap}</figcaption></figure>'


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="sd-table"><table><tr>{h}</tr>{r}</table></div>'


# ------------------------------------------------------------------ page 2: specs
def fig_layers():
    n = 31
    b = t(415, 28, "Agent Factory", 21, hand=True) + t(775, 28, "Data Platform Factory", 21, hand=True)
    bands = [
        (44, WASH["peri"], "Common concerns", "true for every product", "written once",
         ["AHC: what must exist", "AAC: what must be true", "57 guardrails"], ["DPC: what a platform has", "DAC: 66 testable rules", "22 concerns, each a port"]),
        (184, WASH["rose"], "Domain specifics", "this one product", "written per product",
         ["Agent spec: promises,", "limits and hand-offs", "AgentTwin world"], ["Manifest: sources,", "domains and owners", "DWD: the world to face"]),
        (324, WASH["mint"], "Binding", "this cloud, these tools", "names the products",
         ["Azure, AWS, Databricks", "each concern mapped", "to a product"], ["DBS: the stack", "for example Databricks", "on AWS"]),
    ]
    for y, fill, name, sub, tag, ag, da in bands:
        b += f'<rect x="20" y="{y}" width="960" height="124" rx="16" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
        b += t(40, y + 40, name, 24, hand=True, anchor="start") + t(40, y + 66, sub, 14, anchor="start", fill="#444") + t(40, y + 92, tag, 12.5, anchor="start", bold=True)
        for x, lines in ((415, ag), (775, da)):
            b += rect(x - 160, y + 14, 320, 96)
            for k, ln in enumerate(lines):
                b += t(x, y + 44 + k * 22, ln, 14.5, bold=(k == 0))
    return svg(n, 1000, 480, b, "Three bands of spec, common, domain and binding, with the example specs of the Agent Factory and the Data Platform Factory in each")


def p_specs():
    inner = fig(fig_layers(), "Top to bottom: the further down, the narrower the spec. Only the bottom band names products.") + f"""
<section><p class="eyebrow">Sort every spec</p><h2>Two questions decide where a spec lives</h2>
<p>Does it fit every product, or only this one? Does it name a product or a cloud, or not? Answer both and the spec has one home.</p>
{table(["Kind", "Who writes it", "Changes", "Names a product?", "Used by"], [
    ["Common concerns", "The centre of excellence", "Slowly, with a review", "No", "Every product the factory makes"],
    ["Domain specifics", "The team who owns the product", "Often, as the product learns", "No", "That product only"],
    ["Binding", "The platform architect", "When a cloud or a tool changes", "<b>Yes, and only here</b>", "Every product on that platform"],
])}</section>

<section><p class="eyebrow">Keep them apart</p><h2>What goes wrong when they are mixed</h2>
<div class="sd-cards">
<div class="sd-card peri"><h3>A product name in a common spec</h3><p>Every product now depends on that tool. Moving cloud means editing the whole library.</p></div>
<div class="sd-card rose"><h3>A domain rule in a common spec</h3><p>An insurance rule leaks into a hotel agent. The shared layer stops being shared.</p></div>
<div class="sd-card mint"><h3>A binding detail in a domain spec</h3><p>Each new cloud means reopening every product's spec, one by one.</p></div>
</div></section>

<section><p class="eyebrow">Evidence</p><h2>Specs get better when something is built from them</h2>
<p>When we rebuilt one agent from its specs alone, the first build exposed <b>28 gaps</b> where the spec could not answer a question. After fixing the specs and rebuilding, the fifth run exposed <b>8</b> (spec cycle, runs 3 to 5, 8 October 2026). A gap is fixed in the spec, never only in the code.</p>
<p>More on the method: <a href="/leaders/spec-driven/">agents</a> · <a href="/leaders/spec-driven/data-platform/">data platforms</a>. Next, the bottom band: <a href="{BASE}binding/">binding</a>.</p></section>"""
    return page(1, "The three kinds of spec a software factory takes in: common concerns, domain specifics and binding, with examples from the agent and data factories.",
                "A factory is only as good as what goes into it. Three kinds of spec go in, and they stay apart on purpose.", inner)


# ------------------------------------------------------------------ page 3: binding
def fig_binding():
    n = 32
    b = t(135, 30, "The spec says", 21, hand=True) + t(355, 30, "Port", 21, hand=True)
    for x, name in ((540, "Azure"), (710, "AWS"), (880, "Databricks")):
        b += t(x, 30, name, 21, hand=True)
    rows = [("Keep files", "Blob Storage", "S3", "Unity Catalog volume"),
            ("Hold a secret", "Key Vault", "Secrets Manager", "Secret scopes"),
            ("Call a model", "Foundry models", "Bedrock", "Model Serving")]
    b += rect(450, 44, 520, 4, "#fff") if False else ""
    for k, (need, a, w, d) in enumerate(rows):
        y = 56 + k * 104
        b += box(n, 20, y, 230, 76, WASH["peri"]) + t(135, y + 46, need, 18, hand=True)
        b += arrow(n, f"M255,{y + 38} L300,{y + 38}")
        b += rect(305, y + 12, 100, 52, "#fff", r=26) + t(355, y + 44, "port", 15, bold=True)
        b += arrow(n, f"M410,{y + 38} L452,{y + 38}")
        for x, nm in ((540, a), (710, w), (880, d)):
            b += box(n, x - 76, y + 6, 152, 64, WASH["mint"]) + t(x, y + 44, nm, 13.5)
    b += rect(446, 46, 534, 318, "none", r=14, dash=True)
    b += t(713, 388, "The adapters. This block is the only part that changes when you move.", 15, hand=True)
    return svg(n, 1000, 408, b, "Three needs, each behind a port, each filled by a different product on Azure, AWS and Databricks")


def p_binding():
    inner = fig(fig_binding(), "Illustrative products for three needs. The complete tables are on the binding pages linked below.") + f"""
<section><p class="eyebrow">The idea</p><h2>The spec asks for a job. The binding says who does it.</h2>
<p>A spec says "keep this file somewhere safe" or "hold this secret". It never says which product. A <b>port</b> is the fixed plug that sentence plugs into. An <b>adapter</b> is the piece that fits that plug to one product. Change cloud and you write new adapters. The specs, the product's rules, the tests and the twin's worlds stay as they were.</p>
<div class="sd-cards">
<div class="sd-card butter"><h3>Changes when you move</h3><p>The binding file.</p><p>The adapters behind each port.</p></div>
<div class="sd-card peri"><h3>Stays the same</h3><p>Common concerns and domain specifics.</p><p>Tests, and the twin's pretend worlds.</p></div>
</div></section>

<section><p class="eyebrow">Where it stands</p><h2>Honest status</h2>
<p>The Data Platform Factory is bound to Databricks on AWS first. Azure is bound on paper and its adapters were tested against fakes only, with no real account behind them yet (state of 19 November 2026). Treat any other cloud as designed, not proven, until its page says otherwise.</p>
<p>Full binding tables: <a href="/learn/agent-harness-aws/">the agent harness on AWS</a> · <a href="/learn/data-platform-architecture/aws-databricks/">the data platform on AWS and Databricks</a>. Next: <a href="{BASE}twins/">twins</a>.</p></section>"""
    return page(2, "Binding maps a spec's needs to real products through ports and adapters, so moving cloud changes the adapters and nothing else.",
                "Binding is how the same specs build on different platforms. It is the only place a product is named.", inner)


# ------------------------------------------------------------------ page 4: twins
def fig_twin():
    n = 33
    b = ""
    b += box(n, 20, 66, 200, 190, WASH["rose"]) + t(120, 104, "World", 24, hand=True) + t(120, 126, "description", 24, hand=True)
    for k, ln in enumerate(["a file anyone can read", "who and what exists", "which faults happen"]):
        b += t(120, 160 + k * 22, ln, 13.5)
    b += arrow(n, "M224,160 L284,160")
    b += box(n, 290, 66, 250, 190, WASH["sky"]) + t(415, 104, "The twin", 26, hand=True)
    for k, ln in enumerate(["pretend people, systems", "and files", "planted faults", "a record of every step"]):
        b += t(415, 140 + k * 24, ln, 14.5)
    b += arrow(n, "M544,130 L594,130") + arrow(n, "M594,190 L544,190")
    b += box(n, 600, 66, 190, 190, WASH["butter"]) + t(695, 120, "Software", 24, hand=True) + t(695, 148, "under test", 24, hand=True) + t(695, 196, "the real build,", 13.5) + t(695, 216, "not a mock-up", 13.5)
    b += arrow(n, "M794,160 L844,160")
    b += box(n, 850, 66, 130, 190, WASH["mint"]) + t(915, 104, "Score", 24, hand=True) + t(915, 140, "held", 14.5) + t(915, 164, "caught", 14.5) + t(915, 188, "missed", 14.5)
    b += arrow(n, "M915,266 C915,330 120,330 120,262", dash=True)
    b += t(500, 366, "A miss is fixed in the spec first, then the twin runs again", 15, hand=True)
    return svg(n, 1000, 384, b, "A world description drives a twin, which exercises the software under test; a score comes out and misses go back to the spec")


def p_twins():
    inner = fig(fig_twin(), "The twin is a made-up world, described in a file. Nothing in it is real, so anything can be planted in it.") + f"""
<section><p class="eyebrow">Like a crash-test track</p><h2>Break it here, not in front of customers</h2>
<p>A car is crashed on a track before it is sold. A twin does the same for software: it runs the real build in a pretend world with pretend people, pretend systems, and faults placed on purpose. It is <b>not</b> a digital twin of a real thing. It is invented, which is the point: you can plant a late file or an angry customer on any day you choose.</p></section>

<section><p class="eyebrow">Two twins</p><h2>Same job, different worlds</h2>
{table(["", "AgentTwin", "DataTwin"], [
    ["Pretends", "Customers, tools and their behaviour", "Sources, volumes and a calendar of days"],
    ["Plants", "Tool failures and awkward customers", "Late, duplicate and broken files"],
    ["Judges against", "The promises in the agent's spec", "Four checks: agreement, caught, held, accounted"],
    ["Described by", "A world description for the agent", "The Data World Description (DWD)"],
    ["Status", "Built and published", "Designed; its Studio is built (check its page for the latest)"],
])}
<p>Read more: <a href="/learn/agenttwin/">AgentTwin, explained</a> · <a href="/learn/datatwin/">DataTwin, explained</a>. Both are open. Next: <a href="{BASE}ai-sdlc/">spec-driven development and the AI SDLC</a>.</p></section>"""
    return page(3, "A twin tests a factory's output in a made-up world with planted faults, the way a crash-test track tests a car.",
                "A factory that does not test what it makes is only a fast workshop. In a software factory the test track is a twin.", inner)


# ------------------------------------------------------------------ page 5: AI SDLC
def fig_sdlc():
    n = 34
    stages = [("Plan", "intent.md"), ("Design", "spec.md"), ("Build", "plan.md"), ("Test", "evals/ + CI"), ("Deploy", "REVIEW.md"), ("Maintain", "bands.yaml")]
    ours = [(0, 2, WASH["rose"], "Specs, written once,", "then one per change"), (2, 3, WASH["lilac"], "The factory", "builds from the specs"),
            (3, 4, WASH["sky"], "Twin + evals", "in a made-up world"), (4, 5, WASH["butter"], "Gate", "from the spec"), (5, 6, WASH["mint"], "Fix the spec", "then run again")]
    b = t(500, 26, "The AI-native SDLC: six stages, each commits a file the next one reads", 17, hand=True)
    for k, (nm, art) in enumerate(stages):
        x = 20 + k * 160
        b += (f'<polygon points="{x},46 {x + 140},46 {x + 160},86 {x + 140},126 {x},126 {x + 20},86" fill="{WASH["peri"]}" stroke="{INK}" stroke-width="1.5"/>')
        b += t(x + 82, 93, nm, 22, hand=True)
        b += rect(x + 8, 140, 140, 40, "#fff", r=9) + t(x + 78, 165, art, 12.5, bold=True)
    b += t(500, 226, "Where a software factory sits", 17, hand=True)
    for a, z, fill, l1, l2 in ours:
        x = 20 + a * 160
        w = (z - a) * 160 - 10
        b += box(n, x, 240, w, 84, fill) + t(x + w / 2, 276, l1, 15, hand=True) + t(x + w / 2, 300, l2, 13)
    return svg(n, 1000, 344, b, "Six lifecycle stages with their artifacts, and below them where the specs, factory, twin, gate and feedback sit")


def p_sdlc():
    inner = fig(fig_sdlc(), "Top row: stages and one key file each, as named in Anthropic's playbook. Bottom row: our reading of where a software factory sits. The mapping is ours, not Anthropic's.") + f"""
<section><p class="eyebrow">What Anthropic published</p><h2>Same loop, with an artifact at every stage</h2>
<p>Anthropic describes <a href="https://claude.com/resources/articles/the-ai-native-sdlc-playbook">The AI-native SDLC playbook</a> (Louis Claxton, 21 August 2026) as six non-linear stages: Plan, Design, Build, Test, Deploy and Maintain. Its thesis in two lines: "Every stage commits an artifact the next stage can read." and "The loop keeps running. Human judgement stays above it." A follow-up, <a href="https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start">The path to an AI-native SDLC</a> (17 December 2026), covers where to start.</p>
<p>In the playbook Claude drafts <code>intent.md</code> and <code>spec.md</code>, a person reviews and approves them, and "nothing is implemented without an accepted plan". Rules that must always hold are enforced by hooks, and skills are called advisory. The agent "does everything up to the production gate and nothing past it".</p></section>

<section><p class="eyebrow">Where they meet</p><h2>The same idea, one level up</h2>
{table(["Question", "The playbook", "A software factory adds"], [
    ["What is the spec?", "<code>spec.md</code>, written per change", "Standing specs written once (common, domain, binding). A per-change spec inherits them."],
    ["Where does team knowledge live?", "<code>CLAUDE.md</code> and skills", "Catalogs of rules that each have a test, shared by every product"],
    ["How is it tested?", "Evals from 20 to 50 real tasks, run in CI", "A twin: a made-up world with faults planted before any real task has produced them"],
    ["What guards release?", "A production hook and branch protection", "An ops gate checklist written from the spec before the build"],
    ["What happens after a miss?", "Add an eval per production incident", "Fix the spec first, then rebuild, so the next product cannot repeat it"],
])}
<p>Our reading: the playbook describes the lifecycle one change at a time. A factory is what you get when the specs, the checks and the feedback are kept and reused across many products. The playbook itself has no section on simulated environments or on standing, reusable specs; that is the gap this site fills.</p>
<p>The playbook's own advice agrees with the order we use: agree targets, find the biggest bottleneck, and fix it with one team before scaling. Next: <a href="{BASE}agent-factory/">the Agent Factory</a>.</p></section>"""
    return page(4, "How a software factory fits Anthropic's AI-native SDLC: six stages with committed artifacts, and the standing specs, twin and feedback that make it a factory.",
                "Anthropic's AI-native SDLC playbook and a software factory say the same thing from two heights: specs drive the build, and humans hold the gates.", inner)


# ------------------------------------------------------------------ pages 6 and 7: instances
def fig_instance(n, specs, stations, out, twin, label):
    b = t(145, 36, "Specs in", 23, hand=True) + t(515, 36, "The factory", 23, hand=True) + t(850, 36, "Out, and the twin", 23, hand=True)
    for k, (title, lines, fill) in enumerate(specs):
        y = 56 + k * 120
        b += box(n, 20, y, 250, 104, fill) + t(145, y + 30, title, 20, hand=True)
        for j, ln in enumerate(lines):
            b += t(145, y + 54 + j * 18, ln, 13)
        b += arrow(n, f"M275,{y + 52} L355,{[130, 200, 270][k]}")
    b += box(n, 360, 56, 310, 344, WASH["lilac"])
    for k, (title, sub) in enumerate(stations):
        y = 84 + k * 104
        b += rect(380, y, 270, 82, "#fff") + sd.num(406, y + 41, str(k + 1)) + t(535, y + 36, title, 16.5, bold=True) + t(535, y + 58, sub, 13)
        if k < 2:
            b += arrow(n, f"M515,{y + 84} L515,{y + 102}")
    b += arrow(n, "M675,150 L730,150")
    b += box(n, 735, 56, 250, 130, WASH["butter"]) + t(860, 100, out[0], 22, hand=True) + t(860, 130, out[1], 13.5) + t(860, 150, out[2], 13.5)
    b += arrow(n, "M860,192 L860,232")
    b += box(n, 735, 238, 250, 162, WASH["sky"]) + t(860, 280, twin[0], 22, hand=True)
    for j, ln in enumerate(twin[1:]):
        b += t(860, 308 + j * 22, ln, 13.5)
    b += arrow(n, "M731,320 L674,320", dash=True)
    return svg(n, 1000, 416, b, label)


def p_agent():
    specs = [("Common concerns", ["AHC: what must exist", "AAC: what must be true", "57 guardrails"], WASH["peri"]),
             ("Domain specifics", ["Agent spec: promises,", "limits, hand-offs", "AgentTwin world"], WASH["rose"]),
             ("Binding", ["Azure, AWS, Databricks:", "each concern mapped", "to a product"], WASH["mint"])]
    st = [("Read the specs", "agent spec plus catalogs"), ("Build", "Agent Core Framework"), ("Check", "Eval Harness, ops gate")]
    f = fig_instance(41, specs, st, ("A deployed agent", "claims, concierge, returns", "with its gate evidence"), ("AgentTwin", "pretend customers,", "tools and faults"),
                     "The Agent Factory: catalogs, agent spec and binding go into the Agent Core Framework and Eval Harness, giving an agent that AgentTwin tests")
    inner = fig(f, "The software factory picture with the real names filled in.") + f"""
<section><p class="eyebrow">Which part is which</p><h2>The AgentHarnessSuite, placed on the picture</h2>
{table(["Part", "Role in the factory", "Open"], [
    ["AHC, the AI Harness Catalog", "Input: what an agent's harness must <i>exist</i> to hold", '<a href="https://dataagentsai.github.io/ai-harness-catalog/">catalog</a>'],
    ["AAC, the AI Assurance Catalog", "Input: what must be <i>true</i> of an agent, each rule testable", '<a href="https://dataagentsai.github.io/ai-assurance-catalog/">catalog</a>'],
    ["Agent Harness (reference agent)", "The processing unit: the shared loop, tools, memory, retries, logging and cost metering", '<a href="/learn/agent-harness/">course</a>'],
    ["Eval Harness Framework", "Check station: one way to score behaviour across test tools", '<a href="/learn/eval-harness/">page</a>'],
    ["AgentTwin", "The twin: a pretend world to test in before real people", '<a href="/learn/agenttwin/">guide</a>'],
])}</section>

<section><p class="eyebrow">How it runs</p><h2>One agent, start to finish</h2>
<ol class="sd-steps">
<li><h3>1 · Write</h3><p>The domain team writes the agent spec on top of the catalogs they inherit. Ops writes its targets, alerts and runbooks into the spec first.</p></li>
<li><h3>2 · Build and check</h3><p>The agent is built on the shared harness. Every promise in the spec becomes a test.</p></li>
<li><h3>3 · Face the twin</h3><p>AgentTwin runs it against customers and faults. A miss is fixed in the spec first.</p></li>
<li><h3>4 · Gate and ship</h3><p>The ops gate checklist is signed off from the spec. Every agent built also feeds findings back to the suite.</p></li>
</ol>
<p>Where the agents are: <a href="/ai-engineering/vertical-agents/">Agents in industries</a>. Binding: <a href="/learn/agent-harness-aws/">on AWS</a>. Next: <a href="{BASE}data-platform-factory/">the Data Platform Factory</a>.</p></section>"""
    return page(5, "The Agent Factory: AHC, AAC, the Agent Harness, Eval Harness and AgentTwin placed on the software factory picture.",
                "The Agent Harness Suite is an agent factory. Here are its parts, on the same picture as every other factory.", inner)


def p_data():
    specs = [("Common concerns", ["DPC: what a platform has", "DAC: 66 testable rules", "22 concerns, each a port"], WASH["peri"]),
             ("Domain specifics", ["Manifest: sources,", "domains, owners", "DWD: the world to face"], WASH["rose"]),
             ("Binding", ["DBS: the stack,", "for example Databricks", "on AWS"], WASH["mint"])]
    st = [("Read the specs", "catalog, manifest and binding"), ("Build", "Data Platform Suite"), ("Check", "assurance rules on every load")]
    f = fig_instance(42, specs, st, ("A data platform", "pipelines from source to", "gold and the semantic layer"), ("DataTwin", "pretend sources, late,", "duplicate and broken files"),
                     "The Data Platform Factory: platform catalog, manifest and binding go into the Data Platform Suite, giving a platform that DataTwin tests")
    inner = fig(f, "The same picture as the Agent Factory, with the data names filled in.") + f"""
<section><p class="eyebrow">Which part is which</p><h2>The Data Platform Suite, placed on the picture</h2>
{table(["Part", "Role in the factory"], [
    ["DPC, Data Platform Catalog", "Input: what every data platform must have, behind ports any product can fill"],
    ["DAC, Data Assurance Catalog", "Input: what must always be true of the data, such as \"a rerun never doubles a number\", each with a test"],
    ["Manifest and DWD", "Input: this company's sources, domains and owners, and the world the platform must face"],
    ["DBS, the binding", "Input: which stack does each concern; the only part that names products"],
    ["Data Platform Suite", 'The processing unit: ingestion, silver, gold and the semantic layer. <a href="/learn/data-platform-suite/">Explained, picture to code</a>'],
    ["DataTwin", 'The twin: plants late, duplicate and broken files before go-live. <a href="/learn/datatwin/">DataTwin, explained</a>'],
])}</section>

<section><p class="eyebrow">Why the same shape matters</p><h2>What carries over from the Agent Factory</h2>
<ul>
<li>Moving platform means writing a new binding; the manifest and the rules stay.</li>
<li>Each metric is defined once, so two dashboards cannot show two numbers for the same thing.</li>
<li>When a number turns out wrong, the spec is fixed first, so no later data product repeats it.</li>
</ul>
<div class="sd-answer"><p><b>Where it stands.</b> The platform code is public as a snapshot: <a href="https://github.com/dataagentsai/data-platform-suite">data-platform-suite</a>. DataTwin the tool is designed and only its Studio is built (state of 31 October 2026), so read its status box before relying on it. Databricks on AWS is bound first; other clouds are designed, not proven.</p></div>
<p>The leader's view: <a href="/leaders/spec-driven/data-platform/">spec-driven development for data platforms</a>. Next: <a href="{BASE}side-by-side/">side by side, and build your own</a>.</p></section>"""
    return page(6, "The Data Platform Factory: DPC, DAC, the manifest, DBS, the Data Platform Suite and DataTwin placed on the software factory picture.",
                "The Data Platform Suite is a data platform factory. Same picture, different contents.", inner)


# ------------------------------------------------------------------ page 8: side by side + own
def fig_blank():
    n = 35
    b = t(145, 34, "Your specs", 22, hand=True) + t(515, 34, "Your factory", 22, hand=True) + t(850, 34, "Your twin", 22, hand=True)
    for k, q in enumerate(["What must hold for", "every product?", ""]):
        pass
    qs = [("Common concerns?", "what must hold for every product"), ("Domain specifics?", "what is unique to one product"), ("Binding?", "which tools do each job")]
    for k, (a, c) in enumerate(qs):
        y = 56 + k * 100
        b += rect(20, y, 250, 80, "#fff", dash=True) + t(145, y + 36, a, 18, hand=True) + t(145, y + 58, c, 12.5, fill="#444")
        b += arrow(n, f"M275,{y + 40} L360,{[118, 178, 248][k]}")
    b += rect(365, 56, 300, 280, "#fff", dash=True) + t(515, 150, "Processing unit?", 22, hand=True) + t(515, 180, "what reads the specs", 13.5, fill="#444") + t(515, 200, "and makes the thing", 13.5, fill="#444")
    b += arrow(n, "M670,150 L730,150")
    b += rect(735, 56, 245, 110, "#fff", dash=True) + t(857, 108, "What comes out?", 20, hand=True)
    b += arrow(n, "M857,172 L857,212")
    b += rect(735, 218, 245, 118, "#fff", dash=True) + t(857, 262, "What is the", 20, hand=True) + t(857, 286, "pretend world?", 20, hand=True)
    b += arrow(n, "M731,280 L669,280", dash=True)
    return svg(n, 1000, 350, b, "A blank software factory template with questions in each box")


def p_side():
    inner = f"""
<section><p class="eyebrow">Side by side</p><h2>Two factories, five answers each</h2>
{table(["", "Agent Factory", "Data Platform Factory"], [
    ["What goes in?", "AHC, AAC, guardrails, agent spec, binding", "DPC, DAC, manifest, DWD, DBS"],
    ["What does the work?", "Agent Harness and reference agent", "Data Platform Suite"],
    ["What comes out?", "A deployed agent", "A data platform: pipelines to semantic layer"],
    ["How is it tested?", "AgentTwin and Eval Harness", "DataTwin and the assurance rules"],
    ["What flows back?", "Findings into each member of the suite", "Fixes into the catalogs and manifest"],
])}
<p>Both follow <a href="{BASE}factory-idea/">the factory idea</a>, keep their specs in <a href="{BASE}specs/">three layers</a>, name products only in the <a href="{BASE}binding/">binding</a>, and test in a <a href="{BASE}twins/">twin</a>.</p></section>

<section><p class="eyebrow">Build your own</p><h2>A blank factory</h2>
{fig(fig_blank(), "Fill every dashed box. An empty one is a gap: for example, a team with no twin has a workshop with a faster tool.")}
<p>Where this could go next is open. One candidate is a cost-engineering factory: cost rules as common concerns, one company's usage as the domain, and a replayed month of usage as the twin. It is an idea, not a built factory. <a href="{BASE}cost-factory/">Page 10 draws it.</a></p></section>

<section><p class="eyebrow">Is it a factory yet?</p><h2>Six checks</h2>
<ul class="sd-check">
<li><span class="box">✓</span><span>Are the rules written down, with an owner, and shared by more than one product?</span></li>
<li><span class="box">✓</span><span>Do common, domain and binding specs live in separate places?</span></li>
<li><span class="box">✓</span><span>Can you name the one place that mentions a product or cloud?</span></li>
<li><span class="box">✓</span><span>Does a twin run the real build in a made-up world with planted faults?</span></li>
<li><span class="box">✓</span><span>When a miss happens, is the spec fixed before the code?</span></li>
<li><span class="box">✓</span><span>Is the second product measurably cheaper than the first?</span></li>
</ul></section>

<section><p class="eyebrow">Where to start</p><h2>Three steps, smallest first</h2>
<ol class="sd-steps">
<li><h3>1 · Write down the common concerns</h3><p>Take your last two products. List what was true of both. That list is your first common spec.</p></li>
<li><h3>2 · Isolate the binding</h3><p>Move every product name into one file. Now moving platform is a smaller job.</p></li>
<li><h3>3 · Build the smallest twin</h3><p>One made-up world, one planted fault, one score. Grow it from there.</p></li>
</ol>
<p>This is also how the AI-native SDLC says to begin: one team, one bottleneck, then scale. See <a href="{BASE}ai-sdlc/">page 5</a>. <a href="{BASE}">Back to Software Factories</a>.</p></section>"""
    return page(7, "The Agent Factory and the Data Platform Factory side by side, plus a blank template and six checks for building your own software factory.",
                "The two factories answer the same five questions. A third factory only has to answer them too.", inner)


# ------------------------------------------------------------------ page 9: everything on one page
def p_one():
    rows = [
        ["Software factory", "The idea: specs in, a processing unit, software out, a twin to test it", f'<a href="{BASE}factory-idea/">page 1</a>'],
        ["Spec-driven development", "The method: the spec is the source of truth, code and tests follow it", '<a href="/leaders/spec-driven/">for leaders</a> · <a href="' + BASE + 'ai-sdlc/">AI SDLC</a>'],
        ["Common concerns / domain / binding", "The three layers of spec; only the binding names products", f'<a href="{BASE}specs/">specs</a> · <a href="{BASE}binding/">binding</a>'],
        ["AHC and AAC", "Agent catalogs: what a harness must exist to hold, and what must be true", '<a href="https://dataagentsai.github.io/ai-harness-catalog/">AHC</a> · <a href="https://dataagentsai.github.io/ai-assurance-catalog/">AAC</a>'],
        ["Agent Harness", "Agent processing unit: loop, tools, memory, retries, cost metering", '<a href="/learn/agent-harness/">course</a>'],
        ["Eval Harness", "Agent check station: one way to score behaviour", '<a href="/learn/eval-harness/">page</a>'],
        ["AgentTwin", "Agent twin: pretend customers, tools and faults", '<a href="/learn/agenttwin/">guide</a>'],
        ["DPC and DAC", "Data catalogs: what a platform has, and testable rules for the data", f'<a href="{BASE}data-platform-factory/">page 7</a>'],
        ["Data Platform Suite", "Data processing unit: ingestion, silver, gold, semantic layer", '<a href="/learn/data-platform-suite/">explained</a>'],
        ["DataTwin", "Data twin: late, duplicate and broken files planted before go-live", '<a href="/learn/datatwin/">guide</a>'],
    ]
    inner = fig(hub.fig_factory(), "The whole idea in one drawing.") + f"""
<section><p class="eyebrow">Read this page if you read only one</p><h2>The short version</h2>
<div class="sd-answer"><p>A <b>software factory</b> reads <b>specs</b> and builds <b>software</b>. Specs come in three layers: rules true of every product, facts about one business, and a binding that names the cloud and tools. A <b>twin</b> tests the output in a pretend world. When the twin finds a gap, the spec is fixed first and the factory runs again.</p>
<p><b>Spec-driven development</b> is how the factory is run. The <b>Agent Harness suite</b> and the <b>Data Platform Suite</b> are two factories built this way.</p></div></section>

<section><p class="eyebrow">Every part, placed</p><h2>What each name is</h2>
{table(["Name", "What it is in the factory", "Open"], rows)}</section>

<section><p class="eyebrow">The two factories</p><h2>Same shape, different contents</h2>
{fig(hub.fig_two(), "Agent Factory above, Data Platform Factory below. Side by side detail is on page 8.")}</section>

<section><p class="eyebrow">What a factory buys you</p><h2>Four reasons to work this way</h2>
<div class="sd-cards">
<div class="sd-card peri"><h3>Reuse</h3><p>Common concerns are written once. The second product costs less than the first.</p></div>
<div class="sd-card rose"><h3>Portability</h3><p>Change the binding and the same specs build on another cloud.</p></div>
<div class="sd-card mint"><h3>Proof</h3><p>The twin and the checks give evidence, not opinion, that the software holds.</p></div>
<div class="sd-card butter"><h3>Learning</h3><p>Every miss is fixed in the spec, so the next product never repeats it.</p></div>
</div></section>

<section><p class="eyebrow">Where to go next</p><h2>Deeper pages</h2>
<p>Start at <a href="{BASE}factory-idea/">the factory idea</a> and read in order, or jump to <a href="{BASE}agent-factory/">the Agent Factory</a>, <a href="{BASE}data-platform-factory/">the Data Platform Factory</a>, or <a href="{BASE}side-by-side/">build your own</a>. <a href="{BASE}">Back to Software Factories</a>.</p></section>"""
    return page(8, "Software factories, spec-driven development, the Agent Harness suite and the Data Platform Suite explained together on one page.",
                "One page for the whole set: the idea, the three spec layers, the twin, and where each of our suites fits.", inner)


# ------------------------------------------------------------------ page 10: cost-engineering factory (a proposal)
def p_cost():
    specs = [("Common concerns", ["Cost rules: small files,", "shuffle, skew, UDFs,", "idle compute"], WASH["peri"]),
             ("Domain specifics", ["One company: its jobs,", "owners, budgets and", "a month of usage"], WASH["rose"]),
             ("Binding", ["Where usage is read:", "Databricks, AWS or", "Azure billing"], WASH["mint"])]
    st = [("Read the specs", "rules, usage and binding"), ("Detect", "find waste per job and owner"), ("Check", "savings proven on replay")]
    f = fig_instance(43, specs, st, ("A cost report", "ranked fixes with a", "saving and an owner each"), ("Usage replay", "last month's usage with", "a fix applied"),
                     "A proposed cost-engineering factory: cost rules, company usage and a binding go into a detector, giving a ranked report that a replay of usage tests")
    inner = fig(f, "The same factory picture with cost names filled in. This is a proposal, not a built factory.") + f"""
<section><p class="eyebrow">Status</p><h2>What is built and what is not</h2>
<div class="sd-answer"><p>The pattern is proven by the two factories before it. This page applies it to cost. The anti-pattern rules (small files, excess shuffle, skew, Python UDFs, too many partitions, misused collect) exist as working detectors. The shared catalog, the company-specific layer, the binding and the replay twin are <b>not yet built</b>. Treat this page as a plan.</p></div></section>

<section><p class="eyebrow">Which part is which</p><h2>The cost factory, placed on the picture</h2>
{table(["Factory part", "In a cost factory", "Status"], [
    ["Common concerns", "A catalog of cost rules true for every platform, each with a threshold and a test", "Rules exist as detectors; catalog to write"],
    ["Domain specifics", "One company's jobs, owners, budgets and unit-cost targets", "To build per company"],
    ["Binding", "Which billing and usage source feeds the rules: Databricks, AWS or Azure", "To build, one adapter per source"],
    ["Processing unit", "Detectors that read usage and name the waste, the owner and the saving", "Working prototypes"],
    ["Twin", "Replay a past month of usage with a fix applied, and compare the bill", "To build"],
    ["What flows back", "A fix that did not save money changes the rule or its threshold first", "Process, once the twin exists"],
])}</section>

<section><p class="eyebrow">Why a factory and not a report</p><h2>What the pattern adds</h2>
<ul>
<li>A one-off review finds waste once. A factory keeps the rules, so next quarter's check costs little.</li>
<li>The replay twin turns "this should save money" into a number before anyone changes production.</li>
<li>Moving from one cloud to another means a new binding. The rules stay.</li>
</ul>
<p>Background reading: <a href="/learn/data-platform-cost-best-practices/">cost best practices</a> and <a href="/learn/databricks-compute/">Databricks compute and cost</a>. Use the <a href="{BASE}side-by-side/">six checks</a> to see how far from a factory it is. <a href="{BASE}">Back to Software Factories</a>.</p></section>"""
    return page(9, "A proposed third software factory for cost engineering: cost rules, company usage and a binding, tested by replaying past usage.",
                "The factory pattern applied to cloud cost. A plan, with what exists and what does not marked on every part.", inner)


def main():
    for build in (p_specs, p_binding, p_twins, p_sdlc, p_agent, p_data, p_side, p_one, p_cost):
        slug, title, desc, html = build()
        hub.shell(title, desc, f"https://cleandataengineering.ai{BASE}{slug}/", html, ROOT / "learn" / "software-factories" / slug / "index.html")


if __name__ == "__main__":
    main()
