(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };

  // Illustrative sizes, in tokens. Not measurements.
  var TOK = { S: 6000, D: 4000, Q: 200 };
  // Illustrative relative rates per 1,000 tokens. Check the current price list for real numbers.
  var RATE = { full: 1, read: 0.1, write: 1.25 };
  // Six requests in a fixed order, so every run is the same.
  var REQS = [
    { c: "Customer A", q: "q1" }, { c: "Customer A", q: "q2" }, { c: "Customer A", q: "q3" },
    { c: "Customer B", q: "q4" }, { c: "Customer B", q: "q5" }, { c: "Customer A", q: "q6" }
  ];

  var ORDERS = {
    stable: { label: "Stable first", kind: "tools and system, then document, then question", seq: ["S", "D", "Q"] },
    mixed: { label: "Question first", kind: "question, then document, then tools and system", seq: ["Q", "D", "S"] }
  };
  var BPS = {
    q: { label: "After the question", marks: ["Q"] },
    d: { label: "After the document", marks: ["D"] },
    s: { label: "After the stable part", marks: ["S"] },
    two: { label: "Two: after stable part and after document", marks: ["S", "D"] }
  };
  var NAMES = { S: "tools and system prompt", D: "document", Q: "question" };

  var order = "stable", bp = "q", timer = null;

  function blockId(b, r) { return b === "S" ? "S" : b === "D" ? "D:" + r.c : "Q:" + r.q; }

  function simulate(o, b) {
    var seq = ORDERS[o].seq, cache = {}, rows = [];
    var tot = { read: 0, write: 0, full: 0, cost: 0 };
    REQS.forEach(function (r) {
      var prefixes = BPS[b].marks.map(function (m) {
        var cut = seq.indexOf(m), keys = [], toks = 0;
        for (var i = 0; i <= cut; i++) { keys.push(blockId(seq[i], r)); toks += TOK[seq[i]]; }
        return { key: keys.join("|"), toks: toks };
      }).sort(function (a, c) { return a.toks - c.toks; });
      var hit = 0, covered = 0;
      prefixes.forEach(function (p) { if (cache[p.key]) hit = Math.max(hit, p.toks); });
      prefixes.forEach(function (p) { covered = Math.max(covered, p.toks); cache[p.key] = true; });
      var total = TOK.S + TOK.D + TOK.Q;
      var read = hit, write = covered - hit, full = total - covered;
      var cost = (read * RATE.read + write * RATE.write + full * RATE.full) / 1000;
      tot.read += read; tot.write += write; tot.full += full; tot.cost += cost;
      rows.push({ r: r, read: read, write: write, full: full, cost: cost, hit: read > 0 });
    });
    return { rows: rows, tot: tot, base: REQS.length * (TOK.S + TOK.D + TOK.Q) * RATE.full / 1000 };
  }

  function fmt(n) { return n.toLocaleString("en-US"); }
  function f1(n) { return n.toFixed(1); }

  function verdict(o, b, R) {
    var reads = R.tot.read;
    if (o === "mixed") {
      return { c: "rose", v: "Nothing is reused", note: "The question comes first, and it is different on every request. The start of the prompt never matches, so every request after it is a miss, wherever the breakpoint sits. The fix is the order: stable content first." };
    }
    if (b === "q") {
      return { c: "rose", v: "Almost no cache reads", note: "A breakpoint after the question makes the saved prefix include the question, and no later request repeats it. Every request writes to the cache and none reads from it. This is the setup in the exam sample. Cost is " + f1(R.tot.cost) + " units, more than the " + f1(R.base) + " with no caching." };
    }
    if (b === "d") {
      return { c: "butter", v: "Only usually works", note: "It does reuse the prefix, but only within one customer's run of questions. Each new customer pays a full write for the long stable part again, and a document change throws the whole entry away." };
    }
    if (b === "s") {
      return { c: "butter", v: "Only usually works", note: "The stable part is reused for every customer, which is good. But the document is billed at full price on every request, because nothing marks it for reuse." };
    }
    return { c: "mint", v: "Best of these", note: "One breakpoint after the content that never changes, and one after the content that changes a few times a day. The stable part is reused across every customer, and the document is reused across one customer's questions. The model sees the same prompt as before." };
  }

  function buildToggles() {
    var oe = $("cb-order"), be = $("cb-bp");
    oe.innerHTML = ""; be.innerHTML = "";
    Object.keys(ORDERS).forEach(function (k) {
      var x = document.createElement("button");
      x.type = "button"; x.className = "btn" + (k === order ? " on" : "");
      x.innerHTML = ORDERS[k].label + ' <span class="chip">' + ORDERS[k].kind + "</span>";
      x.onclick = function () { order = k; buildToggles(); run(); };
      oe.appendChild(x);
    });
    Object.keys(BPS).forEach(function (k) {
      var x = document.createElement("button");
      x.type = "button"; x.className = "btn" + (k === bp ? " on" : "");
      x.textContent = BPS[k].label;
      x.onclick = function () { bp = k; buildToggles(); run(); };
      be.appendChild(x);
    });
    $("cb-prompt").textContent = "Prompt order: " + ORDERS[order].seq.map(function (b) { return NAMES[b]; }).join(", then ") + ". Breakpoint: " + BPS[bp].label.toLowerCase() + ".";
  }

  function run() {
    if (timer) { clearInterval(timer); timer = null; }
    var R = simulate(order, bp);
    var V = verdict(order, bp, R);
    var i = 0;
    $("cb-log").innerHTML = "<tr><th>Request</th><th>Cache reads</th><th>Cache writes</th><th>Full price</th><th>Cost</th></tr>";
    $("cb-verdict").style.visibility = "hidden";
    ["cb-reads", "cb-writes", "cb-full", "cb-cost"].forEach(function (id) { $(id).textContent = "0"; });
    $("cb-bar").style.width = "0";
    var acc = { read: 0, write: 0, full: 0, cost: 0 };

    function step() {
      if (i >= R.rows.length) {
        clearInterval(timer); timer = null;
        $("cb-verdict").className = "box " + V.c;
        $("cb-verdict").innerHTML = '<span class="chip ' + V.c + '">' + V.v + "</span> " + V.note;
        $("cb-verdict").style.visibility = "visible";
        return;
      }
      var w = R.rows[i];
      acc.read += w.read; acc.write += w.write; acc.full += w.full; acc.cost += w.cost;
      var tr = document.createElement("tr");
      tr.innerHTML = "<td>" + (i + 1) + ". " + w.r.c + ", question " + w.r.q.slice(1) + "</td><td>" + (w.hit ? "<b>" + fmt(w.read) + "</b>" : "0") + "</td><td>" + fmt(w.write) + "</td><td>" + fmt(w.full) + "</td><td>" + f1(w.cost) + "</td>";
      $("cb-log").appendChild(tr);
      $("cb-reads").textContent = fmt(acc.read);
      $("cb-writes").textContent = fmt(acc.write);
      $("cb-full").textContent = fmt(acc.full);
      $("cb-cost").textContent = f1(acc.cost) + " of " + f1(R.base);
      $("cb-bar").style.width = Math.min(100, Math.round(acc.cost / R.base * 100)) + "%";
      $("cb-bar").className = acc.cost > R.base ? "hot" : "";
      i++;
    }
    step();
    timer = setInterval(step, 450);
  }

  buildToggles();
  $("cb-run").onclick = run;
  run();
})();
