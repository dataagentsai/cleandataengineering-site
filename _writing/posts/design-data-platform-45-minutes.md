---
title: Design a data platform in 45 minutes: a system-design interview walkthrough
date: 2026-12-05
subject: career
audience: builders
kind: explainer
draft: false
summary: A data platform design interview is won or lost in the first ten minutes, by asking before drawing. This post walks through one mock interview minute by minute, with the whiteboard as it grows at each stage, from the empty edges to the full board with owners, built-in checks and agents that may only suggest.
linkedin: Kavya's last system-design interview went wrong in minute 2, when she drew Kafka before asking a single question. Here is the same interview done again, minute by minute, with the whiteboard at every stage.
deeper: /learn/data-platform-architecture/
deeper_label: Data platform architecture
---

Kavya had 45 minutes and an empty whiteboard. The prompt was one line: *"Design a data platform for a grocery delivery app in Bengaluru."*

In her last interview she picked up the marker in minute 2 and drew Kafka, Spark and a warehouse. By minute 20 the interviewer was asking things her drawing could not answer. Who uses this? How fresh must it be? What happens when the supplier file arrives twice? She had drawn tools for a problem she had not heard yet.

This time she did it in five stages. Here is the whole interview, minute by minute, with the board as it grew.

{{drawing: dp45-clock}}

## Minutes 0 to 5: clarify

Kavya left the marker on the table and asked four questions.

1. **Who uses the data, and for what?** The interviewer, Arjun, said: store managers want yesterday's sales by 7 a.m., the planning team runs a demand forecast, and a support agent answers "where is my order?".
2. **How fresh must each use be?** Dashboards daily, the forecast nightly, the agent within a few minutes.
3. **How big is it?** Say 3 lakh orders a day, a few hundred supplier files a night, and app events all day long. These are story numbers for the interview, not a benchmark.
4. **What must never go wrong?** A wrong revenue number in front of the founders, and one customer seeing another customer's address.

Four answers, and half the design was already decided. Different users need different freshness, so one speed will not fit all. Money and personal data are involved, so checks and access rules are part of the design, not extras.

## Minutes 5 to 15: sources and volumes

Next she drew only the edges: what comes in on the left, who uses it on the right. The middle stayed empty.

{{drawing: dp45-edges}}

For each source she asked how it hands data over. A source can **push** changes to us, we can **pull** them, or it can **share** them in place. She also asked how rows change. The orders database updates and deletes rows, so a simple "load what's new" would miss cancelled orders. The payments API is pulled page by page with a rate limit. Supplier files arrive as a CSV every night, and sometimes twice. App events are pushed all day.

Then she asked the question that wins this stage: *"What is the key and the date for each dataset?"* If you don't name them per source, numbers drift and nobody notices.

The site's [data systems page](/learn/data-systems/) puts it plainly: most production problems that look like platform bugs began upstream, in a question nobody asked. The interviewer is checking whether you know that.

## Minutes 15 to 30: the drawing

Now, and only now, Kavya filled in the middle.

{{drawing: dp45-layers}}

She drew one row and one rule. The row is the **medallion**, the layers data moves through:

- **Ingestion** gets every source in with one framework. A new table is a few lines of configuration, not a new notebook.
- **Bronze** keeps every row exactly as it arrived, so any layer above it can be rebuilt.
- **Silver** holds one clean, checked row per real thing: one per order, one per customer.
- **Gold** shapes data for a use, such as a sales star schema or the forecast's input table.
- **Semantic** defines every number once, so the dashboard and the agent give the same revenue.

The rule: **data moves one way**. Gold never reads bronze. A dashboard never reads silver.

Above the row she drew the **control plane**, the part that decides what runs. Each source is described in a short YAML file, called the manifest: where it comes from, its key, its checks, its owner. A metadata database holds that configuration, generators turn it into pipelines, and every run is logged with the exact configuration it used.

Arjun asked, "Where is streaming?" Kavya said it doesn't need a second architecture. The agent's hot tables flow through the same layers, continuously. Same contracts, same checks; only the speed changes.

## Minutes 30 to 40: the deep dive

Every interviewer picks one box and pushes. Arjun picked the hop from bronze to silver.

{{drawing: dp45-hop}}

Kavya drew the hop as three things. Rows from bronze meet a **check**, which is the data contract for that table: types, keys and rules. Rows that pass are merged into silver on the key. Rows that fail go to **quarantine** with the reason, and are replayed after someone fixes the rule or the source. Nothing is silently dropped.

Then came the three follow-ups she had expected:

- **"The supplier file came twice. What happens?"** The load merges on the key, so running it twice gives the same table. Every step must be safe to run twice.
- **"A customer moves house. Do we lose the old address?"** Silver keeps history for the columns that need it. This is called SCD Type 2, a slowly changing dimension where each change becomes a new row with dates.
- **"What about late events?"** Watermarks decide how long to wait for late data, and the step stays safe to rerun.

## Minutes 40 to 45: trade-offs

Arjun's last question: *"What did you give up?"* This is where Kavya finished the board.

{{drawing: dp45-full}}

She split the work into three services with three owners. **Acquire** gets sources in and makes clean silver. **Model** shapes gold and defines metrics. **Serve** puts them in front of people and programs. Serve reads only from Model, and Model only from Acquire's silver, so a failure in one doesn't quietly corrupt another.

Under the row she wrote the jobs that apply at every hop: quality, lineage, freshness, cost, access and replay, switched on from day one. Above it, a box for agents that may only suggest changes, as pull requests that tests and people approve.

Then she named the trade-offs out loud:

- **One medallion at two speeds** is simpler than a separate streaming system, but the hot lane costs more to run all day.
- **A metadata-driven platform** costs more in week one and much less at the hundredth table.
- **Daily dashboards** are cheaper than live ones. She kept them daily because the store managers asked for 7 a.m., not for live.
- **Agents that only suggest** are slower than agents that fix things directly, and much safer.

She named products only at the end, and only as one example: on Databricks, tables in Unity Catalog and pipelines run by Lakeflow Jobs. The design itself named none. As the site's [architecture page](/learn/data-platform-architecture/) says, moving platform should mean a new binding, not a new design.

## What goes wrong in this interview

1. **Drawing tools in minute 2.** Kafka and Spark are answers. You haven't heard the question yet.
2. **No volumes and no freshness.** Without them, every choice is a guess, and the interviewer can tell.
3. **Drawing only the medallion.** Three layers are not a platform. The control plane, the owners and the built-in checks are what make it run every day.
4. **Leaving quality to the end.** "We'll add checks later" means bad rows have already travelled through every layer.
5. **No trade-offs.** A design with no downsides tells the interviewer you haven't looked for them.

## Five questions to check your own answer

1. Did you ask who uses the data, and how fresh each use must be, before drawing anything?
2. Did you name, for each source, how it hands data over and how its rows change?
3. Can you say where a bad row goes, and what happens when a file arrives twice?
4. Does every metric have exactly one definition, read by both dashboards and AI?
5. Did you name at least three things you gave up, and why?

Ask first, draw the edges second, and the middle of the board almost draws itself.
