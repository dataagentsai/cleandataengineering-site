---
title: A receipt, four sticky notes and a star: gold modelling in two minutes
date: 2026-12-18
subject: data
audience: builders
kind: explainer
draft: false
summary: A shop receipt line is a fact, because it happened and has numbers. The shop, the product, the day and the customer are dimensions, because they describe it. Put the fact in the middle and the dimensions around it and you have a star schema. Start by writing the grain in one sentence.
linkedin: A receipt line (2 tyres, Rs 9,000) is a fact. The shop, the tyre type, the day and the customer are dimensions. That is a star schema in one picture, and the first decision is one sentence: what does one row mean?
deeper: /learn/gold-data-modelling/
deeper_label: Gold data modelling
---

Take a shop receipt. One line says: 2 tyres, ₹9,000.

That line is a **fact**. It happened, and it has numbers you can add up: a quantity and a value.

Around it sit the things that describe it: which shop, which kind of tyre, which day, which customer. Those are **dimensions**. They do not happen. They describe what happened, and you slice the numbers by them: sales by region, by month.

{{drawing: receipt-star}}

## Why this shape

Almost every business question has the same form: a number, cut by some descriptions, over time. A star answers it with one join for each description. People find it easy to read, and AI tools do too.

The same dimension can serve many facts. Sales and deliveries can then be compared on one shared list of dealers.

## The first decision: the grain

Before any column, write one sentence that says what a single row of the fact means. For example, "one row per order line".

That sentence is called the grain. If you cannot say it in one sentence, the table is trying to be two tables, and totals will double count sooner or later.

## Questions to check your own model

1. Can you say the grain of each fact table in one sentence?
2. Is there one fact table for each thing the business does, such as taking an order or making a delivery?
3. Do your dimensions have their own meaningless keys, instead of reusing the source system's codes?

If the first answer is no, stop and write the sentence before adding another column.
