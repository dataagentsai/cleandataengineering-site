"""Module 1: From sources to gold on Databricks (mid-level). Content only; _modules/build.py renders it.

Lesson bodies are the site's small markdown (see _writing/build.py markdown()): ## headings, lists, tables,
`code`, **bold**, [links](...), ``` blocks and {{drawing: name}}.
"""

SLUG = "sources-to-gold"
TITLE = "From sources to gold on Databricks"
LEVEL = "Mid-level"
HOURS = "about 6 hours"
SUMMARY = ("Build a small pipeline the way production teams do: files land, load exactly once into bronze, become trusted "
           "silver, then a gold star schema a dashboard can rely on. Then keep it fast and cheap.")
FOR_WHOM = ("You write SQL and some Python, and you've seen a data pipeline before. You want to build one that survives retries, "
            "bad data and growth. New to data? Start with [the whole data system, end to end](/learn/data-systems/) first.")
OUTCOMES = [
    "Load new files exactly once, and explain why reruns are safe",
    "Turn messy rows into trusted silver: typed, checked, de-duplicated, with bad rows quarantined",
    "Make every write idempotent with MERGE, and spot INSERT-shaped bugs",
    "Model a gold star schema whose totals reconcile to the cent",
    "Keep Delta tables healthy, and name what really drives the Databricks bill",
]
LABS_REPO = "https://github.com/dataagentsai/cde-labs"

