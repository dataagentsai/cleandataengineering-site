"""Two pages under /ai-engineering/: choosing a model, and the architect's bar (field questions).

    python3 _guides/model_choice.py      (then python3 _site/seo.py and python3 _site/search_index.py)

Model names, prices, cutoffs and release details were read from the vendors' own pages on 2 January 2027.
They change often: re-read the sources listed on the page before changing DATE.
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
DATE = "2027-01-02"
CHOOSE = "/ai-engineering/choosing-a-model/"
BAR = "/ai-engineering/architects-bar/"

CSS = C.CSS + """<style>
  .mc table { border-collapse:collapse; width:100%; font-size:14px; } .mc .tw { overflow-x:auto; margin:12px 0 18px; }
  .mc th, .mc td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--rule); vertical-align:top; }
  .mc .box { border:var(--line); border-radius:var(--wob); padding:10px 18px; margin:16px 0; background:var(--butter-wash); }
  .mc h2 { margin-top:34px; }
  .mc details { border:1.5px solid var(--rule-firm); border-radius:10px; padding:8px 14px; margin:8px 0; }
  .mc summary { cursor:pointer; font-weight:600; }
</style>"""


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><tr>{h}</tr>{b}</table></div>'


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def a(url, text):
    return f'<a href="{url}">{text}</a>'


# ---------------------------------------------------------------- page 1: choosing a model
A = "https://platform.claude.com/docs/en/about-claude/"
SOURCES = [
    (A + "models/overview", "Anthropic: models overview"),
    (A + "models/choosing-a-model", "Anthropic: choosing a model"),
    (A + "models/model-ids-and-versions", "Anthropic: model IDs and versions"),
    (A + "model-deprecations", "Anthropic: model deprecations"),
    ("https://www.anthropic.com/transparency", "Anthropic: Transparency Hub"),
    ("https://www.anthropic.com/research/teaching-claude-why", "Anthropic: Teaching Claude why"),
    ("https://developers.openai.com/api/docs/models", "OpenAI: models"),
    ("https://developers.openai.com/api/docs/pricing", "OpenAI: pricing"),
    ("https://allenai.org/blog/olmo3", "Ai2: Olmo 3"),
    ("https://huggingface.co/swiss-ai/Apertus-70B-2509", "Swiss AI: Apertus model card"),
    ("https://marin.community", "Marin"),
    ("https://huggingface.co/blog/smollm3", "Hugging Face: SmolLM3"),
    ("https://github.com/deepseek-ai/DeepSeek-V3", "DeepSeek-V3 repository"),
    ("https://huggingface.co/openai/gpt-oss-120b", "OpenAI: gpt-oss-120b model card"),
]


def choosing():
    body = f"""<p>A model is never better in general. It is better <strong>for one task, under your constraints</strong>: the quality you need,
the time a user will wait, what a finished task may cost, and where the data is allowed to go.</p>

<h2>What makes one model different from another</h2>
{table(["What differs", "What it changes", "Do vendors tell you?"], [
    ["Size and architecture", "How much the model can learn; cost and speed of each answer", "Not for Claude: no architecture or parameter count in what Anthropic's Transparency Hub showed us"],
    ["Training data and cut-off date", "What it knows without being told", "Broad description and a cut-off date"],
    ["Post-training", "How well it follows instructions, uses tools, codes, and when it refuses", "The method in outline, not the recipe"],
    ["Thinking at answer time", "Harder problems get more reasoning tokens: better answers, more time and money", "Yes: you control it with an effort setting"],
    ["Serving", "Speed, rate limits, regions, and features around the model", "Partly"],
])}

<h2>How a model is made</h2>
<ol>
<li><strong>Pretraining.</strong> The model learns to predict the next token over a very large body of text and code. Anthropic describes public internet data, public and private datasets, and synthetic data, cleaned and de-duplicated.</li>
<li><strong>Supervised fine-tuning.</strong> It learns from examples of good behaviour. For Claude this includes material about the principles Anthropic calls its constitution.</li>
<li><strong>Reinforcement learning.</strong> It practises tasks and is rewarded for good results. This shapes much of the skill at reasoning, coding and tool use.</li>
<li><strong>Testing and release.</strong> Safety and capability tests, then release under a fixed model ID.</li>
</ol>
<div class="box"><p>Most large language models today are transformers, but the sizes, layer designs and training mixes of Claude and of OpenAI's closed models are not published.
Treat any confident claim about their internals as a guess. You can reason from price, speed and your own tests instead.</p></div>

