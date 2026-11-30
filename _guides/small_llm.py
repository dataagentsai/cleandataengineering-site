"""A small language model from scratch, start to finish. Writes /learn/small-llm-from-scratch/.

    python3 _guides/small_llm.py [~/LearnLLMStack/1-own-model]

Two pages and three downloads:
  /learn/small-llm-from-scratch/             the explainer and the project details
  /learn/small-llm-from-scratch/walkthrough/ 14 screens, one step at a time
  /learn/small-llm-from-scratch/inference/   serving the toy, with a zip of toy/inference
  one_sentence_llm.py, bigram.py, get_tinystories.py   copied unchanged from the model repo

The model code and the walkthrough come from the LearnLLMStack repo (private), so this page is the
public copy. Numbers on the overview were checked against a fresh run on 1 Dec 2026; if the code
changes, rebuild walkthrough.html there first, then re-run this.
"""
import html
import importlib.util
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "~/LearnLLMStack/1-own-model").expanduser()
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
E = html.escape
BASE = "/learn/small-llm-from-scratch/"
OUT = ROOT / BASE.strip("/")
FILES = ["toy/one_sentence_llm.py", "step1_count/bigram.py", "get_tinystories.py"]
CORPUS = "the cat sat on the mat and the cat was happy."

CSS = """<style>
  .crumbs { font-size:14px; color:var(--muted); margin-top:26px; }
  .corpus { font-family:var(--mono); font-size:clamp(15px,2.6vw,21px); background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:16px 20px; text-align:center; }
  .strip { display:grid; grid-template-columns:repeat(auto-fit,minmax(120px,1fr)); gap:10px; margin:20px 0; }
  .strip a { border:var(--line); border-radius:var(--wob); padding:10px 12px; text-decoration:none; color:var(--ink); background:var(--peri-wash); font-size:13.5px; line-height:1.4; }
  .strip a b { display:block; font-family:var(--hand); font-weight:400; font-size:21px; }
  .big-cta { display:inline-block; border:var(--line); border-radius:999px; background:var(--peri); color:var(--ink); font-weight:700; padding:8px 20px; text-decoration:none; margin:4px 10px 4px 0; }
  .big-cta.alt { background:#fff; }
  section.s { margin-top:34px; padding-top:30px; }
  pre.code { background:var(--surface-2); border:1px solid var(--rule-firm); border-radius:10px; padding:12px 14px; overflow-x:auto; font:13px/1.55 var(--mono); }
  .tw { overflow-x:auto; margin:10px 0 18px; }
  .tw table { border-collapse:collapse; width:100%; font-size:15px; }
  .tw th, .tw td { border-bottom:1px solid var(--rule-firm); padding:8px 10px; text-align:left; vertical-align:top; }
  .tw th { background:var(--surface-2); }
  .note { background:var(--mint-wash); border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:18px 0; }
  .note p { margin:4px 0; }
</style>"""


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><tr>{th}</tr>{tr}</table></div>'


def code(text):
    return f'<pre class="code">{E(text.strip(chr(10)))}</pre>'


def cut(src, start, end):
    """The lines of src from the first `start` up to (not including) `end`. Fails loudly if either moved."""
    a = src.index(start)
    return src[a:src.index(end, a)].rstrip()


def overview():
    toy = (SRC / "toy/one_sentence_llm.py").read_text()
    stages = [("text", "1 · Text", "one sentence, 45 characters"),
              ("tokens", "2 · Tokenizer", "12 glue rules, 268 pieces"),
              ("lessons", "3 · Lessons", "22 guess-the-next questions"),
              ("model", "4 · Model", "a transformer, 22,080 numbers"),
              ("training", "5 · Training", "300 rounds, loss 5.60 → 0.01"),
              ("writing", "6 · Writing", "pick, append, repeat"),
              ("test", "7 · Test", "memorised, not learned")]
    strip = "".join(f'<a href="#{i}"><b>{t}</b>{d}</a>' for i, t, d in stages)

    def sec(i, title, body):
        return f'<section class="s" id="{i}"><h2>{title}</h2>{body}</section>'

    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Small model from scratch</p>
