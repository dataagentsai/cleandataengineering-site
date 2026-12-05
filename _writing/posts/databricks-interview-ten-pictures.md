---
title: 10 Databricks interview questions, answered with pictures
date: 2026-12-05
subject: career
audience: builders
kind: explainer
draft: false
summary: Ten questions that come up in almost every Databricks data engineering interview, in five related pairs, each pair answered with one small drawing and one sentence to say out loud. Shuffle and skew, OPTIMIZE and VACUUM, which compute, Unity Catalog permissions and row filters, and MERGE with deletion vectors.
linkedin: Rohan knew every answer in his Databricks interview and still came out unsure. He explained in long paragraphs what needed one picture. Ten common questions, five drawings, and the one sentence to say for each.
deeper: /learn/databricks-interview/
deeper_label: Databricks interview prep, all topics
---

Rohan's Databricks round had 10 questions in 45 minutes. He knew every answer. He still came out unsure, because each answer took him four minutes of words, and the interviewer stopped him twice to ask, "Can you draw it?"

Most of these questions have a picture behind them. If you can draw the picture in thirty seconds, the words come easily, and the follow-up questions answer themselves.

Here are ten common questions in five pairs. Each pair gets one drawing and, for each question, the one sentence to say. Defaults and limits change often, so check the current Databricks docs before quoting any number.

## Shuffle and skew

{{drawing: dbxq-shuffle-skew}}

### 1. What is a shuffle?

Some operations need every row with the same key in one place: a join, a `groupBy`, a `distinct`, a window. Spark then moves rows across the network. Map tasks write their output split by destination, and reduce tasks fetch their piece from every map task. It costs disk, network and sorting, so it is usually the most expensive step in a job.

**Say:** "A shuffle moves rows so equal keys meet. Filters and broadcast joins avoid one; joins and group-bys usually need one."

### 2. A job sits at 199 of 200 tasks for an hour. What do you do?

That is **skew**: one key is so big that one task does most of the work. In the Spark UI, the slowest task takes five times the median or more. The usual cause is a junk key, such as a null or a default `-1`, or one very popular customer.

Fix it in order, cheapest first. Drop or separate the junk keys. Check that AQE (adaptive query execution, which splits oversized partitions at run time) actually fired. Broadcast the small side. Isolate the few hot keys. **Salting**, which spreads a hot key over many partitions by adding a random suffix, comes last.

**Say:** "Skew shows as one slow task, not a slow average. More shuffle partitions don't fix it, because one key always lands in one partition."

## OPTIMIZE and VACUUM

{{drawing: dbxq-optimize-vacuum}}

### 3. OPTIMIZE or VACUUM: which one frees storage?

A Delta table is Parquet files plus a log. Nothing is edited in place; every write adds new files and records which old ones are removed. **OPTIMIZE** rewrites many small files into fewer big ones, but the old files stay on disk, marked removed. **VACUUM** physically deletes files the log no longer uses, once they are older than the retention period, which is 7 days by default.

**Say:** "OPTIMIZE makes the new files, VACUUM removes the old ones, and neither changes the data. Storage goes up in between."

### 4. What breaks if you VACUUM too soon?

Time travel needs two things: the log entry and the old data files. VACUUM with zero retention deletes the files, so time travel stops working, and long-running readers and streams reading an older version can fail. `RESTORE` to an old version fails too.

**Say:** "Never set VACUUM retention to zero in production."

## Which compute

{{drawing: dbxq-compute}}

### 5. Why not run scheduled jobs on an all-purpose cluster?

All-purpose clusters are for people exploring and debugging. They cost more per DBU (the unit Databricks bills compute in), and they sit idle between commands. A **job cluster** starts for one job, runs it and stops. A **serverless job** starts fast and suits short or bursty work. Dashboards and ad-hoc SQL belong on a SQL warehouse.

**Say:** "Develop interactively, run production on job clusters or serverless jobs, serve BI from a SQL warehouse."

