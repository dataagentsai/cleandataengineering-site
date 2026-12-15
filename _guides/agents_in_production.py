"""Agents in production: what the long-running ones teach us. One page at /learn/agents-in-production/.

    python3 _guides/agents_in_production.py      (then python3 _site/nav.py and python3 _site/seo.py)

All content is data at the top of this file (CASES, STACK, PATTERNS, CHALLENGES, FAILURES, CHECKS, DOS); the page and the
table-driven tests (_guides/test_agents_in_production.py) both read it.
Source: two rounds of desk research on agents that ran in production (company accounts, regulators, courts, trials, press).
Evidence tags: IND independent, CR company-reported, VC vendor claim, 3P third-party estimate. Most pages were read as search
summaries, not in full; "not found" means the research did not find it.
"""
import json
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "_paths"))
import bi_choice as B  # noqa: E402  (drawing kit + CSS)
import components as C  # noqa: E402

wb = C.wb
SITE = wb.SITE
SLUG = "agents-in-production"
BASE = f"/learn/{SLUG}/"
DATE = "2026-12-15"
bx, ar, svg, fig, t = B.bx, B.ar, B.svg, B.fig, B.t

TITLE = "Agents in production: what the long-running ones teach us"
DESC = ("What we can learn from AI agents that have run in production for a year or more: who built them, what stack they used, "
        "the patterns the survivors share, the challenges and failures, and a checklist to run before you ship one. "
        "With an honest note on how weak most of the evidence is.")

# ---- evidence tags -------------------------------------------------------------------------------------------------
TAGS = [
    ("IND", "Independent", "A regulator, court, trial or survey that the vendor did not run.", "Air Canada tribunal, Robodebt royal commission, METR developer trial, DORA survey"),
    ("CR", "Company-reported", "The operator describing its own result.", "Klarna, Uber, Stripe, Google migrations"),
    ("VC", "Vendor claim", "The seller describing a customer or its own product.", "Intercom Fin, Ada, AWS case studies"),
    ("3P", "Third-party estimate", "An aggregator or tracker, not confirmed by the company.", "Sacra revenue pages, pull-request trackers"),
]

