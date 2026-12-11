"""Module: Spark performance, measured (mid-level). Content only; _modules/build.py renders it."""

SLUG = "spark-performance"
TITLE = "Spark performance, measured"
LEVEL = "Mid-level"
HOURS = "about 5 hours"
SUMMARY = ("Make slow Spark jobs fast for reasons you can show: read the plan, find the shuffle, choose the join, "
           "fix skew and lay out files so queries read less. Every claim is measured in a lab.")
FOR_WHOM = ("You've written Spark (PySpark or SQL) and you've waited on a slow job without knowing why. Comfortable with "
            "[From sources to gold](/learn/modules/sources-to-gold/), or the same ideas elsewhere.")
OUTCOMES = [
    "Explain how Spark runs a job: driver, executors, stages, tasks and shuffles",
    "Read a query plan and point at every shuffle before running anything",
    "Choose between a shuffle join and a broadcast join, and know when broadcast goes wrong",
    "Measure skew (max ÷ median partition) and fix it with AQE or salting",
    "Lay out files and partitions so queries read less, and say when caching helps",
]
OVERVIEW_DRAWING = "dbx-small-files"
ROUTE_BLURB = ("Five short lessons, four practicals that run free on Databricks or Google Colab, two recorded simulations, "
               "two slow-job incidents to solve, a quiz and a capstone.")
LAB_STYLE = "notebook"
LABS_TITLE = "Four labs, every claim measured"
COLAB_NOTE = "The labs generate their own data, so there's nothing to download. Times on Colab are slower and noisier than on a cluster: compare before with after, not with anything else."
CAPSTONE_TITLE = "Make a slow job fast, and prove it"
CAPSTONE_MINS = 90
LABS_REPO = "https://github.com/dataagentsai/cde-labs"

