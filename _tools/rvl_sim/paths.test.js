// Table-driven checks for paths.js. Run: node paths.test.js
const assert = require("assert");
const { model, SKUS } = require("./paths.js");
const get = (m, id) => m.rows.find((r) => r.id === id);
const near = (a, b, tol = 1e-6) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(b));

const cases = [
  ["twelve paths", {}, (m) => assert.strictEqual(m.rows.length, 12)],
  ["Redshift storage = GB x 0.024", { goldGB: 100 }, (m) => assert.ok(near(get(m, "A1").cost.storage, 2.4))],
  ["S3 storage = GB x 0.023", { goldGB: 100 }, (m) => assert.ok(near(get(m, "C1").cost.storage, 2.3))],
  ["Athena DirectQuery scan = queries x GB x $5/TB", { heavy: false }, (m) => { const b = get(m, "B2"); assert.ok(near(b.cost.scan, m.engineQueries * m.params.scanGB / 1024 * 5)); }],
  ["Heavy triples Athena scan cost", { heavy: true }, (m) => { const n = model({ heavy: false }); assert.ok(near(get(m, "B2").cost.scan, get(n, "B2").cost.scan * 3)); }],
  ["Full refresh costs more than incremental on Redshift Import", { refreshType: "full" }, (m) => assert.ok(get(m, "A1").cost.compute > get(model({}), "A1").cost.compute * 10)],
  ["No Pro licences at F64 or above", { sku: 64, includeLicences: true }, (m) => assert.strictEqual(get(m, "D1").cost.licences, 0)],
  ["Pro licences below F64", { sku: 32, includeLicences: true }, (m) => assert.strictEqual(get(m, "D1").cost.licences, m.params.viewersLicensed * m.params.proPrice)],
  ["Rows guardrail warns when the fact exceeds the capacity", { sku: 64, factRowsM: 2000 }, (m) => assert.ok(get(m, "D1").warnings.some((w) => /rows-per-table/.test(w)))],
  ["No rows warning at F128 for 2,000 M rows", { sku: 128, factRowsM: 2000 }, (m) => assert.ok(!get(m, "D1").warnings.some((w) => /rows-per-table/.test(w)))],
  ["Memory warning when columns in use exceed capacity memory", { sku: 128, goldGB: 206, colFrac: 0.4 }, (m) => assert.ok(get(m, "D1").warnings.some((w) => /memory limit/.test(w)))],
  ["Pausing the capacity adds a cold-load warning", { pause: true }, (m) => assert.ok(get(m, "D1").warnings.some((w) => /Pausing/.test(w)))],
  ["Shortcut cache cuts cross-cloud bytes", { shortcutCache: true }, (m) => assert.ok(get(m, "D1").gbCross < get(model({ shortcutCache: false }), "D1").gbCross)],
  ["Fabric cost = CU x 0.18 x open hours when paused", { sku: 64, hoursOpen: 10, pause: true }, (m) => assert.ok(near(get(m, "D1").cost.fabric, 64 * 0.18 * 10 * 22))],
  ["Fabric cost = 730 h when never paused", { sku: 64, pause: false }, (m) => assert.ok(near(get(m, "D1").cost.fabric, 64 * 0.18 * 730))],
  ["Import has no per-click egress, DirectQuery has no refresh egress", {}, (m) => { assert.ok(get(m, "A1").gbIntoPBI > 0); assert.strictEqual(get(m, "A2").gbIntoPBI, 0); }],
  ["Composite DirectQuery misses are fewer than plain DirectQuery", { aggCover: 70 }, (m) => assert.ok(get(m, "A3").gbScanned < get(m, "A2").gbScanned + get(m, "A1").gbScanned)],
  ["Licences are off by default", {}, (m) => m.rows.forEach((r) => assert.strictEqual(r.cost.licences, 0))],
  ["A minimum refresh time floors Import compute", { refreshes: 4, refreshMinHrs: 0.05, changePct: 0.0001 }, (m) => assert.ok(near(get(m, "A1").cost.compute, 4 * 30 * 0.05 * 12))],
  ["Totals equal the sum of parts", {}, (m) => m.rows.forEach((r) => assert.ok(near(r.total, Object.values(r.cost).reduce((a, b) => a + b, 0))))],
  ["Every SKU has limits", {}, () => Object.keys(SKUS).forEach((k) => assert.strictEqual(SKUS[k].length, 2))],
];
let failed = 0;
for (const [name, params, fn] of cases) {
  try { fn(model(params)); console.log("ok   ", name); } catch (e) { failed++; console.log("FAIL ", name, "-", e.message); }
}
console.log(failed ? failed + " failed" : "all " + cases.length + " passed");
process.exit(failed ? 1 : 0);