LESSONS = [
    ("the-journey", "The journey, and the job of each layer", 8, r"""
A pipeline is a promise: *the number on the dashboard is right, and it will still be right tomorrow.* Medallion layers keep that promise by giving every step **one job and one test**.

{{drawing: journey}}

| Layer | Its one job | Its test |
|---|---|---|
| Landing | Receive files exactly as the source sent them | Nothing is changed or deleted |
| Bronze | Keep every row as it arrived, plus where it came from | You can rebuild everything downstream from it |
| Silver | One trusted row per real thing (an order, a customer) | Typed, checked, no duplicates, safe to rerun |
| Gold | Shape the data for questions people ask | Totals reconcile; every key has a match |

## Why not go straight to gold?

Because sources are messy and requirements change. If you clean while loading and later find a bug in the cleaning, the raw data is gone. **Bronze is your undo button.** Silver is where you fix things once, for every use. Gold is cheap to rebuild because silver is trustworthy.

## Where does this step belong?

When a new piece of logic turns up, ask these questions in order. Most medallion mistakes are a step sitting one box too far left or right.

{{drawing: layer-test}}

## Check yourself

1. A colleague wants to convert prices to AUD while loading into bronze. What do you say?
   *Keep bronze as received. Do the conversion in silver (if every use needs it) or in gold (if one report needs it).*
2. What lets you rebuild silver after you find a bug in its rules?
   *Bronze, because it kept every row as it arrived.*
3. Which layer owns "one row per order"?
   *Silver.*
"""),
    ("load-exactly-once", "Loading new files exactly once", 9, r"""
The hardest word in ingestion is **once**. Load a file twice and revenue doubles. Skip one and it silently drops. The fix isn't care, it's a mechanism.

## The checkpoint is the mechanism

A streaming read with a **checkpoint** records which files it has already loaded. Run it again and it reads only new files. On Databricks this is **Auto Loader** (`format("cloudFiles")`):

```
spark.readStream.format("cloudFiles")
  .option("cloudFiles.format", "csv")
  .option("cloudFiles.schemaLocation", checkpoint + "_schema")
  .load(landing_folder)
  .writeStream.option("checkpointLocation", checkpoint)
  .trigger(availableNow=True)
  .toTable("bronze_orders")
```

`trigger(availableNow=True)` means *load everything new, then stop*. You get a batch job with a memory: schedule it hourly or daily, and it picks up exactly what arrived since last time.

## What Auto Loader adds

- **Finding files:** it lists the folder (directory listing), or for very large folders listens for cloud storage events (file notification).
- **Schema tracking:** it stores the schema it saw, and new columns can be added as they appear.
- **Rescued data:** values that don't fit the schema go into a `_rescued_data` column instead of failing the load or vanishing.

## Bronze rules of thumb

- Keep columns as text, or as received. Typing is silver's job.
- Add `_source_file` and `_ingested_at`. When something looks wrong, "which file, when?" is always the first question.
- Never edit files in landing after they arrive. A changed file can look new or be ignored, depending on settings.

## What breaks "exactly once"

| Mistake | What happens |
|---|---|
| Deleting or moving the checkpoint | Every file loads again: duplicates |
| Two jobs writing with one checkpoint | Corrupted progress, confusing failures |
| Re-sending a file under a new name | Looks new, so it loads again. Silver's de-duplication must catch it |

## Check yourself

1. Your bronze table has every day-1 row twice. What do you suspect first?
   *The checkpoint was lost or reset, or the file was re-sent under a new name.*
2. Why does `availableNow` suit a daily job?
   *It processes everything new, then stops, so you only pay for compute while there's work.*
3. Where do values that don't match the schema go with Auto Loader?
   *The `_rescued_data` column.*

Practise it in **Lab 1**.
"""),
    ("trustworthy-silver", "Making data trustworthy in silver", 10, r"""
Silver turns *what arrived* into *what's true*: one row per real thing, with real types, and rules you can name.

## 1. Types, without crashing

On Databricks serverless, ANSI mode is on: `CAST('abc' AS INT)` fails the whole job. Use `try_cast` and `try_to_timestamp`. They return NULL for a bad value, so you can see it and decide what to do with it.

## 2. Rules, and a quarantine

Write each rule with a plain reason: *quantity must be positive*, *missing customer*, *order date is not a real date*. Rows that pass go on. Rows that fail go to a **quarantine table with the reason**.

{{drawing: quarantine}}

On Databricks you can write the same rules as **expectations** in a Lakeflow Declarative Pipeline: warn (keep the row, count it), drop, or fail the update. Pick per rule: a missing customer might be droppable, while a broken key should stop the line.

## 3. One row per thing: latest version wins

Sources re-send rows and send updates. Rank each key's rows by a reliable `updated_at` and keep the newest. If there's no trustworthy timestamp, say so in the design. "Latest" then means "last loaded", which is weaker.

## 4. MERGE, not INSERT

```
MERGE INTO silver_orders t
USING incoming s ON t.order_id = s.order_id
WHEN MATCHED AND s.updated_at > t.updated_at THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
```

Run it twice and nothing changes. That's **idempotent**. An `INSERT` run twice doubles the data, and that's behind most "revenue doubled overnight" incidents. For change feeds from a database, Lakeflow's **AUTO CDC** does this matching for you, including deletes and history (SCD type 2). See [SCD2 with AUTO CDC vs PySpark](/learn/scd2-auto-cdc-vs-pyspark/).

## Check yourself

1. Why quarantine instead of dropping?
   *So the source team can fix the cause, and so your counts reconcile: received = accepted + quarantined.*
2. You run the silver job twice by accident. What protects you?
   *MERGE on the business key, with a "newer wins" condition.*
3. Which rows should *fail* a pipeline rather than be dropped?
   *Ones that signal a broken source or contract, like a missing key on every row, where carrying on would publish wrong numbers.*

Practise it in **Lab 2**.
"""),
    ("gold-for-questions", "Shaping gold for the questions people ask", 9, r"""
Gold exists for its readers: dashboards, analysts, AI assistants. The most reliable shape for them is still the **star schema**.

## Facts and dimensions

- A **fact table** has one row per event at a stated **grain** ("one row per placed order"), holding numbers you add up: quantity, revenue.
- **Dimension tables** hold the words you group and filter by: customer city, product category.

State the grain in one sentence before writing SQL. Most double-counting bugs come from an unclear grain.

## The Unknown row

Order `O0085` is for product `P99`, which the catalogue doesn't know. An inner join silently drops it, and revenue is wrong with no error. Instead, every dimension gets an **Unknown** row, and fact rows with no match point at it. The sale stays countable and the gap is visible: `WHERE product_id = 'UNKNOWN'`.

## Reconcile, every run

Cheap checks that catch expensive mistakes:

| Check | Catches |
|---|---|
| Fact rows = qualifying silver rows | Rows lost or duplicated in joins |
| No fact key without a dimension row | Orphans hidden by inner joins |
| Gold summary total = fact total | Aggregation bugs |
| Revenue matches the source system's own total | Everything above, from outside |

## One definition per number

If "revenue" is computed in five dashboards, you'll get five numbers. Define it once, in a semantic layer. On Databricks that's a **metric view**. See [Metric views, taught from zero](/learn/metric-views/) and [Table, view, materialized view or metric view](/learn/table-view-materialized-view-metric-view/).

## Check yourself

1. What is the grain of `fact_sales` in Lab 3?
   *One row per placed order.*
2. Why not just inner-join to `dim_product`?
   *Orders for unknown products would disappear from revenue with no error.*
3. A dashboard total is 2% lower than finance's. Which check do you run first?
   *Fact rows vs qualifying silver rows, then orphan keys, to find out where rows were lost.*

Practise it in **Lab 3**. Go deeper: [Gold data modelling](/learn/gold-data-modelling/), [Silver to gold](/learn/silver-to-gold/).
"""),
    ("healthy-tables", "Keeping Delta tables healthy", 8, r"""
A Delta table is Parquet files plus a **transaction log** (`_delta_log`) that says which files make up each version. Most health problems are about files: too many, too small, or kept too long.

## Small files

Frequent small writes (streaming, hourly batches, over-partitioning) leave thousands of tiny files. Each query must list and open every one. Queries slow down and the compute bill rises.

- **OPTIMIZE** compacts small files into large ones. Data and history are unchanged.
- **Predictive optimization** runs OPTIMIZE, VACUUM and statistics collection for you on Unity Catalog managed tables.
- **Liquid clustering** (`CLUSTER BY`, or `CLUSTER BY AUTO`) keeps rows with similar values together, so filters and MERGEs read less. It replaces most uses of partitioning and Z-ORDER.

{{drawing: dbx-small-files}}

## History and time travel

Every write is a version. `DESCRIBE HISTORY` shows who did what and when. `VERSION AS OF` reads an old version. It's your first tool for "the numbers changed yesterday".

## VACUUM, and why it waits

Files replaced by OPTIMIZE or updates stay on disk, because time travel and running readers may need them. **VACUUM** deletes the ones older than the retention period, **7 days by default**. Shortening it can break long-running readers and removes time travel. Run `VACUUM ... DRY RUN` first to see what would go.

{{drawing: dbxq-optimize-vacuum}}

## Check yourself

1. A table has 40,000 files averaging 200 KB. What do you do?
   *Compact it (OPTIMIZE or predictive optimization), and fix the writer so it makes fewer, larger files.*
2. Why not set VACUUM retention to zero to save storage?
   *You'd lose time travel, and readers still using old files could fail.*
3. What does liquid clustering change for a MERGE on `order_id`?
   *Matching rows sit together, so the MERGE reads far fewer files.*

Practise it in **Lab 4**. Watch it measured: [Delta internals, recorded](/learn/data-platform-sim/delta/).
"""),
    ("what-it-costs", "What it costs, and where the waste hides", 8, r"""
On Databricks you pay for **compute time**, measured in DBUs (Databricks Units) at a rate that depends on the kind of compute, plus your cloud provider's machines and storage where you run classic compute. Storage is usually the small part. Compute is the big part.

## The kinds of compute, in plain words

| Compute | Good for | Watch out for |
|---|---|---|
| Serverless (jobs, notebooks, SQL) | Starts fast, stops when idle, no tuning | Less control; check its rates for very steady heavy workloads |
| Job compute (classic) | Scheduled pipelines | Size it; it runs only while the job runs |
| All-purpose compute | Interactive development | The priciest rate; easy to leave running |
| SQL warehouse | BI and SQL queries | Auto-stop settings; one per team, not one per person |

## Where the waste hides

- **Idle compute:** all-purpose clusters left on overnight.
- **Reading too much:** full scans because tables are badly laid out (Lesson 5), or SELECT * into wide gold tables.
- **Reprocessing everything:** rebuilding history every night instead of loading increments (Lesson 2) and merging (Lesson 3).
- **Small files:** every query pays the listing and opening tax.

{{drawing: dbx-leaky-bucket}}

## A habit that pays

For every scheduled job, know three numbers: **how long it runs, how often, and on what compute**. Multiply them and you have its share of the bill. Then ask: can it run less often, read less, or run on cheaper compute?

Go deeper with the full set: [Databricks compute and cost](/learn/databricks-compute/), especially [how billing works](/learn/databricks-compute/how-billing-works/) and [cost-saving hacks](/learn/databricks-compute/cost-saving-hacks/).

## Check yourself

1. Which usually costs more for a nightly pipeline: job compute or all-purpose compute?
   *All-purpose. Pipelines belong on job compute or serverless.*
2. A pipeline rebuilds five years of history every night. What's the cheaper design?
   *Load only new data incrementally and MERGE it in.*
3. What three numbers tell you a job's share of the bill?
   *Run time, frequency, and the compute's rate.*
"""),
]

