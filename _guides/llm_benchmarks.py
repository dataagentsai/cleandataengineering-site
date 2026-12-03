"""Which LLM should I use? A guide to benchmarks, frameworks and your own test. Writes /learn/choose-an-llm/.

    python3 _guides/llm_benchmarks.py

Then run the seo step and _site/search_index.py, as for the other guides.
Leaderboard and framework facts were checked on 3 Dec 2026. No scores are quoted on purpose:
they date within weeks, so the page points to where the live numbers are.
"""
import html
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
E = html.escape
BASE = "/learn/choose-an-llm/"
OUT = ROOT / BASE.strip("/")

CSS = """<style>
  .crumbs { font-size:14px; color:var(--muted); margin-top:26px; }
  .strip { display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px; margin:20px 0; }
  .strip a { border:var(--line); border-radius:var(--wob); padding:10px 12px; text-decoration:none; color:var(--ink); background:var(--peri-wash); font-size:13.5px; line-height:1.4; }
  .strip a b { display:block; font-family:var(--hand); font-weight:400; font-size:20px; }
  section.s { margin-top:34px; padding-top:30px; }
  pre.code { background:var(--surface-2); border:1px solid var(--rule-firm); border-radius:10px; padding:12px 14px; overflow-x:auto; font:13px/1.55 var(--mono); }
  .tw { overflow-x:auto; margin:10px 0 18px; }
  .tw table { border-collapse:collapse; width:100%; font-size:15px; }
  .tw th, .tw td { border-bottom:1px solid var(--rule-firm); padding:8px 10px; text-align:left; vertical-align:top; }
  .tw th { background:var(--surface-2); }
  .note { background:var(--mint-wash); border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:18px 0; }
  .note p { margin:4px 0; }
  .answer { background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:16px 22px; margin:18px 0; font-size:17px; }
  .steps { counter-reset:n; list-style:none; padding:0; }
  .steps > li { counter-increment:n; position:relative; padding:14px 0 14px 54px; border-bottom:1px dashed var(--rule-firm); }
  .steps > li::before { content:counter(n); position:absolute; left:0; top:12px; width:38px; height:38px; border:var(--line); border-radius:50%; background:var(--peri-wash); font-family:var(--hand); font-size:22px; text-align:center; line-height:36px; }
  .steps > li > b { font-size:17px; }
  .pic { margin:20px 0; text-align:center; }
  .pic svg { max-width:100%; height:auto; }
  .pic svg text { font-family:'Patrick Hand',cursive; fill:#1f2430; }
  .tag { display:inline-block; font-size:12.5px; font-weight:700; border-radius:999px; padding:1px 9px; border:1px solid var(--rule-firm); }
  .go { background:#dff3e4; } .no { background:#f9e0e0; } .maybe { background:#fdf1cf; }
</style>"""

GO, NO, MAYBE = '<span class="tag go">Use</span>', '<span class="tag no">Skip</span>', '<span class="tag maybe">Sometimes</span>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><tr>{th}</tr>{tr}</table></div>'


def code(text):
    return f'<pre class="code">{E(text.strip(chr(10)))}</pre>'


def sec(i, title, body):
    return f'<section class="s" id="{i}"><h2>{title}</h2>{body}</section>'