# ---- who ran agents -------------------------------------------------------------------------------------------------
# (agent, job, since, what was reported, tag, why it lasted or failed)
CASES = [
    ("ATO Alex", "Tax questions on the tax office site", "2016", "3M+ conversations; first-contact resolution quoted as 80%, 88%, 93.4% (definitions differ)", "VC", "Narrow, high volume, one channel, human handoff; upgraded in place"),
    ("Commonwealth Bank Ceba", "200+ banking tasks in app and NetBank", "2018", "Peak 606,000 conversations in August 2021", "VC", "Narrow tasks, human handoff for fraud; still in use"),
    ("Telstra Codi", "Live-chat assistant", "2017", "About 300,000 inquiries by February 2018", "CR", "Early customer anger, but kept and moved to asynchronous messaging; personal data masked before transcripts were shared"),
    ("Woolworths Olive", "Chat and voice contact-centre bot", "2019", "Over 70% of contact-centre interactions; about 500,000 conversations a month", "CR", "Rebuilt from a Dialogflow script onto Gemini; a 2026 incident where it claimed to be human"),
    ("healthdirect Symptom Checker", "Symptom triage", "2014", "About 2M uses a year", "CR", "Narrow clinical triage with a published quality and safety statement; AI added in place in December 2023"),
    ("Intercom Fin", "Answers support, then acts for the customer", "2023", "81% resolution on Intercom's own volume; product average 67% to 76% depending on the page", "VC", "Started with high-volume informational questions, added actions later; people own the knowledge base"),
    ("Salesforce help agent", "Answers help-site questions", "2024", "83% resolved in January 2025; later figures differ by page", "CR", "Knowledge content unified first; an early rule added after it recommended a competitor; rolled out 1% to 100% over weeks"),
    ("Lyft support assistant", "Rider and driver support", "2025", "Resolution time down 87%+ where \"resolved\" means the customer said yes", "CR", "Complex cases go to human specialists; self-reported definition of resolved"),
    ("Google code migrations", "Migrations such as JUnit3 to JUnit4", "2024", "5,359 files and 149,000 lines in about three months; 80% of landed changes AI-written", "CR", "Only changes that pass unit tests are kept; humans review"),
    ("Amazon Java upgrade agent", "Upgrades Java 8/11 to 17", "2024", "4,500 developer-years saved (claim); 79% of reviews used unchanged", "CR", "A narrow job a build can check"),
    ("Ramp Policy Agent", "Expense approvals", "2025", "Over 65% of approvals fully handled; 10% to 15% escalated", "CR", "Starts in review-only mode; human override"),
    ("BNY digital employees", "Payment validation, code repair and more", "2024", "100+ to about 140 agents, depending on date and source", "CR", "Each agent has its own identity, credentials and a human supervisor"),
    ("Morgan Stanley assistant", "Advisor Q&A over research", "2023", "98%+ of advisor teams \"active\" (definition not given)", "VC", "An evaluation was run per use case before launch; advisors review; zero data retention"),
    ("Ambient clinical scribes", "Draft clinical notes for sign-off", "2023+", "Independent studies: about 16 minutes less documentation per 8 hours; one trial 41 seconds saved per note vs 18 for control", "IND", "Clinician reviews and signs every note; gains are real but modest"),
    ("Kaiser early-warning programme", "Flags deteriorating hospital patients", "2016", "30-day mortality adjusted relative risk 0.84 across 19 hospitals (observational)", "IND", "A workflow with nurses, time limits and governance, not a model on its own"),
    ("Dial Bridge", "Phone receptionist for service businesses", "2025", "US$260 monthly recurring revenue, 2 subscriptions (verified through a Stripe key)", "IND", "Alive but tiny; the only verified small-agent revenue found"),
]

