"""Module: Design and cost a data platform (senior). Content only; _modules/build.py renders it.

Browser labs on small CSV files in learn/modules/data/platform/. The rates in rates.csv are ILLUSTRATIVE, made
up to teach the method: the module says so, and tells learners to swap in their own price list.
Validate every solution with: python3 _modules/check_from_zero.py platform_design_cost
"""

SLUG = "platform-design-cost"
TITLE = "Design and cost a data platform"
LEVEL = "Senior"
HOURS = "about 5 hours"
SUMMARY = ("Go from a list of requirements to an architecture you can defend, and from a workload list to a monthly bill you can "
           "predict. Size the storage, price the compute, score the options, then rank the savings by impact. All in SQL, in your browser.")
FOR_WHOM = ("You've built pipelines (the mid-level modules) and now you're asked \"what should we build, and what will it cost?\" "
            "You need SQL, and a rough idea of what a cluster, a job and a table are.")
OUTCOMES = [
    "Turn a conversation into a one-page requirements list with weights and must-haves",
    "Score architecture options against it, and see how the answer moves when a requirement changes",
    "Estimate a monthly bill from a workload list: hours, DBUs, idle time and storage",
    "Project storage growth and show why compute, not storage, is usually the bill",
    "Rank savings by impact per effort-day and write the decision down so it survives review",
]
OVERVIEW_DRAWING = "dbx-weekend-bill"
ROUTE_BLURB = ("Five short lessons, four practicals that run SQL in your browser on a made-up company's workloads, a simulation, "
               "two decisions to defend, a quiz and a capstone.")
LAB_STYLE = "browser"
DATA_DIR = "platform"
LABS_TITLE = "Four labs on one company's platform"
LABS_DATA = "a made-up company's workloads, storage and requirements"
CAPSTONE_TITLE = "Write the platform decision for the board"
CAPSTONE_MINS = 60

FILES = ["rates.csv", "workloads.csv", "storage.csv", "requirements.csv", "options.csv", "scores.csv", "actions.csv"]
SETUP_STORAGE = """
CREATE TABLE storage AS SELECT * FROM read_csv('storage.csv');
CREATE TABLE rates AS SELECT * FROM read_csv('rates.csv');
"""
SETUP_COST = """
CREATE TABLE workloads AS SELECT * FROM read_csv('workloads.csv');
CREATE TABLE rates AS SELECT * FROM read_csv('rates.csv');
"""
SETUP_OPTIONS = """
CREATE TABLE requirements AS SELECT * FROM read_csv('requirements.csv');
CREATE TABLE options AS SELECT * FROM read_csv('options.csv');
CREATE TABLE scores AS SELECT * FROM read_csv('scores.csv');
"""
SETUP_SAVINGS = """
CREATE TABLE workloads AS SELECT * FROM read_csv('workloads.csv');
CREATE TABLE storage AS SELECT * FROM read_csv('storage.csv');
CREATE TABLE rates AS SELECT * FROM read_csv('rates.csv');
CREATE TABLE actions AS SELECT * FROM read_csv('actions.csv');
"""

