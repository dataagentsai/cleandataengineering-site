---
title: Why did my Spark job take 40 minutes? Follow one row through the cluster
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: A slow Spark job is slow for a small number of reasons, and you can see all of them by following one row from the plan to the written file. This post walks one order through the cluster in a simulation, then shows with measured numbers where the minutes usually go. They go to the shuffle, to one overloaded task, to too many small files, and to work piled on the driver.
linkedin: Priya's Spark job took 40 minutes. Her rows needed only seconds of real work. Follow one row through the cluster and you can see exactly where the rest of the time went, with numbers from a real run.
deeper: /learn/data-platform-sim/spark/
deeper_label: Spark internals, hands-on
---

Priya runs the nightly Spark job at a grocery delivery company in Bengaluru. It adds up yesterday's orders by customer. Last night it ran for 40 minutes. A month ago it took 6.

She did what most of us do first: she doubled the number of machines. The next run took 38 minutes.

The machines were not the problem. To see what was, follow one row through the cluster, a single order for ₹780 from a customer in Pune, from start to finish. Every place that row waits is a place your minutes go.

## One row, start to finish

First, a few words. The **driver** is the one program that reads your code, makes a plan and hands out work. **Executors** are the worker programs on the cluster's machines. A **task** is one small piece of work: one slice of the data, called a **partition**, handled by one processor core. A **stage** is a group of tasks that can all run without swapping rows with each other.

Press Play, or Step through it.

{{drawing: otr-sim}}

The row did very little real work. Being read, checked and sorted took it a tiny fraction of a second. Almost all of the clock is the row *waiting*: for a free core, for every other map task to finish, for the network, and for the slowest task in its stage.

## Where the plan splits

Why did the row have to leave its first executor at all? Because of one line in Priya's code.

{{drawing: otr-plan}}

Reading and filtering are **narrow** steps: each row can be handled right where it already is. Grouping by customer is a **wide** step: all the orders of one customer must end up in the same task, wherever they started. Moving rows between tasks like this is called a **shuffle**, and the driver cuts the plan into two stages at exactly that point.

The tasks of the first stage are called **map** tasks. Each one sorts its rows into 200 piles, one for each task of the next stage, and writes them to its own local disk. The **reduce** tasks of the second stage each fetch their own pile from every map task. Nothing in stage 2 can start until stage 1 has completely finished.

## Where the 40 minutes usually go

When a Spark job is slow, the time is almost always hiding in one of four places.

{{drawing: otr-four-places}}

1. **The shuffle.** Every row is written to disk, sent across the network and read back. The more bytes you shuffle, the more minutes you pay, whatever the code does next.
2. **Skew.** One key, such as one very big customer, sends far more rows to one task than to any other. The whole stage waits for that one task.
3. **Small files.** Opening and listing 50,000 tiny files costs more than reading what is in them. Writing tiny files leaves the same problem for tomorrow's job.
4. **Work on the driver.** A `collect()` or a Python loop pulls data back to the one driver machine, and every executor sits idle while it works.

Doubling the machines helps none of these much. More executors do not make rows cross the network fewer times, and they cannot split one overloaded task. That is why Priya's job went from 40 minutes to 38.

## The proof, measured

We ran two small experiments on a laptop with local Spark (Apple M2, 8 GB of memory, 4 cores, Spark 3.5.1). The laptop was shared with other work, so times vary; the shuffle numbers are the middle of three runs, the skew numbers are from one run. Read them for their shape, not as a promise.

| What we ran | What we measured |
|---|---|
| Build 8 million rows and change one column of each (no shuffle) | 8.25 seconds, 16 tasks |
| Regroup the same 8 million rows (about 1.09 GB as raw text) by customer into 200 partitions | 14.33 seconds, about 1.7 times as long. 16 map tasks wrote about 1.02 GB of shuffle data, and 200 reduce tasks read it back |
| Join 4 million orders to 100,000 customers, with 40% of the orders on one customer | Slowest of the 200 join tasks: 1,578 ms. Median task: 29 ms |
| The same join with Spark's adaptive skew handling switched on | 207 tasks. Slowest: 252 ms. Whole query 3.30 s instead of 3.88 s |

Three honest notes. First, both of the first two steps build exactly the same rows, so the gap between 8.25 and 14.33 seconds is the shuffle. Second, on one laptop the "network" is local disk and memory. On a real cluster the piles cross real network links between machines, so the shuffle's share is often bigger, though we did not measure that. Third, for the adaptive skew run we lowered its size threshold from 256 MB to 4 MB, because a laptop-sized hot partition is only about 20 MB.

The skew line is the one to remember. One task took more than fifty times as long as the typical one. On a cluster where all 200 tasks run at once, the whole stage waits for that one.

## What goes wrong

- **Adding machines first.** It is the most expensive fix and rarely the right one. Look at the stages before you look at the cluster size.
- **Reading only the total time.** The job total hides everything. Open the slowest stage and compare its slowest task with its median task. A big gap means skew.
- **Shuffling more than you need.** Filter rows and drop columns *before* a join or a group-by, so fewer bytes cross the network.
- **Calling `collect()` on a big table.** It funnels everything through the driver. Write the result to a table instead.
- **Switching off adaptive query execution.** Adaptive query execution (AQE) lets Spark re-plan between stages: merging tiny partitions and splitting skewed ones. It is on by default in recent Spark versions. Check that nobody switched it off.

## Five questions to check your own slow job

1. Which stage took the longest, and does it start right after a shuffle?
2. How many bytes did that shuffle write, and could a filter or a narrower select have shrunk it?
3. In that stage, how much longer is the slowest task than the median task?
4. How many files did the job read, and how many did it write?
5. Is anything in the code pulling data back to the driver?

Your job is not slow everywhere; it is slow in the one or two places where rows wait, and now you know where to look.
