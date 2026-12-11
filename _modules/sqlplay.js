// In-browser SQL labs for cleandataengineering.ai training modules.
// DuckDB runs inside this browser tab (WebAssembly). No server, no sign-up; nothing typed here is sent anywhere.
// Page contract: <script type="application/json" id="lab-config"> {data, files, setup, lab, tasks:[...]} and
// one .task[data-task] block per task with a textarea, .run, .check, .out and .verdict inside.
// Add ?selftest to the URL to run every solution and report PASS/FAIL into #selftest (used by the build check).
import * as duckdb from "https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.32.0/+esm";

const cfg = JSON.parse(document.getElementById("lab-config").textContent);
const status = document.getElementById("db-status");
const taskById = Object.fromEntries(cfg.tasks.map(t => [t.id, t]));
let conn = null;

function say(msg, cls) { if (status) { status.textContent = msg; status.className = "db-status " + (cls || ""); } }

function split(sql) {                         // split on ; outside quotes and -- comments
  const out = []; let cur = "", q = null, comment = false;
  for (let i = 0; i < sql.length; i++) {
    const ch = sql[i];
    if (comment) { cur += ch; if (ch === "\n") comment = false; continue; }
    if (q) { cur += ch; if (ch === q) q = null; continue; }
    if (ch === "-" && sql[i + 1] === "-") { comment = true; cur += ch; continue; }
    if (ch === "'" || ch === '"') { q = ch; cur += ch; continue; }
    if (ch === ";") { if (cur.trim()) out.push(cur); cur = ""; continue; }
    cur += ch;
  }
  if (cur.replace(/--.*$/gm, "").trim()) out.push(cur);
  return out;
}

async function run(sql) {
  let res = null;
  for (const st of split(sql)) res = await conn.query(st);
  return res;
}

function cell(v, type) {
  if (v === null || v === undefined) return null;
  if (typeof v === "bigint") return Number(v);
  if (/Timestamp|Date/.test(type) && typeof v === "number") {
    const s = new Date(v).toISOString().replace("T", " ");
    return /Date/.test(type) && !/Timestamp/.test(type) ? s.slice(0, 10) : s.slice(0, 19);
  }
  if (typeof v === "number") return Math.round(v * 100) / 100;
  if (typeof v === "object") { const n = Number(String(v)); return isNaN(n) ? String(v) : Math.round(n * 100) / 100; }
  return v;
}

function table(res) {
  if (!res) return { cols: [], rows: [] };
  const fields = res.schema.fields;
  const cols = fields.map(f => f.name);
  const rows = res.toArray().map(r => fields.map(f => cell(r[f.name], String(f.type))));
  return { cols, rows };
}

function render(el, t, max = 50) {
  if (!t.cols.length) { el.innerHTML = '<p class="muted">Done. That statement returns no rows.</p>'; return; }
  const esc = s => String(s).replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  const head = "<tr>" + t.cols.map(c => `<th>${esc(c)}</th>`).join("") + "</tr>";
  const body = t.rows.slice(0, max).map(r => "<tr>" + r.map(v => `<td>${v === null ? '<span class="muted">NULL</span>' : esc(v)}</td>`).join("") + "</tr>").join("");
  const more = t.rows.length > max ? `<p class="muted">Showing ${max} of ${t.rows.length} rows.</p>` : `<p class="muted">${t.rows.length} row${t.rows.length === 1 ? "" : "s"}</p>`;
  el.innerHTML = `<div class="tw"><table>${head}${body}</table></div>${more}`;
}

const key = rows => rows.map(r => JSON.stringify(r)).sort().join("\n");