FUNNEL = """<div class="pic"><svg viewBox="0 0 760 300" role="img" aria-label="A funnel: all models, hard rules remove some, public benchmarks shortlist three or four, your own test picks one, then keep testing.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1f2430"/></marker></defs>
<path d="M30,30 L730,30 L600,110 L160,110 Z" fill="#e6e9fb" stroke="#1f2430" stroke-width="2"/>
<text x="380" y="62" text-anchor="middle" font-size="22">1 · Every model on the market (hundreds)</text>
<text x="380" y="90" text-anchor="middle" font-size="17">hard rules remove most: data location, open weights, budget, speed, language</text>
<path d="M160,120 L600,120 L520,190 L240,190 Z" fill="#fdf1cf" stroke="#1f2430" stroke-width="2"/>
<text x="380" y="150" text-anchor="middle" font-size="20">2 · Public benchmarks: shortlist 3 or 4</text>
<text x="380" y="175" text-anchor="middle" font-size="16">read results others already ran</text>
<path d="M240,200 L520,200 L460,262 L300,262 Z" fill="#dff3e4" stroke="#1f2430" stroke-width="2"/>
<text x="380" y="228" text-anchor="middle" font-size="20">3 · Your own test picks 1</text>
<text x="380" y="250" text-anchor="middle" font-size="15">50 to 200 real examples</text>
<path d="M460,240 C560,280 650,270 690,220" fill="none" stroke="#1f2430" stroke-width="2" marker-end="url(#ah)"/>
<text x="640" y="290" text-anchor="middle" font-size="18">4 · keep testing: rerun on every change</text>
</svg></div>"""


def body():
    strip = "".join(f'<a href="#{i}"><b>{t}</b>{d}</a>' for i, t, d in [
        ("short", "Short answer", "rely on others, or test?"),
        ("famous", "Famous benchmarks", "what each one measures"),
        ("read", "Results already done", "leaderboards to read"),
        ("tools", "Frameworks", "tools you can reuse"),
        ("own", "Your own test", "end to end, 10 steps"),
        ("example", "Worked example", "one config, three models"),
        ("traps", "Traps", "how benchmarks mislead")])
    return f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Choosing an LLM</p>
<div class="hero" style="padding-top:20px">
<h1>Which LLM should I use?</h1>
<p class="thesis">How to choose a language model for a real task: what the famous benchmarks measure, which published results you can trust, the free tools that run benchmarks for you, and how to build your own test from start to finish.</p>
</div>
<div class="strip">{strip}</div>
""" + sec("short", "The short answer", f"""
<div class="answer"><p><strong>"Which model is best?" has no answer. Ask instead: "What is the cheapest, fastest model that passes my test on my task?"</strong></p>
<p>Benchmarks that other people have already run are good for building a shortlist. For the final pick, run a small test of your own, unless little is at stake.</p></div>
<p>Why not just trust the leaderboards? A benchmark measures one skill on someone else's questions. Your task has its own wording, format, language and idea of a good answer. A model that leads a maths leaderboard can still be worse at sorting your support tickets than a model ten times cheaper. Many top models now score nearly the same on the famous tests, so the differences that matter to you only show up on your own data.</p>
{FUNNEL}
<h3>When published results are enough, and when you must test</h3>
""" + table(["Situation", "Published results enough?", "Why"], [
        ["A quick prototype or a personal tool", GO + " yes", "A wrong pick is cheap: switch models later"],
        ["A common task such as general chat, summaries or standard coding", MAYBE + " mostly", "Benchmarks cover these well. Do a short check with 20 examples"],
        ["Your own format, domain words or labels", NO + " no, test", "No public benchmark has your questions or your idea of right"],
        ["A language other than English, such as Hindi", NO + " no, test", "Most benchmarks are in English, and scores drop in other languages"],
        ["Cost or speed matters at scale", NO + " no, test", "Leaderboards rarely use your prompt length, so price and speed differ"],
        ["Mistakes can cause harm (health, money, law)", NO + " no, test", "You need evidence on your own cases, including what it must refuse"],
        ["Agents that call tools in several steps", NO + " no, test", "Small differences add up over many steps"],
    ])) + sec("famous", "Famous benchmarks, grouped by skill", """