<div class="hero" style="padding-top:20px">
<h1>A language model from scratch, on one sentence</h1>
<p class="thesis">Every part of a language model, built and run from start to finish on the smallest corpus there can be. It is small enough to read in one sitting, and it trains in a few seconds on a laptop.</p>
</div>
<p class="corpus">{E(CORPUS)}</p>
<p>That line is the whole training text. The model has the same kinds of parts as a large one: a tokenizer, a transformer, a training loop and a writing loop. Only the sizes differ.</p>
<p><a class="big-cta" href="{BASE}walkthrough/">Walk through it in 14 steps</a><a class="big-cta alt" href="{BASE}inference/">Then serve it: inference</a><a class="big-cta alt" href="#run">Run it yourself</a></p>
<div class="strip">{strip}</div>
""" + sec("text", "1 · The text", f"""
<p>A model learns only from the text it is given. Here that is {len(CORPUS)} characters. With so little, you can check every number by eye, and you can see exactly where the model's knowledge ends.</p>""") + sec(
        "tokens", "2 · The tokenizer: cut the text into pieces", """
<p>The model reads numbers, not letters. We start with the 256 possible bytes, then repeatedly find the pair of neighbours that appears most often and glue it into a new piece. This method is called byte-pair encoding. Twelve rounds give 12 new pieces, so the code book has 268 entries.</p>""" + table(
            ["Rule", "Glues", "Into", "Seen"],
            [["1", "<code>a</code> + <code>t</code>", "<code>at</code>", "4 times"],
             ["2", "<code>t</code> + <code>h</code>", "<code>th</code>", "3 times"],
             ["3", "<code>th</code> + <code>e</code>", "<code>the</code>", "3 times"],
             ["4 and 5", "<code>␣</code> + <code>c</code>, then + <code>at</code>", "<code>␣cat</code>", "2 times"]]) + """
<p>The sentence becomes 23 pieces: <code>the | ␣cat | ␣sat | ␣on | ␣the | ␣mat | ␣ | a | n | d | …</code> The sign ␣ stands for a space.</p>""") + sec(
        "lessons", "3 · The lessons: the text is its own answer key", """
<p>At every position the model sees the pieces so far and has to guess the next one. After <code>the</code> it should say <code>␣cat</code>. After <code>the cat</code> it should say <code>␣sat</code>. Twenty-three pieces give 22 such lessons. Nobody labels anything.</p>""") + sec(
        "model", "4 · The model: a very small transformer", """
<p>Each piece is looked up in a table to get 32 numbers, and its position adds 32 more. One <strong>block</strong> follows. In it, <em>attention</em> lets each piece look back at the earlier ones, and a small <em>feed-forward</em> layer then works on each piece by itself. At the end, the model gives a score to each of the 268 pieces.</p>""" + table(
            ["Setting", "Value"],
            [["Vocabulary", "268 pieces"], ["Numbers per piece (width)", "32"], ["Attention heads", "2"], ["Blocks", "1"],
             ["Longest input", "23 pieces"], ["Parameters (numbers the model can change)", "22,080"]])
        + code(cut(toy, "class Block", "model = TinyGPT()"))) + sec(
        "training", "5 · Training: guess, score, nudge", """
<p>The score is the <strong>loss</strong>: how surprised the model was by the right answer. Lower is better. Each round runs all 22 lessons, measures the loss, and nudges every one of the 22,080 numbers slightly in the direction that lowers it.</p>""" + code(
            cut(toy, "opt = torch.optim.AdamW", "# ------------------------------------------------------------- 6.")) + table(
            ["Round", "Loss", "What it writes after “the”"],
            [["0", "5.60", "random bytes"],
             ["25", "2.28", "<code>the cat sat on the  a d the cat was happy.</code>"],
             ["50", "0.59", "<code>the cat sat on the mat and the cat was happy.</code>"],
             ["300", "0.01", "<code>the cat sat on the mat and the cat was happy.</code>"]]) + """
<div class="note"><p><strong>The check that caught a bug.</strong> A model that knows nothing should give each of the 268 pieces an equal chance, so its first loss should be close to ln(268) = 5.59. An early version started at 19.8. The cause was PyTorch's default starting numbers for the lookup tables, which are far too large. Starting them small, as GPT-2 does, brought the first loss to 5.60. Compare the first loss with ln(vocabulary size) in any model you train.</p></div>""") + sec(
        "writing", "6 · Writing: the same model in a loop", """
<p>Give the model a start, take the next piece it rates highest, add it to the text, and run it again. This loop is what a serving engine does for a large model too. Here we always take the top choice; real systems usually sample, so answers vary.</p>""" + code(
            cut(toy, "@torch.no_grad()", "def loss_now"))) + sec(
        "test", "7 · The test: what did it learn?", table(
            ["Start given", "What the model writes", "Verdict"],
            [["<code>the</code>", "<code>the cat sat on the mat an</code>", "correct"],
             ["<code>the cat</code>", "<code>the cat sat on the mat and</code>", "correct"],
             ["<code>the mat</code>", "<code>the mat waddd the the</code>", "breaks down"],
             ["<code>the dog</code>", "<code>the dog cat cat sat on the the mat</code>", "nonsense: it never saw “dog”"]]) + """
<p>The model has <strong>memorised</strong> one sentence. It has not learned English. A near-zero loss on the training text says nothing about new text, which is why real projects keep some text aside and score the model only on that.</p>""") + sec(
        "next", "What came next: a score on text the model never saw", """
<p>The next model is simpler but is tested honestly. It is a <strong>bigram model</strong>: for each character, count which character came after it. It uses the validation file of <a href="https://huggingface.co/datasets/roneneldan/TinyStories">TinyStories</a> (a public set of short children's stories, about 22 MB). It counts the first 90% and is scored on the last 10%.</p>""" + table(
            ["Model", "Loss (lower is better)"],
            [["Pure guessing, ln(88) for 88 characters", "4.477"], ["Bigram, on text it counted", "2.282"],
             ["<strong>Bigram, on held-out text</strong>", "<strong>2.283</strong>, the number every later model must beat"]]) + """
<p>The two scores are almost equal because a table of 88 × 88 counts is too small to memorise 20 million characters. It writes things like <code>Ont Surilked henyoom'm he!</code>: believable letters and word lengths, no meaning. Its memory is one character.</p>""") + sec(
        "project", "Project details", table(
            ["Part", "State", "What it is"],
            [["One-sentence model", "done, start to finish", "tokenizer, transformer, training, writing and tests in one file"],
             ["14-step walkthrough", "done", f'<a href="{BASE}walkthrough/">one screen per step</a>, with numbers from a real run'],
             ["Step 1 of the larger model: count", "done", "bigram on TinyStories, held-out loss 2.283"],
             ["Step 2: tokenizer", "not started", "byte-pair encoding, about 4,096 pieces"],
             ["Step 3: transformer", "not started", "6 blocks, width 384, about 12 million parameters"],
             ["Step 4: check", "not started", "load GPT-2's published weights into this code and match its output"],
             ["Step 5: pretrain", "not started", "train from random weights on a laptop GPU"],
             ["Step 6: chat tuning", "not started", "teach it to answer and stop"],
             ["Step 7: tool calls", "not started", "teach it to ask for a tool"]]) + f"""
<p>This is the first layer of <a href="/projects/learn-llm-stack/">LearnLLMStack</a>, which builds a small version of every layer between an agent's question and a model's reply.</p>""") + sec(
        "run", "Run it yourself", f"""
<p>The one-sentence model needs Python and PyTorch. On a recent laptop it takes a few seconds and about 300 MB of memory.</p>
{code("pip install torch" + chr(10) + "python one_sentence_llm.py")}
<p>The bigram model needs only Python. Put the two files in this layout, because the script looks for the data one folder up:</p>
{code('''own-model/
  get_tinystories.py        # run first: downloads about 22 MB into own-model/data/
  step1_count/bigram.py     # then: python step1_count/bigram.py   (about 8 seconds)''')}
<p><a class="big-cta" href="{BASE}one_sentence_llm.py" download>one_sentence_llm.py</a><a class="big-cta alt" href="{BASE}bigram.py" download>bigram.py</a><a class="big-cta alt" href="{BASE}get_tinystories.py" download>get_tinystories.py</a></p>
<p><strong>Try this:</strong> add a second sentence about a dog, change nothing else, and run it again. Watch what happens to the loss and to the “the dog” prompt.</p>""")
    return wb.page("A Language Model from Scratch on One Sentence",
                   "Build and train a tiny language model from start to finish on one sentence: tokenizer, transformer, training, writing and tests, with real code and numbers.",
                   f"{wb.SITE}{BASE}", body, CSS)


