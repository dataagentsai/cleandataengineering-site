"""AI governance as code: a hub and six pages. Writes /learn/ai-governance-as-code/.

    python3 _guides/ai_gov_as_code.py             # preview in _writing/preview/ (git-ignored)
    python3 _guides/ai_gov_as_code.py --publish   # writes learn/ai-governance-as-code/

The code samples are real files in _guides/code/ai_gov_as_code/ (system.json, policy.py, test_policy.py);
the pages embed them as they are. Run `python3 test_policy.py` in that folder to check them.
Builds on /learn/ai-governance/ (what to run), /learn/ai-governance-frameworks/ (the standards) and
/learn/checks-as-code/ (the gate idea). This section is the delta: how the rules become files, checks and evidence.
"""
import html
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_paths"))
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
from diagrams import box, svg, text, row, arrow  # noqa: E402

E = html.escape
BASE = "/learn/ai-governance-as-code/"
CODE = ROOT / "_guides" / "code" / "ai_gov_as_code"
DATE = "2026-12-21"

CSS = """<style>
  .crumbs { font-size:13.5px; color:var(--faint); margin:28px 0 0; } .crumbs a { color:var(--muted); }
  .lede { font-size:20px; color:var(--ink-soft); }
  .tw { overflow-x:auto; } table.g { border-collapse:collapse; width:100%; font-family:var(--sans); font-size:14.5px; }
  table.g th, table.g td { text-align:left; padding:8px 9px; border-bottom:1.5px dashed var(--rule-firm); vertical-align:top; }
  table.g th { font-size:11.5px; letter-spacing:.08em; text-transform:uppercase; color:var(--faint); }
  .diagram { margin:18px 0; border:var(--line); border-radius:var(--wob); padding:14px 16px; background:#fff; overflow-x:auto; }
  .diagram svg { width:100%; min-width:680px; height:auto; display:block; } .diagram text { font-family:var(--hand); }
  .box { border:var(--line); border-radius:var(--wob); padding:12px 18px; margin:14px 0; background:var(--butter-wash); }
  .box.mint { background:var(--mint-wash); } .box p { margin:6px 0; }
  pre.code { border:var(--line); border-radius:var(--wob); background:#fff; padding:12px 16px; overflow-x:auto; font-size:13.5px; line-height:1.5; }
  .cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:12px; margin:16px 0; }
  .cards a { border:var(--line); border-radius:var(--wob); padding:12px 16px; text-decoration:none; color:var(--ink); background:var(--peri-wash); }
  .cards a b { display:block; font-family:var(--hand); font-weight:400; font-size:22px; } .cards a span { font-size:14.5px; color:var(--ink-soft); }
  .nextprev { display:flex; justify-content:space-between; gap:12px; margin:36px 0 8px; font-family:var(--sans); font-size:15px; }
</style>"""

PAGES = [
    ("what", "What it means", "Rules written as files, tests and evidence, instead of documents people must remember to follow."),
    ("register", "The register as code", "One small file per AI system: owner, purpose, risk tier, model, data, oversight."),
    ("policy", "Policy as code", "The rules as functions that read the register and say pass or fail. Tested code you can run."),
    ("gates", "Gates in the pipeline", "Where the checks run: pull request, deploy, and live traffic. Evals as a release gate."),
    ("evidence", "Evidence and audit", "Signed results, a control map to NIST, ISO 42001 and the EU AI Act, and the audit query."),
    ("limits", "What stays human, and the build order", "What code cannot decide, how these programs fail, and what to build first."),
]
TITLE = {s: t for s, t, _ in PAGES}


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="g"><tr>{th}</tr>{tr}</table></div>'


def code(name):
    return f'<pre class="code"><code>{E((CODE / name).read_text().rstrip())}</code></pre>'


