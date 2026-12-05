---
title: Why data projects fail in month 3, and the discovery that prevents it
date: 2026-12-05
subject: data
audience: leaders
kind: field-note
draft: false
summary: Many data projects look healthy for two months. In month 3 the first real data arrives, and three things surface together: sources that behave differently from what anyone thought, two definitions of the same number, and an owner nobody asked. All three are cheap to find in a short discovery and expensive to find later. This post tells one such story and lists the discovery questions that would have caught it.
linkedin: Month 1, the mock-ups were loved. Month 2, every demo was green. Month 3, the new dashboard showed ₹3.1 crore more revenue than finance, and nobody could say why. The questions that would have caught it in week one.
deeper: /learn/technical-anchor/discovery/
deeper_label: Discovery: the technical anchor's first weeks
---

Neha runs analytics for a retail chain. Her new sales platform had a budget, a team and a date. In month 1 the steering committee saw the dashboard mock-ups and loved them. In month 2 every demo was green.

In month 3 the first full month of real data loaded. The new dashboard said October revenue was ₹3.1 crore higher than finance's report. Nobody could explain the gap. For three weeks the project stopped building and started arguing.

Neha's project is a composite story, and the numbers in it are story numbers. But the shape is one we see again and again: the problems were there in week one. Nobody went looking for them.

## Why month 3

{{drawing: fm3-iceberg}}

Months 1 and 2 are spent on things that sail on the surface: requirements, mock-ups, pipelines run on test data. Test data is made by people who already know the rules, so it never contains the surprises.

Month 3 is usually when real data meets real users. Three problems tend to surface together, and each one was under the water from the start.

## Problem 1: the sources were not what anyone thought

The order system's documentation said every row had an `updated_at` column, the time the row last changed. So the team built a nightly load that picked up only the rows whose `updated_at` had moved. It ran green every night.

{{drawing: fm3-missed}}

Then the real data showed two gaps. Some changes were made by a bulk-update script that never touched `updated_at`, so they were silently missed. And cancelled orders were **hard-deleted**, removed outright with no flag left behind. A load that asks "what changed?" can't find a row that no longer exists, so cancelled orders kept counting as revenue.

Neither gap was a bug in the pipeline. Both were habits of the source that nobody had asked about. In discovery, three questions catch them:

1. Is there a column that reliably says when each row last changed, and is it set by the database on every change, including bulk fixes and scripts?
2. Which of these happen: inserts only, updates, hard deletes, soft deletes?
3. Can we profile a copy of real production data, masked if it holds personal data?

The site's [upstreams guide](/learn/data-systems/upstreams/) has the full list, each question with what breaks in production if nobody asks it.

## Problem 2: two definitions of revenue

The missed deletes explained only a small part of the ₹3.1 crore gap. Most of it wasn't a data error at all.

{{drawing: fm3-two-revenues}}

The sales team counted revenue by **order date**, before returns. Finance counted it by **posting date**, the date an entry lands in the accounts, after returns. Both are reasonable. Both had been used for years, in different meetings. The requirements just said "revenue", and everyone read it their own way.

The discovery fix is small and dull, which is why it gets skipped: write down the top five definitions (revenue, active customer and so on) and have each one signed by the person who owns it. Then ask the question that settles every argument later: *which report do users trust today?* On go-live day they will compare your numbers with it, so reconcile against it before go-live, and explain every difference.

## Problem 3: the owner nobody asked

The third problem arrived in the last week of the month. The order system's database team switched off the platform's access. The nightly extract had run during their month-end close and slowed the finance system. Nobody on the project had ever spoken to them. They weren't in the weekly meeting, so they weren't on anyone's list.

Every source has a business owner and a technical owner, and both can stop a project. Discovery asks who they are, how much load their system can take and when, and who will tell the project before the next release renames a column. The discovery guide puts it as a belief to test: *nobody outside the room can block it.* The cheapest test is a meeting with security, operations and every source owner during discovery, not at go-live.

## Found early, found late

The same mistake costs very different amounts depending on when it is found.

{{drawing: fm3-cost}}

A wrong definition of revenue costs an hour to fix in discovery, a week in testing, and the business's trust after go-live. A source that can't provide deletes is a design choice in discovery and a crisis in production. That is the whole case for discovery: it is the cheapest place in the project to be wrong.

## The discovery that prevents it

Discovery is the short stage between "here is a requirement" and "let's build it". Its job is not to fill in a document. Its job is to find out, cheaply and early, whether the project can work.

{{drawing: fm3-three-weeks}}

For a medium-sized project, three weeks is a sensible timebox:

- **Week 1:** request all access on day one, pull and profile real data from every source, and meet every owner.
- **Week 2:** build a thin slice, one table pushed through every layer to one report in a production-like environment, and test the riskiest beliefs.
- **Week 3:** re-estimate from the thin slice's real pace, get the definitions signed, review, and decide: go, go with changes, or stop.

Before each test, write the **kill line**: the result that would change the plan. Without it, every result gets explained away.

## What would have caught each problem

| What broke in month 3 | The belief nobody tested | The cheapest test in discovery |
|---|---|---|
| Missed updates and deletes | The data is good enough | Profile real data; ask who sets the change column and how deletes happen |
| A ₹3.1 crore gap | Everyone means the same thing | Top five definitions, each signed by its owner; reconcile with the trusted report |
| Access switched off | Nobody outside the room can block it | Meet every source owner; agree an extract window and a load budget |

**Verdict:** none of these needed a better engineer or a better tool. They needed three weeks of asking, before the build started.

## What goes wrong in discovery itself

1. **Discovery as paperwork.** A thick document of filled-in templates, written without touching real data. It looks finished and proves nothing.
2. **The rough estimate becomes the promise.** The early guess is quoted as the budget, and discovery is expected to confirm it rather than correct it.
3. **Hand-made test data only.** It never contains the edge cases that break production.
4. **Operations and security met at go-live.** They raise needs that should have shaped the design months earlier.
5. **Saying yes to keep the peace.** Discovery is where "no" and "not like this" are cheapest. Hiding them moves the failure to the expensive end.

## Five questions to check your own project

1. Has anyone profiled real data from every source, and shown the profile to the business owner?
2. Do you know, for each big table, how rows change and how deletes reach you?
3. Are your top five definitions written down and signed, by name?
4. Which report do users trust today, and have you reconciled against it?
5. Can you name every person outside the weekly meeting who could stop go-live?

If any answer is "not yet", you are still in time; month 3 hasn't happened to you.