LESSONS = [
    ("how-spark-runs", "How Spark runs your code", 9, r"""
Spark splits your data into **partitions** and works on them in parallel. Knowing who does what is the first step to knowing why a job is slow.

| Piece | What it does |
|---|---|
| Driver | Plans the work and hands out tasks. One per application |
| Executors | Do the work. Each runs several tasks at once, one per core |
| Task | One unit of work on one partition |
| Stage | A group of tasks that run without moving data between machines |
| Shuffle | Moving rows between executors so related rows meet. It ends one stage and starts the next |

## Narrow and wide

- **Narrow** steps (`filter`, `select`, `withColumn`) work on each partition where it sits. Cheap.
- **Wide** steps (`groupBy`, `join`, `distinct`, `orderBy`) need rows from many partitions together, so Spark **shuffles**: it writes rows to disk, sends them over the network and reads them back. Most of a job's time, memory and cost is usually here.

## Lazy until an action

Transformations only build a plan. Nothing runs until an **action** (`count`, `collect`, `write`, `display`). That's why you can read the plan *before* paying for the run, which is what Lab 1 teaches.

## The stage is as slow as its slowest task

A stage finishes when its last task does. 199 tasks finishing in 2 seconds and one in 20 minutes means a 20-minute stage. Keep that picture in mind for Lesson 4.

Watch it happen: [Spark internals, recorded](/learn/data-platform-sim/spark/).

## Check yourself

1. Which of these shuffles: `filter`, `groupBy`, `select`?
   *`groupBy`.*
2. Why does nothing run when you write `df.groupBy(...).agg(...)`?
   *Transformations are lazy. Only an action runs the plan.*
3. 199 tasks take 2 seconds and one takes 20 minutes. How long is the stage?
   *About 20 minutes. A stage is as slow as its slowest task.*
"""),
    ("read-the-plan", "Reading a plan, and the Spark UI", 8, r"""
`df.explain()` prints the plan Spark will run. Read it **bottom up**: the scan of your data at the bottom, the result at the top.

## What to look for

| In the plan | Means |
|---|---|
| `Exchange` (Photon: `ShuffleExchange…`) | A shuffle. Count them; each one is a cost |
| `BroadcastExchange`, `BroadcastHashJoin` | The small side of a join is copied to every task (good, when it really is small) |
| `SortMergeJoin`, `ShuffledHashJoin` | Both sides of the join were shuffled |
| `PartitionFilters: [day = 3]` | Folders were skipped (partition pruning) |
| `PushedFilters` | The filter was handed to the file reader, so less is read |
| `AdaptiveSparkPlan` | AQE may change the plan at runtime using real sizes |

## The Spark UI (or the query profile on Databricks)

After a run, look at three things:
1. **Stages:** which one took longest?
2. **Tasks in that stage:** is the max far above the median? That's skew.
3. **Shuffle read and write sizes:** gigabytes moved for a small result means you're shuffling too early or too much.

## Check yourself

1. Where in the plan do you start reading?
   *At the bottom, with the scans.*
2. What does `Exchange` mean?
   *A shuffle: rows moving between executors.*
3. In the UI, one task's time is 30 times the median. What's the likely problem?
   *Data skew.*

Practise it in **Lab 1**.
"""),
    ("joins", "Joins: shuffle or broadcast", 9, r"""
Most slow jobs have a join in them. Spark has two main ways to join.

## Shuffle join

Both sides are shuffled by the join key, so matching rows land in the same task. This works for any size, but you pay to move **both** tables. Spark uses a sort-merge join or a shuffled hash join; Photon prefers hash joins.

## Broadcast join

If one side is small, Spark sends a full copy of it to every executor. The big side **doesn't move at all**. It's often much faster.

- Spark does this automatically below `spark.sql.autoBroadcastJoinThreshold` (10 MB by default; Databricks often sets more).
- `F.broadcast(df)`, or the SQL hint `/*+ BROADCAST(t) */`, asks for it explicitly.
- **AQE** can switch a shuffle join to broadcast at runtime once it sees how small one side really is.

## When broadcast goes wrong

- The "small" table isn't small: 2 GB copied to every executor means out-of-memory errors.
- Spark can't tell how big a side is (no statistics, or a filter it can't estimate), so it falls back to a shuffle. Check the plan, then hint.

## Other habits that make joins cheap

- **Filter and select before you join.** Less data shuffled.
- **Join on the same types.** Joining a string key to an integer key forces casts and can stop optimisations.
- **Watch for row explosions.** A key that repeats on both sides multiplies rows. Check counts before and after.

## Check yourself

1. In a broadcast join, which side moves?
   *Only the small side, copied to every executor. The big side stays where it is.*
2. Why might Spark shuffle a table you know is small?
   *It can't estimate the size (no stats, or a complex filter), or the table is above the threshold.*
3. Name one habit that makes any join cheaper.
   *Filter and select columns before joining.*

Practise it in **Lab 2**.
"""),
    ("skew", "Skew: when one task does all the work", 8, r"""
**Skew** is when one key holds far more rows than the others: one big customer, a default value like `0` or `UNKNOWN`, or NULLs. Grouping or joining on that key sends all its rows to **one task**. The rest finish quickly and wait.

## Spot it

- Spark UI or query profile: one task's duration or input far above the median.
- In data: `GROUP BY key ORDER BY COUNT(*) DESC` shows the hot keys.
- A simple rule used by detectors: **biggest partition ÷ median partition > 5**.

## Fix it, in this order

1. **Let AQE do it.** Adaptive query execution splits skewed partitions in joins automatically (`spark.sql.adaptive.skewJoin.enabled`, on by default in recent Spark and on Databricks).
2. **Deal with junk keys.** If the hot key is NULL or `UNKNOWN`, filter it out, or handle it separately and union it back.
3. **Broadcast** the other side if it's small. Skew on the big side then doesn't matter, because it doesn't shuffle.
4. **Salt.** Add a random 0–N to the hot key so its rows spread across N tasks, then aggregate in two steps (Lab 3).

## Check yourself

1. Why does skew make the whole stage slow?
   *The stage waits for its slowest task, which holds the hot key.*
2. What's the cheapest fix to try first for a skewed join?
   *Check that AQE skew-join handling is on.*
3. After salting, why do you need two aggregation steps?
   *The first step adds up per (key, salt). The second adds those partial sums per key.*

Practise it in **Lab 3**.
"""),
    ("read-less", "Files, partitions and caching: read less", 8, r"""
The fastest data is data you don't read.

## Files

- Aim for files of roughly **128 MB to 1 GB**. Thousands of tiny files cost listing and opening time on every query (Lab 4).
- On Delta, compact with `OPTIMIZE`, or let predictive optimization do it.

## Partitions on disk

- `partitionBy("day")` makes one folder per day, so a filter on `day` skips every other folder (**partition pruning**).
- Only partition by **low-cardinality columns you filter on often**, and keep each partition well above 1 GB. Partitioning by a high-cardinality column creates millions of tiny files.
- On Delta, **liquid clustering** (`CLUSTER BY`) gives most of the benefit without fixed folders, and can change later.

## Partitions in memory

- `spark.sql.shuffle.partitions` (200 by default) sets how many tasks follow a shuffle. AQE merges small ones for you.
- `repartition(n)` shuffles to exactly n partitions. `coalesce(n)` merges without a shuffle, but only to fewer.

## Caching

`cache()` keeps a DataFrame in memory for reuse **within one session**. It helps when you reuse the same expensive result several times, and hurts when you cache something used once. It's not supported on Databricks serverless: write an intermediate table instead. Databricks also has a disk cache that speeds repeated reads automatically.

## Check yourself

1. Which column makes a good disk partition: `order_id` or `order_date`?
   *`order_date`: few values, and often filtered on.*
2. What's the difference between `repartition` and `coalesce`?
   *`repartition` shuffles to any count; `coalesce` merges partitions without a shuffle, only to fewer.*
3. When does `cache()` help?
   *When the same expensive result is reused several times in one session.*

Practise it in **Lab 4**.
"""),
]

