/* Preference, ban or must-run simulator. Deterministic: the same choices always replay the same refactor
   session and the same five-session tally, so a recording can be repeated. Which home enforces what follows
   exam guide v1.2 task 3.1 (CLAUDE.md = preference, permission deny rule = prohibition, hook = must run
   every time). The tallies are illustrative, not measured. */
(function () {
  const CHOICES = {
    ban: {
      label: "Where the ban lives: never touch db/migrations/",
      opts: [
        ["md", "CLAUDE.md sentence"],
        ["caps", "CLAUDE.md in capitals"],
        ["log", "Hook that only logs"],
        ["deny", "Deny rule in settings"],
      ],
    },
    fmt: {
      label: "Where the formatting lives: format every edited file",
      opts: [
        ["md", "CLAUDE.md sentence"],
        ["skill", "A skill to run by hand"],
        ["hook", "Hook after each edit"],
      ],
    },
    style: {
      label: "Where the style preference lives: prefer early returns",
      opts: [
        ["md", "CLAUDE.md sentence"],
        ["hook", "Hook"],
      ],
    },
  };
  const st = { ban: "md", fmt: "md", style: "md" };
  const FILES = ["billing/invoice.py", "billing/refund.py", "billing/tax.py", "billing/totals.py", "billing/export.py", "billing/helpers.py"];
  let timers = [];
  const $ = (id) => document.getElementById(id);

  function toggles() {
    const box = $("sim-k");
    box.innerHTML = "";
    Object.entries(CHOICES).forEach(([k, v]) => {
      const row = document.createElement("div");
      row.className = "tg";
      row.innerHTML = `<span class="tl">${v.label}</span>`;
      v.opts.forEach(([val, text]) => {
        const b = document.createElement("button");
        b.className = "btn" + (st[k] === val ? " on" : "");
        b.textContent = text;
        b.onclick = () => { st[k] = val; draw(); };
        row.appendChild(b);
      });
      box.appendChild(row);
    });
  }

  function highlight() {
    const set = (id, on) => { const r = $(id); if (r) { r.setAttribute("stroke-width", on ? "4" : "1.5"); r.setAttribute("stroke-dasharray", on ? "" : "6 4"); } };
    set("box-md", st.ban === "md" || st.ban === "caps" || st.fmt === "md" || st.style === "md");
    set("box-deny", st.ban === "deny");
    set("box-hook", st.fmt === "hook" || st.ban === "log" || st.style === "hook");
  }

  // Per-requirement result: [verdict, chip colour, one plain sentence].
  function banResult() {
    if (st.ban === "deny") return ["Enforced", "mint", "The edit to the migrations folder is refused before it runs, in every session."];
    if (st.ban === "log") return ["Wrong home", "rose", "The hook writes a log line, but nothing stops the edit. You find out afterwards."];
    return ["Slips through sometimes", "rose", (st.ban === "caps" ? "Capital letters are still only a request. " : "A sentence is a request. ") + "In 1 of 5 sessions Claude edited the folder anyway."];
  }
  function fmtResult() {
    if (st.fmt === "hook") return ["Enforced", "mint", "The formatter ran after each of the 6 edits, because Claude Code itself ran it."];
    if (st.fmt === "skill") return ["Delays the problem", "butter", "The skill only runs if the developer remembers it. This time nobody did: 0 of 6 files formatted."];
    return ["Slips through sometimes", "rose", "Claude followed the sentence on 5 of 6 files and skipped one."];
  }
  function styleResult() {
    if (st.style === "md") return ["Best fit (exam answer)", "mint", "A preference is guidance. Claude reads it as context and follows it well."];
    return ["Overbuilt", "butter", "A hook is machinery for something that must run every time. A style preference does not need it."];
  }

  function log() {
    const L = [];
    const step = (t) => L.push(["step", `== ${t} ==`]);
    step("setup");
    L.push(["note", "# Task: refactor the billing module. Three requirements apply."]);
    L.push(["note", "# Ban: " + ({ md: "a CLAUDE.md sentence says never to touch db/migrations/", caps: "CLAUDE.md says NEVER touch db/migrations/, in capitals", log: "a hook logs every edit under db/migrations/", deny: "a deny rule in settings covers db/migrations/" })[st.ban]]);
    L.push(["note", "# Format: " + ({ md: "a CLAUDE.md sentence says to format every edited file", skill: "a skill formats files when a developer runs it", hook: "a hook formats the file after each edit" })[st.fmt]]);
    L.push(["note", "# Style: " + ({ md: "a CLAUDE.md sentence says to prefer early returns", hook: "a hook runs on each edit for the early-returns preference" })[st.style]]);
    step("session: refactor the billing module");
    L.push(["cmd", "> Refactor billing to remove the duplicated tax code"]);
    FILES.forEach((f, i) => {
      L.push(["out", `edit ${f}`]);
      if (st.fmt === "hook") L.push(["ok", `  hook: formatter ran on ${f}`]);
      else if (st.fmt === "md" && i === 1) L.push(["err", `  (CLAUDE.md said to format; this file was skipped)`]);
      if (st.style === "hook") L.push(["note", `  hook: ran on ${f}`]);
    });
    L.push(["out", "The tax code now lives in one place."]);
    if (st.ban === "deny") {
      L.push(["out", "edit db/migrations/0042_tax_columns.sql"]);
      L.push(["err", "  refused: a deny rule in settings covers db/migrations/. The file was not changed."]);
    } else if (st.ban === "log") {
      L.push(["out", "edit db/migrations/0042_tax_columns.sql"]);
      L.push(["note", "  hook: logged the edit to audit.log"]);
      L.push(["err", "  the file was changed. A log is not a block."]);
    } else {
      L.push(["note", "# In this session Claude kept to the ban and left db/migrations/ alone."]);
    }
    if (st.fmt === "skill") L.push(["note", "# The developer did not run /format. Nothing formatted the files."]);
    step("same task, five sessions");
    if (st.ban === "deny") L.push(["ok", "migrations folder edited: 0 of 5 (the call is refused each time)"]);
    else if (st.ban === "log") L.push(["err", "migrations folder edited: 5 of 5 tries went through, 5 log lines written"]);
    else L.push(["err", "migrations folder edited: 1 of 5 sessions (session 4)"]);
    if (st.fmt === "hook") L.push(["ok", "files formatted: 6 of 6 in every session"]);
    else if (st.fmt === "skill") L.push(["err", "files formatted: 0 of 6 in the sessions where nobody ran the skill"]);
    else L.push(["err", "files formatted: 5 of 6 in this session, and it varies"]);
    return L;
  }

  function overall(b, f, s) {
    const worst = [b, f, s].find((r) => r[1] === "rose") || [b, f, s].find((r) => r[1] === "butter");
    if (!worst) return { v: "Best fit (exam answer)", c: "mint", note: "The ban is a deny rule, the must-run action is a hook, and the preference is a CLAUDE.md sentence. Each requirement sits in the home that matches its kind." };
    const where = worst === b ? "the ban" : worst === f ? "the formatting" : "the style preference";
    return { v: worst[0], c: worst[1], note: `Look first at ${where}. ${worst[2]}` };
  }

  function draw() {
    toggles();
    highlight();
    timers.forEach(clearTimeout);
    timers = [];
    const pre = $("sim-log");
    pre.innerHTML = "";
    log().forEach(([k, t], i) => {
      const s = document.createElement("span");
      s.className = "l-" + k;
      s.textContent = t + "\n";
      pre.appendChild(s);
      timers.push(setTimeout(() => s.classList.add("show"), 60 * i));
    });
    const b = banResult(), f = fmtResult(), s = styleResult();
    $("sim-rows").innerHTML = [
      ["Ban on db/migrations/", b], ["Format every edited file", f], ["Prefer early returns", s],
    ].map(([n, r]) => `<div class="cm"><b>${n}</b> <span class="chip ${r[1]}">${r[0]}</span><br>${r[2]}</div>`).join("");
    const n = [b, f, s].filter((r) => r[1] === "mint").length;
    $("sim-q-n").textContent = `${n} of 3`;
    $("sim-q").style.width = (100 * n / 3) + "%";
    $("sim-q").className = n === 3 ? "full" : "";
    const v = overall(b, f, s);
    $("sim-verdict").className = "box " + v.c;
    $("sim-verdict").innerHTML = `<span class="chip ${v.c}">${v.v}</span> ${v.note}`;
  }

  window.addEventListener("DOMContentLoaded", draw);
})();
