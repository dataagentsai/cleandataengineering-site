---
title: A day in the life of one sales order: from checkout to the CFO's dashboard
date: 2026-12-05
subject: data
audience: leaders
kind: explainer
draft: false
summary: Follow one ₹2,499 order from the moment a customer taps Pay to the moment it appears in the CFO's revenue number the next morning. It passes through ten systems owned by three teams, and at each one there is a plain way for the number to go wrong. Most of the eleven hours in between is waiting, not working.
linkedin: Priya buys a pair of shoes in Pune at 9:14 p.m. Her ₹2,499 reaches the CFO's dashboard at 8:30 the next morning, after passing through ten systems and three teams. Press Play and watch it travel, with the one thing that can go wrong at every stop.
deeper: /learn/data-systems/
deeper_label: The whole data system, end to end
---

At 9:14 on a Tuesday night, Priya, sitting at home in Pune, buys a pair of running shoes for ₹2,499. At 8:30 the next morning, the CFO opens the revenue dashboard. Priya's ₹2,499 is in there, inside yesterday's total for Pune.

Between those two moments, that one order passes through ten systems, owned by three different teams. Each of them can lose it, count it twice, or deliver it late, and in most companies nobody is watching all ten.

Press Play and follow it. The times are an invented but typical example.

{{drawing: order-sim}}

## Three groups of systems

Ten stops sound like a lot. They fall into three groups, and each group has a different owner and a different job.

{{drawing: order-map}}

- **The shop's own systems** run the business: the checkout page, the order database and the payment gateway, which is the outside company that actually moves the money. They are built to be fast and correct for one customer at a time. They are not built to answer "how much did we sell in Pune yesterday?"
- **The data pipes** copy each change out of the shop's systems and clean it up. *Change capture* is the small service that notices every new or changed order and copies it out. *Landing*, *bronze*, *silver* and *gold* are the stages of cleaning: kept as it came, then cleaned, then shaped into the tables reports use. The post on [the bronze, silver and gold layers](/writing/medallion-done-right/) draws these as a kitchen.
- **The answer** is where a number gets its meaning. The *semantic layer* holds the one agreed definition of each number people quote, such as net revenue, so every dashboard uses the same rule. The dashboard is just the window onto it.

Most wrong numbers start at a hand-over between two of these groups. The product team changes a field name in checkout; the data team finds out when the pipe breaks. Finance changes the refund rule; the dashboard keeps using the old one.

## Where the eleven hours go

In our example, Priya's order takes about eleven hours to reach the CFO. It's tempting to think the systems are slow. They aren't.

{{drawing: order-clock}}

The order is in silver, cleaned and matched to Priya's customer record, about twenty minutes after she paid. Then it waits nearly four and a half hours for the nightly job that builds the daily sales table. After forty minutes of work, it waits again until the CFO opens the page.

So "can we have the numbers faster?" is really a question about how often the waiting steps run. Each choice has a price.

| How often the sales table is rebuilt | When Priya's order reaches the CFO | Running cost | Pick this when |
|---|---|---|---|
| Once a night | The next morning | Lowest | Decisions are made daily or weekly, as most finance decisions are |
| Every hour | Within about an hour | Higher: many more runs a day | Teams change prices, stock or campaigns during the day |
| Continuously | Within minutes | Highest, and more for the team to look after | Someone must act within minutes, such as stopping fraud |

The honest default for a CFO's revenue dashboard is once a night, with the time of the last refresh shown on the page. Pay for faster only where someone will act faster.

## Three ways an order goes wrong

Press Step in the simulation and read the pink box at each stop. Nearly every problem there is one of three kinds.

{{drawing: order-checks}}

1. **Counted twice.** Priya taps Pay twice on a slow network, or the payment company sends its message twice. Unless something removes the duplicate, ₹2,499 becomes ₹4,998. The check: no order number may appear twice in the final table.
2. **Never arrives.** The change-capture service stops quietly, or a file can't be read because a field was renamed. The shop keeps selling, and the dashboard shows a quiet night. The check: the number of orders in the shop's database matches the number in the final table, every day.
3. **Arrives late.** The nightly job fails at 2 a.m. and nobody is told. The CFO reads Monday's number on Wednesday and doesn't know it. The check: a "data as of" time on the dashboard, and an alert to a named person when it is late.

None of these needs a new tool. Each needs someone whose job it is to own the check.

## What leaders get wrong

1. **Nobody owns the whole journey.** The product team owns checkout, the data team owns the pipes, finance owns the definition. When the number is wrong, each team checks its own part and finds nothing.
2. **Asking for real time by default.** Continuous updates cost more to run and to look after. If the decision is made at the Monday meeting, a nightly refresh is enough.
3. **No "data as of" on the dashboard.** Without it, a stale number looks exactly like a fresh one.
4. **Two definitions of revenue.** If finance and sales calculate revenue differently, the pipes can be perfect and the meeting will still argue. Agree one definition, write it down, and put it in the semantic layer.
5. **Checking totals only by eye.** A missing night or a doubled day can look plausible. Daily automatic comparisons with the shop's own systems catch what eyes miss.

## Five questions to check your own numbers

1. Could someone in your team draw this journey for your company's orders, with the real systems and owners?
2. Who is told, and how fast, if last night's job fails?
3. Does every finance dashboard show when its data was last refreshed?
4. Is there one written definition of revenue that every dashboard uses?
5. Does anyone compare the order count in the shop with the order count in the dashboard every day?

Every number on the CFO's screen took a journey like Priya's; the question is whether anyone was watching it on the way.