LABS = [
    ("spark_01_read_the_plan", "Read the plan, find the shuffle", 25, "Narrow vs wide steps; find and count shuffles before running."),
    ("spark_02_joins", "Joins: shuffle or broadcast", 25, "Force each join strategy, read the plans, compare times, prove the answers match."),
    ("spark_03_skew", "Find and fix data skew", 30, "Measure max ÷ median partition size, salt the hot key, aggregate in two steps."),
    ("spark_04_files_and_partitions", "Files and partitions: read less", 25, "200 small files vs 4; prove partition pruning from the files actually read."),
]

SIMULATIONS = [
    ("/learn/data-platform-sim/spark/", "Spark internals: jobs, stages, tasks, shuffle",
     "Step through one job. Where does the first stage end, and why? Count the shuffles and compare with what the plan in Lab 1 told you."),
    ("/learn/data-platform-sim/performance/", "Spark performance: 12 problems measured and fixed",
     "Find the skew problem and the small-files problem. Write down the before and after times for each, and name the fix in one sentence."),
]

SCENARIOS = [
    ("stuck-at-199", "Stuck at 199 of 200 tasks",
     "A nightly job that groups 300 million orders by customer used to take 12 minutes. Since a big marketplace customer joined, it takes 70 minutes. The Spark UI shows one stage where 199 tasks finish in under a minute and one runs for an hour.",
     ["What is happening, in one sentence?", "What two numbers in the UI confirm it?", "What do you try, in order?"],
     """**What's happening:** data skew. The new customer's orders all go to one task, and the stage waits for it.

**Confirm:** in that stage, the max task duration and input size against the median. A ratio far above 5 is skew. Then check the data: `GROUP BY customer_id ORDER BY COUNT(*) DESC` should show one customer far ahead.

**Try, in order:**
1. If the slow step is a join, check that AQE skew-join handling is on.
2. If the other side of a join is small, broadcast it.
3. For the group-by itself, salt the hot customer (spread it across 16–32 sub-keys) and aggregate in two steps.
4. Re-measure, and record the before and after numbers in the job's runbook."""),
    ("small-table-slow-join", "A 5 MB table makes a join take 40 minutes",
     "A job joins 2 billion events to a 5 MB country lookup table and takes 40 minutes. The plan shows a SortMergeJoin with an Exchange on both sides. The lookup table is read through a view that filters it with a complicated expression.",
     ["Why didn't Spark broadcast the small table?", "How do you confirm your fix worked before the next nightly run?", "What else would you check while you're there?"],
     """**Why no broadcast:** Spark couldn't estimate the lookup table's size through the complicated filter in the view, so it assumed it might be large and chose a shuffle join. That shuffled 2 billion events for nothing.

**Fix and confirm:** add a broadcast hint (`F.broadcast(lookup)` or `/*+ BROADCAST(c) */`), or simplify the view so Spark can size it. Then run `explain()` and check for **BroadcastHashJoin** and no Exchange on the events side. Then run once and compare the stage times.

**While you're there:** filter and select columns on the events before the join; check that the key types match on both sides; and check row counts before and after the join for unexpected duplicates in the lookup."""),
]

