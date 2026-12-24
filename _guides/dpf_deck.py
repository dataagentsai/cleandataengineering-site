"""The Data Platform Factory slide deck at /data-platform-factory/deck/: ONE deck, cut to 5, 15, 30 or 60 minutes.

    python3 _guides/dpf_deck.py

Each slide has m = the shortest deck length that includes it (5, 15, 30 or 60). The page is standalone (not the site
shell): white, left slide list, arrow keys, N for presenter notes, P to print every slide of the chosen length.
Facts follow dpf.py (read its docstring). Retail and hospitality are proposed; say so on every slide that mentions them.
"""
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import dpf as D  # noqa: E402
import dpf_figs as F  # noqa: E402

OUT = ROOT / "data-platform-factory" / "deck" / "index.html"


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def tb(head, rows):
    return D.table(head, rows)


def cards(items):
    return D.cards(items)


def fg(svgs):
    return f'<div class="fig">{svgs}</div>'


per, TOT = D.coverage("aws-databricks")
N = sum(TOT.values())
PCT = {k: round(100 * TOT[k] / N) for k in TOT}


def _radar_data():
    keys = lambda name: next(r for r in D.MATRIX if r[0].startswith(name))[2]
    avg = lambda *rows: [round(sum(x) / len(x), 1) for x in zip(*rows)]
    ax = [keys("Simple"), keys("Easy to maintain"), avg(keys("Time to first"), keys("Time to the next")), keys("Proof"), keys("Extends"), keys("Portability"), keys("Production"), avg(keys("Low cost to build"), keys("Low cost to run"))]
    col = lambda r: [a[r] for a in ax]
    axes = ["Simple to|understand", "Easy to|maintain", "Time to|market", "Proof of|quality", "Reuse across|industries", "Portability", "Production|track record", "Low cost"]
    ser = [("A In-house", col(0), "#B79A3C", "#FFF0CC", 1.6), ("B Platform configured", col(1), "#6A7FB5", "#E4EAF8", 1.6), ("F AI-built", col(5), "#B8658F", "#F8E1EC", 1.6), ("G The Factory", col(6), "#1F1F1F", "#BFE3CC", 3)]
    return axes, ser


D_AX, D_SERIES = _radar_data()

S = []  # (m, section, title, body, notes)


def s(m, sec, title, body, notes=""):
    S.append((m, sec, title, body, notes))


# ---------------------------------------------------------------- the story (5 minutes)
s(5, "Story", "Data Platform Factory", f"""<p class="big">Build a company's data platform from specs, prove it in a simulated company before go-live, and reuse the factory for the next industry.</p>
<p class="small">Clean Data Engineering · December 2026 · Public specs and code, open for use and review</p>""",
  "Open with one sentence. Say how long you have, and that the deck is cut to length: what you see is the shortest version that still makes the case.")
s(5, "Story", "Every company builds the same platform again", f"""{ul(["Bring data in from many systems, clean it, keep its history, shape it, and give a manager one agreed number.",
    "Every company writes that by hand, and meets the same traps: a file sent twice, a column renamed overnight, an old change arriving after a new one.",
    "What the platform must do lives in a few people's heads. When they leave, or the cloud changes, much of it goes too.",
    "Two dashboards show two numbers for the same thing, and nobody can say why."])}""",
  "Make it concrete with one story from the audience's world, not ours. Ask: how many of you have seen a number change after a rerun?")
s(5, "Story", "What we do differently", f"""{cards([("mint", "Proof before go-live", "<p>A simulated company with an answer key breaks it on purpose; a gate blocks any number it cannot explain.</p>"),
    ("peri", "Reuse across industries", "<p>The engine and rules stay; the description, metrics and incidents change. The second platform should cost far less: our claim to measure.</p>"),
    ("butter", "Simple to understand, easy to change", "<p>Plain specs, products named in one place, a fix made once in the spec.</p>")])}<p class="big">Specs in. Proof out.</p>""",
  "State the three together. Then say what we lose on: production track record, scale, supplier size. Detail on the USP page.")
s(5, "Story", "Do what a car factory does", f"""{fg(F.factory(71))}<p>A workshop builds each product by hand. A factory writes the rules, the drawings and the tooling down once, so the second product costs less.</p>""",
  "Walk the picture left to right: three kinds of spec in, one platform out, a twin that tests it, gaps flow back to the specs.")