LESSONS = [
    ("start-with-requirements", "Start with requirements, not tools", 9, r"""
Most platform mistakes are made in the first meeting: someone names a product before anyone has said what the platform must **do**. A senior engineer's first job is to turn a conversation into a short list that can be checked.

## The one-page requirements list

For each requirement write four things:

| Field | Example | Why |
|---|---|---|
| **What** | Streaming ingest from IoT sensors | In words the business would recognise |
| **How much** | 5,000 events a second; 200 dashboard users | Numbers turn opinions into sizes |
| **Weight (1–5)** | 5 | How much it matters compared with the others |
| **Must-have?** | Yes | A must-have is a **gate**: an option that fails it is out, whatever its score |

## Questions that find the real requirements

- **Who uses the output, and how fast do they need it?** (hourly, daily, "when I click")
- **How big is it now, and how big in a year?** (rows, GB, users)
- **What happens if it's wrong, or down for a day?** (this sets how careful you must be)
- **Who runs it?** (a team of two, or twenty?)
- **What is the monthly budget, and how predictable must it be?**
- **What already exists that we must live with?** (a cloud, a skill set, a contract)

## Weights are a conversation, not maths

Ask each stakeholder to spend **10 points** across the requirements. The result is a weight list people agreed to, which you can point at in six months when someone asks "why did we choose this?"

## Check yourself

1. What makes a requirement a "must-have"?
   *An option that fails it is out, whatever else it scores well on.*
2. Why write down numbers like "200 dashboard users"?
   *Numbers turn opinions into sizes that options can be tested against.*
3. Why agree weights before looking at products?
   *Otherwise the weights get bent to justify the product somebody already likes.*
"""),
    ("compare-options", "Comparing architectures honestly", 9, r"""
With requirements written, compare options the same way every time: **score each option against each requirement, then weight the scores.**

## Weighted scoring

For each option and requirement, score 0–3 (0 = cannot, 1 = poorly, 2 = well, 3 = very well). Multiply by the weight and add up:

`total = sum(weight × score)`

You'll do this in SQL in Lab 1. Three rules keep it honest:

1. **Check the must-haves first.** An option that fails one is out, even with the highest total.
2. **Score from evidence, not from taste.** "Scores 3 for streaming" should point to a feature, a benchmark or a past project.
3. **Test the answer.** Change a weight and see if the winner changes. If a small change flips the answer, the options are close and the decision is about something else (risk, skills, price).

## The usual families

| Option | Strong at | Watch for |
|---|---|---|
| **Lakehouse** (open tables on object storage, e.g. Delta on Databricks) | Mixed workloads: streaming, SQL, ML on one copy of data | Needs discipline on cost and file layout |
| **Cloud warehouse** (Redshift-style) | Fast SQL for many analysts, low day-to-day effort | Streaming and ML are bolt-ons; data sits in the vendor's format |
| **A single database plus scripts** | Tiny and simple at first | Hits a wall when volume or users grow |

Read more: [Redshift vs lakehouse](/learn/redshift-vs-lakehouse/), [Databricks vs AWS lakehouse](/learn/databricks-vs-aws-lakehouse/) and [data platform architecture](/learn/data-platform-architecture/).

## The answer depends on the question

Lab 1 ends with a twist: when a manager changes two weights, the winner changes. That isn't a flaw in the method; it shows why **requirements come first**.

## Check yourself

1. An option has the best total but fails a must-have. Do you pick it?
   *No. A must-have is a gate.*
2. Where should a score of 3 come from?
   *Evidence: a feature, a benchmark or a past project, not taste.*
3. Changing one weight flips the winner. What does that tell you?
   *The top options are close, so decide on other things: risk, skills, price.*

Practise it in **Lab 1**.
"""),
    ("size-it", "Sizing: how big, and how fast does it grow?", 8, r"""
A platform design needs numbers: how much data now, how much in 12 months, and how fast each part grows.

## Storage: easy to estimate

For each layer and area write four numbers: **GB now, growth per month, retention** (how long you keep it) and **how many copies** (backups, replicas).

`GB in 12 months = GB now + 12 × growth per month`

Growth is rarely even. A single streaming source (here, IoT) often grows faster than everything else together. Find it first, because it sets the plan.

## Storage is the small bill

Object storage costs a few cents per GB per month. Ten terabytes is a few hundred dollars. Compute for the same company is often **ten times** that. So:

- Don't spend a week saving 10% of storage.
- **Do** care about storage in two ways: **small files** (they make *compute* slower, which costs more) and **retention** (a legal and privacy question first, a cost question second).

## Bronze, silver, gold sizes

Bronze is the biggest (everything, as received, and often long retention). Silver is smaller (clean, one row per thing). Gold is tiny (just the answers). The shape is a pyramid, and it's a useful check: if your gold is bigger than your silver, something is wrong.

## Check yourself

1. How do you project storage 12 months out?
   *GB now plus 12 times the monthly growth, per layer and area.*
2. Why is it usually not worth a week to cut storage by 10%?
   *Storage is a small share of the bill. Compute is where the money is.*
3. Gold is bigger than silver. What do you suspect?
   *A modelling mistake, such as a join that multiplied rows or gold built from the wrong layer.*

Practise it in **Lab 2**.
"""),
    ("cost-model", "A cost model you can defend", 10, r"""
A cost model is a table you can explain line by line. Start with **workloads**: each is something that runs on compute.

## The formula

`monthly cost of a workload = (busy hours + idle hours) × units per hour × rate`

- **Busy hours** = runs per month × hours per run.
- **Idle hours** = time the cluster is up but doing nothing (nobody closed the notebook, or the cluster stayed on after the job).
- **Units per hour** = how many billing units (on Databricks, DBUs) the cluster uses each hour.
- **Rate** = price per unit. **It depends on the type of compute**, not just the size.

{{drawing: dbx-weekend-bill}}

## The same work costs different amounts on different compute

In this module's made-up price list, one unit costs about **0.15** on jobs compute, **0.55** on an all-purpose (shared, interactive) cluster and **0.70** on serverless SQL. The ratio is what matters: running a nightly batch on an all-purpose cluster can cost **three to four times** what the same batch costs as a job, and it often idles for hours afterwards.

> The rates in the labs are **illustrative**, made up to teach the method. Use your own cloud's price list and discounts for real estimates. Real bills may also include the cloud provider's own machine cost on classic compute, which serverless folds in.

## Where bills come from

1. **Interactive and shared compute left idle.** The biggest, most common waste.
2. **Batch jobs on the wrong compute type.**
3. **Always-on streaming** (720 hours a month by definition). Fine when it's needed; ask whether a 5-minute batch would do.
4. **Reading too much** (small files, no pruning): the Spark module's subject.
5. Storage, last.

Read more: [Data platform cost best practices](/learn/data-platform-cost-best-practices/) and [Databricks compute and cost](/learn/databricks-compute/).

## Build the model by team

Add a column for who owns each workload. Then every line in the bill has a name beside it, and "cost" turns from a mystery into a conversation with a team. That's the first step of cost control.

## Check yourself

1. What are the three parts of a workload's cost?
   *Hours (busy plus idle), units per hour, and the rate for that type of compute.*
2. Why can the same batch cost 3–4× more on an all-purpose cluster?
   *The rate per unit is higher, and shared clusters often sit idle after the work finishes.*
3. Why put a team name on every workload?
   *So each line of the bill has an owner you can talk to.*

Practise it in **Lab 3**.
"""),
    ("defend-it", "Savings, ranked, and the decision you write down", 9, r"""
A cost model finds the money. Now decide what to do about it, in the right order.

## Rank by impact per effort-day

For each action, estimate:
- **Saving per month** (from the model, not a guess).
- **Effort** in days.
- **Risk** (what could break).

Then sort by **saving per effort-day**. Doing the most valuable thing first beats doing the easiest thing first. In Lab 4 the biggest saving per day is a half-day change, while "shorten storage retention" saves almost nothing even though it sounds responsible.

## Payback

`payback (months) = one-off cost ÷ monthly saving`

If an action pays back in under three months it usually needs no more discussion. Over twelve, it needs a real reason.

## The decision record

Write one page and keep it with the project:

| Section | Contents |
|---|---|
| **Context** | What problem; who asked; the requirements and weights |
| **Options** | What you compared, and the scores |
| **Decision** | What you chose, and the must-haves it passes |
| **Cost** | The model: monthly bill now, and in 12 months; what is **not** included |
| **Risks** | What could make you wrong; what you'll watch |
| **Review date** | When you'll check the numbers against reality |

## Watch it after launch

A model is a forecast. Compare the real bill with it **monthly**: by team, by workload. A gap bigger than 20% is a finding: either the model was wrong or something changed. Fix the cause, not just the number.

## Check yourself

1. How should you order savings?
   *By saving per effort-day: the biggest return first, not the easiest.*
2. What goes in the "cost" section of a decision record?
   *The model, the bill now and in 12 months, and what is not included.*
3. The real bill is 35% above the model. What now?
   *Treat it as a finding. Find which workloads differ, and fix the model or the cause.*

Practise it in **Lab 4**.
"""),
]

