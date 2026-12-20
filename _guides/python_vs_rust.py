"""Python vs Rust: where Rust belongs in an agent or data system, and the design properties behind it.

    python3 _guides/python_vs_rust.py

Facts are general engineering knowledge (ownership, no GC, Result/enum, Send/Sync, static binaries, the GIL,
PyO3). Named libraries (Polars, pydantic-core, ruff, uv, tokenizers, delta-rs, DataFusion) are real Rust-backed
projects. No benchmark numbers are given on purpose: they depend on the workload.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import sf_kit as sd  # noqa: E402
import software_factories as hub  # noqa: E402

box, t, arrow, svg, WASH, INK = sd.box, sd.t, sd.arrow, sd.svg, sd.WASH, sd.INK
URL = "https://cleandataengineering.ai/learn/python-vs-rust/"
TITLE = "Python vs Rust"
DESC = "Where Rust belongs in an agent or data system, where Python stays, and the design properties that make Rust the better choice for gates, sandboxes and hot paths."


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="sd-table"><table><tr>{h}</tr>{r}</table></div>'


def fig_split():
    n = 51
    b = t(250, 34, "Python: changes every week", 21, hand=True) + t(760, 34, "Rust: must not break, must be fast", 21, hand=True)
    b += box(n, 20, 56, 460, 300, WASH["peri"])
    items = ["Agent loop and prompts", "Tool wiring and workflows", "Evals and experiments", "Glue to models, SDKs, MCP"]
    for k, s in enumerate(items):
        y = 84 + k * 62
        b += f'<rect x="50" y="{y}" width="400" height="46" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + t(250, y + 29, s, 16)
    b += box(n, 540, 56, 440, 300, WASH["rose"])
    items = ["Guardrail and policy engine", "Tool sandbox, permission check", "Parsing, indexing, diffing", "One-binary CLI or edge agent"]
    for k, s in enumerate(items):
        y = 84 + k * 62
        b += f'<rect x="570" y="{y}" width="380" height="46" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + t(760, y + 29, s, 16)
    b += arrow(n, "M485,206 L535,206") + arrow(n, "M535,226 L485,226")
    b += t(510, 262, "port", 14, fill="#444")
    b += t(500, 392, "A narrow port between them. Either side can be swapped without touching the other.", 15, hand=True)
    return svg(n, 1000, 410, b, "Python holds the fast-changing agent code; Rust holds the gates and hot paths; a narrow port joins them")


def body():
    return f"""<main id="main" class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Python vs Rust</p>
<p class="eyebrow" style="margin-top:22px">Choosing a language by the job</p>
<h1>Python vs Rust</h1>
<p class="lede">Use <b>Python</b> for the parts that change every week. Use <b>Rust</b> for the parts that must not break, must not stall, or must ship as one small file. Most systems need both, joined by a narrow port.</p>

<figure class="sd-fig">{fig_split()}<figcaption>The split in one picture.</figcaption></figure>

<section><p class="eyebrow">Where exactly</p><h2>Where Rust should be used</h2>
{table(["Component", "Why Rust fits", "Example"], [
    ["Gates: guardrails, policy and permission checks", "A gate is the one piece that must not crash or be bypassed. Types and ownership make whole classes of mistake impossible to compile.", "Deciding whether an agent action is allowed, before it runs"],
    ["Sandboxes and tool runners", "Strict control of memory, files and processes, with no garbage-collection pauses.", "Running untrusted tool code or generated code"],
    ["Hot paths in a data system", "Native speed and real multi-core parallelism on large inputs, called from Python.", "Parsing big logs, hashing, diffing, indexing, columnar scans"],
    ["High-concurrency gateways", "Many connections at steady latency, with a small memory footprint.", "An AI gateway handling thousands of streaming calls"],
    ["Command-line tools and local agents", "One static binary, fast start, no runtime to install.", "A coding agent CLI, or an agent on an edge device"],
    ["Data engines and formats", "Engines that must be fast and safe at once.", "Polars, DataFusion and delta-rs are Rust projects used from Python"],
])}</section>