def pipeline():
    b = row(20, [("Rule", "NIST, ISO 42001,\nEU AI Act, own", "butter"), ("Control", "one plain\nsentence", "peri"),
                 ("Check", "a function\nin git", "mint"), ("Gate", "blocks the\nrelease", "rose"),
                 ("Evidence", "signed result,\nkept", "sky")], w=165, gap=40)
    return svg(1070, 120, b, "Rule becomes a control, a check, a gate and then evidence.")


def loop():
    b = box(20, 30, 200, 80, "Register", "one file per AI system", "butter") + box(280, 30, 200, 80, "Policy", "tested functions", "peri")
    b += box(540, 30, 200, 80, "Gates", "PR, deploy, live", "mint") + box(800, 30, 200, 80, "Evidence", "append-only store", "sky")
    b += arrow(222, 70, 278, 70) + arrow(482, 70, 538, 70) + arrow(742, 70, 798, 70)
    b += arrow(900, 112, 900, 150) + arrow(900, 150, 120, 150) + arrow(120, 150, 120, 114)
    b += text(510, 144, "findings and incidents change the register and the rules", 14)
    return svg(1020, 170, b, "The loop: register, policy, gates, evidence, and back to the register.")


def shell(slug, title, desc, inner, jsonld_extra=None):
    url = f"{wb.SITE}{BASE}" + (f"{slug}/" if slug else "")
    crumbs = f'<a href="/">Home</a> › <a href="/learn/">Learn</a> › ' + (
        f'<a href="{BASE}">AI governance as code</a> › {E(title)}' if slug else "AI governance as code")
    nav = ""
    if slug:
        keys = [p[0] for p in PAGES]
        i = keys.index(slug)
        prev = f'<a href="{BASE}{keys[i-1]}/">← {E(TITLE[keys[i-1]])}</a>' if i else f'<a href="{BASE}">← Hub</a>'
        nxt = f'<a href="{BASE}{keys[i+1]}/">{E(TITLE[keys[i+1]])} →</a>' if i < len(keys) - 1 else f'<a href="{BASE}">Back to the hub →</a>'
        nav = f'<div class="nextprev">{prev}{nxt}</div>'
    body = f'<p class="crumbs">{crumbs}</p>{inner}{nav}'
    ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": url,
          "inLanguage": "en", "isAccessibleForFree": True, "dateModified": DATE,
          "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{wb.SITE}/#about"},
          "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": wb.SITE}}
    head = CSS + wb.kit_css() + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return wb.page(title, desc, url, body, head)


# ---------------------------------------------------------------- pages
def hub():
    cards = "".join(f'<a href="{BASE}{s}/"><b>{i+1}. {E(t)}</b><span>{E(d)}</span></a>' for i, (s, t, d) in enumerate(PAGES))
    inner = f"""<p class="eyebrow" style="margin-top:22px">AI governance · policy as code · six pages · runnable samples</p>
<h1>AI governance as code</h1>
<p class="lede">Most AI governance lives in documents: a policy PDF, a risk spreadsheet, a committee. It is correct on the day it is written and out of date a month later. Governance as code keeps the same rules, but writes them as files, tests and gates that run every time something changes, and keeps the results as evidence.</p>
<figure class="diagram">{pipeline()}<figcaption>One rule, followed all the way down. A rule from a standard becomes a plain-language control, then a check in git, then a gate that blocks a release, then a stored result an auditor can read.</figcaption></figure>
<div class="box"><p><b>Who this is for.</b> Engineers and technical leads who have been handed "make our AI compliant" and need to turn it into something that runs. You do not need to know the standards first; page 1 shows the translation.</p>
<p><b>How it fits the rest of the site.</b> <a href="/learn/ai-governance/">Running AI you can trust</a> lists what an organization needs. <a href="/learn/ai-governance-frameworks/">The frameworks page</a> summarises the standards. <a href="/learn/checks-as-code/">Checks as code</a> explains the gate idea for data. This section is the missing step: how the rules become code.</p></div>
<h2>The six pages</h2>
<div class="cards">{cards}</div>
<h2>The idea in one minute</h2>
<figure class="diagram">{loop()}<figcaption>The loop. Each AI system has a register file. Policy functions read it. Gates run the policy at three moments. Every result is kept. What goes wrong later changes the register and the rules.</figcaption></figure>
<ul><li><b>Write down the facts</b> about each AI system in a small file beside its code.</li>
<li><b>Write the rules as functions</b> that read those facts and return the violations.</li>
<li><b>Run them where work already happens</b>: the pull request, the deploy, and live traffic.</li>
<li><b>Keep the results</b>, signed and append-only, mapped to the clauses of the standards you answer to.</li></ul>
<h2>Check before you rely on this</h2>
<p>The code on these pages is a teaching sample, tested but small. The thresholds (180 days, 0.05, 0.90) are invented for the example; your risk team sets the real ones. Standards and laws change, and the EU AI Act applies in phases, so confirm the clauses and dates that apply to you. Tool names are examples, not endorsements. If you find something wrong, tell us and we will correct it.</p>"""
    return shell("", "AI governance as code", "How to turn AI governance rules into a register file, tested policy functions, pipeline gates and signed evidence, with runnable code.", inner)