<p>A <strong>benchmark</strong> is a fixed set of questions with a fixed way of scoring the answers, so different models can be compared fairly. Each one tests one skill. Read only the benchmarks that match your task.</p>""" + table(
        ["Skill", "Benchmark", "What it asks", "Still separates top models?", "Watch out for"], [
            ["General knowledge", "MMLU", "57 school and university subjects, multiple choice", "No, the top models score near the ceiling", "Questions leaked into training data long ago"],
            ["", "MMLU-Pro", "Harder version with 10 answer choices and more reasoning", "Partly", "Still multiple choice"],
            ["Hard reasoning", "GPQA Diamond", "Graduate science questions that are hard even with web search", "Yes", "Only 198 questions, so scores are noisy"],
            ["", "Humanity's Last Exam", "Very hard expert questions in many fields", "Yes", "Far harder than most real tasks"],
            ["Maths", "GSM8K / MATH / AIME", "School word problems, competition problems, olympiad problems", "GSM8K: no. AIME: yes", "Old competition problems end up in training data"],
            ["Coding", "HumanEval / MBPP", "Write one short Python function", "No", "Too easy now, and widely leaked"],
            ["", "SWE-bench Verified", "Fix a real GitHub issue in a real repository, checked by its tests", "Yes", "The agent setup around the model changes the score a lot"],
            ["", "LiveCodeBench", "New contest problems added over time", "Yes", "Compare only problems from after the model's training cutoff"],
            ["Following instructions", "IFEval", "Checkable rules such as \"answer in under 100 words, no commas\"", "Partly", "Only rules that a program can check"],
            ["Tools and agents", "BFCL (Berkeley Function Calling)", "Does the model call the right function with the right arguments?", "Yes", "Single calls are easier than long tasks"],
            ["", "τ-bench (tau-bench)", "Act as a shop or airline agent through many turns with tools and rules", "Yes", "Simulated users, in two domains only"],
            ["Long input", "RULER / needle in a haystack", "Find and use facts hidden in very long text", "Yes", "Models often use far less context than they advertise"],
            ["Human preference", "LMArena (formerly Chatbot Arena)", "People vote for the better of two anonymous answers", "Yes", "Rewards style and length as well as correctness"],
            ["Fresh questions", "LiveBench", "New questions every month, scored without a judge model", "Yes", "Broad, but none of the questions are yours"],
            ["Safety", "TruthfulQA / Do-Not-Answer / HarmBench", "Repeating common myths, refusing harmful requests, resisting attacks", "Partly", "Do-Not-Answer cannot show a model that refuses harmless requests"],
            ["Embeddings (search, RAG)", "MTEB", "Search, grouping and similarity tasks for embedding models", "Yes", "Use it to choose the retriever, not the chat model"],
        ]) + """
<div class="note"><p><strong>Three words to know.</strong> <em>Contamination</em>: test questions leak into the training data, so the model scores well from memory. <em>Saturation</em>: every model scores above 90%, so the test no longer tells them apart. <em>Held-out</em>: questions the model cannot have seen, which is the only honest kind of test. A model that memorised its training text scores perfectly on it and fails on anything new. Our <a href="/learn/small-llm-from-scratch/">one-sentence model</a> is the smallest example.</p></div>""") + sec(
        "read", "Results already done: where to read them", """
<p>You do not need to run the famous benchmarks yourself. Several groups run them on new models and publish the results. Read two independent sources and compare them before trusting a number.</p>""" + table(
        ["Source", "What it gives you", "Trust it for", "Verdict"], [
            ['<a href="https://artificialanalysis.ai">Artificial Analysis</a>', "Its own runs of many benchmarks, plus measured price, speed and time to first token for each provider", "Quality against cost against speed on one chart", GO],
            ['<a href="https://lmarena.ai">LMArena</a>', "Rankings from millions of human votes, with separate boards for coding, vision and more", "Which answers people prefer", GO],
            ['<a href="https://livebench.ai">LiveBench</a>', "Monthly fresh questions, so contamination is low", "A cleaner check on reasoning, maths and coding", GO],
            ['<a href="https://epoch.ai/benchmarks">Epoch AI Benchmarking Hub</a>', "Independent runs of hard benchmarks, with the method published", "Hard reasoning and maths", GO],
            ['<a href="https://crfm.stanford.edu/helm/">Stanford HELM</a>', "Many scenarios, plus fairness, toxicity and efficiency", "A broad, careful view", MAYBE],
            ['<a href="https://www.swebench.com">SWE-bench</a>, <a href="https://gorilla.cs.berkeley.edu/leaderboard.html">BFCL</a>, <a href="https://huggingface.co/spaces/mteb/leaderboard">MTEB</a>', "One specialist leaderboard each", "Coding agents, tool calls, embeddings", GO],
            ["The provider's model card or launch post", "Scores chosen and run by the company selling the model", "What the model is meant for, its context length and price", MAYBE + " confirm elsewhere"],
        ]) + """
