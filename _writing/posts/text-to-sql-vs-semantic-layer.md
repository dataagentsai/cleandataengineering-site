---
title: Text-to-SQL vs a semantic layer: we asked 50 questions both ways
date: 2026-12-05
subject: analytics
audience: builders
kind: decision
draft: false
summary: We asked an open-weights model 50 business questions over a made-up sales database, once writing its own SQL and once picking from a small semantic layer. Text-to-SQL won this run, 49 to 44. But its one miss was a silent, plausible wrong number, while five of the semantic layer's six misses can be fixed with plain code. Here is every wrong answer, and when to pick each way.
linkedin: We expected the semantic layer to win. It lost, 44 to 49, on 50 real business questions. Then we read the seven wrong answers one by one, and the score stopped being the interesting part. Every miss is in the post.
deeper: /learn/metric-views/
deeper_label: Metric views, taught from zero
---

Arjun runs analytics for an online retailer. His director wants a chat box where people type "web revenue by category last year" and get a number. Arjun has two choices. Let the model write SQL against the tables, or make it pick from a short menu of metrics that someone defined once, which is called a semantic layer.

Most advice, including [our own Genie post](/writing/genie-metric-views/), says pick the menu. So we tested it. Fifty business questions, both ways, every answer checked against a hand-written correct one.

The menu lost, 44 to 49. This post shows why, shows all seven wrong answers, and explains why the score is not the whole story.

## The setup

{{drawing: t2s-setup}}

The data is a made-up sales database in SQLite, a small database that ships with Python. It has 500 customers, 60 products and 12,000 orders, with the traps real data has: cancelled orders, line discounts, returns, and a financial year that runs from April to March.

The model was `openai/gpt-oss-120b`, an open-weights model (anyone can download it), called on Groq's free tier at temperature 0, which means it gives its most likely answer every time instead of varying it.

Both ways got the same description of the tables and the same business glossary: what revenue means, that cancelled orders don't count, that FY 2025-26 runs from April 2025 to March 2026. The only difference was what the model was allowed to produce.

- **Way A, text-to-SQL.** The model writes a SQL query. We run it.
- **Way B, semantic layer.** The model returns a small JSON choice: which metrics, which group-bys, which filters. It can choose from 8 metrics, such as revenue, orders and return rate, and 12 dimensions, such as city, channel and financial year. Plain code turns that choice into SQL. The formulas and joins are fixed in code, never written by the model.

An answer counted as right when every label and number in the correct rows appeared in the answer. Extra columns were allowed. For "which city..." questions, the right label alone was enough.

We ran this on a laptop, with the model called over the internet. The numbers are from one run of 50 questions.

## The score

{{drawing: t2s-scoreboard}}

Text-to-SQL got 49 of 50 right. The semantic layer got 44 of 50. Both got the easy ones: total revenue, top cities, return rate, monthly orders. The difference is in seven questions, so here they are, all of them.

| # | Question | Way | What it did | Kind |
|---|---|---|---|---|
| 18 | Turnover by quarter for 2025 | Text-to-SQL | Used financial quarters from April 2025 to March 2026, so its "Q4" was January to March 2026: ₹2.72 crore, where the correct calendar Q4 was ₹82 lakh | Misread the question |
| 16 | Enterprise revenue in FY 2024-25 | Semantic | Kept the year, dropped "enterprise": ₹2.69 crore for the whole company against a correct ₹92 lakh | Dropped a filter |
| 33 | How much did store customers spend in December 2025? | Semantic | Put "store" in customer segment, not channel; no segment is called store, so the answer was empty | Wrong field |
| 45 | Web revenue by category in FY 2024-25 | Semantic | Filtered channel = 'Web'; the data says 'web', so no rows came back | Value spelling |
| 44 | Revenue per buying customer in 2025 | Semantic | No such metric, so it returned revenue and customer count side by side, not the ratio | Missing metric |
| 46 | How many orders in 2025 had more than one line? | Semantic | No metric fits; it chose nothing and the layer refused | No metric to choose |
| 47 | Revenue lost to discounts in 2025 | Semantic | No metric for discount amount; it chose nothing and the layer refused | No metric to choose |