s(5, "Story", "Three things go in. A platform comes out.", f"""{cards([("peri", "Common specs", "<p>What every platform must have and must guarantee. Written once.</p>"),
    ("rose", "Company description", "<p>This company's sources, datasets and metrics, as data, not code.</p>"),
    ("mint", "Binding", "<p>Which cloud and tools. The only place products are named.</p>")])}
<p>The factory reads them and produces a working platform from source to dashboard. Reusable libraries do the heavy work; only small, per-company files are generated.</p>""",
  "Stress the last sentence: we do not write a new pipeline per company. Libraries are imported; only configuration is generated.")
s(5, "Story", "Break it before the business does", f"""{fg(F.gate(72))}<p>A simulated company, with an answer key, sends files twice, deletes rows, renames columns. Before any change ships, a gate runs it on clones and blocks any number it cannot explain.</p>""",
  "This is the proof slide. A claim of quality is an opinion; a planted fault caught at the layer we said catches it is evidence.")
s(5, "Story", "Same factory, different industry", f"""{fg(F.swap(73))}<p>Retail and hospitality are <b>proposed</b>. Manufacturing (a tyre maker) and a clinical trial are built and run end to end.</p>""",
  "Be explicit about status. Built: tyre maker and clinical. Partly: shop orders to silver. Proposed: hospitality.")
s(5, "Story", "Where it stands, and what we must still prove", f"""{tb(["", "Today"], [
    ["Platform", "About 21,000 lines; 36 decision records; 44 ports; 22 concerns; about 90 testable rules"],
    ["Proof", "Two industries run end to end; all 11 planted faults caught; release gate built"],
    ["Not yet", "A paying customer; a second industry measured against the first; production use"],
    ["The claim to prove", "<b>The second platform costs far less than the first</b>. We will measure it and publish the ratio"]])}""",
  "End on the honest claim. This is the number everything depends on. Offer the 15-minute version if there is interest.")

# ---------------------------------------------------------------- 15 minutes
s(15, "Why", "Why a factory beats a project", f"""{fg(F.cost_curve(74))}{tb(["", "Workshop", "Factory"], [
    ["Rules", "In people's heads", "Written, owned, shared"], ["Second product", "Starts again", "Reuses the first"],
    ["Move cloud", "Rebuild", "New binding; specs unchanged"], ["A mistake", "Fixed in code, repeated later", "Fixed in the spec first"]])}""",
  "The picture is a shape, not data: say so. The table is the real argument. The measured ratio will replace the picture.")
s(15, "What", "The platform it builds", f"""{fg(F.spine(75))}""",
  "Seven stages, three services, one control plane, 22 concerns across every stage. Silver is a faithful copy of each source; conforming happens in gold.")
s(15, "What", "The big picture: the whole idea", f"""{fg(F.poster(__import__("json").load(open(__import__("pathlib").Path(__file__).parent/"dpf_deck68.json")), D.LEVELS))}""", "One page: specs in, platform out. Colour is who leads each concern (X platform, Y ours, Z every project); circles are proof. Point at the white circles and the dashed benchmark tile yourself.")
s(15, "What", "Inputs, reusable libraries, outputs", f"""{fg(F.io(76))}<p>The big parts are libraries, written once and versioned. Only the small right-hand side is generated per company, so it is safe to regenerate.</p>""",
  "Answer the question every engineer asks: what is generated every time? Only job definitions, table definitions, views and documents.")
s(15, "Why", "What goes wrong in data platform projects", f"""{tb(["Failure", "Factory answer", "State"], [
    ["Wrong numbers reach the business, no alert", "Reconciliation every layer; checks in every run", D.st("built")], ["Schema change breaks a load silently", "Contract checked first; load stops and names the column", D.st("built")],
    ["A rerun doubles a number", "Batch key; void and rerun from bronze", D.st("built")], ["Knowledge leaves with people", "Written rules, 36 decisions, shipped explainer", D.st("built")],
    ["Moving cloud means a rebuild", "Products named only in the binding", D.st("part")], ["Does not scale", "Not proven yet", D.st("none")], ["Nobody uses it", "Evidence builds trust; adoption is delivery work", D.st("none")]])}
<p class="small">Most failures are about trust and change, not tools. Full list of 23 by phase: /data-platform-factory/why-projects-fail/</p>""",
  "Name the failures the audience has lived through. Then show which the factory addresses and which it cannot.")
s(30, "Why", "How we win: seven moves", f"""{ul(["Win the first 90 days: one thin slice, judged against an answer key.", "Make trust visible every week: evidence, not a status colour.", "Say the gaps first.",
    "Fix the spec, never only the code.", "Design for hand-over from day one: the client owns specs, worlds and explainer.", "Measure and publish the reuse ratio.", "Choose clients where a wrong number is expensive."])}""",
  "These are delivery rules, not features. The last one matters: a single small dataset does not need us.")