LABS = [
    ("01_land_to_bronze", "Land files into bronze, incrementally", 25, "Auto Loader with a checkpoint; prove reruns add nothing."),
    ("02_bronze_to_silver", "Clean bronze into silver, safely", 30, "try_cast, quarantine with reasons, latest-wins, MERGE vs INSERT."),
    ("03_silver_to_gold", "Model silver into a gold star schema", 30, "Dimensions with Unknown rows, a fact table, totals that reconcile."),
    ("04_maintenance_and_cost", "Keep Delta tables fast and cheap", 25, "Make small files, OPTIMIZE them, read history, VACUUM DRY RUN."),
]

SIMULATIONS = [
    ("/learn/data-platform-sim/", "Sources to gold, step by step",
     "Run scenario 2 (the same file sent again, our pipeline), then scenario 3 (a naive pipeline). Watch revenue stay right, then double. Which two design choices made the difference?"),
    ("/learn/data-platform-sim/delta/", "Delta internals: log, time travel, VACUUM",
     "Step through the transaction log. After OPTIMIZE, which files does the table use, and which are only kept for time travel?"),
    ("/learn/data-platform-sim/data-quality/", "Data quality, recorded",
     "Find a rule that warns and one that blocks. Which would you use for a missing customer, and which for a missing order_id?"),
    ("/learn/data-platform-sim/performance/", "Spark performance: 12 problems measured",
     "Find the small-files and the skew problems. What did each fix change in the measured time?"),
]

