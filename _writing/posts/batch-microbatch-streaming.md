---
title: Batch vs micro-batch vs streaming: the same orders, three clocks
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: Batch, micro-batch and streaming are not three kinds of pipeline. They are the same orders and the same logic on three different clocks. A faster clock makes the dashboard fresher and keeps compute running longer. Play the simulation, then pick the slowest clock that still lets someone act in time.
linkedin: "Make the dashboard real-time" can mean keeping compute running 1,440 minutes a day instead of 20. We put the same day of orders through a nightly batch, a 15-minute micro-batch and a stream, side by side, with a freshness counter and a compute counter. Most real-time asks are a micro-batch.
deeper: /learn/streaming/
deeper_label: Streaming on AWS and Databricks
---

Kavya looks after the orders dashboard for a chain of bakeries in Pune. At 4 p.m. the sales head calls her: "The dashboard says we sold nothing today. We've been busy since 7."

The dashboard isn't broken. It is loaded by a nightly job at 1 a.m., so at 4 p.m. its newest order is from midnight. The sales head's answer is quick: "Make it real-time."

Before she does, Kavya wants to see what that costs. Her nightly job keeps compute running for about 20 minutes a day. A stream keeps it running for all 1,440. Somewhere between those two numbers is the right clock.

## The same orders, three clocks

Here is one made-up day of orders, processed three ways side by side. Every lane gets exactly the same orders. Only the clock is different.

{{drawing: bms-sim}}

Watch two counters on the right of each lane.

- **Newest data is** tells you how old the freshest order on the dashboard is. This is *latency*: the gap between something happening and the dashboard knowing about it.
- **Compute so far** adds up the minutes a machine has been running for this lane today. It stands in for cost, because cloud compute is mostly billed by the minute it runs.

By the end of the simulated day the counters say it plainly. The nightly batch used 20 minutes of compute, but its newest data is up to a day old. The micro-batch used 384 minutes, and its newest data is never more than about 19 minutes old. The stream used all 1,440 minutes and is only seconds behind. These numbers are illustrative; your run times will differ. The shape won't: each step to a faster clock buys freshness with minutes of running compute.

## Three ways to carry the same parcels

The words sound technical, so here they are as vehicles.

{{drawing: bms-vehicles}}

- **Batch** means processing a closed chunk of data on a schedule, such as "all of yesterday's orders, at 1 a.m.". It is the lorry that makes one big trip a night. It is the cheapest and the simplest to rerun: if the job fails, you run it again for the same day.
- **Micro-batch** means the same idea with small chunks, close together: "every order since the last run, every 15 minutes". It is the bus on a timetable. Spark's own streaming engine, Structured Streaming, works this way underneath: it processes the stream as a series of small batches.
- **Streaming** means the job never stops. Each order is picked up within seconds of arriving. It is the conveyor belt. Engines built for one event at a time, such as Apache Flink, can go below a second.

The parcels never change. A late lorry and a fast belt deliver the same parcels; one just delivers them sooner.

## Write the logic once, choose the clock later

The useful part is that the clock is mostly a setting, not a rewrite.

{{drawing: bms-same-logic}}

In Spark you can write the transformation as a stream once, then choose how often it runs. Two settings matter most:

1. `trigger(availableNow=True)` reads everything new since the last run, processes it, and stops. Put that job on a schedule (once a day, or every 15 minutes) and you pay only while it runs, like the batch and micro-batch lanes above.
2. `trigger(processingTime="15 minutes")` keeps the job running and wakes it every 15 minutes. The freshness is the same as a scheduled micro-batch, but the compute stays on between runs, so the cost counter moves like the stream's.

That second point surprises people. A micro-batch is cheap only if the machine is allowed to stop between runs. If it is kept warm, you pay streaming's bill for micro-batch freshness.

## What a stream adds besides speed

A faster clock is not the whole story. A stream that never stops brings four jobs that a nightly batch mostly gets for free.

{{drawing: bms-stream-extras}}

- **A bookmark.** A stream keeps a *checkpoint*, a record of what it has already read, so it can carry on after a restart without reading orders twice.
- **Late orders.** A phone loses signal and an order arrives 20 minutes late. A stream must decide how long to wait for stragglers before it closes a time window. A nightly batch reads a day that is already closed.
- **Running totals.** "Orders per bakery in the last hour" has to be kept in memory between events, and that memory has to survive a restart.
- **Someone on call.** A stream breaks at 3 a.m. as well as at 3 p.m.

None of these is hard on its own. Together they are why a stream costs more than its compute bill. We covered the bookmark and the late orders in more detail in [Streaming on Databricks without the pain](/writing/databricks-streaming/).

## Pick this when

The numbers in the middle columns come from the simulation's made-up day, so read them as proportions, not prices.

| Clock | Newest data (simulation) | Compute in the day (simulation) | Pick this when | Verdict |
|---|---|---|---|---|
| Nightly batch | up to a day old | 20 minutes | the number is read once a day or less: finance close, monthly reports, anything that must reconcile to the books | The default. Start here. |
| Micro-batch, every 15 minutes | about 4 to 19 minutes old | 384 minutes, if it stops between runs | people look during the day and act within the hour: sales floors, stock top-ups, operations screens (anywhere from every 5 to every 30 minutes works) | Where most "real-time" requests should land. |
| Streaming | seconds old | 1,440 minutes | a machine or a person acts within seconds: blocking a fraudulent payment, a stock-out alert, live delivery tracking | Only when the action truly needs seconds. |

For Kavya the answer was the middle row. The sales head wanted to see the day's sales during the day, not to act within seconds. A micro-batch every 15 minutes, stopping between runs, gave the dashboard numbers that were at most about 20 minutes old.

## What goes wrong

1. **"Real-time" without a question behind it.** Nobody asked who acts on the number and how quickly. Ask that first; the clock follows from the answer.
2. **A micro-batch on a machine that never stops.** The schedule says every 15 minutes, but the compute stays on all day. You pay streaming's bill and get micro-batch freshness.
3. **A fast pipeline behind a slow dashboard.** The stream is seconds fresh, but the dashboard refreshes its cache once an hour. The slowest clock in the chain is the one people see.
4. **Two code paths for one number.** A nightly batch and a separate stream both calculate revenue, slightly differently, and the numbers drift apart. Write the logic once and change only the clock.
5. **Deleting the bookmark to fix a stuck stream.** Without its checkpoint the stream either reads everything again, which gives duplicates, or skips ahead, which leaves a silent gap.

## Five questions to check your own pipelines

1. For each "real-time" table, who acts on it, and within how many minutes?
2. How old is the newest row on your busiest dashboard right now?
3. Does each micro-batch job release its compute between runs?
4. What is the slowest clock between the source and the screen: the pipeline, the dashboard refresh, or a cache?
5. If your stream stopped for an hour, would anyone notice before the morning?

Choose the slowest clock that still lets someone act in time; everything faster is paid for by the minute.