s(15, "Why", "Our coverage at a glance", f"""{fg(D.F.radar(D_AX, D_SERIES, 81))}<p class="small">Scored 1 to 5 by our judgment; the thick line is the Factory. It dips on production track record: true today, and why a pilot comes first.</p>""",
  "Read the dip aloud before anyone asks. Full matrix of 18 criteria and every persona: /data-platform-factory/usp/")
s(15, "What", "Your options for a data platform", f"""{tb(["Route", "Time to first trusted data", "Proof of quality"], [["Build in-house", "Months", "What you build"], ["Buy a platform, configure it", "Weeks", "Platform strong; trust work still yours"],
    ["Integrator", "Months", "A sign-off"], ["Assembled tools", "Weeks", "Parts strong; integrated proof yours"], ["AI-built", "Days to draft", "Varies; no answer key"],
    ["Factory " + D.st("part"), "Hypothesis: weeks once bound", "Planted faults, answer key, release gate"]])}<p class="small">Indicative bands, our judgment, not quotes. Ours is unmeasured; a pilot settles it. Full comparison: /data-platform-factory/options/</p>""",
  "Be fair to every option, then say where ours is weaker: no production track record. A pilot turns the hypothesis rows into measurements.")
s(15, "What", "Can the cloud do all of this itself?", f"""<p class="big">No. The platform does its own jobs. The cross-cutting jobs that make numbers trustworthy are the factory's.</p>
<div class="sd-table"><table><tr><th>Databricks on AWS: {N} concern-and-port pairs</th><th>Share</th></tr>
<tr><td>Platform covers it fully</td><td><b>{PCT['full']}%</b></td></tr><tr><td>Platform covers part; our library fills the gap</td><td><b>{PCT['part']}%</b></td></tr><tr><td>Platform has nothing; our library supplies it</td><td><b>{PCT['none']}%</b></td></tr></table></div>
{D.LEGEND}<p class="small">A count of pairs, not an estimate of effort. Source: the stack's coverage file, generated from the binding.</p>""",
  "Green: orchestration, secrets, keys, network. Pink: contract enforcement, reconciliation, replay clock, evidence, simulation. This is why a good platform does not make the factory unnecessary.")
s(15, "What", "Five specs, one rule: only the binding names products", f"""{fg(F.spec_stack(77))}""",
  "Read the rows top to bottom: why, true, exist, faced, does, which. The linter fails the build if a product name appears outside a binding file.")
s(15, "What", "Move cloud: write a new binding", f"""{ul(["A port is a fixed plug: a table, a secret, a file store, a run log. An adapter fits it to one product.",
    "Every adapter passes its port's contract tests, so a new one is accepted by tests, not trust.",
    "Binding has two layers: an engine (such as Databricks) and a cloud (AWS or Azure), composed into a stack.",
    "Honest status: Databricks on AWS and the Free Edition have run for real. Azure is bound on paper and tested against fakes."])}""",
  "Mention ADR-036: a second cloud is bound before agnosticism is claimed. We do not claim portability we have not shown.")
s(15, "Proof", "What the simulated company plants", f"""{tb(["Incident", "What must happen"], [
    ["The same delivery arrives again", "Refused; totals equal the answer key"], ["Rows deleted at the source", "Marked deleted, not counted as current"],
    ["An old change arrives after a newer one", "One current row, newest status"], ["A column is renamed", "Load stops and names the column"],
    ["A partner file is late", "Freshness breach raised"], ["A stream is replayed", "No double counting"]])}<p class="small">11 incident kinds are planted in the worked worlds, and all 11 are handled.</p>""",
  "Each row has a pass condition checked against the answer key. When production fails in a new way, the learning loop turns it into a new scenario.")
s(15, "Proof", "Seventeen kinds of test, four questions", f"""{cards([("peri", "Is the code right?", "<p>Static checks, unit tests (1,269 passed), contract tests, engine conformance (143 cases), spec tests.</p>"),
    ("rose", "Is the data right?", "<p>World against known answers, planted faults (11 of 11), metric answers (8 of 8), checks in every run.</p>"),
    ("butter", "Is this change safe?", "<p>Release gate, version comparisons, integration run in dev (not yet running).</p>"),
    ("mint", "Does it hold in operation?", "<p>Scenarios, recovery, performance, security, 30 days unattended (several still to do).</p>")])}""",
  "Figures are from the 15 November test strategy; re-check before quoting. Be open that the right-hand column has gaps.")
