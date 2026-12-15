/* Tool description simulator. Deterministic: the same choices always give the same 100 replays,
   so it can be repeated. The rates are illustrative, chosen to show the shape the exam guide and
   official sample 3 describe. They are not measurements. */
(function () {
  const N = 100;
  const REQS = {
    name: { label: "Customer gives a name", text: "Where is my order? My name is Priya Shah." },
    id:   { label: "Customer gives an order id", text: "Where is order A-48213?" },
  };
  const DESCS = {
    none:  { label: "Description: none", effort: 0, cost: "nothing written" },
    clear: { label: "Description: says what the id is and where it comes from", effort: 1, cost: "edit one tool definition" },
  };
  const REMS = {
    off: { label: "Prompt reminder: off", cost: "nothing written" },
    on:  { label: "Prompt reminder: on", cost: "one line in the system prompt, sent on every call" },
  };
  const SHAPES = {
    raw:     { label: "Response: raw dump", cost: "the tool returns the whole record" },
    trimmed: { label: "Response: trimmed fields", cost: "edit the tool to return four fields" },
  };
  const TOOLDEF = {
    none: `get_order_status
  description: "Looks up an order."
  parameters:
    order_id (string, required)`,
    clear: `get_order_status
  description: "Looks up the status of one order. Needs the
    order id. If the customer has not given one, ask for it.
    Never pass a name."
  parameters:
    order_id (string, required): "The order id from the order
      lookup or the customer's confirmation email. Letters,
      a dash, then digits, for example A-48213. It is not
      the customer's name."`,
  };
  const REMTEXT = "Always use the order id, never a customer name, when you call a tool.";

  // Rate of calls made with the wrong argument (the customer's name).
  const WRONG = {
    name: { none: { off: .62, on: .46 }, clear: { off: .06, on: .04 } },
    id:   { none: { off: .04, on: .03 }, clear: { off: .01, on: .01 } },
  };
  const LEAK = { raw: .18, trimmed: 0 }; // share of answered replies that quote an internal field

  function counts(req, d, r, s) {
    const miss = Math.round(WRONG[req][d][r] * N);
    const left = N - miss;
    let askShare = 0;
    if (req === "name") askShare = d === "clear" ? .9 : (r === "on" ? .1 : 0);
    const ask = Math.round(left * askShare);
    const answered = left - ask;
    const leak = Math.round(answered * LEAK[s]);
    return { miss, ask, leak, ok: answered - leak, good: ask + answered - leak };
  }

  function rng(seedStr) {
    let h = 1779033703 ^ seedStr.length;
    for (let i = 0; i < seedStr.length; i++) { h = Math.imul(h ^ seedStr.charCodeAt(i), 3432918353); h = (h << 13) | (h >>> 19); }
    let a = h >>> 0;
    return function () { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }

  function cellsFor(c, seed) {
    const s = [];
    for (let i = 0; i < c.ok; i++) s.push("ok");
    for (let i = 0; i < c.ask; i++) s.push("ask");
    for (let i = 0; i < c.leak; i++) s.push("leak");
    for (let i = 0; i < c.miss; i++) s.push("miss");
    const r = rng(seed);
    for (let i = s.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [s[i], s[j]] = [s[j], s[i]]; }
    return s;
  }

  const RAW = `{ "id": "A-48213", "status": "shipped", "items": [...], "delivery_date": "Thu 17 Dec", "refund_eligible": true, "payment": {...}, "warehouse_code": "WH-7Q", "internal_notes": "...", ... about 200 fields in all }`;
  const TRIM = `{ "status": "shipped", "items": [...], "delivery_date": "Thu 17 Dec", "refund_eligible": true }`;

  function log(req, d, r, s) {
    const L = [];
    const add = (k, t) => L.push({ k, t });
    add("customer", REQS[req].text);
    const wrongName = req === "name" && d === "none";
    if (wrongName) {
      add("call", `get_order_status(order_id="Priya Shah")`);
      add("error", `No order found with id "Priya Shah".`);
      if (r === "on") add("note", "The reminder is in the prompt. Claude follows it on some replays and still calls with the name on others.");
      add("agent", `"I am sorry, I cannot find your order."`);
      add("note", "The order exists. Claude never had the id and was never told where to get it.");
      return L;
    }
    if (req === "name") {
      add("agent", `"Could you give me your order id? It looks like A-48213 and is in your confirmation email."`);
      add("customer", "It is A-48213.");
    }
    add("call", `get_order_status(order_id="A-48213")`);
    add("result", s === "raw" ? RAW : TRIM);
    if (s === "raw") {
      add("agent", `"Your order shipped and arrives Thu 17 Dec. It left warehouse WH-7Q."`);
      add("note", "On some replays Claude repeats an internal field to the customer, and every reply reads about 200 fields first.");
    } else {
      add("agent", `"Your order shipped and arrives Thu 17 Dec. You can still ask for a refund."`);
    }
    return L;
  }

  function verdict(req, d, r, s, c) {
    if (req === "name" && d === "none") {
      return { c: "rose", v: "Treating the symptom", t: r === "on"
        ? "The reminder lowers the misses a little, but the tool still says nothing about what its argument is. Fix the description."
        : "Claude was never told what order_id is, so it passes the name. Nothing else here can fix that." };
    }
    if (d === "none" && c.miss > 3) return { c: "rose", v: "Still guessing", t: "The description is still the one-liner. Misses stay." };
    if (s === "raw") return { c: "butter", v: "Half fixed", t: "The argument is right now. The raw dump is a second problem: slow replies and leaked fields. Shape the result in the tool." };
    if (d === "none") return { c: "butter", v: "Fine here only", t: "When the customer gives the id, the one-liner mostly works. Try the name request." };
    return { c: "mint", v: "Right fix", t: "The description says what the id is and where it comes from, and the tool returns only what Claude needs." };
  }

  const $ = (id) => document.getElementById(id);
  let q = "name", d = "none", r = "off", s = "raw", timer = null;

  function buttons(boxId, items, current, set) {
    const box = $(boxId);
    box.innerHTML = "";
    Object.entries(items).forEach(([k, v]) => {
      const x = document.createElement("button");
      x.className = "btn" + (k === current ? " on" : "");
      x.textContent = v.label;
      x.onclick = () => { set(k); draw(); };
      box.appendChild(x);
    });
  }

  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  function draw() {
    buttons("sim-q", REQS, q, (k) => (q = k));
    buttons("sim-d", DESCS, d, (k) => (d = k));
    buttons("sim-r", REMS, r, (k) => (r = k));
    buttons("sim-s", SHAPES, s, (k) => (s = k));
    ["box-desc", "box-prompt", "box-result"].forEach((id) => {
      const e = $(id);
      if (e) e.setAttribute("stroke-width", "1.5");
    });
    $("box-desc").setAttribute("stroke-width", d === "clear" ? "4" : "1.5");
    $("box-prompt").setAttribute("stroke-width", r === "on" ? "4" : "1.5");
    $("box-result").setAttribute("stroke-width", s === "trimmed" ? "4" : "1.5");
    run();
  }

  function run() {
    clearTimeout(timer);
    const c = counts(q, d, r, s), grid = $("sim-grid");
    grid.innerHTML = "";
    const cells = cellsFor(c, q + d + r + s).map((k) => { const e = document.createElement("i"); e.dataset.s = k; grid.appendChild(e); return e; });
    let i = 0;
    (function step() {
      for (let k = 0; k < 10 && i < N; k++, i++) cells[i].className = cells[i].dataset.s;
      if (i < N) timer = setTimeout(step, 30);
    })();
    $("sim-def").textContent = TOOLDEF[d] + (r === "on" ? "\n\nSystem prompt adds:\n  \"" + REMTEXT + "\"" : "");
    let t = `<b>${c.good}</b> of 100 replies were good`;
    const parts = [];
    if (c.ask) parts.push(`<b>${c.ask}</b> asked the customer for the id first`);
    if (c.leak) parts.push(`<b>${c.leak}</b> answered but quoted an internal field`);
    if (c.miss) parts.push(`<b>${c.miss}</b> called with the wrong argument and got an error`);
    $("sim-tally").innerHTML = t + (parts.length ? " · " + parts.join(" · ") : "");
    $("sim-effort").innerHTML = `Cost of this setup: ${DESCS[d].cost}; ${REMS[r].cost}; ${SHAPES[s].cost}.`;
    $("sim-log").innerHTML = log(q, d, r, s).map((x) => `<div class="ln ${x.k}"><b>${x.k}</b> ${esc(x.t)}</div>`).join("");
    const v = verdict(q, d, r, s, c);
    $("sim-verdict").className = "box " + v.c;
    $("sim-verdict").innerHTML = `<span class="chip ${v.c}">${v.v}</span> ${v.t}`;
    let rows = "";
    ["none", "clear"].forEach((dd) => ["off", "on"].forEach((rr) => ["raw", "trimmed"].forEach((ss) => {
      const x = counts(q, dd, rr, ss);
      const cur = dd === d && rr === r && ss === s;
      rows += `<tr${cur ? ' class="cur"' : ""}><td>${DESCS[dd].label.replace("Description: ", "")}</td><td>${rr === "on" ? "on" : "off"}</td><td>${ss === "raw" ? "raw dump" : "trimmed"}</td><td><span class="bar"><span style="width:${x.good}%"></span></span> ${x.good}</td></tr>`;
    })));
    $("sim-all").innerHTML = `<tr><th>Description</th><th>Reminder</th><th>Response</th><th>Good replies of 100</th></tr>${rows}`;
  }

  window.addEventListener("DOMContentLoaded", draw);
})();