async function check(task, sql) {
  // returns [ok, message]
  if (task.mode === "after") {
    await run(sql);
    const got = table(await run(task.check)).rows[0]?.[0];
    return [String(got) === task.expect, `Your table says: ${got}. Expected: ${task.expect}.`];
  }
  const mine = table(await run(sql));
  if (task.mode === "count") return [mine.rows.length === task.expect, `You returned ${mine.rows.length} rows; the task asks for ${task.expect}.`];
  const want = table(await run(task.solution));
  if (task.mode === "value") {
    const a = mine.rows[0]?.[0], b = want.rows[0]?.[0];
    return [mine.rows.length >= 1 && a === b, `You returned ${a ?? "nothing"}.`];
  }
  if (mine.cols.length !== want.cols.length) return [false, `Return exactly ${want.cols.length} column${want.cols.length === 1 ? "" : "s"}, as the task asks. You returned ${mine.cols.length}.`];
  if (task.mode === "ordered") return [JSON.stringify(mine.rows) === JSON.stringify(want.rows), "Right rows in the right order?"];
  return [key(mine.rows) === key(want.rows), `You returned ${mine.rows.length} rows; the answer has ${want.rows.length}.`];
}

function progress() {
  const k = "cde-lab-" + cfg.lab;
  try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; }
}
function remember(id) {
  const s = progress(); s[id] = 1;
  try { localStorage.setItem("cde-lab-" + cfg.lab, JSON.stringify(s)); } catch (e) {}
  if (cfg.tasks.every(t => s[t.id]) && window.cdeMark) window.cdeMark(cfg.lab, true);
}

function wire() {
  const done = progress();
  document.querySelectorAll(".task").forEach(box => {
    const id = box.dataset.task, task = taskById[id];
    const ta = box.querySelector("textarea"), out = box.querySelector(".out"), verdict = box.querySelector(".verdict");
    if (task && done[id]) verdict.innerHTML = '<span class="pass">PASSED earlier</span>';
    const go = async () => {
      if (!conn) return;
      try { render(out, table(await run(ta.value))); } catch (e) { out.innerHTML = `<p class="err">${String(e.message || e).replace(/</g, "&lt;")}</p>`; }
    };
    box.querySelector(".run").addEventListener("click", go);
    ta.addEventListener("keydown", e => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); go(); } });
    const btn = box.querySelector(".check");
    if (btn && task) btn.addEventListener("click", async () => {
      if (!conn) return;
      try {
        const [ok, msg] = await check(task, ta.value);
        verdict.innerHTML = ok ? '<span class="pass">PASSED</span>' : `<span class="again">TRY AGAIN</span> ${msg} <span class="muted">Hint: ${task.hint.replace(/</g, "&lt;").replace(/`([^`]+)`/g, "<code>$1</code>")}</span>`;
        if (ok) remember(id);
      } catch (e) { verdict.innerHTML = `<span class="again">TRY AGAIN</span> <span class="err">${String(e.message || e).replace(/</g, "&lt;")}</span>`; }
    });
  });
}

async function selftest() {
  const lines = [];
  let fails = 0;
  for (const t of cfg.tasks) {
    try { const [ok, msg] = await check(t, t.solution); lines.push(`${ok ? "PASS" : "FAIL"} ${t.id} ${ok ? "" : msg}`); fails += !ok; }
    catch (e) { lines.push(`FAIL ${t.id} ${e.message || e}`); fails++; }
  }
  const el = document.getElementById("selftest");
  el.textContent = (fails ? "SELFTEST FAILED\n" : "SELFTEST OK\n") + lines.join("\n");
}

async function boot() {
  say("Starting the database in your browser…");
  try {
    const bundle = await duckdb.selectBundle(duckdb.getJsDelivrBundles());
    const wurl = URL.createObjectURL(new Blob([`importScripts("${bundle.mainWorker}");`], { type: "text/javascript" }));
    const db = new duckdb.AsyncDuckDB(new duckdb.VoidLogger(), new Worker(wurl));
    await db.instantiate(bundle.mainModule, bundle.pthreadWorker);
    URL.revokeObjectURL(wurl);
    for (const f of cfg.files) await db.registerFileText(f, await (await fetch(cfg.data + f)).text());
    conn = await db.connect();
    await run(cfg.setup);
    say("Ready. Tables loaded: " + cfg.tables, "ok");
    if (location.search.includes("selftest")) await selftest();
  } catch (e) {
    say("Couldn't start the database in this browser: " + (e.message || e) + ". Try a recent Chrome, Edge, Firefox or Safari.", "err");
  }
}

wire();
boot();