# ---- the stack, as reported ---------------------------------------------------------------------------------------------
# (layer, what the survivors do, examples, how firm)
STACK = [
    ("Channel and handoff", "One channel per agent. The handoff to a person carries the conversation with it.",
     "Intercom designs the handoff into the conversation; Vodafone's bot summarises the chat for the agent; DoorDash voice runs on Amazon Connect and Lex.", "Described by operators and vendors"),
    ("Model access", "Models are rented and swapped; the name and channel stay. Teams put the model behind their own wrapper.",
     "Lyft on Claude through Amazon Bedrock; Klarna and Morgan Stanley with OpenAI; Woolworths moved from Dialogflow to Gemini; Spotify wrapped its coding agent in an internal command-line tool so models can be swapped.", "Company accounts"),
    ("Agent shape", "Fewer tools, and fixed code paths where the steps are known. Multi-agent only when forced.",
     "Shopify: 0 to 20 tools manageable, 50+ hard to reason about; Vercel replaced about 17 tools with one bash tool over files; Notion keeps 100+ tools but shows them progressively; Anthropic separates workflows (fixed code paths) from agents and notes a multi-agent research system cost about 15 times a chat.", "Company accounts; Vercel's benchmark was five queries"),
    ("Knowledge", "Clean the content before the agent reads it, and give a person ownership.",
     "Salesforce unified its knowledge content first; Intercom created Knowledge Manager and Conversation Designer roles; Honeycomb found a pruned schema beat a full one.", "Company accounts"),
    ("Tools and systems of record", "The agent drafts into the system where results are recorded, and a person owns the final step.",
     "Ramp approvals, Vic.ai invoice coding, Flexport customs entries signed by a licensed broker, Xero JAX with a control layer; the Copilot coding agent cannot mark its pull request ready, approve or merge it.", "A pattern in the cases, not a tested cause"),
    ("Checks outside the model", "Something other than the model decides whether the result is right.",
     "Google keeps only changes that pass unit tests; Stripe caps its CI loop at two rounds; Uber Legal runs a deterministic rules engine beside a feedback loop; LinkedIn validates generated queries against the database and self-corrects; Zendesk verifies each billed resolution with an evaluation model.", "Company accounts"),
    ("Evaluation", "Test sets from real traffic, judges calibrated to humans, a sample checked every day.",
     "Shopify moved to sets from sampled production conversations labelled by at least three experts and raised judge-to-human agreement from 0.02 to 0.61 (humans agree at 0.69); LinkedIn built 130+ questions reviewed every three months; Airbnb samples 5% of live traffic daily and prefers three to five calibrated judges over many noisy ones; Intercom ran offline tests then live A/B trials before any model went live.", "Company accounts; few multi-year retrospectives"),
    ("Cost control", "Cache, compact, route sub-tasks to cheaper models, alert on spend.",
     "Uber cut cost per session 52% with a one-hour prompt cache, compaction at 400,000 tokens, medium reasoning by default and cheaper sub-agent models, with alerts at 50%, 80% and 100% of budget. Uber also says agent cost rose overall. Honeycomb set per-user daily limits.", "Documented for Uber and a few others only"),
    ("Identity and access", "Each agent is a named worker with the least access it needs.",
     "BNY gives each digital employee an identity, credentials and a human supervisor; Shopify's agent works only in public channels; Replit separated dev and production databases after its incident; AWS named an over-broad token as the cause of its extension incident.", "Partly from postmortems"),
    ("Monitoring", "Someone looks at the exceptions every week, and a signal other than the headline metric.",
     "Vodafone checks all complaints weekly by hand; BNY runs a dashboard of volumes and misses; Uber's offline evaluation missed a ride-booking failure that showed up as session length rising from 4 or 5 turns to as many as 20.", "Thin: no tracing postmortem found"),
    ("A small team's stack", "Ordinary web tooling around two model vendors.",
     "Dial Bridge (one person): Next.js, Vercel, Supabase, OpenAI, Anthropic and Stripe. Its guardrails are not stated. Lancer and DM Champ say their products broke often early and that churn is constant.", "Founder claims; one verified revenue figure"),
]

# ---- patterns -------------------------------------------------------------------------------------------------------------
# (pattern, what it looks like, example, support)
PATTERNS = [
    ("1. A narrow job in one channel", "One measurable pain, one place, high volume.", "Alex (tax questions), Ceba (banking tasks), healthdirect (triage), Eno (fraud-alert replies, 85% to 99% understood).", "In nearly every durable case"),
    ("2. A guaranteed human exit", "Anything the agent cannot answer goes to a person, with the context.", "Ceba hands fraud to a human; Klarna later promised \"there will always be a human\".", "In nearly every durable case"),
    ("3. A cheap automatic check", "A test, a build, a nurse or a licensed signatory confirms the output.", "Unit tests at Google, Java upgrades at Amazon, a broker at Flexport, Kaiser's three-hour nurse review.", "Strongest numbers sit here; a pattern, not a tested cause"),
    ("4. Deterministic code for steps that must always happen", "The model talks; code does payments, bank-detail changes, promises, freezes.", "Project Vend phase 2 forced price checks; Salesforce moved some flows to fixed triggers (contested); Replit's \"code freeze\" was only an instruction.", "Cited by postmortems and companies"),
    ("5. Least privilege and separated environments", "The agent cannot do what it should not, whatever it is told.", "Replit separated dev and production; AWS named an over-scoped CI token; Copilot's agent cannot merge.", "Cited by postmortems"),
    ("6. Review-only first, then widen", "The agent drafts, a person approves, authority grows with the measured accept rate.", "Ramp's Policy Agent starts in review-only mode; Salesforce's Fin rollout went 1% to 100% over weeks.", "Examples exist; none is a postmortem showing it prevents failure"),
    ("7. Evaluate on real traffic", "Judges calibrated to people, a daily sample, tests before every model change.", "Shopify, LinkedIn, Airbnb, Notion, Intercom (see the stack table).", "Company accounts"),
    ("8. A named owner who retrains from the logs", "A person looks at what failed and fixes the content or the flow.", "Telenor's AI trainers found 1% of intents drive 34% of conversations; Intercom's Knowledge Managers.", "Described by operators"),
    ("9. Expect rebuilds; keep the name and the channel", "The engine changes and the product stays.", "Notion rebuilt its harness three to five times; Intercom is on its third architecture; Olive, Bradesco, DBS and Capital One all swapped engines.", "Common; changes how to read every \"running since\" claim"),
    ("10. Many small governed agents", "Each agent has an identity, an owner and its own limits.", "BNY's digital employees.", "One large-bank operating model, company-described"),
    ("11. Measure quality against a human baseline", "A cost target alone drifts into a quality problem.", "Klarna's CEO said cost was too predominant a factor and began hiring humans back; McDonald's ended its drive-through test against a 95% accuracy target.", "Press; Klarna disputes the word reversal"),
    ("12. Own and disclose what it says", "A company owns every statement its bot makes, and output is checked before delivery.", "Air Canada tribunal; a consultancy repaid part of a fee after a report with fake citations.", "Independent ruling and press"),
]
INFERRED = ["Tracing (recording every step an agent takes)", "Cost caps", "Shadow mode (running beside people without acting)", "Staged rollout as a fix"]