LABS = [
    {"id": "lab-1-options", "title": "Choose an architecture", "mins": 35, "what": "Weighted scores, the must-have gate, the best surviving option and a what-if.",
     "intro": "`requirements` has 7 requirements with a `weight` (1–5) and a `must_have` flag. `options` has 3 candidate architectures. `scores` gives each option a score 0–3 per requirement. Score = weight × score, summed.",
     "setup": SETUP_OPTIONS,
     "tasks": [
         {"id": "t1", "ask": "Weighted total per option, **highest first**. Show `option` and the total.", "starter": "SELECT s.option, SUM(r.weight * s.score) AS total\nFROM scores s JOIN requirements r ON s.req_id = r.req_id\n", "mode": "ordered",
          "solution": "SELECT s.option, SUM(r.weight * s.score) AS total FROM scores s JOIN requirements r ON s.req_id = r.req_id GROUP BY s.option ORDER BY total DESC", "hint": "`GROUP BY s.option ORDER BY total DESC`."},
         {"id": "t2", "ask": "Which options **fail a must-have**? An option fails when it scores 1 or less on a requirement with `must_have = 1`. Return the option names (each once).", "starter": "SELECT DISTINCT s.option\nFROM scores s JOIN requirements r ON s.req_id = r.req_id\nWHERE ", "mode": "set",
          "solution": "SELECT DISTINCT s.option FROM scores s JOIN requirements r ON s.req_id = r.req_id WHERE r.must_have = 1 AND s.score <= 1", "hint": "`r.must_have = 1 AND s.score <= 1`."},
         {"id": "t3", "ask": "Among options that **fail no must-have**, which has the highest weighted total? Return its name.", "starter": "SELECT s.option\nFROM scores s JOIN requirements r ON s.req_id = r.req_id\nWHERE s.option NOT IN (\n  SELECT s2.option FROM scores s2 JOIN requirements r2 ON s2.req_id = r2.req_id\n  WHERE r2.must_have = 1 AND s2.score <= 1)\nGROUP BY s.option\nORDER BY ", "mode": "value",
          "solution": "SELECT s.option FROM scores s JOIN requirements r ON s.req_id = r.req_id WHERE s.option NOT IN (SELECT s2.option FROM scores s2 JOIN requirements r2 ON s2.req_id = r2.req_id WHERE r2.must_have = 1 AND s2.score <= 1) GROUP BY s.option ORDER BY SUM(r.weight * s.score) DESC LIMIT 1", "hint": "Finish with `SUM(r.weight * s.score) DESC LIMIT 1`."},
         {"id": "t4", "ask": "For the **Lakehouse**, which requirement is its biggest weighted shortfall, where shortfall = weight × (3 − score)? Return the requirement text.", "starter": "SELECT r.requirement\nFROM scores s JOIN requirements r ON s.req_id = r.req_id\nWHERE s.option = 'Lakehouse'\nORDER BY ", "mode": "value",
          "solution": "SELECT r.requirement FROM scores s JOIN requirements r ON s.req_id = r.req_id WHERE s.option = 'Lakehouse' ORDER BY r.weight * (3 - s.score) DESC LIMIT 1", "hint": "`ORDER BY r.weight * (3 - s.score) DESC LIMIT 1`."},
         {"id": "t5", "ask": "**What if** a manager says streaming isn't needed after all (set the weight of `R1` to 0) and low operations effort matters twice as much (set `R5` to 8)? Ignoring the must-have gate, which option has the highest weighted total now?", "starter": "SELECT s.option\nFROM scores s JOIN requirements r ON s.req_id = r.req_id\nGROUP BY s.option\nORDER BY SUM(CASE r.req_id WHEN 'R1' THEN 0 WHEN 'R5' THEN 8 ELSE r.weight END * s.score) DESC\nLIMIT 1", "mode": "value",
          "solution": "SELECT s.option FROM scores s JOIN requirements r ON s.req_id = r.req_id GROUP BY s.option ORDER BY SUM(CASE r.req_id WHEN 'R1' THEN 0 WHEN 'R5' THEN 8 ELSE r.weight END * s.score) DESC LIMIT 1", "hint": "The starter is already written. Run it, then notice the answer changed. That's why requirements come first."},
     ]},
    {"id": "lab-2-size", "title": "Size the storage", "mins": 25, "what": "Total and per-layer GB, 12-month growth, the fastest-growing area, and the storage bill.",
     "intro": "Two tables are loaded: `storage` (8 rows: layer, area, GB now, growth per month, retention) and `rates` (what a unit costs; **made-up numbers for teaching**). Answer the questions a platform design starts with.",
     "setup": SETUP_STORAGE,
     "tasks": [
         {"id": "t1", "ask": "How many GB are stored in total today? Return one number.", "starter": "SELECT SUM(gb) FROM storage", "mode": "value",
          "solution": "SELECT SUM(gb) FROM storage", "hint": "The starter works. Run it."},
         {"id": "t2", "ask": "GB per **layer**: show `layer` and the total GB.", "starter": "SELECT layer, SUM(gb) AS gb\nFROM storage\nGROUP BY ", "mode": "set",
          "solution": "SELECT layer, SUM(gb) FROM storage GROUP BY layer", "hint": "`GROUP BY layer`."},
         {"id": "t3", "ask": "How many GB will be stored in **12 months**? Each row grows by `growth_gb_per_month` every month. One number.", "starter": "SELECT SUM(gb + growth_gb_per_month * ) FROM storage", "mode": "value",
          "solution": "SELECT SUM(gb + growth_gb_per_month * 12) FROM storage", "hint": "Multiply the monthly growth by 12."},
         {"id": "t4", "ask": "Which **area** adds the most GB per month? Return its name.", "starter": "SELECT area\nFROM storage\nGROUP BY area\nORDER BY SUM(growth_gb_per_month) DESC\nLIMIT ", "mode": "value",
          "solution": "SELECT area FROM storage GROUP BY area ORDER BY SUM(growth_gb_per_month) DESC LIMIT 1", "hint": "`LIMIT 1` keeps the top one."},
         {"id": "t5", "ask": "What will storage cost per month in 12 months? Use the `storage` rate from `rates` (price per GB-month), and round to 2 decimals.", "starter": "SELECT ROUND(SUM((gb + growth_gb_per_month * 12) * r.rate_usd), 2)\nFROM storage, rates r\nWHERE ", "mode": "value",
          "solution": "SELECT ROUND(SUM((gb + growth_gb_per_month * 12) * r.rate_usd), 2) FROM storage, rates r WHERE r.item = 'storage'", "hint": "Pick the one row of `rates` with `r.item = 'storage'`."},
     ]},
    {"id": "lab-3-price", "title": "Price the compute", "mins": 35, "what": "Hours billed, cost per workload, total, by team and the most expensive workload.",
     "intro": "`workloads` lists 14 things that run on compute: runs per month, hours per run, billing units (DBUs) per hour, and **idle hours** per month (the cluster is up but doing nothing). `rates` gives the price of a unit for each `compute_type`. Cost = (runs × hours + idle) × DBU per hour × rate.",
     "setup": SETUP_COST,
     "tasks": [
         {"id": "t1", "ask": "Total **hours billed** per month for each workload (busy plus idle). Show `workload_id` and hours.", "starter": "SELECT workload_id, runs_per_month * hours_per_run + idle_hours_per_month AS hours\nFROM workloads", "mode": "set",
          "solution": "SELECT workload_id, runs_per_month * hours_per_run + idle_hours_per_month FROM workloads", "hint": "The starter is already right. Run it."},
         {"id": "t2", "ask": "Monthly **cost** of each workload, rounded to 2 decimals. Show `workload_id` and cost. Join `rates` on `compute_type`.", "starter": "SELECT w.workload_id,\n       ROUND((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd, 2) AS cost\nFROM workloads w JOIN rates r ON ", "mode": "set",
          "solution": "SELECT w.workload_id, ROUND((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd, 2) FROM workloads w JOIN rates r ON r.item = w.compute_type", "hint": "`r.item = w.compute_type`."},
         {"id": "t3", "ask": "What is the **total monthly compute bill**? One number, rounded to 2 decimals.", "starter": "SELECT ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd), 2)\nFROM workloads w JOIN rates r ON ", "mode": "value",
          "solution": "SELECT ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd), 2) FROM workloads w JOIN rates r ON r.item = w.compute_type", "hint": "Same join as before."},
         {"id": "t4", "ask": "Cost **by team**, biggest first. Show `team` and total cost (2 decimals).", "starter": "SELECT w.team, ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd), 2) AS cost\nFROM workloads w JOIN rates r ON r.item = w.compute_type\n", "mode": "ordered",
          "solution": "SELECT w.team, ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd), 2) AS cost FROM workloads w JOIN rates r ON r.item = w.compute_type GROUP BY w.team ORDER BY cost DESC", "hint": "`GROUP BY w.team ORDER BY cost DESC`."},
         {"id": "t5", "ask": "What is the **name** of the single most expensive workload?", "starter": "SELECT w.name\nFROM workloads w JOIN rates r ON r.item = w.compute_type\nORDER BY ", "mode": "value",
          "solution": "SELECT w.name FROM workloads w JOIN rates r ON r.item = w.compute_type ORDER BY (w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * r.rate_usd DESC LIMIT 1", "hint": "Order by the cost expression, `DESC`, then `LIMIT 1`."},
     ]},
    {"id": "lab-4-savings", "title": "Build the savings case", "mins": 40, "what": "Quantify three actions, rank them by saving per effort-day, and work out payback.",
     "intro": "Back to the 14 workloads. Three actions are on the table (`actions`, with effort in days): **A1** run batch workloads that sit on all-purpose clusters as jobs instead (no idle time, jobs rate), **A2** auto-terminate interactive clusters (cuts their idle hours by **80%**), **A3** halve the `logs` storage. Work out what each saves per month, then rank them.",
     "setup": SETUP_SAVINGS,
     "tasks": [
         {"id": "t1", "ask": "**A1.** Monthly saving from moving `batch` workloads on `all_purpose` to `jobs` compute: today they cost (busy + idle) × DBU × the all-purpose rate; as jobs they cost busy hours only × DBU × the jobs rate. One number, 2 decimals.",
          "starter": "SELECT ROUND(SUM(\n  (w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * ap.rate_usd\n  - w.runs_per_month * w.hours_per_run * w.dbu_per_hour * jb.rate_usd), 2)\nFROM workloads w, rates ap, rates jb\nWHERE ap.item = 'all_purpose' AND jb.item = 'jobs'\n  AND ", "mode": "value",
          "solution": "SELECT ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * ap.rate_usd - w.runs_per_month * w.hours_per_run * w.dbu_per_hour * jb.rate_usd), 2) FROM workloads w, rates ap, rates jb WHERE ap.item = 'all_purpose' AND jb.item = 'jobs' AND w.kind = 'batch' AND w.compute_type = 'all_purpose'", "hint": "Finish with `w.kind = 'batch' AND w.compute_type = 'all_purpose'`."},
         {"id": "t2", "ask": "**A2.** Monthly saving from cutting idle hours by 80% on `interactive` workloads (all on all-purpose compute): 0.8 × idle hours × DBU × the all-purpose rate. One number, 2 decimals.",
          "starter": "SELECT ROUND(SUM(0.8 * w.idle_hours_per_month * w.dbu_per_hour * r.rate_usd), 2)\nFROM workloads w JOIN rates r ON r.item = w.compute_type\nWHERE ", "mode": "value",
          "solution": "SELECT ROUND(SUM(0.8 * w.idle_hours_per_month * w.dbu_per_hour * r.rate_usd), 2) FROM workloads w JOIN rates r ON r.item = w.compute_type WHERE w.kind = 'interactive'", "hint": "`w.kind = 'interactive'`."},
         {"id": "t3", "ask": "Create a table `savings` with one row per action: `action_id` and `monthly_saving` (2 decimals), using your A1 and A2 queries, and for **A3** half the cost of the `logs` GB (`gb × 0.5 × the storage rate`). Then press Check.",
          "starter": "CREATE OR REPLACE TABLE savings AS\nSELECT 'A1' AS action_id, ROUND(SUM(\n  (w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * ap.rate_usd\n  - w.runs_per_month * w.hours_per_run * w.dbu_per_hour * jb.rate_usd), 2) AS monthly_saving\nFROM workloads w, rates ap, rates jb\nWHERE ap.item = 'all_purpose' AND jb.item = 'jobs' AND w.kind = 'batch' AND w.compute_type = 'all_purpose'\nUNION ALL\nSELECT 'A2', ROUND(SUM(0.8 * w.idle_hours_per_month * w.dbu_per_hour * r.rate_usd), 2)\nFROM workloads w JOIN rates r ON r.item = w.compute_type WHERE w.kind = 'interactive'\nUNION ALL\nSELECT 'A3', ROUND(SUM(s.gb * 0.5 * r.rate_usd), 2)\nFROM storage s, rates r WHERE s.layer = 'logs' AND r.item = 'storage';",
          "mode": "after", "check": "SELECT string_agg(action_id || '=' || monthly_saving, ', ' ORDER BY action_id) FROM savings", "expect": "A1=1248.3, A2=936.32, A3=3.45",
          "solution": "CREATE OR REPLACE TABLE savings AS SELECT 'A1' AS action_id, ROUND(SUM((w.runs_per_month * w.hours_per_run + w.idle_hours_per_month) * w.dbu_per_hour * ap.rate_usd - w.runs_per_month * w.hours_per_run * w.dbu_per_hour * jb.rate_usd), 2) AS monthly_saving FROM workloads w, rates ap, rates jb WHERE ap.item = 'all_purpose' AND jb.item = 'jobs' AND w.kind = 'batch' AND w.compute_type = 'all_purpose' UNION ALL SELECT 'A2', ROUND(SUM(0.8 * w.idle_hours_per_month * w.dbu_per_hour * r.rate_usd), 2) FROM workloads w JOIN rates r ON r.item = w.compute_type WHERE w.kind = 'interactive' UNION ALL SELECT 'A3', ROUND(SUM(s.gb * 0.5 * r.rate_usd), 2) FROM storage s, rates r WHERE s.layer = 'logs' AND r.item = 'storage'",
          "hint": "The starter is complete. Run it as it is, then Check."},
         {"id": "t4", "ask": "**Rank** the actions by saving **per effort-day**, best first. Show `action_id` and the ratio (2 decimals). Join `savings` to `actions`.",
          "starter": "SELECT s.action_id, ROUND(s.monthly_saving / a.effort_days, 2) AS per_day\nFROM savings s JOIN actions a ON ", "mode": "ordered",
          "solution": "SELECT s.action_id, ROUND(s.monthly_saving / a.effort_days, 2) AS per_day FROM savings s JOIN actions a ON s.action_id = a.action_id ORDER BY per_day DESC", "hint": "`s.action_id = a.action_id ORDER BY per_day DESC`. The cheapest-to-do action wins, and the one that sounds most responsible comes last."},
         {"id": "t5", "ask": "**Payback.** All three actions together take `effort_days` of work at 800 dollars a day. How many **months** until the total monthly saving has paid for the work? One number, 1 decimal.",
          "starter": "SELECT ROUND(SUM(a.effort_days) * 800 / SUM(s.monthly_saving), 1)\nFROM savings s JOIN actions a ON ", "mode": "value",
          "solution": "SELECT ROUND(SUM(a.effort_days) * 800 / SUM(s.monthly_saving), 1) FROM savings s JOIN actions a ON s.action_id = a.action_id", "hint": "Join on `action_id`."},
     ]},
]

