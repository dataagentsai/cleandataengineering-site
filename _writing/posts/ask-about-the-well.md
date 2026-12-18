---
title: The pipeline passed every test, then met a source that deletes quietly
date: 2026-12-18
subject: data
audience: builders
kind: explainer
draft: false
summary: A pipeline that works in testing can fail in production because of habits of the source system that nobody asked about. Three answers matter most: how rows change, which column says when a row changed, and what the business key is. Ask them before writing any code.
linkedin: Before you build a pipeline, ask the source three questions: how do rows change, which column says when, and what identifies a row? Skip them and the pipeline works in testing and fails in production. A small bite, with one picture.
deeper: /learn/data-systems/upstreams/
deeper_label: Upstreams: know your sources
---

An engineer asked to connect a town to a new well does not start by laying pipe. First come the questions. How much water does it give? When does it run low? Who owns it, and will they tell us before they dig a new one?

None of that is about the pipe. All of it decides whether the pipe will work.

A source system is a well. It was built to run a business, not to feed your data platform, and it has habits. Ask about them first.

{{drawing: well-three}}

## The three answers that matter most

1. **How do rows change?** Does the source update a row in place, add a new row, or delete the row altogether? A scheduled query that reads the table every night will never see a deleted row. It simply stops finding it. A reader of the database's change log will see the delete.
2. **Which column says when a row changed?** If there is a trustworthy "last modified" column, you can load only what changed. If there is not, you either reload everything each time or guess.
3. **What is the business key?** This is the value people use to name the thing, such as a dealer code or an order number. Without a key that stays stable, you cannot tell a changed row from a new one.

## Why these three

Almost every later choice leans on them. The load pattern, the cost of each run, how you keep history and how you find duplicates all follow from these answers.

They are also cheap to ask early and expensive to discover late. A question in week one costs a short conversation. The same gap found at go-live costs weeks and sometimes a wrong number in front of the board.

## Questions to check your own project

1. For your most important source, can you say in one sentence how a row is changed and deleted?
2. Can you name the column that tells you a row has changed? Has anyone checked that bulk fixes also update it?
3. Is there a business key that never gets reused?

If any answer is "I think so", go and ask the source owner today.
