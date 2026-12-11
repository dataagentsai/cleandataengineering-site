"""Training modules: /learn/modules/ and one folder per module.

    python3 _modules/build.py && python3 _site/nav.py && python3 _site/seo.py

A module follows one template (agreed 11 Dec 2026): overview, short lessons, practicals (notebooks in
github.com/dataagentsai/cde-labs that run on Databricks Free Edition or Colab), simulations (the site's
recorded simulators, with a task each), scenarios, a quiz and a capstone. Progress ticks live only in the
learner's browser (localStorage); nothing is collected. Content lives in one file per module.

Browser labs (LAB_STYLE "browser") run SQL in the page with DuckDB-WASM (_modules/sqlplay.js, copied to
/learn/modules/sqlplay.js). Check their answers first with: python3 _modules/check_from_zero.py
Then open any lab with ?selftest in Chrome: the page runs every solution and prints SELFTEST OK or FAILED.
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
E, SITE = wb.E, wb.SITE

MODULE_FILES = ["data_systems_evolved", "from_zero", "python_for_data", "sources_to_gold", "spark_performance", "platform_design_cost"]          # hub order: newcomer first


def load(name):
    sp = importlib.util.spec_from_file_location(name, ROOT / "_modules" / f"{name}.py")
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


MODULES = [load(n) for n in MODULE_FILES]
M = MODULES[0]        # the module being built; set by use()
BASE = ""


def use(mod):
    global M, BASE
    M, BASE = mod, f"/learn/modules/{mod.SLUG}/"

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


def drawing_oltp_olap():
    k = wb.kit
    if k is None:
        return ""
    b, a, t = k.box, k.arrow, k.text
    d = b(10, 30, 270, 150, "OLTP", ["runs the business", "one order at a time", "answers in milliseconds", "tills, bookings, payments"], "bxm")
    d += b(720, 30, 270, 150, "OLAP", ["asks about the past", "millions of rows at once", "totals, trends, comparisons", "reports, dashboards"], "bxs")
    d += a(284, 105, 716, 105)
    d += t(500, 82, "copy it out, clean it, keep the history", "sm", "middle")
    d += t(145, 205, "many small reads and writes", "sm", "middle")
    d += t(855, 205, "few big reads, almost no writes", "sm", "middle")
    return wb.figure(1000, 225, d, "Two boxes: OLTP on the left runs the business with many small reads and writes; OLAP on the right answers questions over history with a few big reads. An arrow shows data copied from one to the other.",
                     "Two different jobs. Data is born in OLTP and answers are built in OLAP.")


def drawing_evolution():
    k = wb.kit
    if k is None:
        return ""
    b, a, t = k.box, k.arrow, k.text
    eras = [("Data warehouse", "1990s", ["clean, modelled,", "trusted reports"], ["rigid, costly,", "tables only"], "bxm"),
            ("Big data lake", "2000s to 2010s", ["cheap files for", "anything at all"], ["no guarantees,", "the swamp"], "bx"),
            ("Cloud warehouse", "2010s", ["storage and compute", "scale apart"], ["own format, weak", "for ML and streams"], "bx"),
            ("Lakehouse", "2019 onward", ["open tables with", "warehouse reliability"], ["newer skills,", "cost discipline"], "bxs")]
    d = ""
    for i, (n, yr, solved, left, cls) in enumerate(eras):
        x = 6 + i * 250
        d += t(x + 100, 24, yr, "sm", "middle")
        d += b(x, 36, 200, 92, n, solved, cls)
        d += t(x + 100, 160, "left behind:", "sm", "middle")
        d += t(x + 100, 182, left[0], "sm", "middle")
        d += t(x + 100, 202, left[1], "sm", "middle")
        if i < 3:
            d += a(x + 204, 82, x + 246, 82)
    return wb.figure(1000, 220, d, "Four boxes in a row, with their era: data warehouse in the 1990s, big data lake in the 2000s and 2010s, cloud warehouse in the 2010s and lakehouse from 2019. Under each is the problem it left behind.",
                     "Each step solved the last step's biggest problem, and left one of its own.")


def drawing_lakehouse_flow():
    k = wb.kit
    if k is None:
        return ""
    b, a, t = k.box, k.arrow, k.text
    steps = [("Sources", ["shop till, apps,", "files, events"], "bxm"), ("Ingest + land", ["bring it in,", "park it safely"], "bx"),
             ("Bronze", ["raw, exactly", "as received"], "bx"), ("Silver", ["clean, typed,", "one row each"], "bx"),
             ("Gold", ["ready for a", "business question"], "bxs"), ("Serving", ["dashboards,", "reports, ML"], "solid")]
    d = ""
    for i, (n, s, c) in enumerate(steps):
        x = 6 + i * 166
        d += b(x, 40, 146, 100, n, s, c)
        if i < 5:
            d += a(x + 148, 90, x + 164, 90)
    d += t(500, 24, "one lakehouse, six steps. We follow one coffee-shop order along the whole line.", "sm", "middle")
    d += t(500, 180, "files and tables sit on cheap storage in open formats; compute is switched on only when work runs", "sm", "middle")
    return wb.figure(1000, 200, d, "Six boxes in a row: sources, ingest and land, bronze, silver, gold and serving, with arrows from left to right.",
                     "The lakehouse end to end. Module 2 takes each step in turn.")


DRAWINGS = dict(wb.DRAWINGS)
DRAWINGS["journey"] = drawing_journey
DRAWINGS["oltp-olap"] = drawing_oltp_olap
DRAWINGS["evolution"] = drawing_evolution
DRAWINGS["lakehouse-flow"] = drawing_lakehouse_flow



def lab_href(lab_id):
    return BASE + "labs/" + (lab_id + "/" if M.LAB_STYLE == "browser" else "#" + lab_id)


def lab_list():
    """(id, title, minutes, what) for either lab style."""
    if M.LAB_STYLE == "browser":
        return [(l["id"], l["title"], l["mins"], l["what"]) for l in M.LABS]
    return list(M.LABS)


def route():
    """The order a learner follows: (id, kind, title, href, minutes)."""
    L = {slug: (title, mins) for slug, title, mins, _ in M.LESSONS}
    labs = lab_list()
    lab = {n: (t, m, i) for i, (n, t, m, _) in enumerate(labs, 1)}
    fixed = {"simulations": ("Simulation", getattr(M, "SIM_TITLE", "Watch it run, then break it"), "simulations/", 30),
             "scenarios": ("Scenario", getattr(M, "SCEN_TITLE", "Two situations to solve"), "scenarios/", 30),
             "quiz": ("Quiz", "Ten questions", "quiz/", 15),
             "capstone": ("Capstone", M.CAPSTONE_TITLE, "capstone/", getattr(M, "CAPSTONE_MINS", 60))}
    seq = []
    for step in M.ROUTE:
        if step[0] == "lesson":
            seq.append((step[1], "Lesson", L[step[1]][0], BASE + step[1] + "/", L[step[1]][1]))
        elif step[0] == "lab":
            t, m, i = lab[step[1]]
            seq.append((step[1], "Practical", f"Lab {i}: {t}", lab_href(step[1]), m))
        else:
            k, t, path, m = fixed[step[0]]
            seq.append((step[0], k, t, BASE + path, m))
    return seq


def crumbs(*parts):
    trail = '<a href="/">Home</a> › <a href="/learn/modules/">Training roadmap</a>'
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


def write(rel, title, desc, body, extra_css=""):
    url = SITE + rel
    html = wb.page(title, desc, url, body, CSS + extra_css + wb.kit_css())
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
{DRAWINGS[getattr(M, 'OVERVIEW_DRAWING', 'journey')]()}
<div class="box" style="--w:var(--butter-wash)"><h3>Who it's for</h3><p>{wb.inline(M.FOR_WHOM)}</p></div>
<h2>You'll be able to</h2><ul>{outs}</ul>
{roadmap_box()}
<h2>Your route</h2>
<p>{E(M.ROUTE_BLURB)} {M.HOURS[0].upper() + M.HOURS[1:]} in total. Do it in order, or jump to what you need.</p>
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


def labs_notebook():
    cards = ""
    for i, (nb, title, mins, what) in enumerate(M.LABS, 1):
        colab = f"https://colab.research.google.com/github/dataagentsai/cde-labs/blob/main/labs/{nb}.ipynb"
        gh = f"{M.LABS_REPO}/blob/main/labs/{nb}.ipynb"
        cards += f"""<div class="box" id="{nb}"><h3>Lab {i}: {E(title)}</h3>