s(15, "Status", "What exists today", f"""{tb(["Part", "Status"], [
    ["Platform suite", D.st("built") + " ingestion, silver, gold, semantic layer, run log"], ["Specs and decisions", D.st("built") + " 36 decision records, 44 ports, 22 concerns"],
    ["Twin and gate", D.st("part") + " twin built; gate proven in tests, not yet from CI on Databricks"], ["Industries", D.st("built") + " manufacturing, clinical  " + D.st("part") + " retail  " + D.st("plan") + " hospitality"],
    ["Clouds", D.st("part") + " Databricks on AWS first; Azure on paper"], ["Self-healing and agents", D.st("none") + " designed only"]])}""",
  "Every number is checkable in the public repositories.")
s(15, "Status", "The honest gaps", f"""{ul(["No company's production runs on the factory yet.", "No paid customer, and no measured second-industry cost.", "Integration runs in dev, full scale and 30 days unattended are not done.",
    "Right to be forgotten and access-as-code are not deployed.", "The semantic layer is the thinnest stage.", "No licence chosen yet for the public code."])}""",
  "Naming gaps first earns trust. These are the items on the testing page's ordered list.")
s(15, "Next", "What we prove next, and what we are looking for", f"""{tb(["#", "Milestone", "Proves"], [
    ["1", "Extend the shop-orders slice to gold; time it", "A retail platform, with measured effort"], ["2", "Write the hospitality slice from the same format; time it", "The second-industry cost ratio"],
    ["3", "Run on a real AWS and a real Azure account", "Portability shown, not claimed"], ["4", "One design-partner pilot on real data", "It works outside a simulation"]])}
<p><b>Looking for:</b> a design partner in retail or hospitality, a cloud or platform partner for real-account proof, and reviewers of the specs.</p>""",
  "Close with the ask: a design partner, a platform partner, reviewers. Offer the ROI calculator as the next conversation.")

# ---------------------------------------------------------------- 30 minutes
s(30, "Depth: build", "A dataset's day, source to dashboard", f"""{tb(["Stage", "What happens", "Rule"], [
    ["Landing", "Files kept as received; a pull mover lands them like a push", "Never changed"], ["Bronze", "Raw, append-only, with ingest metadata", "Replayable"],
    ["Silver", "Typed, deduplicated, history kept, bad rows quarantined", "Source-aligned; no business conforming"], ["Gold", "Dimensions and facts in business shape", "Reads only silver"],
    ["Semantic", "Metrics defined once", "Certified before chat may use them"], ["Experiences", "Dashboards, chat, APIs, ML", "Use the semantic layer"]])}""",
  "Walk one dataset through. Point out that each stage has a rule that can fail.")
s(30, "Depth: build", "Bronze to silver: thirteen standard stages", f"""<p>Pure functions: tables in, tables out, no reads or writes (ADR-013). Each can be tested with plain tables.</p>
<p class="mono">contract_check · project · hygiene · parse_type · time · standardise · personal_data · row_filter · quality · duplicates · keys · history · provenance</p>
<p>The kernel owns the order and settings. An adapter owns reading and writing. Optional stages are switched off by registered settings, never by editing code.</p>""",
  "The stage list is the actual order in the code. Pure functions explain why the unit test suite is large and fast.")
s(30, "Depth: build", "Silver to gold: facts and dimensions", f"""{ul(["Dimensions get deterministic hash keys, with reserved members for unknown and late-arriving (ADR-004).", "History dimensions are joined as of the event, not as of today (ADR-005).",
    "Facts are tables rebuilt by window, and a window is complete only when every input has caught up (ADR-006, ADR-018).", "Corrections live in their own table and reach gold through a defined path (ADR-017)."])}""",
  "Use a retail example: a product's price changes; last month's sale must keep last month's price.")
s(30, "Depth: build", "The semantic layer: a number defined once", f"""{ul(["Each metric has one definition, with its joins and its grain.", "Two dashboards cannot show two numbers for the same thing.",
    "Metrics are certified with known answers before a conversation interface may use them (ADR-022).", D.st("part") + " This is the thinnest stage today: the port exists with little behind it."])}""",
  "Be frank that this is the least built stage.")
s(30, "Depth: build", "What an operator sees", f"""{ul(["One run id is the trace id; a run is followed through every layer.", "Every hop stamps its time; delay is reported end to end and per hop (ADR-034).",
    "Run log, file outcomes and a configuration fingerprint on every batch.", "Owners judge; observability reports are pushed by runs (ADR-024).", "Lineage events in an open shape before they reach the catalog."])}""",
  "Mention the operations page and dashboards.")
