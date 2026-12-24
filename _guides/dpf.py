"""The Data Platform Factory section at /data-platform-factory/ (hub, one-pager, story, architecture, design, industries,
status, ROI calculator). The slide deck is dpf_deck.py.

    python3 _guides/dpf.py && python3 _guides/dpf_deck.py && python3 _site/nav.py && python3 _site/seo.py

Facts (24 Dec 2026): counts come from ~/data-platform-catalog and ~/data-platform-suite (36 ADRs, 44 ports, 22 concerns,
3 slices, 11 twin scenario files, about 21,000 lines in src/dataplatform, 1,600+ test functions). The per-concern levels
are the 13 Nov engine check in ~/clean-data-engineering/TODO.md; refresh them when that table moves. Retail and
hospitality are PROPOSED (the shop-orders slice is spec plus a run to silver only); every page says so.
Writing rule: no client or employer names; no invented market, price or saving numbers (the ROI page's defaults are
labelled placeholders the reader replaces).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import software_factories as hub  # noqa: E402
import dpf_figs as F  # noqa: E402

BASE = "/data-platform-factory/"
EXTRA_CSS = """
  .dpf-lede2 { font-size:18px; max-width:760px; }
  .dpf-status { display:inline-block; font-size:12px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; border:1.5px solid var(--ink); border-radius:999px; padding:1px 10px; margin-right:6px; }
  .st-built { background:var(--mint-wash); } .st-part { background:var(--butter-wash); } .st-plan { background:var(--rose-wash); } .st-none { background:#fff; }
  .dpf-note { border:1.5px dashed var(--ink); border-radius:var(--wob); padding:12px 18px; background:#fff; margin:18px 0; }
  .dpf-grid2 { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:16px; margin-top:12px; }
  .roi-in { display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:10px 22px; margin:12px 0; }
  .roi-in label { display:flex; flex-direction:column; font-size:14px; gap:3px; }
  .roi-in input { font:inherit; padding:7px 9px; border:1.5px solid var(--ink); border-radius:8px; background:#fff; }
  .roi-out { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin:14px 0; }
  .roi-out div { border:var(--line); border-radius:var(--wob); padding:12px 16px; background:var(--mint-wash); }
  .roi-out b { display:block; font-size:26px; font-family:'Patrick Hand',cursive; }
  .onepager h2 { font-size:22px; margin:16px 0 4px; }
  @media print { .sidepanel, .topbar, header, footer, .crumbs, .noprint { display:none !important; } body { font-size:12px; } .sd-fig { break-inside:avoid; } }
"""
hub.CSS += EXTRA_CSS

PAGES = [  # slug, title, one line, length
    ("one-pager", "One page", "The whole idea, the proof and the status on a single printable page.", "1 minute"),
    ("story", "The story in five minutes", "Problem, idea, how it works, proof, next industry, in plain words with pictures.", "5 minutes"),
    ("usp", "Our USP: what we do differently", "Three things we do that the other routes do not do together, rated on 18 criteria for every persona, with our weak spots shown.", "10 minutes"),
    ("simulation", "Simulation: a week of the platform", "A three-minute interactive week in a simulated company. Flip protection off and on and watch what reaches the dashboard, with all 68 concerns shown working.", "3 minutes"),
    ("deck", "The slide deck", "One deck, cut to 5, 15, 30 or 60 minutes. Presenter notes on every slide.", "5 to 60 minutes"),
    ("architecture", "Architecture", "The factory's parts, the platform it builds, ports and adapters, clouds, and what is built.", "25 minutes"),
    ("big-picture", "The big picture: every concern", "One drawing of every functional and non-functional concern, coloured by how much is built, with the tables behind it.", "10 minutes"),
    ("inputs-outputs", "Inputs, libraries and outputs", "What goes into the factory, what is reused and never regenerated, and what comes out.", "10 minutes"),
    ("platform-coverage", "What the cloud already does", "All 22 cross-cutting concerns: what the platform covers, what our libraries add, what is left per platform.", "15 minutes"),
    ("testing", "Testing, production readiness and DataTwin", "The 17 kinds of test, what blocks a release, and the ordered list of what stands between today and production.", "20 minutes"),
    ("design", "Design", "How a platform is made, how a release is judged, ten decisions that shape every platform.", "25 minutes"),
    ("industries", "One factory, many industries", "What stays and what changes for retail, hospitality, manufacturing and clinical.", "15 minutes"),
    ("status", "Status and roadmap", "What is built, what is not, and the six checks for whether this is truly a factory.", "10 minutes"),
    ("options", "Your options for a data platform", "Seven ways a company can get a data platform, compared on time, cost, quality and risk, with ours rated honestly.", "10 minutes"),
    ("why-projects-fail", "Why data platform projects fail, and how we win", "What goes wrong at every phase, which routes suffer most, what the factory does about each, and what it cannot fix.", "15 minutes"),
    ("measures", "Measures: how a platform proves itself", "195 candidate measures across every concern, persona and lifecycle stage, with a rating approach where raw values and evidence come before any grade.", "15 minutes"),
    ("roi", "ROI calculator", "Put in your own numbers and see build cost, run cost and payback. Nothing leaves your browser.", "10 minutes"),
]
TITLES = {s: t for s, t, _, _ in PAGES}


def fig(svgs, cap):
    return f'<figure class="sd-fig">{svgs}<figcaption>{cap}</figcaption></figure>'


def table(head, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="sd-table {cls}"><table><tr>{h}</tr>{r}</table></div>'


def st(kind):
    label, cls = {"built": ("Built", "st-built"), "part": ("Partly built", "st-part"), "plan": ("Proposed", "st-plan"), "none": ("Not built", "st-none")}[kind]
    return f'<span class="dpf-status {cls}">{label}</span>'


def cards(items):
    return '<div class="sd-cards">' + "".join(f'<div class="sd-card {c}"><h3>{h}</h3>{p}</div>' for c, h, p in items) + "</div>"


def page(slug, title, desc, lede, inner, eyebrow="Data Platform Factory"):
    nav = f'<p style="margin-top:28px"><a href="{BASE}">← Data Platform Factory: all materials</a></p>'
    html = f"""<main id="main" class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Data Platform Factory</a> › {title}</p>
<p class="eyebrow" style="margin-top:22px">{eyebrow}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
{inner}
{nav}
</main>
"""
    out = ROOT / BASE.strip("/") / slug / "index.html" if slug else ROOT / BASE.strip("/") / "index.html"
    hub.shell(title, desc, f"https://cleandataengineering.ai{BASE}{slug + '/' if slug else ''}", html, out)


STATUS_NOTE = ("<div class='dpf-note'><b>Read this first.</b> The platform, the specs and the twin are real and published. "
               "Retail and hospitality are <b>proposed</b>: the shop-orders slice is specified and run to the silver layer, and no hospitality slice exists yet. "
               "Only Databricks on AWS and the Free Edition have been run for real; Azure is bound on paper and tested against fakes. "
               "The self-healing and agent parts are designed, not built. <a href='" + BASE + "status/'>Full status</a>.</div>")


# ================================================================== hub
def p_hub():
    rows = "".join(f'<div class="sd-card {c}"><span class="lbl">{ln}</span><h3><a href="{BASE}{s}/">{ti}</a></h3><p>{one}</p></div>'
                   for (s, ti, one, ln), c in zip(PAGES, ["butter", "mint", "peri", "rose", "lilac", "butter", "mint", "peri", "rose", "lilac", "butter", "mint", "peri", "rose", "lilac", "butter", "mint", "peri"]))
    inner = fig(F.factory(), "The whole idea: specs in, a data platform out, a simulated company that tests it, and every gap fixed in the spec.") + f"""
<section><p class="eyebrow">The idea in four lines</p><h2>Every company builds the same platform again. A factory builds it once, then adapts it.</h2>
<ul>
<li><b>The problem.</b> Ingest, clean, model, govern, serve: every company writes the same pipelines and meets the same failures, a late file, a resent file, a renamed column.</li>
<li><b>The idea.</b> Write down what any platform must have and must guarantee. Describe each company as data. Name the cloud in one place. Generate the platform from those.</li>
<li><b>The proof.</b> A simulated company plants those failures before go-live. A release gate blocks any change whose numbers it cannot explain.</li>
<li><b>The reuse.</b> A new industry changes the company description, the metrics and the incidents. The engine, the rules and the gate stay.</li>
</ul></section>

<section><p class="eyebrow">Materials, by length</p><h2>Start with the length you have</h2>
<div class="sd-cards">{rows}</div></section>
{STATUS_NOTE}
<section><p class="eyebrow">Behind it</p><h2>Where the parts live</h2>
{table(["Part", "What it is", "Where"], [
    ["Data Platform Suite", "The platform code: ingestion, silver, gold, semantic layer, run log, twin", '<a href="https://github.com/dataagentsai/data-platform-suite">data-platform-suite</a> · <a href="/learn/data-platform-suite/">explained, picture to code</a>'],
    ["Data Platform Catalog", "The specs: assurance rules, platform catalog, manifests, bindings, decision records, worked slices", '<a href="https://github.com/dataagentsai/data-platform-catalog">data-platform-catalog</a>'],
    ["DataTwin", "The simulated company and the release gate", '<a href="/learn/datatwin/">DataTwin guide</a>'],
    ["The method", "Spec-driven development and software factories", '<a href="/learn/software-factories/">Software Factories</a> · <a href="/leaders/spec-driven/data-platform/">for leaders</a>'],
])}</section>"""
    page("", "Data Platform Factory", "A data platform built the way a factory builds a product: from written specs, on any cloud, tested in a simulated company before go-live. Materials from one page to a full deck.",
         "Build a company's data platform from specs, prove it in a simulated company before go-live, and reuse the factory for the next industry.", inner)


# ================================================================== one-pager
def p_one():
    inner = f"""<div class="onepager">
<section><h2>The problem</h2>
<p>Every company builds the same data platform from scratch, and meets the same failures: files that arrive late or twice, columns renamed without warning, two dashboards with two answers. What the platform must do lives in people's heads. Moving cloud means a rebuild.</p></section>
<section><h2>The idea</h2>
<p>A <b>Data Platform Factory</b>. Three things go in: <b>common specs</b> (what any platform must have and must guarantee, written once), a <b>company description</b> (sources, datasets, metrics, as data), and a <b>binding</b> (which cloud and tools, named in one place). A <b>platform suite</b> reads them and produces a working platform. A <b>twin</b>, a simulated company, breaks it on purpose before go-live, and a <b>release gate</b> blocks any change whose numbers it cannot explain.</p></section>
{fig(F.factory(58), "Specs in, a platform out, a simulated company that tests it.")}
<section><h2>What exists today</h2>
{table(["Part", "Today", "Status"], [
    ["Platform suite", "About 21,000 lines; ingestion, silver (13 standard stages), gold, semantic layer, run log; 1,600+ test functions", st("built")],
    ["Specs", "36 decision records, 44 ports, about 90 testable assurance rules, 22 concerns", st("built")],
    ["Twin and gate", "Simulated company with an answer key; 11 planted-incident scenarios; release gate on clones", st("part")],
    ["Worked industries", "Manufacturing (tyre maker) and clinical trial run end to end on a laptop; both on Databricks Free Edition", st("built")],
    ["Retail, hospitality", "Shop orders specified and run to silver; hospitality not started", st("plan")],
    ["Clouds", "Databricks on AWS first; Azure bound and tested against fakes", st("part")],
    ["Self-healing and agents", "Designed, not built", st("none")],
])}</section>
<section><h2>One factory, many industries</h2>
<p><b>Stays:</b> the spine, the 22 concerns, the assurance rules, the engine, the twin, the gate. <b>Changes:</b> sources, the business model, metric definitions, planted incidents, regulator rules, sometimes one connector.</p></section>
<section><h2>What we will prove next</h2>
<p>That the second platform costs far less than the first. We will build retail and hospitality slices from the same factory, time every step, and publish the ratio. Until then the claim is a hypothesis, not a result.</p>
<p class="noprint"><a href="{BASE}">All materials</a> · <a href="{BASE}story/">Five-minute story</a> · <a href="{BASE}deck/">Deck</a> · Print this page to save it as a PDF.</p></section>
</div>"""
    page("one-pager", "Data Platform Factory on one page", "One printable page: the problem, the idea, what exists today, and what comes next for the Data Platform Factory.",
         "The problem, the idea, what exists and what comes next, on one printable page.", inner)


# ================================================================== story
def p_story():
    inner = f"""<section><p class="eyebrow">1 · The problem</p><h2>The same platform, rebuilt every time</h2>
<p>Pick any two companies. Both need to bring data in from their systems, clean it, keep its history, shape it for the business and put one agreed number in front of a manager. Both write that by hand. Both discover the same traps in production: a supplier file sent twice, a column renamed overnight, an old change arriving after a new one.</p>
<p>The knowledge of how to handle these lives with a few engineers. When they leave, or when the company changes cloud, much of it goes with them.</p></section>

<section><p class="eyebrow">2 · The idea</p><h2>Do what a car factory does</h2>
<p>A workshop makes each car by hand. A factory writes the safety rules, the drawings and the tooling down once, so the second car costs less. We apply that to data platforms.</p>
{fig(F.factory(59), "Three kinds of spec go in. A platform comes out. A twin tests it.")}</section>

<section><p class="eyebrow">3 · What goes in</p><h2>Specs, in three layers that stay apart</h2>
{fig(F.spec_stack(), "From the reason for a decision down to the product that fills a port. Only the bottom row names a product.")}
<p>Because only the bottom layer names products, moving cloud means writing a new binding. The rules, the company's description and the tests stay as they are.</p></section>

<section><p class="eyebrow">4 · What comes out</p><h2>A platform, from source to dashboard</h2>
{fig(F.spine(), "Seven stages in three services, one control plane, 22 concerns that cut across every stage.")}
<p>One metadata store says what to load and how to treat it. The same code runs every dataset, so adding a dataset is adding a description, not writing a pipeline.</p></section>

<section><p class="eyebrow">5 · The proof</p><h2>Break it before the business does</h2>
<p>The twin is a simulated company with a known answer key. It sends a file twice, deletes rows at the source, renames a column, delivers an old change after a new one. The platform must notice each and the numbers must still match the answer key. Before any change reaches production, the release gate runs it on clones and blocks it if a number moves without an explanation.</p>
{fig(F.gate(), "The release gate, in four steps.")}</section>

<section><p class="eyebrow">6 · The next industry</p><h2>What changes, and what does not</h2>
{fig(F.swap(), "The left side is built once. The right side is where each industry's knowledge goes.")}
<p>Details for retail, hospitality, manufacturing and clinical are on <a href="{BASE}industries/">one factory, many industries</a>.</p></section>

<section><p class="eyebrow">7 · Honest status</p><h2>What is real, and what is still a claim</h2>
{STATUS_NOTE}
<p><b>The claim still to prove:</b> the second platform costs far less than the first. We will measure it and publish the ratio.</p>
<p>Next: <a href="{BASE}deck/">the slide deck</a> · <a href="{BASE}architecture/">architecture</a> · <a href="{BASE}design/">design</a> · <a href="{BASE}roi/">ROI calculator</a>.</p></section>"""
    page("story", "The Data Platform Factory story, in five minutes", "Problem, idea, inputs, outputs, proof, the next industry and honest status of the Data Platform Factory, in plain words and pictures.",
         "Seven short steps, each led by one picture. Read it in about five minutes.", inner, "Data Platform Factory · five minutes")


# ================================================================== architecture
LEVELS = [  # concern, name, level, note
    ("X1", "Metadata and control", "DB"), ("X2", "Orchestration", "Partial"), ("X3", "Contracts and schema change", "DB"), ("X4", "Data quality", "DB"),
    ("X5", "Profiling", "Laptop"), ("X6", "Reconciliation", "DB"), ("X7", "Lineage", "Laptop"), ("X8", "Observability", "DB"), ("X9", "Freshness and SLOs", "Laptop"),
    ("X10", "Cost and FinOps", "Partial"), ("X11", "Security and access", "Offline"), ("X12", "Privacy and personal data", "Laptop"),
    ("X13", "Governance and semantics", "Offline"), ("X14", "Audit and run log", "DB"), ("X15", "Replay and backfill", "DB"),
    ("X16", "Environments and CI/CD", "Partial"), ("X17", "Testing", "Laptop"), ("X18", "Resilience and recovery", "Laptop"),
    ("X19", "Performance", "DB"), ("X20", "Self-healing", "None"), ("X21", "Agent assistance", "None"), ("X22", "Simulation", "DB"),
]
LEVEL_HELP = {"DB": ("built", "Proven on Databricks Free Edition"), "Laptop": ("part", "Built and tested locally"), "Offline": ("part", "Tested against stand-ins, never deployed"),
              "Partial": ("part", "Partly built"), "None": ("none", "Not built")}


def p_arch():
    lv = "".join(f'<tr><td>{c}</td><td>{n}</td><td>{st(LEVEL_HELP[l][0])} {LEVEL_HELP[l][1]}</td></tr>' for c, n, l in LEVELS)
    count = {k: sum(1 for _, _, l in LEVELS if l == k) for k in LEVEL_HELP}
    inner = f"""<div class="dpf-note"><b>Written for architects and engineers.</b> Every claim here is checkable in the public repositories; decision records are cited by number.</div>
<section><p class="eyebrow">1 · The factory</p><h2>Inputs, a processing unit, an output, a check station</h2>
{fig(F.factory(60), "The factory at a glance.")}
{table(["Part", "Role", "Lives in", "Status"], [
    ["Common specs: DAC, DPC", "What must be true, and what must exist (ports and capabilities). No product names", "data-platform-catalog", st("built")],
    ["Company description: DPM, DWD, ODCS contracts", "This company's datasets, gold tables, metrics, platform settings, and its simulated world", "catalog slices, one folder per company", st("built")],
    ["Binding: DBS", "Which product fills each port: an engine layer plus a cloud layer, composed into a stack", "catalog dbs/", st("part")],
    ["Processing unit", "Metadata store, ingestion, silver stages, gold harness, semantic layer, run log, observability", "data-platform-suite", st("built")],
    ["Twin and gate", "Simulated company with an oracle; scenarios; release gate on clones", "suite twin/ and world/", st("part")],
    ["Realms", "Deployable bundles per stack: Databricks, AWS with Databricks, Azure with Databricks", "suite realms/", st("part")],
])}</section>

<section><p class="eyebrow">2 · What it builds</p><h2>The platform</h2>
{fig(F.spine(), "Sources to experiences, three services, a control plane, 22 concerns.")}
<ul>
<li><b>Service A, acquire.</b> Push sources land files; pull sources go to bronze through a mover outside the engine. Bronze is raw and append-only. Silver passes thirteen standard stages: typed, deduplicated, contract enforced, history kept, bad rows quarantined (ADR-002, 007, 031, 033).</li>
<li><b>Service B, model.</b> Silver stays source-aligned; conforming happens in gold (ADR-001). Surrogate keys are deterministic hashes (ADR-004). History dimensions are joined as of the event (ADR-005). Facts are tables rebuilt by window (ADR-006).</li>
<li><b>Service C, serve.</b> Metrics are defined once in the semantic layer and certified before any conversation interface may use them (ADR-022).</li>
<li><b>Control plane.</b> A relational metadata store reached only through procedures (ADR-010). Everything a pipeline needs is read from it at run time, so a new dataset is a manifest, not code (ADR-019).</li>
</ul></section>

<section><p class="eyebrow">3 · Ports and adapters</p><h2>One kernel, many clouds</h2>
<p>The kernel talks only to <b>ports</b>: fixed plugs such as a table, a secret, a file store, a run log. An <b>adapter</b> fits a port to one product. There are 44 ports and 48 adapter modules in the suite today (DuckDB, Spark, Delta, PostgreSQL, Databricks, AWS and test fakes). Every adapter must pass its port's contract test table (ADR-020), so a new adapter is accepted by tests, not by trust.</p>
<p>Binding has two layers (ADR-014): an <b>engine</b> layer (for example Databricks) and a <b>cloud</b> layer (AWS or Azure), composed by a <b>stack</b>. Tables sit behind a table port, so the table format is itself a binding choice (ADR-027). One catalog is the record; other engines federate over an open protocol (ADR-028).</p>
<div class="dpf-grid2">
<div class="sd-card peri"><h3>Rule that keeps it honest</h3><p>A linter fails the build if a product name appears anywhere except a binding file. The dependency runs one way: bindings may name obligations; obligations never name a product.</p></div>
<div class="sd-card butter"><h3>A second cloud is bound before agnosticism is claimed</h3><p>ADR-036. Azure is bound on paper with adapters tested against fakes. It is not claimed as proven until a real account has run it.</p></div>
</div></section>

<section><p class="eyebrow">4 · Runtime</p><h2>What an operator sees</h2>
<ul>
<li>One run id is the trace id, so a single run can be followed through every layer.</li>
<li>Every hop stamps its time, so delay is reported end to end and per hop (ADR-034).</li>
<li>A bad load is recovered by voiding it and rerunning from bronze (ADR-025); retention is set per dataset, and reload starts from the nearest correct copy (ADR-029).</li>
<li>Owners judge; observability reports are pushed by runs (ADR-024).</li>
<li>Run log, file outcomes and a configuration fingerprint are recorded on every batch.</li>
</ul></section>

<section><p class="eyebrow">5 · Where the platform stands, concern by concern</p><h2>{count['DB']} proven on Databricks, {count['Laptop'] + count['Offline'] + count['Partial']} partly, {count['None']} not built</h2>
<p>From the engine check of 13 November 2026 (concerns against code, tests and realms). Levels: <b>proven on Databricks Free Edition</b>; <b>built and tested locally</b> (laptop); <b>tested against stand-ins but never deployed</b> (offline); <b>partly built</b>; <b>not built</b>. This table is updated when the check is re-run.</p>
<div class="sd-table"><table><tr><th>No.</th><th>Concern</th><th>Level</th></tr>{lv}</table></div></section>

<section><p class="eyebrow">6 · Agents</p><h2>Where AI helps, and where it may not</h2>
<p>The design says <b>agents propose, gates decide</b>, and agents follow the same kernel as everything else (ADR-023). They may draft manifests, suggest rules, triage failures and write documents, by opening changes that the release gate judges. They never touch production directly. This agent plane is <b>designed and not yet built</b>; the platform works without it.</p></section>"""
    page("architecture", "Data Platform Factory: architecture", "The factory's parts, the platform it builds, ports and adapters, clouds, runtime and per-concern status, with decision records cited.",
         "The parts of the factory, the platform it builds, how it stays cloud-neutral, and exactly how much of it is built.", inner, "Data Platform Factory · architecture")


# ================================================================== design
ADRS = [
    ("001", "Silver stays source-aligned; conforming happens in gold", "Silver is a faithful, typed copy of each source. Business conforming is done once, in gold, so a source change does not ripple into every consumer."),
    ("004", "Surrogate keys are deterministic hashes", "The same business key always gets the same surrogate, so a rebuild or a replay never changes a key."),
    ("005", "History dimensions join as of the event", "A sale is joined to the customer or product as it was on the day, not as it is now."),
    ("009", "Quality severity sets the action", "A rule's severity, not an engineer's mood, decides whether a row is flagged, quarantined or stops the load."),
    ("010", "The metadata store is a relational database, reached only through procedures", "Configuration is data. Unknown keys are refused. Nobody edits it by hand."),
    ("013", "I/O only at the edges; stages are pure functions", "The thirteen stages can be tested with plain tables in and out, which is why the test suite is large and fast."),
    ("019", "Domains are data; one manifest drives every cloud", "This is what lets one engine serve several industries."),
    ("023", "Agents propose, gates decide", "AI may draft; only the checks and the gate may pass a change."),
    ("025", "Recover a bad load by voiding it and rerunning from bronze", "No manual surgery on silver. A bad batch is voided and rebuilt."),
    ("036", "A second cloud is bound before agnosticism is claimed", "We do not say it runs anywhere until a second cloud has been bound and tested."),
]
TWIN = [("Same delivery arrives again", "duplicate refused; totals equal the answer key"), ("Rows deleted at the source", "marked deleted, not counted as current"),
        ("An old change arrives after a newer one", "one current row, newest status, no overlaps"), ("A column is renamed", "the load stops and names the column; no nulls loaded"),
        ("A partner file is late", "freshness breach raised; downstream windows not marked complete"), ("A file is resent", "recognised as already loaded"),
        ("A promised date is corrected later", "history kept; as-of joins still right"), ("A change feed drops rows", "reconciliation catches the gap"),
        ("A stream is replayed", "no double counting"), ("A new dealer appears late", "a placeholder member now, the real one when it arrives")]


def p_design():
    adr = "".join(f"<tr><td>ADR-{n}</td><td><b>{ti}</b></td><td>{why}</td></tr>" for n, ti, why in ADRS)
    tw = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in TWIN)
    inner = f"""<section><p class="eyebrow">1 · The line</p><h2>How a platform for a new industry is made</h2>
{fig(F.line(), "Steps 1 and 2 take an industry's knowledge. Steps 3 to 6 are the same every time.")}
{table(["Step", "What happens", "What you produce", "Who"], [
    ["1 Discover", "List the sources, their owners, the questions the business asks and the numbers that must agree", "A source list, a metric list, owners", "Data architect, domain lead"],
    ["2 Describe", "Write a contract per table (ODCS) and a manifest per dataset, gold table and metric", "YAML files, no code", "Data engineer, analytics engineer"],
    ["3 Bind", "Pick the stack: engine layer plus cloud layer; mark what the platform covers and who fills any gap", "A stack file", "Platform architect"],
    ["4 Build", "Generate pipelines and the deployable bundle; write only the part no product covers", "A bundle, plus the small delta", "Data engineer"],
    ["5 Twin", "Write the company's world: its clock, change feeds and its incident calendar; run it with an answer key", "A world file, a run report", "Data engineer, domain lead"],
    ["6 Release", "Run each change through the gate on clones of production; operate with owners judging", "A passed or blocked release", "Everyone, by the same rules"],
])}</section>

<section><p class="eyebrow">2 · The twin</p><h2>What the simulated company throws at the platform</h2>
<p>These are the incident kinds planted in the worked worlds today. Each has a pass condition checked against the answer key, not opinion.</p>
<div class="sd-table"><table><tr><th>Incident planted</th><th>What must happen</th></tr>{tw}</table></div>
<p>When a real failure happens in production, the learning loop turns it into a new pending scenario file, so the same failure cannot return unnoticed.</p></section>

<section><p class="eyebrow">3 · The gate</p><h2>How a release is judged</h2>
{fig(F.gate(), "The gate compares a change with the answer key and with production.")}
<p>The gate's comparison is pure code and its tables sit behind two ports, one in memory for tests and one on Databricks shallow clones. The Databricks adapter's contract rows are <b>pending until a workspace is bound</b>; the gate is proven on the in-memory adapter.</p></section>

<section><p class="eyebrow">4 · Ten decisions that shape every platform</p><h2>The reasons, in plain words</h2>
<p>There are 36 decision records. These ten are the ones a reader most often asks about.</p>
<div class="sd-table"><table><tr><th>Record</th><th>Decision</th><th>Why it matters</th></tr>{adr}</table></div></section>

<section><p class="eyebrow">5 · Assurance</p><h2>Rules that can fail</h2>
<p>The assurance catalog (DAC) holds about 90 obligations. Each names how it is enforced, and the build refuses an obligation with no test or recorded waiver. The catalog begins from the tested checks of an earlier open project, and keeps their ids. A rule is a sentence such as "a rerun never doubles a number", with a test that fails if it does.</p></section>

<section><p class="eyebrow">6 · Who does what</p><h2>Seven roles, one spec library</h2>
<p>A small data centre of excellence writes the common specs once. Each role writes the part only they know: data architect, platform architect, data engineering lead, analytics engineer and others. See <a href="/leaders/spec-driven/data-platform/">spec-driven development for data platforms</a>.</p></section>"""
    page("design", "Data Platform Factory: design", "How a platform for a new industry is made in six steps, what the simulated company plants, how a release is judged, and ten decisions that shape every platform.",
         "How a platform is made, how it is proved, and the decisions behind both.", inner, "Data Platform Factory · design")


# ================================================================== industries
def p_ind():
    inner = f"""<section>{fig(F.swap(), "The factory is built once. Each industry fills the right-hand side.")}
<div class="dpf-note"><b>Status of each column.</b> Manufacturing (a tyre maker) and clinical trials are {st("built")}: specified, simulated and run end to end on the local engine, and on Databricks Free Edition. Retail is {st("part")}: one clothing shop's orders are specified and run to silver. Hospitality is {st("plan")}: researched, not yet specified.</div></section>

<section><p class="eyebrow">Side by side</p><h2>What each industry brings</h2>
{table(["", "Retail " + st("part"), "Hospitality " + st("plan"), "Manufacturing " + st("built"), "Clinical trial " + st("built")], [
    ["Typical sources", "Point of sale, web orders, stock system, promotions, supplier feeds", "Property management system, booking engine, channel manager, restaurant till, housekeeping", "ERP orders and deliveries, plant execution system, lab system, partner files, press sensors", "Trial database, lab results, safety reports, site feeds"],
    ["What one row is", "A sale line, a stock position, a price", "A reservation, a room night, a folio line", "A production run, an order line, a reading", "A visit, a lab result, an event"],
    ["Hard history", "Prices and promotions change; products renumbered; returns", "Bookings modified, cancelled and rebooked; rates loaded late", "Promised dates corrected; materials copied short", "Corrections to data already locked"],
    ["Core gold tables", "Sales, stock snapshot, product and store dimensions", "Room-night revenue, stays, property, room type and channel dimensions", "Sales, on-time-in-full, scrap, dealer and material dimensions", "Out-of-range labs, visits, subject dimensions"],
    ["Headline metrics", "Sales, margin, sell-through, stock cover", "Occupancy, average daily rate, revenue per available room, pickup, cancellations", "On-time-in-full, scrap rate, sell-out", "Query rate, out-of-range rate, enrolment"],
    ["Incidents to plant", "Duplicate store batch, late store file, price corrected after the fact, SKU renumbering, new store opens late", "Reservation changed after check-in, cancel then rebook, rate loaded late, night-audit cut-off, property on a different system", "11 kinds planted today, e.g. sell-out file late, lab column renamed", "12 kinds planted today"],
    ["Regulation", "Card data rules, privacy", "Guest personal data, retention", "Quality and traceability", "Patient privacy, audit trail"],
    ["Likely new connector", "Point-of-sale and e-commerce feeds; possibly streaming", "Property-system extracts, often files or APIs per vendor", "Built for the worked world", "Built for the worked world"],
])}
<p class="small">Built columns are the specified slices: tyre maker 15 contracts, 20 manifests, a 14-day world with 11 incidents; clinical trial 16 contracts, 21 manifests, 12 incidents. Retail and hospitality entries are the plan for the next slices, based on the usual systems and standard industry measures, and will change when a real buyer's systems are known.</p></section>

<section><p class="eyebrow">What a new industry takes</p><h2>Work packages, in order</h2>
{table(["#", "Package", "Reused or new", "Evidence it is done"], [
    ["1", "Source and metric discovery with a domain lead", "New, per industry", "Signed-off source list and metric list"],
    ["2", "Contracts and manifests for each dataset", "New data, same format", "Pass the schema and lint checks"],
    ["3", "Gold models: facts and dimensions", "New SQL or code per table, same harness", "Gold tables equal the answer key"],
    ["4", "The company's world and incident calendar", "New data, same simulator", "All planted incidents handled"],
    ["5", "Binding", "Reused if the stack exists", "Stack coverage file shows no unexplained gap"],
    ["6", "A new connector, if the source is unusual", "New code, behind an existing port", "Adapter passes the port's contract tests"],
    ["7", "Regulator rules as assurance obligations", "New obligations, same catalog", "Each has a test or a recorded waiver"],
])}
<p>We will time each package on the retail slice and the hospitality slice and compare with the tyre and clinical slices. That table is the proof that the factory's second product costs less. It does not exist yet.</p></section>

<section><p class="eyebrow">Honest limits</p><h2>Where a new industry may push back</h2>
<ul>
<li><b>Streaming-heavy retail.</b> Point-of-sale streams need a stream path; streaming is built for one sensor stream and its restart handling is parked.</li>
<li><b>Vendor-specific hospitality extracts.</b> Each property system has its own export. Expect a connector per vendor.</li>
<li><b>Some engine code names the worked industries.</b> A few day-by-day runners reference the tyre and clinical worlds. Generalising them is on the list.</li>
<li><b>Gold models are per industry.</b> The harness is shared, but each industry's tables are written once for that industry.</li>
</ul>
<p>Related: <a href="/verticals/retail/">retail</a> and <a href="/verticals/hospitality/">hospitality</a> industry pages, <a href="{BASE}status/">status and roadmap</a>.</p></section>"""
    page("industries", "One factory, many industries", "What stays the same and what changes when the Data Platform Factory builds a platform for retail, hospitality, manufacturing or clinical trials, with honest status.",
         "The factory stays. The company description, the metrics and the incidents change.", inner, "Data Platform Factory · industries")


# ================================================================== status
def p_status():
    inner = f"""<section><p class="eyebrow">Facts, 24 December 2026</p><h2>What is built</h2>
{table(["Measure", "Value", "Where to check"], [
    ["Platform code", "About 21,000 lines in the platform package; 1,600+ test functions across 140+ test files", "data-platform-suite"],
    ["Decision records", "36", "data-platform-catalog/adr"],
    ["Ports", "44, with 48 adapter modules in the suite", "catalog dpc/ports.yaml; suite adapters/"],
    ["Assurance rules", "About 90, each naming how it is enforced", "catalog dac/"],
    ["Cross-cutting concerns", "22", "catalog core/concerns.yaml"],
    ["Worked slices", "3: shop orders (to silver), tyre maker, clinical trial", "catalog slices/"],
    ["Twin scenarios", "11 incident scenario files, plus the learning loop that adds more", "suite twin/scenarios"],
    ["Stacks bound", "Databricks Free Edition; AWS with Databricks; Azure with Databricks (fakes only)", "catalog dbs/stacks"],
])}</section>

<section><p class="eyebrow">The test</p><h2>Is it truly a factory? Six checks</h2>
{table(["Check", "Today", "Answer"], [
    ["Are the rules written down, with an owner, and shared by more than one product?", "Yes: assurance and platform catalogs shared by three worked slices", st("built")],
    ["Do common, domain and binding specs live in separate places?", "Yes", st("built")],
    ["Can you name the one place that mentions a product or cloud?", "Yes: binding files; a linter fails the build otherwise", st("built")],
    ["Does a twin run the real build in a made-up world with planted faults?", "Yes for two industries; a compressed calendar fits the incidents into a short run (built for the clinical world)", st("part")],
    ["When a miss happens, is the spec fixed before the code?", "Followed as a rule; evidence is in the decision records", st("part")],
    ["Is the second product measurably cheaper than the first?", "Not measured yet. This is the claim to prove", st("none")],
])}</section>

<section><p class="eyebrow">Not built yet</p><h2>The honest gaps</h2>
<ul>
<li><b>No production deployment.</b> Development runs on Databricks Free Edition; no company's production platform runs on the factory yet.</li>
<li><b>Self-healing and the agent plane</b> (concerns 20 and 21) are designed only.</li>
<li><b>Right to be forgotten</b> (privacy erasure) has no implementation.</li>
<li><b>Access as code</b> is tested offline and not yet deployed to the catalog.</li>
<li><b>Semantic layer</b> is the thinnest stage: a port with little behind it.</li>
<li><b>Real accounts</b> on AWS and Azure beyond the Free Edition profile are pending.</li>
<li><b>No licence</b> is chosen yet for the public code.</li>
</ul></section>

<section><p class="eyebrow">Roadmap</p><h2>In order, with no dates promised</h2>
{table(["#", "Milestone", "Proves"], [
    ["1", "Choose and add a licence; publish the materials", "Others can use and cite the work"],
    ["2", "Extend the shop-orders slice to gold and metrics; record the days taken", "A retail platform from the factory, with a measured effort"],
    ["3", "Write the hospitality slice from the same format; record the days taken", "The second-industry cost ratio"],
    ["4", "Run the stack on a real AWS account and on a real Azure account", "Cloud portability is shown, not claimed"],
    ["5", "One design-partner pilot on a real company's data", "It works outside a simulation"],
    ["6", "Build the agent plane behind the gate", "AI assists without weakening the checks"],
])}
<p>Other pages: <a href="{BASE}roi/">ROI calculator</a> · <a href="{BASE}industries/">industries</a> · <a href="{BASE}architecture/">architecture</a>.</p></section>"""
    page("status", "Data Platform Factory: status and roadmap", "What is built in the Data Platform Factory with counts, six checks for whether it is truly a factory, honest gaps, and the roadmap in order.",
         "What exists, what does not, and what has to be shown next.", inner, "Data Platform Factory · status")


# ================================================================== ROI
ROI_JS = r"""
<script>
(function(){
  var ids=["ds","dsNew","rate","dHand","dFac","fHandTeam","fHandMonths","fFacDays","inc","incHours","incCost","incCut","fee","feeRun","move"];
  function v(i){return parseFloat(document.getElementById(i).value)||0;}
  function fmt(x){return Math.round(x).toLocaleString();}
  function calc(){
    var rate=v("rate"), ds=v("ds"), dsNew=v("dsNew");
    // Build, once: foundation + initial datasets
    var foundHand=v("fHandTeam")*v("fHandMonths")*21*rate;
    var foundFac=v("fFacDays")*rate;
    var buildHand=foundHand+ds*v("dHand")*rate;
    var buildFac=foundFac+ds*v("dFac")*rate+v("fee");
    // Each year: new datasets, incidents, run fee
    var incHand=v("inc")*12*(v("incHours")*rate/8+v("incCost"));
    var incFac=incHand*(1-v("incCut")/100);
    var growHand=dsNew*v("dHand")*rate, growFac=dsNew*v("dFac")*rate;
    var yrHand=growHand+incHand, yrFac=growFac+incFac+v("feeRun");
    // Cloud move once in 3 years (optional)
    var mv=v("move");
    var moveHand=mv>0?(ds+3*dsNew)*v("dHand")*rate*(mv/100):0;
    var moveFac=mv>0?v("fFacDays")*rate*0.5:0;
    var tHand=buildHand+3*yrHand+moveHand, tFac=buildFac+3*yrFac+moveFac;
    var save=tHand-tFac;
    var roi=tFac>0?(save/tFac)*100:0;
    var yrSave=yrHand-yrFac, up=buildFac-buildHand;
    var payback = up<=0?0:(yrSave>0? up/(yrSave/12):NaN);
    set("oHand",fmt(tHand)); set("oFac",fmt(tFac)); set("oSave",fmt(save));
    set("oRoi", isFinite(roi)? Math.round(roi)+"%" : "n/a");
    set("oPay", up<=0 ? "From the first month" : (isFinite(payback)? Math.round(payback*10)/10+" months":"not within 3 years"));
    set("oBuild",fmt(buildHand)+" vs "+fmt(buildFac));
    var rows="";
    [[0.5,"Cautious: factory gives half the saving you entered"],[1,"Your inputs"],[1.25,"Optimistic: one quarter more saving"]].forEach(function(s){
      rows+="<tr><td>"+s[1]+"</td><td>"+fmt(save*s[0])+"</td></tr>";
    });
    document.getElementById("sens").innerHTML=rows;
  }
  function set(i,x){document.getElementById(i).textContent=x;}
  ids.forEach(function(i){document.getElementById(i).addEventListener("input",calc);});
  calc();
})();
</script>"""


def num(i, label, val, hint=""):
    return f'<label>{label}<input id="{i}" type="number" value="{val}" min="0" step="any"><span class="small">{hint}</span></label>'


def p_roi():
    inner = f"""<div class="dpf-note"><b>These numbers are placeholders, not results.</b> Every starting value below is an illustration so the sums run. Replace each with your own figure. The factory columns will be replaced with measured values from our pilot builds when they exist. Nothing you type leaves your browser. Use any currency.</div>

<section><p class="eyebrow">1 · Your situation</p><h2>What you have today</h2>
<div class="roi-in">
{num("ds", "Datasets to bring in at the start", 40, "tables or feeds from your sources")}
{num("dsNew", "New datasets added each year", 15, "")}
{num("rate", "Cost of one engineer-day", 400, "fully loaded, in your currency")}
{num("dHand", "Engineer-days to build one dataset by hand", 8, "ingest, clean, history, tests, docs")}
{num("fHandTeam", "Engineers to build the common framework by hand", 4, "retries, logging, quality, run log, lineage")}
{num("fHandMonths", "Months they take", 6, "")}
{num("inc", "Data incidents a month that reach the business", 6, "late, duplicate or wrong numbers")}
{num("incHours", "Engineer-hours to fix each one", 10, "")}
{num("incCost", "Business cost of each one", 500, "wasted time, reruns, bad decisions")}
{num("move", "Share of pipelines rebuilt if you change cloud (%)", 0, "0 if you will not move in 3 years")}
</div></section>

<section><p class="eyebrow">2 · What the factory changes</p><h2>Assumptions to challenge</h2>
<div class="roi-in">
{num("dFac", "Engineer-days per dataset with the factory", 2, "a description, not a pipeline. To be measured")}
{num("fFacDays", "Engineer-days to set up the framework with the factory", 40, "binding, first run, twin")}
{num("incCut", "Fewer incidents reaching the business (%)", 50, "the twin catches many before go-live. To be measured")}
{num("fee", "One-off cost of the factory engagement", 0, "your quote; enter it")}
{num("feeRun", "Yearly cost of support or licence", 0, "your quote; enter it")}
</div></section>

<section><p class="eyebrow">3 · Result over three years</p><h2>Build cost, run cost, payback</h2>
<div class="roi-out">
<div><span class="small">Three-year cost, by hand</span><b id="oHand">0</b></div>
<div><span class="small">Three-year cost, with the factory</span><b id="oFac">0</b></div>
<div><span class="small">Saving</span><b id="oSave">0</b></div>
<div><span class="small">Saving as a share of the factory-side cost</span><b id="oRoi">0</b></div>
<div><span class="small">Payback</span><b id="oPay">0</b></div>
<div><span class="small">Up-front build, hand vs factory</span><b id="oBuild" style="font-size:19px">0</b></div>
</div>
<div class="sd-table"><table><tr><th>If the factory delivers...</th><th>Three-year saving</th></tr><tbody id="sens"></tbody></table></div>
<p class="small">Sums: build = framework + datasets x days x rate (+ the factory's fee). Each year = new datasets x days x rate + incidents x 12 x (hours x rate / 8 + business cost) x (1 - reduction) + support. Cloud move = share rebuilt x all datasets x hand days x rate, against half the framework set-up days with the factory. Return = saving divided by the three-year cost with the factory.</p></section>

<section><p class="eyebrow">How to make it credible</p><h2>Replace guesses with measurements</h2>
<ol>
<li><b>Time your own last three datasets.</b> From request to trusted number, in engineer-days. Use the median, not the best.</li>
<li><b>Count last quarter's incidents</b> from tickets: how many, how long, who was pulled in.</li>
<li><b>Pilot one dataset family</b> with the factory and time it the same way. Replace the factory columns with that.</li>
<li><b>Keep the unmeasurable out.</b> Faster decisions and trust are real, but a number you cannot defend weakens the number you can.</li>
</ol>
<p>What the factory does not change: the cost of the cloud itself, the licences of your engine, or the time your domain experts spend explaining the business. See <a href="{BASE}status/">status</a> for what is proven.</p></section>
{ROI_JS}"""
    page("roi", "Data Platform Factory: ROI calculator", "Enter your own numbers to compare building a data platform by hand with building it in the Data Platform Factory: three-year cost, saving, return and payback. Runs in your browser.",
         "Your numbers in, three-year cost out. Every starting value is a placeholder.", inner, "Data Platform Factory · ROI")


# ================================================================== inputs, libraries, outputs
def p_io():
    inner = f"""{fig(F.io(), "Inputs on the left, reusable libraries in the middle, small generated outputs on the right.")}
<section><p class="eyebrow">The rule</p><h2>Generate the small part. Import the big part.</h2>
<p>The factory does not write a new pipeline for every company. The processing code, the thirteen silver stages, the gold harness, the adapters and the tests are <b>libraries</b>, written once and versioned. A company's description configures them at run time from a metadata store (ADR-010, ADR-019). The generator produces only what must differ per company: job definitions, table definitions and views. That is why a new dataset is a description, and why the output is safe to regenerate.</p></section>

<section><p class="eyebrow">Inputs</p><h2>What you give the factory</h2>
{table(["Input", "What it is", "Written by", "Reused by"], [
    ["Contract per table", "Columns, types, key, grain, quality rules, freshness, retention, in the open ODCS format", "Data engineer with the source owner", "Only this company"],
    ["Manifest per dataset, gold table and metric", "How each dataset is loaded; how each fact and dimension is built; how each metric is defined", "Data and analytics engineers", "Only this company"],
    ["Platform settings", "Environments, schedules, tolerances, retention, registered configuration keys", "Platform architect", "Only this company"],
    ["The company's world", "A simulated version of the company: its clock, change feeds, and calendar of incidents", "Data engineer with a domain lead", "Only this company, but the simulator is shared"],
    ["Industry pack " + st("plan"), "Gold models, rules and incident kinds common to one industry, so a second retailer starts from the first", "The factory team, from each built company", "Every company in that industry"],
    ["Stack choice", "Which engine and which cloud: the binding", "Platform architect", "Every company on that stack"],
])}
<p class="small">The industry pack is the one piece not yet formalised. Today a company's gold models sit beside its manifests (tyre and clinical each have their own). Lifting what two companies in one industry share into a pack is part of the retail and hospitality work.</p></section>

<section><p class="eyebrow">Libraries</p><h2>What is reused every time and never generated</h2>
{table(["Library", "What it holds", "Proof it is reusable"], [
    ["Kernel and stages", "Run planning, 13 standard silver stages, history handling, quarantine", "Two industries run on it unchanged"],
    ["Gold harness", "Builds dimensions with hash keys and as-of joins, and facts by window recompute", "Tyre and clinical gold both use it"],
    ["Adapters", "48 modules, one product per port: Spark, Delta, DuckDB, PostgreSQL, Databricks, AWS", "Each passes its port's contract test table"],
    ["Assurance tests", "A test for each rule in the catalog, or a written waiver", "Counted: 47 of 89 rules named in tests on 13 Nov"],
    ["Twin engine and gate", "The simulator, the answer key, the scenario format, the release gate", "Same engine drives both worlds"],
    ["Observability", "Run log, lineage events, freshness, per-hop timing, operations page", "Run id is the trace id"],
])}</section>

<section><p class="eyebrow">Outputs</p><h2>What comes out, per company</h2>
{table(["Output", "What it is", "Regenerate safely?"], [
    ["Deployable bundle", "Job definitions, schedules and infrastructure for the chosen stack, from a generator per realm", "Yes"],
    ["Table definitions and metadata rows", "Tables per layer; the metadata store loaded from the manifests", "Yes, through the loader"],
    ["Metric views and dashboards", "The semantic layer from the metric manifests; dashboards over the run tables", "Yes"],
    ["Run evidence and proof report", "Every layer compared with the answer key; verdicts carry a run id", "Each run adds its own"],
    ["Generated documentation", "A guided explanation of the platform and, per dataset, a plain-text explanation of its manifest, with no model and no network", "Yes"],
])}
<p>Where each concern is done by the platform and where by our libraries: <a href="{BASE}platform-coverage/">what the cloud already does</a>.</p></section>"""
    page("inputs-outputs", "Data Platform Factory: inputs, libraries and outputs", "What goes into the Data Platform Factory, which libraries are reused and never regenerated, and what comes out for each company.",
         "What goes in, what is reused every time, and what comes out.", inner, "Data Platform Factory · inputs and outputs")


# ================================================================== platform coverage
GROUPS = [("Run it", "Does it run safely, every day?", ["X1", "X2", "X15", "X16", "X17", "X18"]), ("Trust it", "Can I trust the number?", ["X3", "X4", "X5", "X6"]),
          ("See it", "Can I see what happened and what it cost?", ["X7", "X8", "X9", "X10", "X19"]), ("Guard it", "Who may see and change what?", ["X11", "X12", "X13", "X14"]),
          ("Let it help itself", "Can it help fix itself, safely?", ["X20", "X21", "X22"])]
CONCERN_NAME = {c: n for c, n, _ in LEVELS}
STACKS = [("aws-databricks", "Databricks on AWS"), ("azure-databricks", "Databricks on Azure"), ("free-edition", "Databricks Free Edition")]


def coverage(stack):
    import re
    path = Path.home() / "data-platform-catalog" / "dbs" / "stacks" / f"{stack}.COVERAGE.md"
    per, tot = {}, {"full": 0, "part": 0, "none": 0}
    for line in path.read_text().splitlines():
        m = re.match(r"\| (X\d+) ", line)
        if not m:
            continue
        cov = line.split("|")[4]
        k = "full" if "covers it" in cov else "part" if "part" in cov else "none"
        per.setdefault(m.group(1), {"full": 0, "part": 0, "none": 0})[k] += 1
        tot[k] += 1
    return per, tot


LEGEND = ('<p style="display:flex;gap:18px;flex-wrap:wrap;align-items:center;margin:8px 0;font-size:14px">'
          '<span><i style="display:inline-block;width:22px;height:14px;background:#DDF0E4;border:1.5px solid #1F1F1F;border-radius:4px;vertical-align:-2px"></i> <b>Green</b>: the platform does it</span>'
          '<span><i style="display:inline-block;width:22px;height:14px;background:#FFF0CC;border:1.5px solid #1F1F1F;border-radius:4px;vertical-align:-2px"></i> <b>Yellow</b>: the platform does part, our library fills the gap</span>'
          '<span><i style="display:inline-block;width:22px;height:14px;background:#F8E1EC;border:1.5px solid #1F1F1F;border-radius:4px;vertical-align:-2px"></i> <b>Pink</b>: the platform has nothing, our library supplies it</span></p>')


def bar(c):
    n = sum(c.values()) or 1
    seg = lambda k, col: f'<span style="display:inline-block;height:20px;width:{100 * c[k] / n:.1f}%;background:{col};border-right:1px solid #1F1F1F"></span>' if c[k] else ""
    return f'<span style="display:flex;border:1.5px solid #1F1F1F;border-radius:6px;overflow:hidden;min-width:200px">{seg("full", "#DDF0E4")}{seg("part", "#FFF0CC")}{seg("none", "#F8E1EC")}</span>'


def p_platform():
    per, tot = coverage("aws-databricks")
    n = sum(tot.values())
    pc = lambda k: round(100 * tot[k] / n)
    groups = ""
    for g, q, ids in GROUPS:
        rows = "".join(f"<tr><td>{c}</td><td>{CONCERN_NAME[c]}</td><td>{bar(per[c])}</td><td>{per[c]['full']} · {per[c]['part']} · {per[c]['none']}</td></tr>" for c in ids)
        groups += f'<h3>{g}: <span class="small">{q}</span></h3><div class="sd-table"><table><tr><th>No.</th><th>Concern</th><th>Who does it</th><th>Ports: platform · part · ours</th></tr>{rows}</table></div>'
    comp = "".join(f"<tr><td>{nm}</td><td>{bar(coverage(sid)[1])}</td><td>{coverage(sid)[1]['full']} · {coverage(sid)[1]['part']} · {coverage(sid)[1]['none']}</td></tr>" for sid, nm in STACKS)
    inner = f"""<section><div class="sd-answer"><p><b>Can the cloud do all of this by itself? No.</b> On Databricks on AWS, the platform covers <b>{pc('full')}%</b> of the {n} concern-and-port pairs fully, covers <b>{pc('part')}%</b> in part, and has nothing for <b>{pc('none')}%</b>. The platform does its own jobs well: storage, compute, orchestration, identity, keys, network, catalog, lineage. It does not do the cross-cutting jobs: contract enforcement, reconciliation, replay, evidence, simulation. Those are what the factory's libraries supply.</p></div></section>

<section><p class="eyebrow">How to read the bars</p><h2>Three colours, three owners</h2>
<div class="sd-cards">
<div class="sd-card mint"><h3>Green: the platform does it</h3><p>Use it, bind to it, write nothing. Example: orchestration, secrets, keys, network.</p></div>
<div class="sd-card butter"><h3>Yellow: the platform does part</h3><p>Use its part; our library fills the gap behind the same port. Example: writing tables, quarantine, run log.</p></div>
<div class="sd-card rose"><h3>Pink: the platform has nothing</h3><p>Our library supplies it, written once. Example: contract enforcement, reconciliation, the clock for replay and simulation.</p></div>
</div>
<p>The third question, <b>what is left per platform</b>, is the adapter. Our library's gap-filling code sits behind a port, so on a new platform the part to write is the adapter for each port, plus the binding. The two other stacks show how the bars move.</p></section>

<section><p class="eyebrow">Across platforms</p><h2>The same ports, three stacks</h2>
{LEGEND}<div class="sd-table"><table><tr><th>Stack</th><th>Who does it</th><th>Ports: platform · part · ours</th></tr>{comp}</table></div>
<p class="small">Azure is bound on paper and tested against fakes. The Free Edition has no account-level groups and fewer cloud services, so more falls to our libraries. Counts are generated from each stack's coverage file; each row is one concern on one port. A count is not an effort estimate: one pink row can be small and one yellow row large.</p></section>

<section><p class="eyebrow">All 22 cross-cutting concerns</p><h2>Concern by concern, on Databricks on AWS</h2>
<p>A concern is "cross-cutting" because it touches every stage of the spine, from source to dashboard. These are the 22 that every platform must handle. Each bar is split by the colours below; the numbers are ports in each colour.</p>
{LEGEND}
{groups}</section>

<section><p class="eyebrow">What this means</p><h2>Why the factory is still needed on a good platform</h2>
<ul>
<li>A strong platform removes the infrastructure work. It does not remove the work of making numbers trustworthy: contracts, reconciliation, replay, evidence.</li>
<li>That remaining work is the same for every company, so it is written once, in libraries.</li>
<li>Every binding says what the platform covers and who fills the gap, so "use the platform first, build only the delta" is checkable, not a slogan.</li>
<li>Where the platform improves, a yellow or pink row turns green, and our library shrinks. The factory is designed to give way to the platform.</li>
</ul>
<p>Source: the binding files in <a href="https://github.com/dataagentsai/data-platform-catalog">data-platform-catalog</a>, <code>dbs/stacks/*.COVERAGE.md</code>, generated by <code>scripts/coverage.py</code>. See also <a href="{BASE}inputs-outputs/">inputs, libraries and outputs</a>.</p></section>"""
    page("platform-coverage", "What the cloud already does: 22 concerns", "Which of the 22 cross-cutting data platform concerns Databricks and the cloud already cover, which the factory's reusable libraries fill, and what is left per platform, from the binding files.",
         "A good platform does its own jobs. The cross-cutting jobs that make numbers trustworthy are the factory's.", inner, "Data Platform Factory · platform coverage")


# ================================================================== testing and production readiness
TESTS = [
    ("A. Is the code right?", [("Static checks", "Does the code break a known rule before it runs?", "part", "Secret scan missing in the new workflow"), ("Unit tests", "Does each function give the right output for each listed case?", "built", "1,269 passed on 15 Nov"),
                                ("Contract tests", "Does every adapter behind a port behave the same?", "built", "One case table per port; same cases on memory, real and simulated"), ("Engine conformance", "Same logic, same result on Spark and DuckDB?", "built", "143 cases"),
                                ("Spec and infrastructure tests", "Are manifests, contracts, rules, Terraform and generated jobs valid?", "built", "")]),
    ("B. Is the data right?", [("World against known answers", "Does every layer hold exactly what it should, every day?", "built", "Laptop and Free Edition"), ("Planted faults", "Is each failure caught at the right layer, none silent?", "built", "11 of 11"),
                               ("Metric known answers", "Is the business number the same in the metric view, gold and the world?", "built", "8 of 8"), ("Checks inside every run", "Is today's real load complete, valid and reconciled?", "built", "Runs in production, not only in tests")]),
    ("C. Is this change safe?", [("Release gate with data comparison", "Does the change alter any number nobody declared?", "part", "Blocks planted bad changes in tests; not yet run from CI on Databricks"), ("Version comparisons", "Do two ways of doing the same job agree?", "part", "Four built; format benchmark not built"),
                                 ("Integration run in dev", "Does every deployed job run once and pass its checks?", "none", "Waits for the generator and real accounts")]),
    ("D. Does it hold up in operation?", [("Scenario tests", "Does the right alert fire once, and none on clean days?", "built", "On the laptop"), ("Recovery tests", "Can a bad load be withdrawn, rerun and rebuilt with nothing changed?", "part", "Withdraw not yet proven on Databricks"),
                                          ("Performance and scale", "Does it finish in time at full volume?", "none", "Full scale and hop times owed"), ("Security and privacy", "Are secrets, personal data and access kept as declared?", "part", "Scan and access check not running"),
                                          ("Long unattended run", "Does it stay right for 30 days with nobody watching?", "none", "Before go-live")]),
]
GAPS = [("Integration run in dev: every generated job once, checks must pass", "Proof the deployed jobs work, not only the proof job"), ("Three-day world in CI on every merge", "Today it runs by hand on the laptop"),
        ("Both silver engines in CI", "Only the job engine runs there"), ("Release gate run from CI against Databricks", "Built, but only blocks in tests"), ("Secret scan in the new workflow", "Redaction is tested; nothing scans commits"),
        ("Personal-data scan after every run", "Tokens are applied; nothing proves no clear value got through"), ("Hop times and gold-by-06:00 measured on Databricks", "Timeliness measured on the laptop only"),
        ("Full-scale run, 14 days", "The laptop ran out of memory; never run on Databricks"), ("Access check against the catalog", "Free Edition has no account-level groups"),
        ("Rule coverage from 47 to 89 of 89", "42 rules have no named test or waiver"), ("Table format benchmark", "Format choice is by decision, not by measurement"), ("30 days unattended", "The last proof before calling it production-ready")]


def p_test():
    kinds = ""
    for grp, rows in TESTS:
        kinds += f'<tr><td colspan="4"><b>{grp}</b></td></tr>' + "".join(f"<tr><td>{n}</td><td>{q}</td><td>{st(k)}</td><td>{note}</td></tr>" for n, q, k, note in rows)
    gaps = "".join(f"<tr><td>{i + 1}</td><td><b>{a}</b></td><td>{b}</td></tr>" for i, (a, b) in enumerate(GAPS))
    inner = f"""<div class="dpf-note"><b>Dated.</b> The test list and the gap list are from the test strategy of 15 November 2026, checked against the code on 24 December. Re-run before quoting any count.</div>
<section><p class="eyebrow">The aim</p><h2>A wrong number never reaches a dashboard unannounced, and a bad change never reaches production</h2>
<div class="sd-cards">
<div class="sd-card peri"><h3>Test against known answers</h3><p>The simulated company knows the correct total at every layer for every day. The platform's output must equal it.</p></div>
<div class="sd-card rose"><h3>Plant every fault we claim to handle</h3><p>Duplicates, late files, renamed columns, mass deletes go in on purpose. Each must be caught at the layer we say catches it.</p></div>
<div class="sd-card butter"><h3>Compare versions on the same input</h3><p>A change runs beside the current version on copies of production. Any difference nobody declared blocks the release.</p></div>
<div class="sd-card mint"><h3>Production tests itself</h3><p>Contract rules, reconciliation and row counts run on every load, so real problems are caught like planted ones.</p></div>
<div class="sd-card lilac"><h3>Every rule has a test or a waiver</h3><p>Coverage is counted, not assumed: 47 of 89 rules were named in tests on 13 November.</p></div>
</div></section>

<section><p class="eyebrow">DataTwin</p><h2>The twin is the data half of the testing</h2>
<p>DataTwin is the simulated company, its answer key, the scenario format, the learning loop and the release gate. Kinds 6 to 8 below run on it, and so does the gate in kind 10.</p>
{fig(F.gate(), "The release gate: clone, run, compare, pass or block.")}
<ul>
<li><b>The world</b> has a clock, change feeds and a calendar of incidents, for two industries today, and an oracle that knows every correct total.</li>
<li><b>Scenarios</b> are files, one per planted incident, in the same shape the agent twin uses for agents.</li>
<li><b>The learning loop</b> turns a failure from production into a new pending scenario file, so it cannot return unnoticed.</li>
<li><b>The gate</b> compares a change with the answer key and with production, per measure, per key set and per day, and blocks any unexplained difference. Its comparison is proven on an in-memory adapter; the Databricks clone adapter's contract rows wait for a bound workspace.</li>
</ul>
<p>More: <a href="/learn/datatwin/">DataTwin guide</a> and <a href="/learn/agenttwin/">AgentTwin</a>.</p></section>

<section><p class="eyebrow">The 17 kinds of test</p><h2>Four questions, seventeen tests</h2>
<div class="sd-table"><table><tr><th>Test</th><th>The question it answers</th><th>State</th><th>Note</th></tr>{kinds}</table></div></section>

<section><p class="eyebrow">What blocks a release</p><h2>Six gates, and who can override</h2>
{table(["Gate", "Blocks when", "Who can override"], [
    ["Pull request", "Any static, unit, contract, conformance, spec or Terraform test fails; a new anti-pattern finding appears; generated jobs are out of date", "Nobody. An exception needs a written reason on the line"],
    ["Merge", "The three-day world differs from the known answers at any layer, or a planted fault is not handled", "Nobody"],
    ["Deploy to dev", "A generated job fails its checks on Databricks", "Nobody"],
    ["Release to production", "The change differs from production in a measure, key set or window and it is not declared and explained, or misses the known answers beyond tolerance", "The data owner, by writing the explanation; plus a named reviewer's approval"],
    ["Production run", "A critical contract rule breaks (batch held, nothing written); a full copy would delete more than the allowed share; a delivery arrives twice", "The data owner, through a recorded rerun or correction plan"],
])}</section>

<section><p class="eyebrow">Production ready</p><h2>What stands between today and a production platform</h2>
<p>Not yet production-ready, and the list below is why. It is in the order we would close it. Development runs on Databricks Free Edition; no company's production runs on the factory yet.</p>
<div class="sd-table"><table><tr><th>#</th><th>Gap</th><th>Why it matters</th></tr>{gaps}</table></div>
<p>A platform is called production-ready here when all twelve are closed, the 30-day unattended run is clean, and a named owner has signed the release. Readiness is a checklist with evidence, not an opinion. Status page: <a href="{BASE}status/">status and roadmap</a>.</p></section>"""
    page("testing", "Testing, production readiness and DataTwin", "The 17 kinds of test of the Data Platform Factory, how DataTwin proves the data, what blocks a release, and the ordered list of gaps before a platform is production-ready.",
         "How it is proved, how a release is judged, and what is still between today and production.", inner, "Data Platform Factory · testing")


# ================================================================== options
OPTS = [
    ("A", "Build in-house on the cloud's own services", "Your engineers write the pipelines, quality, history, lineage and operations on the cloud's tools."),
    ("B", "Buy a platform and configure it", "A lakehouse or warehouse product (Databricks, Snowflake, Fabric and similar) set up by your team."),
    ("C", "Hire a systems integrator for a custom build", "A consultancy designs and builds it for you, then hands it over."),
    ("D", "Assemble popular tools", "Managed ingestion, a transformation tool, an orchestrator and a quality tool, stitched together."),
    ("E", "Start from a vendor or partner accelerator", "Templates and reference code from the platform vendor or a partner."),
    ("F", "Let AI build it, with your engineers", "A coding assistant such as Claude writes pipelines from prompts; your engineers review."),
    ("G", "Adopt the Data Platform Factory " + st("part"), "Specs in, platform out: reusable libraries, your description, one binding, proved in a simulated company first."),
]


def p_options():
    inner = f"""<div class="dpf-note"><b>How to read this.</b> Ratings and time bands are our judgment of typical outcomes, not quotes or measurements. Get quotes for any route you take seriously. For option G we separate what is <b>evidenced today</b> from what is a <b>hypothesis a pilot must measure</b>.</div>

<section><p class="eyebrow">The seven routes</p><h2>What each one is</h2>
{table(["", "Route", "What it means"], [[a, b, c] for a, b, c in OPTS])}</section>

<section><p class="eyebrow">Time, cost, quality</p><h2>The comparison</h2>
{table(["", "Time to a first trusted dataset", "Time to a full platform", "Cost shape", "Quality and proof", "Next platform or domain"], [
    ["A In-house", "Months", "Many months to over a year", "High build, high run: you own all of it", "As good as your team and tests; proof is whatever you build", "Starts nearly again unless you built reusable parts"],
    ["B Platform, configured", "Weeks", "Months", "Licence plus compute; moderate build", "Platform quality is high; trust work (contracts, reconciliation, replay) is still yours", "Reuses the platform, not your pipelines"],
    ["C Integrator", "Months", "Months to a year", "High up front; run cost depends on hand-over", "Depends on the firm; proof is a sign-off, not a test bench", "Often a new project each time"],
    ["D Assembled tools", "Weeks", "Months", "Moderate; several tools to license and run", "Strong parts; the integrated proof is yours to build", "Good reuse of tools, less of the design"],
    ["E Accelerators", "Weeks to months", "Months", "Low to moderate", "Generic templates; domain and assurance are yours", "Reuses templates, not specs or proof"],
    ["F AI-built", "Days to weeks for a draft", "Fast to draft, slow to trust", "Low to write; review and fix cost is the hidden part", "Varies run to run; no answer key unless you supply one", "Fast to redo, and redone differently each time"],
    ["G Factory " + st("part"), "Hypothesis: weeks once the stack is bound. Not yet measured", "Hypothesis: months for a domain. Not yet measured", "Hypothesis: lower build cost per dataset after the first; support or licence terms are yours to negotiate", "Strongest on proof: planted faults, answer key, release gate. Weakest on production track record", "Designed to cost much less each time. The ratio is the claim we must measure"],
])}</section>

<section><p class="eyebrow">What you get from ours, honestly</p><h2>Evidenced today, hypothesis, and what would prove it</h2>
{table(["", "Today, with evidence", "Hypothesis", "How a pilot would settle it"], [
    ["Time", "A tyre maker and a clinical trial run end to end on a laptop and on Databricks Free Edition", "A new dataset is a description, so days not weeks after the first domain", "Time one dataset family the way you timed your last three"],
    ["Cost", "Reusable libraries exist; the generator produces only thin files", "Lower build and incident cost than routes A, C and F over three years", "Replace the ROI calculator's factory columns with measured values"],
    ["Quality", "11 of 11 planted faults caught; release gate blocks unexplained differences; about 90 testable rules", "Fewer wrong numbers reach the business", "Compare incidents reaching users, before and after, on your domain"],
    ["Risk", "Open specs and code; explicit gap list; second cloud bound before portability is claimed", "No lock-in to one cloud", "Run the same manifest on a second stack"],
])}
<p><b>Not there yet, and you should weigh it:</b> no production run at any company, no paid customer, full-scale and 30-day unattended runs not done, no licence chosen for the public code, one builder behind it. See <a href="{BASE}status/">status</a>.</p></section>

<section><p class="eyebrow">Fit and risk</p><h2>When each is the right choice</h2>
{table(["", "Best when", "Main risk", "Lock-in"], [
    ["A In-house", "You have a strong platform team and unusual needs", "Slow, key-person dependence, repeating known traps", "Low to your cloud, high to your own code"],
    ["B Platform, configured", "You want infrastructure solved and have engineers for the rest", "Thinking the platform covers trust work it does not (see <a href='" + BASE + "platform-coverage/'>coverage</a>)", "To the vendor"],
    ["C Integrator", "You lack engineers and need a delivery owner", "Dependency on the firm; hand-over gaps", "To the firm and its design"],
    ["D Assembled tools", "A small team that knows these tools", "Integration and upgrades are yours", "Moderate, per tool"],
    ["E Accelerators", "You want a head start on one platform", "Generic; you still design the hard parts", "To that platform"],
    ["F AI-built", "Prototypes, small platforms, drafting inside a stronger process", "Unproven output reaching production", "Low, but you own all the code"],
    ["G Factory", "Several datasets or domains, a cost for wrong numbers, a need for evidence, or more than one cloud or industry ahead", "Early-stage: no production track record, small team behind it", "Low by design: open specs, standard formats, plain tables; the framework itself is a dependency"],
])}
<p>These can be combined. A common good mix is B for the platform, G for the trust and reuse layer, and F inside G as an assistant whose output the gate checks.</p></section>

<section><p class="eyebrow">Choose</p><h2>Five questions that decide it</h2>
<ol>
<li><b>How many datasets and domains in the next two years?</b> One or two: A, B or D may be enough. Many, across industries or business units: reuse starts to pay.</li>
<li><b>What does a wrong number cost?</b> If it is cheap, speed wins. If it is expensive or audited, proof wins.</li>
<li><b>How strong is your team?</b> Strong and idle: A or D. Thin: C or G with a delivery partner.</li>
<li><b>Will you run on more than one cloud, or might you move?</b> If yes, a binding beats a rebuild.</li>
<li><b>How much track record do you need today?</b> If you need a production-proven vendor with support terms now, choose B or C and ask us for a pilot later.</li>
</ol>
<div class="dpf-note"><b>Where we would say no.</b> A single small dataset, no engineers to own it, or a hard requirement for a vendor with years of production history. Choose B or D, and come back when the domain count grows.</div>
<p>Put your own numbers into the <a href="{BASE}roi/">ROI calculator</a>; it compares route A or C against G.</p></section>"""
    page("options", "Your options for a data platform: time, cost, quality", "Seven ways to get a data platform (build in-house, buy a platform, integrator, assembled tools, accelerators, AI-built, or the Data Platform Factory) compared on time, cost, quality, risk and lock-in, with an honest rating of ours.",
         "Seven routes to a data platform, compared on time, cost, quality and risk, with ours rated honestly.", inner, "Data Platform Factory · options")


# ================================================================== why projects fail
FAILS = [  # phase, failure, why, routes hit hardest, factory answer, status
    ("People and scope", "No business owner or no agreed measure of success", "The platform is a technology project with no one accountable for the numbers", "All", "Metrics and owners are written as manifests before building; a dataset has an owner field", "part"),
    ("People and scope", "Scope: boil the ocean, then run out of time", "Everything is built at once, nothing is trusted", "A, C", "Thin slice first: one domain, source to metric, judged against an answer key", "part"),
    ("People and scope", "Key people leave, knowledge goes with them", "How the platform behaves is in heads and old code", "A, C, D", "Rules and decisions are written (36 decision records); a guided explainer ships in the repository", "built"),
    ("People and scope", "Skills gap", "The team cannot build ingestion, history, quality and operations well at once", "A, D", "Reusable libraries carry the hard parts; the team writes descriptions. Engineers are still needed", "part"),
    ("People and scope", "Hand-over fails after an integrator leaves", "The client inherits code and not the reasons", "C", "The client owns the specs and the twin's worlds, and can regenerate everything", "part"),
    ("Design", "Source systems are not understood", "Quirks, late files and undocumented changes surface in production", "All", "The simulated company plants those quirks before go-live; source questionnaire first", "part"),
    ("Design", "Two teams define the same metric differently", "Two dashboards, two numbers", "A, B, D, E", "Each metric defined once, certified with known answers before chat or dashboards use it", "part"),
    ("Design", "Wrong grain or history model", "Facts cannot be joined to history as it was", "A, F", "As-of joins, deterministic keys, history kind follows dataset kind (ADR-004, 005, 016)", "built"),
    ("Build", "Pipelines hand-written, each different", "Quality depends on who wrote it", "A, C, D, F", "Same libraries run every dataset; a new dataset is a description", "built"),
    ("Build", "Schema changes break pipelines silently", "No contract between source and platform", "A, B, D, E", "A contract per table checked before silver; a renamed column stops the load and names the column", "built"),
    ("Build", "A rerun doubles a number", "No batch key; no idempotency", "A, C, D, F", "Duplicate delivery refused; void and rerun from bronze (ADR-025)", "built"),
    ("Build", "Late and out-of-order data", "History built on arrival order", "A, B, D, F", "History by change sequence; late changes handled; one known open case on a late change after a flip back", "part"),
    ("Build", "No tests, or tests that only the author understands", "No answer key", "A, C, D, E, F", "Planted faults against a world with an answer key; every rule needs a test or a waiver", "built"),
    ("Build", "Dev and prod drift", "Environments built by hand", "A, C", "Infrastructure as code, dev and prod separate; no production deployed yet", "part"),
    ("Run", "Wrong numbers reach the business with no alert", "Nobody reconciles layers", "All", "Reconciliation every layer against the answer key; checks inside every run", "built"),
    ("Run", "Nobody can say where a number came from", "No lineage or run log", "A, C, D, F", "One run id is the trace id; lineage events; run log on every batch", "built"),
    ("Run", "Cost runs away", "No budget per job, idle compute", "All", "Tags generated into the bundle; cost handled by a separate product, not by the factory", "part"),
    ("Run", "Does not scale", "Tested only on small data", "All", "Not proven: full-scale run has not completed", "none"),
    ("Run", "Personal data leaks or cannot be erased", "Privacy added late", "All", "Tokens and masks at landing; erasure on request is not built; no scan in CI yet", "part"),
    ("Run", "A bad load cannot be undone cleanly", "Manual repair of tables", "A, C, D", "Void the batch, rerun from bronze; proven on Free Edition, withdraw not yet on Databricks", "part"),
    ("Change", "Moving cloud or vendor means a rebuild", "Products named everywhere", "A, B, C, E", "Products named only in the binding; second cloud bound on paper, tested against fakes", "part"),
    ("Change", "A change breaks numbers nobody expected", "No comparison with production", "All", "Release gate compares with the answer key and with production, per day", "part"),
    ("Adoption", "Nobody uses it, spreadsheets win", "Trust lost after early wrong numbers; slow answers", "All", "Trust is built by evidence: an evidence report per run. Adoption itself is a delivery job, not code", "none"),
    ("AI-built code", "Confident, wrong, and different each time", "No spec, no oracle, no gate", "F", "Agents propose, gates decide; the agent plane is designed, not built", "none"),
]
WIN = [
    ("Win the first 90 days, not the first slide", "One domain, one thin slice from source to metric, judged against an answer key built with the client. A trusted number in front of a real manager early is worth more than a perfect design."),
    ("Make trust visible every week", "Send the evidence, not a status colour: faults caught, layers reconciled, what the gate blocked, what changed. The client sees why to believe the number."),
    ("Say the gaps first", "We list what is not built. Buyers who have been burned by platform projects trust the supplier that says so."),
    ("Fix the spec, never only the code", "When a number is wrong, the spec changes first so no later dataset repeats it. Show the client the list of misses turned into rules."),
    ("Design for hand-over from day one", "The client owns the specs, the twin's worlds and the explainer. They can regenerate and run without us. That also lowers their risk of lock-in to us."),
    ("Measure and publish the reuse ratio", "Time every package on every domain. The second domain's cost against the first is the number that wins the next client."),
    ("Choose clients where a wrong number is expensive", "Several domains, audits, more than one cloud or industry ahead. That is where reuse and proof pay for themselves; a single small dataset does not need us."),
]


def p_fail():
    rows = "".join(f"<tr><td>{ph}</td><td><b>{f}</b></td><td>{why}</td><td>{r}</td><td>{ans}</td><td>{st(k)}</td></tr>" for ph, f, why, r, ans, k in FAILS)
    win = "".join(f"<div class='sd-card {c}'><h3>{h}</h3><p>{p}</p></div>" for (h, p), c in zip(WIN, ["mint", "peri", "butter", "rose", "lilac", "mint", "peri"]))
    inner = f"""<div class="dpf-note"><b>Letters are the routes from <a href="{BASE}options/">your options</a>:</b> A in-house, B platform configured, C integrator, D assembled tools, E accelerators, F AI-built. "All" means every route. This is our reading of common failure causes, not survey data; we quote no failure rates.</div>
<section><div class="sd-answer"><p><b>The pattern.</b> Data platform projects rarely fail because the cloud tool was wrong. They fail because the numbers could not be trusted, the knowledge lived in a few heads, a change broke something nobody saw, or nobody owned the result. The factory is built against the first three. It cannot fix the fourth alone.</p></div></section>

<section><p class="eyebrow">What goes wrong</p><h2>{len(FAILS)} failure modes, by phase</h2>
<div class="sd-table"><table><tr><th>Phase</th><th>What fails</th><th>Why</th><th>Routes hit hardest</th><th>What the factory does</th><th>State</th></tr>{rows}</table></div></section>

<section><p class="eyebrow">Read the pattern</p><h2>What the table says</h2>
<ul>
<li><b>Most failures are about trust and change,</b> not infrastructure. That is why a strong platform (route B) does not remove them, and why we show the platform's coverage separately.</li>
<li><b>Routes A and C fail on repetition and hand-over;</b> D and E on the integrated proof; F on unverified output.</li>
<li><b>The factory is strongest where the state says Built:</b> contracts, replay, reconciliation, lineage, tests, written rules.</li>
<li><b>It is weakest where it says Not built:</b> scale, adoption, AI-assisted generation. We say so.</li>
</ul></section>

<section><p class="eyebrow">What we cannot fix</p><h2>Failures that no tool removes</h2>
<div class="sd-cards">
<div class="sd-card rose"><h3>No sponsor, no owner</h3><p>If no one on the business side owns the metrics, the platform will be judged by whoever shouts. We can ask for named owners; we cannot supply them.</p></div>
<div class="sd-card butter"><h3>Adoption</h3><p>People use what they trust and what answers fast. Training, change management and the first few good dashboards are delivery work.</p></div>
<div class="sd-card peri"><h3>A team that is not there</h3><p>The libraries reduce the skill needed. Someone must still own the descriptions and read the evidence.</p></div>
</div></section>

<section><p class="eyebrow">How we win</p><h2>Seven moves</h2>
<div class="sd-cards">{win}</div>
<p>Where these show up in practice: the <a href="/concepts/discovery/">discovery</a>, <a href="/concepts/success-measure/">success measure</a> and <a href="/concepts/scope-out/">scope</a> concepts for the early phase; <a href="{BASE}testing/">testing and production readiness</a> for proof; <a href="{BASE}roi/">the ROI calculator</a> for the business case.</p></section>"""
    page("why-projects-fail", "Why data platform projects fail, and how we win", "What goes wrong in data platform projects at every phase, which routes (build, buy, integrator, tools, accelerators, AI-built) suffer most, what the Data Platform Factory does about each, and what it cannot fix.",
         "Most failures are about trust and change, not tools. Here is each one, and where we stand against it.", inner, "Data Platform Factory · why projects fail")


# ================================================================== USP
# criterion, group, scores for routes A..G (5 = best for the client), note on G, G is a hypothesis (h)
MATRIX = [
    ("Simple to understand", "Simplicity", [2, 4, 2, 3, 3, 3, 4], "Specs are plain words and data; a guided explainer ships with the code. The vocabulary (ports, five specs) is a learning curve", False),
    ("Easy to maintain: one change in one place", "Simplicity", [2, 3, 2, 3, 2, 1, 4], "A fix goes in the spec or one library; products are named only in the binding", False),
    ("Low skills needed", "Simplicity", [1, 3, 5, 3, 3, 3, 3], "Libraries carry the hard parts; someone must still own the descriptions", False),
    ("Time to first trusted dataset", "Speed", [1, 4, 2, 4, 3, 3, 3], "Hypothesis: weeks once the stack is bound. Not yet measured", True),
    ("Time to the next domain or industry", "Speed", [2, 3, 2, 3, 3, 3, 5], "Hypothesis: a new description, not a new pipeline. This is the claim to measure", True),
    ("Predictable delivery", "Speed", [2, 3, 3, 3, 3, 2, 3], "Six fixed steps with a proof at the end of each; untested on a client yet", True),
    ("Low cost to build", "Cost", [1, 3, 1, 3, 4, 4, 3], "Hypothesis: falls with each domain after the first", True),
    ("Low cost to run and fix", "Cost", [2, 3, 3, 2, 3, 2, 4], "Hypothesis: fewer wrong numbers reach the business", True),
    ("Proof of quality: answer key and release gate", "Quality", [2, 2, 2, 3, 2, 1, 5], "Planted faults against an answer key; 11 of 11 caught; gate blocks unexplained differences", False),
    ("Covers the 22 cross-cutting concerns", "Quality", [3, 2, 3, 3, 2, 1, 4], "9 proven on Databricks, 11 partly, 2 not built; the platform's own coverage is 39% full", False),
    ("Evidence for auditors", "Quality", [2, 3, 2, 3, 2, 1, 4], "A run id on every verdict; evidence per run", False),
    ("Portability and low lock-in", "Risk", [3, 2, 2, 3, 2, 4, 4], "Products named only in the binding; a second cloud is bound on paper, not run for real", False),
    ("Hand-over and low key-person risk", "Risk", [2, 3, 2, 3, 3, 2, 3], "Rules and decisions are written; but one builder stands behind the factory today", False),
    ("Extends to new industries and business units", "Growth", [2, 3, 2, 3, 3, 3, 5], "Two industries on one engine; some runners still name them", False),
    ("Production track record", "Maturity", [5, 5, 4, 5, 4, 2, 1], "No company's production runs on it yet", False),
    ("Supplier viability", "Maturity", [5, 5, 4, 4, 4, 4, 1], "A small team; open specs and code reduce, not remove, the dependency", False),
    ("Proven at scale", "Maturity", [4, 5, 3, 4, 3, 2, 1], "Full-scale run not done", False),
    ("Security and compliance readiness", "Maturity", [3, 4, 3, 3, 3, 1, 2], "Secrets, keys and masking exist; erasure on request, CI scans and access-as-code are not done", False),
]
ROUTE_SHORT = ["A In-house", "B Platform", "C Integrator", "D Tools", "E Accelerators", "F AI-built", "G Factory"]
SHADE = {1: "#F3C9C9", 2: "#F8E1EC", 3: "#FFF0CC", 4: "#E4F3EA", 5: "#BFE3CC"}
PERSONAS = [
    ("Executive sponsor", "A trusted number sooner, no surprises, no lock-in", "Proof before go-live; a weekly evidence report instead of a status colour", "Evidence report, release gate", "part", "No production track record yet"),
    ("Program owner", "Predictable scope, clear milestones, few dependencies, early warning", "Six steps, each ending in a proof; thin slice first; a gap list we publish", "Testing page, ordered gap list", "part", "Delivery pattern untested on a client; depends on source access and accounts"),
    ("Investor", "Large problem, a moat, traction, margins that improve with reuse", "Reuse across industries; specs, assurance rules, simulated worlds and evidence as assets that compound", "Three built slices, 36 decisions", "part", "No traction, unit economics unmeasured, one builder"),
    ("Domain and business owner", "Numbers they can trust, in their own words", "Metrics defined once with owners; the industry's incidents are written into the world", "Metric known answers 8 of 8", "part", "Semantic layer is the thinnest stage"),
    ("Data architect", "Clear layers, standards, no hidden coupling", "Five specs, 36 decision records, ports and adapters, open formats (ODCS, OpenLineage)", "Architecture and design pages", "built", "Own vocabulary to learn"),
    ("Data engineer", "Less repetitive plumbing, tests that mean something, fast fixes", "A dataset is a description; planted-fault tests; fix the spec once", "Unit tests, conformance cases, contract tests", "built", "Gold models still written per industry"),
    ("Platform and operations", "Runs unattended, recoverable, observable", "Run id as trace id, hop timing, void and rerun, operations page", "Run log, lineage, recovery tests", "part", "30-day unattended run not done"),
    ("Analyst and BI consumer", "One number per question, fast answers", "Metrics certified before dashboards or chat use them", "Metric views against the world", "part", "Adoption is delivery work, not code"),
    ("Security and compliance", "Least privilege, personal data protected, erasure", "Secrets port, keys, masking at landing", "Secret port, token and mask stages", "part", "Erasure on request not built; CI scans pending"),
    ("Auditor", "Trace any number to its source, with evidence", "Lineage, run log, a run id on every verdict", "Evidence view per run", "built", "Evidence from simulation, pilot data to follow"),
    ("Finance and procurement", "Predictable cost, no surprise bills, exit options", "Cost tags in the bundle; open specs and plain tables; ROI model with your numbers", "ROI calculator", "part", "Pricing not set; cost handled by a separate product"),
    ("Partner or integrator", "A repeatable method they can sell and deliver", "A factory they can reuse across clients; packs per industry", "Industries page", "plan", "Industry packs not formalised"),
]
INVESTOR = [
    ("Problem and why now", "Every company rebuilds the same platform; AI makes code cheap and moves the bottleneck to proof; platforms commoditise infrastructure", "Market size unmeasured; do not quote one", "part"),
    ("Moat", "Specs and assurance rules; simulated worlds per industry; evidence; industry packs. All compound with each client", "Open specs mean the moat is execution and accumulated worlds, not secrecy", "part"),
    ("Traction", "Three slices built; two industries end to end", "No customer, no revenue, no production run", "none"),
    ("Unit economics", "Hypothesis: build cost per domain falls after the first", "Not measured; the reuse ratio is the first number to publish", "none"),
    ("Go to market", "Services-led fixed-scope builds through a local partner; open adoption of the specs; later packs, support and a hosted twin and gate", "Not tested", "plan"),
    ("Capital efficiency", "A working platform exists already; money buys proof, not an idea", "Plan the spend by milestone, not by headcount", "part"),
    ("Team and bus factor", "Everything is written down and public", "One builder today", "none"),
    ("Risks", "Vendors absorb the gap; simulation gap; sales cycle", "See the playbook and the 'why projects fail' page", "part"),
]


def p_usp():
    keys = lambda name: next(r for r in MATRIX if r[0].startswith(name))[2]
    avg = lambda *rows: [round(sum(x) / len(x), 1) for x in zip(*rows)]
    axes = ["Simple to|understand", "Easy to|maintain", "Time to|market", "Proof of|quality", "Reuse across|industries", "Portability", "Production|track record", "Low cost"]
    ax = [keys("Simple"), keys("Easy to maintain"), avg(keys("Time to first"), keys("Time to the next")), keys("Proof"), keys("Extends"), keys("Portability"), keys("Production"), avg(keys("Low cost to build"), keys("Low cost to run"))]
    col = lambda r: [a[r] for a in ax]  # route index -> eight values
    series = [("A In-house", col(0), "#B79A3C", "#FFF0CC", 1.6), ("B Platform configured", col(1), "#6A7FB5", "#E4EAF8", 1.6), ("F AI-built", col(5), "#B8658F", "#F8E1EC", 1.6), ("G The Factory", col(6), "#1F1F1F", "#BFE3CC", 3)]
    head = "".join(f"<th>{r}</th>" for r in ROUTE_SHORT)
    body, grp = "", ""
    for name, g, vals, note, hyp in MATRIX:
        if g != grp:
            body += f'<tr><td colspan="9" style="background:#f4f5f9"><b>{g}</b></td></tr>'
            grp = g
        cells = "".join(f'<td style="background:{SHADE[v]};text-align:center;font-weight:{700 if i == 6 else 400}{";border-left:2px solid #1F1F1F" if i == 6 else ""}">{v}{"†" if (i == 6 and hyp) else ""}</td>' for i, v in enumerate(vals))
        body += f"<tr><td style='min-width:140px'>{name}</td>{cells}<td class='small'>{note}</td></tr>"
    key = "".join(f'<span style="display:inline-block;background:{SHADE[v]};border:1px solid #1F1F1F;border-radius:4px;padding:0 10px;margin-right:6px">{v} {lbl}</span>' for v, lbl in [(1, "weak"), (2, "below average"), (3, "average"), (4, "good"), (5, "strongest")])
    tot = {r: round(sum(m[2][i] for m in MATRIX) / len(MATRIX), 2) for i, r in enumerate(ROUTE_SHORT)}
    per = "".join(f"<tr><td><b>{p}</b></td><td>{c}</td><td>{a}</td><td>{e}</td><td>{st(k)}</td><td>{w}</td></tr>" for p, c, a, e, k, w in PERSONAS)
    inv = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{st(k)}</td></tr>" for a, b, c, k in INVESTOR)
    inner = f"""<section><div class="sd-answer"><p class="big" style="font-size:22px"><b>Specs in. Proof out.</b> A data platform that a client can understand, change in one place, and trust before it goes live, and that costs less each time it is built for the next industry.</p></div>
<div class="sd-cards">
<div class="sd-card mint"><h3>1 · Proof before go-live</h3><p>A simulated company with an answer key plants the failures that really happen. A release gate blocks any number it cannot explain. No other route we compared gives you this as part of the build.</p></div>
<div class="sd-card peri"><h3>2 · Reuse across industries</h3><p>The engine, the 22 concerns, the rules and the gate stay. A new industry changes the description, the metrics and the incidents. The second platform should cost far less than the first: <b>our claim to measure</b>.</p></div>
<div class="sd-card butter"><h3>3 · Simple to understand, easy to change</h3><p>Specs are plain words and data. Products are named in one place. A fix goes in the spec once, so the same failure is not repeated. The complexity is real, and it lives in libraries behind ports, not in your files.</p></div>
</div>
<p class="small">"No other route we compared" means the six routes on the <a href="{BASE}options/">options page</a>. We have not surveyed every product in the market. Where the factory is weaker, the sections below say so.</p></section>

<section><p class="eyebrow">Our coverage at a glance</p><h2>Eight things a buyer weighs, drawn on one chart</h2>
{fig(F.radar(axes, series), "Scored 1 to 5 by our judgment from the matrix below. The Factory is strongest on proof, reuse, maintenance and understanding, and weakest on production track record. A configured platform wins on track record and speed; AI-built wins on speed to a draft.")}
<p><b>Read the dip.</b> The thick outline falls inward on production track record. That is true today and it is why a pilot comes first. The chart will change when pilots are done, and we will re-score it with the evidence.</p></section>

<section><p class="eyebrow">The full matrix</p><h2>18 criteria, seven routes</h2>
<p>{key}</p>
<div class="sd-table"><table><tr><th>Criterion</th>{head}<th style="min-width:200px">Why we scored the Factory this way</th></tr>{body}</table></div>
<p class="small">† A hypothesis a pilot must measure; it is scored on design and partial evidence, not on a client result. Ratings are our judgment of typical outcomes for each route, not measurements or quotes. Plain average across the 18 criteria: {", ".join(f"{k} {v}" for k, v in tot.items())}. An average hides what matters to you; weight the criteria you care about. The <a href="{BASE}options/">options page</a> describes each route.</p></section>

<section><p class="eyebrow">Complexity against simplicity</p><h2>Complexity is moved, not removed</h2>
{table(["Route", "Where the complexity lives", "What you see and maintain"], [
    ["A In-house", "In your own code and operations", "Everything"], ["B Platform", "In the vendor, and in your configuration", "Configuration plus the trust work the platform does not do"],
    ["C Integrator", "In the firm's design", "Code and a design you did not write"], ["D Tools", "In the glue between several tools", "Each tool and the integration"],
    ["E Accelerators", "In generic templates you must adapt", "Templates plus your changes"], ["F AI-built", "In generated code that differs each time", "Code nobody designed"],
    ["G Factory", "In reusable libraries behind ports, written once and tested", "Descriptions of your company and a binding. The libraries are a dependency to understand, with a guided explainer"],
])}
<p>That is the honest simplicity claim: not "it is simple", but "the complexity sits in tested libraries, and what you maintain is a description." The cost is that you depend on the libraries and on the team behind them.</p></section>

<section><p class="eyebrow">Every persona</p><h2>What each person cares about, and our answer</h2>
<div class="sd-table"><table><tr><th>Persona</th><th>Cares about</th><th>Our answer</th><th>Evidence</th><th>State</th><th>Honest caution</th></tr>{per}</table></div></section>

<section><p class="eyebrow">Investor lens</p><h2>What an investor weighs, and where we stand</h2>
<div class="sd-table"><table><tr><th>Question</th><th>Our answer</th><th>What is missing</th><th>State</th></tr>{inv}</table></div>
<p>The business case for a client is on the <a href="{BASE}roi/">ROI calculator</a>; the failures we guard against are on <a href="{BASE}why-projects-fail/">why projects fail</a>.</p></section>

<section><p class="eyebrow">Where we lose</p><h2>Say it before they do</h2>
{table(["We lose on", "Who wins", "Our answer"], [
    ["Production track record, scale, supplier size", "B Platform, A In-house, C Integrator", "Start with a pilot on one non-critical domain; combine: platform for infrastructure, factory for trust and reuse"],
    ["Speed to a first draft", "F AI-built", "Use AI inside the factory; the gate decides. Draft fast, trust with proof"],
    ["Security and compliance readiness", "B Platform", "The gaps are listed and ordered; regulated domains wait until they are closed"],
    ["Simple for a single small dataset", "B, D, E", "We say no for that case"],
])}</section>"""
    page("usp", "Our USP: specs in, proof out", "What makes the Data Platform Factory different: proof before go-live, reuse across industries, and easy to understand and change. Rated on 18 criteria against six other routes, for every persona, with weaknesses shown.",
         "Three things we do together that the other routes do not, rated honestly against them.", inner, "Data Platform Factory · our USP")


# ================================================================== executive simulation
def p_sim():
    import dpf_sim as SIM
    body = SIM.HTML.replace("__CONCERNS__", SIM.data(LEVELS))
    inner = f"""<div class="dpf-note"><b>Three minutes, no jargon.</b> A simulated clothing retailer's platform runs for a week. Four things go wrong on days 3 to 6, the same four that are planted in our real simulated shop. Watch what reaches the leadership dashboard with <b>protection off</b>, then with it <b>on</b>. This is an illustrative model, labelled as one below.</div>
{body}
<section><p class="eyebrow">What to take from it</p><h2>The same week, two outcomes</h2>
<ul>
<li><b>Without protection</b> the dashboard is confidently wrong on several days, and nobody is told.</li>
<li><b>With protection</b> each problem is stopped at the layer that should catch it, an alert says what happened in plain words, and the dashboard shows the right number or shows nothing rather than a wrong one.</li>
<li><b>Five of the 68 concerns are not built</b>: agent assistance, self-healing, the agent harness framework, guardrails and evals, and apps and agents. They are shown dashed so you can see where they would help.</li>
<li><b>68 concerns, not 22.</b> The grid shows the client-deck list. Each one takes its behaviour and proof level from the cross-cutting concerns it serves, and shows the weakest.</li>
</ul>
<p>Next: <a href="{BASE}platform-coverage/">what the cloud already does</a> · <a href="{BASE}testing/">how it is really proved</a> · <a href="{BASE}usp/">our USP</a>.</p></section>"""
    page("simulation", "Simulation: a week of the platform, with and without protection", "A three-minute interactive simulation for executives: a week in a simulated company, four real planted incidents, protection off and on, and all 68 concerns shown working.",
         "A simulated week. Flip protection off and on and see what the leadership team is told.", inner, "Data Platform Factory · simulation")


# ================================================================== big picture
NFR = [
    ("Trust and traceability", "X7, X14", "A run id on every verdict; lineage events before the catalog; a run log on every batch; a configuration fingerprint", "Can any number be traced to its source files?", "built"),
    ("Visibility and timeliness", "X8, X9", "Run id is the trace id; every hop stamps its time; freshness targets in each contract; breach tiles", "Is the gold layer ready by the promised hour?", "part"),
    ("Reliability and recovery", "X18", "Retry with backoff, circuit breaker, connection cap; void a batch and rerun from bronze", "Can a bad load be withdrawn with nothing else changed?", "part"),
    ("Performance and scale", "X19", "File layout, compaction and snapshot expiry; hop timing", "Does it finish in time at full volume?", "none"),
    ("Security", "X11", "A secret port; keys; grants as code with a drift check", "Are secrets and access kept as declared?", "part"),
    ("Privacy", "X12", "Tokens and masks at landing; personal-data archive capped; erasure on request not built", "Did any clear personal value get through?", "part"),
    ("Cost", "X10", "Tags per job in the bundle; budgets and waste detection in a separate product", "Who spent what against which budget?", "part"),
    ("Change and maintainability", "X16, X17", "Dev and prod as code; checks to a deploy gate; a test or waiver for every rule; a release gate on clones", "Can a change ship without moving a number nobody expected?", "part"),
    ("Provability", "X22", "A simulated company with an oracle at every layer; planted faults; a compressed calendar", "Is each failure caught at the layer we say catches it?", "built"),
    ("Self-help", "X20, X21", "Designed: agents propose, gates decide", "Can the platform draft its own fixes safely?", "none"),
    ("Portability", "By design", "Products named only in the binding; open formats (ODCS, OpenLineage); plain tables", "Can the same description run on a second stack?", "part"),
    ("Understandability", "By design", "Five specs in plain words; a guided explainer and plain-text explanations ship with the code", "Can a new engineer explain a run without us?", "built"),
    ("Extensibility", "By design", "A new industry is a description plus gold models; industry packs are proposed", "How much is new for the next industry?", "plan"),
]
FUNC = [
    ("Connect and land", "Sources, landing", "X1, X2", "Push sources land files; pull sources go to bronze through a mover; one metadata store says what to load", "built"),
    ("Promise and check", "Bronze to silver", "X3, X4, X5", "A contract per table; 13 standard stages; bad rows quarantined by severity; drift in a profile", "built"),
    ("Keep history right", "Silver", "X15", "History by change sequence; deletes soft; duplicates refused; rerun never doubles a number", "part"),
    ("Reconcile", "Every layer", "X6", "Counts and sums agree from source to gold against an answer key", "built"),
    ("Shape for the business", "Silver to gold", "X13", "Hash keys; as-of joins; facts rebuilt by window; metrics and owners from the manifest", "part"),
    ("Serve", "Semantic, experiences", "X13", "Metrics defined once, certified before chat uses them; dashboards over the run tables", "part"),
]


def p_big():
    import json
    C = json.load(open(ROOT / "_guides" / "dpf_deck68.json"))
    lv = {c: l for c, _, l in LEVELS}
    rank = {"None": 0, "Partial": 1, "Offline": 1, "Laptop": 2, "DB": 3}
    worst = lambda c: min((lv[x] for x in c["concerns"]), key=lambda l: rank[l])
    svg = F.poster(C, LEVELS)
    (ROOT / "data-platform-factory").mkdir(exist_ok=True)
    (ROOT / "data-platform-factory" / "big-picture.svg").write_text('<?xml version="1.0" encoding="UTF-8"?>' + svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1) if "xmlns" not in svg[:200] else svg)
    order = []
    for c in C:
        if c["group"] not in order: order.append(c["group"])
    FUNCG = ["In Port: Ingestion", "Core Services", "Data Expectation Services", "Semantic layer", "BI Engineering", "AI Engineering", "ML Engineering", "Out Port"]
    pl = {"DB": "proven", "Laptop": "laptop", "Offline": "partly", "Partial": "partly", "None": "not yet"}
    def row(g):
        it = [c for c in C if c["group"] == g]
        xs = ", ".join(c["name"] for c in it if c["lead"] == "X") or "none"
        ys = ", ".join(c["name"] for c in it if c["lead"] == "Y") or "none"
        zs = ", ".join(c["name"] for c in it if c["lead"] == "Z") or "none"
        ports = sorted({p for c in it for p in c["ports"]})
        pr = [worst(c) for c in it]
        n3 = sum(1 for p in pr if p == "DB"); n0 = sum(1 for p in pr if p == "None")
        pf = f"{n3} of {len(it)} proven on Databricks" + (f"; {n0} not yet" if n0 else "")
        return f"<tr><td><b>{g}</b></td><td>{xs}</td><td>{ys}</td><td>{zs}</td><td>{pf}</td></tr>"
    def tbl(gs):
        return '<div class="sd-table"><table><tr><th>Group</th><th>X: the platform provides</th><th>Y: we provide (reusable)</th><th>Z: every platform still does</th><th>Proof today</th></tr>' + "".join(row(g) for g in gs) + "</table></div>"
    nf = [g for g in order if g not in FUNCG]
    lst = "".join(f"<tr><td>{c['deck']}</td><td>{c['name']}</td><td>{c['group']}</td><td>{ {'X':'platform','Y':'ours','Z':'every project'}[c['lead']] }</td><td>{', '.join(c['ports'])}</td><td>{pl[worst(c)]}</td></tr>" for c in C)
    inner = f"""<section>{fig(svg, "The whole idea: specs in, a generated agentic platform out; 68 concerns, each owned by the platform (X), our reusable libraries (Y) or every project (Z); proof under each; output ports at the end.")}
<p><a href="{BASE}big-picture.svg">Open the picture full size (SVG)</a></p>
<div class="sd-answer"><p><b>How to read it.</b> Top: specs go into the factory, reusable deterministic libraries do the work, agents help, a release gate decides, and a platform comes out. Middle: the data flows left to right. Below: 68 concerns, functional first and then non-functional, each coloured by who leads it: <b>X</b> the platform already provides it, <b>Y</b> we provide it as a reusable library (a purple diamond marks where an agent helper is designed), <b>Z</b> every project still has to do it. The circle on each is how much is proven. At the bottom is the evidence we run, and the output ports.</p></div>
<div class="sd-answer"><p><b>Honest status.</b> The deterministic libraries are built; the agent helpers (the diamonds) are designed and none is built yet. Benchmarks at scale are designed, not run: the plan has 14 worst cases for dashboards and 105 table-maintenance runs, and no benchmark yet exists for the API, events, feeds, sharing or Q&amp;A output ports. Proof circles are inherited from the 22 cross-cutting concerns each of the 68 serves, using the weakest one.</p></div></section>

<section><p class="eyebrow">Functional</p><h2>What the platform does to the data and how it serves it</h2>{tbl(FUNCG)}</section>
<section><p class="eyebrow">Non-functional</p><h2>How well it does it, and how it is run</h2>{tbl(nf)}</section>

<section><p class="eyebrow">Two lists, one idea</p><h2>68 concerns and 22 cross-cutting concerns</h2>
<p>The 68 are the concerns a client sees, grouped in 17 groups. The 22 cross-cutting concerns are the qualities underneath them, such as replay, lineage and cost; each of the 68 serves one or more. Proof levels are measured on the 22 and shown on the 68. See also <a href="{BASE}platform-coverage/">what the cloud already does</a>, <a href="{BASE}testing/">testing and the gap list</a> and <a href="{BASE}simulation/">the simulation</a>.</p>
<details><summary><b>All 68 concerns</b></summary>
<div class="sd-table"><table><tr><th>Id</th><th>Concern</th><th>Group</th><th>Led by</th><th>Ports</th><th>Proof</th></tr>{lst}</table></div></details></section>"""
    page("big-picture", "The big picture: the whole idea in one drawing", "One drawing of the Data Platform Factory: specs in, a generated agentic data platform out, 68 concerns each owned by the platform, our reusable libraries or every project, with proof and output ports.",
         "Specs in, a tested agentic platform out; every concern has an owner and a proof.", inner, "Data Platform Factory · big picture")


def p_measures():
    import yaml, html as H
    M = yaml.safe_load(open(Path.home() / "data-platform-catalog" / "measures" / "measures.yaml"))
    ms = M["measures"]; fam = M["families"]; per = M["personas"]
    e = H.escape
    order = []
    for m in ms:
        if m["family"] not in order: order.append(m["family"])
    ptab = "".join(f"<tr><td><b>{k}</b></td><td>{v['name']}</td><td>{e(v['asks'])}</td><td>{sum(1 for m in ms if k in m['personas'])}</td></tr>" for k, v in per.items())
    lt = "".join(f"<tr><td>{k}</td><td>{v}</td><td>{sum(1 for m in ms if m['lifecycle'] == k)}</td></tr>" for k, v in M["lifecycle"].items())
    at = "".join(f"<tr><td>{k}</td><td>{v}</td><td>{sum(1 for m in ms if m['automation'] == k)}</td></tr>" for k, v in M["automation"].items())
    def block(f):
        rows = "".join(f"<tr><td>{m['id']}</td><td><b>{e(m['name'])}</b><br>{e(m['question'])}</td><td>{e(m['formula'])}</td><td>{e(m['unit'])}</td><td>{m['better']}</td><td>{', '.join(m['personas'])}</td><td>{m['automation']}</td></tr>" for m in ms if m["family"] == f)
        n = sum(1 for m in ms if m["family"] == f)
        return f"<details><summary><b>{f} {e(fam.get(f, f))}</b> ({n})</summary><div class='sd-table'><table><tr><th>Id</th><th>Measure</th><th>Formula</th><th>Unit</th><th>Better</th><th>Who asks</th><th>Auto</th></tr>{rows}</table></div></details>"
    inner = f"""<section><div class="sd-answer"><p><b>Status.</b> This is a corpus of <b>candidates</b>. All {len(ms)} are marked proposed and none has a measured value yet. Nothing here is a certification claim. A measure becomes measured only when a run produces the value and links the evidence.</p></div>
<h2>Why a corpus first</h2>
<p>When a data platform is largely automated, a person cannot watch every pipeline. The platform has to show, for every concern, how well it is doing, in terms each stakeholder understands. So we list the measures before choosing any rating: restore time, throughput, cost per unit, freshness, erasure proof, agent override rate and more, each tied to a concern, a persona and a stage of life.</p>
<h2>How a measure is written</h2>
<p>Each has a question it answers, a formula, a unit, whether higher or lower is better, a kind (outcome, health or effort), who asks, the stage (build, run, change, recover, prove), a published standard where one exists, and how it is produced.</p></section>
<section><h2>Who asks what</h2><div class="sd-table"><table><tr><th>Code</th><th>Persona</th><th>Their question</th><th>Measures</th></tr>{ptab}</table></div></section>
<section><h2>Stage and how it is produced</h2><div class="sd-table"><table><tr><th>Stage</th><th>Meaning</th><th>Measures</th></tr>{lt}</table></div>
<div class="sd-table"><table><tr><th>Code</th><th>Produced by</th><th>Measures</th></tr>{at}</table></div></section>
<section><h2>Rating approach, to be calibrated</h2>
<ol><li>Publish raw values with evidence links first, never only a grade.</li><li>Bands come from measured runs across platforms, except where a standard already defines them (DORA, for example).</li><li>Each platform page shows the same measures, so platforms can be compared fairly.</li><li>Where a measure is not yet measured, the page says so.</li></ol>
<p>Standards drawn on: DORA, Google SRE, ISO/IEC 25012, DAMA-DMBOK, the FinOps Framework, OpenLineage, NIST AI RMF, and the privacy law duties named in the <a href="{BASE}platform-coverage/">coverage page</a>.</p></section>
<section><h2>All {len(ms)} measures by family</h2>{''.join(block(f) for f in order)}
<p>Source: the public <a href="https://github.com/dataagentsai/data-platform-catalog/tree/main/measures">data platform catalog</a> (measures folder).</p></section>"""
    page("measures", "Measures: how a platform proves itself", "A corpus of candidate measures for every concern, persona and lifecycle stage of a data platform, with a rating approach based on raw values and evidence.",
         "What a future, largely automated data platform should show, for every stakeholder.", inner, "Data Platform Factory · measures")


def main():
    p_hub(); p_one(); p_story(); p_arch(); p_io(); p_platform(); p_test(); p_design(); p_ind(); p_status(); p_options(); p_fail(); p_usp(); p_sim(); p_big(); p_measures(); p_roi()


if __name__ == "__main__":
    main()