def inference():
    rows = lambda head, *r: table(head, [list(x) for x in r])

    def sec(title, body):
        return f'<section class="s"><h2>{title}</h2>{body}</section>'
    eng = (SRC / "toy/inference/engine.py").read_text()
    mod = (SRC / "toy/inference/model.py").read_text()
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">Small model from scratch</a> › Inference</p>
<div class="hero" style="padding-top:20px"><h1>Serving the tiny model</h1>
<p class="thesis">Training makes the model. Inference is running it. Here the one-sentence model is saved, loaded, sampled, cached, batched, served over HTTP, squeezed into fewer bits and timed.</p></div>
<div class="note"><p><strong>Two networks.</strong> Behaviour is shown on the trained toy (22,112 parameters: one end marker more than on the <a href="{BASE}">first page</a>). The toy is too small to time, so speed uses the same code with a larger network and random weights (width 256, 4 blocks). It writes nonsense but costs the same to run. Measured on an Apple M2 laptop; treat speeds as rough.</p></div>
""" + sec("1 · Save and load", "<p>Training and inference become separate programs. The model file holds three things: the shape, the tokenizer rules and the weights.</p>" + code(cut(mod, "def save(path", "def untrained"))
    ) + sec("2 · Sampling", "<p><strong>Temperature</strong> controls how adventurous the choice is. <strong>Top-p</strong> throws away the unlikely tail before choosing. Chances for the token after “the cat”:</p>"
        + rows(["Temperature", "Chance of “␣sat”", "Tokens kept by top-p 0.9"], ["0.5", "100%", "1 of 269"], ["1.0", "98.9%", "1 of 269"], ["3.0", "13.0%", "232 of 269"], ["8.0", "1.5%", "241 of 269"])
        + "<p>At temperature 2 the toy writes broken text. At temperature 2 with top-p 0.5 it is nearly correct again.</p>" + code(cut(eng, "def chances", "def pick"))
    ) + sec("3 · Knowing when to stop", "<p>One extra lesson teaches the model to produce an end marker after the full stop. A reply then reports why it ended: <code>stop</code> (the model finished) or <code>length</code> (it ran out of room). Given “the dog”, which it never saw, the toy never finds its end.</p>"
    ) + sec("4 · KV cache: do not redo old work", "<p>Without a cache, every new token pushes the whole text through the model again: 276 positions for our sentence. With it, each position goes through once: 23. The cost is memory.</p>"
        + rows(["New tokens", "Cache off (tokens/s)", "Cache on (tokens/s)", "Speed-up", "Cache memory"], ["50", "~350", "~1,240", "3.5×", "400 KB"], ["200", "~210", "~1,080", "5×", "1.6 MB"], ["500", "~104", "~940", "9×", "4 MB"])
    ) + sec("5 · Batching and a server", "<p>A server accepts requests over HTTP, streams tokens back and lets several requests share each pass through the model. Sixteen users at once:</p>"
        + rows(["Server", "Median wait for first token", "Total tokens/s"], ["One request at a time", "~290 ms", "~1,090"], ["Batches of up to 16", "70 to 160 ms", "~1,900 to 2,400"])
        + "<p>With one or four users, batching gave no gain. This is simple static batching: a newcomer waits for the running batch to finish.</p>" + code(cut(eng, "@torch.inference_mode()\ndef generate_batch", "def main"))
    ) + sec("Watching it: metrics", "<p>The server also answers <code>GET /metrics</code> in the text format that Prometheus, a common open source monitoring tool, reads. A <em>counter</em> only goes up, a <em>gauge</em> goes up and down, and a <em>histogram</em> counts how many requests finished within each time limit.</p>"
        + rows(["Metric", "Kind", "Tells you"], ["Requests, by status", "counter", "traffic and errors"], ["Tokens read and written", "counter", "load, and tokens per second as a rate"], ["Queue length and requests running", "gauge", "whether the server is keeping up"], ["Time to first token and full request time", "histogram", "how long users wait"])
        + code("python server.py --max-batch 8" + chr(10) + "curl -s localhost:8000/metrics")
    ) + sec("6 · Fewer bits per weight", rows(["Bits", "Size of weights", "Loss", "Writes the sentence?"], ["32", "86.4 KB", "0.008", "yes"], ["16", "44.1 KB", "0.008", "yes"], ["8", "23.0 KB", "0.008", "yes"], ["4", "12.5 KB", "0.015", "yes"], ["3", "9.8 KB", "0.311", "no"], ["2", "7.2 KB", "3.115", "no"])
        + "<p>This saves storage only; the maths still runs in 32 bits. Recalling one memorised sentence is an easy test.</p>"
    ) + sec("7 · Where the time goes", rows(["Work", "CPU", "Mac GPU"], ["Reading a 256-token prompt, per token", "0.037 ms", "0.023 ms"], ["Writing one token", "~1.35 ms", "~3.3 to 3.9 ms"])
        + "<p>Attention takes the largest share. For one user and one token the GPU is slower, because the work is too small to repay the cost of sending it there.</p>"
    ) + sec("What a real serving system adds", "<p>Continuous batching, careful management of cache memory, reuse of shared prompt beginnings, faster attention code, several GPUs, and around all of it: access keys, rate limits and safety checks. None of these is here yet.</p>"
    ) + sec("Run it", f"""{code("pip install torch" + chr(10) + "python train.py" + chr(10) + "python engine.py" + chr(10) + "python -m unittest -v test_inference.py")}