<p class="badges" style="margin:0 0 6px"><span class="badge">{mins} min</span></p><p>{E(what)}</p>
<div class="runs"><a class="btn dark" href="{colab}">Open in Colab</a><a class="btn" href="#{"run" if hasattr(M, "LAB_RUN_HTML") else "databricks"}">{"How to run it" if hasattr(M, "LAB_RUN_HTML") else "Run on Databricks Free Edition"}</a><a class="btn" href="{gh}">View on GitHub</a>
<button class="btn" data-done-btn="{nb}">Mark as done</button></div></div>"""
    run_html = getattr(M, "LAB_RUN_HTML", None) or f"""<h2 id="databricks">Run on Databricks Free Edition</h2>
<ol><li>Sign up free at <a href="https://www.databricks.com/learn/free-edition">databricks.com/learn/free-edition</a>.</li>
<li>In your workspace: <b>Workspace → Create → Git folder</b>, then paste <code>{M.LABS_REPO}</code>.</li>
<li>Open a notebook in <code>labs/</code>, attach <b>serverless</b> compute, and choose <b>Run all</b>.</li></ol>
<p>Tables go to <code>workspace.cde_labs</code> and files to the volume <code>/Volumes/workspace/cde_labs/files</code>. Free Edition is for learning, has usage limits and runs serverless only, which is all these labs need.</p>
<h2>Run on Google Colab</h2>
<p>Click <b>Open in Colab</b>. The first cell installs Spark 3.5 and Delta 3.2, which takes about a minute. {getattr(M, "COLAB_NOTE", "Lab 1 uses Spark's file stream there instead of Auto Loader, which only runs on Databricks. The idea and the checks are the same.")}</p>"""
    body = crumbs("Practicals") + f"""
