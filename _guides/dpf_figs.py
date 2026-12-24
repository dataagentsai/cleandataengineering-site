"""Drawings for the Data Platform Factory pages and deck (shared, so the page and the deck show the same pictures).

Uses the Software Factories kit (sf_kit.py). Every figure has its own number n so SVG filter ids never clash when
several sit on one page. Figures return an <svg> string.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sf_kit as sd  # noqa: E402

box, t, arrow, svg, WASH, INK = sd.box, sd.t, sd.arrow, sd.svg, sd.WASH, sd.INK


def rect(x, y, w, h, fill="#fff", r=12, dash=False):
    d = ' stroke-dasharray="6 6"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"{d}/>'


# ---------------------------------------------------------------- 1. the factory, with data names
def factory(n=51):
    b = t(150, 36, "Specs in", 24, hand=True) + t(520, 36, "The factory", 24, hand=True) + t(860, 36, "A platform out", 24, hand=True)
    specs = [("Common specs", "true for every platform", "what must exist, what must be true", WASH["peri"], 56),
             ("Company description", "this business only", "sources, datasets, metrics, world", WASH["rose"], 176),
             ("Binding", "which cloud, which tools", "the only place products are named", WASH["mint"], 296)]
    for title, sub, sub2, fill, y in specs:
        b += box(n, 30, y, 250, 102, fill)
        b += t(155, y + 36, title, 22, hand=True) + t(155, y + 62, sub, 13.5, fill="#444") + t(155, y + 82, sub2, 12.5, fill="#444")
        b += arrow(n, f"M285,{y + 51} L372,{200 + (y - 176) // 4}")
    b += box(n, 376, 56, 290, 342, WASH["lilac"])
    steps = [("1", "Read and check the specs"), ("2", "Generate pipelines"), ("3", "Run and observe")]
    for k, (no, label) in enumerate(steps):
        y = 88 + k * 100
        b += rect(398, y, 246, 66, "#fff")
        b += sd.num(424, y + 33, no) + t(540, y + 39, label, 15.5)
        if k < 2:
            b += arrow(n, f"M521,{y + 68} L521,{y + 98}")
    b += arrow(n, "M670,150 L732,150")
    b += box(n, 736, 56, 236, 150, WASH["butter"])
    b += t(854, 100, "A working", 22, hand=True) + t(854, 124, "data platform", 22, hand=True)
    b += t(854, 152, "source to dashboard", 14) + t(854, 172, "on your cloud", 14)
    b += arrow(n, "M854,214 L854,252")
    b += box(n, 736, 258, 236, 140, WASH["sky"])
    b += t(854, 296, "The twin and gate", 20, hand=True) + t(854, 322, "a simulated company", 14) + t(854, 342, "breaks it on purpose;", 14) + t(854, 362, "a bad release is blocked", 14)
    b += arrow(n, "M732,330 L670,330", dash=True) + t(700, 320, "proof", 12.5, fill="#444")
    b += arrow(n, "M854,404 C854,446 155,446 155,404", dash=True)
    b += t(500, 470, "A gap the twin finds is fixed in the spec first, then the factory runs again", 15, hand=True)
    return svg(n, 1000, 486, b, "Three kinds of spec go into the factory, which produces a data platform; a twin and release gate test it and send gaps back to the specs")


# ---------------------------------------------------------------- 2. the spine
STAGE = [("Sources", "databases, files,\nAPIs, streams", "#F4F4F2"), ("Landing", "files as\nreceived", "#FFFFFF"), ("Bronze", "raw, append-only,\nreplayable", "#F3E3D3"),
         ("Silver", "typed, deduped,\nhistory kept", "#ECEDEF"), ("Gold", "business shape:\nfacts, dimensions", "#FFF4D9"), ("Semantic", "metrics defined\nonce", "#F8EBF1"),
         ("Experiences", "dashboards, chat,\nAPIs, ML", "#E9EDF8")]


def spine(n=52):
    b = ""
    w, gap, x0 = 118, 26, 14
    for i, (nm, sub, fill) in enumerate(STAGE):
        x = x0 + i * (w + gap)
        b += box(n, x, 96, w, 118, fill)
        b += t(x + w / 2, 132, nm, 19, hand=True)
        for k, ln in enumerate(sub.split("\n")):
            b += t(x + w / 2, 160 + k * 20, ln, 12.5)
        if i < len(STAGE) - 1:
            b += arrow(n, f"M{x + w + 3},155 L{x + w + gap - 3},155")
    for x1, x2, label, fill in [(14, 14 + 4 * (w + gap) - gap, "Service A: acquire (sources to silver)", WASH["peri"]), (14 + 4 * (w + gap), 14 + 5 * (w + gap) + w, "Service B: model", WASH["rose"]),
                                (14 + 6 * (w + gap), 14 + 6 * (w + gap) + w, "C: serve", WASH["mint"])]:
        b += f'<path d="M{x1},84 v-10 h{x2 - x1} v10" fill="none" stroke="{INK}" stroke-width="1.5"/>' + t((x1 + x2) / 2, 66, label, 15, hand=True)
    b += rect(14, 244, 972, 46, WASH["mint"]) + t(500, 264, "Control plane: one metadata store says what to load and how to treat it; the same code runs every dataset", 14, bold=True)
    b += t(500, 282, "manifest, validator, metadata database, generators, run log, orchestration", 12.5, fill="#444")
    b += rect(14, 304, 972, 70, WASH["butter"])
    b += t(500, 326, "22 concerns cut across every stage", 14, bold=True)
    b += t(500, 348, "quality, contracts, lineage, freshness, cost, security, privacy, audit, replay, testing, recovery, performance, simulation", 12.5, fill="#444")
    return svg(n, 1000, 392, b, "The platform the factory builds: seven stages from sources to experiences in three services, with a control plane and 22 cross-cutting concerns")


# ---------------------------------------------------------------- 3. the line: a new industry in six steps
LINE = [("1", "Discover", "sources, owners,\nthe questions asked"), ("2", "Describe", "contracts and\nmanifests (data)"), ("3", "Bind", "pick cloud and\nengine profile"),
        ("4", "Build", "generate pipelines;\nwrite only the gap"), ("5", "Twin", "simulate the company,\nplant its incidents"), ("6", "Release", "gate on clones,\nthen operate")]


def line(n=53):
    b = ""
    w, gap = 140, 22
    for i, (no, nm, sub) in enumerate(LINE):
        x = 14 + i * (w + gap)
        fill = [WASH["rose"], WASH["rose"], WASH["mint"], WASH["lilac"], WASH["sky"], WASH["butter"]][i]
        b += box(n, x, 50, w, 150, fill)
        b += sd.num(x + 24, 78, no) + t(x + w / 2 + 12, 84, nm, 20, hand=True)
        for k, ln in enumerate(sub.split("\n")):
            b += t(x + w / 2, 130 + k * 20, ln, 12.5)
        if i < 5:
            b += arrow(n, f"M{x + w + 3},125 L{x + w + gap - 3},125")
    b += arrow(n, "M870,206 C870,260 90,260 90,206", dash=True)
    b += t(480, 284, "Every miss goes back to the spec, so the next company starts with it already fixed", 15, hand=True)
    b += rect(14, 308, 972, 40, "#fff", dash=True) + t(500, 333, "Steps 1 and 2 are where an industry's knowledge goes. Steps 3 to 6 are the same every time.", 14, bold=True)
    return svg(n, 1000, 362, b, "Six steps to a platform for a new industry: discover, describe, bind, build, twin, release; misses flow back to the spec")


# ---------------------------------------------------------------- 4. the release gate
def gate(n=54):
    b = ""
    items = [("A change", "new code or a\nchanged manifest", WASH["butter"]), ("Clone prod", "shallow clones;\nno data copied", WASH["sky"]), ("Run the change", "on the clones only", WASH["lilac"]),
             ("Compare", "with the oracle\nand with prod", WASH["rose"])]
    for i, (nm, sub, fill) in enumerate(items):
        x = 14 + i * 190
        b += box(n, x, 54, 160, 110, fill)
        b += t(x + 80, 92, nm, 19, hand=True)
        for k, ln in enumerate(sub.split("\n")):
            b += t(x + 80, 120 + k * 19, ln, 12.5)
        if i < 3:
            b += arrow(n, f"M{x + 163},109 L{x + 187},109")
    b += arrow(n, "M884,109 L920,109")
    b += box(n, 800, 190, 190, 70, WASH["mint"]) + t(895, 222, "Pass: release", 19, hand=True) + t(895, 244, "every number explained", 12.5)
    b += box(n, 800, 280, 190, 70, "#F9D6D6") + t(895, 312, "Block", 19, hand=True) + t(895, 334, "an unexplained difference", 12.5)
    b += arrow(n, "M884,168 L895,186") + arrow(n, "M860,168 C820,230 760,300 796,314", dash=True)
    b += t(380, 214, "The gate checks three things", 17, hand=True)
    for k, ln in enumerate(["1. Row counts and sums equal the simulated world's known answer, within tolerance", "2. Keys and totals equal production, unless the change says it moves them",
                            "3. Differences are also checked per day, so a row moved between days still shows"]):
        b += t(40, 246 + k * 30, ln, 14, anchor="start")
    b += t(380, 360, "The clones are dropped whatever happens", 14, hand=True)
    return svg(n, 1000, 380, b, "The release gate: a change runs on clones of production, is compared with the oracle and with production, and is passed or blocked")


# ---------------------------------------------------------------- 5. what stays, what changes
def swap(n=55):
    b = t(250, 34, "Stays the same for every industry", 21, hand=True) + t(760, 34, "Changes for each industry", 21, hand=True)
    stay = ["The spine: sources to experiences", "The 22 concerns and the assurance rules", "The engine and the control plane",
            "The twin and the release gate", "The ports; the adapters per cloud", "The method of building and proving"]
    chg = [("Sources and their quirks", "POS, booking engine, ERP, lab system"), ("The business model", "what a sale, a stay, a batch is"),
           ("Metrics and their definitions", "margin, RevPAR, scrap rate, query rate"), ("Incidents the world plants", "what goes wrong in this trade"),
           ("Rules from the regulator", "card data, guest data, patient data"), ("Sometimes: a new connector", "the one thing that is real code")]
    b += box(n, 20, 52, 460, 330, WASH["peri"])
    for k, s in enumerate(stay):
        b += t(40, 96 + k * 50, "✓ " + s, 15.5, anchor="start")
    b += box(n, 510, 52, 470, 330, WASH["rose"])
    for k, (a, c) in enumerate(chg):
        b += t(530, 90 + k * 50, a, 15.5, anchor="start", bold=True) + t(530, 110 + k * 50, c, 13, anchor="start", fill="#444")
    b += arrow(n, "M484,217 L506,217")
    return svg(n, 1000, 398, b, "What stays the same and what changes when the factory builds a platform for a different industry")


# ---------------------------------------------------------------- 6. workshop vs factory
def cost_curve(n=56):
    b = rect(40, 30, 920, 300, "#fff", r=14)
    b += t(500, 56, "What each new platform costs to build (illustrative shape, not measured)", 16, hand=True)
    # workshop: flat bars; factory: falling bars
    bars_w = [200, 200, 200, 200]
    bars_f = [200, 140, 100, 80]
    for i, (a, c) in enumerate(zip(bars_w, bars_f)):
        x = 120 + i * 200
        b += f'<rect x="{x}" y="{300 - a}" width="64" height="{a}" rx="6" fill="{WASH["butter"]}" stroke="{INK}" stroke-width="1.5"/>'
        b += f'<rect x="{x + 74}" y="{300 - c}" width="64" height="{c}" rx="6" fill="{WASH["mint"]}" stroke="{INK}" stroke-width="1.5"/>'
        b += t(x + 70, 322, f"Platform {i + 1}", 13)
    b += rect(700, 66, 14, 14, WASH["butter"], r=3) + t(722, 78, "Built by hand each time", 13, anchor="start")
    b += rect(700, 90, 14, 14, WASH["mint"], r=3) + t(722, 102, "Built in a factory", 13, anchor="start")
    b += t(500, 356, "The claim to test: the second and third platforms cost far less. We will report the measured ratio, not this picture.", 14, hand=True)
    return svg(n, 1000, 372, b, "Illustrative shape: building by hand costs the same each time; a factory's cost falls with each platform. Not measured.")


# ---------------------------------------------------------------- 7. layers of the specs
def spec_stack(n=57):
    rows = [("Why", "ADRs", "36 decision records: why it is shaped this way", WASH["lilac"], "no products"),
            ("True", "DAC", "about 90 testable rules: what must always hold", WASH["peri"], "no products"),
            ("Exist", "DPC", "44 ports and about 100 capabilities: what must be there", WASH["peri"], "no products"),
            ("Faced", "DWD", "the world: sources and the incidents they throw", WASH["rose"], "this company"),
            ("Does", "DPM", "this company's datasets, gold tables, metrics, platform settings", WASH["rose"], "this company"),
            ("Which", "DBS", "which product fills each port: engine layer plus cloud layer", WASH["mint"], "names products")]
    b = ""
    for i, (q, nm, sub, fill, tag) in enumerate(rows):
        y = 10 + i * 66
        b += box(n, 20, y, 960, 56, fill)
        b += t(70, y + 36, q, 20, hand=True) + t(150, y + 36, nm, 20, bold=True, anchor="start") + t(250, y + 34, sub, 14.5, anchor="start") + t(960, y + 34, tag, 13, anchor="end", fill="#444")
    return svg(n, 1000, 410, b, "The specs: decision records say why, DAC says what must be true, DPC what must exist, DWD what must be faced, DPM what this company does, DBS which product")

# ---------------------------------------------------------------- 8. inputs, reusable libraries, outputs
def io(n=61):
    b = t(150, 30, "Inputs", 24, hand=True) + t(520, 30, "Reusable libraries and a thin generator", 24, hand=True) + t(860, 30, "Outputs", 24, hand=True)
    ins = [("Company description", "contracts, manifests,\nmetrics, the world", WASH["rose"], 52), ("Industry pack", "gold models and rules\nreused by every company\nin one industry", WASH["rose"], 168),
           ("Stack choice", "engine and cloud\n(the binding)", WASH["mint"], 306)]
    for nm, sub, fill, y in ins:
        h = 100 if nm != "Industry pack" else 118
        b += box(n, 24, y, 250, h, fill) + t(149, y + 32, nm, 20, hand=True)
        for k, ln in enumerate(sub.split("\n")):
            b += t(149, y + 56 + k * 18, ln, 12.5)
        b += arrow(n, f"M279,{y + h // 2} L338,{200}")
    b += box(n, 342, 44, 340, 330, WASH["lilac"])
    b += t(512, 74, "Written once, versioned, imported", 16, hand=True) + t(512, 92, "never regenerated per company", 13, fill="#444")
    libs = ["Stages: 13 standard silver stages", "Gold harness: dimensions and facts", "Adapters: 48 modules behind 44 ports", "Assurance tests: every rule", "Twin engine and release gate", "Run log, lineage, freshness"]
    for k, l in enumerate(libs):
        b += rect(362, 108 + k * 40, 300, 32, "#fff", r=9) + t(512, 129 + k * 40, l, 13)
    b += arrow(n, "M686,210 L748,210")
    b += box(n, 752, 44, 230, 330, WASH["butter"])
    outs = ["Deployable bundle", "Table definitions, metadata", "Metric views and dashboards", "Run evidence and proof report", "Generated documentation"]
    for k, l in enumerate(outs):
        b += rect(766, 62 + k * 52, 202, 42, "#fff", r=9) + t(867, 88 + k * 52, l, 12)
    b += t(867, 340, "Small, per company,", 13, hand=True) + t(867, 358, "safe to regenerate", 13, hand=True)
    return svg(n, 1000, 424, b, "Inputs: a company description, an industry pack and a stack choice. Reusable libraries are imported, not regenerated. Outputs: a bundle, table definitions, metric views, evidence and docs.")


# ---------------------------------------------------------------- 9. radar: our coverage at a glance
def radar(axes, series, n=62):
    """axes: list of labels; series: list of (name, values 1..5, stroke, fill, width)."""
    import math
    cx, cy, R = 500, 282, 205
    k = len(axes)
    pt = lambda i, v: (cx + R * v / 5 * math.sin(2 * math.pi * i / k), cy - R * v / 5 * math.cos(2 * math.pi * i / k))
    b = ""
    for ring in (1, 2, 3, 4, 5):
        b += '<polygon points="' + " ".join("%.1f,%.1f" % pt(i, ring) for i in range(k)) + f'" fill="none" stroke="#C9CCD8" stroke-width="{1.4 if ring == 5 else 1}"/>'
        b += t(cx + 6, cy - R * ring / 5 + 4, str(ring), 10.5, anchor="start", fill="#777")
    for i, a in enumerate(axes):
        x, y = pt(i, 5)
        b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#C9CCD8"/>'
        lx, ly = pt(i, 5.6)
        anc = "middle" if abs(lx - cx) < 20 else ("start" if lx > cx else "end")
        parts = a.split("|")
        for j, ptxt in enumerate(parts):
            b += t(lx, ly + 4 + j * 15, ptxt, 13, anchor=anc, bold=(j == 0))
    for name, vals, stroke, fill, w in series:
        pts = " ".join("%.1f,%.1f" % pt(i, v) for i, v in enumerate(vals))
        b += f'<polygon points="{pts}" fill="{fill}" fill-opacity="0.55" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'
    x0 = 30
    for name, vals, stroke, fill, w in series:
        b += f'<rect x="{x0}" y="548" width="18" height="12" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>' + t(x0 + 26, 559, name, 13, anchor="start")
        x0 += 26 + 8 * len(name) + 34
    b += t(970, 559, "5 = best on every axis (low cost, low risk, easy)", 12, anchor="end", fill="#555")
    return svg(n, 1000, 574, b, "Radar chart comparing the Data Platform Factory with a configured platform, in-house build and AI-built on eight axes, scored one to five by our judgment")


# ---------------------------------------------------------------- 10. the big picture: functional and non-functional concerns
def bigpicture(levels, n=63):
    lv = {c: (nm, l) for c, nm, l in levels}
    fill = lambda l: "#DDF0E4" if l == "DB" else ("#FFF0CC" if l != "None" else "#FFFFFF")
    word = lambda l: {"DB": "proven on Databricks", "Laptop": "built, tested locally", "Offline": "tested offline", "Partial": "partly built", "None": "not built"}[l]
    SHORT = {"X1": "Metadata", "X2": "Orchestration", "X3": "Contracts", "X4": "Data quality", "X5": "Profiling", "X6": "Reconciliation", "X13": "Governance", "X15": "Replay", "X7": "Lineage", "X14": "Audit",
             "X8": "Observability", "X9": "Freshness", "X18": "Resilience", "X19": "Performance", "X11": "Security", "X12": "Privacy", "X10": "Cost", "X16": "CI/CD", "X17": "Testing", "X22": "Simulation", "X20": "Self-healing", "X21": "Agents"}
    def chip(x, y, w, cid):
        nm, l = SHORT[cid], lv[cid][1]
        d = ' stroke-dasharray="5 4"' if l == "None" else ""
        return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="9" fill="{fill(l)}" stroke="{INK}" stroke-width="1.4"{d}/>'
                + t(x + 8, y + 15, f"{cid} {nm}", 12, anchor="start", bold=True) + t(x + 8, y + 28, word(l), 10.5, anchor="start", fill="#555"))
    b = ""
    # personas
    people = ["Executives", "Analysts", "Domain owners", "Engineers", "Operators", "Security", "Auditors"]
    b += t(14, 22, "WHO IT SERVES", 12, anchor="start", bold=True, fill="#555")
    x = 130
    for p in people:
        w = 20 + 7 * len(p)
        b += rect(x, 6, w, 26, "#F4F4F2", r=13) + t(x + w / 2, 24, p, 12.5)
        x += w + 8
    # functional spine
    b += t(14, 62, "FUNCTIONAL: what the platform does", 15, anchor="start", hand=True)
    stages = [("Sources", "databases, files,", "APIs, streams", "#F4F4F2"), ("Landing", "keep files as", "received", "#FFFFFF"), ("Bronze", "raw, append-only,", "replayable", "#F3E3D3"),
              ("Silver", "13 standard stages,", "history, quarantine", "#ECEDEF"), ("Gold", "facts, dimensions,", "data products", "#FFF4D9"), ("Semantic", "metrics defined", "once", "#F8EBF1"), ("Experiences", "dashboards, chat,", "APIs, ML", "#E9EDF8")]
    for i, (nm, a, c, col) in enumerate(stages):
        x = 14 + i * 140
        b += box(n, x, 72, 128, 84, col) + t(x + 64, 100, nm, 18, hand=True) + t(x + 64, 124, a, 12) + t(x + 64, 140, c, 12)
        if i < 6:
            b += arrow(n, f"M{x + 131},114 L{x + 139},114")
    b += t(14, 184, "FUNCTIONAL, ACROSS EVERY STAGE: what must be handled", 15, anchor="start", hand=True)
    fx = ["X1", "X2", "X3", "X4", "X5", "X6", "X13", "X15"]
    for i, c in enumerate(fx):
        b += chip(14 + i * 122, 194, 116, c)
    # non functional
    b += t(14, 262, "NON-FUNCTIONAL: how well it does it", 15, anchor="start", hand=True)
    bands = [("Trust and traceability", ["X7", "X14"], "a run id on every verdict; lineage of every table"), ("Visibility and timeliness", ["X8", "X9"], "one run followed end to end; freshness against promise"),
             ("Reliability and recovery", ["X18"], "retries, circuit breaker, void and rerun"), ("Performance and scale", ["X19"], "file layout, compaction, hop timing"),
             ("Security and privacy", ["X11", "X12"], "access as code, keys, masking at landing"), ("Cost", ["X10"], "tags per job; budgets in a separate product"),
             ("Change and maintainability", ["X16", "X17"], "dev and prod as code; a test or waiver per rule"), ("Proof by rehearsal", ["X22"], "a simulated company with an answer key"),
             ("Self-help", ["X20", "X21"], "propose fixes and drafts; the gate decides")]
    for i, (lab, ids, how) in enumerate(bands):
        y = 272 + i * 42
        b += rect(14, y, 960, 38, "#FCFCFD", r=10) + t(24, y + 24, lab, 14, anchor="start", hand=True)
        for k, c in enumerate(ids):
            b += chip(210 + k * 196, y + 2, 188, c)
        b += t(600 if len(ids) == 2 else 408, y + 24, how, 12, anchor="start", fill="#444")
    y = 272 + 9 * 42 + 4
    b += rect(14, y, 960, 38, "#FFFFFF", r=10, dash=True) + t(24, y + 24, "By design, not numbered", 14, anchor="start", hand=True)
    b += t(210, y + 24, "Portability: products named only in the binding · Understandability: a guided explainer ships with the code · Extensibility: industry packs", 12, anchor="start", fill="#444")
    y += 52
    for i, (lab, col, d) in enumerate([("Proven on Databricks", "#DDF0E4", ""), ("Built or partly built", "#FFF0CC", ""), ("Not built: designed only", "#FFFFFF", ' stroke-dasharray="5 4"')]):
        b += f'<rect x="{14 + i * 230}" y="{y}" width="22" height="14" rx="4" fill="{col}" stroke="{INK}" stroke-width="1.4"{d}/>' + t(42 + i * 230, y + 12, lab, 12.5, anchor="start")
    b += t(970, y + 12, "Levels from the 13 Nov 2026 engine check", 11.5, anchor="end", fill="#555")
    return svg(n, 1000, y + 28, b, "The big picture: the functional spine from sources to experiences, eight functional concerns across it, and fourteen non-functional concerns in nine bands, each coloured by how much is built")


# ---------------------------------------------------------------- 11. THE one big picture: inputs, spine, 68 concerns (X / Y1 / Y2 / Z), proof, outputs
def poster(concerns, levels, n=64):
    import re
    lv = {c: l for c, _, l in levels}
    rank = {"None": 0, "Partial": 1, "Offline": 1, "Laptop": 2, "DB": 3}
    SHORT = {"Configuration as code (YAML)": "Config as code (YAML)", "Pre-CI checks (pre-commit)": "Pre-commit checks", "Shift-left checks in CI/CD": "Shift-left checks (CI)",
             "Agent Harness Framework": "Agent harness framework", "Data Expectation Services": "Data expectations", "Cost and Performance Engineering": "Cost and performance",
             "Monitoring and Observability": "Monitoring and observability", "Metadata Store and Config": "Metadata store and config", "In Port: Ingestion": "In port: ingestion"}
    LEAD = {"X": "#DDF0E4", "Y": "#E6DDF5", "Z": "#F8E1EC"}
    proof = lambda c: min((lv[x] for x in c["concerns"]), key=lambda l: rank[l])
    groups = {}
    for c in concerns:
        groups.setdefault(c["group"], []).append(c)
    W = 1000
    b = ""
    # ---- title strip and legend
    b += t(500, 30, "The Data Platform Factory: the whole idea in one picture", 25, hand=True)
    b += t(500, 52, "Specs in. A generated, agentic data platform out. Every concern has an owner (X, Y or Z) and a proof.", 13.5, fill="#444")
    lg = [("#DDF0E4", "X  The platform provides it"), ("#E6DDF5", "Y1  We provide it: reusable, deterministic library"), ("#F8E1EC", "Z  Every platform still does it")]
    x = 14
    for col, lab in lg:
        b += rect(x, 66, 18, 14, col, r=4) + t(x + 24, 78, lab, 11.5, anchor="start")
        x += 24 + 6.1 * len(lab) + 14
    # second legend row
    b += '<polygon points="22,100 30,108 22,116 14,108" fill="#7E5BB5" stroke="#1F1F1F" stroke-width="1"/>' + t(38, 112, "Y2  an agent helps (designed; none built yet)", 11.5, anchor="start")
    b += '<circle cx="330" cy="108" r="6" fill="#2F7D4F" stroke="#1F1F1F"/>' + t(342, 112, "proven on Databricks", 11.5, anchor="start")
    b += '<circle cx="470" cy="108" r="6" fill="#E3A63A" stroke="#1F1F1F"/>' + t(482, 112, "partly proven", 11.5, anchor="start")
    b += '<circle cx="570" cy="108" r="6" fill="#fff" stroke="#1F1F1F"/>' + t(582, 112, "not yet proven", 11.5, anchor="start")
    b += t(986, 112, "proof level inherited from the cross-cutting concerns it serves", 10.5, anchor="end", fill="#666")
    # ---- row 1: specs in -> factory -> platform
    y = 130
    b += t(14, y + 14, "SPECS IN", 12, anchor="start", bold=True, fill="#555")
    ins = [("Common specs", "rules and ports", WASH["peri"]), ("Company", "contracts, manifests", WASH["rose"]), ("Industry pack", "gold, incidents", WASH["rose"]), ("Binding", "cloud and tools", WASH["mint"])]
    for i, (a, c, col) in enumerate(ins):
        xx = 14 + i * 110
        b += box(n, xx, y + 22, 102, 58, col, r=10) + t(xx + 51, y + 46, a, 12, bold=True) + t(xx + 51, y + 64, c, 10.5, fill="#444")
    b += arrow(n, f"M458,{y + 51} L496,{y + 51}")
    b += box(n, 500, y + 14, 330, 74, WASH["lilac"], r=12)
    b += t(665, y + 36, "THE FACTORY", 13, bold=True) + t(665, y + 54, "Y1 deterministic libraries: imported, not regenerated", 11.5)
    b += t(665, y + 70, "Y2 agents help · a release gate decides", 11.5)
    b += arrow(n, f"M834,{y + 51} L868,{y + 51}")
    b += box(n, 872, y + 22, 116, 58, WASH["butter"], r=10) + t(930, y + 46, "Generated", 12, bold=True) + t(930, y + 62, "agentic platform", 12, bold=True)
    # ---- row 2: the data spine
    y = 232
    b += t(14, y + 12, "THE DATA FLOWS LEFT TO RIGHT", 12, anchor="start", bold=True, fill="#555")
    sp = [("Sources", "databases, files, APIs", "#F4F4F2"), ("In port", "pull, push, event", "#F4F4F2"), ("Landing, bronze", "as received, raw", "#F3E3D3"),
          ("Silver", "13 stages; history", "#ECEDEF"), ("Gold", "facts, dimensions", "#FFF4D9"), ("Semantic", "metrics, once", "#F8EBF1"), ("Out ports", "BI, Q&A, APIs, events", "#E9EDF8")]
    for i, (a, c, col) in enumerate(sp):
        xx = 14 + i * 140
        b += box(n, xx, y + 20, 128, 54, col, r=10) + t(xx + 64, y + 42, a, 13, hand=True)
        c1 = c.split(", ")
        b += t(xx + 64, y + 58, c if len(c) < 28 else c[:27], 10.5, fill="#444")
        if i < 6:
            b += arrow(n, f"M{xx + 131},{y + 47} L{xx + 139},{y + 47}")
    b += ""
    # ---- chip groups
    CW, CH, GAP = 236, 25, 10
    def chip(xx, yy, c):
        col = LEAD[c["lead"]]
        nm = SHORT.get(c["name"], c["name"])
        s = rect(xx, yy, CW - 8, CH - 3, col, r=7)
        s += t(xx + 6, yy + 15, c["deck"], 10.5, anchor="start", fill="#555") + t(xx + 32, yy + 15, nm, 11, anchor="start", bold=(c["lead"] == "Y"))
        p = proof(c)
        pc = "#2F7D4F" if p == "DB" else ("#E3A63A" if p != "None" else "#FFFFFF")
        cxx = xx + CW - 22
        s += f'<circle cx="{cxx}" cy="{yy + 10}" r="5.5" fill="{pc}" stroke="#1F1F1F" stroke-width="1"/>'
        if c["lead"] == "Y":
            s += f'<polygon points="{cxx - 16},{yy + 4} {cxx - 10},{yy + 10} {cxx - 16},{yy + 16} {cxx - 22},{yy + 10}" fill="#7E5BB5" stroke="#1F1F1F" stroke-width="1"/>'
        return s
    def block(col, y0, names, title, tone):
        out = ""
        for i, g in enumerate(names):
            items = groups[g]
            xx = 14 + i * (CW + GAP - 2)
            h = 24 + len(items) * CH + 4
            out += rect(xx - 4, y0, CW - 2, h, tone, r=10)
            nx = sum(1 for c in items if c["lead"] == "X"); ny = sum(1 for c in items if c["lead"] == "Y"); nz = sum(1 for c in items if c["lead"] == "Z")
            out += t(xx + 2, y0 + 16, SHORT.get(g, g), 12, anchor="start", bold=True) + t(xx + CW - 12, y0 + 16, f"X{nx} Y{ny} Z{nz}", 10.5, anchor="end", fill="#555")
            for k, c in enumerate(items):
                out += chip(xx, y0 + 22 + k * CH, c)
        return out
    def rowh(names):
        return max(24 + len(groups[g]) * CH + 4 for g in names)
    fn1 = ["In Port: Ingestion", "Core Services", "Data Expectation Services", "Semantic layer"]
    fn2 = ["BI Engineering", "AI Engineering", "ML Engineering", "Out Port"]
    nf1 = ["Metadata Store and Config", "Monitoring and Observability", "Agentic Solutions", "Data Governance"]
    nf2 = ["Security and Privacy", "Testing", "DevOps and CI/CD", "Cost and Performance Engineering"]
    y = 322
    b += rect(0, y, W, 26, "#EEF3FA", r=0) + t(14, y + 18, "FUNCTIONAL CONCERNS: what the platform does to the data and how it serves it (29)", 13.5, anchor="start", hand=True)
    y += 32
    b += block(0, y, fn1, "", "#FCFDFF"); y += rowh(fn1) + 8
    b += block(0, y, fn2, "", "#FCFDFF"); y += rowh(fn2) + 14
    b += rect(0, y, W, 26, "#F3EEFA", r=0) + t(14, y + 18, "NON-FUNCTIONAL AND CROSS-CUTTING CONCERNS: how well it does it, and how it is run (39)", 13.5, anchor="start", hand=True)
    y += 32
    b += block(0, y, nf1, "", "#FDFCFF"); y += rowh(nf1) + 8
    b += block(0, y, nf2, "", "#FDFCFF"); y += rowh(nf2) + 8
    # foundation band
    fnd = groups["Platform foundation"]
    b += rect(10, y, W - 20, 54, "#F6FBF8", r=10) + t(18, y + 16, "Platform foundation", 12, anchor="start", bold=True) + t(990 - 12, y + 16, "X5 Y0 Z0", 10.5, anchor="end", fill="#555")
    for i, c in enumerate(fnd):
        xx = 18 + i * 193
        col = LEAD[c["lead"]]
        p = proof(c); pc = "#2F7D4F" if p == "DB" else ("#E3A63A" if p != "None" else "#FFFFFF")
        b += rect(xx, y + 24, 186, 24, col, r=7) + t(xx + 6, y + 40, c["deck"], 10.5, anchor="start", fill="#555") + t(xx + 32, y + 40, c["name"], 11, anchor="start")
        b += f'<circle cx="{xx + 174}" cy="{y + 36}" r="5.5" fill="{pc}" stroke="#1F1F1F" stroke-width="1"/>'
    y += 66
    # ---- proof and evidence band
    b += rect(0, y, W, 26, "#FFF6DD", r=0) + t(14, y + 18, "PROOF AND EVIDENCE: automated and deterministic wherever possible, all the way to the output ports", 13.5, anchor="start", hand=True)
    y += 32
    ev = [("Unit and contract tests", "1,269 pass; one case table per port", "#DDF0E4"), ("Engine conformance", "143 cases, Spark and DuckDB agree", "#DDF0E4"), ("The twin", "simulated company, answer key, 11 of 11 planted faults", "#DDF0E4"),
          ("Release gate", "clone, run, compare with answer key and prod", "#FFF0CC"), ("Benchmarks at scale", "designed: 14 BI worst cases, 105 maintenance runs; not run", "#FFFFFF"), ("Evidence per run", "a run id on every verdict; report per run", "#DDF0E4")]
    for i, (a, c, col) in enumerate(ev):
        xx = 14 + i * 163
        d = ' stroke-dasharray="5 4"' if col == "#FFFFFF" else ""
        b += f'<rect x="{xx}" y="{y}" width="156" height="78" rx="10" fill="{col}" stroke="#1F1F1F" stroke-width="1.4"{d}/>'
        b += t(xx + 78, y + 20, a, 12, bold=True)
        words = c.split(" "); line = ""; k = 0
        for wd in words:
            if len(line) + len(wd) + 1 > 24:
                b += t(xx + 78, y + 38 + k * 14, line, 10.5, fill="#333"); k += 1; line = wd
            else:
                line = (line + " " + wd).strip()
        b += t(xx + 78, y + 38 + k * 14, line, 10.5, fill="#333")
    y += 92
    # ---- outputs strip and counts
    b += rect(0, y, W, 34, "#E9EDF8", r=0) + t(14, y + 22, "OUTPUT PORTS (to benchmark end to end):", 12.5, anchor="start", bold=True) + t(420, y + 22, "dashboards (BI) · plain-word Q&A · APIs · events · feeds · sharing · ML serving · retrieval", 12, anchor="start")
    y += 46
    cnt = {k: sum(1 for c in concerns if c["lead"] == k) for k in "XYZ"}
    tot = sum(cnt.values())
    bx = 14
    for k, col, lab in [("X", "#DDF0E4", "X the platform provides"), ("Y", "#E6DDF5", "Y we provide: deterministic now, agents designed"), ("Z", "#F8E1EC", "Z still yours")]:
        w = (W - 28) * cnt[k] / tot
        b += rect(bx, y, w, 30, col, r=6) + t(bx + w / 2, y + 20, f"{cnt[k]} {lab}", 11.5 if k != "Z" else 10.5, bold=True)
        bx += w
    y += 40
    b += t(500, y + 8, "Counts are the client deck's 68 concerns, each tagged by who leads. They sit on 22 cross-cutting concerns, which set the proof levels.", 11, fill="#555")
    return svg(n, W, y + 20, b, "The whole idea in one picture: specs in, a generated agentic data platform out; 68 concerns grouped as functional and non-functional, each tagged as provided by the platform, by our reusable deterministic libraries with agent helpers, or left to every platform, with proof markers, an evidence layer and output ports")


FIGS = dict(poster=poster, bigpicture=bigpicture, radar=radar, factory=factory, spine=spine, line=line, gate=gate, swap=swap, cost=cost_curve, specs=spec_stack, io=io)