def p_what():
    rows = [
        ("A person must review a high-risk AI system before launch", "High-risk systems have a named human oversight step.", "Fail if risk_tier is high and human_oversight is empty.", "Result of the check at each deploy."),
        ("Know what AI you run", "Every AI system has a register entry and an owner.", "Fail the build if a deployed model has no register file.", "The register itself, in git history."),
        ("Keep testing it", "Quality and bias are measured before release.", "Fail if pass rate or bias gap crosses the threshold.", "Eval report attached to the release."),
        ("Keep data where it should be", "Personal data stays in the approved region.", "Fail if data region and model host region differ.", "Check result plus the deploy log."),
        ("Keep reviewing risk", "Every high-risk system is re-reviewed at least twice a year.", "Fail if last_risk_review is older than 180 days.", "Dated review field, and a scheduled report."),
    ]
    inner = f"""<h1>1. What it means</h1>
<p class="lede">A standard gives you a sentence such as "the organization shall ensure human oversight of high-risk AI". Governance as code is the habit of turning that sentence into something that runs.</p>
<h2>Four steps from rule to proof</h2>
<ol><li><b>Rule.</b> The sentence in the standard or your own policy.</li><li><b>Control.</b> One plain statement you can test, with an owner.</li><li><b>Check.</b> A function that returns pass, or a list of what is wrong.</li><li><b>Evidence.</b> The stored result, with time, version and who or what ran it.</li></ol>
<h2>Five rules, translated</h2>
{table(["The rule, in words", "The control", "The check", "The evidence"], [tuple(E(c) for c in r) for r in rows])}
<h2>Why bother</h2>
<div class="tw">{table(["Governance in documents", "Governance as code"], [("Checked when someone remembers, or at audit time", "Checked on every change"), ("A review finds problems after launch", "The release is blocked before launch"), ("Evidence is rebuilt by hand before an audit", "Evidence is already stored; the audit pack is a query"), ("The policy and the system drift apart", "Both live in git; changing a rule is a reviewed change"), ("One person knows what is deployed", "The register is the answer")])}</div>
<div class="box"><p><b>What this is not.</b> It is not an automatic judge of whether your AI is ethical. Code can check that a human step exists, that a review is recent and that a number is under a limit. It cannot decide whether the limit is right. Page 6 covers that line.</p></div>"""
    return shell("what", "1. What AI governance as code means", PAGES[0][2], inner)