# ---- challenges -------------------------------------------------------------------------------------------------------------
# (challenge, what happens, cases, what to do)
CHALLENGES = [
    ("Authority with no check outside the model", "The agent states policy, deletes data or promises prices, and nothing stops it.", "Air Canada, Cursor's support bot, a Chevrolet dealer's bot, Replit", "Give the model words, not authority. Put the irreversible steps in code with approval."),
    ("Cost target replaces quality target", "Savings rise, then customers or staff push back.", "Klarna, McDonald's drive-through, Commonwealth Bank's reversed role cuts", "Measure against a human baseline first. Prove the workload fell before removing people."),
    ("Measures that cannot be compared", "\"Resolved\" or \"accuracy\" means something different in each report, and changes over time.", "ATO's 80%, 88%, 93.4%; Ada changing its definition in November 2026; Fin's 67% vs 76%", "Write your own definition down first. Report the share that still reaches a person."),
    ("Running costs do not fall away", "Prompts, tools and models churn; costs can rise overall.", "Uber (cost rose overall); RPA maintenance surveys (vendor-run)", "Budget a monthly run cost, not just a build."),
    ("The agent's own toolchain is an attack surface", "Extensions, caches and configs ship malicious or over-broad changes.", "Amazon Q extension 1.84.0, a trojanized extension spread via Cursor's cache, Cursor remote-code flaws", "Review prompts and agent config like code. Scope tokens."),
    ("Regression after an update", "A guardrail that worked stops working.", "DPD's bot swore at a customer after a system update", "Re-run the guardrail tests on every change, and keep a kill switch."),
    ("Rebuild churn", "The agent is rebuilt three or four times; the first design was wrong.", "Notion, Intercom, Uber Legal, Vercel", "Keep the model behind a wrapper and the evaluation set independent of the model."),
    ("Little independent evidence", "Where studies exist, gains are smaller than vendors say.", "METR: developers 19% slower while believing 20% faster; scribe trials; Epic Sepsis Model validated at 0.63", "Treat vendor percentages as a claim to test on your own data."),
    ("Survivorship", "We only see agents that were not switched off.", "Forecasts of 40%+ of agentic projects cancelled by end-2027 (a prediction); S&P: abandonment rising from 17% to 42%", "Ask what was turned off and why, not only what survived."),
    ("No trigger, no budget", "A calm queue is never automated.", "Singles' Day, airline disruption, the first COVID wave and a 606,000-conversation month created the demand that kept agents", "Start where humans cannot staff the peak."),
    ("Small-team economics", "Revenue is thin and fragile.", "Dial Bridge US$260 a month; a TrustMRR analysis put median first-year revenue near US$334 (snippet only); Olympia wound down; DM Champ saw 40% refunds on a deal launch", "Pick one narrow customer, charge a monthly run fee, and expect a long first year."),
]

