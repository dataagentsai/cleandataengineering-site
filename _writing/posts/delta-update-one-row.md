---
title: What actually happens when you UPDATE one row in a Delta table
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: Parquet files can't be edited, so a Delta UPDATE has to write something new. Without deletion vectors it copies the whole file that holds the row; with them it marks the old row as deleted and writes a tiny file with the new one. We measured both on a 1,000,000-row table, where one changed row meant 99,999 copied rows and 7 MB written, or no copied rows and 1.4 KB.
linkedin: You change one customer's city from Pune to Sydney. Delta copies 99,999 other rows to do it. We measured what one UPDATE does to a 1,000,000-row table, with and without deletion vectors, straight from the transaction log. Press play on the simulation and watch the difference.
deeper: /learn/delta-in-motion/
deeper_label: Delta in motion
---

Meera works on the customer team at an online travel company. A customer moved from Pune to Sydney, so she ran one line of SQL: `UPDATE customers SET city = 'Sydney' WHERE id = 424242`. It took a few seconds and said one row was updated.

What she didn't see is that, to change those six letters, Delta had just copied 99,999 other rows into a brand-new 7 MB file. Do that a few thousand times a day and you have a pipeline that spends most of its time rewriting data nobody changed.

There is a second way, called deletion vectors, that writes 1.4 KB instead. Here is what each one does, step by step, measured on a real table.

## Watch it happen

The table below has 1,000,000 rows in 10 files, each about 7 MB with 100,000 rows. The row Meera wants sits in file 5. The top copy of the table has deletion vectors switched off; the bottom one has them on. It plays once by itself; press Step to go one move at a time.

{{drawing: du-sim}}

Both runs begin the same way and end the same way. Spark has to find the row, and afterwards both tables say Sydney. Everything in between is different.

## Why a file has to be rewritten at all

Delta stores data in **Parquet** files, a compressed, column-by-column file format that is fast to read and cannot be edited in place. You can't open a Parquet file and change one value, the way you would fix a cell in a spreadsheet. You can only write a new file.

So with deletion vectors off, Delta does the only thing it can:

1. **Find the files that hold matching rows.** Here that was file 5.
2. **Read the whole file and write a new one**, with the 99,999 untouched rows copied across and the one changed row in its new form.
3. **Commit.** It writes one new numbered entry in the `_delta_log` folder, the table's **transaction log**, saying "file 5 is no longer part of the table; the new file is". Until that entry exists, no reader sees the change.

This is called **copy-on-write**: every change copies the whole file it touches. Note what step 3 does *not* do. The old file 5 is not deleted. It stays on disk, because time travel to the earlier version still needs it, until a clean-up command called `VACUUM` removes it after the retention period. In our run there were 11 Parquet files on disk afterwards, not 10.

Our post on [Delta and Iceberg](/writing/delta-iceberg/) explains the log itself in more detail.

## Deletion vectors: a sticky note instead of a reprint

A **deletion vector** is a small file that lists which rows of a data file should be treated as deleted. It is a sticky note on a page that says "ignore line 37", instead of reprinting the whole book.

With deletion vectors on, the same UPDATE does this:

1. **Find the row.** The same search as before.
2. **Mark the old row as deleted.** Delta writes a deletion vector for file 5. In our run it was a 43-byte file.
3. **Write only the new row** into a new, tiny Parquet file. In our run it was 1,385 bytes.
4. **Commit.** The log entry says "file 5 now comes with this deletion vector, and here is one new file".

This is called **merge-on-read**: the change is cheap to write, and readers put the pieces back together when they read.

## The proof: what the log recorded

We ran this on a laptop (8 GB of RAM, Apple M2) with local Spark 3.5.1 and Delta Lake 3.2.0. The numbers come from the commit Delta wrote to its own log, from one run of each.

| | Deletion vectors off | Deletion vectors on |
|---|---|---|
| Rows updated | 1 | 1 |
| Rows copied | 99,999 | 0 |
| File removed from the table | file 5, 7.0 MB | file 5, added back with a vector |
| New data written | 7,041,562 bytes (7.0 MB) | 1,385 bytes (1.4 KB) |
| Deletion vector file | none | 43 bytes |
| Parquet files on disk afterwards | 11 | 11 |
| Time for the UPDATE | 5.0 s | 3.21 s |

Two honest notes about the times. Most of each run was spent finding the row: Delta reported 4.2 seconds of scanning without deletion vectors and 2.3 seconds with them, against 0.58 and 0.28 seconds of rewriting. And the run without deletion vectors went first in the same Spark session, so some of its extra time is warm-up. The bytes are the reliable result: 7 MB against 1.4 KB, for the same one-row change.

On a laptop, 7 MB is nothing. On a real table the files are usually much larger, often hundreds of megabytes each. Say each file is 256 MB and a nightly job updates 2,000 customers scattered across 500 files: without deletion vectors, that job rewrites about 125 GB to change 2,000 rows.

## The reader pays a little

Deletion vectors don't make the work disappear. They move some of it from the writer to the reader.

{{drawing: du-read}}

Every query that touches file 5 now also reads its deletion vector and skips the marked row. One small note costs almost nothing. The trouble starts when the notes pile up.

## The bill comes later

After a week of updates, a busy table with deletion vectors can have hundreds of notes and hundreds of tiny new files. Each read has more to stitch together.

{{drawing: du-later}}

So deletion vectors are not a way to avoid rewriting files. They are a way to **batch** the rewriting. `OPTIMIZE` compacts small files and rewrites files that carry many deleted rows. `REORG TABLE ... APPLY (PURGE)` rewrites every file that has a deletion vector, so the deleted rows are really gone. `VACUUM` then deletes the old files once they are past the retention period. You do the copying once, on your schedule, instead of on every UPDATE.

## What goes wrong

1. **Updating row by row in a loop.** A job that runs one UPDATE per changed customer pays the find step every time, and without deletion vectors the rewrite too. Collect the changes and apply them in one MERGE.
2. **Turning deletion vectors on without checking readers.** Switching them on upgrades the table's protocol, the version of the rules a reader must understand. An older engine or connector that doesn't understand deletion vectors can no longer read the table.
3. **Never running maintenance.** Cheap writes with no `OPTIMIZE` mean reads get slower every week, and nobody connects it to the setting changed months ago.
4. **Expecting updates to free space.** Neither way deletes anything at first. The old file stays on disk until `VACUUM`, and with deletion vectors the "deleted" row is still inside file 5 until the file is rewritten. If a row must really be gone, for example after a request to erase personal data, purge and vacuum on purpose.
5. **Blaming the rewrite when the search is slow.** In our run, finding the row took longer than writing the change. If your updates filter on a column the files aren't organised by, every file gets read. Clustering the table by the columns you update on helps more than any write setting.

## Five questions to check your own tables

1. Do your busiest tables have deletion vectors on? Run `SHOW TBLPROPERTIES` and look for `delta.enableDeletionVectors`.
2. Does every engine that reads those tables understand deletion vectors?
3. How many rows does a typical update copy for each row it changes? `DESCRIBE HISTORY` shows `numCopiedRows`.
4. When did `OPTIMIZE` last run on the tables you update most?
5. If someone asks for a row to be erased, do you know which command actually removes it from disk?

One changed row should cost one row's worth of work. Check your log to see what it really costs.
