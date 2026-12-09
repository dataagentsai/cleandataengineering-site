/* Worst-case load simulator: Power BI on Redshift, an S3 lakehouse, or Databricks.
   A MODEL, not a measurement. Every number is an assumption you can edit. */
(function () {
  var $ = function (id) { return document.getElementById(id); };

  // Presets: engine behaviour assumptions. Replace with numbers you measure (see the test plan page).
  var ENGINES = {
    redshift:  { name: "Redshift Serverless",        slots: 15, svc: 0.8, maxClusters: 4,  scaleDelay: 20, cold: 0,  rate: 0.375, unit: "RPU-hour", units: 32,  note: "Concurrency scaling adds clusters after queries queue." },
    athena:    { name: "Athena (S3 Tables, on demand)", slots: 20, svc: 3.0, maxClusters: 1,  scaleDelay: 0,  cold: 0,  rate: 5.0,   unit: "TB scanned", perQueryTB: 0.002, note: "Account query quota is the ceiling; no warm cache between queries." },
    databricks:{ name: "Databricks SQL serverless",  slots: 10, svc: 0.8, maxClusters: 4,  scaleDelay: 15, cold: 5,  rate: 0.70,  unit: "DBU",       dbuPerHour: 24, note: "Medium warehouse. Queues first, then adds clusters; cold start if idle." },
    pbi_import:{ name: "Power BI Import / Direct Lake (in memory)", slots: 40, svc: 0.15, maxClusters: 1, scaleDelay: 0, cold: 0, rate: 0, unit: "capacity", note: "Answered from memory inside Power BI; the engine is not touched." }
  };

  function simulate(p) {
    // Each user opens a page at a random time inside the rush window; the page sends
    // visuals*queriesPerVisual queries, but Power BI only lets `pbiParallel` of them run at once per user.
    var e = Object.assign({}, p.engine), rnd = mulberry(7);
    if (e.name.indexOf("Athena") === 0 && p.q200) e.slots = 200;
    var queries = [], u, v;
    for (u = 0; u < p.users; u++) {
      var t0 = rnd() * p.window;
      var n = Math.max(1, Math.round(p.visuals * p.qpv));
      for (v = 0; v < n; v++) queries.push({ user: u, t: t0, wave: Math.floor(v / p.pbiParallel), n: n });
    }
    queries.sort(function (a, b) { return a.t - b.t; });
    // Waves: a user's next wave is released when its previous wave finishes (approximated by chaining).
    var clusters = 1, slotsPerCluster = e.slots, busy = [], queue = [], t = 0, done = 0, total = queries.length;
    var finish = {}; var pageDone = new Array(p.users).fill(0);
    var pending = queries.slice(); var events = 0; var lastScale = 0; var awake = e.cold === 0 || p.warm;
    var coldUntil = awake ? 0 : e.cold; var queued = 0; var maxQueue = 0; var engineBusySec = 0; var peakClusters = 1;
    var userWave = new Array(p.users).fill(0), userInFlight = new Array(p.users).fill(0), userBacklog = [];
    for (u = 0; u < p.users; u++) userBacklog.push([]);
    var step = 0.1, T = p.window + 600;
    var arrivals = pending.slice(), ai = 0;
    var running = []; // {end, user}
    for (t = 0; t < T && done < total; t += step) {
      // new arrivals go into the user's backlog; Power BI releases at most pbiParallel per user
      while (ai < arrivals.length && arrivals[ai].t <= t) { userBacklog[arrivals[ai].user].push(arrivals[ai]); ai++; }
      for (u = 0; u < p.users; u++) {
        while (userBacklog[u].length && userInFlight[u] < p.pbiParallel) {
          var q = userBacklog[u].shift(); userInFlight[u]++; q.ready = t; queue.push(q);
        }
      }
      // autoscale
      if (queue.length > 0 && clusters < e.maxClusters && t - lastScale >= e.scaleDelay && t >= coldUntil) { clusters++; lastScale = t; if (clusters > peakClusters) peakClusters = clusters; }
      if (queue.length === 0 && running.length === 0 && clusters > 1 && t - lastScale > 120) { clusters--; lastScale = t; }
      // finish
      for (var r = running.length - 1; r >= 0; r--) {
        if (running[r].end <= t) { var q2 = running.splice(r, 1)[0]; done++; userInFlight[q2.user]--; pageDone[q2.user] = Math.max(pageDone[q2.user], t - q2.arrive); }
      }
      // start
      var cap = clusters * slotsPerCluster;
      while (queue.length && running.length < cap && t >= coldUntil) {
        var qq = queue.shift(); var jitter = 0.6 + rnd() * 0.8;
        var s = e.svc * jitter * (p.heavy ? 3 : 1);
        running.push({ end: t + s, user: qq.user, arrive: qq.t }); engineBusySec += s;
      }
      if (queue.length > maxQueue) maxQueue = queue.length;
    }
    var lat = pageDone.filter(function (x) { return x > 0; }).sort(function (a, b) { return a - b; });
    function pct(x) { return lat.length ? lat[Math.min(lat.length - 1, Math.floor(lat.length * x))] : 0; }
    return { p50: pct(0.5), p95: pct(0.95), max: lat.length ? lat[lat.length - 1] : 0, maxQueue: maxQueue, peakClusters: peakClusters,
             queries: total, engineBusySec: engineBusySec, finished: done === total, spanSec: t, lat: lat };
  }

  function mulberry(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

  function monthlyCost(key, p, r) {
    var e = ENGINES[key];
    var queriesPerDay = p.dailyViewers * p.pagesPerViewer * Math.max(1, Math.round(p.visuals * p.qpv));
    var perMonth = queriesPerDay * 22;
    if (key === "athena") return perMonth * e.perQueryTB * e.rate * (p.heavy ? 3 : 1);
    var busyHours = (perMonth * e.svc * (p.heavy ? 3 : 1)) / 3600 / Math.max(1, e.slots * 0.35);
    var floor = p.hoursOpen * 22;                   // hours the engine must be awake
    var hours = Math.max(busyHours, floor * (p.autoStop ? 0.35 : 1));
    if (key === "redshift") return hours * e.units * e.rate;
    if (key === "databricks") return hours * e.dbuPerHour * e.rate;
    return 0;
  }

  function read() {
    return {
      mode: $("mode").value, arch: $("arch").value,
      users: +$("users").value, visuals: +$("visuals").value, qpv: +$("qpv").value,
      pbiParallel: +$("par").value, window: +$("win").value,
      q200: $("q200").checked, heavy: $("heavy").checked, warm: $("warm").checked, autoStop: $("astop").checked,
      dailyViewers: +$("dv").value, pagesPerViewer: +$("ppv").value, hoursOpen: +$("ho").value
    };
  }

  function bar(label, val, max, color, suffix) {
    var w = Math.max(2, Math.round(val / Math.max(max, 1) * 100));
    return '<div style="display:flex;align-items:center;gap:10px;margin:5px 0"><div style="width:170px;font-size:14px">' + label +
      '</div><div style="flex:1;border:1.5px solid #111;border-radius:8px;height:22px;background:#fff;position:relative"><div style="width:' + w +
      '%;height:100%;background:' + color + ';border-radius:6px"></div></div><div style="width:110px;font-size:14px;font-weight:700">' + suffix + '</div></div>';
  }

  function run() {
    var p = read();
    var archEngine = { redshift: "redshift", lake: "athena", dbx: "databricks" }[p.arch];
    var useMemory = p.mode === "import" || p.mode === "directlake";
    var key = useMemory ? "pbi_import" : archEngine;
    var e = ENGINES[key];
    var warnings = [];
    p.engine = e;
    if (p.mode === "directlake" && p.arch !== "dbx") warnings.push("Direct Lake reads Delta/Iceberg files through OneLake. On Redshift it does not apply; on an S3 lakehouse it needs a OneLake shortcut across clouds.");
    if (p.mode === "directlake" && p.arch === "dbx") warnings.push("Direct Lake on Databricks on AWS crosses clouds (S3 to Fabric): check egress cost and the current shortcut or mirroring status.");
    var r = simulate(p);
    var maxLat = Math.max(r.p95, 10);
    var html = '<h3>Result for ' + (useMemory ? 'Power BI memory (Import or Direct Lake)' : e.name) + '</h3>';
    html += bar("Typical page (p50)", r.p50, maxLat, "#A3B5DF", r.p50.toFixed(1) + " s");
    html += bar("Slowest 5% (p95)", r.p95, maxLat, r.p95 > 10 ? "#E6BFD2" : "#A3B5DF", r.p95.toFixed(1) + " s");
    html += bar("Longest queue", r.maxQueue, Math.max(r.maxQueue, 20), "#FFD98A", r.maxQueue + " queries");
    html += bar("Clusters used", r.peakClusters, e.maxClusters, "#FFD98A", r.peakClusters + " of " + e.maxClusters);
    var verdict = r.p95 > 15 ? "Users will complain: the burst queues. Pre-aggregate, switch hot pages to Import, or raise the ceiling." :
      r.p95 > 6 ? "Slow but usable. Watch it at your real peak." : "Comfortable at this load.";
    html += '<p class="verdict"><b>' + verdict + '</b></p>';
    html += '<p>Queries in the burst: ' + r.queries + '. Engine work: ' + Math.round(r.engineBusySec) + ' s.</p>';
    $("out").innerHTML = html;
    var warn = warnings.map(function (w) { return '<li>' + w + '</li>'; }).join("");
    $("warn").innerHTML = warn ? '<ul>' + warn + '</ul>' : "";

    // Cost table for every arrangement with the same usage
    var rows = [
      ["Import (Power BI memory) + Redshift for refresh", "redshift", "import"],
      ["DirectQuery to Redshift", "redshift", "dq"],
      ["DirectQuery to Athena on S3 Tables", "athena", "dq"],
      ["Import + Databricks for refresh", "databricks", "import"],
      ["DirectQuery to Databricks SQL", "databricks", "dq"]
    ];
    var out = '<table class="t"><tr><th>Arrangement</th><th>Engine cost per month (model)</th></tr>';
    rows.forEach(function (rw) {
      var c;
      if (rw[2] === "import") { var e2 = ENGINES[rw[1]]; c = 14.7 * (rw[1] === "redshift" ? e2.units * e2.rate : e2.dbuPerHour * e2.rate) * (p.heavy ? 3 : 1); }
      else c = monthlyCost(rw[1], p, null);
      out += '<tr><td>' + rw[0] + '</td><td class="v">$' + Math.round(c).toLocaleString() + '</td></tr>';
    });
    out += '</table><p style="font-size:13.5px;color:#555">Power BI licences are not included. Assumptions: Import = 4 refreshes a day of 10 minutes; Redshift 32 RPU at $0.375; Databricks Medium (24 DBU) at $0.70; Athena 2 GB scanned per query at $5 per TB; engines awake 35% of the hours when auto-stop is on. List prices as of Dec 2026, confirm before use.</p>';
    $("cost").innerHTML = out;
  }

  function applyPreset(name) {
    var P = {
      calm:  { users: 20, visuals: 8, qpv: 1.2, par: 6, win: 120, heavy: false },
      rush:  { users: 200, visuals: 20, qpv: 1.3, par: 6, win: 60, heavy: false },
      worst: { users: 400, visuals: 40, qpv: 1.5, par: 6, win: 30, heavy: true }
    }[name];
    $("users").value = P.users; $("visuals").value = P.visuals; $("qpv").value = P.qpv; $("par").value = P.par; $("win").value = P.win; $("heavy").checked = P.heavy;
    run();
  }

  document.addEventListener("DOMContentLoaded", function () {
    ["q200", "mode", "arch", "users", "visuals", "qpv", "par", "win", "heavy", "warm", "astop", "dv", "ppv", "ho"].forEach(function (id) { $(id).addEventListener("input", run); $(id).addEventListener("change", run); });
    document.querySelectorAll("[data-preset]").forEach(function (b) { b.addEventListener("click", function () { applyPreset(b.getAttribute("data-preset")); }); });
    applyPreset("rush");
  });
})();