s(30, "Depth: build", "A bad load is voided and rerun, not patched", f"""{ul(["Void the batch, rebuild silver from bronze (ADR-025).", "Retention is set per dataset, and reload starts from the nearest correct copy (ADR-029).",
    "A duplicate delivery is refused by a batch key; a rerun never doubles a number.", "History a source already keeps is validated, not rebuilt (ADR-032)."])}<p class="small">Proven on Databricks Free Edition for replay and void; recovery of a withdrawn load on Databricks is still to prove.</p>""",
  "No manual surgery on silver. That rule is what makes recovery repeatable.")
s(30, "Depth: prove", "The release gate in detail", f"""{fg(F.gate(78))}<p class="small">Comparison is pure code. Proven on an in-memory adapter; the Databricks clone adapter waits for a bound workspace.</p>""",
  "Three checks: against the answer key, against production, per day.")
s(30, "Depth: industries", "A new industry in six steps", f"""{fg(F.line(79))}""",
  "Steps 1 and 2 take domain knowledge. Steps 3 to 6 are the same every time. Misses go back to the spec.")
s(30, "Depth: industries", "Retail: what changes " + "(proposed)", f"""{tb(["", "Retail"], [["Sources", "Point of sale, web orders, stock, promotions, supplier feeds"], ["Hard history", "Prices and promotions change; products renumbered; returns"],
    ["Gold", "Sales, stock snapshot, product and store dimensions"], ["Metrics", "Sales, margin, sell-through, stock cover"],
    ["Incidents to plant", "Duplicate store batch, late store file, price corrected after the fact, SKU renumbering"], ["Likely new work", "Point-of-sale and e-commerce feeds; possibly streaming"]])}
<p class="small">Today: one clothing shop's orders are specified and run to silver. The rest is the plan.</p>""",
  "Do not claim retail is built. It is the closest slice to done.")
s(30, "Depth: industries", "Hospitality: what changes " + "(proposed)", f"""{tb(["", "Hospitality"], [["Sources", "Property management system, booking engine, channel manager, restaurant till"], ["Hard history", "Bookings modified, cancelled, rebooked; rates loaded late"],
    ["Gold", "Room-night revenue, stays, property, room type, channel"], ["Metrics", "Occupancy, average daily rate, revenue per available room, pickup, cancellations"],
    ["Incidents to plant", "Reservation changed after check-in, cancel then rebook, night-audit cut-off"], ["Likely new work", "A connector per property-system vendor"]])}
<p class="small">Not yet specified. Industry research exists; the slice does not.</p>""",
  "Standard hotel measures. A connector per vendor is the main new engineering.")
s(30, "Depth: industries", "Built today: manufacturing and clinical", f"""{tb(["", "Tyre maker", "Clinical trial"], [["Contracts", "15", "16"], ["Manifests", "20", "21"], ["World", "14 days, 11 incidents", "14 days, 12 incidents, plus a compressed 3-day calendar"],
    ["Run", "End to end on a laptop and on Databricks Free Edition", "End to end on the local engine"]])}""",
  "These are the evidence that one engine serves two industries.")
s(30, "Depth: operate", "Who does what: seven roles, one library", f"""{ul(["Data architect: the whole picture and the first manifest.", "Platform architect: the platform catalog and the binding.", "Data engineering lead: pipeline patterns and the framework.",
    "Analytics engineer: the semantic model.", "Plus roles for quality, governance and operations."])}<p class="small">Each writes the part only they know. In a small team one person holds two roles.</p>""",
  "See the leaders page on spec-driven development for data platforms.")
s(30, "Depth: operate", "Production readiness, in order", f"""{ul(["Integration run in dev for every generated job.", "Three-day world in CI on every merge, both engines.", "Release gate run from CI against Databricks.", "Secret scan and personal-data scan.",
    "Full-scale 14-day run, then 30 days unattended."])}<p class="small">Twelve gaps in total, each with a reason. Ready means all closed and a named owner has signed the release.</p>""",
  "Readiness is a checklist with evidence, not an opinion.")
s(30, "Depth: business", "The return, with your numbers", f"""{ul(["Build cost: framework plus datasets times days times day rate.", "Run cost: new datasets plus incidents that reach the business.", "Move cost: the share rebuilt if you change cloud.",
    "Starting values are placeholders. The factory's side will be replaced by measured values from a pilot."])}<p>Interactive calculator: /data-platform-factory/roi/</p>""",
  "Do the calculation live with the audience's own figures. Never defend a default.")