SCENARIOS = [
    ("revenue-doubled", "Revenue doubled on Tuesday",
     "Monday's revenue on the dashboard is exactly twice what finance reports. Nobody changed the code. On Monday night an engineer \"cleaned up old folders\" in the storage account to save space.",
     ["What do you check first, and in which table?", "What is the most likely cause?", "How do you fix the data, and what stops it happening again?"],
     """**Check first:** bronze, grouped by `_source_file` and `_ingested_at`. You'll likely see Monday's file loaded twice, at two different times.

**Likely cause:** the clean-up deleted the ingestion **checkpoint**, so Auto Loader treated every file as new and loaded them again. Silver then received duplicates. If silver uses INSERT, or de-duplicates only within one batch, they flow through to gold.

**Fix the data:** de-duplicate bronze (or ignore the second load by `_ingested_at`), then MERGE into silver on `order_id` with latest-wins, and rebuild gold. Reconcile against finance's total before telling anyone it's fixed.

**Prevent it:** keep checkpoints in a protected location and never under "temp" folders. Make silver a MERGE on the business key so duplicates can't reach gold. Add a reconciliation check (rows received per file vs rows in bronze) that fails loudly."""),
    ("silver-slower", "The silver job got three times slower in a month",
     "The nightly bronze-to-silver MERGE took 8 minutes in October and 25 minutes now. Data volume grew only 10%. The table is written every 15 minutes by a streaming job, and nobody has run maintenance.",
     ["What two numbers do you look at first?", "What is the most likely cause?", "What do you change, in order?"],
     """**Look first:** `DESCRIBE DETAIL silver_orders` (numFiles and sizeInBytes, so average file size) and the MERGE's query profile (files read vs files in the table).

**Likely cause:** 15-minute writes created tens of thousands of small files, and the MERGE scans most of them to find matching `order_id`s.

**Change, in order:**
1. Compact now with `OPTIMIZE`, and turn on predictive optimization so it stays compact.
2. Add **liquid clustering** on `order_id` (or the merge key) so the MERGE reads only the files that can match.
3. Narrow the MERGE source to recent changes, and add a date condition if updates only touch recent orders.
4. Re-measure, and record the before and after numbers in the job's runbook."""),
]

