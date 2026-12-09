/* All-paths simulator: data movement, data processed and monthly cost for every route from raw S3 to Power BI.
   A MODEL, not a measurement. Every rate and behaviour below is an assumption you can edit.
   Example data (illustrative): one 2-billion-row sales fact (about 200 GB stored) and four dimensions (about 6 GB). */
(function (root) {
  var RATES = {
    redshiftPerHour: 32 * 0.375,   // 32 RPU at $0.375 per RPU-hour
    databricksPerHour: 24 * 0.70,  // Medium warehouse, 24 DBU at an assumed $0.70
    athenaPerTB: 5.0,              // per TB scanned
    fabricPerCUHour: 0.18,         // list price, US region, pay as you go (confirm)
    redshiftStoreGB: 0.024, s3StoreGB: 0.023,
    gatewayMonthly: 150            // one gateway VM, assumed
  };
  // Direct Lake guardrails from the Fabric docs: rows per table (millions) and max memory (GB), by capacity units.
  var SKUS = { 2: [300, 3], 4: [300, 3], 8: [300, 3], 16: [300, 5], 32: [300, 10], 64: [1500, 25], 128: [3000, 50], 256: [6000, 100], 512: [12000, 200], 1024: [24000, 400] };
  var DEFAULTS = {
    goldGB: 206, factRowsM: 2000, colFrac: 0.4, firstPageFrac: 0.1, changePct: 0.1, refreshes: 4, refreshType: "incr", importGBph: 300,
    viewersLicensed: 500, viewersDaily: 200, pages: 3, visuals: 20, qpv: 1.3, cacheHit: 30, scanGB: 0.05, resultMB: 0.3, wireExp: 4,
    egressRate: 0.09, proPrice: 14, hoursOpen: 10, pause: true, autoStop: true, sku: 128, shortcutCache: true, heavy: false, aggCover: 70,
    crossGBps: 0.2, aggFrac: 0.01, includeLicences: false, refreshMinHrs: 0.05
  };

  function busyHours(q, svc, slots, heavy) { return (q * svc * (heavy ? 3 : 1)) / 3600 / Math.max(1, slots * 0.35); }

  function model(userP) {
    var p = Object.assign({}, DEFAULTS, userP || {});
    var h = p.heavy ? 3 : 1, bdays = 22, days = 30;
    var qMonth = p.viewersDaily * p.pages * Math.max(1, Math.round(p.visuals * p.qpv)) * bdays;
    var qEng = qMonth * (1 - p.cacheHit / 100);
    var perRefresh = p.refreshType === "full" ? p.goldGB : p.goldGB * p.changePct / 100;
    var refGB = perRefresh * p.refreshes * days;                 // stored-size GB pulled into Power BI per month
    var aggRefGB = p.goldGB * p.aggFrac * p.refreshes * days;    // aggregate tables are rebuilt in full
    var floorHrs = p.hoursOpen * bdays * (p.autoStop ? 0.35 : 1);
    var sku = SKUS[p.sku] || SKUS[128];
    var fabricHrs = p.pause ? p.hoursOpen * bdays : 730;
    var fabric = p.sku * RATES.fabricPerCUHour * fabricHrs;
    var proLic = p.includeLicences ? p.viewersLicensed * p.proPrice : 0;
    var loadedGB = p.goldGB * p.colFrac;
    var out = [];

    function row(id, arch, mode, name, status, verdict, o) {
      var c = Object.assign({ storage: 0, compute: 0, scan: 0, egress: 0, fabric: 0, licences: 0, gateway: 0 }, o.cost);
      var total = 0; for (var k in c) total += c[k];
      out.push({ id: id, arch: arch, mode: mode, name: name, status: status, verdict: verdict, cost: c, total: total, hops: o.hops,
        gbScanned: o.scanned || 0, gbCross: o.cross || 0, gbIntoPBI: o.into || 0, visualSec: o.visual, coldSec: o.cold || 0, warnings: o.warn || [], engine: o.engine });
    }
    var egressImp = refGB * p.wireExp * p.egressRate;
    var egressDQ = qEng * p.resultMB / 1024 * p.egressRate;

    // A. Redshift
    var minHrs = p.refreshes * days * p.refreshMinHrs;
    var rsImpHrs = Math.max(refGB / p.importGBph, minHrs);
    row("A1", "A", "Import", "Redshift, Import", "Proven", "Pursue (baseline)", {
      engine: "Redshift unloads rows; Power BI compresses them", scanned: refGB, cross: refGB * p.wireExp, into: refGB,
      cost: { storage: p.goldGB * RATES.redshiftStoreGB, compute: rsImpHrs * RATES.redshiftPerHour, egress: egressImp, licences: proLic }, visual: 0.15,
      hops: [["Redshift gold", p.goldGB + " GB stored"], ["Refresh read", Math.round(refGB) + " GB a month"], ["Leaves AWS as rows", Math.round(refGB * p.wireExp) + " GB"], ["Power BI memory", "answers clicks"]],
      warn: p.goldGB * 0.2 > 1 ? ["A model above about 1 GB needs Premium per user or a capacity, not Pro alone (confirm the limit)."] : []
    });
    var rsDQHrs = Math.max(busyHours(qEng, 0.8, 15, p.heavy), floorHrs);
    row("A2", "A", "DirectQuery", "Redshift, DirectQuery", "Proven", "Pursue for fresh, small queries", {
      engine: "Redshift runs one SQL per visual", scanned: qEng * p.scanGB * h, cross: qEng * p.resultMB / 1024, into: 0,
      cost: { storage: p.goldGB * RATES.redshiftStoreGB, compute: rsDQHrs * RATES.redshiftPerHour, egress: egressDQ, licences: proLic }, visual: 1.0,
      hops: [["Click", Math.round(qMonth) + " queries a month"], ["Cache answers", Math.round(qMonth - qEng) + " of them"], ["Redshift scans", Math.round(qEng * p.scanGB * h) + " GB"], ["Rows back", (qEng * p.resultMB / 1024).toFixed(1) + " GB"]]
    });
    var rsAggHrs = Math.max(aggRefGB / p.importGBph, minHrs) + Math.max(busyHours(qEng * (1 - p.aggCover / 100), 0.8, 15, p.heavy), floorHrs);
    row("A3", "A", "Composite", "Redshift, Import aggregates + DirectQuery detail", "Proven", "Pursue", {
      engine: "Power BI answers " + p.aggCover + "% from aggregates; Redshift the rest", scanned: aggRefGB + qEng * (1 - p.aggCover / 100) * p.scanGB * h, cross: aggRefGB * p.wireExp, into: aggRefGB,
      cost: { storage: p.goldGB * RATES.redshiftStoreGB, compute: rsAggHrs * RATES.redshiftPerHour, egress: aggRefGB * p.wireExp * p.egressRate + egressDQ * (1 - p.aggCover / 100), licences: proLic }, visual: 0.3,
      hops: [["Redshift gold", p.goldGB + " GB"], ["Aggregate refresh", Math.round(aggRefGB) + " GB a month"], ["Aggregates in memory", (p.goldGB * p.aggFrac).toFixed(1) + " GB"], ["Misses go to Redshift", Math.round(qEng * (1 - p.aggCover / 100)) + " queries"]]
    });

    // B. S3 Tables
    row("B1", "B", "Import", "S3 Tables, Import via Athena", "Docs", "Drop as serving path", {
      engine: "Athena scans Iceberg; ODBC through a gateway VM", scanned: refGB, cross: refGB * p.wireExp, into: refGB,
      cost: { storage: p.goldGB * RATES.s3StoreGB, scan: refGB / 1024 * RATES.athenaPerTB, egress: egressImp, gateway: RATES.gatewayMonthly, licences: proLic }, visual: 0.15,
      hops: [["S3 Tables gold", p.goldGB + " GB"], ["Athena scan", Math.round(refGB) + " GB billed"], ["Gateway VM", "single shared identity"], ["Power BI memory", "answers clicks"]]
    });
    row("B2", "B", "DirectQuery", "S3 Tables, DirectQuery via Athena", "Docs", "Drop", {
      engine: "Athena scans on every click, no warm cache", scanned: qEng * p.scanGB * h, cross: qEng * p.resultMB / 1024, into: 0,
      cost: { storage: p.goldGB * RATES.s3StoreGB, scan: qEng * p.scanGB * h / 1024 * RATES.athenaPerTB, egress: egressDQ, gateway: RATES.gatewayMonthly, licences: proLic }, visual: 3.2,
      hops: [["Click", Math.round(qMonth) + " queries"], ["Athena scans", Math.round(qEng * p.scanGB * h) + " GB billed"], ["Gateway VM", "one role for all viewers"], ["Rows back", (qEng * p.resultMB / 1024).toFixed(1) + " GB"]]
    });

    function dlCost(storageRate, label, status, verdict, id, arch) {
      var warn = [];
      var thrash = loadedGB > sku[1];
      var coldLoads = p.pause ? bdays : (thrash ? bdays : 1);
      var changed = p.goldGB * p.changePct / 100 * p.colFrac * days * 2;
      var cross = p.shortcutCache ? (loadedGB / 12 + changed) : (coldLoads * loadedGB + changed);
      if (p.factRowsM > sku[0]) warn.push("The fact table (" + p.factRowsM + " M rows) exceeds the rows-per-table limit of " + sku[0] + " M for this capacity. Direct Lake on OneLake fails; there is no DirectQuery fallback.");
      if (thrash) warn.push("Columns in use (" + Math.round(loadedGB) + " GB) exceed the " + sku[1] + " GB memory limit: columns are paged in and out, so reads repeat.");
      if (p.pause) warn.push("Pausing the capacity empties memory: every morning is a cold load.");
      if (p.sku < 64) warn.push("Below F64 every viewer needs a Pro licence (tick the licences box to add them).");
      if (id === "B3") warn.push("S3 Tables as a OneLake shortcut source is Unverified: test before relying on it.");
      var cold = (p.goldGB * p.firstPageFrac) / p.crossGBps;
      row(id, arch, "Direct Lake", label, status, verdict, {
        engine: "Power BI memory (VertiPaq) after columns load from S3 through OneLake", scanned: cross, cross: cross, into: cross,
        cost: { storage: p.goldGB * storageRate, egress: cross * p.egressRate, fabric: fabric, licences: p.sku >= 64 ? 0 : proLic }, visual: 0.15, cold: cold,
        hops: [["Gold in S3", p.goldGB + " GB"], ["OneLake shortcut", p.shortcutCache ? "cache on" : "no cache"], ["Leaves AWS", Math.round(cross) + " GB a month"], ["Memory (resident)", Math.round(Math.min(loadedGB, sku[1])) + " GB of " + sku[1]], ["Fabric capacity", "F" + p.sku]], warn: warn
      });
    }
    dlCost(RATES.s3StoreGB, "S3 Tables via OneLake Iceberg shortcut, Direct Lake", "Unverified", "Test first", "B3", "B");

    // C. Databricks
    var dbImpHrs = Math.max(refGB / p.importGBph, minHrs);
    row("C1", "C", "Import", "Databricks SQL, Import", "Proven", "Pursue", {
      engine: "Databricks SQL warehouse reads Delta; Power BI compresses rows", scanned: refGB, cross: refGB * p.wireExp, into: refGB,
      cost: { storage: p.goldGB * RATES.s3StoreGB, compute: dbImpHrs * RATES.databricksPerHour, egress: egressImp, licences: proLic }, visual: 0.15,
      hops: [["Delta gold on S3", p.goldGB + " GB"], ["Warehouse reads", Math.round(refGB) + " GB a month"], ["Leaves AWS as rows", Math.round(refGB * p.wireExp) + " GB"], ["Power BI memory", "answers clicks"]]
    });
    var dbDQHrs = Math.max(busyHours(qEng, 0.8, 10, p.heavy), floorHrs);
    row("C2", "C", "DirectQuery", "Databricks SQL, DirectQuery", "Proven", "Pursue with limits", {
      engine: "Databricks SQL runs one query per visual", scanned: qEng * p.scanGB * h, cross: qEng * p.resultMB / 1024, into: 0,
      cost: { storage: p.goldGB * RATES.s3StoreGB, compute: dbDQHrs * RATES.databricksPerHour, egress: egressDQ, licences: proLic }, visual: 1.0, cold: 5,
      hops: [["Click", Math.round(qMonth) + " queries"], ["Cache answers", Math.round(qMonth - qEng) + " of them"], ["Warehouse scans", Math.round(qEng * p.scanGB * h) + " GB"], ["Rows back", (qEng * p.resultMB / 1024).toFixed(1) + " GB"]]
    });
    var dbAggHrs = Math.max(aggRefGB / p.importGBph, minHrs) + Math.max(busyHours(qEng * (1 - p.aggCover / 100), 0.8, 10, p.heavy), floorHrs);
    row("C3", "C", "Composite", "Databricks SQL, Import aggregates + DirectQuery detail", "Proven", "Pursue", {
      engine: "Power BI answers " + p.aggCover + "% from aggregates; Databricks the rest", scanned: aggRefGB + qEng * (1 - p.aggCover / 100) * p.scanGB * h, cross: aggRefGB * p.wireExp, into: aggRefGB,
      cost: { storage: p.goldGB * RATES.s3StoreGB, compute: dbAggHrs * RATES.databricksPerHour, egress: aggRefGB * p.wireExp * p.egressRate + egressDQ * (1 - p.aggCover / 100), licences: proLic }, visual: 0.3,
      hops: [["Delta gold", p.goldGB + " GB"], ["Aggregate refresh", Math.round(aggRefGB) + " GB a month"], ["Aggregates in memory", (p.goldGB * p.aggFrac).toFixed(1) + " GB"], ["Misses go to Databricks", Math.round(qEng * (1 - p.aggCover / 100)) + " queries"]]
    });

    // D. Databricks Delta on S3 through OneLake
    dlCost(RATES.s3StoreGB, "Delta on S3 via OneLake S3 shortcut, Direct Lake", "Docs, end to end Unverified", "Pilot", "D1", "D");
    row("D2", "D", "Import", "OneLake shortcut, Import via Fabric SQL endpoint", "Docs", "Drop: an extra hop", {
      engine: "Fabric SQL endpoint reads S3 across clouds, Power BI imports inside Azure", scanned: refGB, cross: refGB, into: refGB,
      cost: { storage: p.goldGB * RATES.s3StoreGB, egress: refGB * p.egressRate, fabric: fabric, licences: p.sku >= 64 ? 0 : proLic }, visual: 0.15,
      hops: [["Delta gold on S3", p.goldGB + " GB"], ["Leaves AWS as Parquet", Math.round(refGB) + " GB a month"], ["Fabric SQL endpoint", "F" + p.sku], ["Power BI memory", "answers clicks"]]
    });
    row("D3", "D", "DirectQuery", "OneLake shortcut, DirectQuery via Fabric SQL endpoint", "Docs", "Drop", {
      engine: "Fabric SQL endpoint scans S3 across clouds on every click", scanned: qEng * p.scanGB * h, cross: qEng * p.scanGB * h * (p.shortcutCache ? 0.1 : 1), into: 0,
      cost: { storage: p.goldGB * RATES.s3StoreGB, egress: qEng * p.scanGB * h * (p.shortcutCache ? 0.1 : 1) * p.egressRate, fabric: fabric, licences: p.sku >= 64 ? 0 : proLic }, visual: 2.5,
      hops: [["Click", Math.round(qMonth) + " queries"], ["SQL endpoint scans", Math.round(qEng * p.scanGB * h) + " GB"], ["Crosses from AWS", Math.round(qEng * p.scanGB * h * (p.shortcutCache ? 0.1 : 1)) + " GB"], ["Rows back", "small"]]
    });
    return { params: p, rows: out, queriesPerMonth: qMonth, engineQueries: qEng };
  }

  var api = { model: model, DEFAULTS: DEFAULTS, RATES: RATES, SKUS: SKUS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.PATHS = api;

  // ------------------------------------------------------------------ UI (browser only)
  if (typeof document === "undefined") return;
  var $ = function (id) { return document.getElementById(id); };
  var COLORS = { storage: "#C9D7B2", compute: "#A3B5DF", scan: "#B9A8DA", egress: "#E6BFD2", fabric: "#FFD98A", licences: "#D9D9D9", gateway: "#BFE3E0" };
  var LABELS = { storage: "Storage", compute: "Engine compute", scan: "Data scanned (billed)", egress: "Leaving AWS", fabric: "Fabric capacity", licences: "Power BI licences", gateway: "Gateway VM" };
  var IDS = ["goldGB", "factRowsM", "colFrac", "firstPageFrac", "changePct", "refreshes", "refreshType", "importGBph", "viewersLicensed", "viewersDaily", "pages", "visuals", "qpv", "cacheHit", "scanGB", "resultMB", "wireExp", "egressRate", "proPrice", "hoursOpen", "sku", "aggCover", "crossGBps"];
  var CHECKS = ["pause", "autoStop", "shortcutCache", "heavy", "includeLicences"];
  function money(x) { return "$" + Math.round(x).toLocaleString(); }
  function gb(x) { return x >= 1024 ? (x / 1024).toFixed(1) + " TB" : Math.round(x).toLocaleString() + " GB"; }
  function read() {
    var p = {};
    IDS.forEach(function (id) { var el = $("p_" + id); if (!el) return; p[id] = el.tagName === "SELECT" && id === "refreshType" ? el.value : +el.value; });
    CHECKS.forEach(function (id) { p[id] = $("p_" + id).checked; });
    return p;
  }
  function run() {
    var m = model(read()), sel = $("p_path").value, cur = m.rows.filter(function (r) { return r.id === sel; })[0] || m.rows[0];
    var html = '<h3>' + cur.name + ' <span class="tag">' + cur.status + '</span></h3><p><b>Who does the work:</b> ' + cur.engine + '. <b>Verdict:</b> ' + cur.verdict + '.</p><div class="chain">';
    cur.hops.forEach(function (hp, i) { html += '<div class="hop"><b>' + hp[0] + '</b><span>' + hp[1] + '</span></div>' + (i < cur.hops.length - 1 ? '<div class="arr">&rarr;</div>' : ""); });
    html += '</div>';
    html += '<table class="t"><tr><th>Data scanned or read</th><th>Crosses out of AWS</th><th>Copied into Power BI memory</th><th>Typical visual</th><th>Cold first page</th><th>Engine cost</th><th>Month total</th></tr><tr><td>' + gb(cur.gbScanned) + '</td><td>' + gb(cur.gbCross) + '</td><td>' + gb(cur.gbIntoPBI) + '</td><td>' + cur.visualSec.toFixed(2) + ' s</td><td>' + (cur.coldSec ? Math.round(cur.coldSec) + ' s' : "none") + '</td><td>' + money(cur.cost.compute + cur.cost.scan + cur.cost.fabric) + '</td><td class="v">' + money(cur.total) + '</td></tr></table>';
    if (cur.warnings.length) html += '<div class="warn"><ul>' + cur.warnings.map(function (w) { return "<li>" + w + "</li>"; }).join("") + "</ul></div>";
    $("p_out").innerHTML = html;
    var max = Math.max.apply(null, m.rows.map(function (r) { return r.total; }));
    var sorted = m.rows.slice().sort(function (a, b) { return a.total - b.total; });
    var t = '<table class="t"><tr><th>Path</th><th>Month cost by part</th><th>Total</th><th>Leaves AWS</th><th>Visual</th><th>Cold</th><th>Status</th></tr>';
    sorted.forEach(function (r) {
      var bar = ""; for (var k in COLORS) if (r.cost[k] > 0) bar += '<span title="' + LABELS[k] + ' ' + money(r.cost[k]) + '" style="display:inline-block;height:16px;width:' + Math.max(1, Math.round(r.cost[k] / max * 220)) + 'px;background:' + COLORS[k] + '"></span>';
      t += '<tr' + (r.id === cur.id ? ' style="background:#fff6dc"' : "") + '><td><b>' + r.id + '</b> ' + r.name + '</td><td style="white-space:nowrap;border-left:0">' + bar + '</td><td class="v">' + money(r.total) + '</td><td>' + gb(r.gbCross) + '</td><td>' + r.visualSec.toFixed(2) + ' s</td><td>' + (r.coldSec ? Math.round(r.coldSec) + ' s' : "-") + '</td><td>' + r.status + '</td></tr>';
    });
    t += '</table><p style="font-size:13.5px">Colours: ' + Object.keys(COLORS).map(function (k) { return '<span style="background:' + COLORS[k] + ';padding:0 8px;border:1px solid #111;border-radius:6px;margin-right:6px">' + LABELS[k] + '</span>'; }).join("") + '</p>';
    $("p_all").innerHTML = t;
  }
  document.addEventListener("DOMContentLoaded", function () {
    var sel = $("p_path"), m = model();
    m.rows.forEach(function (r) { var o = document.createElement("option"); o.value = r.id; o.textContent = r.id + " · " + r.name; sel.appendChild(o); });
    sel.value = "D1";
    IDS.concat(["path"]).forEach(function (id) { var el = $("p_" + id); if (el) { el.addEventListener("input", run); el.addEventListener("change", run); } });
    CHECKS.forEach(function (id) { $("p_" + id).addEventListener("change", run); });
    run();
  });
})(typeof window !== "undefined" ? window : globalThis);