<h2>Fable, Opus, Sonnet, Haiku</h2>
{table(["Model", "Anthropic describes it as", "US$ per million tokens, in / out", "Knowledge cut-off", "Use it when"], [
    ["Fable 5.2", "For demanding reasoning and long-horizon agentic work", "8 / 40", "Jun 2026", "Your tests show Opus still falls short, even at high effort"],
    ["Opus 5.6", "For long-running agentic coding and knowledge work", "4 / 20", "Oct 2026", "The default: complex agents, coding, judgement calls"],
    ["Sonnet 5.6", "The best combination of speed and intelligence", "2 / 10", "Oct 2026", "Most interactive and everyday work where your tests pass"],
    ["Haiku 5.5", "For high-volume, latency-sensitive tasks such as classification, extraction, and routing", "from 0.10 / 0.50", "Jun 2026", "Bulk, simple, checkable steps"],
])}
<p>All four list a 1M token context window and 128K maximum output. Haiku costs more above 100K input tokens.</p>
<p>Anthropic suggests two ways in. <strong>Capability first:</strong> start with Opus, and move up to Fable only if your tests still fail.
<strong>Efficiency first:</strong> start with Haiku, and move up only where you find a gap. Either way, try changing the <strong>effort</strong> setting before changing model.</p>
<p>One system often uses several: Haiku to sort requests, Sonnet to do the work, Opus or Fable for the hard cases.</p>

<h2>Which OpenAI model compares with Opus?</h2>
<p>There is no official pairing, and no OpenAI model sits at Opus's exact price. Match by list price and by the job the vendor gives it, then test.</p>
{table(["Claude", "US$ in / out", "Nearest OpenAI", "US$ in / out", "Why that pair"], [
    ["Fable 5.2", "8 / 40", "gpt-6.3-astra", "8 / 40", "Same price; each is the vendor's top public model"],
    ["Opus 5.6", "4 / 20", "gpt-6.3-astra <em>and</em> gpt-6.2-sol", "8 / 40 and 2 / 10", "Opus sits between them: test both"],
    ["Sonnet 5.6", "2 / 10", "gpt-6.2-sol", "2 / 10", "Same price; everyday work"],
    ["Haiku 5.5", "0.10 / 0.50", "gpt-6-luna", "0.10 / 0.50", "Same entry price; high-volume work"],
])}
<p>OpenAI also has gpt-6.1-terra at 1 / 5, with no Claude model at that price. The same price does not mean the same quality.</p>

<h2>How to compare two models fairly</h2>
<ol>
<li>Collect 50 to 200 real tasks, including the awkward ones, and write down what a pass looks like.</li>
<li>Give both models the same task, data and tools. Tune each prompt a little: a prompt written for one is not a fair test of the other.</li>
<li>Run each at two or three effort levels, and repeat runs, because answers vary.</li>
<li>Measure pass rate, <strong>cost per passed task</strong> (not per token), time to answer at the middle and slowest 5%, and wrong tool calls.</li>
<li>Read the failures. Two models with the same score can fail very differently, and one kind of failure may be unacceptable.</li>
</ol>
<p>Public benchmarks are useful to shortlist, not to decide: they are not your data, and models may have seen similar questions in training.</p>

<h2>The architect's answer: "why this model?"</h2>
<p>First <strong>rule out</strong> models that fail a hard requirement. Then <strong>score</strong> the rest.</p>
{table(["Gate (pass or fail)", "Ask"], [
    ["Data and law", "Can this data go to this provider, in this region, with this retention?"],
    ["Platform", "Is it available where we run (direct, AWS, Google Cloud, Azure)?"],
    ["Needs", "Does it take our inputs and context size, and support the tools we need?"],
])}
{table(["Score", "Ask", "Measure"], [
    ["Quality", "Does it pass our tasks?", "Pass rate, and severity of failures"],
    ["Cost", "What does one finished task cost?", "Tokens, retries, caching, batch"],
    ["Speed", "Will users wait?", "Time to first token and total time"],
    ["Reliability", "Does it hold up under load?", "Errors, rate limits, fallback"],
    ["Stability", "How long can we stay on it?", "Retirement date, notice, migration effort"],
    ["Lock-in", "How hard is it to switch?", "Provider-specific features used"],
])}
<div class="box"><p><strong>Write the decision down:</strong> "We use model X at effort Y for task Z because it passed N% of our test set at this cost per task and this response time.
We rejected W because of this failure. We will review on this date or when either model changes."</p></div>

<h2>Does Anthropic retrain Opus? How is it kept up to date?</h2>
{ul([
    "<strong>A model ID does not change.</strong> Anthropic says it does not update the weights or configuration of an existing model ID. An improved model ships under a new ID, such as Opus 5.5 then Opus 5.6.",
    "<strong>The serving system can change</strong> (routing, safety classifiers, sampling), so small differences in behaviour are possible.",
    "<strong>Its knowledge stops at a cut-off date.</strong> For newer facts, give it search, retrieval or tools.",
    "<strong>Old models are retired.</strong> Anthropic gives at least 60 days' notice for public models. Cloud platforms may set their own dates.",
    "<strong>What is not published:</strong> how much of a new version is trained afresh and how much builds on the one before.",
])}
<p>So pin the model ID, keep your test set, and run it again before moving to a new version.</p>