QUIZ = [
    ("Which layer should keep values exactly as they arrived?", ["Bronze", "Silver", "Gold"], 0,
     "Bronze is the replayable record. Cleaning happens in silver."),
    ("What makes Auto Loader load each file only once?", ["The file names", "The checkpoint", "The table's primary key"], 1,
     "The checkpoint records which files were processed. Lose it and files load again."),
    ("What does trigger(availableNow=True) do?", ["Runs forever", "Processes everything new, then stops", "Processes one file per run"], 1,
     "It makes a stream behave like an incremental batch job."),
    ("On serverless, CAST('abc' AS INT) fails the job. What do you use instead?", ["try_cast", "coalesce", "A UDF"], 0,
     "try_cast returns NULL for bad values, so you can quarantine them with a reason."),
    ("Why quarantine bad rows instead of dropping them?", ["It's faster", "So counts reconcile and the source can be fixed", "Delta requires it"], 1,
     "received = accepted + quarantined, and the reason tells the source team what to fix."),
    ("The silver job runs twice by accident. What keeps the data right?", ["INSERT with a filter", "MERGE on the business key", "VACUUM"], 1,
     "MERGE is idempotent: a second run changes nothing."),
    ("An order references a product missing from the catalogue. Best gold design?", ["Inner join and drop it", "Point it at an Unknown product row", "Fail the pipeline"], 1,
     "The sale stays countable, and the gap is easy to find."),
    ("What does OPTIMIZE change?", ["The data values", "How many files hold the data", "The table's history"], 1,
     "It compacts small files. Data and history are unchanged."),
    ("Why does VACUUM keep 7 days of old files by default?", ["For time travel and running readers", "To save money", "Because Parquet requires it"], 0,
     "Old files serve time travel and readers that started before a change."),
    ("Which compute is usually the most expensive choice for a nightly pipeline?", ["Job compute", "Serverless jobs", "All-purpose compute"], 2,
     "All-purpose compute is for interactive work. Scheduled pipelines belong on job compute or serverless."),
]

CAPSTONE = r"""
Extend the pipeline you built in the labs with a **third day** of data that brings two real-world changes:

1. **A new column:** the source starts sending `discount_pct`. Let Auto Loader add it to bronze, carry it into silver, and use it in gold revenue.
2. **A price change:** product `P01` goes up from 18.50 to 19.50 on day 3. Gold must use the price *at the time of the order*. Keep price history in `dim_product` as SCD type 2 (valid_from, valid_to, is_current), and join facts on the order date.

**Done when:** all of lab 3's checks still pass, day-1 orders still use 18.50, day-3 orders use 19.50, and a rerun changes nothing.

**Help:** [SCD2 with AUTO CDC vs PySpark](/learn/scd2-auto-cdc-vs-pyspark/) · [Gold data modelling](/learn/gold-data-modelling/). Share your notebook as a pull request to [cde-labs](https://github.com/dataagentsai/cde-labs) under `capstones/` if you'd like a review.
"""

LAB_STYLE = "notebook"
CAPSTONE_TITLE = "Day 3: a new column and a price change"
ROUTE = [("lesson", "the-journey"), ("lesson", "load-exactly-once"), ("lab", "01_land_to_bronze"),
         ("lesson", "trustworthy-silver"), ("lab", "02_bronze_to_silver"),
         ("lesson", "gold-for-questions"), ("lab", "03_silver_to_gold"),
         ("lesson", "healthy-tables"), ("lesson", "what-it-costs"), ("lab", "04_maintenance_and_cost"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
ROUTE_BLURB = ("Six short lessons, four practicals that run free on Databricks or Google Colab, four simulations, two incidents "
               "to solve, a quiz and a capstone.")
CAPSTONE_MINS = 90
LABS_TITLE = "Four labs, one pipeline"