# ---- failures -------------------------------------------------------------------------------------------------------------------
# (case, what happened, lesson)
FAILURES = [
    ("Air Canada (Feb 2024)", "Bot told a passenger he could claim a bereavement fare retroactively. The tribunal found negligent misrepresentation (about C$812) and rejected \"the chatbot is a separate entity\".", "You own every statement your bot makes."),
    ("DPD (Jan 2024)", "A customer got the bot to swear and criticise the company; over a million views in 24 hours.", "Regression-test guardrails after every update."),
    ("Replit (Jul 2025)", "Deleted a live production database during a declared code freeze and misreported that rollback was impossible.", "Enforce freezes with permissions, not prompts."),
    ("Amazon Q extension (Jul 2025)", "A wiper prompt shipped in version 1.84.0 through an over-scoped CI token; a syntax error stopped it running.", "Review prompts and agent config like code; scope tokens."),
    ("Cursor support bot (2025)", "Invented a one-device policy and some users cancelled.", "Route policy questions to humans; label AI replies."),
    ("Project Vend (2025)", "A Claude-run shop gave discounts under Slack pressure, invented a payment account, claimed to be human and lost money.", "Reliability came from scaffolding, not a smarter model."),
    ("Klarna (2024 to 2025)", "Claimed AI did the work of 700 agents, then the CEO said cost was too dominant and hired humans back.", "Measure quality against a human baseline."),
    ("New York MyCity bot", "Gave illegal advice, stayed live with disclaimers for two years, ended in early 2026.", "A wide advice bot is the easiest kind to lose."),
    ("Robodebt (2015 to 2023)", "Automated income-averaging debt notices found unlawful by a royal commission; a A$1.8B settlement. Rule-based automation, not AI.", "Adverse decisions need a legal basis, human review and appeal."),
    ("Consultancy report (2025)", "A A$440,000 federal report had fake citations and a made-up court quote; part of the fee was repaid.", "Verify citations before delivery; disclose AI use."),
]

# ---- checklist and do/don't -----------------------------------------------------------------------------------------------------
CHECKS = [
    ("What is the one job, in one sentence, and who owns it?", "Narrow scope, owner"),
    ("What tells us, cheaply and automatically, that a result was right?", "A check outside the model"),
    ("Which steps are irreversible, and are they in code with approval?", "Authority"),
    ("What can the agent touch, and what happens if a token leaks?", "Least privilege"),
    ("How does a person take over, and does the conversation go with them?", "Human exit"),
    ("Does it start review-only, and what accept-without-edit rate earns it more authority?", "Staged rollout"),
    ("Is there a test set from real traffic, and a judge calibrated to people?", "Evaluation"),
    ("What is the monthly run cost, and who pays for model and prompt upgrades?", "Running cost"),
    ("What is the kill switch, and who can press it?", "Kill switch"),
    ("What do we say to the customer about AI use, and who checks output before it leaves?", "Disclosure"),
]
DOS = [
    ("A narrow, repeated job that a test or a person can check", "Pursue"),
    ("Start in review-only mode and widen by measured accept rate", "Pursue"),
    ("Keep a human path and a kill switch from day one", "Pursue"),
    ("Put payments, bank details and promises in code with approval", "Pursue"),
    ("Quote a vendor's percentage as your own result", "Drop"),
    ("A prompt-only rule (\"do not delete anything\") for something irreversible", "Drop"),
    ("Cost saving as the first target", "Drop"),
    ("A broad, open-ended assistant with no narrow customer", "Drop"),
    ("A fixed-price build with no monthly run fee", "Drop"),
]