<p><a class="big-cta" href="{BASE}toy-inference.zip" download>Download all the files (zip)</a></p>""")
    return wb.page("LLM Inference from Scratch",
                   "Run a tiny language model: save and load, temperature and top-p, KV cache, batching, an HTTP server, quantization and profiling, with measured results.",
                   f"{wb.SITE}{BASE}inference/", body, CSS)


def walkthrough():
    src = (SRC / "toy/walkthrough.html").read_text()
    css = src[src.index("*{box-sizing"):src.index("</style>")]
    steps = src[src.index('<nav class="dots"'):src.index('<div class="nav"><div>')].rstrip()
    assert steps.endswith("</div>")
    steps = steps[:-6]  # closes the source page's .wrap
    script = src[src.index("<script>"):src.index("</script>") + 9]
    defs = re.search(r'<svg width="0" height="0".*?</svg>', src, re.S).group(0)

    # Sections and nav carry site-wide styles, so use plain divs.
    steps = re.sub(r"<(/?)(section|nav)\b", r"<\1div", steps)
    for old, new in [("<th>Our real model</th>", "<th>Next model (planned, not built)</th>"),
                     ("the main plan", "the full plan"),
                     ("our real model will have 6", "the planned larger model will have 6"),
                     ("Every step you just saw is exactly what the real model does. Only the sizes change.",
                      "A larger model goes through the same steps. Mostly the sizes change.")]:
        assert old in steps, old
        steps = steps.replace(old, new)

    # Scope the source page's rules under .owl so they don't touch the site header, menu or footer.
    css = re.sub(r"body\{[^}]*\}\n|\.wrap\{[^}]*\}\n|header[^{\n]*\{[^}]*\}\n?|\.nav[^{\n]*\{[^}]*\}\n", "", css)

    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

    def scope(m):
        sels = ",".join(".owl " + s.strip() for s in m.group(2).split(","))
        return f"{m.group(1)}{sels}{{"
    css = re.sub(r"(^|[{}]\s*)([^@{}\s][^{}]*?)\{", scope, css, flags=re.M)
    css = css.replace("var(--line)", "var(--wline)")
    own = """.owl{--bg:#FFFFFF;--wline:#D4DAE5;--m:#3B4F8F;--m-soft:#F1F4FB;--bad:#C13333;--bar:#C7D2EE;--display:var(--hand);--body:var(--sans);padding-bottom:30px}
.owl .step{margin:0;border:0;grid-template-columns:minmax(0,1fr)}
.owl .nav{display:flex;justify-content:space-between;align-items:center;gap:10px;position:sticky;bottom:0;background:#fff;border-top:1px solid var(--wline);padding:10px 0;margin-top:18px}
.owl .nav button{font:700 15px var(--sans);padding:9px 18px;border-radius:999px;border:1.5px solid var(--m);background:#fff;color:var(--m);cursor:pointer}
.owl .nav button.primary{background:var(--m);color:#fff}
.owl .nav button:disabled{opacity:.35;cursor:default}
.owl .where{font:13px var(--mono);color:var(--muted);text-align:center}
.corpus{font-family:var(--mono);background:var(--butter-wash);border-radius:6px;padding:2px 8px;overflow-wrap:anywhere}
"""
    body = f"""<p style="font-size:14px;margin-top:26px"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">Small model from scratch</a> › 14 steps</p>
<h1 style="margin-top:14px">Building a language model from one sentence</h1>
<p>The whole training text is <span class="corpus">{E(CORPUS)}</span>. Fourteen steps, one at a time; use the buttons or the arrow keys. The numbers come from a real run of <a href="{BASE}one_sentence_llm.py">one_sentence_llm.py</a>. <a href="{BASE}">Overview and code</a>.</p>
{defs}
<div class="owl">
{steps}
<div class="nav"><button id="prev">← Back</button><span class="where" id="where"></span><button id="next" class="primary">Next →</button></div>
</div>
{script}"""
    return wb.page("Build an LLM from One Sentence, in 14 Steps",
                   "A step-by-step visual walkthrough of a tiny language model trained on one sentence: bytes, tokenizer, embeddings, attention, loss, training and generation.",
                   f"{wb.SITE}{BASE}walkthrough/", body, f"<style>{own}{css}</style>")


def main():
    (OUT / "walkthrough").mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(overview())
    (OUT / "walkthrough" / "index.html").write_text(walkthrough())
    (OUT / "inference").mkdir(exist_ok=True)
    (OUT / "inference" / "index.html").write_text(inference())
    with zipfile.ZipFile(OUT / "toy-inference.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted((SRC / "toy/inference").glob("*")):
            if f.suffix in (".py", ".md"):     # fixed date, so an unchanged file gives an unchanged zip
                z.writestr(zipfile.ZipInfo(f"toy-inference/{f.name}", (2026, 12, 1, 0, 0, 0)), f.read_text())
    for f in FILES:
        shutil.copyfile(SRC / f, OUT / Path(f).name)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
