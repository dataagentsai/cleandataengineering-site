---
title: SCD types 1, 2 and 3 in one picture: a customer moves from Pune to Sydney
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: When a customer moves city, the customer table can overwrite the old city, add a new row with dates, or keep the old city in a second column. These are slowly changing dimension types 1, 2 and 3. Each one gives a different answer to "sales by city" for an order placed before the move, and this post shows all three side by side.
linkedin: In March, Asha's ₹4,000 order counted as a Pune sale. In September she moved to Sydney, and the same March report quietly moved her order too. Nobody touched March. The customer table did. SCD types 1, 2 and 3 in one picture.
deeper: /learn/scd2-auto-cdc-vs-pyspark/
deeper_label: SCD2 with AUTO CDC or your own PySpark
---

In March, the Pune regional manager's report showed a ₹4,000 order from a customer called Asha. In July, Asha moved to Sydney and updated her address in the app.

In September, the manager opened the same March report. Pune's March sales were ₹4,000 lower. Sydney, where the shop had no March customers at all, now had a March sale.

Nobody edited March. The customer table was updated, and every report that read it rewrote history without saying so. How a table keeps a change like this has a name, and there are three common ways to do it.

{{drawing: scd-three-ways}}

## What a slowly changing dimension is

A **dimension** is a table that describes the things your numbers are about: customers, products, stores. A **fact** table holds the events you count, such as orders, each pointing at a row in the dimension.

Most of what a dimension holds changes rarely. A customer's city changes once in years, not every day. That is why it is called a **slowly changing dimension**, or SCD. The SCD "type" is simply the rule you choose for what happens to the old value when it changes.

Here is the story we will keep three ways.

{{drawing: scd-timeline}}

Asha, customer `C042`, lives in Pune from January 2024. She orders ₹4,000 of goods on 10 March 2026. She moves to Sydney on 1 July 2026, and orders ₹6,500 more on 15 September. The question for every type is the same: **which city gets the March order?**

## Three ways to keep the change

**Type 1: overwrite.** The customer table has one row per customer. When Asha moves, her city is changed from Pune to Sydney, and Pune is gone. Every report, for every date, now says Sydney. This is the simplest rule and the right one when the old value has no meaning, such as fixing a spelling mistake in a name.

**Type 2: add a row.** Each version of the customer gets its own row and its own **surrogate key**, a plain number made up by the warehouse rather than taken from the source system. The rows carry `valid_from` and `valid_to` dates and a flag saying which one is current. When Asha moves, row 101 (Pune) is closed on 30 June and row 102 (Sydney) is opened on 1 July. Nothing is overwritten.

**Type 3: add a column.** The table keeps one row per customer, with a `current_city` and a `previous_city`. When Asha moves, Pune slides into `previous_city` and Sydney goes into `current_city`. You can compare before and after side by side, but there is room for exactly one old value.

## How type 2 finds the right row

Type 2 only works if each order knows which version of the customer it belongs to.

{{drawing: scd-type2-keys}}

When the March order is loaded, the pipeline looks up the customer row that was valid on 10 March and stores that row's key, 101, on the order. From then on the order always points at Pune, whatever happens to Asha later. The September order is stored with key 102 and points at Sydney.

This is also where type 2 bites. If someone joins orders to the customer table on the customer's id, `C042`, instead of the key, each order matches both rows and is counted twice. The table's **grain**, what one row stands for, is now one customer *version*, not one customer. If you need today's city for every order, join on the id **and** the current flag.

## The proof: one small run

We built Asha's three customer tables and her two orders in sqlite3, the small database that ships with Python, and ran a "sales by city" report against each. The numbers are copied from one run.

| How the table was kept | Pune | Sydney | Total |
|---|---|---|---|
| Type 1, overwrite | ₹0 | ₹10,500 | ₹10,500 |
| Type 2, joined on the stored key | ₹4,000 | ₹6,500 | ₹10,500 |
| Type 2, current rows only | ₹0 | ₹10,500 | ₹10,500 |
| Type 2, joined on the customer id by mistake | ₹10,500 | ₹10,500 | ₹21,000 |
| Type 3, by current city | ₹0 | ₹10,500 | ₹10,500 |
| Type 3, previous city before the move date | ₹4,000 | ₹6,500 | ₹10,500 |

Three things to notice.

1. Only type 2 joined on the stored key gives "sales by city as it was on the day" without any extra logic.
2. Type 2 can also give "sales by today's city", the same answer as type 1, by filtering to current rows. One table answers both questions.
3. Type 3 can get the March order right, but only because we also kept the move date and wrote a rule for it. If Asha moves again, to Melbourne, Pune drops out of `previous_city` and the March order has nowhere to go.

The wrong join is the costliest row in the table. It doubles the total and looks perfectly normal in SQL.

## Picking a type

The choice depends on the reports, not on the table. Ask these in order.

{{drawing: scd-pick}}

- If nobody ever needs the old value, use **type 1**. Phone number corrections, spelling fixes and most contact details fit here.
- If people need only the last value, side by side with the current one, **type 3** is enough. A sales territory that was redrawn once, where managers compare old and new, is the classic case.
- If reports must show what was true on the day, use **type 2**. City, segment, sales region and price tier usually belong here.

One table can mix them. It is common to keep `phone` as type 1 and `city` as type 2 in the same customer dimension.

## What goes wrong

1. **Type 1 by default, without asking.** Overwrite is the easiest load to write, so it becomes the rule for every column. Then a regional report changes its past every month, and nobody can say why.
2. **Joining type 2 on the customer id.** Every customer with two versions is counted twice. Store the surrogate key on the fact, or filter to current rows when you want today's view.
3. **Gaps and overlaps in the dates.** If one version ends on 30 June and the next starts on 2 July, an order on 1 July finds no row. If they overlap, it finds two. A check that each customer's versions touch end to end catches both.
4. **Treating every change as a new version.** A type 2 table that adds a row whenever any column changes, even `last_login`, grows without limit. Pick the few columns that history matters for.
5. **Mistaking table history for business history.** Some table formats let you read old snapshots of a table. That tells you what the table held on a date, not when the customer actually moved. We look at this trade-off on [time travel versus SCD type 2](/learn/time-travel-vs-scd2/).

## Five questions to check your own customer table

1. For each column in your customer table, do you know whether a change overwrites or adds a version?
2. Can your sales-by-region report for last year change when a customer moves today? Should it?
3. Do your fact tables store the dimension's surrogate key, or only the source system's id?
4. Is there a check that no customer has two current rows, and no gaps between versions?
5. If a type 3 column has to hold a second move, what happens to the first?

Decide what "sales by city" should say about the past before the first customer moves, because after that the table has already decided for you.