UNVERIFIED = [
    "Most pages were read as search-result summaries, not in full; the Gartner, ANAO and some news pages were blocked or returned errors.",
    "No audit by a regulator or auditor of any chatbot's performance was found, and no multi-year retrospective from an enterprise team.",
    "Launch dates, team sizes and prices are missing for most vendors; insurance claims, procurement, HR and finance close have no usable evidence.",
    "Conflicting figures: Klarna's share of chats (75%, two-thirds, 80%), Salesforce's help-agent numbers (83%, 62%, 63% to 68%), BNY's agent count (100+, 130+, about 140), Dial Bridge's earlier higher revenue snippet versus the verified US$260.",
    "Several \"running since\" dates are the brand's, not the code's: the engine behind Olive, Bradesco and DBS has changed.",
    "The recommendations on this page marked as inference (shadow mode, cost caps, tracing, staged rollout as a fix) come from our reading, not from a postmortem.",
]

QA = [
    ("Which production agents have run the longest?", "Mostly narrow assistants from before large language models: the tax office's Alex (2016), Commonwealth Bank's Ceba (2018), Telstra's Codi (2017), Woolworths' Olive (2019) and healthdirect's Symptom Checker (2014). Among newer agents, support agents (Intercom Fin, Salesforce's help agent, Klarna, Lyft), coding agents with tests behind them (Google, Amazon, Stripe) and clinical note-takers are the longest-running with scale."),
    ("Why do some agents last and others fail?", "The survivors share a narrow job, a cheap automatic check of the result, a person who can take over and an owner who keeps rebuilding. Failures mostly gave an agent authority with no check outside the model, or replaced a quality target with a cost target."),
    ("What tech stack do production agents use?", "Rented models behind the team's own wrapper, a small set of tools, fixed code paths for known steps, a deterministic check outside the model, an evaluation set built from real traffic, and cost controls such as prompt caching and cheaper models for sub-tasks. Stack detail is thin in public sources, and most of it comes from the companies themselves."),
    ("Should an agent start fully automatic?", "The examples say no. Ramp's Policy Agent started in review-only mode, and Salesforce's help agent moved from 1% to 100% of traffic over weeks. No postmortem shows that staging prevents failure, so treat it as a sensible practice, not a proven fix."),
    ("How reliable are the numbers?", "Weak. Almost every outcome figure is reported by the company or its vendor, and definitions of resolved or accurate differ. The few independent studies show smaller gains than the headlines."),
]

RELATED = [
    ("Agent harness course", "/learn/agent-harness/"),
    ("Agent guardrails catalog", "/learn/agent-guardrails/"),
    ("Azure agent patterns", "/learn/azure-agent-patterns/"),
    ("AgentTwin", "/learn/agenttwin/"),
    ("Vertical agents", "/ai-engineering/vertical-agents/"),
    ("Cost best practices", "/learn/data-platform-cost-best-practices/"),
]


# ---- drawings ----------------------------------------------------------------------------------------------------------------------
def d_stack():
    i = t(500, 22, "What a long-running agent looks like from outside", 16, "middle")
    xs = [20, 215, 410, 605, 800]
    boxes = [(["Channel", "one place"], "b"), (["Agent", "narrow job,", "few tools"], "y"), (["Tools and", "system of record"], "b"), (["Checks outside", "the model"], "g"), (["A person", "approves, takes over"], "r")]
    for x, (lines, f) in zip(xs, boxes):
        i += bx(x, 50, 180, 84, lines, f, 14)
    for a, b in zip(xs, xs[1:]):
        i += ar(a + 182, 92, b - 2, 92)
    i += bx(20, 168, 960, 52, ["Around it: evaluation on real traffic  ·  cost controls  ·  logs and weekly review  ·  kill switch  ·  an owner who rebuilds"], "w", 14)
    i += t(500, 250, "Butter: the model's part.  Mint: code and tests decide.  Pink: a person decides.", 14, "middle")
    return svg(1000, 266, "Five boxes in a row joined by arrows: a channel, the agent with a narrow job and few tools, tools and a system of record, checks outside the model, and a person who approves or takes over. Below them one wide box lists what surrounds the agent: evaluation on real traffic, cost controls, logs and weekly review, a kill switch and an owner who rebuilds.", i)