def p_register():
    inner = f"""<h1>2. The register as code</h1>
<p class="lede">You cannot govern what you cannot list. The register is one small file for each AI system, kept in git next to the code, so it is reviewed like code and its history shows who changed what.</p>
<h2>A real entry</h2>
{code("system.json")}
<p>Production teams often write this as YAML. JSON is used here so the sample runs with no extra packages. The shape is the same.</p>
<h2>Fields that earn their place</h2>
{table(["Field", "Why it is there", "Rule it supports"], [
    ("id, owner", "Someone is accountable, by name or team.", "No orphan systems"),
    ("purpose", "The use decides the risk. The same model can be minimal in one product and high risk in another.", "Risk classification"),
    ("risk_tier", "Sets which checks apply. Your tiers can follow the EU AI Act: minimal, limited, high, prohibited.", "Proportionate control"),
    ("model, data", "Which model, where it runs, whether personal data is involved, and where it lives.", "Data residency, supplier review"),
    ("human_oversight", "The step where a person can stop or correct the system.", "Oversight for high risk"),
    ("evals", "The latest measured quality and fairness numbers, written by the eval job, not by hand.", "Release thresholds"),
    ("last_risk_review", "Date of the last human risk review.", "Review freshness"),
])}
<h2>Keep it honest</h2>
<ul><li><b>Check the file against a schema.</b> A JSON Schema stops typos and missing fields before any policy runs.</li>
<li><b>Fill what you can by machine.</b> The eval job writes <code>evals</code>; the deploy job writes the model host. Fields people type drift; fields machines write do not.</li>
<li><b>Find the AI nobody registered.</b> Scan cloud accounts, gateways and code for model calls, and compare with the register. The gap is your shadow AI list.</li>
<li><b>Link, do not copy.</b> Point to the model card, the data sheet and the risk assessment rather than pasting them in.</li></ul>"""
    return shell("register", "2. The AI register as code", PAGES[1][2], inner)


def p_policy():
    inner = f"""<h1>3. Policy as code</h1>
<p class="lede">The policy is a function. It takes one register entry and the date, and returns a list of violations. An empty list means pass. That is all the machinery you need to start.</p>
<h2>The policy</h2>
{code("policy.py")}
<h2>Test the rules, not just the system</h2>
<p>A rule that nobody tests is a rule that quietly stops working. Each rule has a row in a table of cases: a name, a register entry changed in one way, and the violations expected. Add a row for every new rule and every rule you change.</p>
{code("test_policy.py")}
<p>Run it with <code>python3 test_policy.py</code> from the sample folder. All eight cases pass as published here.</p>
<h2>Which language for the rules?</h2>
{table(["Option", "Good for", "Watch out for"], [
    ("Plain code (above)", "Starting out. Anyone can read and test it.", "Rules scattered across repos if you do not share a library."),
    ("Open Policy Agent with Rego", "One rule engine for CI, Kubernetes admission, API gateways and more.", "Another language to learn; test with <code>opa test</code>."),
    ("Cedar", "Who may do what to which resource, with provable analysis.", "Built for authorization, not for threshold checks."),
    ("Cloud-native policy (for example Azure Policy, AWS Config rules, Databricks governance tags)", "Enforcing on resources inside one cloud.", "Does not see your eval numbers or your register."),
    ("Guardrail libraries at runtime", "Filtering what the model sees and says.", "Runtime only; says nothing about release."),
])}
<p>Start with plain code. Move to a rule engine when the same rule must run in more than one place. See also the <a href="/learn/agent-guardrails/">guardrail catalog</a>.</p>"""
    return shell("policy", "3. Policy as code for AI", PAGES[2][2], inner)


