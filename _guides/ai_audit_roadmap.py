"""The AI audit roadmap: one page at /learn/ai-audit-roadmap/.

    python3 _guides/ai_audit_roadmap.py      (then python3 _site/seo.py, run by the user with !)

How one person grows into an AI auditor. Three routes, one shared base:
  A  independent assurance and readiness reviews (no licence)
  B  bias and algorithm audits (no licence; the law asks for independence)
  C  auditor working for an accredited certification body (lead-auditor credential)
Running your own certification body is out of scope and said so on the page.
Every internal link is checked against the built site. Prices and times are rules of thumb, stated as such.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import components as C  # noqa: E402

wb = C.wb
SITE = wb.SITE
URL_PATH = "/learn/ai-audit-roadmap/"
DATE = "2026-12-24"
TITLE = "The AI audit roadmap: three routes to becoming an AI auditor"
DESC = ("How to become an AI auditor: three routes (independent assurance reviews, bias audits, and auditing for an accredited "
        "certification body), four phases, the credentials that matter, the independence rule, and what to leave for later.")

FILL = {"A": "#eaf6ef", "B": "#efeaf8", "C": "#fff4d6", "base": "#eef3fb"}


def L(path):
    if path.startswith("http"):
        return path
    base = path.split("#")[0]
    if base and base != "/":
        assert (ROOT / base.strip("/") / "index.html").exists() or (ROOT / base.strip("/")).is_file(), f"missing page: {path}"
    return path


def chips(links):
    return "".join(f'<a class="chip" href="{L(u)}">{E(n)}</a>' for n, u in links)


# ------------------------------------------------------------------ content
# route id, short, name, one-line, who pays, licence, [crawl, walk, run], links
ROUTES = [
    ("A", "Assurance reviews", "A. Independent assurance and readiness reviews",
     "You assess an organisation's AI systems against a named standard (ISO/IEC 42001, NIST AI RMF, the EU AI Act, or the organisation's own policy) and write a report. You issue no certificate.",
     "No licence. Credentials only build trust.",
     ["Read one standard end to end. Map a small AI system (data in, model, decisions out, people affected). Write ten audit questions for it.",
      "Run a readiness review on a real or reference system: scope, evidence requests, findings with severity, a report the owner can act on.",
      "Lead reviews across several systems, sample evidence, re-test fixes, and present to a board or risk committee."],
     [("AI governance: running AI you can trust", "/learn/ai-governance/"), ("AI governance frameworks, summarised", "/learn/ai-governance-frameworks/"),
      ("AI governance as code", "/learn/ai-governance-as-code/"), ("Responsible AI, explained", "/learn/responsible-ai/"),
      ("AI Assurance Catalog", "https://dataagentsai.github.io/ai-assurance-catalog/")]),
    ("B", "Bias and algorithm audits", "B. Bias and algorithm audits",
     "You test a decision system (hiring tools, credit, triage) for unfair outcomes, using the organisation's data and a stated method. Some laws require this audit and require the auditor to be independent; New York City's Local Law 144 on hiring tools is the best-known example.",
     "No formal licence. The law, not a regulator, sets the independence test.",
     ["Learn the common fairness measures (selection-rate ratios, error-rate gaps) and why they can disagree. Compute them on a toy dataset.",
      "Audit a model end to end: agree the groups and the metric, test on held-out data, write the method so another auditor can repeat it.",
      "Design audit methods for new kinds of system (language models, agents). Handle missing demographic data. Publish a method note."],
     [("Responsible AI, explained", "/learn/responsible-ai/"), ("Eval Harness", "/learn/eval-harness/"),
      ("Agent guardrails", "/learn/agent-guardrails/"), ("Choose an LLM", "/learn/choose-an-llm/")]),
    ("C", "Certification-body auditor", "C. Auditor for an accredited certification body",
     "You carry out ISO/IEC 42001 certification audits on behalf of a body that is itself accredited. The certificate is issued by that body, not by you.",
     "Yes, a lead-auditor credential plus approval by the body you work for.",
     ["Learn how a management-system audit works: scope, stage 1 and stage 2, nonconformities, corrective action. Sit in on one as an observer if you can.",
      "Take the ISO/IEC 42001 lead-auditor course. Complete audit days under a lead. Keep a log; bodies ask for it.",
      "Lead stage 2 audits. Mentor new auditors. Review technical files. Specialise in one sector."],
     [("AI governance frameworks, summarised", "/learn/ai-governance-frameworks/"), ("AI governance: running AI you can trust", "/learn/ai-governance/"),
      ("Certifications", "/certifications/")]),
]

VERDICT = {"A": ("Start here", "Fastest to begin. Needs no permission from anyone."),
           "B": ("Pursue if you like data work", "Needs real statistics. Demand follows law and procurement rules."),
           "C": ("Pursue as a side lane", "Needs audit days. Slow to start, steady once you are on a body's roster.")}

PHASES = [
    ("1. Foundation", "about months 0 to 3", "Know the standards and how AI systems fail.",
     "Read ISO/IEC 42001, the NIST AI RMF and the EU AI Act summaries. Learn how a model is built, tested and monitored, so you can ask sharp questions. Take the first credential.",
     ["You can explain, in plain words, what each framework asks of an organisation.", "You can draw an AI system and mark where it can go wrong.", "You hold one entry credential (see the table below)."],
     "A one-page map of one AI system and ten audit questions for it."),
    ("2. Practise", "about months 3 to 9", "Audit something real, even if small.",
     "Audit a reference agent or an open project against a standard. Learn to ask for evidence, sample it and write findings that the owner can act on.",
     ["You have written a full audit report, with scope, method, evidence, findings and severity.", "Someone other than you has read it and could repeat the method.", "You can tell a finding from an opinion."],
     "One published audit report on a reference system."),
    ("3. Specialise", "about months 9 to 18", "Pick a route and a sector.",
     "Route A: readiness reviews for one sector. Route B: a repeatable bias-audit method. Route C: the lead-auditor course and your first audit days under a lead.",
     ["You have done paid or formal work on your chosen route.", "You can name the sector rules that apply (health, finance, hiring).", "You have a log of audit days or a method note."],
     "A case study, a method note or an audit-days log."),
    ("4. Lead", "year 2 onward", "Be the one who signs the report.",
     "Lead audits, sample evidence across systems, re-test fixes and say no when evidence is thin. Mentor others and keep your independence clean.",
     ["Others rely on your reports.", "You can walk away from a client when independence is at risk.", "You re-test fixes, not only list problems."],
     "A lead role on an audit, and a template others reuse."),
]

CREDS = [
    ("ISO/IEC 42001 lead auditor (PECB, BSI, or an IRCA-registered course)", "Route C needs it; it also helps A", "about $1,000 to 2,500", "5-day course plus exam", "Pursue"),
    ("ISACA AAIA (advanced in AI audit)", "Audit credibility with large clients, for A", "about $600 to 1,000 plus preparation", "1 to 3 months", "Pursue"),
    ("IAPP AIGP (AI governance professional)", "Governance vocabulary for A and B", "about $600 to 800", "1 to 2 months", "Pursue"),
    ("ISO/IEC 27001 lead auditor", "Clients usually want security assurance alongside AI", "about $1,000 to 2,000", "5-day course plus exam", "Pursue second"),
    ("Professional indemnity insurance", "Clients and bodies will ask for it", "about $1,500 to 5,000 a year", "A few days", "Pursue before paid work"),
    ("Your own certification body", "Issuing ISO/IEC 42001 certificates yourself", "hundreds of thousands, over years", "2 to 4 years, accreditation under ISO/IEC 42006", "Drop for now"),
]

PRINCIPLES = [
    ("Audit is evidence, not opinion", "A finding says: this was required, this is what we saw, this is the gap. Without all three it is a view.", "Write every finding in those three parts."),
    ("Independence is the product", "A report is worth what the reader believes about your distance from the system. Building and certifying the same system ruins that.", "Decide early which side of the line each client is on. See the independence section."),
    ("Method before tool", "Tools change every year. A written method that someone else can repeat is what makes an audit an audit.", "Write the method first; tools are an appendix."),
    ("Know the system, not only the standard", "A checklist auditor misses what a person who has built and run models would see. Read the model card, the data and the monitoring.", "Spend time on the technical side: evaluation, drift, logging, human approval."),
    ("Small and real beats large and theoretical", "One honest audit of a small system teaches more than a course.", "Do an audit in phase 2, even of an open project."),
    ("Re-test, do not only list", "A finding that is never re-tested stays open for ever. Closing it with evidence is the work.", "Plan a follow-up date in every report."),
]

INDEP = [
    ("Advise on the design of a system, then audit it", "Not allowed for certification. For route A, only with the reader told and a different person doing the review.", "Different people, written disclosure."),
    ("Sell tooling to the client, then review the client", "A conflict. The reader will ask whether the finding was soft because of the sale.", "Disclose, or pick one side."),
    ("Audit your own published work", "Allowed if you say so. It is a self-review, not an independent one.", "Label it a self-assessment."),
    ("Certification audit of a client you consulted for", "Bodies set a cooling-off period. Check your body's rule before you accept the audit.", "Ask the body first."),
]

CAPSTONES = [
    ("AI Assurance Catalog", "https://dataagentsai.github.io/ai-assurance-catalog/", "A public list of what an AI system should be able to show. Use it as the question set for your first review."),
    ("Eval Harness framework", "/projects/eval-harness-framework/", "A reference for evidence: stores, metrics and runs. Good for learning what a test log should look like."),
    ("Claims first notice of loss on Azure", "/projects/claims-fnol-azure/", "A reference agent. Audit it against ISO/IEC 42001 and write the report."),
    ("Clinical data review agent", "/projects/clinical-data-review-agent/", "A reference agent in a sensitive field. Good for a route A review with sector rules."),
]

RHYTHM = [("About 30%", "Read a standard or a method", "One clause or one paper at a time, with a note in your own words."),
          ("About 30%", "Audit practice", "A reference system, a written question set, a report."),
          ("About 20%", "Technical depth", "Evaluation, drift, logging. Build a tiny model and break it."),
          ("About 10%", "Read other people's audit reports", "Public bias audits and certification summaries show the shape of a good report."),
          ("About 10%", "Write and teach", "One short note a week. It shows where you do not yet understand.")]

SKIP = [("Starting your own certification body", "Drop", "It needs accreditation, a team and years. Work for an accredited body first."),
        ("Collecting every credential before auditing", "Delay", "One or two entry credentials, then audit something. Experience is what bodies and clients check."),
        ("Selling certificates or 'badges' of your own", "Drop", "Without accreditation they carry no weight and can mislead."),
        ("Auditing against a standard you have not read", "Drop", "Read the clauses. Summaries are for orientation only."),
        ("Memorising fairness metrics without testing them", "Delay", "Compute them on a dataset first; the disagreements are the lesson."),
        ("Chasing every new AI law at once", "Delay", "Pick the sector and the country you will work in, and learn those rules deeply."),
        ("Tool-first audits", "Drop", "A scanner's output is not a finding until you have the requirement and the evidence.")]

WORK = [
    ("Subcontract to a consultancy or GRC firm", "Moderate", "Firms short of AI-literate reviewers hire by the day. They ask for a credential and a sample report.", "Pursue first"),
    ("Subcontract to an accredited certification body", "Moderate to hard", "Needs the lead-auditor credential and logged audit days. Slow to start, steady after.", "Pursue as a side lane"),
    ("Direct clients: companies preparing for ISO/IEC 42001 or the EU AI Act", "Hard at first", "Buyers want proof and a referral. Early clients usually come from your own network.", "Pursue after one case study"),
    ("Bias audits required by law or procurement", "Hard, narrow", "A small number of buyers, each wanting a defensible method and clear independence.", "Pursue only with statistics skill"),
    ("Training and writing on the subject", "Easier", "Builds your name while you wait for audit work. Be careful to keep audit and training clients apart.", "Pursue alongside"),
]

FAQ = [
    ("How easy is it to get freelance work with these credentials?", "Credentials alone rarely bring work. They get you through a filter. The first paid job is the hardest, and usually comes from a person who knows you or from a firm that subcontracts. Expect months, not weeks, and treat any timing as a guide only."),

    ("Can I call myself an AI auditor without a licence?", "Yes, in most places. There is no general licence. What matters is your credentials, your written method and your independence. Certification (route C) is different: the certificate is issued by an accredited body, and you work for it."),
    ("What is the difference between a review and a certification audit?", "A review (route A) is a report from you to the client. A certification audit (route C) is done for an accredited body against a standard such as ISO/IEC 42001, and ends with a certificate issued by that body."),
    ("Do I need to code?", "For route A, enough to read a notebook and a pipeline and ask good questions. For route B, you need to compute and explain statistics. For route C, mostly the audit method, plus enough technical knowledge to know what evidence to ask for."),
    ("How long until I earn from it?", "Rules of thumb: route A, a few months after your first credential if you have a network. Route C, usually after the course and audit days under a lead, often 6 to 12 months. These are guides, not promises."),
    ("Is this legal or professional advice?", "No. Prices, times and rules vary by country and change. Check the current rules of the bodies and laws that apply to you."),
    ("Is this the only valid roadmap?", "No. It is our opinion, shaped by the pages on this site. Use the routes as a menu."),
]


# ------------------------------------------------------------------ drawings
def _text(x, y, s, size=16, anchor="middle", fill="#333", bold=False):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"{w}>{E(s)}</text>'


def _rect(x, y, w, h, fill, rx=12, sw=1.6, dash=False):
    d = ' stroke-dasharray="6 5"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#1F1F1F" stroke-width="{sw}"{d}/>'


def _svg(w, h, body, label):
    defs = ('<defs><marker id="aa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#1F1F1F"/></marker></defs>')
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}">{defs}{body}</svg>'


def drawing_routes():
    b = _rect(10, 10, 920, 74, FILL["base"])
    b += _text(470, 40, "Shared base", 22, "middle", "#1F1F1F", True)
    b += _text(470, 66, "how AI systems fail  ·  a standard you have read  ·  evidence and a written method", 17, "middle", "#333")
    cols = [("A", "Assurance reviews", ["report to the client", "no licence", "start here"]),
            ("B", "Bias audits", ["tested outcomes", "law asks independence", "needs statistics"]),
            ("C", "Certification body", ["work for an accredited body", "lead-auditor credential", "audit days"])]
    for i, (k, name, lines) in enumerate(cols):
        x = 10 + i * 232
        b += f'<line x1="{x + 109}" y1="86" x2="{x + 109}" y2="118" stroke="#1F1F1F" stroke-width="1.6" marker-end="url(#aa)"/>'
        b += _rect(x, 120, 218, 150, FILL[k]) + _text(x + 109, 152, f"{k}  {name}", 20, "middle", "#1F1F1F", True)
        for j, ln in enumerate(lines):
            b += _text(x + 109, 188 + j * 26, ln, 16, "middle", "#333")
    b += _rect(706, 120, 224, 150, "#ffffff", dash=True)
    b += _text(818, 152, "D  Own certification body", 18, "middle", "#555", True)
    for j, ln in enumerate(["needs accreditation", "team and years", "not on this roadmap"]):
        b += _text(818, 188 + j * 26, ln, 16, "middle", "#777")
    return _svg(940, 284, b, "A shared base of knowledge leads to three routes: assurance reviews, bias audits, and auditing for a certification body. A fourth route, running your own certification body, needs accreditation and is not covered.")


# ------------------------------------------------------------------ page
CSS = """<style>
  .aa .chip { display:inline-block; border:1.5px solid #1F1F1F; border-radius:999px; padding:2px 12px; margin:3px 4px 3px 0; font-size:14px; text-decoration:none; color:#1F1F1F; background:#fff; }
  .aa .chip:hover { background:#fff4d6; }
  .aa .jump { position:sticky; top:0; z-index:5; background:#fff; padding:8px 0; border-bottom:1.5px dashed #CFCAC0; margin:14px 0 0; }
  .aa .fig { margin:12px 0 16px; } .aa .fig svg { width:100%; height:auto; background:#fff; border:var(--line); border-radius:var(--wob); font-family:var(--hand), sans-serif; }
  .aa .fig p { font-size:13.5px; color:#555; margin:4px 2px 0; }
  .aa .phases { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:14px; margin:14px 0; }
  .aa .ph { border:var(--line); border-radius:var(--wob); padding:14px 18px; background:#fff; } .aa .ph h3 { font-size:24px; margin:0 0 2px; } .aa .ph .when { color:#555; font-size:14px; margin:0 0 6px; }
  .aa .ph ul { margin:6px 0 8px; padding-left:18px; font-size:15px; } .aa .ph .art { font-size:14.5px; background:#f0f8f3; border-radius:8px; padding:6px 10px; }
  .aa .track { border:var(--line); border-radius:var(--wob); padding:14px 18px 10px; margin:16px 0; background:#fff; scroll-margin-top:60px; }
  .aa .track h3 { font-size:26px; margin:0 0 2px; } .aa .track .what { margin:0 0 6px; font-size:15.5px; }
  .aa .track .meta { font-size:14.5px; color:#444; margin:0 0 8px; }
  .aa .lv { display:grid; grid-template-columns:90px 1fr; gap:4px 12px; font-size:15px; margin:6px 0 10px; } .aa .lv b { font-family:var(--hand); font-weight:400; font-size:19px; }
  .aa .tag { display:inline-block; width:12px; height:12px; border:1.2px solid #1F1F1F; border-radius:3px; margin-right:8px; vertical-align:-1px; }
  .aa .note { border:var(--line); border-radius:var(--wob); padding:10px 16px; background:#fff4d6; margin:10px 0; font-size:15.5px; }
</style>"""


def page():
    url = f"{SITE}{URL_PATH}"
    jump = "".join(f'<a class="chip" href="#route-{r[0]}">Route {r[0]}: {E(r[1])}</a>' for r in ROUTES)
    jump += '<a class="chip" href="#creds">Credentials</a><a class="chip" href="#work">Getting work</a><a class="chip" href="#independence">Independence</a>'
    routes_tbl = C.table(["Route", "What you do", "Licence?", "Verdict"], [
        (r[2], r[3], r[4], f"{VERDICT[r[0]][0]}. {VERDICT[r[0]][1]}") for r in ROUTES])
    phases = "".join(
        f'<div class="ph"><h3>{E(n)}</h3><p class="when">{E(w)}</p><p><b>{E(goal)}</b> {E(focus)}</p><b>You are ready when</b><ul>{"".join(f"<li>{E(r)}</li>" for r in ready)}</ul><p class="art"><b>Leave behind:</b> {E(art)}</p></div>'
        for n, w, goal, focus, ready, art in PHASES)
    prin = C.table(["Principle", "Why", "What to do"], PRINCIPLES)
    tracks = ""
    for rid, short, name, what, lic, lv, links in ROUTES:
        tracks += (f'<div class="track" id="route-{rid}"><h3><span class="tag" style="background:{FILL[rid]}"></span>{E(name)}</h3><p class="what">{E(what)}</p>'
                   f'<p class="meta"><b>Licence:</b> {E(lic)} <b>Verdict:</b> {E(VERDICT[rid][0])}.</p>'
                   f'<div class="lv"><b>Crawl</b><span>{E(lv[0])}</span><b>Walk</b><span>{E(lv[1])}</span><b>Run</b><span>{E(lv[2])}</span></div>{chips(links)}</div>')
    work = C.table(["Channel", "How hard", "Why", "Verdict"], WORK)
    creds = C.table(["Credential", "Why it matters", "Approx. cost", "Time", "Verdict"], CREDS)
    indep = C.table(["Situation", "Rule of thumb", "What to do"], INDEP)
    caps = '<div class="tw"><table class="t"><tr><th>Practice target</th><th>What it teaches</th></tr>' + "".join(
        f'<tr><td><a href="{L(u)}"><b>{E(n)}</b></a></td><td>{E(d)}</td></tr>' for n, u, d in CAPSTONES) + "</table></div>"
    rhythm = C.table(["Share of your week", "What", "Why"], RHYTHM)
    skip = C.table(["Temptation", "Verdict", "Why"], SKIP)
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › AI audit roadmap</p>
<p class="eyebrow" style="margin-top:22px">AI trust and governance · start here · one page</p>
<h1>{E(TITLE)}</h1>
<p class="lede">An AI auditor checks, with evidence, whether an AI system does what its owner says and what the rules require. There is no single licence for it. There are three routes, each with different rules, and one shared base of knowledge. This page lays out the routes, four phases, the credentials that matter and the independence rule that decides whether anyone believes your report.</p>
<div class="aa">
<div class="jump"><b style="font-size:14px">Jump to:</b> {jump}</div>

<section id="picture"><p class="eyebrow">The routes on one picture</p><h2>One base, three routes</h2>
<div class="fig">{drawing_routes()}<p>Routes A to C are covered here. Route D needs accreditation and a team, so it is left out on purpose.</p></div>
{routes_tbl}</section>

<section id="advice"><p class="eyebrow">Our recommendation</p><h2>The roadmap we would follow, and why</h2>
<p>Start with route A, because it needs no permission and teaches the method. Add one credential early. Take route C as a side lane once you can show audit days. Choose route B only if you enjoy data work. Six principles sit behind that.</p>{prin}</section>

<section id="when"><p class="eyebrow">When to learn what</p><h2>Four phases</h2>
<div class="phases">{phases}</div>
<p style="font-size:14px;color:#555">Months are a guide for someone working on this steadily. If you already work in audit or risk, Foundation compresses a lot; if you come from data or AI, expect to spend more time on the audit method. The checkpoints matter more than the calendar.</p></section>

<section id="routes"><p class="eyebrow">The three routes</p><h2>What good looks like, and where to go next</h2>
<p>Each card says what you should be able to do at <b>crawl</b>, <b>walk</b> and <b>run</b> level, and links to the guides on this site.</p>{tracks}</section>

<section id="creds"><p class="eyebrow">Credentials</p><h2>What to take, in what order, with a verdict</h2>
<p>Costs and times are rough, from general knowledge and not quotes. Prices change and differ by country, so check the issuer before you pay.</p>{creds}
<p style="font-size:14.5px;margin-top:8px">The standard for bodies that certify AI management systems is ISO/IEC 42006, which sits on top of ISO/IEC 17021-1. Accreditation is given by a national accreditation body (for example NABCB in India, JAS-ANZ in Australia and New Zealand, UKAS in the United Kingdom, ANAB in the United States). This is why route D is a separate, much larger undertaking than A to C.</p></section>

<section id="work"><p class="eyebrow">Getting work</p><h2>How easy is it to find paid work?</h2>
<p>Honest summary: the demand is real but still young, driven by laws and by buyers asking suppliers for proof. Credentials get you past a filter; a sample report and a person who vouches for you get you the job. Freelancers who succeed usually start through a firm that subcontracts, then build direct clients from the case studies.</p>{work}</section>

<section id="independence"><p class="eyebrow">The independence rule</p><h2>The one thing that can ruin an audit</h2>
<div class="note"><b>If you built it, advised on it, or sold tools for it, you cannot be seen as independent when you audit it.</b> Decide early which side of the line each client is on.</div>
{indep}
<p style="font-size:14px;color:#555">These are rules of thumb. The body you work for, the law that applies, or your client's contract sets the actual rule.</p></section>

<section id="practice"><p class="eyebrow">Practise on something real</p><h2>Targets for your first audit</h2>
<p>Choose one, write your question set first, then ask for the evidence. Keep the report short and repeatable.</p>{caps}</section>

<section id="rhythm"><p class="eyebrow">Your week</p><h2>A weekly rhythm</h2>{rhythm}</section>

<section id="skip"><p class="eyebrow">What to leave for later</p><h2>Temptations, with a verdict</h2>{skip}</section>

<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(FAQ)}</section>

<section id="next"><p class="eyebrow">Related</p><h2>More to read</h2>
<p>{chips([("AI governance", "/learn/ai-governance/"), ("Governance frameworks", "/learn/ai-governance-frameworks/"), ("Governance as code", "/learn/ai-governance-as-code/"),
          ("Responsible AI", "/learn/responsible-ai/"), ("Eval Harness", "/learn/eval-harness/"), ("Agent guardrails", "/learn/agent-guardrails/"),
          ("Certifications", "/certifications/"), ("Projects to join", "/projects/")])}</p>
<p style="font-size:14px;color:#555">This roadmap is our opinion, not legal or professional advice. Costs, times and rules vary by country and change.</p></section>
</div>"""
    crumbs = [("Learn", f"{SITE}/learn/"), ("AI audit roadmap", url)]
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    head = CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(TITLE, DESC, url, body, head)


def main():
    out = ROOT / "learn" / "ai-audit-roadmap"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("ai audit roadmap ->", out / "index.html")


if __name__ == "__main__":
    main()
