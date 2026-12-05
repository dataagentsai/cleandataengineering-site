---
title: Your SQL warehouse is awake at 3 a.m.: the idle tax
date: 2026-12-05
subject: cost
audience: builders
kind: field-note
draft: false
summary: A Databricks SQL warehouse costs money for every minute it is up, whether anyone is looking or not. A dashboard that refreshes every 10 minutes and a long auto-stop can keep it awake all night, every night. Three settings stop it: a short auto-stop, refreshes only when someone will read them, and the right size or serverless.
linkedin: Kavya's SQL warehouse was busy at 3 a.m. Nobody was. A dashboard refreshed every 10 minutes and the warehouse waited 45 minutes before stopping, so it never stopped. In this example, 500 of 720 hours were paid for nobody. Three settings fix it.
deeper: /learn/databricks-compute/
deeper_label: Databricks compute and cost, all pages
---

Kavya runs the data platform for a retailer in Bengaluru. Her analysts work from 9 in the morning to 7 at night, Monday to Friday. Her SQL warehouse works 24 hours a day, seven days a week.

She found out when the monthly bill arrived and the warehouse was its biggest line. She opened the warehouse's event history expecting a few late nights. It had not stopped once in 30 days.

This is a story with example numbers, not a measurement. But the pattern behind it is one of the most common ways a Databricks bill grows: paying for a warehouse to be awake when nobody needs it. Call it the idle tax.

## Who was awake at 3 a.m.

{{drawing: idle-night}}

A **SQL warehouse** is Databricks compute built only for SQL: dashboards, the SQL editor and ad hoc queries. It is billed for the time it is up, busy or idle. On classic compute, that includes starting, running, sitting idle and waiting to stop.

Two things kept Kavya's warehouse up.

1. **A sales dashboard refreshing every 10 minutes.** Someone set it up for a launch week and never changed it. It refreshed at 3:00 a.m., 3:10 a.m., 3:20 a.m., on Sundays and on Diwali.
2. **A BI tool's background query.** The team's reporting tool was set to send a small test query every few minutes to keep its connection open. Nobody remembered turning that on.

Neither is a heavy query. That's the trap. A tiny query still counts as activity, and activity keeps the warehouse awake.

## Why it never fell asleep

{{drawing: idle-clock}}

Every warehouse has an **auto-stop** setting: after this many minutes with no queries, shut down. Each new query resets the timer to zero.

Kavya's warehouse was a Pro warehouse. Databricks' documented default auto-stop for Pro and classic warehouses is 45 minutes, and the shortest you can set is 10. Serverless warehouses default to 10 minutes, with a minimum of 5 in the settings screen and 1 through the API.

Now put the two together. The timer waits for 45 quiet minutes. The dashboard refreshes every 10. The timer never gets past 10 before it resets, so the warehouse never stops. Even the background query alone, every few minutes, would have been enough.

## What it cost

{{drawing: idle-week}}

Here is the arithmetic with example numbers. Say the warehouse, with its machines, costs about ₹1,000 an hour. Your real rate depends on the size, the type, your cloud, region and contract, so treat this as an illustration.

- A month has about 720 hours. The warehouse was up for all of them: about ₹7.2 lakh.
- People used it for about 220 of those hours: 10 hours a day, 22 working days. That's about ₹2.2 lakh of useful time.
- The other 500 hours, about ₹5 lakh, were the idle tax. Most of the bill paid for a warehouse refreshing a dashboard nobody was looking at.

On classic and Pro warehouses the machines sit in your own cloud account, so the idle hours show up on two bills: the Databricks bill and the cloud bill. Serverless puts the machines inside a higher price per DBU (a DBU, Databricks Unit, is the unit Databricks bills compute in), but leaves you no idle machines and no start-up time to pay for.

## Three settings that stop it

{{drawing: idle-settings}}

### 1. A short auto-stop

Set Pro and classic warehouses to their 10-minute minimum unless you have a reason not to. On serverless, the default of 10 minutes is a fine start, and you can go down to 5. A short auto-stop means a warehouse that goes quiet at 7 p.m. is asleep by 7:10.

The usual worry is the first query in the morning waiting for a cold start. That is where the warehouse type matters: classic takes minutes to start, Pro a few minutes, serverless seconds.

### 2. Refreshes only when someone will read them

A refresh every 10 minutes is only worth it if someone acts on the number within 10 minutes. For most dashboards, a refresh every hour during working hours, and none at night or at weekends, loses nothing. Every refresh you remove is a chance for the warehouse to sleep.

Then hunt the background queries. Look at what queries arrive at night and which tool sent them. If nobody needs a connection held open at 3 a.m., change that tool's setting.

### 3. The right size, or serverless

Start with a small size. **Cluster size**, from 2X-Small upwards, makes one query faster, and each step up roughly doubles the machines. **Number of clusters** lets more people run queries at once. Scale up only when a single query is slow, add clusters only when queries queue, and cap the maximum so one bad dashboard can't spin up many.

For bursty dashboard work, our compute guide recommends a serverless warehouse as the default: it starts in seconds and stops after a short idle time, so the warehouse is up mostly while someone is asking. Serverless costs more per DBU on paper, so compare honestly: run the same real workload both ways and compare what you pay per finished task, not the price per hour.

With the dashboard on an hourly working-day schedule, the background query off and a 10-minute auto-stop, Kavya's example warehouse is up for roughly the working hours plus a few minutes after each burst. In our example, that is closer to ₹2.5 lakh a month than ₹7.2 lakh.

## How to find your own idle tax

- **Rank the spend.** The `system.billing.usage` system table shows DBUs by warehouse, job and cluster. Look at the top few, not the long tail.
- **Read the warehouse's diary.** The `system.compute.warehouse_events` table records when each warehouse starts, scales up, scales down and stops. A warehouse with no stop events for days is awake around the clock.
- **Do it monthly.** Look for zombies: dashboards nobody reads, warehouses that never stop. Fix the top three, then measure again.

Our post on [Databricks cost leaks](/writing/databricks-cost-leaks/) covers the other holes in the same bill.

## What goes wrong

1. **Leaving auto-stop at the default.** 45 minutes on Pro and classic is long enough for almost any regular refresh to keep the warehouse up forever.
2. **Refreshing on a schedule nobody reads.** Nights, weekends and holidays, every 10 minutes, for a launch that ended months ago.
3. **One warehouse for everything.** If dashboards, analysts and a BI tool's background queries all share it, any one of them keeps it awake for all. Separate warehouses also make it clear who spent what.
4. **No statement timeout.** The default is 2 days, so one runaway query can keep the warehouse busy for a very long time. Set a shorter timeout for the session or the workspace.
5. **Reading only one bill.** On classic and Pro, idle machines also cost money on your cloud bill.

## Five questions to check your own warehouse

1. When did each of your SQL warehouses last stop?
2. What is the auto-stop on each, and who chose it?
3. Which dashboards refresh at night or at weekends, and who reads them then?
4. Is any tool sending queries just to keep a connection open?
5. Have you compared a serverless warehouse with your current one on the same real workload?

The cheapest warehouse is the one that is asleep when you are.
