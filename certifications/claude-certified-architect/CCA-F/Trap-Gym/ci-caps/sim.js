/* Caps and review rules in CI simulator. Deterministic: the same toggles always replay the same nightly
   review of the same large change, so a recording can be repeated. What each setting does follows exam guide
   3.6: --max-turns caps agentic turns, --max-budget-usd caps spend, --system-prompt replaces the default
   system prompt while --append-system-prompt extends it, and REVIEW.md holds review-only instructions while
   CLAUDE.md loads in every session. The numbers (hours, dollars, turns) are illustrative, not measured. */
(function () {
  const TOGGLES = {
    timeout: { label: "Job timeout (set in the pipeline, 60 minutes)", on: "On", off: "Off", keys: [true, false] },
    turns:   { label: "--max-turns 40", on: "On", off: "Off", keys: [true, false] },
    budget:  { label: "--max-budget-usd 5", on: "On", off: "Off", keys: [true, false] },
    home:    { label: "Where the review rules live", on: "CLAUDE.md", off: "REVIEW.md", keys: ["claude", "review"] },
    flag:    { label: "How the one extra rule is passed", on: "--system-prompt", off: "--append-system-prompt", keys: ["system", "append"] },
  };
  const st = { timeout: false, turns: false, budget: false, home: "claude", flag: "system" };
  let timers = [];
  const $ = (id) => document.getElementById(id);

  function toggles() {
    const box = $("sim-k");
    box.innerHTML = "";
    Object.entries(TOGGLES).forEach(([k, v]) => {
      const row = document.createElement("div");
      row.className = "tg";
      row.innerHTML = `<span class="tl">${v.label}</span>`;
      [[v.keys[0], v.on], [v.keys[1], v.off]].forEach(([val, text]) => {
        const b = document.createElement("button");
        b.className = "btn" + (st[k] === val ? " on" : "");
        b.textContent = text;
        b.onclick = () => { st[k] = val; draw(); };
        row.appendChild(b);
      });
      box.appendChild(row);
    });
  }

  function highlight() {
    const set = (id, on) => { const r = $(id); if (r) { r.setAttribute("stroke-width", on ? "4" : "1.5"); r.setAttribute("stroke-dasharray", on ? "" : "6 4"); } };
    set("box-turns", st.turns);
    set("box-budget", st.budget);
    set("box-timeout", st.timeout);
    set("box-claude", st.home === "claude");
    set("box-review", st.home === "review");
    set("box-append", st.flag === "append");
    set("box-system", st.flag === "system");
  }

  function cmd() {
    const flag = st.flag === "system" ? "--system-prompt" : "--append-system-prompt";
    let c = `claude -p "Review this change"`;
    if (st.turns) c += " \\\n    --max-turns 40";
    if (st.budget) c += " \\\n    --max-budget-usd 5";
    c += ` \\\n    ${flag} "Flag missing tests."`;
    return c;
  }

  // The outcome of the run. capped = the job can stop itself.
  function outcome() {
    const capped = st.turns || st.budget;
    if (!capped) {
      return st.timeout
        ? { kind: "killed", hours: "1h", spend: 9, turns: 150 }
        : { kind: "runaway", hours: "6h 20m", spend: 40, turns: 900 };
    }
    return { kind: "stopped", hours: "11m", spend: st.budget ? 5 : 7, turns: st.turns ? 40 : 60 };
  }

  function log(o) {
    const L = [];
    L.push(["step", "== nightly review of a large change (2,400 files) =="]);
    L.push(["cmd", "$ " + cmd()]);
    L.push(["note", st.home === "claude"
      ? "# review rules are in CLAUDE.md, which loads in every session"
      : "# review rules are in REVIEW.md, which is used for code review only"]);
    L.push(["note", st.flag === "system"
      ? "# --system-prompt replaced the default system prompt with one line"
      : "# --append-system-prompt added one line after the default system prompt"]);
    if (o.kind === "runaway") {
      L.push(["out", "turn 40: reading files..."]);
      L.push(["out", "turn 250: re-reading files it already read..."]);
      L.push(["out", "turn 900: still going"]);
      L.push(["err", "6h 20m elapsed, about 40 dollars spent, no limit reached"]);
    } else if (o.kind === "killed") {
      L.push(["out", "turn 40: reading files..."]);
      L.push(["out", "turn 150: still going"]);
      L.push(["err", "60:00  the job exceeded its time limit and was killed"]);
      L.push(["err", "no result written. About 9 dollars were already spent."]);
    } else {
      L.push(["out", "turn 40: reading files..."]);
      if (st.turns) L.push(["ok", "turn limit reached (40): Claude Code stops itself"]);
      else L.push(["ok", "spend limit reached (5 dollars): Claude Code stops itself"]);
      L.push(["ok", "partial result written: 31 of 60 findings"]);
    }
    return L;
  }

  function verdict(o) {
    if (o.kind === "runaway") return { v: "Runs for hours, spends 40 dollars", c: "rose", note: "Nothing in the job can make Claude Code stop. In a pipeline nobody watches, a loop on a large change just keeps going and keeps spending." };
    if (o.kind === "killed") return { v: "Killed at timeout, no result", c: "rose", note: "A job timeout kills the whole job. You get no result, and it says nothing about spend: money was already used. It is a useful backstop, but it is not the cap." };
    if (st.home === "claude") return { v: "Review noise on every coding session", c: "butter", note: "The caps work, but the review-only rules sit in CLAUDE.md, which loads in every session. Everyday coding sessions now carry review rules. Review-only rules belong in REVIEW.md." };
    if (st.flag === "system") return { v: "Defaults lost", c: "butter", note: "--system-prompt replaces the default system prompt, so the one-line rule is now all Claude Code has. To add a rule and keep the defaults, use --append-system-prompt." };
    if (st.turns && st.budget) return { v: "Best fit (exam answer)", c: "mint", note: "Both caps let the job stop itself with a partial result, the review rules sit in REVIEW.md, and --append-system-prompt adds the rule without losing the defaults." };
    return { v: "Stops itself, one cap only", c: "butter", note: st.turns
      ? "--max-turns stops the loop, but it limits turns, not dollars. Add --max-budget-usd to cap spend directly."
      : "--max-budget-usd caps spend, but it does not limit turns. Add --max-turns to cap the agentic turns." };
  }

  function draw() {
    toggles();
    highlight();
    timers.forEach(clearTimeout);
    timers = [];
    const o = outcome();
    const pre = $("sim-log");
    pre.innerHTML = "";
    log(o).forEach(([k, t], i) => {
      const s = document.createElement("span");
      s.className = "l-" + k;
      s.textContent = t + "\n";
      pre.appendChild(s);
      timers.push(setTimeout(() => s.classList.add("show"), 90 * i));
    });
    const res = $("sim-res");
    res.innerHTML = o.kind === "stopped"
      ? `<div class="cm">Result: a partial review, saved. It ran ${o.hours}, used ${o.turns} turns, spent about ${o.spend} dollars.</div>`
      : o.kind === "killed"
        ? `<div class="cm miss">Result: none. It ran ${o.hours}, used about ${o.turns} turns, spent about ${o.spend} dollars.</div>`
        : `<div class="cm miss">Result: none yet. It has run ${o.hours}, used ${o.turns} turns, spent about ${o.spend} dollars.</div>`;
    $("sim-s-n").textContent = `about ${o.spend} dollars`;
    $("sim-s").style.width = Math.min(100, 100 * o.spend / 40) + "%";
    $("sim-s").className = o.spend <= 7 ? "full" : "";
    const v = verdict(o);
    $("sim-verdict").className = "box " + v.c;
    $("sim-verdict").innerHTML = `<span class="chip ${v.c}">${v.v}</span> ${v.note}`;
  }

  window.addEventListener("DOMContentLoaded", draw);
})();