SIMULATIONS = [
    ("/learn/redshift-vs-lakehouse/", "Redshift vs lakehouse: the decision, step by step",
     "Read it against your Lab 1 table. Which of its points would change a score? Which requirement would you add that the page mentions?"),
    ("/learn/data-platform-sim/performance/", "Spark performance: 12 problems measured and fixed",
     "Pick the two problems that would show up on a bill rather than a clock. Which workload in Lab 3 would each one hit?"),
]

SCENARIOS = [
    ("the-bill-doubled", "The cloud bill doubled in one month",
     "Finance forwards a message: the data platform's bill went from 5,000 to 10,000 dollars. Nobody launched a new project. You have your cost model from Lab 3 and last month's bill by workload.",
     ["What do you compare, and in what order?", "Name three likely causes.", "What do you tell Finance today, before you know the cause?"],
     """**Compare:** the real bill by workload and team against your model, and sort by the **gap**. The biggest gaps are where to look. Check that the workload list is complete: an unknown workload is a finding.

**Likely causes:** a cluster left running (idle hours jumped); a job started rerunning in a loop or on a larger cluster; a new team using shared compute for batch work; a full reload instead of an incremental load; a cloud-side change in rates or in the discount.

**Tell Finance today:** "We're checking by team and by workload. We'll report the cause and a fix within two days, and we've set an alert so a spike like this reaches us the same day." Be honest about what you don't know yet, and give a time."""),
    ("which-platform", "Three vendors, one week, one decision",
     "A retailer wants a platform for stores' sales (daily batch), website clicks (streaming) and a data science team. A vendor demo impressed the CEO. The CFO wants a 3-year cost. The team has two engineers.",
     ["What do you do before looking at any more demos?", "Which two requirements are probably must-haves?", "What goes in the 3-year cost, and what's the biggest unknown?"],
     """**First:** write the one-page requirements list and agree the weights with the CEO, CFO and the team's lead. Then every demo is judged against the same page.

**Probable must-haves:** streaming ingest of clicks, and a predictable monthly bill. (The CFO's 3-year question tells you cost predictability matters.) A small team also makes **low operations effort** a heavily weighted requirement.

**The 3-year cost:** compute (from a workload model), storage with growth, people time to run it, training, and migration. **The biggest unknown** is usually growth in usage: present a base case and a high case, and say which assumption each depends on. Put what's **not included** on the page too."""),
]