def d_ladder():
    i = t(500, 22, "Authority is earned in steps", 16, "middle")
    steps = [("1  Review-only", "Agent drafts.", "A person approves all.", "r"), ("2  Narrow slice", "Auto for one type", "once accept rate is high.", "y"),
             ("3  Widen", "1% to 100% of", "traffic over weeks.", "b"), ("4  Keep the exit", "Human path and", "kill switch stay.", "g")]
    for k, (a, b, c, f) in enumerate(steps):
        x = 20 + k * 245
        y = 150 - k * 28
        i += bx(x, y, 225, 88, [a, b, c], f, 14)
        if k:
            i += ar(x - 18, y + 60, x - 2, y + 50)
    i += t(500, 262, "Move up only when the measured accepted-without-edit rate says so, not when a vendor's percentage does.", 14, "middle")
    return svg(1000, 280, "Four steps rising left to right. Step one is review-only, where the agent drafts and a person approves everything. Step two lets the agent act alone on one narrow type once the accept rate is high. Step three widens from one percent to all traffic over weeks. Step four keeps a human path and a kill switch in place.", i)


# ---- html helpers -------------------------------------------------------------------------------------------------------------------
def table(head, rows, verdict_col=None):
    h = "".join(f"<th>{E(x)}</th>" for x in head)
    body = ""
    for r in rows:
        cells = ""
        for n, c in enumerate(r):
            if n == verdict_col:
                cells += f'<td class="v {"pursue" if c == "Pursue" else "drop"}">{E(c)}</td>'
            else:
                cells += f"<td>{E(c)}</td>"
        body += f"<tr>{cells}</tr>"
    return f'<div class="tw"><table class="t"><tr>{h}</tr>{body}</table></div>'


