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
    ("deck", "The slide deck", "One deck, cut to 5, 15, 30 or 60 minutes. Presenter notes on every slide.", "5 to 60 minutes"),
    ("architecture", "Architecture", "The factory's parts, the platform it builds, ports and adapters, clouds, and what is built.", "25 minutes"),
    ("inputs-outputs", "Inputs, libraries and outputs", "What goes into the factory, what is reused and never regenerated, and what comes out.", "10 minutes"),
    ("platform-coverage", "What the cloud already does", "All 22 cross-cutting concerns: what the platform covers, what our libraries add, what is left per platform.", "15 minutes"),
    ("testing", "Testing, production readiness and DataTwin", "The 17 kinds of test, what blocks a release, and the ordered list of what stands between today and production.", "20 minutes"),
    ("design", "Design", "How a platform is made, how a release is judged, ten decisions that shape every platform.", "25 minutes"),
    ("industries", "One factory, many industries", "What stays and what changes for retail, hospitality, manufacturing and clinical.", "15 minutes"),
    ("status", "Status and roadmap", "What is built, what is not, and the six checks for whether this is truly a factory.", "10 minutes"),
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
                   for (s, ti, one, ln), c in zip(PAGES, ["butter", "mint", "peri", "rose", "lilac", "butter", "mint", "peri", "rose", "lilac", "butter"]))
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


def main():
    p_hub(); p_one(); p_story(); p_arch(); p_io(); p_platform(); p_test(); p_design(); p_ind(); p_status(); p_roi()


if __name__ == "__main__":
    main()