def p_gates():
    rows = [
        ("Pull request", "A register file or model setting changes.", "Schema check, policy check, tests of the rules themselves.", "The author, before merge."),
        ("Deploy", "A release goes to staging or production.", "Policy check on the register, eval thresholds, signed artefact, region and hosting check.", "The pipeline blocks the release."),
        ("Live traffic", "Every request, every day.", "Input and output guardrails, rate and cost limits, drift and incident alerts, sampled human review.", "The system blocks or alerts; the owner is paged."),
        ("Schedule", "Nightly or weekly.", "Find unregistered AI, expired reviews, stale evals; build the status report.", "The owner gets a ticket."),
    ]
    inner = f"""<h1>4. Gates in the pipeline</h1>
<p class="lede">A check that runs only when someone asks is a report. A check that runs at a fixed moment and can say no is a gate. Put checks at four moments.</p>
{table(["Gate", "When", "What runs", "Who is stopped"], [tuple(E(c) for c in r) for r in rows])}
<h2>Evals are the release gate for AI</h2>
<p>For ordinary software the gate is the test suite. For AI the equivalent is an evaluation set: fixed cases with known good answers, run against the new version. The register's <code>evals</code> fields come from this job. A release is blocked when the pass rate falls under the limit or when the gap in outcomes between groups is above the limit. Keep the eval set in git, grow it from real incidents, and never let the team tune on the cases that gate the release. The <a href="/learn/eval-harness/">Eval Harness</a> page shows one way to build this.</p>
<h2>What a failing gate looks like</h2>
<pre class="code"><code>cv-ranker  build 412  BLOCKED
  - risk review older than 180 days
  - bias gap above 0.05
fix: book the risk review, rerun the fairness eval, push again</code></pre>
<p>Say what failed and what to do next. A gate that only says "no" gets bypassed.</p>
<h2>Plan for the bypass</h2>
<ul><li><b>Allow a waiver, in code.</b> A dated, named exception in git with an expiry. No waiver, no deploy; an expired waiver fails again.</li>
<li><b>Fail closed for high risk, warn for low risk.</b> Blocking everything teaches people to route around you.</li>
<li><b>Count the waivers.</b> A rising count means a rule is wrong or a team is struggling.</li></ul>
<p>The <a href="/learn/checks-as-code/">Checks as code</a> page covers the same gate pattern for data releases.</p>"""
    return shell("gates", "4. Governance gates in the pipeline", PAGES[3][2], inner)


def p_evidence():
    rows = [
        ("Human oversight for high-risk systems", "Article 14 (human oversight)", "Clause 8, AI system operation (controls)", "MANAGE, GOVERN", "human_oversight present on every high-risk entry"),
        ("Know and classify your AI", "Article 6 and Annex III (high-risk use cases)", "Clause 4 context, 6.1 risk assessment", "MAP", "register complete, risk_tier set, shadow AI scan clean"),
        ("Keep testing", "Article 15 (accuracy, robustness)", "Clause 9 performance evaluation", "MEASURE", "eval pass rate and bias gap under limits"),
        ("Keep records", "Article 12 (record-keeping)", "Clause 7.5 documented information", "GOVERN", "results stored append-only with time and version"),
    ]
    inner = f"""<h1>5. Evidence and audit</h1>
<p class="lede">The reward for all this is that "are we compliant?" stops being a project and becomes a query. That works only if every check leaves a result you can trust.</p>
<h2>What a result must carry</h2>
<pre class="code"><code>{{"control": "HO-01 human oversight on high-risk systems",
 "system": "cv-ranker", "version": "build-412",
 "result": "fail", "violations": ["bias gap above 0.05"],
 "ran_at": "2026-12-21T09:14:03Z", "ran_by": "ci:governance-gate",
 "register_sha": "9f2c1ab"}}</code></pre>
<p>Control, system, version, result, time, who ran it, and the exact register version it read. Write results somewhere that cannot be edited afterwards: object storage with retention locks, or a signed log.</p>
<h2>One control, many clauses</h2>
<p>Map each control to every standard it helps satisfy, once. A control map is a plain table in git. The clause references below are a starting point from the official texts as we read them; confirm each against the source before you put it in an audit document. See the <a href="/learn/ai-governance-frameworks/">frameworks page</a> for the sources.</p>
{table(["Control", "EU AI Act", "ISO/IEC 42001", "NIST AI RMF function", "Check"], [tuple(E(c) for c in r) for r in rows])}
<h2>Machine-readable formats</h2>
<ul><li><b>OSCAL</b> (from NIST) holds control catalogs, assessment plans and results as data, and is the nearest thing to a standard for this.</li>
<li><b>OpenTelemetry</b> carries runtime traces and logs that become evidence of live behaviour.</li>
<li><b>SLSA and signed attestations</b> prove which build and model went to production.</li>
<li>The <a href="https://github.com/dataagentsai/ai-assurance-catalog">AI Assurance Catalog</a> lists which tests are owed for which kind of system.</li></ul>
<h2>The audit queries</h2>
<ul><li>Which high-risk systems failed a control this quarter, and how long until they passed?</li>
<li>Show every release of <code>cv-ranker</code> and the checks it passed.</li>
<li>Which clauses of ISO/IEC 42001 have no passing control today?</li></ul>
<p>If you can answer these in minutes, the audit is a report. If you cannot, the gap is in the evidence, not in the people.</p>"""
    return shell("evidence", "5. Evidence and audit for AI governance", PAGES[4][2], inner)