QUIZ = [
    ("What makes a requirement a must-have?", ["It has the highest weight", "An option that fails it is out, whatever its score", "Everyone mentioned it"], 1,
     "A must-have is a gate, not a heavily weighted score."),
    ("Why agree weights before looking at products?", ["It saves time", "So the weights can't be bent to justify a favourite", "Vendors require it"], 1,
     "Decide what matters first, then compare."),
    ("You change one weight and the winner flips. What does that tell you?", ["The method is broken", "The top options are close, so decide on risk, skills or price", "The lower option is better"], 1,
     "Close options need other tie-breakers."),
    ("Storage is 10 TB and compute is 10× the storage bill. Where do you look first for savings?", ["Storage", "Compute", "Neither"], 1,
     "Compute is usually the bill."),
    ("What are the three parts of a workload's monthly cost?", ["Hours, units per hour, rate", "Rows, columns, files", "Users, queries, tables"], 0,
     "Hours (busy plus idle) × units per hour × rate for that compute type."),
    ("Why is the same batch job pricier on an all-purpose cluster?", ["It runs slower by design", "A higher rate per unit, and idle time after the work", "It reads more data"], 1,
     "All-purpose compute is priced higher and tends to idle."),
    ("How do you rank possible savings?", ["Easiest first", "By saving per effort-day", "Alphabetically"], 1,
     "Impact per effort-day puts the best return first."),
    ("A change saves 1,200 dollars a month and costs 2,400 dollars of work. The payback is…", ["Half a month", "2 months", "12 months"], 1,
     "Cost ÷ monthly saving = 2,400 ÷ 1,200 = 2 months."),
    ("The real bill is 35% above your model. What is that?", ["A rounding error", "A finding to investigate by workload", "Proof the model is useless"], 1,
     "Compare by workload; either the model or the system changed."),
    ("What should a decision record always say about cost?", ["Only the monthly bill today", "The bill now and in 12 months, and what's not included", "Nothing: cost is confidential"], 1,
     "Say what's in, what's out and how it grows."),
]