# ---------------------------------------------------------------- 60 minutes
ADR_ROWS = [[f"ADR-{n}", ti, why] for n, ti, why in D.ADRS]
s(60, "Deep dive", "Ten decisions that shape every platform", tb(["Record", "Decision", "Why it matters"], ADR_ROWS[:5]), "There are 36 decision records; these are the ones most often asked about. Continue on the next slide.")
s(60, "Deep dive", "Ten decisions, continued", tb(["Record", "Decision", "Why it matters"], ADR_ROWS[5:]), "")
s(60, "Deep dive", "Several golden paths, chosen by benchmark", f"""{ul(["Each lane has several golden paths; the path is chosen per dataset by benchmark, not by opinion (ADR-030).", "Two bronze-to-silver engines sit behind one port, chosen per dataset (ADR-035).",
    "Row formats move data; columnar files store it; landing keeps what arrived (ADR-031).", "The table format is itself a binding choice, behind a table port (ADR-027)."])}<p class="small">The format benchmark is not yet built.</p>""",
  "Explain that choices are recorded as decisions with options weighed, so a new engineer can see why.")
s(60, "Deep dive", "One catalog of record", f"""{ul(["One catalog per environment and layer (ADR-012).", "One catalog of record; other engines federate over an open protocol (ADR-028).", "Governance, tags, owners and the glossary are generated from the manifest."])}""", "")
s(60, "Deep dive", "Deployment realms", f"""{tb(["Realm", "What it holds", "State"], [["Databricks", "Bundle, pipelines, dashboards, governance generators", D.st("built") + " Free Edition run"],
    ["AWS with Databricks", "Infrastructure, Lake Formation grants, metadata setup, generator", D.st("part") + " tested offline; live run pending"], ["Azure with Databricks", "Data Factory generator, runbook, bundle", D.st("part") + " tested against fakes"]])}""",
  "Each realm is generated from the stack file. A client adopting need not use our site: the explainer ships in the repository.")
s(60, "Deep dive", "The six steps a change climbs", f"""{ul(["1 Commit: static checks, unit and contract tests.", "2 Pull request: plus conformance, spec and infrastructure tests, anti-pattern scan against a baseline.", "3 Merge: three-day world against known answers.",
    "4 Deploy to dev: every generated job runs once.", "5 Release: the gate on clones of production.", "6 Production: checks inside every run."])}<p class="small">Steps 1 to 3 run today; 4 and 5 are written and wait for accounts; 6 runs in every proof run.</p>""",
  "Cheap tests catch most problems first.")
s(60, "Deep dive", "All 22 concerns, by group, on Databricks on AWS", "".join(
    f'<p class="grp"><b>{g}</b></p><div class="sd-table"><table>' + "".join(f"<tr><td>{c}</td><td>{D.CONCERN_NAME[c]}</td><td>{D.bar(per[c])}</td></tr>" for c in ids) + "</table></div>" for g, q, ids in D.GROUPS[:3]) +
  D.LEGEND + '<p class="small">Continued on the next slide.</p>', "")
s(60, "Deep dive", "All 22 concerns, continued", "".join(
    f'<p class="grp"><b>{g}</b></p><div class="sd-table"><table>' + "".join(f"<tr><td>{c}</td><td>{D.CONCERN_NAME[c]}</td><td>{D.bar(per[c])}</td></tr>" for c in ids) + "</table></div>" for g, q, ids in D.GROUPS[3:]) + D.LEGEND, "")
s(60, "Deep dive", "Assurance: rules that can fail", f"""{ul(["About 90 obligations; each names how it is enforced.", "The build refuses a rule with no test and no recorded waiver.", "47 of 89 were named in tests on 13 November; the target is all, with a waiver where a test is not possible.",
    "The catalog begins from the tested checks of an earlier open project, keeping their ids."])}""", "")
s(60, "Deep dive", "Agents propose, gates decide", f"""{ul(["Agents may draft manifests, suggest rules, triage failures and write documents.", "They open changes that the release gate judges; they never touch production.", "They follow the same kernel as everything else (ADR-023).",
    D.st("none") + " The agent plane is designed, not built. The platform works without it."])}""", "Resist selling autonomy. The claim we can prove is: generated from specs, operated with human approval.")
s(60, "Deep dive", "Cost and performance", f"""{ul(["Cost is a separate product by design: usage is read, rules name waste, a replay twin would prove a saving (a proposed third factory).", "Tags are generated into the bundle.",
    "Compaction and snapshot expiry have run on Databricks; hop times are measured on the laptop only; full scale is not yet run."])}""", "")
