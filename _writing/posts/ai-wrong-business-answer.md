---
title: AI got the business answer wrong: 7 real failures and 5 fixes
date: 2026-12-05
subject: analytics
audience: builders
kind: field-note
draft: false
summary: We asked a model 50 business questions over a made-up sales database, two ways, and kept every wrong answer. The seven failures fall into three kinds: it misread the question, it looked in the wrong place, or it had nothing defined to answer with. Five plain fixes, none of them a better model, would have caught or prevented all seven.
linkedin: "Enterprise revenue last financial year?" The AI said ₹2.69 crore. The right answer was ₹92 lakh. It had quietly dropped the word "enterprise". Here are seven real wrong answers from a 50-question test, told as short stories, and the five fixes that stop them.
deeper: /writing/genie-metric-views/
deeper_label: Genie and metric views
---

Meera in finance types "Enterprise revenue in FY 2024-25" into the new chat box. It answers in three seconds: ₹2.69 crore. She puts it on a slide.

The right answer was ₹92 lakh. The tool had kept the financial year and quietly dropped the word "enterprise", so it returned the whole company's revenue. Nothing on screen said so.

Meera is made up. The question and both numbers are real. They come from a test we ran: 50 business questions over a made-up sales database, asked two ways, with every answer checked by hand. This post tells the seven wrong answers as short stories, sorts them into kinds, and gives five fixes.

## Where these come from

In our earlier post on [Genie and metric views](/writing/genie-metric-views/) we argued that a model should pick from metrics you have already defined, not write SQL against raw tables. Then we tested both ways ourselves.

To be clear about what this was: an open-weights model, `openai/gpt-oss-120b`, on Groq's free tier, not Databricks Genie. A made-up database in SQLite with 500 customers, 60 products and 12,000 orders. One way, the model wrote SQL itself. The other way, it picked metrics and filters from a small semantic layer we wrote, which means a list of 8 defined metrics, and plain code built the SQL. Both ways got the same table descriptions and the same business glossary.

Writing SQL got 49 of 50 right. The semantic layer got 44. One run, on a laptop, with the model called over the internet. Here are the seven misses.

{{drawing: aiw-seven}}

## Story 1: the quarter that started in April

Someone asked for "turnover by quarter for 2025". This was the model writing its own SQL.

The glossary said the company's financial year runs April to March. So the model decided "quarter" meant financial quarter. It took April 2025 to March 2026, called April to June "Q1", and January to March 2026 "Q4". The real January to March 2025 vanished from the answer.

{{drawing: aiw-quarter}}

The correct calendar Q4 was ₹82 lakh. The model's "Q4" said ₹2.72 crore. Our made-up data is unusually heavy in early 2026, which made that jump stand out. With steadier sales, the shifted numbers would have looked perfectly ordinary.

To be fair, "by quarter for 2025" could honestly be read either way. The failure is not the choice. It is that the answer never said which choice it made.

## Story 2: the filter that fell off

That was Meera's question, and the only confident wrong number on the semantic-layer side. The model chose the metric (revenue) and the financial year, and left out the segment filter for enterprise customers. The code did exactly what it was told. ₹2.69 crore instead of ₹92 lakh.

The metric's formula was perfect. The question was half-read.

## Story 3: the shop that became a customer type

"How much did store customers spend in December 2025?"

In this database, "store" is a sales channel: web, app or store. The model put it in the customer segment field instead, where the values are consumer, small business and enterprise. No customer is in a segment called store, so the query matched nothing and came back empty.

The right answer was ₹7.23 lakh. The person asking would have seen a blank.

## Story 4: capital W

"Web revenue by category in FY 2024-25."

The model filtered on channel = 'Web'. The data says 'web', lower case. To a database those are different words, so no rows came back. Six categories and ₹88.5 lakh of revenue, reported as nothing.

## Story 5: two numbers instead of one

"Revenue per buying customer in 2025."

The semantic layer had revenue, and it had buying customers, but not one divided by the other. So the model returned both side by side: ₹3.36 crore and 499 customers. The person wanted one number, about ₹67,415 each, and got homework.

## Stories 6 and 7: two honest refusals

"How many orders in 2025 had more than one line?" and "Revenue lost to discounts in 2025."

No metric in the layer counted either. The model chose nothing, and the layer refused to run. The correct answers were 3,204 orders and ₹20.7 lakh.

These count as failures in the score. They are also the best-behaved answers in this post. "I can't answer that" never ends up on a slide.

## Three kinds of wrong

{{drawing: aiw-kinds}}

Sort the seven and three kinds appear.

1. **It misread the question** (stories 1 and 2). The right metric, the wrong meaning: a quarter read differently, a filter dropped. These are the dangerous ones, because the number looks fine.
2. **It looked in the wrong place** (stories 3 and 4). The right idea, but a value in the wrong field, or spelled with the wrong capital. These come back empty, which looks like "nothing sold".
3. **It had nothing to answer with** (stories 5, 6 and 7). The metric simply wasn't defined. Sometimes it improvised with two numbers; twice it refused.

Notice that none of the seven is "the model can't do maths" or "the model made up a table". They are all about meaning and checking, and both are things ordinary code can help with.

## Five fixes

{{drawing: aiw-fixes}}

1. **Define the metric.** If people ask for revenue per customer, discount amount or orders with more than one line, define them once with an owner. That turns stories 5, 6 and 7 into answers. Keep a list of refused questions; it is your backlog.
2. **Match filter values without case, and check they exist.** Before the query runs, compare each filter value with the real values in that field, ignoring capitals. 'Web' becomes 'web'. "store" is not a segment, but it is a channel, so suggest that. Stories 3 and 4 disappear.
3. **Refuse or flag empty answers.** An empty result is news, not zero. Say "no rows matched channel = Web; the values are web, app and store" instead of showing a blank.
4. **Show the person how the question was read.** One line above the number: "revenue, FY 2024-25, all customers". Meera would have seen "all customers" and stopped. For story 1, "quarters of FY 2025-26, starting April" does the same job.
5. **Test with a question bank.** Keep the real questions people ask, each with a hand-checked answer, and run them after every change to the metrics, the glossary or the model. That is how we found all seven.

None of these needs a better model. Each is a metric definition, a few lines of plain code, or a list of questions you already have.

## What goes wrong when teams fix this

1. **Blaming the model and swapping it.** A new model misreads different questions. The missing metric is still missing.
2. **Fixing meaning in the prompt.** "Quarter means calendar quarter" in a prompt is a hint. A defined dimension with a clear name is a rule.
3. **Counting an empty answer as zero.** Two of the seven were empty answers that looked like a real "nothing".
4. **Watching only the accuracy score.** Refusals and silent wrong numbers both count as one miss, but only one of them reaches the board.
5. **No question bank before launch.** Then your first test is a director with a slide.

## Five questions to check your own chat-over-data tool

1. When it reads a question, does it show the person which metric, filters and dates it chose?
2. What does it show when a query returns no rows?
3. Are filter values checked against the real values before the query runs?
4. Where do refused questions go, and who turns them into metrics?
5. How many hand-checked questions run after each change, and when did they last run?

A wrong number is rarely the model being stupid; it is a meaning nobody wrote down, or a check nobody wrote.
