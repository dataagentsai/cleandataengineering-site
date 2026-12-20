"""Big-picture simulator: follow one request through every layer of an AI system, in any of ten industries.

    python3 _guides/big_picture_sim.py

Writes learn/big-picture/index.html. One engine; the industry picker swaps the story. The stories are
illustrative (not recorded from a live system). Agent names and statuses come from vertical_agents.INDUSTRIES.
Copies the site's head and footer like vertical_agents.py.
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "_paths"))
import vertical_agents as V  # noqa: E402
from concepts import CARDS  # noqa: E402

E = html.escape
SRC = V.SRC

# layer id (matches /learn/ai-universe/<id>/): name, question
LAYERS = [
    ("experience", "Experience", "Who is asking, and where?"),
    ("harness", "Agent harness", "What keeps it safe and on task?"),
    ("access", "Model access", "Which model, and how much may it spend?"),
    ("compute", "Compute", "What machine runs the model?"),
    ("model", "Model", "What decides the next move?"),
    ("data", "Data and systems", "What does it look up or change?"),
    ("assurance", "Assurance and operations", "How do we know it behaved?"),
]

# kind: code | model | person
STEPS = [
    ("experience", "person", "{who} asks",
     "{request}", []),
    ("harness", "code", "The harness checks the message and builds the context",
     "Ordinary code finds who is asking, strips anything the job does not need, and loads only the instructions and tools for this one job. The model sees a small, chosen context, not everything.",
     ["context-engineering", "guardrails", "agent-skills"]),
    ("access", "code", "A gateway picks a model and sets a budget",
     "A plain question goes to a small, fast model. A tangled one may go to a reasoning model. The gateway also sets limits on steps and money for this request.",
     ["reasoning-models", "llm-cost"]),
    ("compute", "code", "The model is served on a machine",
     "The request lands on a GPU server that runs the model. Repeated instructions can be cached so you do not pay to process them again.",
     ["inference", "caching"]),
    ("model", "model", "The model decides the next move",
     "The model reads the context and replies: I need to {lookup}. It does not do it. It asks the harness to.",
     ["tool-calling", "agent-loop"]),
    ("harness", "code", "The harness checks the request before running it",
     "Code confirms this agent is allowed to make that call, with its own limited identity, for this person only. A request outside its rights is refused here, whatever the model says.",
     ["guardrails", "agent-identity", "least-privilege"]),
    ("data", "code", "The tool looks it up in {product}",
     "The call goes through a connector (an API, or an MCP server) to {product}. Documents such as policies or manuals are searched by meaning first, and only the matching passages come back.",
     ["mcp", "rag", "agentic-rag"]),
    ("model", "model", "The model writes the answer from what was found",
     "The model gets the result back and drafts a reply, in a fixed shape the code can check, using only what the lookup returned.",
     ["structured-output", "hallucination"]),
    ("harness", "code", "The harness checks the answer",
     "Code checks that every fact traces to the lookup and that nothing forbidden is promised. For fuzzy qualities, a second model can grade the answer.",
     ["guardrails", "llm-as-judge"]),
    ("experience", "person", "{risk} waits for {approver}",
     "The agent does the legwork. The step that is costly or cannot be undone is shown to a named person, who sees exactly what will happen and says yes or no. The task can wait days and carry on.",
     ["human-approval", "durable-state"]),
    ("assurance", "code", "Everything is recorded and counted",
     "A trace saves every step, tool call and cost. A sample of runs is graded against the agreed test cases, so a change that makes things worse is caught before customers see it.",
     ["tracing-ai", "evals", "llm-cost"]),
]

# industry id -> (which agent in the list, who asks, request, lookup, risky action, approver)
SCEN = {
    "hotels": (0, "A guest", "Can I get a late checkout on Sunday, and is breakfast included?", "the booking and the late-checkout rule", "The late-checkout promise", "the front desk"),
    "insurance": (0, "A policyholder", "A tree fell on my car last night. What do I do, and what is my excess?", "the policy, its excess and the open claim", "The payout", "a claims handler"),
    "pharma": (0, "A clinical data manager", "Which sites have unresolved queries on adverse events this week?", "the trial's open queries by site", "Closing a query in the trial system", "the study lead"),
    "banking": (0, "A cardholder", "I do not recognise a 4,200 charge from last Tuesday.", "the card transaction and the dispute rules", "Issuing a provisional credit", "a disputes officer"),
    "retail": (0, "A shopper", "My order has not arrived and the tracking has not moved in four days.", "the order and its shipment status", "A refund", "a support lead"),
    "healthcare": (0, "A patient", "I need to move my appointment with Dr Rao to next week.", "the schedule and the clinic's booking rules", "Changing a booked appointment", "the clinic's front desk"),
    "manufacturing": (0, "A maintenance technician", "Line 3 packer keeps faulting with error E-41. What should I check?", "the machine's manual and its recent fault history", "Raising an emergency work order", "the maintenance planner"),
    "logistics": (0, "A dispatcher", "Shipment 88231 missed its connection in Frankfurt. What are the options?", "the shipment, its next legs and the carrier rules", "Rebooking onto a more costly route", "the operations manager"),
    "telecom": (0, "A subscriber", "Why is my bill 40 higher than last month?", "the bill lines and the plan terms", "A bill credit", "a billing supervisor"),
    "property": (0, "A tenant", "The kitchen tap has been leaking since Friday.", "the lease and the maintenance rules", "Sending a contractor to the unit", "the property manager"),
}

CSS = """
  .bp-top { display:flex; flex-wrap:wrap; gap:8px; margin:14px 0 4px; }
  .bp-top button { font:inherit; font-size:14.5px; padding:5px 14px; border:1.5px solid var(--ink); border-radius:999px; background:#fff; cursor:pointer; color:var(--ink); }
  .bp-top button:hover { background:var(--peri-wash); }
  .bp-top button[aria-pressed=true] { background:var(--peri); }
  .bp-grid { display:grid; grid-template-columns:230px 1fr; gap:22px; margin:18px 0; align-items:start; }
  @media (max-width:760px) { .bp-grid { grid-template-columns:1fr; } }
  .bp-layers { border:var(--line); border-radius:var(--wob); padding:12px; background:#fff; }
  .bp-layers a { text-decoration:none; color:var(--ink); }
  .bp-layer { border:1.5px solid var(--rule-firm); border-radius:12px; padding:8px 12px; margin:6px 0; background:#fff; transition:background .25s, border-color .25s; display:block; }
  .bp-layer b { display:block; font-size:15px; }
  .bp-layer span { font-size:12.5px; color:var(--muted); }
  .bp-layer.on { background:var(--butter-wash); border-color:var(--ink); }
  .bp-layer.used { background:var(--mint-wash); }
  .bp-stage { border:var(--line); border-radius:var(--wob); padding:18px 22px; background:#fff; min-height:290px; }
  .bp-kind { display:inline-block; font-size:12.5px; font-weight:700; padding:1px 12px; border:1.5px solid var(--ink); border-radius:999px; }
  .bp-kind.code { background:var(--sky-wash); } .bp-kind.model { background:var(--rose-wash); } .bp-kind.person { background:var(--butter-wash); }
  .bp-stage h3 { font-size:27px; margin:10px 0 6px; line-height:1.2; }
  .bp-stage p { margin:8px 0; }
  .bp-chips { display:flex; flex-wrap:wrap; gap:8px; margin-top:12px; }
  .bp-chips a { font-size:13.5px; border:1.5px solid var(--ink); border-radius:999px; padding:1px 12px; text-decoration:none; background:var(--peri-wash); color:var(--ink); }
  .bp-ctl { display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin:14px 0; }
  .bp-ctl button { font:inherit; padding:6px 18px; border:1.5px solid var(--ink); border-radius:999px; background:#fff; cursor:pointer; color:var(--ink); }
  .bp-ctl button:hover { background:var(--peri-wash); } .bp-ctl button:disabled { opacity:.4; cursor:default; }
  .bp-ctl .go { background:var(--butter); font-weight:700; }
  .bp-steps { display:flex; gap:5px; flex:1; min-width:200px; }
  .bp-steps i { flex:1; height:9px; border:1.5px solid var(--ink); border-radius:6px; background:#fff; }
  .bp-steps i.done { background:var(--mint); } .bp-steps i.now { background:var(--butter); }
  .bp-tally { border:var(--line); border-radius:var(--wob); padding:12px 18px; background:var(--rose-wash); margin:12px 0; font-size:16px; }
  .bp-ind { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:14px; margin-top:14px; }
  .bp-ind div { border:var(--line); border-radius:var(--wob); padding:14px 18px; background:#fff; }
  .bp-ind h3 { font-size:23px; margin:0 0 6px; }
  .bp-ind ul { list-style:none; padding:0; margin:6px 0; font-size:14.5px; }
  .bp-ind li { margin:5px 0; }
  .bp-ind button { font:inherit; font-size:13.5px; padding:2px 12px; border:1.5px solid var(--ink); border-radius:999px; background:var(--peri-wash); cursor:pointer; color:var(--ink); }
  .bp-small { font-size:14px; color:var(--muted); }
"""

JS = """
(function(){
  var D = JSON.parse(document.getElementById('bp-data').textContent);
  var cur = 0, step = -1, timer = null;
  var $ = function(i){ return document.getElementById(i); };
  function fill(t, s){ return t.replace(/\\{(\\w+)\\}/g, function(_, k){ return s[k]; }); }
  function render(){
    var s = D.scen[cur];
    var layers = D.layers.map(function(l){
      var on = step >= 0 && D.steps[step].layer === l.id;
      var used = D.steps.slice(0, step + 1).some(function(x){ return x.layer === l.id; });
      return '<a href="/learn/ai-universe/' + l.id + '/" class="bp-layer' + (on ? ' on' : used ? ' used' : '') + '"><b>' + l.name + '</b><span>' + l.q + '</span></a>';
    }).join('');
    $('bp-layers').innerHTML = '<p class="bp-small" style="margin:2px 4px 6px">Layers of an AI system. Select one to read more.</p>' + layers;
    $('bp-bar').innerHTML = D.steps.map(function(_, i){ return '<i class="' + (i < step ? 'done' : i === step ? 'now' : '') + '"></i>'; }).join('');
    var st = $('bp-stage');
    if (step < 0) {
      st.innerHTML = '<span class="bp-kind person">Ready</span><h3>' + s.industry + ': ' + s.agent + '</h3><p>' + s.status + ' This is an illustrative run, not a recording from a live system.</p><p>Press <b>Start</b> and watch one request travel through the layers on the left. Each step says who does the work: <b>code</b>, the <b>model</b>, or a <b>person</b>.</p>';
    } else {
      var x = D.steps[step];
      var chips = x.concepts.map(function(c){ return '<a href="/concepts/' + c.id + '/">' + c.name + '</a>'; }).join('');
      var label = {code: 'Ordinary code', model: 'The model', person: 'A person'}[x.kind];
      st.innerHTML = '<span class="bp-kind ' + x.kind + '">' + label + '</span> <span class="bp-small">Step ' + (step + 1) + ' of ' + D.steps.length + ' · ' + D.layerName[x.layer] + '</span><h3>' + fill(x.title, s) + '</h3><p>' + fill(x.text, s) + '</p>' + (chips ? '<div class="bp-chips"><span class="bp-small">Ideas used:</span>' + chips + '</div>' : '');
    }
    var seen = D.steps.slice(0, step + 1), m = seen.filter(function(x){ return x.kind === 'model'; }).length;
    var c = seen.filter(function(x){ return x.kind === 'code'; }).length, p = seen.filter(function(x){ return x.kind === 'person'; }).length;
    $('bp-tally').innerHTML = 'So far: <b>' + c + '</b> steps of ordinary code, <b>' + m + '</b> of the model, <b>' + p + '</b> of a person. Most of an AI system is not the model.';
    $('bp-back').disabled = step < 0; $('bp-next').disabled = step >= D.steps.length - 1;
    $('bp-play').textContent = timer ? 'Pause' : (step < 0 ? 'Start' : step >= D.steps.length - 1 ? 'Run again' : 'Play');
    Array.prototype.forEach.call(document.querySelectorAll('[data-ind]'), function(b){ b.setAttribute('aria-pressed', String(+b.dataset.ind === cur)); });
  }
  function stop(){ if (timer) { clearInterval(timer); timer = null; } }
  function go(n){ stop(); step = Math.max(-1, Math.min(D.steps.length - 1, n)); render(); }
  function pick(i){ stop(); cur = i; step = -1; render(); }
  $('bp-next').onclick = function(){ go(step + 1); };
  $('bp-back').onclick = function(){ go(step - 1); };
  $('bp-reset').onclick = function(){ go(-1); };
  $('bp-play').onclick = function(){
    if (timer) { stop(); render(); return; }
    if (step >= D.steps.length - 1) step = -1;
    step = step < 0 ? 0 : step; render();
    timer = setInterval(function(){ if (step >= D.steps.length - 1) { stop(); render(); return; } step++; render(); }, 3200);
    render();
  };
  Array.prototype.forEach.call(document.querySelectorAll('[data-ind]'), function(b){ b.onclick = function(){ pick(+b.dataset.ind); window.scrollTo({top: $('bp-sim').offsetTop - 20, behavior: 'smooth'}); }; });
  document.addEventListener('keydown', function(e){ if (e.key === 'ArrowRight') go(step + 1); if (e.key === 'ArrowLeft') go(step - 1); });
  render();
})();
"""


def data():
    scen = []
    for ind in V.INDUSTRIES:
        ai, who, req, lookup, risk, appr = SCEN[ind["id"]]
        ag = ind["agents"][ai]
        st = V.STATUS[ag[3]]
        scen.append({"id": ind["id"], "industry": ind["name"], "agent": ag[0], "who": who, "request": req, "lookup": lookup,
                     "product": ind["products"][0][0], "risk": risk, "approver": appr, "status": f"Status of this agent today: {st[0].lower()}."})
    steps = []
    for layer, kind, title, text, cons in STEPS:
        for c in cons:
            assert c in CARDS, c
        steps.append({"layer": layer, "kind": kind, "title": title, "text": text,
                      "concepts": [{"id": c, "name": CARDS[c]["name"]} for c in cons]})
    return {"scen": scen, "steps": steps, "layers": [{"id": a, "name": b, "q": c} for a, b, c in LAYERS],
            "layerName": {a: b for a, b, _ in LAYERS}}


def shell(title, desc, url, body):
    head_end = SRC.index("</style>")
    head = SRC[:head_end] + V.CSS + CSS + SRC[head_end:SRC.index("<main")]
    head = re.sub(r"<title>.*?</title>", f"<title>{E(title)} · Clean Data Engineering</title>", head, count=1)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*'):
        head = re.sub(pat, lambda m: m.group(1) + E(desc), head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title), head, count=1)
    head = head.replace("https://cleandataengineering.ai/mindset/", url)
    return head + body + SRC[SRC.index("<footer>"):]


BASE = "/learn/big-picture/"
NOTICE = ('<ul><li><b>The model has two small moments.</b> It decides what to ask for, and it writes the answer. Everything else is code that checks, fetches, limits and records. '
          'This is the idea we call <a href="/concepts/deterministic-first/">deterministic first</a>.</li>'
          '<li><b>The checks sit around the model, not inside it.</b> The harness tests the request before it runs and the answer before it goes out. Read <a href="/concepts/harness/">the harness</a> and <a href="/concepts/guardrails/">checks before and after</a>.</li>'
          '<li><b>A person holds the costly or irreversible step.</b> See <a href="/concepts/human-approval/">human approval</a>.</li>'
          '<li><b>The same seven layers appear in every industry.</b> Only the data system and the rules change. See the <a href="/learn/ai-universe/">AI stack map</a>.</li></ul>')


def industry_sim(n):
    ind = V.INDUSTRIES[n]
    d = data()
    d["scen"] = [d["scen"][n]]
    sc = d["scen"][0]
    lis = "".join(f'<li>{V.badge(a[3])} <b>{E(a[0])}</b>: {E(a[1])}</li>' for a in ind["agents"])
    others = " · ".join(f'<a href="{BASE}{i["id"]}/">{E(i["name"])}</a>' for k, i in enumerate(V.INDUSTRIES) if k != n)
    body = f"""<main id="main"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="{BASE}">Big picture simulators</a> › {E(ind["name"])}</p>
<div class="phero" style="--wash:var(--butter-wash)"><p class="eyebrow">Simulator · {E(ind["name"])} · about three minutes</p>
<h1>{E(sc["agent"])}: follow one request through an AI system</h1>
<p class="lede">{E(ind["why"])}</p></div>
<section id="bp-sim"><h2>Run it</h2>
<div class="bp-ctl"><button class="go" id="bp-play" type="button">Start</button><button id="bp-back" type="button">Back</button><button id="bp-next" type="button">Next</button><button id="bp-reset" type="button">Reset</button><div class="bp-steps" id="bp-bar" aria-hidden="true"></div></div>
<div class="bp-grid"><div class="bp-layers" id="bp-layers"></div><div class="bp-stage" id="bp-stage" aria-live="polite"></div></div>
<div class="bp-tally" id="bp-tally"></div>
<p class="bp-small">Keyboard: left and right arrows step through. This story is an illustration written for this page, not a recording of a live system. Product names belong to their owners.</p></section>
<section><h2>What to notice</h2>{NOTICE}</section>
<section><h2>Every agent we plan for {E(ind["name"].lower())}</h2><ul>{lis}</ul>
<p>Full detail, products and test systems: <a href="{V.BASE}{ind["id"]}/">vertical agents for {E(ind["name"].lower())}</a>.</p></section>
<section><h2>Other industries</h2><p>{others}</p></section>
<script type="application/json" id="bp-data">{json.dumps(d).replace("</", "<\\/")}</script>
<script>{JS}</script>
</div></main>"""
    return shell(f'{sc["agent"]}: big picture simulator for {ind["name"].lower()}',
                 f'Free simulator for {ind["name"].lower()}. Follow one request through seven layers of an AI system and see what is code, model or person at each step.',
                 f"https://cleandataengineering.ai{BASE}{ind['id']}/", body)


def hub():
    total = sum(len(i["agents"]) for i in V.INDUSTRIES)
    built = sum(1 for i in V.INDUSTRIES for a in i["agents"] if a[3] == "built")
    cards = ""
    for i in V.INDUSTRIES:
        lis = "".join(f'<li>{V.badge(a[3])} {E(a[0])}</li>' for a in i["agents"])
        cards += (f'<div><h3><a href="{BASE}{i["id"]}/">{E(i["name"])}</a></h3><p class="bp-small">{E(i["why"].split(". ")[0])}.</p>'
                  f'<ul>{lis}</ul><a href="{BASE}{i["id"]}/">Open the simulator</a></div>')
    layers = "".join(f'<li><b>{E(b)}</b>: {E(c)}</li>' for _, b, c in LAYERS)
    body = f"""<main id="main"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Big picture simulators</p>
<div class="phero" style="--wash:var(--butter-wash)"><p class="eyebrow">Simulators · free · one per industry</p>
<h1>The big picture, one industry at a time</h1>
<p class="lede">Each simulator follows one request through the seven layers of an AI system and marks every step as ordinary code, the model or a person. Pick your industry.</p></div>
<section><h2>The seven layers every simulator walks through</h2><ul>{layers}</ul>
<p>The layers match the <a href="/learn/ai-universe/">AI stack map</a>. Every step links to the plain-English concept behind it.</p></section>
<section><h2>Pick an industry</h2>
<p>{total} agents are planned or built across {len(V.INDUSTRIES)} industries; {built} are built and tested so far, none yet on a live customer system.</p>
<div class="bp-ind">{cards}</div></section>
<section><h2>What you will notice in all of them</h2>{NOTICE}</section>
</div></main>"""
    return shell("Big picture simulators: AI agents in ten industries",
                 "Free simulators, one per industry. Follow one request through seven layers of an AI system and see what is code, model or person at each step.",
                 f"https://cleandataengineering.ai{BASE}", body)


def main():
    out = ROOT / "learn" / "big-picture"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(hub())
    for n, i in enumerate(V.INDUSTRIES):
        (out / i["id"]).mkdir(exist_ok=True)
        (out / i["id"] / "index.html").write_text(industry_sim(n))
    print("wrote hub + ", len(V.INDUSTRIES), "industry simulators")


if __name__ == "__main__":
    main()