<section><p class="eyebrow">Where it stays Python</p><h2>Where Rust is the wrong choice</h2>
<ul>
<li><b>The agent loop.</b> It spends almost all its time waiting for a model or a tool, so faster code changes little.</li>
<li><b>Prompts, workflows and experiments.</b> They change constantly, and quick iteration matters more than speed.</li>
<li><b>Anything that needs the AI ecosystem first.</b> Model SDKs, eval tools, MCP libraries and notebooks arrive in Python first.</li>
<li><b>Short-lived scripts and one-off analysis.</b> Compile time and learning cost are not repaid.</li>
</ul></section>

<section><p class="eyebrow">The design reasons</p><h2>What makes Rust better, architecturally</h2>
<div class="sd-cards">
<div class="sd-card peri"><h3>Ownership</h3><p>Every value has one owner, and the compiler tracks borrows. Memory is freed without a garbage collector, and use-after-free is a compile error.</p></div>
<div class="sd-card rose"><h3>No data races</h3><p>The type system (Send and Sync) refuses to compile code that shares mutable state across threads unsafely.</p></div>
<div class="sd-card mint"><h3>Errors you cannot skip</h3><p>Failure is a value (Result), and the compiler makes you handle it. A missing case in a match on an enum is a compile error.</p></div>
<div class="sd-card butter"><h3>Predictable latency</h3><p>No garbage-collection pauses and no interpreter. A gate costs about the same every time it runs.</p></div>
<div class="sd-card lilac"><h3>True parallelism</h3><p>Python's standard build runs one thread of Python code at a time (the GIL). Rust threads run on every core.</p></div>
<div class="sd-card peri"><h3>One static binary</h3><p>Ship a single file with no interpreter, virtual environment or dependency install. Good for CLIs, containers and edge devices.</p></div>
</div>
<p style="margin-top:16px">All six come from one idea: <b>move checks from run time to compile time</b>. That is the factory's quality gate again. A gate that runs before the software ships beats a test that hopes to catch it later. See <a href="/learn/software-factories/factory-idea/">the factory idea</a>.</p></section>

<section><p class="eyebrow">The costs, plainly</p><h2>What you pay for Rust</h2>
{table(["Cost", "What it means"], [
    ["Slower iteration", "Compiling takes longer than running a script, and the borrow checker rejects code until it is right."],
    ["Learning curve", "Ownership and lifetimes take weeks to feel natural. Fewer people know Rust, so hiring is harder."],
    ["Thinner AI ecosystem", "Fewer ready-made model, eval and agent libraries than Python."],
    ["Two languages to run", "A Rust-and-Python system needs two toolchains, two sets of tests and a build step for the join."],
])}</section>

<section><p class="eyebrow">How they join</p><h2>Python on top, Rust behind a port</h2>
<p>The usual pattern is a Rust library that Python imports as a normal module, built with PyO3 and maturin. Many well-known Python tools work this way: Polars, pydantic-core, ruff, uv and Hugging Face tokenizers have Rust at the core. The Python side stays easy to change. The Rust side is small, strict and tested.</p>
<p>Keep the port narrow: a few functions with clear inputs and outputs. That follows the rule that every vendor sits behind a port, so you can start with a Python gate and replace it with a Rust one when it proves worth it.</p></section>

<section><p class="eyebrow">Decide</p><h2>Six questions before you reach for Rust</h2>
<ul class="sd-check">
<li><span class="box">✓</span><span>Did profiling show this part is the bottleneck, not the model or the network?</span></li>
<li><span class="box">✓</span><span>Is it a gate, sandbox or parser that must never fail or be bypassed?</span></li>
<li><span class="box">✓</span><span>Is its behavior stable enough that it will not be rewritten next month?</span></li>
<li><span class="box">✓</span><span>Can it sit behind a narrow port with a clear input and output?</span></li>
<li><span class="box">✓</span><span>Does the team have someone who can own and review Rust?</span></li>
<li><span class="box">✓</span><span>Does it need to ship as a single binary or run on a small device?</span></li>
</ul>
<p>Two or more yes answers is a good case for Rust. None means stay in Python.</p>
<p>Related: <a href="/learn/agent-guardrails/">agent guardrails</a>, <a href="/learn/ai-gateways/">AI gateways</a>, <a href="/learn/edge-video-ai/">edge video AI</a>, <a href="/learn/software-factories/">Software Factories</a>.</p></section>
</main>
"""


def main():
    hub.shell(TITLE, DESC, URL, body(), ROOT / "learn" / "python-vs-rust" / "index.html")


if __name__ == "__main__":
    main()
