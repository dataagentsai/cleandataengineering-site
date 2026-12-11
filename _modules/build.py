"""Training modules: /learn/modules/ and one folder per module.

    python3 _modules/build.py && python3 _site/nav.py && python3 _site/seo.py

A module follows one template (agreed 11 Dec 2026): overview, short lessons, practicals (notebooks in
github.com/dataagentsai/cde-labs that run on Databricks Free Edition or Colab), simulations (the site's
recorded simulators, with a task each), scenarios, a quiz and a capstone. Progress ticks live only in the
learner's browser (localStorage); nothing is collected. Content lives in one file per module.
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
E, SITE = wb.E, wb.SITE

spec2 = importlib.util.spec_from_file_location("stg", ROOT / "_modules" / "sources_to_gold.py")
M = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(M)

CSS = """<style>
  .crumbs { font-size:13.5px; color:var(--faint); margin:28px 0 0; } .crumbs a { color:var(--muted); }
  .lede { font-size:19px; color:var(--ink-soft); }
  .badges { display:flex; gap:8px; flex-wrap:wrap; margin:10px 0 0; }
  .badge { font-size:12.5px; font-weight:700; border:1.5px solid var(--ink); border-radius:999px; padding:1px 11px; background:#fff; }
  .badge.lv { background:var(--rose-wash); } .badge.kd { background:var(--peri-wash); }
  .route { list-style:none; padding:0; margin:14px 0; counter-reset:r; }
  .route li { display:flex; gap:12px; align-items:baseline; border-bottom:1px solid var(--rule); padding:9px 2px; }
  .route li .tick { width:22px; height:22px; flex:none; border:1.5px solid var(--ink); border-radius:50%; display:inline-flex; align-items:center; justify-content:center; font-size:13px; }
  .route li.done .tick { background:var(--mint); } .route li.done .tick::after { content:"✓"; }
  .route li .k { font-size:12px; color:var(--faint); min-width:86px; text-transform:uppercase; letter-spacing:.06em; }
  .route li a { color:var(--ink); } .route li .m { margin-left:auto; font-size:13px; color:var(--faint); white-space:nowrap; }
  .progress { font-size:15px; color:var(--ink-soft); margin:6px 0; } .btn { display:inline-block; font:inherit; font-size:15px; font-weight:700; border:1.5px solid var(--ink); border-radius:var(--wob); padding:6px 16px; background:#fff; color:var(--ink); cursor:pointer; text-decoration:none; }
  .btn.dark { background:var(--ink); color:#fff; } .btn.done { background:var(--mint); }
  .pager { display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; border-top:1px solid var(--rule); margin-top:36px; padding-top:16px; align-items:center; }
  .box { border:1.5px solid var(--ink); border-radius:var(--wob); padding:14px 20px; margin:16px 0; background:var(--w,#fff); }
  .box h3 { font-family:var(--hand); font-weight:400; font-size:24px; margin:0 0 4px; }
  .runs { display:flex; gap:10px; flex-wrap:wrap; margin:10px 0 4px; }
  details.ans { display:inline; } details.ans summary { cursor:pointer; color:var(--muted); font-size:14px; display:inline; margin-left:6px; }
  details.ans[open] { display:block; background:var(--mint-wash); border-radius:8px; padding:6px 10px; margin:6px 0; }
  .q { border-bottom:1px solid var(--rule); padding:12px 0; } .q p { margin:0 0 6px; font-weight:600; }
  .q label { display:block; margin:3px 0; cursor:pointer; } .q .why { display:none; font-size:14.5px; margin-top:6px; padding:6px 10px; border-radius:8px; }
  .q.right .why { display:block; background:var(--mint-wash); } .q.wrong .why { display:block; background:var(--rose-wash); }
  .score { font-size:18px; font-weight:700; margin:14px 0; }
</style>"""

JS = """<script>
(function(){
  var KEY = "cde-module-" + document.body.dataset.module;
  function load(){ try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch(e) { return {}; } }
  function save(s){ try { localStorage.setItem(KEY, JSON.stringify(s)); } catch(e) {} }
  window.cdeMark = function(id, on){ var s = load(); if (on) s[id] = 1; else delete s[id]; save(s); paint(); };
  function paint(){
    var s = load();
    document.querySelectorAll("[data-done-btn]").forEach(function(b){
      var on = !!s[b.dataset.doneBtn]; b.classList.toggle("done", on); b.textContent = on ? "Done ✓ (click to undo)" : "Mark as done";
    });
    var items = document.querySelectorAll(".route li[data-id]"), n = 0, next = null;
    items.forEach(function(li){ var on = !!s[li.dataset.id]; li.classList.toggle("done", on); if (on) n++; else if (!next) next = li; });
    var p = document.getElementById("progress");
    if (p && items.length) {
      p.textContent = n + " of " + items.length + " done" + (n === items.length ? ". Module complete!" : "");
      var c = document.getElementById("continue");
      if (c) { if (next) { c.href = next.querySelector("a").getAttribute("href"); c.textContent = n ? "Continue: " + next.querySelector("a").textContent : "Start the module"; } else { c.style.display = "none"; } }
    }
  }
  document.addEventListener("click", function(e){
    var b = e.target.closest("[data-done-btn]"); if (!b) return;
    var s = load(); cdeMark(b.dataset.doneBtn, !s[b.dataset.doneBtn]);
  });
  window.cdeQuiz = function(){
    var qs = document.querySelectorAll(".q"), right = 0;
    qs.forEach(function(q){ var c = q.querySelector("input:checked"); var ok = c && c.value === q.dataset.a;
      q.classList.toggle("right", !!ok); q.classList.toggle("wrong", !ok); if (ok) right++; });
    var pass = right >= 8;
    document.getElementById("score").textContent = right + " of " + qs.length + " right. " + (pass ? "Passed: quiz marked as done." : "8 or more passes. Read the explanations and try again.");
    if (pass) cdeMark("quiz", true);
  };
  paint();
})();
</script>"""


def drawing_journey():
    k = wb.kit
    if k is None:
        return ""
    b, a, t = k.box, k.arrow, k.text
    stops = [("Landing", ["files, as sent"], "bxm"), ("Bronze", ["every row,", "+ where from"], "bx"), ("Silver", ["one trusted", "row per thing"], "bx"),
             ("Gold", ["shaped for", "questions"], "bxs"), ("Dashboard", ["people decide"], "solid")]
    d = ""
    for i, (name, sub, cls) in enumerate(stops):
        x = 8 + i * 198
        d += b(x, 40, 168, 96, name, sub, cls)
        if i < len(stops) - 1:
            d += a(x + 170, 88, x + 196, 88)
    labs = ["", "Lab 1", "Lab 2", "Lab 3", ""]
    for i, lab in enumerate(labs):
        if lab:
            d += t(8 + i * 198 + 84, 166, lab, "sm", "middle")
    d += t(500, 22, "each arrow is one job with one test", "sm", "middle")
    return wb.figure(1000, 180, d, "Files land, load into bronze, become trusted silver, then gold, which feeds the dashboard. Lab 1 builds bronze, lab 2 silver, lab 3 gold.",
                     "The journey you build in this module. Lab 4 keeps every table healthy.")


DRAWINGS = dict(wb.DRAWINGS)
DRAWINGS["journey"] = drawing_journey

BASE = f"/learn/modules/{M.SLUG}/"


def route():
    """The order a learner follows: (id, kind, title, href, minutes)."""
    L = {slug: (title, mins) for slug, title, mins, _ in M.LESSONS}
    lab = {n: (t, m) for n, t, m, _ in M.LABS}
    seq = []
    def les(s): seq.append((s, "Lesson", L[s][0], BASE + s + "/", L[s][1]))
    def lb(i, n): seq.append((n, "Practical", f"Lab {i}: {lab[n][0]}", BASE + "labs/#" + n, lab[n][1]))
    les("the-journey"); les("load-exactly-once"); lb(1, "01_land_to_bronze")
    les("trustworthy-silver"); lb(2, "02_bronze_to_silver")
    les("gold-for-questions"); lb(3, "03_silver_to_gold")
    les("healthy-tables"); les("what-it-costs"); lb(4, "04_maintenance_and_cost")
    seq += [("simulations", "Simulation", "Watch it run, then break it", BASE + "simulations/", 30),
            ("scenarios", "Scenario", "Two incidents to solve", BASE + "scenarios/", 30),
            ("quiz", "Quiz", "Ten questions", BASE + "quiz/", 15),
            ("capstone", "Capstone", "Day 3: a new column and a price change", BASE + "capstone/", 90)]
    return seq


def crumbs(*parts):
    trail = '<a href="/">Home</a> › <a href="/learn/modules/">Training modules</a>'
    if parts:
        trail += f' › <a href="{BASE}">{E(M.TITLE)}</a>'
    for p in parts:
        trail += f" › {E(p)}"
    return f'<p class="crumbs">{trail}</p>'


def badges(kind, mins=None):
    m = f'<span class="badge">{mins} min</span>' if mins else ""
    return f'<div class="badges"><span class="badge lv">{M.LEVEL}</span><span class="badge kd">{kind}</span>{m}</div>'


def pager(item_id, done_id=None):
    seq = route()
    ids = [s[0] for s in seq]
    i = ids.index(item_id)
    prev = f'<a href="{seq[i-1][3]}">← {E(seq[i-1][2])}</a>' if i > 0 else f'<a href="{BASE}">← Module overview</a>'
    nxt = f'<a href="{seq[i+1][3]}">{E(seq[i+1][2])} →</a>' if i < len(seq) - 1 else f'<a href="{BASE}">Module overview →</a>'
    btn = f'<button class="btn" data-done-btn="{done_id or item_id}">Mark as done</button>' if done_id is not False else ""
    return f'<div class="pager"><span>{prev}</span>{btn}<span>{nxt}</span></div>'


def write(rel, title, desc, body):
    url = SITE + rel
    html = wb.page(title, desc, url, body, CSS + wb.kit_css())
    html = html.replace("<body>", f'<body data-module="{M.SLUG}">', 1).replace("</body>", JS + "</body>", 1)
    out = ROOT / rel.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return rel


def md(src):
    h = wb.markdown(src.strip(), DRAWINGS)
    head, sep, tail = h.partition("<h2>Check yourself</h2>")
    if sep:
        tail = re.sub(r"\s*<em>((?:(?!<em>).)*?)</em></li>", r' <details class="ans"><summary>Show answer</summary>\1</details></li>', tail)
    return head + sep + tail


def overview():
    seq = route()
    rows = "".join(f'<li data-id="{i}"><span class="tick"></span><span class="k">{k}</span><a href="{h}">{E(t)}</a><span class="m">{m} min</span></li>'
                   for i, k, t, h, m in seq)
    outs = "".join(f"<li>{E(o)}</li>" for o in M.OUTCOMES)
    body = crumbs() + f"""
<p class="eyebrow" style="margin-top:22px">Training module · free</p>
<h1>{E(M.TITLE)}</h1>
{badges("Module")}
<p class="lede">{E(M.SUMMARY)}</p>
{DRAWINGS['journey']()}
<div class="box" style="--w:var(--butter-wash)"><h3>Who it's for</h3><p>{wb.inline(M.FOR_WHOM)}</p></div>
<h2>You'll be able to</h2><ul>{outs}</ul>
<h2>Your route</h2>
<p>Six short lessons, four practicals that run free on Databricks or Google Colab, four simulations, two incidents to solve, a quiz and a capstone. {M.HOURS[0].upper() + M.HOURS[1:]} in total. Do it in order, or jump to what you need.</p>
<p class="progress" id="progress"></p>
<p><a class="btn dark" id="continue" href="{seq[0][3]}">Start the module</a></p>
<ol class="route">{rows}</ol>
<p style="font-size:14px;color:var(--faint)">Your ticks are saved only in this browser. Nothing is sent anywhere, and there's no sign-up.</p>
"""
    return write(BASE, M.TITLE, M.SUMMARY, body)


def lessons():
    out = []
    for n, (slug, title, mins, src) in enumerate(M.LESSONS, 1):
        body = crumbs(f"Lesson {n}") + f"""
<article>
<p class="eyebrow" style="margin-top:22px">Lesson {n} of {len(M.LESSONS)}</p>
<h1>{E(title)}</h1>
{badges("Lesson", mins)}
{md(src)}
{pager(slug)}
</article>"""
        out.append(write(BASE + slug + "/", f"{title} · {M.TITLE}", f"Lesson {n} of the free module {M.TITLE}.", body))
    return out


def labs():
    cards = ""
    for i, (nb, title, mins, what) in enumerate(M.LABS, 1):
        colab = f"https://colab.research.google.com/github/dataagentsai/cde-labs/blob/main/labs/{nb}.ipynb"
        gh = f"{M.LABS_REPO}/blob/main/labs/{nb}.ipynb"
        cards += f"""<div class="box" id="{nb}"><h3>Lab {i}: {E(title)}</h3>
<p class="badges" style="margin:0 0 6px"><span class="badge">{mins} min</span></p><p>{E(what)}</p>
<div class="runs"><a class="btn dark" href="{colab}">Open in Colab</a><a class="btn" href="#databricks">Run on Databricks Free Edition</a><a class="btn" href="{gh}">View on GitHub</a>
<button class="btn" data-done-btn="{nb}">Mark as done</button></div></div>"""
    body = crumbs("Practicals") + f"""
<p class="eyebrow" style="margin-top:22px">Practicals</p>
<h1>Four labs, one pipeline</h1>
{badges("Practical")}
<p class="lede">Each lab is a notebook with a small, messy dataset and <b>check cells that print PASSED or TRY AGAIN</b>, so you know when you've got it right. Labs build on each other, but each one can start cold: if an earlier lab's tables are missing, it rebuilds them.</p>
{cards}
<h2 id="databricks">Run on Databricks Free Edition</h2>
<ol><li>Sign up free at <a href="https://www.databricks.com/learn/free-edition">databricks.com/learn/free-edition</a>.</li>
<li>In your workspace: <b>Workspace → Create → Git folder</b>, then paste <code>{M.LABS_REPO}</code>.</li>
<li>Open a notebook in <code>labs/</code>, attach <b>serverless</b> compute, and choose <b>Run all</b>.</li></ol>
<p>Tables go to <code>workspace.cde_labs</code> and files to the volume <code>/Volumes/workspace/cde_labs/files</code>. Free Edition is for learning, has usage limits and runs serverless only, which is all these labs need.</p>
<h2>Run on Google Colab</h2>
<p>Click <b>Open in Colab</b>. The first cell installs Spark 3.5 and Delta 3.2, which takes about a minute. Lab 1 uses Spark's file stream there instead of Auto Loader, which only runs on Databricks. The idea and the checks are the same.</p>
{pager("01_land_to_bronze", done_id=False)}"""
    return write(BASE + "labs/", f"Practicals · {M.TITLE}", "Four free notebooks: bronze, silver, gold and table maintenance, on Databricks Free Edition or Colab.", body)


def simulations():
    items = "".join(f'<div class="box"><h3><a href="{h}">{E(t)}</a></h3><p><b>Try this:</b> {E(task)}</p></div>' for h, t, task in M.SIMULATIONS)
    body = crumbs("Simulations") + f"""
<p class="eyebrow" style="margin-top:22px">Simulations</p>
<h1>Watch it run, then break it</h1>
{badges("Simulation", 30)}
<p class="lede">These simulators replay <b>real recorded runs</b> of Spark and Delta, step by step, so you can watch what happens inside without paying for a cluster. Each has one task for this module.</p>
{items}
{pager("simulations")}"""
    return write(BASE + "simulations/", f"Simulations · {M.TITLE}", "Recorded Spark and Delta runs to watch and break, with a task each.", body)


def scenarios():
    s = ""
    for sid, title, story, qs, answer in M.SCENARIOS:
        ql = "".join(f"<li>{E(q)}</li>" for q in qs)
        s += f"""<section class="box" id="{sid}"><h3>{E(title)}</h3><p>{E(story)}</p><ol>{ql}</ol>
<p style="font-size:14.5px;color:var(--muted)">Write your answers down first, then compare.</p>
<details><summary class="btn">Show a strong answer</summary><div style="margin-top:10px">{wb.markdown(answer, {})}</div></details></section>"""
    body = crumbs("Scenarios") + f"""
<p class="eyebrow" style="margin-top:22px">Scenarios</p>
<h1>Two incidents to solve</h1>
{badges("Scenario", 30)}
<p class="lede">Real teams meet these every month. Use what you built in the labs to reason through them.</p>
{s}
{pager("scenarios")}"""
    return write(BASE + "scenarios/", f"Scenarios · {M.TITLE}", "Two production incidents to solve: doubled revenue and a slowing MERGE.", body)


def quiz():
    qs = ""
    for n, (q, opts, ans, why) in enumerate(M.QUIZ):
        o = "".join(f'<label><input type="radio" name="q{n}" value="{i}"> {E(t)}</label>' for i, t in enumerate(opts))
        qs += f'<div class="q" data-a="{ans}"><p>{n+1}. {E(q)}</p>{o}<div class="why">{E(why)}</div></div>'
    body = crumbs("Quiz") + f"""
<p class="eyebrow" style="margin-top:22px">Quiz</p>
<h1>Ten questions</h1>
{badges("Quiz", 15)}
<p class="lede">Eight or more right marks the quiz as done. Every answer comes with its reason.</p>
{qs}
<p><button class="btn dark" onclick="cdeQuiz()">Check my answers</button></p>
<p class="score" id="score"></p>
{pager("quiz", done_id=False)}"""
    return write(BASE + "quiz/", f"Quiz · {M.TITLE}", "Ten questions on ingestion, silver, gold, Delta maintenance and cost.", body)


def capstone():
    body = crumbs("Capstone") + f"""
<article>
<p class="eyebrow" style="margin-top:22px">Capstone</p>
<h1>Day 3: a new column and a price change</h1>
{badges("Capstone", 90)}
{wb.markdown(M.CAPSTONE.strip(), {})}
{pager("capstone")}
</article>"""
    return write(BASE + "capstone/", f"Capstone · {M.TITLE}", "Extend the pipeline with schema evolution and SCD type 2 prices.", body)


def hub():
    seq = route()
    body = crumbs() + f"""
<p class="eyebrow" style="margin-top:22px">Learn by doing · free</p>
<h1>Training modules</h1>
<p class="lede">Each module is a complete short course: lessons, practicals you run free on Databricks or Google Colab, simulations, incidents to solve, a quiz and a capstone. No sign-up; your progress stays in your browser.</p>
<div class="box" style="--w:var(--rose-wash)"><h3><a href="{BASE}">{E(M.TITLE)}</a></h3>
{badges("Module")}<p style="margin-top:8px">{E(M.SUMMARY)}</p>
<p style="font-size:14.5px;color:var(--muted)">{len(M.LESSONS)} lessons · {len(M.LABS)} practicals · {len(M.SIMULATIONS)} simulations · {len(M.SCENARIOS)} scenarios · quiz · capstone · {M.HOURS}</p>
<p><a class="btn dark" href="{BASE}">Open the module</a></p></div>
<h2>Coming next</h2>
<ul><li><b>Newcomer:</b> Data engineering from zero, with labs that run in your browser and need no sign-up</li>
<li><b>Mid-level:</b> Spark performance, measured</li>
<li><b>Senior:</b> Designing and costing a data platform</li></ul>"""
    return write("/learn/modules/", "Training modules", "Free training modules with lessons, practicals on Databricks or Colab, simulations, scenarios and quizzes.", body)


if __name__ == "__main__":
    pages = [hub(), overview(), *lessons(), labs(), simulations(), scenarios(), quiz(), capstone()]
    for p in pages:
        print("wrote", p)
