---
title: The pipeline that ran green for 30 days and loaded nothing
date: 2026-12-05
subject: data
audience: builders
kind: field-note
draft: false
summary: A job that finishes without an error has only told you that it finished. When a source quietly moves its files, the job reads an empty folder, loads nothing and reports success every night. We rebuilt that failure small, ran 30 nightly loads, and measured four checks. Only one of them shouted for the whole outage, and it was the freshness check.
linkedin: Our pipeline was green for 30 nights. It loaded nothing. We rebuilt the failure with 30 nightly loads and four checks. "Job succeeded" and "table not empty" never noticed. A row-count check against the weekly average noticed for 7 days, then went quiet. A freshness check never stopped.
deeper: /learn/checks-as-code/
deeper_label: Checks as code, and the Ops gate
---

On the last day of the month, Ananya's finance head sent a one-line message: "Why does the dashboard show no online orders this month?"

Ananya checked the pipeline first. The nightly load had succeeded every night, thirty green runs in a row. No alerts, no failed tasks, no emails. Then she checked the table. Not one new order had arrived in it for 30 days.

Every run succeeded, and every run loaded nothing.

{{drawing: gpl-hero}}

## What happened: a folder moved

The order system belonged to another team. As part of an upgrade, they started writing their daily files to a new folder, `orders_v2/`, instead of `orders/`. They mentioned it in a release note. Nobody on the data team read it.

{{drawing: gpl-folder}}

The nightly job was told to read every new file in `orders/`. From that day on, there were none. So the job read an empty folder, appended zero rows to the bronze table, and exited with code 0. The scheduler saw code 0 and painted the run green.

Here is the uncomfortable part: the job was right. An empty folder is a valid input. A quiet night, a holiday or a paused source can all produce one. The job had no way to know that "nothing" was wrong, because nobody had told it what "normal" looks like.

That is the gap. **"Job succeeded" is a fact about the job. It says nothing about the data.**

## We rebuilt it small

Ananya's outage started on the first of the month, so her chart was flat from end to end. To see the moment it breaks, and which checks would have caught it, we rebuilt the failure with Python's built-in sqlite3: a landing table that receives between 900 and 1,300 orders a day, a nightly job that appends one day to a bronze table, and a source that moves to a new folder on day 12. We ran 30 nightly loads on a laptop; the numbers below are from one run.

After each load we ran four checks:

1. **Job status.** Did the job finish without an error?
2. **Table not empty.** Does the bronze table have any rows at all?
3. **Rows today against the weekly average.** Did this run load at least half the average of the previous seven runs?
4. **Freshness.** Is the newest order in the table less than 24 hours old when the check runs at 2 a.m.?

{{drawing: gpl-checks}}

| Day | Job status | Rows loaded | Rows in bronze | Table not empty | Rows vs 7-day average | Newest order is | Freshness |
|---|---|---|---|---|---|---|---|
| 1 | succeeded | 1,227 | 1,227 | pass | pass (first run) | 2 hours old | pass |
| 11 | succeeded | 1,103 | 12,160 | pass | pass (average 1,090) | 2 hours old | pass |
| 12 | succeeded | 0 | 12,160 | pass | **fail** (average 1,108) | 26 hours old | **fail** |
| 18 | succeeded | 0 | 12,160 | pass | **fail** (average 158) | 170 hours old | **fail** |
| 19 | succeeded | 0 | 12,160 | pass | pass (average 0) | 194 hours old | **fail** |
| 30 | succeeded | 0 | 12,160 | pass | pass (average 0) | 458 hours old | **fail** |

Over the 30 days the source wrote 33,288 orders. Bronze holds 12,160 of them. The job succeeded 30 times out of 30, and 19 of those runs loaded nothing.

## The surprise: the average check went quiet

We expected the weekly-average check to catch the outage, and it did, on day 12. What we didn't expect was for it to stop.

It compares tonight's rows with the average of the last seven nights. Each empty night pulled that average down. By day 19 all seven previous nights were zero, so the average was zero, and zero rows is "at least half of zero". The check passed again. A week of failure had become the new normal.

This is the weakness of any check that learns from recent history: if nobody acts on the alarm, the alarm learns to live with the problem. The fix is simple. Give the volume check a floor that doesn't move, such as "at least 500 rows on any weekday", alongside the comparison with the average.

The freshness check had no such weakness. It asks one question that has nothing to do with history: how old is the newest row? On day 12 the answer was 26 hours. On day 30 it was 458 hours, which is 19 days. It failed every night, and it would have kept failing until someone fixed the folder.

## Two checks that would have caught it

So the useful pair is a freshness check and a volume check with a floor. Both sit right after the load, before anything reads the table.

{{drawing: gpl-two-checks}}

- **Freshness** asks: is the newest row younger than the promise we made? For a daily table that might be 24 hours; for a table refreshed every 15 minutes, perhaps an hour. Use a timestamp from the data, such as the order time, not the time the job ran. The job ran every night; the orders stopped.
- **Volume** asks: did this load bring at least a fixed minimum, and at least a sensible share of a normal day? The fixed minimum catches the slow slide that the average misses.

Each is one SQL query. What matters as much as the query is what happens when it fails. A check that writes a line in a log nobody reads is the same as no check. **A failed check should stop the run before silver and gold are rebuilt, and tell a person.** If you keep checks as configuration next to the pipeline, as described in [Data quality as config, not code](/writing/data-quality-as-config/), every new table gets both checks on its first day.

## What goes wrong

1. **Trusting the green tick.** The scheduler reports on the job. Nobody reports on the data unless you ask.
2. **Checking that the table is not empty.** After the first good day it can never fail again. In our run it passed all 30 days.
3. **Only relative thresholds.** "Half of the weekly average" drifts down with the outage. Add a floor that doesn't move.
4. **Freshness from the wrong clock.** "Last loaded at" is updated by every empty run. Measure the newest timestamp in the data itself.
5. **Alerts nobody owns.** A check that posts into a channel with 400 unread messages is the same as no check. Every check needs a named person who gets paged.

## Five questions to check your own pipelines

1. For your three most important tables, how old is the newest row right now?
2. Which of your checks would pass on a table that stopped growing a month ago?
3. Do your volume checks have a fixed minimum, or only a comparison with recent days?
4. When a check fails, does the run stop, or does the dashboard update anyway?
5. If a source team moved its files tonight, who would find out first: you, or finance?

A green run means the job finished; only a check on the data tells you it did something.