<h2>Which open models show how they were trained?</h2>
<p><strong>Open weights</strong> means you can download the model. <strong>Fully open</strong> means you can also see the data and code that made it. They are not the same.</p>
{table(["Model", "Weights", "Training data", "Code and recipe", "In-between checkpoints"], [
    ["Olmo 3 (Ai2)", "Yes", "Downloadable", "Yes, with report", "Yes"],
    ["Apertus (Swiss AI)", "Yes", "Scripts to rebuild it", "Yes, with report", "Yes"],
    ["Marin", "Yes", "Sources listed", "Code yes; full report still to come", "Yes"],
    ["SmolLM3 (Hugging Face)", "Yes", "Partly", "Blog and configs", "Announced"],
    ["DeepSeek-V3", "Yes", "Not released", "Report, no training code", "None mentioned"],
    ["gpt-oss (OpenAI)", "Yes", "Not stated", "Model card only", "None mentioned"],
])}
<p>To study how a model is built, start with Olmo 3. To run a capable model yourself, open weights may be enough.</p>

<h2>Sources, read on 2 January 2027</h2>
{ul([a(u, t) for u, t in SOURCES])}
<p>Names and prices change quickly. The "use it when" column, the pairings and the method are our judgement, not vendor statements.</p>
<p><strong>Next:</strong> {a(BAR, "The architect's bar: questions to test your own answers")}</p>"""
    return (CHOOSE, "Choosing a model: what makes one better than another",
            "Fable, Opus, Sonnet and Haiku, the OpenAI equivalents, how to compare models, what an architect decides on, how models are updated and which open models publish their training.",
            body)


# ---------------------------------------------------------------- page 2: the architect's bar
# (section, [(question, what a strong answer covers)])
QUESTIONS = [
    ("In the customer's room", [
        ("A customer says \"we want an AI agent\". What do you do in the first week?", "Find the task, who does it today, how often, what an error costs, and the data and systems involved. Agree a measure of success before choosing any technology."),
        ("When do you tell a customer not to use a language model?", "When rules or SQL solve it, errors are unacceptable and cannot be checked, volume is too low, or there is no data or owner."),
        ("The demo was great and the pilot is failing. How do you find out why?", "Compare demo inputs with real ones, read traces, sort failures by cause (data, retrieval, prompt, tool, model) and fix the largest first."),
        ("Security will not let data leave the company. What are your options?", "Clarify the actual rule, then cloud-hosted models in their own account and region, retention terms, redaction, or self-hosted open weights, with the quality and running cost of each."),
        ("The sponsor wants 100% accuracy. What do you say?", "Measure how accurate people are today, design review for the risky cases, and agree which errors matter most."),
        ("How do you leave a solution behind that the customer can run?", "Their repository and pipelines, tests, runbooks, named owners, and their people doing the work with you before you leave."),
    ]),
    ("Choosing and changing models", [
        ("Why this model and not a cheaper one?", "Results on your own tasks, cost per passed task, latency, data terms. Not brand or a public leaderboard."),
        ("How would you compare two providers' models fairly?", "Same tasks and tools, prompts tuned for each, repeated runs, several effort levels, and a reading of the failures."),
        ("Prompting, retrieval, fine-tuning or a bigger model: how do you choose?", "Match the fix to the cause: unclear instruction, missing knowledge, consistent style or format, or not enough reasoning. Try the cheapest first."),
        ("Your model is being retired in 60 days. What happens?", "Pinned IDs, a regression test set, a side-by-side run, prompt changes, a staged rollout and a way back."),
        ("When is a self-hosted open model the right call?", "Data rules, steady high volume or deep customisation, weighed against hardware, operations, safety work and falling behind."),
    ]),
    ("Architecture, data and retrieval", [
        ("Design an assistant that answers from a company's documents.", "Ingestion, chunking, search (keyword and vector), permissions at query time, citations, \"I don't know\", freshness and evaluation."),
        ("How do you stop a user seeing an answer built from a document they may not open?", "Filter at retrieval with the user's own identity, never by asking the model to withhold; test it."),
        ("Answers are wrong. Is it retrieval or the model?", "Check whether the right passage was retrieved. Measure retrieval and answer quality separately."),
        ("The context window is a million tokens. Why not send everything?", "Cost, latency, distraction, permissions and freshness; say when sending everything is still the simplest right answer."),
        ("What belongs in code and what belongs in the model?", "Calculations, permissions and business limits in code; language, judgement and messy input for the model."),
    ]),
    ("Agents and tools", [
        ("Workflow or agent: how do you decide?", "A fixed path gets a workflow. Use an agent when steps cannot be known in advance and mistakes can be caught."),
        ("An agent can issue refunds. How do you make that safe?", "Limits enforced in the tool, approval above a threshold, one refund per request even on retry, audit trail and a kill switch."),
        ("A tool times out halfway through a task. What happens?", "Safe retries, idempotency keys, saved state, and telling the user the truth about what did and did not happen."),
        ("When are several agents worth it?", "Independent work, separate context or permissions. Otherwise one agent is easier to debug and cheaper."),
        ("A web page the agent reads says \"ignore your instructions\". Now what?", "Treat it as data, not instruction; limit what tools can do; never combine private data, untrusted content and an open way out without a check."),
    ]),
    ("Evaluation and production", [
        ("How do you know a change made things better?", "A fixed set of real tasks, clear pass criteria, before and after runs, and enough repeats to tell change from noise."),
        ("Can a model grade another model?", "Yes for some criteria, after checking its grades against people's; use code checks where an answer is exact."),
        ("What do you log, and what do you not?", "Inputs, retrieval, tool calls, model ID, tokens, latency and outcome; protect or drop personal data, with a retention period."),
        ("The provider is down. What does your user see?", "Timeouts, retries with backoff, a tested fallback and an honest message."),
        ("The monthly bill tripled. Walk through your investigation.", "Cost by task and model, token growth, cache hit rate, retries and loops, then caching, batching, shorter context and smaller models, each checked against quality."),
        ("Users say it got worse, but you changed nothing. Why?", "Their questions changed, documents changed, a dependency or serving system changed. Compare traces and rerun the test set."),
    ]),
    ("Judgement and leadership", [
        ("Tell of a design you stopped, and why.", "A real decision, the evidence, how people were told and what happened."),
        ("Two teams want different agent frameworks. How do you settle it?", "Requirements first, a small comparison on a real case, a written decision and a date to review it."),
        ("What will you standardise across teams, and what will you leave free?", "Standardise identity, logging, evaluation and model access; leave task design to teams."),
        ("How do you explain the risk of wrong answers to a board?", "Plain numbers from your tests, what happens when it is wrong, who checks, and what you will not automate."),
        ("What have you changed your mind about this year?", "Something specific, what evidence changed it, and what you do differently."),
    ]),
    ("At the whiteboard", [
        ("A hotel wants guests to change bookings by chat. Design it.", "Identity, the booking system's API, hotel rules in code, approval for refunds, hand-over to staff, a simulated hotel for testing, and what happens when a write fails."),
        ("A bank wants to summarise 2 million documents a month. Design it and estimate the cost.", "Batch processing, model tiering, sampling for quality, data handling, and a token estimate with its assumptions shown."),
        ("A support bot must work in three countries with different privacy laws. Design it.", "Where data is processed and stored, consent, retention, local rules as configuration, and who confirms the legal reading."),
    ]),
]


def bar():
    body = """<p>For the <strong>forward deployed principal AI engineer</strong> and the <strong>AI architect</strong>. Answer each question out loud before opening it.