CAPSTONE = r"""
Write the one-page **platform decision** for a made-up company: the one in this module's labs, plus one change of your own.

1. **Add a requirement.** In Lab 1's scratch box, insert a requirement `R8` of your own (for example "Data must stay in Australia", weight 4, a must-have) and give each option a score. Use `INSERT INTO requirements VALUES (...)` and `INSERT INTO scores VALUES (...)`.
2. **Rescore.** Run your Lab 1 queries again. Does the winner survive the new must-have?
3. **Cost it.** In Lab 3's scratch box, add a new workload for the winner (for example a streaming job that runs 720 hours a month) and re-run the total.
4. **Write the page.** Use the decision-record headings from lesson 5: Context, Options, Decision, Cost (now and in 12 months, and what's not included), Risks and Review date. Keep it to one page.
5. **Add three sentences for the CFO**, in plain words: what it costs, the one thing most likely to make the bill higher, and how you'll know early.

**Done when:** the page names a winner that passes every must-have, the cost section says what it leaves out, and someone who wasn't in the meeting could understand why you chose it.
"""

ROUTE = [("lesson", "start-with-requirements"), ("lesson", "compare-options"), ("lab", "lab-1-options"),
         ("lesson", "size-it"), ("lab", "lab-2-size"),
         ("lesson", "cost-model"), ("lab", "lab-3-price"),
         ("lesson", "defend-it"), ("lab", "lab-4-savings"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
