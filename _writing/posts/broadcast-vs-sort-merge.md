---
title: Broadcast join vs sort-merge join: we ran both at three sizes
date: 2026-12-05
subject: data
audience: builders
kind: decision
draft: false
summary: A broadcast join copies the small table to every machine so the big table never moves; a sort-merge join moves both tables across the network. We joined a 5,000,000-row table to dimensions of three sizes both ways. Broadcast was faster while the small table fitted in the driver's memory, and failed outright once it didn't.
linkedin: Someone adds a broadcast hint, the job gets twice as fast, and everyone copies the hint everywhere. Then one dimension grows and the job dies with "not enough memory to build and broadcast the table". We ran both joins at three sizes on a laptop. Here is where broadcast stops paying.
deeper: /learn/fundamentals/performance/
deeper_label: Performance fundamentals
---

Kavya's nightly job joins five crore order lines to a product table. A colleague told her to add a broadcast hint, one word in the code, and the join got twice as fast. She was so pleased that she put the same hint on every join in the pipeline.

Three months later the customer table, one of those "small" tables, had grown past a few hundred megabytes. The job died at 2 a.m. with an error saying Spark did not have enough memory to build and broadcast the table.

Both things were true: the hint made her job faster, and the hint killed it. Which one you get depends on one number, the size of the small table. So we measured it.

## Where each join moves data

A **join** matches rows from two tables on a key, such as `product_id`. On one machine that is easy. On a cluster the rows are spread over many **executors**, the worker processes that do the actual work, and rows with the same key are usually on different machines. Before Spark can match them, it has to bring them together. There are two main ways.

{{drawing: bsm-hero}}

- **Broadcast join.** Spark pulls the whole small table to the **driver**, the one process that plans and coordinates the job. The driver turns it into a lookup table and sends a full copy to every executor. Each executor then walks through its own rows of the big table and looks each key up locally. The big table never moves.
- **Sort-merge join.** Spark cuts both tables into buckets by key and sends each bucket to one executor. This step is the **shuffle**: rows of both tables, the big one included, cross the network. Each executor then sorts its two halves by key and walks down them together, like merging two sorted lists.

Broadcast saves the shuffle of the big table. Sort-merge saves memory, because nobody ever has to hold a whole table at once.

## What we ran

We ran this on a laptop (8 GB of RAM, Apple M2) with local Spark 3.5.1, with the driver given 1 GB of memory. A 5,000,000-row table was joined to a dimension of 10,000, 500,000 and 3,000,000 rows, then summed. Each join was forced to be either broadcast or sort-merge, so Spark could not choose for us. The times are the median of three runs after one warm-up run.

{{drawing: bsm-bars}}

| Dimension rows | Dimension size | Broadcast | Sort-merge | Shuffled by sort-merge |
|---|---|---|---|---|
| 10,000 | 0.7 MB | 1.01 s | 2.58 s | 36.4 MB |
| 500,000 | 36 MB | 1.73 s | 3.04 s | 78.5 MB |
| 3,000,000 | 216 MB | failed: not enough memory | 5.9 s | 247 MB |

Three things stand out.

1. **While it fits, broadcast wins clearly.** At 10,000 rows it was about two and a half times faster. At 500,000 rows it was still about one and three quarter times faster.
2. **Sort-merge pays for the big table, not the small one.** Even with a tiny 0.7 MB dimension, sort-merge shuffled 36.4 MB, because the 5,000,000-row table had to move too. The broadcast runs shuffled only about 20 KB, for the final sum. (That counter doesn't include the broadcast copy itself, which travels separately.)
3. **Broadcast doesn't slow down gracefully. It stops.** At 3,000,000 rows there was no slow broadcast run to compare. Spark refused with "Not enough memory to build and broadcast the table to all worker nodes". Sort-merge, given the same 1 GB, finished in 5.9 seconds.

## Why the third run broke

A broadcast depends on one process having room for the whole small table. That process is the driver.

{{drawing: bsm-jugs}}

The 216 MB figure is the table's raw bytes. To broadcast it, the driver collects all 3,000,000 rows and builds them into an in-memory lookup table, and data held as objects in memory takes more room than the same bytes on disk. The driver's 1 GB is also not all free: Spark keeps some for itself, and the driver is still running the rest of the job. On this laptop that was enough to tip it over. Our page on [the Spark driver running out of memory](/learn/spark-driver-out-of-memory/) explains what lives in the driver and why it fills up.

Sort-merge had no such cliff. It never needs one place to hold a whole table, so as the data grows it gets slower, not dead.

## Laptop sizes and real clusters

These sizes are scaled to a laptop. On a real cluster the driver might have 16 or 64 GB and there might be dozens of executors, so the point where broadcast breaks moves a long way up. Two things change, and only one of them is good news.

{{drawing: bsm-copies}}

- **The memory cliff moves up.** A bigger driver can hold a bigger table. The shape of the curve does not change: there is still a size where the driver can't hold it, and there the job fails instead of slowing down.
- **The copying cost grows.** On a laptop there is one executor, so there is one copy. On a cluster every executor gets its own. Say a 500 MB table goes to 40 executors: that is 20 GB sent over the network before a single row is joined, and 500 MB of memory taken in each executor. Somewhere before the cliff, broadcast stops being the cheap option.

That is why Spark only broadcasts on its own when it believes a table is small. In open-source Spark the setting `spark.sql.autoBroadcastJoinThreshold` defaults to 10 MB. With **adaptive query execution** (AQE), where Spark re-plans the query while it runs using the real sizes it has just seen, Spark can also switch a planned sort-merge join to a broadcast once it sees one side is small. We switched both off here, to compare the two joins fairly.

## Pick this when

- **Pick broadcast** when the small side is small for real: a lookup table, a list of products or branches, a calendar. Tens of megabytes is comfortable on most clusters, and it saves the shuffle of the big table.
- **Pick sort-merge** when both sides are large, when the "small" side keeps growing, or when you can't be sure how big it will be next quarter. It is slower at small sizes and never falls off a cliff.
- **Let Spark choose** for most joins. Keep AQE on, keep a sensible broadcast threshold, and add a hint only where you have measured a reason.

## What goes wrong

1. **A hint on every join.** A broadcast hint overrides Spark's size check. It is a promise that the table is small, and nobody re-checks that promise when the table grows.
2. **Raising the threshold to 1 GB to "make it faster".** Every table under that size is now copied to every executor through the driver. The job that fails is the one where the table grew a little.
3. **Trusting the estimate.** Spark guesses a table's size from statistics, and a filtered table or a view can be guessed wrong in either direction. Look at the plan, where `BroadcastHashJoin` or `SortMergeJoin` tells you what was really chosen.
4. **Forgetting the driver.** A broadcast's first stop is the driver. A small driver on a big cluster is exactly the setup in which a broadcast fails while every executor sits idle.
5. **Blaming the join for skew.** If one key holds half the rows, sort-merge is slow because one executor gets half the work. That is a different problem from broadcast versus sort-merge, with a different fix.

## Five questions to check your own joins

1. Which of your joins carry a broadcast hint, and how big is each hinted table today?
2. How fast is each of those tables growing?
3. Is adaptive query execution switched on in your jobs?
4. What is your broadcast threshold, and who set it, and why?
5. How much memory does your driver have, compared to the largest table you broadcast?

A broadcast is a bet that the small table stays small. Check the bet before the table checks it for you.
