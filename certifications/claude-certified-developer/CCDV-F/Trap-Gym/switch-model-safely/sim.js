/* Measure before you switch models: simulator. Deterministic: no randomness, so the same toggles
   always give the same log and a recording can be repeated. All numbers are illustrative. */
(function () {
  const SCEN = {
    tier: {
      label: "Smaller tier for a labeling step", kind: "Cheaper", tone: "mint",
      what: "move the live labeling step from the largest tier to a smaller tier",
      oldQ: 94, newQ: 93, oldCost: 1200, newCost: 400, oldLat: 2.0, newLat: 0.8,
      regress: 4, gains: 5, regressWhat: "odd uploads the big tier labeled correctly",
      budget: 600, latMax: 1.5, qBar: 92, regMax: 6,
      clears: true,
    },
    version: {
      label: "Newer version of the same tier", kind: "Newer", tone: "butter",
      what: "move the review step to a newer version of the same tier",
      oldQ: 94, newQ: 95, oldCost: 1200, newCost: 1200, oldLat: 2.0, newLat: 2.1,
      regress: 11, gains: 22, regressWhat: "cases whose answer format changed and now breaks the next step",
      budget: 1300, latMax: 2.5, qBar: 92, regMax: 6,
      clears: false,
    },
  };
  const TOG = {
    g: { label: "Golden set run on both" },
    c: { label: "Binding constraint stated" },
    s: { label: "Staged rollout" },
  };
  const $ = (id) => document.getElementById(id);
  let sc = "tier";
  let on = { g: false, c: false, s: false };

  function buttons(boxId, items, isOn, set) {
    const box = $(boxId); box.innerHTML = "";
    Object.entries(items).forEach(([k, v]) => {
      const b = document.createElement("button");
      b.className = "btn" + (isOn(k) ? " on" : "");
      b.innerHTML = v.label + (v.kind ? ` <span class="chip ${v.tone}">${v.kind}</span>` : "");
      b.onclick = () => { set(k); draw(); };
      box.appendChild(b);
    });
  }
  function tog() {
    const box = $("sim-t"); box.innerHTML = "";
    Object.entries(TOG).forEach(([k, v]) => {
      const b = document.createElement("button");
      b.className = "btn" + (on[k] ? " on" : "");
      b.setAttribute("aria-pressed", on[k] ? "true" : "false");
      b.textContent = v.label + ": " + (on[k] ? "on" : "off");
      b.onclick = () => { on[k] = !on[k]; draw(); };
      box.appendChild(b);
    });
  }
  const money = (x) => "$" + x.toLocaleString("en-US");

  function row(label, text, tone) {
    return `<tr><td><b>${label}</b></td><td><span class="chip ${tone}">${text[0]}</span> ${text[1]}</td></tr>`;
  }

  function draw() {
    buttons("sim-s", SCEN, (k) => k === sc, (k) => (sc = k));
    tog();
    const S = SCEN[sc];
    const rows = [];

    // Quality
    if (on.g) rows.push(row("Quality", ["Measured", `On the same 300 fixed cases: old ${S.oldQ}%, new ${S.newQ}%.`], "mint"));
    else rows.push(row("Quality", ["Not measured", "Nobody ran the same cases on both. The team is going by the price list and a feeling that it should be fine."], "rose"));

    // Regressions
    if (on.g) rows.push(row("Regressions", ["Found " + S.regress, `${S.regress} cases the old model passed now fail (${S.regressWhat}). ${S.gains} cases went the other way. An average alone would have hidden this.`], "mint"));
    else rows.push(row("Regressions", ["Missed " + S.regress, `${S.regress} cases that used to pass now fail. Nobody sees them until users do.`], "rose"));

    // Cost and latency
    rows.push(row("Cost and latency", ["Known", `Cost ${money(S.oldCost)} to ${money(S.newCost)} a month. Reply time ${S.oldLat.toFixed(1)} s to ${S.newLat.toFixed(1)} s. Prices and times are quick to read, so they are known either way.`], "peri"));

    // Bar
    let bar;
    if (on.c) bar = ["Stated", `Budget ${money(S.budget)} a month, reply under ${S.latMax} s, quality at least ${S.qBar}%, no more than ${S.regMax} regressions. These example limits were written down before the test.`];
    else bar = ["Not stated", "There is no line to compare against. Any number can be argued to look fine."];
    rows.push(row("The bar", bar, on.c ? "mint" : "butter"));

    // Rollout
    if (on.s) rows.push(row("Rollout", ["Staged", "A small share of traffic goes first, the old setup stays ready, and the team watches before widening."], "mint"));
    else rows.push(row("Rollout", ["All at once", "Everyone moves on day one. Going back needs a new release."], "butter"));

    $("sim-log").innerHTML = `<table>${rows.join("")}</table>`;

    // Verdict
    let tone, chip, text;
    const bad = !S.clears;
    if (!on.g) {
      tone = "rose"; chip = "Switched on a guess";
      text = on.s
        ? `Only a small share of users hit the ${S.regress} missed regressions, which limits the damage. But the team still has no evidence, so the real quality is learned from complaints.`
        : `All users meet the ${S.regress} missed regressions at once. ${on.c ? "The limits are written down, but nothing was measured against them." : "No test and no limit, so the team cannot even say whether it went wrong."}`;
    } else if (!on.c) {
      tone = "butter"; chip = "Measured, but nothing to measure against";
      text = `The numbers exist, yet without a stated limit the team cannot say if ${S.newQ}% and ${S.regress} regressions are acceptable. Cost usually wins the argument. Write down the budget, speed and quality limits first.`;
    } else if (bad) {
      tone = on.s ? "mint" : "mint"; chip = "Hold the switch";
      text = `The golden set shows ${S.regress} regressions, more than the ${S.regMax} allowed, even though the average rose to ${S.newQ}%. The team keeps the old version, fixes the format problem, and runs the same cases again. A newer version is a candidate, not a decision.`;
    } else if (!on.s) {
      tone = "butter"; chip = "Good evidence, risky release";
      text = `The smaller tier clears every limit: ${S.newQ}% quality, ${S.regress} regressions, ${money(S.newCost)} a month. The decision is sound. Moving everyone at once leaves no cheap way back if real traffic differs from the 300 cases. Stage it.`;
    } else {
      tone = "mint"; chip = "Best fit";
      text = `Evidence, a written bar and a staged rollout. The smaller tier clears the limits on the golden set, goes to a small share first, and the old setup stays ready. Cost falls from ${money(S.oldCost)} to ${money(S.newCost)} with the quality limit checked.`;
    }
    $("sim-verdict").className = "box " + tone;
    $("sim-verdict").innerHTML = `<span class="chip ${tone}">${chip}</span> ${text}`;
  }

  window.addEventListener("DOMContentLoaded", draw);
})();
