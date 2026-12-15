/* Judge-and-evals simulator. Fully scripted: the same three toggles always give the same log, so a
   recording can be repeated. The numbers are made up for illustration and are not measured. People marked
   12 of the 40 outputs bad and 28 good. The shape follows the exam guide's Evaluation Design: an LLM judge
   is calibrated against human-labeled data and tested with a golden set. */
(function () {
  const TOTAL = 40, BAD = 12, GOOD = 28;
  // Results by [calibrated][sees]: agree = same grade as humans, fp = false passes (bad output passed),
  // ff = good outputs the judge failed, pass = outputs the judge passed (GOOD - ff + fp).
  const R = {
    "0,0": { agree: 28, fp: 8, ff: 4 },
    "0,1": { agree: 24, fp: 11, ff: 5 },
    "1,0": { agree: 37, fp: 2, ff: 1 },
    "1,1": { agree: 33, fp: 5, ff: 2 },
  };
  const state = { g: 0, c: 0, m: 0 };
  const $ = (id) => document.getElementById(id);

  function verdict(g, c, m) {
    let v;
    if (!g && !c) v = ["Treating the symptom", "rose", "Nobody has compared the judge with people, so its pass count means nothing yet. Changing the prompt or the threshold now would be a guess."];
    else if (!g && c) v = ["Only usually works", "butter", "The judge was checked once against human labels, which is good. With no golden set, the next prompt change cannot be measured the same way, so a regression can slip through."];
    else if (g && !c) v = ["Not ready to trust", "rose", "The golden set shows the judge disagrees with people and passes bad outputs. It measures the problem but does not fix it. Read the disagreements and calibrate."];
    else if (!m) v = ["Best fit (exam answer)", "mint", "The judge is calibrated against human labels, and the golden set lets you re-run the same check after every change. It grades the answers without knowing the author."];
    else v = ["Almost there", "butter", "Calibrated and tested, yet agreement drops when the judge is told which model wrote the answer. Hide the author so the judge grades the answer only."];
    if (m && !(g && c)) v[2] += " Showing the judge the author also makes its grades worse here.";
    return v;
  }

  function toggle(boxId, key, labels) {
    const box = $(boxId);
    box.innerHTML = "";
    [0, 1].forEach((val) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "btn" + (state[key] === val ? " on" : "");
      b.textContent = labels[val];
      b.onclick = () => { state[key] = val; draw(); };
      box.appendChild(b);
    });
  }

  function draw() {
    toggle("sim-g", "g", ["Off", "On"]);
    toggle("sim-c", "c", ["Off", "On"]);
    toggle("sim-m", "m", ["Off (judge sees only the answer)", "On (judge sees the author)"]);
    const set = (id, on) => { const e = $(id); if (e) e.setAttribute("stroke-width", on ? "4" : "1.5"); };
    set("box-golden", state.g);
    set("box-calib", state.c);
    set("box-blind", state.m);
    run();
  }

  function run() {
    const g = state.g, c = state.c, m = state.m;
    const r = R[c + "," + m];
    const known = !!(g || c); // agreement can be measured only if human labels are used
    const pass = GOOD - r.ff + r.fp;
    const pct = Math.round((r.agree / TOTAL) * 100);
    const lines = [];
    lines.push(["", "Run: " + TOTAL + " outputs. Golden set " + (g ? "on" : "off") + ", calibrated " + (c ? "yes" : "no") + ", author shown " + (m ? "yes" : "no") + "."]);
    lines.push(["", "Judge passes " + pass + " of " + TOTAL + " outputs."]);
    if (known) {
      lines.push(["", "Humans pass " + GOOD + " of " + TOTAL + " outputs."]);
      lines.push([pct >= 85 ? "good" : "bad", "Agreement with humans: " + r.agree + " of " + TOTAL + " (" + pct + "%)."]);
      lines.push([r.fp <= 2 ? "good" : "bad", "False passes: " + r.fp + " of " + BAD + " bad outputs got through."]);
    } else {
      lines.push(["bad", "Agreement with humans: not measured. No labels were used."]);
      lines.push(["bad", "False passes: unknown."]);
    }
    if (m) lines.push(["bad", "Note: with the author shown, grades shifted toward passing. False passes went up."]);
    if (g && !c) lines.push(["", "Disagreements cluster on one kind of case. Read them to find the rubric gap."]);
    const v = verdict(g, c, m);
    lines.push([v[1] === "mint" ? "good" : "bad", "Verdict: " + v[0] + "."]);

    const log = $("sim-log");
    log.innerHTML = "";
    lines.forEach((l) => {
      const d = document.createElement("div");
      if (l[0]) d.className = l[0];
      d.textContent = l[1];
      log.appendChild(d);
    });

    // 40 squares: first BAD are bad outputs (fp = passed), the rest good (ff = failed).
    const dots = $("sim-dots");
    dots.innerHTML = "";
    for (let i = 0; i < TOTAL; i++) {
      const e = document.createElement("i");
      if (!known) e.className = "unk";
      else if (i < BAD) e.className = i < r.fp ? "fp" : "";
      else e.className = i - BAD < r.ff ? "ff" : "";
      dots.appendChild(e);
    }

    $("sim-tally").innerHTML = known
      ? `Agreement <b>${r.agree}/${TOTAL}</b> · false passes <b>${r.fp}/${BAD}</b> · good outputs wrongly failed <b>${r.ff}/${GOOD}</b>`
      : `Agreement <b>not measured</b> · false passes <b>unknown</b> · the judge's pass count (<b>${pass}</b>) cannot be checked`;
    $("sim-verdict").className = "box " + v[1];
    $("sim-verdict").innerHTML = `<span class="chip ${v[1]}">${v[0]}</span> ${v[2]}`;
  }

  window.addEventListener("DOMContentLoaded", function () {
    draw();
    $("sim-replay").onclick = run;
  });
})();
