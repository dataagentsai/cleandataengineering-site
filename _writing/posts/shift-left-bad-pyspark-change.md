---
title: Shift left: catching a bad PySpark change before it ever runs
date: 2026-12-05
subject: data
audience: builders
kind: field-note
draft: false
summary: A rename lost one argument, and a PySpark join quietly became "every order with every customer". In the usual story that is found at 3 a.m. by a cluster that never finishes. We ran an open-source static check on the same pull request instead. It blocked the merge in about a second, without running any Spark.
linkedin: One lost argument in a PySpark join turns 20 lakh orders and 5 lakh customers into 1 lakh crore rows. Usually you find out at 3 a.m. We ran a static check on the pull request instead: exit code 1, merge blocked, about a second, no Spark started. Here is the real finding, and what static checks can't see.
deeper: /learn/shift-left/
deeper_label: Shift left: fail fast on data code
---

At 6 p.m. on a Friday, Vikram opened a small pull request. The source team had renamed `cust_id` to `customer_id`, and his job needed to follow. While tidying the join he deleted the old key and forgot to put the new one back. The diff was one line. The reviewer approved it in a minute.

In the version of this story most teams know, the job runs at 1 a.m. The join has no condition, so Spark pairs every order with every customer. The cluster scales up, runs for hours, and is killed. At 3 a.m. someone is paged, and on Monday someone explains the bill.

This time the pull request turned red before anyone could merge it. Nothing ran. A check read the code and stopped it.

{{drawing: sl-timeline}}

## A one-word slip, a huge table

A join normally needs a condition: match an order to the customer with the same `customer_id`. Without one, there is nothing to match on, so every row on the left is paired with every row on the right. This is called a *cartesian product*, or a cross join.

{{drawing: sl-explode}}

With four orders and three customers you get twelve rows, all of them wrong. With real tables it is worse. Say 20 lakh orders a day and 5 lakh customers: that is 1 lakh crore rows. Since Spark 3.0, Spark runs a join like this without complaint unless you switch cross joins off, so nothing fails early. It simply never finishes.

Here is the line Vikram wrote:

```
joined = orders.join(customers)
```

It is valid code. It passes every syntax check, and a tired reviewer reads straight past it.

## What the check found

We wrote the same change as a one-file project in a scratch folder and ran the open-source [shift-left-bundle](https://github.com/dataagentsai/shift-left-bundle) runner on it, the way a pull request pipeline would:

```
shiftleft scan . --stage pr
```

This is the real report, trimmed to the summary line and the blocking finding:

```
**FAIL**: 1 blocking, 2 warnings, 2 reported. 0 already in the baseline, 0 suppressed.

## Fix before merge (1)

| Check | Where | What | Found by |
|---|---|---|---|
| SL-COST-CODE-14 Join with no join condition | jobs/daily_sales.py:7 | Join without join conditions causes a nested-loop scan | pyspark-antipattern S011 |
```

The runner exited with code 1, which is what turns a pull request pipeline red. On a pull request it looks like this:

{{drawing: sl-pr}}

Then we put the condition back, `orders.join(customers, on="customer_id", how="inner")`, and ran the same scan on the fixed file.

| Run | Exit code | Blocking | Warnings | Time |
|---|---|---|---|---|
| The pull request as written | 1 | 1 | 2 | 1.0 seconds |
| With the join condition restored | 0 | 0 | 2 | 0.7 seconds |

We ran both on a laptop; the times are from one run each. The two warnings in both runs are minor: the import lines are not in the agreed order, and the function has no unit test yet. The PySpark code itself was never executed.

## How a static check sees it

A *static* check reads code without running it. That is why it is fast and safe: no cluster, no data, no Spark.

{{drawing: sl-how}}

1. **Read the code.** The file is parsed into a *syntax tree*, a structured version of the code that a program can walk through, the way you would read a sentence by its grammar.
2. **Match a rule.** One rule looks for a `.join()` call with a table and no condition. Here, the open-source tool pyspark-antipattern found it, under its own rule S011.
3. **Name the check.** The bundle maps that rule to its own catalog id, SL-COST-CODE-14. Its statement reads: "A query MUST NOT join two tables without a join condition unless the cross product is intended and marked as such." Other tools catch other forms of the same mistake, such as an explicit `crossJoin()` in PySpark or an implicit cross join in SQL; they all report under the same id.
4. **Apply the gate.** A MUST check is allowed to block. So the runner exits with code 1 and the merge waits.

Sometimes a cross join is exactly what you want, such as pairing every store with a small calendar of dates. The bundle lets you mark that on the line itself, with a comment like `# shiftleft: allow SL-COST-CODE-14 -- one row per store per day`. The reason is required, so the next reader knows it was deliberate.

## What a static check can't see

Be honest about the limits. A static check sees the shape of the code, not the data.

- **A condition that matches everything,** such as joining on a column that holds the same value in every row, looks fine in the code and still explodes.
- **A key that isn't unique** makes a join multiply rows without being a cartesian product at all.

For those the bundle has two more layers. A *plan check* asks Spark for its plan, the list of steps it would take, using empty tables, and looks for a cartesian product in it. Its test kit has helpers that do the same inside a unit test, and another that checks a join did not multiply rows. We did not run the plan check here, because it needs table schemas and a Python with PySpark installed. The report said so in its notes, which is what you want from a tool: it tells you what it did not check.

## What goes wrong

1. **Running the checks only at night.** A nightly scan finds the bad join after it has already been merged, and often after it has run. Put the blocking checks on the pull request.
2. **Warning instead of blocking.** A warning on a cartesian join gets read on Monday. A MUST check should fail the pipeline.
3. **Switching on every rule.** Hundreds of noisy findings teach people to ignore all of them. Start with a short list that blocks, and add rules slowly.
4. **Silencing without a reason.** An "allow" comment with no reason is a hidden exception. Require the reason, and review it like code.
5. **Not reading the "not installed" line.** Our report listed three tools that were not installed, so their checks did not run. A green run that skipped half its tools is not a green run.

## Five questions to check your own repo

1. If someone deleted a join condition today, at which step would you find out?
2. Which of your checks can block a merge, and which only warn?
3. How long does your pull request check take? Under a minute keeps people from skipping it.
4. How are intended cross joins marked, and who reviews the reasons?
5. Does your check report tell you which tools did not run?

The cheapest place to catch a bad join is the pull request, where it costs a second instead of a night.
