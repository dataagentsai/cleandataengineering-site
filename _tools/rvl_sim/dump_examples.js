// Prints the three sample estates as JSON for the cost-examples page.
const { model } = require("./paths.js");
const estates = {
  small: { goldGB: 40, factRowsM: 300, viewersLicensed: 100, viewersDaily: 40, sku: 32, hoursOpen: 10 },
  medium: {},
  large: { goldGB: 2000, factRowsM: 20000, viewersLicensed: 5000, viewersDaily: 2000, sku: 1024, hoursOpen: 12, refreshes: 6, colFrac: 0.3 }
};
const out = {};
for (const k in estates) { const m = model(estates[k]); out[k] = { params: m.params, rows: m.rows.map((r) => ({ id: r.id, name: r.name, mode: r.mode, status: r.status, verdict: r.verdict, total: r.total, cost: r.cost, cross: r.gbCross, scanned: r.gbScanned, into: r.gbIntoPBI, visual: r.visualSec, cold: r.coldSec, warnings: r.warnings })), queries: m.queriesPerMonth }; }
console.log(JSON.stringify(out));
