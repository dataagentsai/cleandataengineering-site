---
title: The shuffle, slowed down: watch 1 GB cross the network
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: A shuffle is Spark regrouping rows so that every row with the same key ends up in the same task. Every map task writes one block per reducer to its own disk, and every reducer fetches its block from every map task. This post slows that down in a simulation, then shows a measured run where regrouping 8 million rows wrote and read about 1.02 GB and took 14.33 seconds, against 8.25 seconds for the same work with no shuffle: about 1.7 times as long.
linkedin: Your Spark job reads 1 GB and writes 50 MB. So why does the Spark UI say it shuffled 1 GB? Watch a shuffle in slow motion, then see what it cost in a real run: the same work took about 1.7 times as long with a shuffle as without one.
deeper: /learn/shuffle-in-motion/
deeper_label: The shuffle in motion
---

Arjun's job at a payments company in Pune reads a day of transactions, about 1 GB, and writes a 50 MB summary per merchant. When it got slow, he opened the Spark UI expecting to see the reading or the writing at fault.

Neither was. The biggest number on the page said **Shuffle Write: 1 GB**. The job had moved almost every byte it read from one place to another, in the middle, where nobody had asked it to.

That middle step is the shuffle. It is the single most expensive thing Spark does routinely, and it is easier to understand slowed down.

## The shuffle in slow motion

Two words first. A **map task** is a task in the stage before the shuffle; it reads a slice of the data. A **reduce task**, or **reducer**, is a task in the stage after it; each reducer owns a share of the keys, say one in every 200 customers.

Press Play, or Step through it.

{{drawing: shf-sim}}

Watch three things:

1. **The map side writes everything.** Each map task decides, row by row, which reducer owns that row's key, and appends the row to that reducer's block. The blocks go to the map task's own local disk.
2. **There is a wall in the middle.** No reducer starts until the last map task finishes. One slow map task holds up the whole second stage.
3. **The reduce side is all-to-all.** Every reducer needs a block from every map task, so the number of fetches is map tasks times reducers. In our real run that was 16 times 200, which is 3,200 small fetches.

## A shuffle is a postal sort

If the simulation went by too fast, think of letters.

{{drawing: shf-post-office}}

Each sorting office (a map task) has a pile of letters for every city mixed together. It sorts them into one bag per city. Then each city's van (a reducer) drives to every sorting office and collects its bag. No van can leave until every office has finished sorting, and every letter is handled twice: once into a bag, once into a van.

That is why a shuffle is slow even when the code around it is simple. The cost is not in your logic. It is in writing every row to disk, sending it, and reading it back.

## The proof: one shuffle, measured

We ran this on a laptop with local Spark (Apple M2, 8 GB of memory, 4 cores, Spark 3.5.1). The laptop was shared with other work, so times varied from run to run; we timed each step three times and report the middle run. We made 8 million rows, about 1.09 GB as raw text, in 16 partitions. Then we did two things with them:

- **A narrow step:** build every row and change one column of it (the note, to upper case). No row changes task.
- **A shuffle:** regroup all the rows by customer into 200 partitions, sorted within each partition.

| | Narrow step | Shuffle by customer |
|---|---|---|
| Wall time (middle of three runs) | 8.25 s | 14.33 s |
| All three runs | 8.21 s, 8.25 s, 10.57 s | 13.87 s, 14.33 s, 16.48 s |
| Stages and tasks | 1 stage, 16 tasks | 16 map tasks, then 200 reduce tasks |
| Shuffle written | 0 | 1,017,350,152 bytes (about 1.02 GB) |
| Shuffle read | 0 | the same 1.02 GB |
| Slowest and median task | 2,565 ms and 1,871 ms | map: 3,038 ms and 2,926 ms; reduce: 302 ms and 45 ms |
| Total task time | 32.4 s | map side 45.6 s; reduce side 11.3 s |

Three things stand out.

**The shuffle moved about as many bytes as the data itself.** Regrouping by customer means nearly every row has to go somewhere else, so nearly every byte is written and read again.

**The shuffle adds work on both sides.** Building the rows cost the narrow step 32.4 seconds of task time. The shuffle's map tasks spent 45.6 seconds on the same rows, because they also sorted them into blocks and wrote them to disk, and then the 200 reducers spent another 11.3 seconds reading them back.

**The gap is the shuffle.** Both steps build and hash exactly the same 8 million rows, so the difference between 8.25 and 14.33 seconds is the shuffle itself: about 1.7 times as long for the same work. That is on one laptop, where the "network" is local disk. On a cluster the blocks cross real network links, so the shuffle's share is often bigger, but we did not measure that.

## What changes on a real cluster

Our "network" was not a network at all.

{{drawing: shf-laptop-cluster}}

In local mode, every task runs on one machine, so a reducer reads its blocks from the same disk the map tasks wrote to, often straight from memory. On a cluster, most of the blocks a reducer needs live on other machines, so they really do cross the network. That adds two costs our laptop never paid. The bytes compete for network bandwidth, and if a machine is lost, its blocks are lost with it, so Spark has to re-run the map tasks that wrote them.

More machines do not make the shuffle carry fewer bytes. They only split the same bytes into more pieces.

## Making the shuffle carry less

You can rarely remove a shuffle from a job that groups or joins. You can make it lighter.

{{drawing: shf-shrink}}

- **Filter first.** Rows you drop before the shuffle never cross it.
- **Fewer columns.** A wide row with 60 columns costs 60 columns of shuffle. Select what the next step needs.
- **Add up early.** For sums and counts, Spark already adds up within each map task before shuffling, so it sends one partial total per key, not every row. Keep aggregations simple enough that it can.
- **Broadcast a small table.** If one side of a join is small, copy it to every task instead of shuffling the big side.

## What goes wrong

- **Not looking at shuffle bytes.** The Spark UI shows shuffle write and read for every stage. If they are close to your input size, the shuffle is the job.
- **Repartitioning out of habit.** A `repartition()` "to be safe" is a full shuffle. Only do it when you know why.
- **Joining before filtering.** The join shuffles every row, and the filter after it throws most of them away.
- **One slow map task.** Because of the wall in the middle, a single slow map task delays every reducer. Look at the slowest map task, not the average.

## Four questions to check your own shuffle

1. Which stage writes the most shuffle bytes, and how does that compare with the input size?
2. Is every column in that shuffle used after it?
3. Could a filter move above the join or group-by?
4. Is the smaller side of each join small enough to broadcast?

Every shuffle is a postal sort of your whole dataset; make sure the letters you send are the ones somebody needs.
