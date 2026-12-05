---
title: Grain first: the one question that saves a data model
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: Two analysts read the same two tables and report two different revenue numbers, one of them 2.7 times the other. Nobody made a typing mistake; one of them summed a number at the wrong grain. Grain means what one row of a table stands for, and asking it first prevents most wrong totals.
linkedin: Meera says November revenue was ₹33.5 lakh. Arjun, using the same tables, says ₹91.7 lakh. Both queries ran without an error. The missing word was grain: what one row means. A tiny measured example and a five-line habit that stops it.
deeper: /learn/gold-data-modelling/
deeper_label: Gold data modelling, step by step
---

Meera and Arjun are analysts at a small sportswear shop in Pune. On Monday morning both are asked the same question: what was revenue in November? Both open the same two tables. Meera says ₹33,53,088. Arjun says ₹91,65,408.

Arjun's number is 2.7 times Meera's. Both queries ran without an error. Both look reasonable in SQL review. The meeting spends forty minutes on which dashboard to trust.

The problem wasn't a bug in the data. It was one missing word: **grain**.

{{drawing: grain-two-analysts}}

## What one row means

The **grain** of a table is what one row stands for. That's all. Say it as a sentence that starts "one row is one...":

- In `orders`, one row is one order. It has an `order_total`.
- In `order_lines`, one row is one item inside an order. It has a `line_amount`.

Both tables are correct. Both hold the same money. They just count it at different levels of detail.

{{drawing: grain-two-grains}}

Look at order 1. In `orders` it's a single row worth ₹5,946. In `order_lines` it's four rows: two pairs of running shoes, a water bottle and a pack of socks. Add up the four line amounts and you get ₹5,946 again. The money matches. The number of rows doesn't.

That difference in row counts is harmless until you put the two tables in one query.

## How the join copied the money

Meera's query reads only `orders` and adds up `order_total`. One row is one order, so every rupee is counted once.

Arjun wanted to slice revenue by product later, so he joined `orders` to `order_lines` first, then added up `order_total`. That's the whole mistake.

{{drawing: grain-copies}}

A join produces one row for every matching pair. Order 1 matches four lines, so it becomes four rows. Its `order_total` of ₹5,946 is copied onto each of them. Sum that column and order 1 counts as ₹23,784.

After the join, the result has a new grain: **one row is one order line**. A number that belonged to the old grain, the order, is now repeated. Numbers that belong to the new grain, such as `line_amount`, still add up correctly.

This repeating has a name: **fan-out**. One row on one side fans out into many rows after the join.

## The proof: one small run

We built this shop in sqlite3, the small database that ships with Python, with 1,000 made-up orders and 2,213 order lines, then ran each analyst's query. It is about 60 lines of plain Python, and the numbers below are copied from one run.

| Query | Rows it added up | Revenue |
|---|---|---|
| Meera: sum `order_total` from `orders` | 1,000 | ₹33,53,088 |
| Arjun: join to `order_lines`, sum `order_total` | 2,213 | ₹91,65,408 |
| Fixed: join to `order_lines`, sum `line_amount` | 2,213 | ₹33,53,088 |

Two things stand out.

First, 687 of the 1,000 orders have more than one line, so most orders were counted at least twice. The error isn't a small rounding problem. It is 2.7 times the truth, and on another month, with bigger baskets, it would be a different multiple again. A wrong number that changes size every month is very hard to spot by eye.

Second, the join itself is fine. The fixed query joins the same tables and gets the right answer, because it adds up the number that belongs to the grain of the result.

The mistake also hides inside questions that genuinely need the join. Ask "how much revenue came from orders that contained running shoes?" and Arjun's style of query says ₹26,07,612. The right answer is ₹19,69,689. Orders with two pairs of shoes were counted twice. That number would pass a sanity check, because it is smaller than total revenue.

## Write the grain down

The cure is a habit, not a tool. Before you build or query a table, write its grain as one sentence. Better still, tie it to the table where everyone can see it.

{{drawing: grain-tag}}

A grain tag has five lines:

1. **Grain:** one row is one what?
2. **Key:** which columns make a row unique?
3. **Adds up here:** the measures that belong to this grain and can be summed.
4. **Does not add up:** numbers copied down from a coarser grain, such as an order total on a line row.
5. **Test:** a check that no key appears twice.

The test is one line of SQL: group by the key columns and keep any group with more than one row. If it returns nothing, the grain sentence is true. If it returns rows, either the data has duplicates or the sentence is wrong, and you want to know which before anyone sums anything.

On a gold table, put the grain sentence in the table comment, and the key test in the pipeline's quality checks. That way the promise travels with the table, as the post on [medallion layers](/writing/medallion-done-right/) argues for every layer.

## What goes wrong

1. **Summing a parent number after joining to children.** The Arjun mistake. Order totals, invoice amounts and account balances all live at the parent's grain. After a join to lines, payments or events, sum the child's own measure instead, or sum the parent's number before the join.
2. **Mixing grains in one table.** A table where some rows are orders and some are order lines, told apart by a `row_type` column. Every query against it has to remember the filter, and one day someone won't.
3. **A grain that is only in someone's head.** "Everyone knows it's one row per customer per day." The new joiner doesn't. Write it down where the table lives.
4. **Trusting `DISTINCT` to fix a total.** `SUM(DISTINCT order_total)` looks like a fix, but two different orders with the same total of ₹2,499 then count once. It hides the problem instead of removing it.
5. **Never testing the key.** The grain sentence says one row per order, but a retry in the load wrote some orders twice. Without the key test, every total built on top is quietly wrong.

## Five questions to check your own model

1. For each table on your main dashboard, can you say "one row is one..." without opening it?
2. Is that sentence written anywhere, such as the table comment or the model's documentation?
3. Is there a check that the key columns never repeat, and does it run on every load?
4. In your revenue query, does the number you sum belong to the grain of the rows you are summing?
5. When two reports disagree, is grain the first thing your team checks?

Ask "what does one row mean?" before you write the first join, and most wrong totals never get written.
