---
title: One slow task holds 199 others hostage: data skew and the supermarket queue
date: 2026-12-05
subject: data
audience: builders
kind: field-note
draft: false
summary: Data skew is when one key owns far more rows than the rest, so one task does most of the work while the others wait. We measured a skewed join on a laptop: the slowest task took 1,578 ms against a median of 29 ms. Salting and Spark's adaptive skew join both cut that slowest task to about a quarter of a second, but salting made the whole query slower on 4 cores, and this post explains why that is the honest, interesting part.
linkedin: 199 tasks finished in 29 milliseconds. One took 1,578. That is data skew, and it is a supermarket queue. We measured two fixes on a laptop, and one of them made the query slower. Here is why, and why it still wins on a cluster.
deeper: /learn/data-platform-sim/performance/
deeper_label: Spark performance: 12 problems
---

It is the Saturday before Diwali at a big supermarket in Chennai. All 200 tills are open. Most customers have a basket of ten things, and each till clears its queue in about two minutes.

At till 17, a caterer arrives with a trolley of 400 items for a wedding. The cashier starts scanning. Within two minutes, the other 199 cashiers are standing idle. The manager cannot close the shop, cash up or send anyone home until till 17 is done. Nobody can help, because a customer's trolley stays at one till.

That is data skew, and Spark has exactly the same problem.

## The queue, drawn

{{drawing: skq-queue}}

In Spark, the tills are **tasks**: small pieces of work that each handle one slice of the data. When you join or group by a key, such as a customer number, Spark sends every row with the same key to the same task. That is the rule that makes a join correct: all of customer 0's orders must meet customer 0's row in one place.

**Skew** is what happens when one key owns far more rows than the others. That one task gets the trolley. A Spark **stage**, a group of tasks that run side by side, finishes only when its last task finishes, so one slow task holds the whole stage hostage.

## We built a skewed join and measured it

We ran this on a laptop with local Spark (Apple M2, 8 GB of memory, 4 cores, Spark 3.5.1); the numbers are from one run each. The data: 4 million orders joined to 100,000 customers, then summed. Forty per cent of the orders belong to one customer, like a marketplace's own house account. The join used 200 tasks, Spark's default.

We ran the same join three ways:

1. **Skewed:** the plain join, with Spark's adaptive features switched off so we could see the raw plan.
2. **Salted:** the same join with the hot customer split into 32 pieces by hand (explained below).
3. **AQE skew join:** the plain join again, with Spark's adaptive skew handling switched on.

{{drawing: skq-bars}}

| Run | Join tasks | Slowest task | Median task | Task time, all tasks | Whole query |
|---|---|---|---|---|---|
| Skewed | 200 | 1,578 ms | 29 ms | 8.7 s | 3.88 s |
| Salted, 32 buckets | 200 | 207 ms | 35 ms | 9.8 s | 5.81 s |
| AQE skew join | 207 | 252 ms | 26 ms | 6.7 s | 3.30 s |

All three runs returned exactly the same total, down to the last decimal place. In the skewed run the join stage also spilled about 11 MB to disk, most likely from the hot task holding more rows than fit in its memory; the other two runs spilled nothing.

## Fix one: salting

Salting means giving the hot key extra, made-up variety so it spreads across many tasks.

{{drawing: skq-salt}}

1. Every order of customer 0 gets a random **salt**, a number from 0 to 31. Other customers get salt 0.
2. Customer 0's single row is copied 32 times, once for each salt.
3. The join now matches on customer *and* salt, so customer 0's 1.6 million orders are split across 32 tasks of about 50,000 each.

It worked on the slowest task: 1,578 ms became 207 ms. And yet the whole query got **slower**, 5.81 seconds instead of 3.88.

## Why salting lost on a laptop, and still wins on a cluster

This is the part most skew articles skip.

{{drawing: skq-cores}}

Our laptop has 4 cores, which means 4 cashiers for 200 tasks. The tasks queue up and run four at a time. When tasks queue like that, the stage takes roughly *all the work divided by 4*, and the one long task barely matters, because the other three cores keep chewing through the queue while it runs.

Salting adds work. Every order gets an extra column, the customer side grows by 31 copies, and the join reads slightly more shuffle data (52.5 MB against 48.6 MB). Total task time in the join stage went up from 8.7 to 9.8 seconds, and the extra steps before the join cost more again. With only 4 cashiers, more total work means a slower shop.

On a cluster with around 200 cores, each task gets its own core at once. Then the stage takes about as long as its **slowest** task, and the arithmetic flips: about 1.6 seconds for the skewed join against about 0.2 seconds salted. We did not run a cluster for this post. That last sentence is arithmetic from the measured task times, not a measurement, but it is the situation skew fixes are designed for.

So the honest rule: salting trades more total work for a shorter slowest task. It pays when you have enough cores for the tasks to run side by side, which on a real cluster is usually true.

## Fix two: let Spark do it (AQE)

**Adaptive query execution (AQE)** lets Spark look at the real sizes of the shuffled data between stages and change the plan. Its skew-join feature spots a partition much bigger than the median and splits it into several tasks, each joined with a copy of the matching rows from the other side. It is salting, done for you, only where it is needed.

In our run it turned 200 tasks into 207, cut the slowest task to 252 ms, and was the fastest of the three at 3.30 seconds, with no change to the code. It did less total work than salting, because it split only the one big partition.

One honest catch. By default AQE treats a partition as skewed only if it is over 256 MB and several times the median. Our laptop-sized hot partition was about 20 MB, so we lowered the threshold to 4 MB. On real data, hot partitions are usually well over 256 MB, and the defaults apply. AQE is on by default in recent Spark versions and on Databricks.

## What goes wrong

- **Looking only at the average.** A stage's average task time hides skew completely. Compare the slowest task with the median.
- **Adding machines.** More tills don't help a trolley that can't be split. Our skewed task would take just as long on a bigger cluster.
- **Salting everything.** Salting adds work to every row it touches. Salt only the hot keys, and only after AQE has failed to fix it.
- **Forgetting the nulls.** Rows with a missing key all hash to one task. A join on a column that is 30% null is a skewed join.
- **Judging a fix on a laptop.** As our numbers show, a fix that wins on a cluster can lose on 4 cores. Test where the job really runs.

## Five questions to check your own job for skew

1. In the slowest stage, how long is the slowest task compared with the median?
2. Which key values own the most rows, and what share of the table is the top one?
3. How many rows have a null or default key, such as 0 or "unknown"?
4. Is AQE on, and is its skew threshold sensible for your partition sizes?
5. If you salted a key, did you measure on the cluster where the job really runs?

One trolley can keep a whole supermarket open; find it, split it, and let the other 199 cashiers go home.