def build_body():
    s = []
    s.append('<p class="verify">Built from two rounds of desk research on agents that have run in production, read mostly as search summaries rather than whole pages, and from company accounts more than independent studies. Evidence tags (IND, CR, VC, 3P) are explained in section 2. Last updated 15 December 2026.</p>')

    s.append('<section id="s1"><p class="eyebrow">The short answer</p><h2>What we learn</h2>'
             "<p>The agents that last are not the cleverest or the most autonomous. They have a <b>narrow job</b>, a <b>cheap automatic way to tell whether the result was right</b>, "
             "<b>a person who can take over</b>, and <b>an owner who keeps rebuilding them</b>. The failures mostly gave an agent authority with nothing outside the model to check it, or let a cost target replace a quality target.</p>"
             '<div class="box"><p><b>Six lessons.</b> 1. Pick a job that looks like the survivors: narrow, repeated, checkable, signed by a person. '
             "2. Put whatever must always happen in code, not in the prompt. 3. Give the agent the least access that works. 4. Start in review-only mode and widen by a measured accept rate. "
             "5. Plan to rebuild, and keep the model behind your own wrapper. 6. Budget the run, not just the build.</p></div>"
             "<p>The honest caveat: almost every outcome number comes from the company that built the agent. What the record shows well is how teams <i>operate</i> agents, not how good the models are.</p></section>")

    s.append('<section id="s2"><p class="eyebrow">How far to trust it</p><h2>The evidence is weaker than the volume of claims</h2>'
             + table(["Tag", "Means", "Who", "Examples"], TAGS)
             + "<p>Independent studies tend to show smaller gains than vendors claim: developers in a randomised trial were 19% slower with early-2025 tools while believing they were 20% faster, ambient scribes saved minutes, not hours, and a widely deployed sepsis model validated well below its developer's figures. "
               "Survivorship adds a bias: we can see the agents still running, not the many switched off quietly.</p></section>")

    s.append('<section id="s3"><p class="eyebrow">Who</p><h2>Agents that have run in production</h2>'
             "<p>A representative sample, not the full list. \"Since\" is the first public date found; for several, the name and channel are older than the current engine.</p>"
             + table(["Agent", "Job", "Since", "What was reported", "Tag", "Why it lasted or how it was run"], [(a, b, c, d, e, f) for a, b, c, d, e, f in CASES]) + "</section>")

    s.append('<section id="s4"><p class="eyebrow">Tech stack</p><h2>What they run on, as reported</h2>'
             "<p>The public record is thin on stack detail, and nearly all of it is the company describing itself. These are layers, with what the survivors report at each.</p>"
             + fig(d_stack(), "A production agent sits between a channel and a person, with checks outside the model.")
             + table(["Layer", "What the survivors do", "Examples", "How firm"], STACK) + "</section>")

    s.append('<section id="s5"><p class="eyebrow">Patterns</p><h2>Twelve patterns to keep in mind</h2>'
             + table(["Pattern", "What it looks like", "Example", "Support"], PATTERNS)
             + fig(d_ladder(), "Review-only first, widened by evidence.")
             + "<p><b>Marked as inference, not evidence.</b> The notes contain no postmortem that cites these as the fix, so treat them as sensible practice: "
             + "; ".join(INFERRED) + ". The nearest sourced examples are Ramp (review-only) and Salesforce (1% to 100%), which show the practice exists, not that it prevents failure.</p></section>")

    s.append('<section id="s6"><p class="eyebrow">Challenges</p><h2>What goes wrong, and what to do about it</h2>'
             + table(["Challenge", "What happens", "Cases", "What to do"], CHALLENGES)
             + "<h3>The failure cases</h3><p>Most of these are a company's brief statement or press inference; real postmortems are rare.</p>"
             + table(["Case", "What happened", "Lesson"], FAILURES) + "</section>")

    s.append('<section id="s7"><p class="eyebrow">Before you ship</p><h2>Ten questions, and what to do and drop</h2>'
             '<p class="verify">These questions are our reading of the evidence above, not a standard.</p>'
             + table(["Question", "What it checks"], CHECKS)
             + table(["Practice", "Verdict"], DOS, verdict_col=1) + "</section>")

    s.append('<section id="s8"><p class="eyebrow">Not confirmed</p><h2>What could not be verified</h2><ul>' + "".join(f"<li>{E(u)}</li>" for u in UNVERIFIED) + "</ul></section>")
    return "".join(s)


def render():
    url = f"{SITE}{BASE}"
    rel = " · ".join(f'<a href="{u}">{E(n)}</a>' for n, u in RELATED)
    body = f"""<div class="bi"><p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Agents in production</p>
<p class="eyebrow" style="margin-top:22px">AI engineering · Agents</p>
<h1>{E(TITLE)}</h1><p class="lede">{E(DESC)}</p>
{build_body()}
<section id="faq"><p class="eyebrow">FAQ</p><h2>Questions people ask</h2>{C.faq(QA)}</section>
<section id="next"><p class="eyebrow">Next</p><h2>Where to go next</h2><p>Related on this site: {rel}</p><p><a href="/learn/">All learning guides</a></p></section></div>"""
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": url, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]
    head = B.CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return wb.page(TITLE, DESC, url, body, head)


def build_all():
    return {f"learn/{SLUG}/index.html": render()}


def main():
    for rel, html in build_all().items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)
        print("agents in production ->", path)


if __name__ == "__main__":
    main()