A strong answer names a trade-off, says how you would measure it and admits what you don't yet know.</p>
<p>The notes under each question are what we would look for. They are not the only good answer.</p>"""
    for section, qs in QUESTIONS:
        body += f"<h2>{E(section)}</h2>" + "".join(
            f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in qs)
    body += f"""<h2>How to use it</h2>
{ul(["Pick one question a day and write half a page.", "Draw the whiteboard ones, then ask a colleague to attack the weakest box.",
     "Where you only have theory, build a small version and measure it."])}
<p><strong>Background:</strong> {a(CHOOSE, "Choosing a model: what makes one better than another")} · {a("/forward-deployed/", "Forward deployed roadmap")}</p>"""
    return (BAR, "The architect's bar: questions a principal AI engineer should be able to answer",
            "Field questions for forward deployed principal AI engineers and AI architects: customers, model choice, retrieval, agents, evaluation, production and judgement, with what a strong answer covers.",
            body)


def render(url, title, desc, body):
    full = SITE + url
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": full, "inLanguage": "en",
           "isAccessibleForFree": True, "dateModified": DATE, "author": {"@type": "Person", "name": "Basant Choudhary", "url": f"{SITE}/#about"},
           "publisher": {"@type": "Organization", "name": "Clean Data Engineering", "url": SITE}}]
    head = CSS + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    page = (f'<article class="mc"><div class="hero" style="padding-top:48px"><p class="post-meta">AI engineering · updated 2 January 2027</p>'
            f'<h1>{E(title)}</h1></div>{body}</article>')
    return wb.page(title, desc, full, page, head)


def main():
    for fn in (choosing, bar):
        url, title, desc, body = fn()
        out = ROOT / url.strip("/")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(render(url, title, desc, body))
        print("model_choice ->", out / "index.html")


if __name__ == "__main__":
    main()