### 6. Is serverless always cheaper?

No. It usually wins for bursty, short or unpredictable work. A tuned classic job on spot workers can win for large, steady work. The honest answer is a measurement: compare cost per run from the system tables.

**Say:** "It depends on the shape of the work, so I compare cost per run."

## Unity Catalog permissions and row filters

{{drawing: dbxq-unity}}

### 7. What does a user need to read one table?

Three privileges, one per level of the name `catalog.schema.table`: `USE CATALOG` on the catalog, `USE SCHEMA` on the schema, and `SELECT` on the table (or on the schema above it). A grant on a schema covers every current and future table inside. Grant to groups, not people, so access survives someone leaving.

**Say:** "USE CATALOG, USE SCHEMA, SELECT. Grants flow down, and I grant to groups."

### 8. Row filter or dynamic view?

A **row filter** is a SQL function attached to the table. The engine adds it inside the query plan, so the user never sees an unfiltered scan, whichever route they take through the engine. A **column mask** works the same way for one column. A **dynamic view** filters too, but it is bypassed the moment someone is granted the base table. The cost to watch is a large lookup table inside the filter.

**Say:** "Row filters travel with the table. A dynamic view is only safe if nobody can read the table underneath."

## MERGE and deletion vectors

{{drawing: dbxq-merge}}

### 9. What are deletion vectors, and what is the catch?

Without them, changing one row rewrites the whole file it lives in. With **deletion vectors**, `DELETE`, `UPDATE` and `MERGE` mark the old row as deleted in a small side file and write only the new row. Small updates get much cheaper. The catch: the old row is still on disk. To really erase it, for example for a deletion request under privacy law, run `REORG TABLE ... APPLY (PURGE)` and then VACUUM.

**Say:** "Deletion vectors make small changes cheap. Deleting logically is not deleting physically."

### 10. A MERGE rewrites 90% of the files to change a few rows. Fix it.

Cluster the table on the merge key, put that key in the `ON` clause so Delta can skip files, and turn on deletion vectors. If the MERGE fails instead, look for several source rows matching one target row, and deduplicate the batch to one row per key first.

**Say:** "I make the MERGE touch as few files as possible, then let deletion vectors do the rest."

## The ten sentences, on one card

| Question | One sentence |
|---|---|
| Shuffle | Rows move so equal keys meet. |
| Skew | One key, one slow task; cheap fixes first, salt last. |
| OPTIMIZE vs VACUUM | One makes new files, the other removes old ones. |
| VACUUM too soon | It ends time travel; never zero in production. |
| All-purpose for jobs | Dearer per DBU and idle; use job or serverless compute. |
| Serverless cheaper? | Not always; compare cost per run. |
| Reading a table | USE CATALOG, USE SCHEMA, SELECT, granted to groups. |
| Row filter vs view | The filter travels with the table; a view can be bypassed. |
| Deletion vectors | Cheap changes; purge and VACUUM to really delete. |
| Slow MERGE | Cluster on the key, key in ON, deletion vectors on. |

## What goes wrong in these answers

1. **Answering with a list of features.** "AQE, Photon, liquid clustering" is not an answer. Say what problem each solves.
2. **"Add more partitions" for skew.** It helps moderate skew only. A single giant key still lands in one partition.
3. **Mixing up OPTIMIZE and VACUUM.** It is the most common slip, and the picture fixes it for good.
4. **"Serverless is always cheaper."** Interviewers ask this to see whether you measure.
5. **Quoting a default as a fact.** Say what you would check in the docs or the query profile. That is a senior answer.

## Five questions to check your own answers

1. Can you draw a shuffle in thirty seconds, map tasks on the left and reduce tasks on the right?
2. Can you name the fixes for skew in order, cheapest first?
3. Can you say which command frees storage, and what it does to time travel?
4. Can you write the three grants a new analyst needs to read one gold table?
5. Can you explain why a deleted row may still be on disk?

Draw first, then talk; the picture keeps the answer short.
