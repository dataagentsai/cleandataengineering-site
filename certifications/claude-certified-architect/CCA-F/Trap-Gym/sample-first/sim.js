/* Check small before you scale: simulator. Deterministic: there is no randomness at all, so the same
   switches always give the same numbers and a recording can be repeated. All volumes, prices, times and
   rates are illustrative, chosen to show the shape the exam guide describes (4.5, 4.6, 5.5): refine the
   prompt on a sample before a large batch; batch is 50% cheaper, up to 24 hours, no latency promise;
   resubmit only failed custom_ids with the cause fixed; calibrate self-reported confidence on labelled
   sets; use stratified sampling by document type and field to find silent errors in the confident group. */
(function () {
  const N = 10000;            // invoices to extract overnight
  const SAMPLE_N = 200;       // invoices in the sample
  const PER_ITEM = 0.06;      // illustrative $ per invoice at the standard (synchronous) price
  const DEADLINE_H = 24;      // results are needed by the next morning
  // Illustrative first-pass failures: oversized invoices and a vague prompt.
  const FAIL_RAW = 3100, FAIL_REFINED = 300;
  // Illustrative hours. A real batch has no latency promise; these are fixed examples.
  const BATCH_H = { all: 15, big: 12, small: 3 };
  const SYNC_H = { all: 6, big: 2, small: 0.5 };
  const SAMPLE_H = 1;

  const TYPES = [
    { k: "typed", label: "Typed PDFs", vol: 7000, err: 0.02 },
    { k: "scan", label: "Scanned pages", vol: 2500, err: 0.06 },
    { k: "photo", label: "Phone photos", vol: 500, err: 0.30 },
  ];
  // Share of each type's wrong values that end up with a person, for each way of routing.
  const CATCH = {
    none:    { typed: 0,    scan: 0,    photo: 0 },
    uncal:   { typed: 0.5,  scan: 0.5,  photo: 0.1 },   // overconfident on photos, nobody checked
    cal:     { typed: 0.9,  scan: 0.9,  photo: 0.55 },  // cutoffs set on a labelled set
    calType: { typed: 0.9,  scan: 0.9,  photo: 0.95 },  // plus a stratified look at each type
    uncalType: { typed: 0.5, scan: 0.5, photo: 0.95 },
  };
  const REVIEW_SHARE = { none: 0, uncal: 0.12, cal: 0.08, calType: 0.10, uncalType: 0.14 };

  const SWITCHES = [
    { k: "sample", label: "Refine the prompt on a sample first", hint: "200 invoices, called directly, before the big run" },
    { k: "batch", label: "Submit the big run as a batch", hint: "half price, but up to 24 hours" },
    { k: "conf", label: "Claude reports confidence with each finding", hint: "a score next to every value" },
    { k: "calib", label: "Calibrate the cutoffs on labelled data", hint: "people-checked answers decide what “confident” means" },
    { k: "strat", label: "Sample the confident group by document type", hint: "check each type's confident values, not a random tenth" },
  ];
  const S = { sample: false, batch: false, conf: false, calib: false, strat: false };

  const $ = (id) => document.getElementById(id);
  const n0 = (x) => Math.round(x).toLocaleString("en-GB");
  const money = (x) => "$" + n0(x);
  const hrs = (h) => (h < 1 ? Math.round(h * 60) + " min" : (Math.round(h * 10) / 10) + " h");

  function route() {
    if (!S.conf) return "none";
    if (S.calib) return S.strat ? "calType" : "cal";
    return S.strat ? "uncalType" : "uncal";
  }

  function model() {
    const fails = S.sample ? FAIL_REFINED : FAIL_RAW;
    const price = S.batch ? 0.5 : 1;
    const H = S.batch ? BATCH_H : SYNC_H;
    const first = N * PER_ITEM * price;
    const redo = fails * PER_ITEM * price;
    const samp = S.sample ? SAMPLE_N * PER_ITEM : 0;
    const cost = first + redo + samp;
    const rework = fails * PER_ITEM * price;           // what the failed items cost to run twice
    const hours = (S.sample ? SAMPLE_H : 0) + H.all + (fails > 1000 ? H.big : H.small);
    const r = route(), c = CATCH[r];
    const rows = TYPES.map((t) => {
      const wrong = t.vol * t.err;
      return { t, wrong, silent: wrong * (1 - c[t.k]) };
    });
    const silent = rows.reduce((s, x) => s + x.silent, 0);
    const reviewed = N * REVIEW_SHARE[r];
    return { fails, price, cost, redo, rework, samp, hours, rows, silent, reviewed, r, late: hours > DEADLINE_H };
  }

  function verdict(o) {
    const worst = o.rows.slice().sort((a, b) => b.silent - a.silent)[0];
    if (!S.sample && S.batch) return ["Fails after 24 hours: " + n0(o.fails) + " items to redo", "rose",
      "The big batch went in with an untested prompt. Nothing was learned until the results came back, a day later, and the failed items must now go round again. A small sample would have shown this in an hour."];
    if (!S.batch) return ["Full price for an overnight job", "butter",
      "It finishes early, and the checks below still apply. But nobody is waiting on this run, so half the cost was available. The earlier trap, " + "batch or now, covers when to use it."];
    if (!S.conf) return ["Nothing routes review", "rose",
      "The run is on time and cheap, but every wrong value goes straight to customers. Ask Claude for a confidence score with each finding, so review can be pointed at the doubtful values."];
    if (!S.calib) return ["Confidence cannot be trusted yet", "rose",
      "The scores are only Claude's own guess. Nobody has checked them against labelled answers, so confident values are often wrong. Phone photos are the worst: " + n0(worst.silent) + " wrong values still reach customers." +
      (S.strat ? " Sampling by type found the weak spot, but the cutoffs for the other types are still guesses." : "")];
    if (!S.strat) return ["Silent errors in one document type", "butter",
      "Calibration made the scores mean something overall. But the confident group still hides errors where one type is weak: " + n0(worst.silent) + " wrong " + worst.t.label.toLowerCase() + " values pass unseen. Only sampling each type separately shows it."];
    return ["Best fit (exam answer)", "mint",
      "Sample first, one batch at half price, confidence with each finding, cutoffs calibrated on labelled data, and the confident group sampled by type. Weak types go to people, and the rest is measured, not assumed."];
  }

  function log(o) {
    const L = [];
    if (S.sample) L.push(`Sample: ${SAMPLE_N} invoices called directly (${money(o.samp)}). Chunking oversized invoices and tightening the prompt cut first-pass failures to about ${n0(FAIL_REFINED)}.`);
    else L.push(`No sample. The prompt is used as written, and about ${n0(FAIL_RAW)} invoices are oversized or vaguely handled.`);
    L.push(S.batch ? `Batch: ${n0(N)} requests, each with a custom_id, at half price. Results in about ${hrs(BATCH_H.all)} this run (no promise, up to 24 h).` : `Direct calls: ${n0(N)} requests at full price, in about ${hrs(SYNC_H.all)}.`);
    L.push(S.sample ? `Resubmit only the ${n0(o.fails)} failed custom_ids with the cause fixed. The rest are kept. Cost ${money(o.redo)}.` : `${S.batch ? "A day later, the " : "The "}${n0(o.fails)} failures show up. Resubmit those custom_ids, now with the fix. Cost ${money(o.redo)}.`);
    if (!S.conf) L.push("No confidence scores, so nothing tells review where to look.");
    else if (!S.calib) L.push("Confidence scores come with each finding, but the cutoffs are guesses. About 12% go to people.");
    else L.push("Cutoffs were set against a labelled validation set, so a score now means roughly what it says. About " + Math.round(REVIEW_SHARE[o.r] * 100) + "% go to people.");
    if (S.conf && S.strat) L.push("A stratified sample of the confident group, by document type, found phone photos wrong far more often than the rest. They now go to people.");
    else if (S.conf) L.push("The confident group is not sampled by type, so a weak type can hide inside it.");
    L.push(`Total time ${hrs(o.hours)}${o.late ? ", past the 24-hour deadline. A day is lost." : ", inside the 24-hour deadline."}`);
    return L;
  }

  function draw() {
    const box = $("sim-t");
    box.innerHTML = "";
    SWITCHES.forEach((s) => {
      const b = document.createElement("button");
      b.className = "btn" + (S[s.k] ? " on" : "");
      b.setAttribute("aria-pressed", S[s.k] ? "true" : "false");
      b.innerHTML = `${s.label}: <b>${S[s.k] ? "On" : "Off"}</b>`;
      b.title = s.hint;
      b.onclick = () => { S[s.k] = !S[s.k]; draw(); };
      box.appendChild(b);
    });
    ["box-sample", "box-batch", "box-conf", "box-calib", "box-strat"].forEach((id) => {
      const e = $(id), k = id.slice(4);
      if (e) e.setAttribute("stroke-width", S[k] ? "4" : "1.5");
    });
    const o = model();
    $("sim-cost").textContent = money(o.cost);
    $("sim-costsub").textContent = `Failed items run twice: ${money(o.rework)} of that. Running all of it at full price with no failures would be ${money(N * PER_ITEM)}.`;
    $("sim-redo").textContent = n0(o.fails);
    $("sim-redosub").textContent = S.sample ? "failed items resubmitted, after the cause was fixed" : "failed items resubmitted, found only after the run";
    $("sim-time").textContent = hrs(o.hours);
    $("sim-timesub").textContent = o.late ? "A day lost: finishes after the 24-hour deadline." : "Inside the 24-hour deadline.";
    $("sim-silent").textContent = n0(o.silent);
    $("sim-silentsub").textContent = `wrong values reaching customers. ${n0(o.reviewed)} of ${n0(N)} invoices go to people.`;
    $("sim-types").innerHTML = o.rows.map((x) => `<tr><td>${x.t.label} <span>(${n0(x.t.vol)})</span></td><td>${n0(x.wrong)}</td><td class="${x.silent > 40 ? "r" : x.silent > 15 ? "y" : "g"}">${n0(x.silent)}</td></tr>`).join("");
    $("sim-log").innerHTML = log(o).map((l) => `<li>${l}</li>`).join("");
    const v = verdict(o);
    $("sim-verdict").className = "box " + v[1];
    $("sim-verdict").innerHTML = `<span class="chip ${v[1]}">${v[0]}</span> ${v[2]}`;
  }

  window.addEventListener("DOMContentLoaded", () => {
    $("sim-reset").onclick = () => { Object.keys(S).forEach((k) => (S[k] = false)); draw(); };
    draw();
  });
  window.SIM_DEBUG = { model, verdict, S };
})();