s(60, "Deep dive", "Risks and how they are handled", f"""{tb(["Risk", "Answer"], [["Platform vendors absorb the cross-cutting jobs", "Good: pink rows turn green and our library shrinks; the specs and the gate remain"],
    ["A simulation is not the real world", "Real failures become new scenarios; pilot on real data is milestone 4"], ["Each industry needs new work", "Said openly: sources, metrics, incidents; measured, not hidden"],
    ["Portability is claimed, not shown", "Second cloud bound first; real accounts pending"], ["A single builder", "Open specs and code, a licence decision, and design partners"]])}""",
  "Take the hard questions here. The private prep notes cover more.")
s(60, "Deep dive", "Is it truly a factory? Six checks", f"""{tb(["Check", "Answer"], [["Rules written, owned, shared across products?", D.st("built")], ["Common, domain and binding kept apart?", D.st("built")], ["One place names a product?", D.st("built")],
    ["A twin runs the real build with planted faults?", D.st("part") + " two industries"], ["A miss is fixed in the spec first?", D.st("part")], ["The second product is measurably cheaper?", D.st("none") + " the claim to prove"]])}""", "End the deep dive here, on the one open check.")
s(60, "Close", "Where to read and run it", f"""{ul(["Code: github.com/dataagentsai/data-platform-suite", "Specs: github.com/dataagentsai/data-platform-catalog", "Pages: cleandataengineering.ai/data-platform-factory/",
    "Run it on a laptop: three simulated days through every layer, compared with the answer key."])}<p class="big">Questions.</p>""", "")

# ---------------------------------------------------------------- the page
LENGTHS = [5, 15, 30, 60]