QUIZ = [
    ("Which step causes a shuffle?", ["filter", "withColumn", "groupBy"], 2,
     "Grouping needs all rows of a key together, so rows move between executors."),
    ("What does Exchange in a query plan mean?", ["A cache", "A shuffle", "A file write"], 1,
     "Exchange is a shuffle. Count them before tuning anything."),
    ("When does Spark actually run your transformations?", ["Immediately", "When an action like count or write is called", "When explain() is called"], 1,
     "Transformations are lazy. Actions trigger execution."),
    ("In a broadcast join, what moves across the network?", ["Both tables", "Only the big table", "Only the small table, copied to each executor"], 2,
     "The big side stays put, which is why broadcast is fast."),
    ("A 3 GB table is broadcast. The likely result?", ["Fastest possible join", "Out-of-memory errors on executors", "Spark ignores the hint silently, always"], 1,
     "Every executor must hold the full copy, so broadcast only small tables."),
    ("One task takes 30 times longer than the median in a stage. This is…", ["Data skew", "A small-files problem", "A broadcast join"], 0,
     "One task holding a hot key is the signature of skew."),
    ("Which fix should you try first for a skewed join?", ["Salting by hand", "Check that AQE skew-join handling is on", "Increase the driver's memory"], 1,
     "AQE splits skewed partitions automatically; hand-salting comes later."),
    ("Which is the better disk partition column?", ["order_id", "order_date", "amount"], 1,
     "Few distinct values, and often filtered on."),
    ("What does coalesce(4) do that repartition(4) doesn't?", ["Shuffles evenly", "Merges partitions without a shuffle", "Sorts the data"], 1,
     "coalesce only merges, so it's cheaper, but it can only reduce the count."),
    ("On Databricks serverless, you need to reuse an expensive result three times. Best option?", ["df.cache()", "Write it to an intermediate table", "Run it three times"], 1,
     "cache() isn't supported on serverless; a table is reusable and inspectable."),
]

CAPSTONE = r"""
Open **Lab 3** and **Lab 4** together. You'll build a slow job on purpose, then make it fast and prove it.

1. **Build the slow job:** take `events` from Lab 3 (80% of rows on key 0). Write it as 200 small Parquet files. Read them back, join to a 1,000-row `customers` table (made with `spark.range`) using the `merge` hint, and total `id` per customer.
2. **Measure it:** time the run, save the plan, and record the skew ratio from `partition_sizes`.
3. **Make it fast:** apply at least three fixes from this module (fewer files, a broadcast join, salting or AQE, selecting fewer columns early) **one at a time**, measuring after each.
4. **Prove it:** totals per customer must be identical before and after. Write a five-line runbook note: what was slow, each fix, the time after each, and what you'd monitor.

**Done when:** the answer hasn't changed, you can name the biggest single win with a number, and someone else could repeat your steps from the note.
"""

ROUTE = [("lesson", "how-spark-runs"), ("lesson", "read-the-plan"), ("lab", "spark_01_read_the_plan"),
         ("lesson", "joins"), ("lab", "spark_02_joins"),
         ("lesson", "skew"), ("lab", "spark_03_skew"),
         ("lesson", "read-less"), ("lab", "spark_04_files_and_partitions"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
