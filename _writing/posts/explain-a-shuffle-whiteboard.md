---
title: The Spark interview question everyone fumbles: explain a shuffle on a whiteboard
date: 2026-12-05
subject: career
audience: builders
kind: explainer
draft: false
summary: "Explain a shuffle" sounds easy, and most candidates answer it in one sentence about the network. A strong answer is a drawing in five steps: narrow against wide, the map side writing blocks, the reduce side fetching them, why it is expensive, and how to avoid or shrink it. This post gives you the drawing and good answers to the follow-up questions that come next.
linkedin: "Data moves across the network." That's how most candidates explain a Spark shuffle, and the interviewer keeps waiting. Here is the five-step whiteboard drawing that actually answers it, and the follow-up questions that come next.
deeper: /learn/databricks-interview/
deeper_label: Databricks interview prep
---

Neha had three years of Spark on her CV and a data engineering interview in Hyderabad. Twenty minutes in, the interviewer handed her a marker. "Explain a shuffle. Draw it."

She said, "It's when data moves across the network between executors," and stopped. The interviewer waited. She added, "It's expensive." The interviewer waited again, and the marker sat in her hand.

Her sentence was true. It was also the answer of someone who had read about a shuffle, not someone who had watched one slow a job down. The good answer is a drawing in five steps, each a minute long. Here it is.

## Step 1: narrow or wide

Start by showing *why* a shuffle exists at all.

{{drawing: wb-narrow-wide}}

Say it like this: "Spark splits data into **partitions**, and one task handles one partition. Some steps, like a filter, are **narrow**: each row can be handled right where it is. Others, like a group-by or a join, are **wide**: all the rows with the same key must end up in the same partition, wherever they started. Moving rows to the partition that owns their key is the shuffle."

Then add the line that shows you know the engine: "Spark cuts the job into **stages** at every shuffle. Everything narrow before it runs in one stage; everything after it waits for the next."

## Step 2: the map side writes

Most candidates skip this step, and it is the one that earns the marks.

{{drawing: wb-map-write}}

The tasks before the shuffle are called **map tasks**. Each one reads its slice of rows and, for every row, works out which reducer owns its key, usually by hashing the key and taking the remainder by the number of reducers. It writes the rows into one block per reducer, in a single **shuffle file** on its own local disk, with a small index saying where each block starts.

The point to say out loud: **the first cost of a shuffle is disk, not network.** Every row is turned into bytes and written down before anything moves.

## Step 3: the reduce side fetches

{{drawing: wb-reduce-fetch}}

The tasks after the shuffle are **reduce tasks**, or reducers. Each reducer fetches its own block from every map task's file, over the network if the map task ran on another machine. Then it merges what it received: it sorts or groups the rows and carries on with the next step.

Two details make this answer strong:

1. **It is all-to-all.** The number of fetches is map tasks times reducers. Sixteen map tasks and 200 reducers is 3,200 small fetches.
2. **There is a wall.** No reducer starts until every map task has finished, so one slow map task delays the whole next stage.

## Step 4: why it is expensive

Now "it's expensive" means something, because you can itemise the bill.

{{drawing: wb-receipt}}

Every row is turned into bytes, written to disk, sent over the network, read back and turned into a row again. Everyone waits at the stage boundary. And two things can make it worse: **skew**, when one key owns so many rows that one reducer does most of the work, and **spill**, when a task's data does not fit in memory and it writes temporary files to disk while sorting.

If you have a number, use it. We measured one on a laptop with local Spark, taking the middle of three runs because the laptop was shared: regrouping 8 million rows by customer wrote about 1.02 GB of shuffle data and took 14.33 seconds, against 8.25 seconds for a narrow step that built exactly the same rows. Both steps did the same work, so the gap is the shuffle: about 1.7 times as long, on one machine where the "network" is local disk. On a cluster the share is often bigger, though we did not measure that.

## Step 5: avoid it or shrink it

End with what you would do about it. This is where the interviewer learns whether you have tuned a real job.

{{drawing: wb-shrink}}

- **Broadcast join:** if one side of a join is small, Spark copies it to every task, and the big side never moves.
- **Filter and prune first:** rows and columns you drop before the shuffle never cross it.
- **Combine on the map side:** for sums and counts, Spark adds up within each map task first and shuffles partial totals, not every row.
- **Partition once, reuse:** data stored already split by the join key, for example as bucketed tables, can skip the shuffle on later joins.

And mention **adaptive query execution (AQE)**: Spark looks at the real shuffle sizes between stages, merges tiny partitions and splits skewed ones.

## The follow-up questions

A good drawing earns follow-ups. These are the common ones.

**"How do you spot a shuffle in a query plan?"** Run `explain()` and look for an `Exchange` node. A trimmed example for a sum by customer:

```
HashAggregate(keys=[customer_id], functions=[sum(amount)])
+- Exchange hashpartitioning(customer_id, 200)
   +- HashAggregate(keys=[customer_id], functions=[partial_sum(amount)])
      +- FileScan parquet [customer_id, amount]
```

The `partial_sum` below the `Exchange` is the map-side combine from step 5. In the Spark UI, the same shuffle shows up as a stage boundary with shuffle write on one side and shuffle read on the other.

**"What does the number 200 mean?"** It is the default number of shuffle partitions, so 200 reducers. Too few gives huge tasks that spill; too many gives thousands of tiny tasks and fetches. With AQE on, Spark merges small ones after the shuffle.

**"What is the difference between `repartition` and `coalesce`?"** `repartition` is a full shuffle to any number of partitions. `coalesce` only reduces the number, by merging neighbouring partitions without a full shuffle.

**"Why is `reduceByKey` better than `groupByKey`?"** `reduceByKey` combines values on the map side before the shuffle; `groupByKey` ships every value across.

**"What happens if a machine dies during a shuffle?"** The shuffle files on its disk are lost with it, so reducers fail to fetch them, and Spark re-runs the map tasks that wrote them. (Many clusters run a separate shuffle service so the files survive if only the executor program crashes.)

## What candidates fumble

- **Only saying "network".** The disk write on the map side comes first and is often the bigger cost.
- **Saying data goes through the driver.** It doesn't. Executors fetch blocks from each other.
- **Mixing up partitions and files.** A partition is a slice of data in a task; the number of files is a separate question.
- **Saying "more partitions is faster".** Past a point it only adds tasks and fetches.
- **Not drawing.** Words for a shuffle are forgettable. Five boxes and some arrows are not.

## Five questions to check your own answer

1. Can you draw narrow against wide in under a minute?
2. Do you mention that map tasks write to local disk before anything moves?
3. Can you say why the number of fetches is map tasks times reducers?
4. Can you name two things that make a shuffle worse?
5. Can you name three ways to avoid or shrink one?

Practise the five drawings once on paper, and the marker stops feeling heavy.
