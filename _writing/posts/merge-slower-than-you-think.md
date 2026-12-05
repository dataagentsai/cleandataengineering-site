---
title: MERGE is slower than you think: 4 ways to make upserts fast
date: 2026-12-05
subject: data
audience: builders
kind: decision
draft: false
summary: A MERGE does two expensive things: it reads the target table to find matching rows, and it rewrites every file that holds a match. We timed the same upsert into a 3,000,000-row Delta table five ways. Putting the date in the join condition, turning on deletion vectors and broadcasting the small source each cut the time, from 11.31 seconds down to as little as 4.49. All three together were not the fastest.
linkedin: 28,572 orders changed status. MERGE read all 3,000,000 orders to find them, and rewrote 200,000 rows to change them. We timed the same upsert five ways on a real Delta table. Three fixes each helped, and the result of combining them surprised us.
deeper: /learn/delta-in-motion/
deeper_label: Delta in motion
---

Sneha owns the orders table at a food delivery company. Every fifteen minutes a job takes the latest status changes, "placed" to "shipped" to "delivered", and upserts them with one `MERGE`. In January it ran in two minutes. By June it ran in eleven, and the next run was starting before the last one had finished.

The number of changes per run hadn't grown much. The table had. And `MERGE`, left to its defaults, does work in proportion to the table, not to the changes.

So we built a small version of her job and timed it before and after each fix.

## What a MERGE actually does

An **upsert** means "update the row if it exists, insert it if it doesn't". In Delta and most lakehouse tables, that is the `MERGE` command. It takes a **source**, the batch of changes, and a **target**, the big table, and matches them on a condition such as `t.id = s.id`.

{{drawing: mrg-hero}}

1. **Find the matches.** MERGE joins the source to the target. Unless the condition tells it otherwise, that means reading every file of the target and, in Spark, shuffling both sides across the network so matching ids meet.
2. **Rewrite the files that matched.** Parquet files can't be edited, so every file holding even one matching row is copied with the changes applied.
3. **Commit.** One new log entry swaps the old files for the new ones. Our post on [Delta and Iceberg](/writing/delta-iceberg/) explains that log.

Steps 1 and 2 are where the time goes, and both are sized by the target, not by the changes.

## The test

We ran this on a laptop (8 GB of RAM, Apple M2) with local Spark 3.5.1 and Delta Lake 3.2.0, one run of each way, each on a fresh copy of the same table.

- **Target:** 3,000,000 orders over 30 days of November, partitioned by `order_date`, which means one folder per day.
- **Source:** 28,572 status changes, all for orders from the last 2 days, plus 5,000 new orders. That is 33,572 rows, about 1% of the target.

We timed the same upsert five ways.

{{drawing: mrg-bars}}

| Way | Time | Scan time | Shuffled | Rows copied | Bytes written |
|---|---|---|---|---|---|
| Baseline, `ON t.id = s.id` | 11.31 s | 7.98 s | 65.2 MB | 171,428 | 14.5 MB |
| Date in the ON condition | 7.17 s | 4.56 s | 33.3 MB | 171,428 | 14.5 MB |
| Deletion vectors on | 7.91 s | 4.86 s | 54.1 MB | 0 | 2.1 MB |
| Broadcast the source | 4.49 s | 2.13 s | 30.6 MB | 171,428 | 14.5 MB |
| All three together | 5.23 s | 1.85 s | 16.7 MB | 0 | 2.1 MB |

"Scan time" is the time Delta reported for finding the matches. "Rows copied" is the untouched rows that had to be rewritten alongside the changed ones. Every way updated the same 28,572 rows and inserted the same 5,000.

## The four ways, and why each helps

{{drawing: mrg-fixes}}

### 1. Put the date in the ON condition

The baseline condition was only `t.id = s.id`. Delta can't know that order 2,999,969 lives in the last two days' folders, so it reads all 30. Adding `AND t.order_date >= '2026-11-29'` tells it that only two folders can match, and it skips the other 28. That is called **partition pruning**.

Time fell from 11.31 to 7.17 seconds, and the data shuffled roughly halved. The rewrite didn't change, because the same two files held the matches either way. This fix makes *finding* cheaper. It only works if you really know where the changes can be: here every change was to a recent order, which is common for status updates.

### 2. Turn on deletion vectors

In the baseline, the two files holding matches were rewritten in full: 171,428 untouched rows copied to change 28,572, and 14.5 MB written. With **deletion vectors** on, Delta instead marks the old rows as deleted in a small side file and writes only the changed and new rows. No rows copied, 2.1 MB written.

Time fell to 7.91 seconds. This fix makes *rewriting* cheaper, and its value grows with file size. Our files here were small; on a table with files of hundreds of megabytes, each one touched by a handful of changes, it matters much more. Readers pay a little extra, skipping the marked rows, until the files are compacted.

### 3. Broadcast the small source

The source was 33,572 rows; the target was 3,000,000. By default Spark shuffled both to match them up. Broadcasting the source sends a full copy of the small side to every worker, so the big target is read where it sits and never crosses the network.

This was the biggest single win: 4.49 seconds, with the lowest scan time of any single fix. It only works while the source is genuinely small; a source of millions of rows will strain the driver's memory instead.

### 4. Cluster the target by the merge key

We didn't run this one, so there is no number for it. If the target's files are organised by `id`, using Z-ordering or liquid clustering, then each file covers a narrow range of ids, and Delta can skip any file whose range can't contain a match. Changes that would have touched many files land in a few. It helps most when changes are spread across the whole table rather than in the newest days.

## The surprise: all three were not the fastest

We expected all three together to win. They had the lowest scan time, 1.85 seconds, and the least data shuffled, 16.7 MB. But the whole MERGE took 5.23 seconds, slower than broadcast alone at 4.49.

Two honest reasons. First, the fixes overlap: once broadcasting has stopped the target moving, skipping 28 days saves less, and once only two small files are involved, deletion vectors save little rewriting and add their own small files to write. Second, these are single runs on a laptop, and runs of a few seconds vary by a second or so from one try to the next. The baseline also ran first, so part of its extra time may be Spark warming up. The scan and shuffle columns tell the clearer story: every fix cut the work.

The lesson is not "never combine them". It is: measure each fix on your own table, because the gains don't simply add up.

## What goes wrong

1. **Merging the whole history every run.** A source that re-sends every order since January makes MERGE find and rewrite everything. Send only what changed since the last run.
2. **Duplicate keys in the source.** If two source rows match the same target row, Delta fails the MERGE rather than guess which one wins. Remove duplicates from the batch first.
3. **A date filter that is wrong.** Adding `t.order_date >= ...` is only safe if no change can ever be older than that. A late correction to a March order would quietly be inserted as a new row instead of updating the old one.
4. **Broadcasting a source that grew.** A broadcast hint that was right for 30,000 rows fails when a backfill sends 30 million.
5. **Deletion vectors without compaction.** Cheap merges leave marks and small files behind. Schedule `OPTIMIZE`, or reads will slowly get worse.

## Five questions to check your own upserts

1. Run `DESCRIBE HISTORY` on your busiest MERGE target. How many rows does it copy for each row it updates?
2. Does your MERGE condition say anything about where the changes can be, such as a date range?
3. How big is your typical source batch, compared with the target?
4. Are deletion vectors on for the table, and does compaction run on it?
5. Is the target organised by the column you merge on?

A MERGE should cost about as much as the changes, not as much as the table. Make it prove that it does.