def build():
    items = []
    for i, (m, sec, title, body, notes) in enumerate(S):
        items.append(f'<section class="slide" data-m="{m}" data-i="{i}" id="s{i}"><p class="kick">{E(sec)}</p><h2>{title}</h2><div class="body">{body}</div>'
                     f'<aside class="notes"><b>Presenter notes</b> {E(notes) or "—"}</aside></section>')
    counts = {L: sum(1 for x in S if x[0] <= L) for L in LENGTHS}
    css = r"""
:root{--ink:#1F1F1F;--muted:#555;--line:1.5px solid var(--ink);--wob:255px 18px 225px 18px/18px 225px 18px 255px;--peri-wash:#F1F4FB;--butter-wash:#FFF8E8;--rose-wash:#FCF2F7;--mint-wash:#F0F8F3;--lilac-wash:#F6F2FC;--sky-wash:#EFF8FB;--faint:#777;--rule-firm:#cfd2dc;--surface-2:#f4f5f9}
*{box-sizing:border-box}html,body{margin:0;height:100%}body{font:17px/1.55 "DM Sans",system-ui,sans-serif;color:var(--ink);background:#fff;display:grid;grid-template-columns:260px 1fr;grid-template-rows:auto 1fr}
header{grid-column:1/3;display:flex;gap:14px;align-items:center;padding:10px 18px;border-bottom:var(--line);flex-wrap:wrap}
header b{font-family:"Patrick Hand",cursive;font-size:22px}header a{color:var(--ink)}
.len button{font:inherit;border:var(--line);background:#fff;border-radius:999px;padding:3px 14px;cursor:pointer;margin-right:6px}.len button.on{background:var(--butter-wash);font-weight:700}
nav{overflow:auto;border-right:var(--line);padding:12px 10px;font-size:14px}nav a{display:block;padding:4px 8px;border-radius:8px;text-decoration:none;color:var(--ink)}nav a.on{background:var(--mint-wash);font-weight:700}nav .sec{font-weight:700;margin:10px 4px 2px;color:var(--muted);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
main{overflow:auto;padding:30px 44px}
.slide{display:none;max-width:980px;margin:0 auto}.slide.cur{display:block}
.kick{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);margin:0}
h2{font-family:"Patrick Hand",cursive;font-weight:400;font-size:38px;line-height:1.1;margin:4px 0 16px}
.big{font-size:23px;line-height:1.4}.small{font-size:14px;color:var(--muted)}.mono{font-family:"JetBrains Mono",monospace;font-size:14px;background:var(--surface-2);padding:10px 14px;border-radius:10px}
.fig svg{width:100%;height:auto}.body ul{padding-left:22px}.body li{margin:6px 0}
.notes{display:none;margin-top:20px;border:1.5px dashed var(--ink);border-radius:12px;padding:10px 16px;background:var(--butter-wash);font-size:14px}body.shownotes .slide.cur .notes{display:block}
.sd-table{overflow-x:auto;margin:10px 0}.sd-table table{border-collapse:collapse;width:100%;font-size:15px}.sd-table th,.sd-table td{border-bottom:1px solid var(--rule-firm);padding:8px 10px;text-align:left;vertical-align:top}.sd-table th{background:var(--surface-2)}
.sd-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.sd-card{border:var(--line);border-radius:var(--wob);padding:12px 16px;background:var(--mint-wash)}.sd-card.peri{background:var(--peri-wash)}.sd-card.rose{background:var(--rose-wash)}.sd-card.butter{background:var(--butter-wash)}.sd-card.lilac{background:var(--lilac-wash)}.sd-card h3{font-family:"Patrick Hand",cursive;font-weight:400;font-size:23px;margin:0 0 4px}.sd-card p{margin:5px 0;font-size:15px}
.dpf-status{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;border:1.5px solid var(--ink);border-radius:999px;padding:0 9px}.st-built{background:var(--mint-wash)}.st-part{background:var(--butter-wash)}.st-plan{background:var(--rose-wash)}.st-none{background:#fff}
.bar{position:fixed;right:18px;bottom:12px;font-size:13px;color:var(--muted)}
@media(max-width:860px){body{grid-template-columns:1fr}nav{display:none}main{padding:20px 16px}}
@media print{header,nav,.bar{display:none}body{display:block}main{overflow:visible;padding:0}.slide{display:none!important;break-after:page;page-break-after:always}.slide.pr{display:block!important}.notes{display:block!important}}
"""
    js = r"""
(function(){
var L=15,cur=0,sl=[].slice.call(document.querySelectorAll('.slide')),nv=document.getElementById('nav');
function vis(){return sl.filter(function(x){return +x.dataset.m<=L;});}
function render(){var v=vis();sl.forEach(function(x){x.classList.remove('cur','pr');});v.forEach(function(x){x.classList.add('pr');});
 if(cur>=v.length)cur=v.length-1;if(cur<0)cur=0;v[cur].classList.add('cur');
 var h='',last='';v.forEach(function(x,i){var s=x.querySelector('.kick').textContent;if(s!==last){h+='<div class="sec">'+s+'</div>';last=s;}
  h+='<a href="#s'+x.dataset.i+'" data-k="'+i+'" class="'+(i===cur?'on':'')+'">'+(i+1)+'. '+x.querySelector('h2').textContent+'</a>';});nv.innerHTML=h;
 document.getElementById('pos').textContent=(cur+1)+' / '+v.length+' · about '+L+' minutes';
 document.querySelectorAll('.len button').forEach(function(b){b.classList.toggle('on',+b.dataset.l===L);});
 try{history.replaceState(null,'','#s'+v[cur].dataset.i+'-'+L);}catch(e){}
 document.querySelector('main').scrollTop=0;}
nv.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;e.preventDefault();cur=+a.dataset.k;render();});
document.querySelectorAll('.len button').forEach(function(b){b.onclick=function(){L=+b.dataset.l;cur=0;render();};});
document.addEventListener('keydown',function(e){var v=vis();if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){cur=Math.min(cur+1,v.length-1);render();e.preventDefault();}
 else if(e.key==='ArrowLeft'||e.key==='PageUp'){cur=Math.max(cur-1,0);render();}else if(e.key==='n'||e.key==='N'){document.body.classList.toggle('shownotes');}else if(e.key==='p'||e.key==='P'){window.print();}});
var m=location.hash.match(/-(5|15|30|60)$/);if(m)L=+m[1];render();
})();
"""
    btns = "".join(f'<button data-l="{L}">{L} min · {counts[L]} slides</button>' for L in LENGTHS)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Data Platform Factory: the deck · Clean Data Engineering</title>
<meta name="description" content="One slide deck for the Data Platform Factory, cut to 5, 15, 30 or 60 minutes, with presenter notes. Specs in, a data platform out, tested in a simulated company.">
<link rel="canonical" href="https://cleandataengineering.ai/data-platform-factory/deck/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,600;9..40,700&family=Patrick+Hand&family=JetBrains+Mono:wght@500&display=swap">
<style>{css}</style></head><body>
<header><b>Data Platform Factory</b><span class="len">{btns}</span><span class="small">← → keys · N notes · P print</span><a href="/data-platform-factory/">All materials</a></header>
<nav id="nav" aria-label="Slides"></nav>
<main>{"".join(items)}</main><div class="bar" id="pos"></div>
<script>{js}</script></body></html>"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html)
    print("wrote", OUT.relative_to(ROOT), {L: counts[L] for L in LENGTHS})


if __name__ == "__main__":
    build()