Question 18 is worth a second look. "By quarter for 2025" could honestly mean either calendar or financial quarters; our correct answer used calendar quarters. The model picked the financial reading because the glossary mentioned the financial year, and nothing in the answer said it had made that choice.

## Why text-to-SQL won this time

{{drawing: t2s-conditions}}

The conditions favoured it, and we should say so plainly.

1. **A strong model.** A large open model writes clean SQL for five tables without much trouble.
2. **A small, clean schema.** Five tables, clear names, one obvious join path. Nothing to confuse.
3. **The glossary went to both ways.** Text-to-SQL was told exactly what revenue, orders and the financial year mean. That is most of what a semantic layer gives you, handed over as text.

Meanwhile the semantic layer was small, only 8 metrics. Three of its six misses were simply questions it had no metric for. A layer can only answer what it has defined.

We did not test a large, messy schema with hundreds of columns and joins nobody wrote down. That is where people expect text-to-SQL to struggle, but this run can't tell you by how much.

## Not every miss is equal

{{drawing: t2s-miss-kinds}}

A score treats every miss the same. A finance team doesn't. Sort the seven by what the person asking would see.

- **Refused (2, both semantic).** Questions 46 and 47. The person sees "I can't answer that." Annoying, and completely safe.
- **Empty or half an answer (3, all semantic).** Questions 33, 45 and 44. Nothing, or two numbers instead of one. Odd enough that a person would probably notice, and easy to catch with code.
- **A confident wrong number (2, one each).** Text-to-SQL's question 18 and the semantic layer's question 16. Plausible totals, no warning. These are the dangerous ones, because they end up in a slide.

So text-to-SQL's single failure was of the dangerous kind. And five of the semantic layer's six misses are fixable with plain code, no better model needed. The sixth, the dropped enterprise filter, is caught by showing the person how the question was read.

The two ways also differ in what you can fix. When text-to-SQL misreads a question, you edit a prompt and hope. When the semantic layer misses, you add a metric or a check, and it stays fixed.

## What to add so the semantic layer stops missing

{{drawing: t2s-fixes}}

1. **Add the metrics people ask for.** Revenue per buying customer, discount amount, and orders with more than one line would have turned three misses into answers. Watch what people ask and grow the list.
2. **Match filter values without caring about capitals.** 'Web' and 'web' are the same channel. A one-line fix in the code that builds the SQL.
3. **Check the value exists in that field.** "store" is not a segment, but it is a channel. Check before running, and suggest the field where the value does exist.
4. **Refuse or flag empty answers.** An empty result for "how much did store customers spend" is almost never true. Say "no rows matched; did you mean channel = store?"
5. **Show how the question was read.** "Revenue, FY 2024-25, all customers" sitting above the number lets a person spot the missing "enterprise" in one glance.

Then keep the 50 questions as a test bank and run it after every change.

## Pick this when

- **Pick text-to-SQL** when the people asking can read SQL, the schema is small and clean, and the questions are exploratory one-offs. Always show the SQL next to the answer.
- **Pick a semantic layer** when the numbers go to finance or a board, when the people asking can't check SQL, or when two tools must give the same number. Grow its metric list from real questions.
- **Use both** in many teams: the semantic layer for the defined numbers, and text-to-SQL for analysts on the questions the layer can't answer yet, each new one becoming a candidate metric.

## What goes wrong

1. **Trusting one score.** 49 against 44 hides that one way failed loudly and the other failed silently. Read the misses.
2. **Grading "it ran" as "it's right".** Every query the model produced ran without an error. Two of them returned confident wrong numbers anyway.
3. **Treating an empty answer as zero.** Two of the misses were empty results that looked like "nothing sold".
4. **A semantic layer with no growth plan.** If nobody adds metrics, it refuses more and more questions and people go around it.
5. **No question bank.** Without checked questions, you'd never have found question 18.

## Five questions to check your own setup

1. Do you have a list of real questions with hand-checked answers, and when did it last run?
2. When your tool reads an ambiguous question, does it say which reading it chose?
3. Does an empty result show as an empty result, or as zero?
4. Are filter values checked against the data before the query runs?
5. Who adds a new metric when people keep asking for one you don't have?

Measure your own questions, then pick the way whose mistakes you can see.
