/* A mock Power BI report with a fact table and dimensions, that shows what each visual does under the hood.
   The data is generated, tiny and illustrative; the volumes in the trace panels are the 2-billion-row worked example. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  function rng(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  var r = rng(11);
  var REGIONS = ["North", "South", "East", "West"], CATS = ["Bikes", "Helmets", "Clothing", "Parts", "Accessories"];
  var YEARS = [2023, 2024, 2025], MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var products = []; CATS.forEach(function (c, ci) { for (var i = 1; i <= 4; i++) products.push({ id: products.length, name: c.slice(0, 3).toUpperCase() + "-" + i, cat: ci, price: 20 + ci * 60 + i * 15 }); });
  var fact = []; // grain: month x product x region
  YEARS.forEach(function (y, yi) { for (var m = 0; m < 12; m++) products.forEach(function (p) { REGIONS.forEach(function (rg, ri) {
    var season = 1 + 0.35 * Math.sin((m - 3) / 12 * 2 * Math.PI), growth = 1 + yi * 0.12, orders = Math.round((20 + r() * 40) * season * growth * (1 + ri * 0.1));
    var rev = orders * p.price * (0.9 + r() * 0.2); fact.push({ y: y, m: m, p: p.id, c: p.cat, rg: ri, orders: orders, rev: rev, margin: rev * (0.25 + p.cat * 0.04) }); }); }); });

  var COL_GB = 10;           // one column of the 2-billion-row fact is about 10 GB stored (200 GB / 20 columns)
  var AGG_FRAC = 0.009;      // the aggregate holds about 18 M of 2,000 M rows
  var state = { year: 0, region: -1, cat: -1, mode: "import", engine: "redshift" };
  function money(x) { return x >= 1e6 ? "$" + (x / 1e6).toFixed(2) + "M" : x >= 1e3 ? "$" + Math.round(x / 1e3) + "K" : "$" + Math.round(x); }

  function filtered() { return fact.filter(function (f) { return (state.year === 0 || f.y === state.year) && (state.region < 0 || f.rg === state.region) && (state.cat < 0 || f.c === state.cat); }); }

  // Describe how each visual runs in the chosen mode, using the worked example volumes.
  function trace(v, f) {
    var yearFrac = state.year === 0 ? 1 : 0.2, filt = (state.region >= 0 ? 1 : 0) + (state.cat >= 0 ? 1 : 0);
    var cols = v.cols + filt, gbAll = cols * COL_GB, gbScan = gbAll * yearFrac;
    var aggHit = v.aggHit && true, mode = state.mode, o = { sql: v.sql(), dax: v.dax(), cols: cols };
    var eng = { redshift: ["Redshift Serverless", 0.8], athena: ["Athena on S3 Tables", 3.0], databricks: ["Databricks SQL", 0.8] }[state.engine];
    if (mode === "import") { o.who = "Power BI memory (VertiPaq), compressed copy already loaded"; o.gb = 0; o.sec = 0.15; o.note = "No call to the source. The copy was made at the last refresh, which read the columns once."; }
    else if (mode === "directquery") { o.who = eng[0] + " runs the SQL"; o.gb = gbScan; o.sec = eng[1] + gbScan * 0.1; o.note = "Scans about " + gbScan.toFixed(0) + " GB of the 2,000 M-row fact (" + cols + " columns" + (state.year ? ", pruned to one year" : ", all five years") + ")."; if (state.engine === "athena") o.cost = "$" + (gbScan / 1024 * 5).toFixed(3) + " scanned"; }
    else if (mode === "directlake") { o.who = "Power BI memory after columns load from the lake files"; o.gb = 0; o.sec = 0.15; o.note = "Warm: the columns are already resident, so no bytes move. (Switch to cold to see the first query after a pause or eviction.)"; }
    else if (mode === "directlakecold") { o.who = "Columns load from S3 across clouds, then Power BI memory answers"; o.gb = gbAll; o.sec = gbAll / 0.2 + 0.15; o.note = "Cold: this visual's " + cols + " columns (about " + gbAll.toFixed(0) + " GB) load from S3 first, about " + Math.round(gbAll / 0.2) + " s at an assumed 0.2 GB a second. Later visuals reuse columns already loaded, and the next click is warm."; }
    else { if (aggHit) { o.who = "Power BI memory: the Import aggregate answers it"; o.gb = 0; o.sec = 0.15; o.note = "The aggregate (18 M rows, about 2 GB) matches this grain, so the 2,000 M-row fact is not touched."; } else { o.who = eng[0] + " runs the SQL (aggregate missed)"; o.gb = gbScan; o.sec = eng[1] + gbScan * 0.1; o.note = "This grain is finer than the aggregate, so the query falls through to the fact table: about " + gbScan.toFixed(0) + " GB scanned."; if (state.engine === "athena") o.cost = "$" + (gbScan / 1024 * 5).toFixed(3) + " scanned"; } }
    return o;
  }

  var VISUALS = [
    { id: "kpi", title: "KPI cards (4 measures)", cols: 3, aggHit: true,
      dax: function () { return "EVALUATE ROW(\n  \"Revenue\", [Revenue], \"Orders\", [Orders],\n  \"AOV\", DIVIDE([Revenue], [Orders]), \"Margin %\", DIVIDE([Margin], [Revenue]))"; },
      sql: function () { return "SELECT SUM(s.amount), COUNT(DISTINCT s.order_id), SUM(s.margin)\nFROM sales s JOIN dim_date d ON d.date_key = s.date_key" + where(); } },
    { id: "month", title: "Revenue by month", cols: 2, aggHit: true,
      dax: function () { return "EVALUATE SUMMARIZECOLUMNS('Date'[Month], \"Revenue\", [Revenue])"; },
      sql: function () { return "SELECT d.month, SUM(s.amount)\nFROM sales s JOIN dim_date d ON d.date_key = s.date_key" + where() + "\nGROUP BY d.month"; } },
    { id: "cat", title: "Revenue by category", cols: 2, aggHit: true,
      dax: function () { return "EVALUATE SUMMARIZECOLUMNS(Product[Category], \"Revenue\", [Revenue])"; },
      sql: function () { return "SELECT p.category, SUM(s.amount)\nFROM sales s JOIN dim_product p ON p.product_key = s.product_key" + where() + "\nGROUP BY p.category"; } },
    { id: "top", title: "Top 5 products (finer than the aggregate)", cols: 2, aggHit: false,
      dax: function () { return "EVALUATE TOPN(5, SUMMARIZECOLUMNS(Product[Name], \"Revenue\", [Revenue]), [Revenue])"; },
      sql: function () { return "SELECT p.name, SUM(s.amount) rev\nFROM sales s JOIN dim_product p ON p.product_key = s.product_key" + where() + "\nGROUP BY p.name ORDER BY rev DESC LIMIT 5"; } }
  ];
  function where() { var w = []; if (state.year) w.push("d.year = " + state.year); if (state.region >= 0) w.push("s.region = '" + REGIONS[state.region] + "'"); if (state.cat >= 0) w.push("p.category = '" + CATS[state.cat] + "'"); return w.length ? "\nWHERE " + w.join(" AND ") : ""; }

  function bars(items, w, h, color) {
    var max = Math.max.apply(null, items.map(function (i) { return i.v; })) || 1, bw = w / items.length, s = '<svg width="' + w + '" height="' + (h + 22) + '" role="img">';
    items.forEach(function (it, i) { var bh = Math.round(it.v / max * h); s += '<rect x="' + (i * bw + 2) + '" y="' + (h - bh) + '" width="' + (bw - 4) + '" height="' + bh + '" fill="' + color + '" stroke="#111" stroke-width="1"/><text x="' + (i * bw + bw / 2) + '" y="' + (h + 14) + '" font-size="11" text-anchor="middle">' + it.l + '</text>'; });
    return s + "</svg>";
  }
  function render() {
    var f = filtered(), rev = 0, ord = 0, mar = 0; f.forEach(function (x) { rev += x.rev; ord += x.orders; mar += x.margin; });
    var byM = []; for (var m = 0; m < 12; m++) byM.push({ l: MONTHS[m], v: 0 }); f.forEach(function (x) { byM[x.m].v += x.rev; });
    var byC = CATS.map(function (c) { return { l: c, v: 0 }; }); f.forEach(function (x) { byC[x.c].v += x.rev; });
    var byP = {}; f.forEach(function (x) { byP[x.p] = (byP[x.p] || 0) + x.rev; });
    var top = Object.keys(byP).map(function (k) { return { n: products[k].name, v: byP[k] }; }).sort(function (a, b) { return b.v - a.v; }).slice(0, 5);
    var tr = {}; VISUALS.forEach(function (v) { tr[v.id] = trace(v, f); });
    var totalGB = 0, totalSec = 0; VISUALS.forEach(function (v) { totalGB += tr[v.id].gb; totalSec = Math.max(totalSec, tr[v.id].sec); });
    function panel(id) { var o = tr[id], v = VISUALS.filter(function (z) { return z.id === id; })[0];
      return '<details class="tp"><summary>Under the hood: ' + v.title + ' <b>' + o.sec.toFixed(2) + ' s</b>, reads <b>' + (o.gb ? o.gb.toFixed(0) + ' GB' : 'nothing at the source') + '</b></summary><p><b>Who answers:</b> ' + o.who + '</p><p>' + o.note + (o.cost ? ' <b>Cost:</b> ' + o.cost + '.' : '') + '</p><p><b>DAX the visual sends:</b></p><pre>' + o.dax.replace(/</g, "&lt;") + '</pre>' + (state.mode === "directquery" || (state.mode === "composite" && !VISUALS.filter(function (z) { return z.id === id; })[0].aggHit) ? '<p><b>SQL the model turns it into:</b></p><pre>' + o.sql + '</pre>' : '<p>No SQL is sent in this mode for this visual.</p>') + '</details>'; }
    var h = '<div class="dash"><div class="dh">Sales report <span>fact: Sales (2,000 M rows) · dimensions: Date, Product, Region</span></div>';
    h += '<div class="slic"><label>Year <select id="d_year"><option value="0">All</option>' + YEARS.map(function (y) { return '<option' + (state.year === y ? " selected" : "") + '>' + y + '</option>'; }).join("") + '</select></label>';
    h += '<label>Region <select id="d_region"><option value="-1">All</option>' + REGIONS.map(function (x, i) { return '<option value="' + i + '"' + (state.region === i ? " selected" : "") + '>' + x + '</option>'; }).join("") + '</select></label>';
    h += '<label>Category <select id="d_cat"><option value="-1">All</option>' + CATS.map(function (x, i) { return '<option value="' + i + '"' + (state.cat === i ? " selected" : "") + '>' + x + '</option>'; }).join("") + '</select></label></div>';
    h += '<div class="kpis">' + [["Revenue", money(rev)], ["Orders", ord.toLocaleString()], ["Avg order value", "$" + (rev / Math.max(ord, 1)).toFixed(0)], ["Margin %", (mar / Math.max(rev, 1) * 100).toFixed(1) + "%"]].map(function (k) { return '<div class="kpi"><span>' + k[0] + '</span><b>' + k[1] + '</b></div>'; }).join("") + '</div>' + panel("kpi");
    h += '<div class="vis"><div><h4>Revenue by month</h4>' + bars(byM, 360, 110, "#A3B5DF") + panel("month") + '</div><div><h4>Revenue by category</h4>' + bars(byC, 300, 110, "#C9D7B2") + panel("cat") + '</div></div>';
    h += '<h4>Top 5 products</h4><table class="t"><tr><th>Product</th><th>Revenue</th></tr>' + top.map(function (t) { return '<tr><td>' + t.n + '</td><td>' + money(t.v) + '</td></tr>'; }).join("") + '</table>' + panel("top") + '</div>';
    h += '<div class="sumbox"><b>This page, in this mode:</b> ' + totalGB.toFixed(0) + ' GB read from the source, slowest visual ' + totalSec.toFixed(2) + ' s. Change a slicer: DirectQuery sends all four queries again; Import and Direct Lake answer from memory.</div>';
    $("dash").innerHTML = h;
    ["year", "region", "cat"].forEach(function (k) { $("d_" + k).addEventListener("change", function (e) { state[k] = +e.target.value; render(); }); });
  }
  document.addEventListener("DOMContentLoaded", function () {
    ["mode", "engine"].forEach(function (k) { $("d_" + k).addEventListener("change", function (e) { state[k] = e.target.value; render(); }); });
    render();
  });
})();
