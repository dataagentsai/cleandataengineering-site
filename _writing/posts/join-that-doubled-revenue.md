---
title: The join that doubled revenue: fan-out traps in SQL
date: 2026-12-05
subject: data
audience: builders
kind: field-note
draft: false
summary: One small change, adding payment method to a revenue report, joined orders to a payments table that holds several rows per order. Revenue more than doubled and nothing raised an error. Three cheap checks catch this before it ships: compare row counts, prove the key is unique, and aggregate before you join.
linkedin: The ticket said "add payment method to the revenue report". One join later, November revenue went from ₹24 lakh to ₹50 lakh, and the CFO asked if it was a record month. It wasn't. Three one-line checks that catch fan-out before it ships.
deeper: /learn/silver-to-gold/
deeper_label: Silver to gold, with worked examples
---

Rohan is a finance analyst at an online shoe shop. On Tuesday he picked up a small ticket: "add payment method to the monthly revenue report". He found the payments table, added one join on `order_id`, put `method` in the report, and shipped it before lunch.

On Wednesday the CFO wrote to the team: November revenue is ₹50 lakh, more than double October. Is this a record month?

It wasn't. Real November revenue was about ₹24 lakh. The extra ₹26 lakh came from one innocent join, and no query, test or dashboard raised an error.

{{drawing: fanout-hero}}

## What happened

The `orders` table has one row per order. The `payments` table looked like it should too, but it doesn't. It holds one row per **payment event** sent by the payment gateway. A normal paid order has two: the money is first *authorised* (reserved on the customer's account) and then *captured* (actually taken). An order where the first attempt failed has a third row for the failure.

A join produces one output row for every matching pair. So order 3, worth ₹3,499, met three payment rows and came out as three rows, each still carrying ₹3,499. Rohan's report summed `amount`, and order 3 counted as ₹10,497.

This is called **fan-out**: one row on one side of a join fans out into many. It's the most common way a correct table produces a wrong total.

## We measured it

We rebuilt Rohan's shop in sqlite3, the small database that ships with Python: 1,000 made-up orders and their payment events, then ran the report before and after the join. The numbers are copied from one run.

| Query | Rows | Revenue |
|---|---|---|
| Orders on their own | 1,000 | ₹23,99,700 |
| Orders joined to payments | 2,094 | ₹50,36,506 |
| Joined only to the captured payment | 1,000 | ₹23,99,700 |
| Payments squeezed to one row per order, then joined | 1,000 | ₹23,99,700 |

The join made revenue 2.1 times too big. It wasn't exactly double because 94 orders had a failed attempt as well, so they were counted three times.

The split by payment method, which was the whole point of the ticket, was wrong in a less obvious way. Netbanking showed ₹5,81,868 instead of ₹2,42,705, which is 2.4 times too big, because failed attempts with one method were added to orders that were finally paid with another. A report that is wrong by a different amount in every row is very hard to catch by eye.

## Check 1: count rows before and after

The cheapest check takes one line. Count the rows going into the join and the rows coming out.

{{drawing: fanout-row-counter}}

Rohan only wanted to add a column. A join that adds columns to orders should return exactly as many rows as there are orders. His returned 2,094 rows from 1,000 orders. That one comparison would have stopped the change before lunch.

Put it in the pipeline, not in your head. Many teams add a test to each gold table: the row count after the joins must equal the row count of the table that sets the grain.

## Check 2: prove the key is unique

The second check asks a question before writing the join: is the key I'm joining on unique on the other side?

{{drawing: fanout-key-check}}

Group the table by the join key and keep any group with more than one row. If the query returns nothing, the join can't fan out. Here, every one of the 1,000 orders came back: 906 with two rows and 94 with three.

The check also tells you what the table really is. "One row per payment event" is a different promise from "one row per payment", and that promise, the table's **grain**, should be written on the table so the next analyst doesn't have to guess.

## Check 3: aggregate before you join

Once you know the other side has many rows per key, bring it down to one row per key *before* the join.

{{drawing: fanout-aggregate-first}}

There are two ways to do it, and both gave the right total in our run:

1. **Filter to the one row that matters.** Join only to the payment row whose status is `captured`. Then run check 2 on that filtered set; in our data no order had two captured rows.
2. **Group first.** Turn payments into one row per order, keeping the captured method and, if useful, the number of attempts. Then join one to one.

Grouping first is the safer habit, because it still works when the data grows a new kind of event next year, such as a refund.

The same trap appears with arrays inside a row. When nested data is exploded into one row per item and then joined, the counts multiply in the same way; the guide on [exploding joins and nested arrays](/learn/exploding-join-nested-arrays/) shows the patterns for that case.

## What goes wrong

1. **Trusting a table's name.** `payments` sounds like one row per payment. Check the grain; don't read it off the name.
2. **Fixing the total with `DISTINCT`.** `SUM(DISTINCT amount)` makes two different orders of ₹3,499 count once. The total moves closer to the truth and stays wrong.
3. **Checking only the grand total.** Sometimes the total looks plausible because a filter hides the fan-out, while the split by method or city is badly wrong. Check row counts, not just sums.
4. **Testing on tidy sample data.** In a test set with one payment per order, the join is perfect. The fan-out only shows up on real data, with retries and failures.
5. **Joining two many-sided tables at once.** Orders joined to payments *and* to shipments multiplies the two fan-outs together. Squeeze each one to the order grain first.

## Five questions to check your own reports

1. For each join in your revenue query, do you know whether the other side has one row or many per key?
2. Does any pipeline test compare row counts before and after the joins?
3. Is there a uniqueness check on the key of every table you join to?
4. Where a table holds events, do you aggregate it before joining?
5. If revenue doubled tomorrow, who would notice first: a test, or the CFO?

When a number jumps, count the rows before you celebrate.