def p_limits():
    order = [
        ("1", "Make the register", "A file for each AI system and a scan for ones you missed. Nothing else works without it."),
        ("2", "Write five rules and test them", "Owner, risk tier, oversight, review age, one threshold. Run them by hand."),
        ("3", "Put them in the pull request", "Cheap and visible. Teams learn the rules by seeing them fail."),
        ("4", "Add the deploy gate and evals", "Now a release can be blocked. Add waivers at the same time."),
        ("5", "Store the results", "Append-only, with the register version. Build the first status page."),
        ("6", "Map to the standards", "Once the checks exist, the control map is a table, not a project."),
        ("7", "Add live checks", "Guardrails, drift and incident hooks, sampled human review."),
    ]
    inner = f"""<h1>6. What stays human, and the build order</h1>
<h2>What code cannot do</h2>
{table(["Still a person's job", "Why"], [
    ("Deciding the risk tier", "It depends on the use and who is affected, which no field captures fully."),
    ("Setting the thresholds", "0.05 and 0.90 are choices about harm and cost. Someone accountable must own them."),
    ("Judging fairness and harm", "A number can show a gap. People decide whether it is acceptable and what to do."),
    ("Accepting a residual risk", "A named leader signs it, with a reason and an expiry."),
    ("Talking to the people affected", "Consultation, complaints and appeals are not pipelines."),
])}
<h2>How these programs fail</h2>
<ul><li><b>Green dashboard, empty meaning.</b> The checks pass because they test things that are easy, not things that matter. Review the rules, not just the results.</li>
<li><b>The register rots.</b> Fields typed by hand go stale. Have machines write what they can.</li>
<li><b>Gates people route around.</b> Too strict with no waiver path. Add the waiver path.</li>
<li><b>Policy owned by nobody.</b> Give the rules an owner and a review date, like any other code.</li>
<li><b>Compliance theatre.</b> Passing the checks is evidence of process, not proof the AI is safe. Pair it with real testing and incident review.</li></ul>
<h2>The order to build in</h2>
{table(["Step", "Build", "Why this order"], [tuple(E(c) for c in r) for r in order])}
<div class="box mint"><p><b>A good first week.</b> Register three real systems, write the five rules, run the sample tests against your own entries, and show the result at your next team meeting. A small, honest version beats a polished design.</p></div>
<p>Related: <a href="/learn/ai-governance/">Running AI you can trust</a> · <a href="/learn/ai-governance-frameworks/">Frameworks, summarised</a> · <a href="/learn/checks-as-code/">Checks as code</a> · <a href="/learn/agent-guardrails/">Agent guardrails</a> · <a href="/learn/eval-harness/">Eval Harness</a>.</p>"""
    return shell("limits", "6. What stays human, and the build order", PAGES[5][2], inner)


def main():
    pub = "--publish" in sys.argv
    out = ROOT / ("learn" if pub else "_writing/preview") / "ai-governance-as-code"
    pages = {"": hub(), "what": p_what(), "register": p_register(), "policy": p_policy(),
             "gates": p_gates(), "evidence": p_evidence(), "limits": p_limits()}
    for slug, h in pages.items():
        d = out / slug if slug else out
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(h)
    print("ai governance as code ->", out, len(pages), "pages")


if __name__ == "__main__":
    main()
