---
title: The small file problem in one picture: 10,000 files vs 40
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: We wrote the same 4,000,000 rows twice, once as 10,000 files of about 32 KB and once as 40 files of about 7 MB, and ran the same query on both. It took 19.15 seconds against 0.65 seconds. Every file carries a fixed cost to find, open and read, so small files multiply that cost. Compaction fixes the files you have; writing fewer, larger files stops new ones appearing.
linkedin: Same data. Same query. Same laptop. 19.15 seconds or 0.65 seconds. The only difference was whether 4,000,000 rows sat in 10,000 small files or in 40 right-sized ones. Here is the small file problem in one picture, why every file costs you, and how tables end up like this.
deeper: /learn/table-maintenance/
deeper_label: Who maintains your tables
---

Arjun's dashboard query used to come back in a couple of seconds. Six months later it took over a minute. The table had not grown much: a few crore rows, roughly what it held in spring. Nobody had changed the query.

What had changed was the number of files. A streaming job had been appending every few seconds since spring, and the table now sat in well over a hundred thousand files, most of them smaller than a photo on your phone.

This is the small file problem. It hides well, because the data looks the same and only the clock disagrees. So we measured it.

## One picture

{{drawing: sf-hero}}

We wrote the same 4,000,000 rows twice as Parquet, the column-based file format under Delta and Iceberg tables. Once as 10,000 files of about 32 KB each. Once as 40 files of about 7 MB each. Then we ran the same query on both: count the rows and add up an amount for each of 50 cities.

We ran this on a laptop (8 GB of RAM, Apple M2) with local Spark 3.5.1. The numbers are from one run, after one warm-up run of each so both started with the files already in memory.

| | 10,000 small files | 40 right-sized files |
|---|---|---|
| Rows | 4,000,000 | 4,000,000 |
| Average file size | 31.9 KB | about 7 MB (7,096 KB) |
| Total size on disk | 326 MB | 291 MB |
| Time for the same query | 19.15 s | 0.65 s |

The small files were about 29 times slower. They also took 12% more disk for the same rows, because every file repeats its own metadata and compresses less well when it holds only a few hundred rows.

This was a local SSD with a warm cache, the kindest possible setting for small files. On cloud object storage, such as Amazon S3 or Azure storage, every file is also a separate network request, so the gap is usually wider.

## Why every file costs you

The rows were identical in both runs. What changed was how many times the engine had to do the work that comes *before* reading rows.

{{drawing: sf-cost}}

1. **List it.** The engine asks the storage what files are in the folder. On cloud storage a listing returns a page of names at a time, so 10,000 files means many round trips.
2. **Open it.** Each file is a separate open, which on cloud storage is a separate request, with its own waiting time.
3. **Read its footer.** A Parquet file keeps its metadata, the column types and the position of each block, at the end of the file. The engine reads that before any row.
4. **Give it work.** Each file has to be planned into a task and tracked. Spark packs small files together into tasks, counting a fixed cost per file (the setting `spark.sql.files.openCostInBytes`, 4 MB by default), so a 32 KB file is treated as if it were much bigger.

For a 7 MB file these steps are a rounding error next to reading the rows. For a 32 KB file they are most of the work. Table formats add one more: in a Delta table, every file is an entry in the transaction log, so the log itself grows and takes longer to read before each query.

## How tables fill up with small files

Nobody decides to write 10,000 tiny files. They pile up from habits that each look reasonable.

{{drawing: sf-how}}

- **Streaming.** A stream that writes every few seconds produces a few new files each time. Ten files a minute is 14,400 files a day.
- **Over-partitioning.** Partitioning splits a table into folders by a column's value. Partition by date *and* city, and one day of data for 50 cities becomes 50 folders, each with its own small files. Partition by customer and it becomes millions.
- **Frequent small writes.** A job that appends a few thousand rows every minute writes at least one file each time. If the write follows a shuffle, Spark writes one file per shuffle partition, 200 by default, even when the data would fit in one.

None of these is wrong on its own. Each one only becomes a problem when nothing comes along afterwards to tidy up.

## The fixes

There are two halves to the fix: repair the files you already have, and stop making new small ones.

{{drawing: sf-fix}}

1. **Compaction.** In Delta, `OPTIMIZE` reads small files and rewrites them as a few large ones. The old files stay on disk for time travel until `VACUUM` removes them. In Iceberg, the same job is called rewriting data files. Run it on a schedule, starting with the busiest tables.
2. **Auto compaction.** Delta can run a small compaction straight after a write, when a part of the table has collected enough small files. It is a table property, `delta.autoOptimize.autoCompact`. On streaming tables this keeps the count down without a separate job.
3. **Fewer, larger files at write time.** Repartition or coalesce to a sensible number of partitions before writing, and don't partition by a column with thousands of values. Delta's optimized writes, `delta.autoOptimize.optimizeWrite`, shuffle data before writing so each task writes fuller files.

What counts as right-sized? On a real cluster, a common target is somewhere between about 128 MB and 1 GB per file. Our 7 MB files were scaled down to fit a laptop. The rule is the same at any scale: a file should be big enough that reading its rows costs far more than finding and opening it.

Our post on [Databricks cost leaks](/writing/databricks-cost-leaks/) shows where small files sit among the other common causes of a high bill.

## What goes wrong

1. **Compacting once and calling it fixed.** If the stream that made the small files is still running, they come back within weeks. Compaction has to be scheduled, or automatic.
2. **Partitioning by everything.** Partitions only help when each one holds plenty of data. A table of a few gigabytes usually needs no partitions at all.
3. **Forgetting `VACUUM`.** After `OPTIMIZE`, the old small files stay on disk until `VACUUM` deletes them. Reads are fast again, but the storage bill isn't.
4. **Measuring only rows and bytes.** A table's size in gigabytes looks healthy while its file count quietly grows. Watch the number of files and the average file size.
5. **Blaming the cluster.** Adding machines to a small-file table mostly adds more workers waiting on storage requests. Fix the files first.

## Five questions to check your own tables

1. How many files does your busiest table have, and what is the average file size? `DESCRIBE DETAIL` shows both for a Delta table.
2. Which jobs write to it, and how often?
3. What is it partitioned by, and how much data sits in a typical partition?
4. When did compaction last run on it, and is it scheduled or does someone remember?
5. Do you run `VACUUM` after compaction, with a retention period you chose on purpose?

The data was never the problem. The envelopes were.
