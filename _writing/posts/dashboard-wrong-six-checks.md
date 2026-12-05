---
title: Your dashboard is wrong and nobody knows: 6 checks that catch it
date: 2026-12-05
subject: data
audience: builders
kind: explainer
draft: false
summary: The dangerous dashboard number is not the absurd one. It is the one that is 8% wrong and looks like a good month. We built a small order pipeline, planted five common errors one at a time, and ran six checks on each. Every error was caught by a different check, and four of the five wrong numbers looked perfectly normal.
linkedin: The board was told November revenue was ₹29.98 lakh. The books said ₹27.80 lakh. Nothing failed; one customer simply had two rows. We planted five common errors in a small pipeline and ran six checks. Each error was caught by a different check, and a range check caught only one.
deeper: /learn/checks-as-code/
deeper_label: Checks as code, and the Ops gate
---

The November board pack had good news on page two: online revenue of ₹29.98 lakh, the best month of the year. Rahul, who runs analytics for the brand, had built that dashboard himself.

Three weeks later the finance team closed the books. November revenue was ₹27.80 lakh. The dashboard had been 7.8% high, and it had been presented to the board as fact.

No job had failed. No alert had fired. The number was simply wrong, and it looked like a normal, slightly better month. That is the kind of wrong that matters, because nobody questions it.

{{drawing: dw-six-checks}}

## What went wrong: one customer, two rows

The cause was small. Twenty-five customers had moved city that month. When the customer table was updated, each of them got a new row with the new city, and the old row was never closed. Customer 42 was now in the table twice: once in Pune, once in Sydney.

{{drawing: dw-fanout}}

The gold table joins every order to its customer, to report revenue by city. Each order from those 25 customers matched two customer rows, so it came out of the join twice. This is called a *fan-out*: a join on a key that isn't unique turns one row into several. Revenue went up by ₹2.18 lakh, and every number built on gold went up with it.

## Six checks, each where its error first shows up

There is no single check for "the dashboard is wrong". There are six small ones, each placed where one kind of error first appears. Each is a single query.

1. **Freshness, at landing.** Is the newest row less than 24 hours old? This catches files that stopped arriving. Measure the time on the data itself, such as the order time, not the time the job ran.
2. **Duplicates, at bronze and silver.** Does each order id appear only once? This catches a source that sends the same file twice.
3. **Unique keys, before every join.** Does each customer id appear only once in the table you are joining to? This catches the fan-out before it happens.
4. **Reconcile, between layers.** Does gold have the same number of orders and the same total amount as silver? If a join added or dropped rows, the totals won't match.
5. **Metric test, in the semantic layer.** The semantic layer is where a number like *net revenue* gets its one official definition. Run that definition on a tiny fixed table where you have worked out the answer by hand: three orders, ₹1,000 and ₹500 completed, ₹700 cancelled, so net revenue must be ₹1,500. If someone edits the definition, the answer changes.
6. **Range, on the final measure.** Is the average order value between ₹200 and ₹3,000? This catches the absurd: a unit change, a missing decimal.

The idea of a check on every hop is not new; it is one of the promises behind the layers in [Bronze, Silver, Gold, and where most teams get it wrong](/writing/medallion-done-right/). What the picture adds is *which* check belongs on which hop.

## We planted five errors, one at a time

To see which check catches which error, we built Rahul's pipeline small with Python's built-in sqlite3: 30 days of November orders, between 60 and 90 a day, about 8% cancelled, and 300 customers. We built it clean once, then planted one error at a time and ran all six checks on each build. It ran on a laptop; the numbers are from one run.

| Planted error | Dashboard said | Against the clean build | Check that fired |
|---|---|---|---|
| Nothing (the clean build) | ₹27.80 lakh | 0% | none |
| 25 customers get a second row (fan-out) | ₹29.98 lakh | +7.8% | unique keys (3) and reconcile (4) |
| The 15 November file is sent twice | ₹28.66 lakh | +3.1% | duplicates (2) |
| From 20 November, amounts arrive in paise | ₹10.30 crore | +3,603% | range (6) |
| The last three days' files never arrive | ₹25.34 lakh | −8.9% | freshness (1) |
| Net revenue edited to include cancelled orders | ₹30.26 lakh | +8.8% | metric test (5) |

**Every error was caught, and each by a different check.** Take away any one check and one of these errors reaches the board. Only the fan-out was caught twice: the unique-keys check saw the cause, and the reconcile check saw the effect, gold with 2,437 rows against silver's 2,247. Every other error had exactly one check standing in its way.

## Why a range check is not enough

When teams add one check to a dashboard, it is usually a range check: alert if revenue moves too far. Here is why that alone fails.

{{drawing: dw-plausible}}

Four of the five wrong numbers landed within 10% of the right one. A stale month looks like a quiet month. A duplicated file, a fan-out and a changed definition all look like a good month. Only the paise error was absurd enough to trip a range, and that is the error a person would have spotted anyway.

The checks that catch plausible errors are structural. They don't ask "does the number look right?" They ask "is the data shaped the way we promised?": one row per order, one row per customer, the same totals in every layer, the same answer from the definition.

## What goes wrong

1. **One check at the end.** A single range check on the dashboard catches only the absurd. Plausible errors walk straight past it.
2. **Checking the cause but not the effect, or the reverse.** Unique keys find the bad dimension; reconciliation finds what it did to the totals. Keep both, because next month's fan-out will come from a table you didn't think to check.
3. **No test for the definition.** The SQL behind *net revenue* is code. If nobody tests it, an innocent edit changes every report at once.
4. **Checks that warn but don't stop.** A failed check that lets the dashboard refresh anyway has only written a log line. Stop the run, or at least mark the dashboard as unchecked.
5. **Thresholds nobody revisits.** ₹200 to ₹3,000 is right for this shop today. A new product line can make it wrong in either direction.

## Five questions to check your own dashboard

1. For your board's top number, which of these six checks run before it refreshes?
2. Is every key you join on checked for uniqueness first?
3. Do the totals in gold match the totals in silver, and does anything compare them?
4. Is there a test with a hand-worked answer for each official definition?
5. If the number were 8% too high next month, what would catch it before a person did?

A wrong number that looks normal is the expensive kind; put a check where each kind of wrong begins.