<p>Hugging Face's Open LLM Leaderboard, once the best-known board for open models, has been retired. Its method lives on in the tool it used, lm-evaluation-harness, described below.</p>""") + sec(
        "tools", "Frameworks: what you can reuse", """
<p>A <strong>framework</strong> here is a tool that does the repeated work: send each question to a model, collect the answers, score them and show a report. There are two kinds. Choose by the question you are asking.</p>""" + table(
        ["Tool", "Kind", "What it is good at", "Verdict"], [
            ['<a href="https://github.com/EleutherAI/lm-evaluation-harness">lm-evaluation-harness</a> (EleutherAI)', "Standard benchmarks", "Hundreds of ready benchmarks such as MMLU, GSM8K, HellaSwag and ARC, on open models you run yourself or through an API. The usual tool for scoring open models", GO + " for open models"],
            ['<a href="https://inspect.aisi.org.uk">Inspect</a> and <a href="https://github.com/UKGovernmentBEIS/inspect_evals">inspect_evals</a> (UK AI Security Institute)', "Both", "Clean Python for your own tests, agents with tools, safety tests, and a log viewer. inspect_evals adds ready versions of GPQA, SWE-bench, IFEval and many more", GO + " best all-round"],
            ['<a href="https://www.promptfoo.dev">promptfoo</a>', "Your own test", "Write cases in a YAML file, run them on several models side by side, with checks on text, cost and speed. A web view shows the grid", GO + " fastest start"],
            ['<a href="https://github.com/huggingface/lighteval">lighteval</a> (Hugging Face)', "Standard benchmarks", "Like lm-evaluation-harness, built into the Hugging Face tools", NO + " overlaps"],
            ['<a href="https://github.com/confident-ai/deepeval">DeepEval</a> / <a href="https://github.com/explodinggradients/ragas">Ragas</a>', "Your own test", "Ready scores for RAG and chat apps, such as faithfulness to the retrieved text and answer relevance, mostly judged by an LLM", MAYBE + " for RAG apps"],
            ['<a href="https://github.com/openai/evals">OpenAI Evals</a>', "Both", "An early registry of tests; little activity now", NO],
        ]) + """
<h3>Reusable pieces, apart from the frameworks</h3>
<ul>
<li><strong>Benchmark datasets on Hugging Face.</strong> GPQA, MMLU-Pro, IFEval and most others can be downloaded. Borrow 20 questions as a sanity check alongside your own set.</li>
<li><strong>Ready scorers.</strong> Exact match, "contains", JSON schema checks, running code tests, and LLM-as-judge with a rubric are built into Inspect and promptfoo, so you seldom write scoring code.</li>
<li><strong>One gateway to many models.</strong> A router such as <a href="https://openrouter.ai">OpenRouter</a> or a library such as <a href="https://github.com/BerriAI/litellm">LiteLLM</a> lets one test call many providers with one key and one format.</li>
<li><strong>Your production logs.</strong> Real questions people already asked are the best test cases there are. Take them, remove private details and label them.</li>
</ul>
<div class="note"><p><strong>Which one to start with.</strong> To compare models on your own task this week, use <em>promptfoo</em>. To build a test you will keep, run in CI and grow into agent or safety tests, use <em>Inspect</em>. To score an open model you trained or tuned on the standard benchmarks, use <em>lm-evaluation-harness</em>.</p></div>""") + sec(
        "own", "Your own benchmark, end to end", """
<p>Ten steps. The first four decide whether the test means anything, and most people rush them.</p>
<ol class="steps">
<li><b>Write the task in one sentence, and say what "pass" means.</b> For example: "Sort each support ticket into billing, bug or other; pass means the right label, under 2 seconds, under ₹0.05 a ticket." If you cannot write the pass rule, you are not ready to choose a model.</li>
<li><b>Write the hard rules down.</b> Where the data may go, whether the weights must be open, the budget per request, the speed limit, the context length, the languages, and whether tools or images are needed. These remove models before any testing.</li>
<li><b>Collect 50 to 200 real examples, each with a known good answer.</b> Take them from logs, tickets or documents. Mix them on purpose: about 60% typical, 25% hard or unusual, and 15% that the model should refuse or say "I don't know". Have a person check every expected answer.</li>
<li><b>Keep part of the set hidden.</b> Use about 30% to tune your prompt, and score the final pick only on the other 70%. Otherwise you have tuned the prompt to the test, the same trap as a model memorising its training text.</li>
<li><b>Choose a scorer for each kind of answer.</b> Use a program wherever you can: exact match for labels, a schema check for JSON, unit tests for code, number tolerance for sums. Use an <em>LLM judge</em> with a written rubric only for free text. Before trusting the judge, grade 30 answers yourself and check it agrees with you on at least about 9 of 10.</li>
<li><b>Shortlist 3 or 4 models</b> from the leaderboards above: one strong, expensive model as the ceiling, and two or three cheaper ones, including an open-weight model.</li>
<li><b>Run them under the same conditions.</b> Same prompt, same settings (temperature 0, or a fixed one), same examples. Run each one three times if answers vary. Record every answer, so a later change can be compared with this run.</li>
<li><b>Measure more than quality.</b> For each model record the pass rate, the cost of the whole run, the time to the first word and the slowest 5% of replies (p95), and failures such as timeouts, broken JSON or refusals of harmless requests.</li>
<li><b>Choose the smallest model that passes.</b> Put it all in one scorecard. With 100 examples, a pass rate is only accurate to about ±8 points, so treat a gap of 2 or 3 points as a tie and let cost and speed decide. If no cheap model passes, consider <em>routing</em>: the cheap model answers the easy cases, and the expensive one takes the hard ones.</li>
<li><b>Keep the test and rerun it.</b> Run it again when the provider updates the model, when a new model comes out, when you change the prompt, and on a schedule. Add every real failure you see in production as a new test case. That is how a one-off choice turns into a regression test.</li>
</ol>""" + table(
        ["Model", "Pass rate (hidden 70)", "Cost of the run", "First word", "p95 reply", "Broken output", "Decision"], [
            ["Large paid model", "93%", "₹180", "0.9 s", "3.8 s", "0", "The ceiling: no other model beats this"],
            ["Mid-size open-weight", "91%", "₹22", "0.4 s", "1.6 s", "1", "<strong>Pick</strong>: a tie on quality, an eighth of the cost, and passes the speed rule"],
            ["Small open-weight", "78%", "₹4", "0.2 s", "0.7 s", "6", "Fails the pass rule; a candidate for routing easy cases"],
        ]) + """<p style="font-size:14px;color:var(--muted)">This scorecard shows the shape of a result. The numbers are made up to illustrate it.</p>""") + sec(
        "example", "Worked example: one file, three models", """
<p>With promptfoo, the whole test fits in one file. Each test case gives the input and the checks the answer must pass. Here the label must be right, the reply must take under 2 seconds and cost under a set amount.</p>""" + code('''# promptfooconfig.yaml
description: Pick a model for support-ticket sorting
prompts:
  - "Sort this support ticket into billing, bug or other. Reply with the one word only.\\n\\nTicket: {{ticket}}"
providers:                                   # the shortlist; replace with the models you picked
  - openrouter:meta-llama/llama-3.1-8b-instruct
  - openrouter:qwen/qwen-2.5-72b-instruct
  - openrouter:google/gemma-3-27b-it
defaultTest:
  assert:
    - type: latency
      threshold: 2000                        # milliseconds
    - type: cost
      threshold: 0.0005                      # dollars per call
tests:
  - vars: { ticket: "I was charged twice this month" }
    assert: [{ type: equals, value: billing }]
  - vars: { ticket: "The export button does nothing on Safari" }
    assert: [{ type: equals, value: bug }]
  - vars: { ticket: "Do you have an office in Pune?" }
    assert: [{ type: equals, value: other }]
  # ... 50 to 200 more, from real tickets''') + code('''npx promptfoo@latest eval      # runs every case on every model
npx promptfoo@latest view      # opens a grid: rows are cases, columns are models''') + """
<p>The same test in Inspect is a short Python file. Inspect can also run a ready benchmark from inspect_evals on the same models, so your own score and a public score sit side by side.</p>""" + code('''# triage.py
from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.scorer import match
from inspect_ai.solver import generate, system_message

@task
def triage():
    return Task(
        dataset=[
            Sample(input="I was charged twice this month", target="billing"),
            Sample(input="The export button does nothing on Safari", target="bug"),
            Sample(input="Do you have an office in Pune?", target="other"),
        ],
        solver=[system_message("Sort the ticket into billing, bug or other. Reply with one word."), generate()],
        scorer=match(),
    )''') + code('''pip install inspect-ai
inspect eval triage.py --model openrouter/meta-llama/llama-3.1-8b-instruct
inspect view                   # browse every answer and score''') + """
<p>To score an open model you trained yourself on the standard benchmarks, lm-evaluation-harness takes one command:</p>""" + code('''pip install lm-eval
lm_eval --model hf --model_args pretrained=EleutherAI/pythia-160m \\
        --tasks hellaswag,arc_easy --device mps --batch_size 8''')) + sec(
        "traps", "How benchmarks mislead, and the check for each", table(
        ["Trap", "What happens", "Check"], [
            ["Contamination", "The model saw the test questions in training and scores from memory", "Prefer fresh benchmarks (LiveBench, LiveCodeBench); your own private set cannot leak"],
            ["Self-reported scores", "The seller chose the tests, the prompts and the number of tries", "Confirm on an independent leaderboard"],
            ["Different setups", "Few-shot or zero-shot, number of tries, the agent around the model: each one moves the score", "Compare only numbers from the same source and method"],
            ["Small samples", "A 3-point gap on 100 questions is noise", "Look at the error margin. With 100 cases it is about ±8 points"],
            ["Style bias", "Human votes and LLM judges favour longer, more confident answers", "Score correctness with a program where you can; check the judge against your own grades"],
            ["Judge bias", "A judge model often prefers answers from its own family", "Use a judge from a different family, or a program"],
            ["Model drift", "The same API name serves an updated model later", "Pin a dated model version and rerun your test on change"],
            ["Wrong benchmark", "A great maths score tells you little about ticket sorting", "Match the benchmark to the skill, or use your own set"],
        ]) + """
<p>Related: <a href="/learn/small-llm-from-scratch/">a language model from scratch</a>, which shows memorising against learning on one sentence, and <a href="/learn/small-llm-from-scratch/inference/">LLM inference from scratch</a>, which covers measuring time to first token and throughput.</p>""")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(wb.page(
        "Which LLM to Use: Benchmarks and Tests",
        "How to choose an LLM: famous benchmarks, leaderboards you can trust, frameworks like Inspect and promptfoo, and running your own test end to end.",
        f"{wb.SITE}{BASE}", body(), CSS))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
