---
title: Nobody was wrong and the project still failed: the gap between teams
date: 2026-12-18
subject: data
audience: leaders
kind: field-note
draft: false
summary: Data projects rarely fail inside a team. They fail in the hand-offs between teams, where nobody owns the question of whether the whole thing works end to end. One person, the technical anchor, can own that question.
linkedin: Data projects rarely fail inside a team. They fail in the seams: a revenue definition nobody signed, a source that deletes quietly, a firewall rule requested too late. Someone has to own the seams.
deeper: /learn/technical-anchor/
deeper_label: The technical anchor
---

Look at how data projects actually go wrong. It is rarely because a developer could not write the code.

It is usually something between teams. A definition of revenue that nobody signed. A source that deletes records without telling anyone. A firewall rule requested too late. Tests written after the build. An operations team that first met the pipeline on go-live night.

Each team did its own part well. Nobody owned the seams.

{{drawing: seams}}

## One person for one question

On a healthy project, one person holds one question: will this work, from end to end, for everyone who depends on it?

We call that person the **technical anchor**. The title may be tech lead or delivery architect. The habit matters more than the title. An anchor still writes code, but their best work is often a question asked in week one, a decision written down, or an access request sent early.

## What this looks like in practice

- A written list of what is in scope and what is not, signed by the people who will argue later.
- A decision log: the options, the choice, the reason and who signed.
- Every requirement turned into a check the data can be tested against.
- A cut-over rehearsed before the real night.

## Questions to check your own project

1. If a hand-off between two teams breaks next month, who notices first?
2. Is there a signed definition for each number the board will see?
3. Has operations seen the pipeline before go-live night?

If you cannot name who owns the answer, you have found a seam.