<p class="eyebrow" style="margin-top:22px">Practicals</p>
<h1>{E(getattr(M, "LABS_TITLE", "Four labs, one pipeline"))}</h1>
{badges("Practical")}
<p class="lede">{getattr(M, "LABS_LEDE", "Each lab is a notebook with a small, messy dataset and <b>check cells that print PASSED or TRY AGAIN</b>, so you know when you've got it right. Labs build on each other, but each one can start cold: if an earlier lab's tables are missing, it rebuilds them.")}</p>
{cards}
{run_html}
{pager(M.LABS[0][0], done_id=False)}"""
    return write(BASE + "labs/", f"Practicals · {M.TITLE}", getattr(M, "LABS_DESC", "Four free notebooks: bronze, silver, gold and table maintenance, on Databricks Free Edition or Colab."), body)


LAB_CSS = """<style>
  .db-status { font-size:14.5px; padding:8px 12px; border-radius:8px; background:var(--butter-wash); border:1.5px solid var(--ink); margin:14px 0; }
  .db-status.ok { background:var(--mint-wash); } .db-status.err { background:var(--rose-wash); }
  .task { border:1.5px solid var(--ink); border-radius:var(--wob); padding:14px 18px; margin:18px 0; background:#fff; }
  .task h3 { font-family:var(--hand); font-weight:400; font-size:23px; margin:0 0 4px; }
  .task textarea { width:100%; box-sizing:border-box; min-height:110px; font:14px/1.5 var(--mono); border:1.5px solid var(--ink); border-radius:8px; padding:10px; background:var(--surface-2,#faf9f6); resize:vertical; }
  .tbtns { display:flex; gap:8px; flex-wrap:wrap; align-items:center; margin:8px 0; }
  .tbtns details { font-size:14px; } .tbtns summary { cursor:pointer; color:var(--muted); }
  .tbtns pre { white-space:pre-wrap; font:13px var(--mono); background:var(--surface-2,#faf9f6); padding:8px; border-radius:6px; }
  .out table { border-collapse:collapse; font-size:13.5px; } .out th, .out td { border-bottom:1px solid var(--rule); padding:4px 10px; text-align:left; }
  .out .tw { overflow-x:auto; max-height:360px; } .muted { color:var(--faint); font-size:13.5px; } .err { color:#9b2c2c; }
  .verdict { font-size:15px; margin-top:6px; } .pass { font-weight:700; background:var(--mint); padding:1px 8px; border-radius:6px; }
  .again { font-weight:700; background:var(--rose-wash); padding:1px 8px; border-radius:6px; }
  #selftest { white-space:pre; font:12px var(--mono); }
</style>"""


def task_box(n, t):
    sol = E(t["solution"].replace(" FROM ", "\nFROM ").replace(" WHERE ", "\nWHERE ").replace(" GROUP BY ", "\nGROUP BY ").replace(" ORDER BY ", "\nORDER BY "))
    return (f'<div class="task" data-task="{t["id"]}"><h3>Task {n}</h3><p>{wb.inline(t["ask"])}</p>'
            f'<textarea spellcheck="false" aria-label="SQL for task {n}">{E(t["starter"])}</textarea>'
            f'<div class="tbtns"><button class="btn dark run">Run</button><button class="btn check">Check</button>'
            f'<details><summary>Hint</summary>{wb.inline(t["hint"])}</details>'
            f'<details><summary>Show solution</summary><pre>{sol}</pre></details></div>'
            f'<div class="out"></div><div class="verdict"></div></div>')


def labs_browser():
    import json
    out = []
    labs = M.LABS
    for i, lab in enumerate(labs, 1):
        tables = ", ".join(w.split()[2] for w in lab["setup"].split(";") if w.strip())
        cfg = {"data": f"/learn/modules/data/{getattr(M, 'DATA_DIR', 'coffee')}/", "files": M.FILES, "setup": lab["setup"], "lab": lab["id"], "tables": tables,
               "tasks": [{k: t[k] for k in ("id", "mode", "solution", "hint", "expect", "check") if k in t} for t in lab["tasks"]]}
        boxes = "".join(task_box(n, t) for n, t in enumerate(lab["tasks"], 1))
        scratch = ('<div class="task" data-task="scratch"><h3>Your own queries</h3><p>Try anything here. The tables stay loaded until you close the tab.</p>'
                   '<textarea spellcheck="false" aria-label="Your own SQL">SELECT * FROM ' + E(tables.split(", ")[-1]) + ' LIMIT 10</textarea>'
                   '<div class="tbtns"><button class="btn dark run">Run</button></div><div class="out"></div><div class="verdict"></div></div>')
        body = crumbs("Practicals", f"Lab {i}") + f"""
<p class="eyebrow" style="margin-top:22px">Lab {i} of {len(labs)} · runs in your browser</p>
<h1>{E(lab["title"])}</h1>
{badges("Practical", lab["mins"])}
<p class="lede">{wb.inline(lab["intro"])}</p>
<p class="db-status" id="db-status">Loading…</p>
{boxes}{scratch}
<p style="font-size:14px;color:var(--faint)">The database runs inside this tab (DuckDB, compiled to WebAssembly). Nothing you type is sent anywhere. Your PASSED ticks are saved only in this browser.</p>
<pre id="selftest"></pre>
{pager(lab["id"], done_id=False)}
<script type="application/json" id="lab-config">{json.dumps(cfg).replace("</", "<\\/")}</script>
<script type="module" src="/learn/modules/sqlplay.js"></script>"""
        out.append(write(BASE + f"labs/{lab['id']}/", f"Lab {i}: {lab['title']} · {M.TITLE}",
                         f"A free in-browser SQL lab: {lab['what']}", body, LAB_CSS))
    cards = "".join(f"""<div class="box"><h3>Lab {i}: <a href="{BASE}labs/{l['id']}/">{E(l['title'])}</a></h3>
<p class="badges" style="margin:0 0 6px"><span class="badge">{l['mins']} min</span><span class="badge">{len(l['tasks'])} tasks</span></p><p>{E(l['what'])}</p>
<div class="runs"><a class="btn dark" href="{BASE}labs/{l['id']}/">Open the lab</a></div></div>""" for i, l in enumerate(labs, 1))
    body = crumbs("Practicals") + f"""
<p class="eyebrow" style="margin-top:22px">Practicals · in your browser</p>
<h1>{E(getattr(M, "LABS_TITLE", "Four labs, no install"))}</h1>
{badges("Practical")}
<p class="lede">A real SQL database starts inside your browser tab, loads {getattr(M, "LABS_DATA", "the coffee shop's data")}, and checks each answer for you: <b>PASSED</b> or <b>TRY AGAIN</b> with a hint. No sign-up, nothing to install. It works in a recent Chrome, Edge, Firefox or Safari.</p>
{cards}"""
    out.append(write(BASE + "labs/", f"Practicals · {M.TITLE}", "Four free SQL labs that run in your browser.", body))
    return out


def labs():
    if M.LAB_STYLE == "none":
        return []
    return labs_browser() if M.LAB_STYLE == "browser" else [labs_notebook()]


def simulations():
    items = "".join(f'<div class="box"><h3><a href="{h}">{E(t)}</a></h3><p><b>Try this:</b> {E(task)}</p></div>' for h, t, task in M.SIMULATIONS)
    body = crumbs("Simulations") + f"""
<p class="eyebrow" style="margin-top:22px">{getattr(M, "SIM_EYEBROW", "Simulations")}</p>
<h1>{E(getattr(M, "SIM_TITLE", "Watch it run, then break it"))}</h1>
{badges("Simulation", 30)}
<p class="lede">{getattr(M, "SIM_LEDE", "These simulators replay <b>real recorded runs</b> of Spark and Delta, step by step, so you can watch what happens inside without paying for a cluster. Each has one task for this module.")}</p>
{items}
{pager("simulations")}"""
    return write(BASE + "simulations/", f"Simulations · {M.TITLE}", "Recorded runs to watch and break, with a task each.", body)


def scenarios():
    s = ""
    for sid, title, story, qs, answer in M.SCENARIOS:
        ql = "".join(f"<li>{E(q)}</li>" for q in qs)
        s += f"""<section class="box" id="{sid}"><h3>{E(title)}</h3><p>{E(story)}</p><ol>{ql}</ol>
<p style="font-size:14.5px;color:var(--muted)">Write your answers down first, then compare.</p>
<details><summary class="btn">Show a strong answer</summary><div style="margin-top:10px">{wb.markdown(answer, {})}</div></details></section>"""
    body = crumbs("Scenarios") + f"""
<p class="eyebrow" style="margin-top:22px">Scenarios</p>
<h1>{E(getattr(M, "SCEN_TITLE", "Two situations to solve"))}</h1>
{badges("Scenario", 30)}
<p class="lede">{getattr(M, "SCEN_LEDE", "Real teams meet these every month. Use what you learned in the labs to reason through them.")}</p>
{s}
{pager("scenarios")}"""
    return write(BASE + "scenarios/", f"Scenarios · {M.TITLE}", "Two real-world situations to reason through, with strong answers.", body)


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
    return write(BASE + "quiz/", f"Quiz · {M.TITLE}", f"Ten questions to check {M.TITLE}.", body)


def capstone():
    body = crumbs("Capstone") + f"""
<article>
<p class="eyebrow" style="margin-top:22px">Capstone</p>
<h1>{E(M.CAPSTONE_TITLE)}</h1>
{badges("Capstone", 90)}
{wb.markdown(M.CAPSTONE.strip(), {})}
{pager("capstone")}
</article>"""
    return write(BASE + "capstone/", f"Capstone · {M.TITLE}", M.CAPSTONE_TITLE, body)


R = load("roadmap")


def roadmap_order():
    """Live modules in roadmap order: [(level_name, module)]."""
    by = {m.SLUG: m for m in MODULES}
    return [(lv["name"], by[it["slug"]]) for lv in R.LEVELS for it in lv["modules"] if it.get("slug") in by]


def roadmap_box():
    """On a module overview: where it sits on the roadmap, and what comes before and after."""
    order = roadmap_order()
    slugs = [m.SLUG for _, m in order]
    i = slugs.index(M.SLUG)
    prev = f'<a href="/learn/modules/{order[i-1][1].SLUG}/">← {E(order[i-1][1].TITLE)}</a>' if i > 0 else ""
    nxt = f'<a href="/learn/modules/{order[i+1][1].SLUG}/">{E(order[i+1][1].TITLE)} →</a>' if i < len(order) - 1 else ""
    return (f'<div class="box" style="--w:var(--peri-wash)"><h3>On the roadmap</h3><p>{M.LEVEL} · live module {i+1} of {len(order)}. '
            f'<a href="/learn/modules/">See the whole roadmap</a>.</p><p style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap">'
            f'<span>{prev}</span><span>{nxt}</span></p></div>')


def practicals(mod, where):
    return "" if mod.LAB_STYLE == "none" else f"{len(mod.LABS)} practicals {where} · "


def hub():
    by = {m.SLUG: m for m in MODULES}
    levels = ""
    for n, lv in enumerate(R.LEVELS, 1):
        cards = ""
        for it in lv["modules"]:
            mod = by.get(it.get("slug"))
            if mod:
                use(mod)
                total = len(route())
                where = "in your browser" if mod.LAB_STYLE == "browser" else getattr(mod, "LAB_WHERE", "on Databricks Free Edition or Colab")
                cards += (f'<li class="mod live"><div><a class="mt" href="{BASE}">{E(mod.TITLE)}</a> <span class="badge" style="background:var(--mint)">live</span>'
                          f'<p>{E(mod.SUMMARY)}</p><p class="meta">{len(mod.LESSONS)} lessons · {practicals(mod, where)}quiz · capstone · {mod.HOURS}</p></div>'
                          f'<div class="side"><span class="prog" data-prog="{mod.SLUG}" data-total="{total}"></span><a class="btn dark" href="{BASE}">Open</a></div></li>')
            else:
                cards += (f'<li class="mod plan"><div><span class="mt">{E(it["title"])}</span> <span class="badge">planned</span>'
                          f'<p>{E(it["what"])}</p></div></li>')
        skip = "".join(f"<li>{E(x)}</li>" for x in lv["skip_if"])
        arrow = '<div class="down">↓</div>' if n < len(R.LEVELS) else ""
        levels += f"""<section class="level" style="--w:{lv['wash']}" id="{lv['name'].lower().replace('-', '')}">
<p class="eyebrow">Level {n}</p><h2>{E(lv['name'])}</h2>
<p class="cando"><b>When you finish:</b> {E(lv['can_do'])}</p>
<details class="skip"><summary>Can you skip this level?</summary><p>Skip ahead if all three are true:</p><ul>{skip}</ul></details>
<ol class="mods">{cards}</ol></section>{arrow}"""
    along = "".join(f'<li><a href="{h}">{E(t)}</a>: {E(d)}</li>' for t, h, d in R.ALONGSIDE)
    css = """<style>
  .level { border:1.5px solid var(--ink); border-radius:var(--wob); padding:16px 22px; background:var(--w); margin:18px 0 0; }
  .level h2 { margin:0 0 6px; } .level .eyebrow { margin:0; } .cando { font-size:16.5px; }
  .skip summary { cursor:pointer; color:var(--muted); font-size:15px; } .skip ul { margin:4px 0 8px; }
  .mods { list-style:none; padding:0; margin:12px 0 0; counter-reset:m; }
  .mod { display:flex; gap:16px; justify-content:space-between; align-items:center; background:#fff; border:1.5px solid var(--ink); border-radius:12px; padding:12px 16px; margin:10px 0; }
  .mod.plan { border-style:dashed; background:rgba(255,255,255,.6); }
  .mod .mt { font-family:var(--hand); font-size:24px; color:var(--ink); } .mod p { margin:4px 0 0; font-size:15px; color:var(--ink-soft); }
  .mod .meta { font-size:13.5px; color:var(--faint); } .mod .side { display:flex; flex-direction:column; align-items:flex-end; gap:6px; flex:none; }
  .prog { font-size:13px; color:var(--muted); white-space:nowrap; }
  .down { text-align:center; font-size:30px; line-height:1; margin:8px 0 -6px; color:var(--ink); }
  @media (max-width:640px) { .mod { flex-direction:column; align-items:flex-start; } .mod .side { align-items:flex-start; } }
</style>"""
    js = """<script>
document.querySelectorAll("[data-prog]").forEach(function(el){
  var s = {}; try { s = JSON.parse(localStorage.getItem("cde-module-" + el.dataset.prog)) || {}; } catch(e) {}
  var n = Object.keys(s).length, t = +el.dataset.total;
  el.textContent = n ? (n >= t ? "Complete ✓" : n + " of " + t + " done") : "Not started";
});
</script>"""
    body = crumbs() + f"""
<p class="eyebrow" style="margin-top:22px">Learn by doing · free</p>
<h1>The training roadmap</h1>
<p class="lede">{E(R.INTRO)}</p>
<p><a href="#newcomer">Newcomer</a> → <a href="#midlevel">Mid-level</a> → <a href="#senior">Senior</a></p>
{levels}
<h2>Alongside every level</h2><ul>{along}</ul>
<p style="font-size:14px;color:var(--faint)">No sign-up. Your progress is kept only in this browser.</p>{js}"""
    return write("/learn/modules/", "The training roadmap", "One free route from newcomer to senior data engineer: modules with lessons, practicals, simulations, scenarios and quizzes.", body, css)


if __name__ == "__main__":
    import shutil
    shutil.copy(ROOT / "_modules" / "sqlplay.js", ROOT / "learn" / "modules" / "sqlplay.js")
    pages = [hub()]
    for mod in MODULES:
        use(mod)
        pages += [overview(), *lessons(), *labs(), simulations(), scenarios(), quiz(), capstone()]
    for p in pages:
        print("wrote", p)
