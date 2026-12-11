"""Module N1: How data systems evolved (newcomer). Content only; _modules/build.py renders it.

Concept module, no labs (LAB_STYLE "none"): the practice is scenarios ("which system?"), a quiz and a capstone.
Dates are given as eras, never exact years, so nothing here can be wrong by a year.
Module N2 (the lakehouse end to end) follows it and takes sources, ingest, bronze, silver, gold and serving one by one.
"""

SLUG = "how-data-systems-evolved"
TITLE = "How data systems evolved"
LEVEL = "Newcomer"
HOURS = "about 2 hours"
SUMMARY = ("Start here. Why data needs its own system, how the shop's till (OLTP) differs from the owner's questions (OLAP), "
           "and how data warehouses, the big data lake, cloud warehouses and the lakehouse each fixed the last one's problem. "
           "No coding and nothing to install.")
FOR_WHOM = ("You're curious about data engineering, studying, or moving in from another job. You don't need to know SQL or Python. "
            "You need to read, and to think about a shop.")
OUTCOMES = [
    "Explain what a data engineer does, using a kitchen as the picture",
    "Tell an OLTP system from an OLAP system, and say why one can't do the other's job well",
    "Describe the data warehouse, the big data lake, the cloud warehouse and the lakehouse: what each fixed and what it left behind",
    "Say why this training focuses on the lakehouse, and name its six steps from source to serving",
    "Pick the right kind of system for a real situation and give a reason",
]
OVERVIEW_DRAWING = "evolution"
ROUTE_BLURB = ("Seven short lessons, each with a picture and a check yourself, three places to explore, four \"which system?\" situations, a quiz "
               "and a one-page capstone. Nothing to install and no code.")
LAB_STYLE = "none"
LABS = []
CAPSTONE_TITLE = "Explain it to a friend on one page"
CAPSTONE_MINS = 30
SCEN_TITLE = "Four \"which system?\" situations"
SCEN_LEDE = "Write your answer first, then open the strong answer. There is often more than one good choice: the reason matters more than the label."
SIM_TITLE = "Explore: see it for yourself"
SIM_EYEBROW = "Explore"
SIM_LEDE = "Three pages on this site go deeper into ideas from this module. Open each one and do the one small task."

LESSONS = [
    ("what-a-data-engineer-does", "What a data engineer does", 7, r"""
Every company runs on decisions: what to stock, whom to hire, where to open next. Decisions need numbers, and the numbers are scattered across apps, spreadsheets and systems. **A data engineer builds and runs the kitchen that turns scattered data into numbers people can trust.**

{{drawing: kitchen}}

## The kitchen in one minute

- **Deliveries arrive** (files and feeds from the shop's till, apps and websites).
- **The store room keeps everything as it came**, so you can always start again.
- **The prep counter cleans and checks** each ingredient.
- **The dish is cooked for one use**: a table ready for one kind of question.
- **The menu gives one name to each dish**, so everyone means the same thing by "revenue".

This module is about the **building the kitchen sits in**: what kinds of data system exist, and why. The next module walks through the kitchen room by room.

## A small running example

Throughout, picture a coffee shop with a till, a website and a loyalty app. Every sale is one **order**: who, what, how many, when. The owner wants to know "which products sell best, and are we growing?" Getting that answer reliably is the whole job.

## Check yourself

1. In one sentence, what does a data engineer do?
   *Builds and runs the system that turns scattered data into numbers people can trust.*
2. Why does the store room keep everything exactly as it came?
   *So that if a rule was wrong, you can fix it and start again from the original.*
3. What question is the coffee-shop owner trying to answer?
   *Which products sell best, and whether the shop is growing.*
"""),
    ("oltp", "OLTP: the systems that run the business", 8, r"""
When a customer pays at the till, a program records **one order**: it checks the stock, takes the payment, saves one row. A second later it records another. This is an **OLTP** system: *online transaction processing*.

## What it's built for

| Feature | Meaning |
|---|---|
| **Many tiny jobs** | Thousands of small reads and writes per second: one order, one booking, one payment |
| **Transactions** | A group of steps that **all** succeed or **all** fail. Charge the card *and* save the order, never just one |
| **Always right, right now** | You must not sell the last bag of beans twice |
| **Fast for one record** | "Show me order 1042" returns in milliseconds |
| **Row-based storage** | Everything about one order sits together on disk, so one record is quick to find and change |

## Where you meet it

The database behind a shop's till, a bank's accounts, a hotel's bookings, an airline's seats, a website's user logins. Common examples are PostgreSQL, MySQL, Oracle and SQL Server.

## What it's **not** built for

Imagine asking the till's database: *"What was our revenue by product for every day of the last three years?"* That reads **millions** of rows to answer one question. The system was designed for a different job, and it will answer slowly while slowing the till down too. That's the problem the next lesson solves.

## Check yourself

1. Why must a payment and its order be saved together or not at all?
   *If only one happened you'd have money without an order, or an order without money. A transaction makes it all-or-nothing.*
2. Name two kinds of systems that are OLTP.
   *Any two: a shop's till, a bank, a booking system, a website's logins.*
3. Why is OLTP good at "show me order 1042"?
   *Everything about one order is stored together and indexed, so one record is found in milliseconds.*
"""),
    ("olap", "OLAP: asking questions about the past", 8, r"""
The owner doesn't want one order. She wants *"revenue by product, by month, for three years."* That is an **OLAP** question: *online analytical processing*.

## What it's built for

| Feature | Meaning |
|---|---|
| **Few, big questions** | A handful of queries, each reading **millions** of rows |
| **Totals, averages, trends** | Sum, count, compare, group by month |
| **Mostly reading** | Data is added in batches; individual rows are rarely changed |
| **History kept** | Last year's orders are still there |
| **Column-based storage** | Each column is stored together, so a query reading only `quantity` and `date` skips everything else |

## Why columns matter

An order has ten fields, but "total quantity per month" needs only two. In **row storage** the computer reads all ten for every row. In **column storage** it reads just the two columns it needs, and a column of similar values **compresses** very well. That can make the question tens of times faster and cheaper.

Open [Row vs column storage](/learn/row-vs-column-storage/) for a picture of the difference.

## The two worlds side by side

| | OLTP (runs the shop) | OLAP (studies the shop) |
|---|---|---|
| Typical question | "Save this order" | "Revenue by product by month" |
| Rows touched | A few | Millions |
| Speed that matters | Milliseconds per action | Minutes for a huge question |
| Storage | By row | By column |
| Data | Right now | Years of history |

## Check yourself

1. "Revenue by month for three years" is OLTP or OLAP?
   *OLAP: it reads millions of rows and totals them.*
2. Why does column storage help when a query needs only two of ten fields?
   *It reads just those two columns and skips the rest, and similar values compress well.*
3. Which one keeps years of history?
   *OLAP.*
"""),
    ("why-not-report-from-oltp", "Why you can't just report from the till", 7, r"""
A shop owner might think: "The data is already in the till's database. Why not just run my reports there?" There are four good reasons not to.

{{drawing: oltp-olap}}

## Four reasons

1. **It slows the business down.** A heavy report reads millions of rows while customers are waiting at the till.
2. **It has no history.** The till's database holds today's truth. When a customer changes address or a price changes, the old value is gone, so you can't answer "what did we charge last March?"
3. **The data is split across systems.** The till, the website and the loyalty app each have their own database. A question like "which loyalty members buy the most online?" needs all three.
4. **It's messy and cryptic.** Field names such as `cst_fl_3`, duplicate records and half-finished orders make a report hard to trust.

## So we make a separate place

The answer is a second system built for questions: data is **copied out** of the OLTP systems, **combined**, **cleaned** and **kept with history**. This is what a **data platform** is, and building and running it is the job of a data engineer.

> Rule of thumb: **OLTP runs the business, OLAP understands it, and a data engineer keeps the second one honest and up to date.**

The rest of this module is the history of how that second system has been built, and why each version replaced the last.

## Check yourself

1. Name two reasons not to run big reports on the till's database.
   *Any two: it slows the till, there's no history, data is split across systems, or the data is messy.*
2. A price changed in March. Why can't the till answer "what did we charge last February?"
   *OLTP keeps only the current value, so the old price is gone.*
3. In one phrase, what is a data platform?
   *A second system, built for questions, fed by copying and cleaning data out of the OLTP systems.*
"""),
    ("warehouse-and-big-data", "The data warehouse, then big data", 9, r"""
## First answer: the data warehouse (1990s)

A **data warehouse** is a database built for questions, and it was the first answer to the problem in the last lesson. The idea:

1. **Extract** data from each OLTP system.
2. **Transform** it: clean it, match customers across systems, give things one meaning.
3. **Load** it into the warehouse in a fixed, tidy shape, often a **star schema**: a central table of facts (orders) surrounded by small tables of descriptions (products, customers, dates).

This is **ETL**. Two famous authors gave the idea its shape: one argued for a single company-wide warehouse; the other for building it as a set of business-focused star schemas. Both are still taught today.

| Strength | Weakness |
|---|---|
| Clean, trusted, fast reports | **Rigid:** you decide the shape before you load, and changing it is slow |
| One agreed meaning for every number | **Expensive:** specialised machines you buy for peak load |
| Great for finance and management reports | **Tables only:** no room for logs, images or sensor streams |

## Next: the big data era (2000s to 2010s)

Websites, phones and sensors began producing data too large and too varied for a warehouse: **clicks, logs, photos, text.** Web companies built new ways to store and process it on **many cheap computers working together**: a distributed file system and a processing method, with **Hadoop** the best known open-source version.

The new idea was the **data lake**: a huge, cheap store where you **drop everything in its raw form** and decide the shape **later**, when you read it ("schema on read").

| Strength | Weakness |
|---|---|
| Cheap, huge and flexible: any kind of file | **No guarantees:** two jobs writing at once can corrupt a file; a failed job leaves half-written data |
| Good for data science on raw data | **No easy updates or deletes**, which privacy law now demands |
| Keeps everything | **The data swamp:** nobody knows what's in it, who owns it, or whether to trust it |
| | Slow for SQL; analysts went back to the warehouse |

So many companies ended up running **both**: a lake for raw data and a warehouse for trusted reports, with copying between them. Two systems, two bills, two sets of rules.

## Check yourself

1. What does ETL stand for, and what is its idea?
   *Extract, Transform, Load: take data out, clean and reshape it, then load it into the warehouse in a fixed shape.*
2. What was the big data lake's main promise, and its main problem?
   *Cheap storage for any raw data, decided later; but no guarantees and it often became a swamp.*
3. Why did many companies end up with both a lake and a warehouse?
   *The lake held raw data cheaply but wasn't trustworthy, and the warehouse was trusted but couldn't hold everything.*
"""),
    ("modern-warehouse-and-lakehouse", "Cloud warehouses, then the lakehouse", 10, r"""
## Cloud warehouses (2010s)

Cloud companies rebuilt the warehouse. Products such as **Redshift, BigQuery and Snowflake** let you **rent** a warehouse instead of buying one, and the big change was **separating storage from compute**:

- **Storage** (the data) is cheap and always there.
- **Compute** (the machines that answer questions) is switched on when needed and billed by use.

That fixed the old warehouse's cost and scaling problems: no huge purchase, and you could add power for month-end and turn it off after. Reports were fast and easy for analysts who know SQL.

What it left behind: the data usually sits in the vendor's own format; streaming and machine learning are less natural; and a separate lake often still holds the raw files.

## The lakehouse (2019 onward)

The **lakehouse** asks: *what if the lake's cheap, open storage could behave like a warehouse?* The key idea is an **open table format** such as **Delta Lake** or **Apache Iceberg**. It adds a small **log** on top of ordinary files that records every change. That log gives the lake what it was missing:

| Added to the lake | What it means for you |
|---|---|
| **Transactions (ACID)** | A job either fully succeeds or leaves nothing behind. Two jobs can't corrupt each other |
| **Updates and deletes** | You can correct a row or erase a person's data |
| **History and time travel** | You can ask "what did this table look like yesterday?" |
| **Schema checks** | Bad data is refused at the door instead of silently written |
| **SQL speed** | Layout tricks and caching make SQL fast enough for dashboards |

**One copy of the data** then serves SQL reports, streaming and machine learning, and the files stay in an **open format** you can read with many tools.

{{drawing: evolution}}

> Read more: [Delta vs Iceberg](/learn/delta-vs-iceberg/), [How Delta works](/learn/how-delta-works/) and [Redshift vs lakehouse](/learn/redshift-vs-lakehouse/).

## Check yourself

1. What was the big change in cloud warehouses?
   *Storage and compute were separated, so you rent power only when you need it.*
2. What does an open table format add to plain lake files?
   *A change log that gives transactions, updates and deletes, history and schema checks.*
3. Why is "one copy of the data" valuable?
   *SQL, streaming and machine learning all use the same data, so there's no copying and no disagreement.*
"""),
    ("which-one-and-why-lakehouse", "Which one, when, and why we focus on the lakehouse", 9, r"""
## The four side by side

| | Data warehouse | Big data lake | Cloud warehouse | Lakehouse |
|---|---|---|---|---|
| **Era** | 1990s | 2000s to 2010s | 2010s | 2019 onward |
| **Data it holds** | Tables | Any files | Mostly tables | Tables **and** any files |
| **Shape decided** | Before loading | When reading | Before loading | Both: raw first, shaped later |
| **Trust** (transactions, history) | High | Low | High | High |
| **SQL reports** | Excellent | Weak | Excellent | Very good |
| **Streaming and ML** | Poor | Good | Fair | Good |
| **Data format** | Vendor's | Open files | Vendor's | Open tables |
| **Cost shape** | Buy for peak | Cheap storage | Pay for use | Pay for use |
| **Main risk** | Rigid and costly | The swamp | Lock-in, extra copies | Needs discipline on layout and cost |

## There is no single winner

- A small company that only needs SQL reports from a few systems may be perfectly happy with a **cloud warehouse**.
- A company with a lot of raw files and ML may want a **lakehouse**.
- Many large companies run more than one. The right answer depends on the requirements, which is exactly what the senior module [Design and cost a data platform](/learn/modules/platform-design-cost/) teaches.

## Why this training focuses on the lakehouse

1. **It covers the most ground.** SQL reports, streaming and machine learning all live on one copy of the data.
2. **It contains the earlier ideas.** A lakehouse still has a warehouse's trusted tables and a lake's raw files.
3. **Its skills transfer.** The layers, quality checks and safe reruns you learn apply on any platform.
4. **It's where the jobs are** for engineers who work in Spark and SQL, and it's free to practise on.

## The six steps we'll follow

{{drawing: lakehouse-flow}}

**Sources → ingest and land → bronze → silver → gold → serving.** Bronze, silver and gold are three named layers, the **medallion** pattern: raw, then clean, then ready. The next module takes each step in turn, following one coffee-shop order from the till to a dashboard.

## Check yourself

1. Which of the four keeps data in an open format and also gives transactions and history?
   *The lakehouse.*
2. Is the lakehouse always the right choice?
   *No. A small team that only needs SQL reports may be better off with a cloud warehouse. It depends on the requirements.*
3. Name the six steps we follow in the lakehouse.
   *Sources, ingest and land, bronze, silver, gold, serving.*
"""),
]

SIMULATIONS = [
    ("/learn/row-vs-column-storage/", "Row vs column storage",
     "Find the part that shows which fields a query has to read. For \"total quantity per month\", count how many fields a row store reads for each order and how many a column store reads."),
    ("/learn/medallion-architecture/", "The medallion architecture",
     "Look at the three layers. In one sentence each, say what you would find in bronze, silver and gold for the coffee shop's orders."),
    ("/learn/redshift-vs-lakehouse/", "Redshift vs lakehouse",
     "Find one reason to choose each. Which one would you pick for a company that has a lot of raw sensor files, and which for one that only needs SQL reports?"),
]

SCENARIOS = [
    ("which-system-1", "Which system? A busy online shop",
     "An online shop takes 40 orders a second. The owner wants (a) every order saved safely the moment it's placed, and (b) a weekly report of revenue by product over the last two years.",
     ["Which of (a) and (b) is OLTP, and which is OLAP?", "Why shouldn't (b) run on the same database as (a)?", "What would you build so that (b) works?"],
     """**(a) is OLTP** (many small, safe writes, right now). **(b) is OLAP** (one big question over two years of history).

**Why not the same database:** the weekly report reads millions of rows and would slow the shop at the very moment customers are paying, and the shop's database may not even keep the old prices.

**Build:** a separate analytical system. Copy orders out of the shop's database on a schedule, clean them, keep the history, and run reports there."""),
    ("which-system-2", "Which system? Lots of raw files",
     "A delivery company collects GPS pings from 5,000 vans, 20 million a day, as raw files. The data science team wants to train a model on them, and finance wants a monthly fuel-cost report from the same data.",
     ["Why would a traditional data warehouse struggle here?", "Why would a plain data lake also have problems?", "What do the lakehouse's open tables add?"],
     """**Warehouse:** it expects tidy tables decided up front, and raw files at this volume are costly there; data science wants the raw files too.

**Plain lake:** cheap and flexible, but finance needs numbers that are **correct and repeatable**. Without transactions and history, a half-failed job could silently corrupt the monthly report.

**Lakehouse:** the same cheap files, plus transactions, history and schema checks, so **data science and finance can use one copy**: the model reads raw pings, and the fuel report reads a clean, checked table."""),
    ("which-system-3", "Which system? Small team, SQL reports only",
     "A five-person accounting firm has three systems (invoicing, payroll, banking) and wants clear monthly dashboards. One person looks after IT, part time. There's no streaming and no machine learning.",
     ["Is a lakehouse automatically the right answer?", "What matters most for this team?", "What would you want to know before deciding?"],
     """**Not automatically.** The lakehouse covers the most ground, but this firm doesn't need the extra range.

**What matters most:** low day-to-day effort, predictable cost and SQL that analysts already know. A **cloud warehouse**, or even a modest database, may serve them better.

**Ask first:** how much data (probably small), how fast it grows, how predictable the monthly bill must be, and what skills the one IT person has. This is the requirements-first habit taught in the senior module."""),
    ("which-system-4", "Which system? The swamp",
     "A company has a data lake with 4 years of files. Nobody knows which folders are current. Two analysts got different revenue figures from it last week. A privacy request arrives: one customer asks to have their data erased.",
     ["Name two problems this shows about a plain data lake.", "Which lakehouse features address each?", "What step would you take first?"],
     """**Problems:** it's a swamp (nobody knows what's current or who owns it), the numbers disagree (no single trusted layer), and **erasing one person's data** from raw files is hard because files can't easily be edited.

**Lakehouse features:** open tables with **updates and deletes** make the erase possible; **history and schema checks** make changes visible; and the **bronze, silver, gold layers** give analysts one trusted place to read.

**First step:** find out what's there and who owns it (a catalogue), then pick the one most-used dataset and rebuild it as a table with a clear owner, before touching the rest."""),
]

QUIZ = [
    ("Saving one order when a customer pays is…", ["OLTP", "OLAP", "A data lake"], 0,
     "Many small, safe writes right now: OLTP."),
    ("\"Revenue by product by month over three years\" is…", ["OLTP", "OLAP", "ETL"], 1,
     "A big question over history is OLAP."),
    ("Why does column storage help analytics?", ["It stores more rows per page", "A query reads only the columns it needs", "It deletes old data"], 1,
     "Reading two of ten fields means skipping the rest, and similar values compress well."),
    ("Which is a reason not to report straight from the till's database?", ["It slows the till and keeps no history", "It's too small", "It can't store numbers"], 0,
     "Heavy reports compete with customers, and OLTP holds only the current values."),
    ("ETL stands for…", ["Extract, Transform, Load", "Edit, Test, Launch", "Export, Translate, Link"], 0,
     "Take data out, clean and reshape it, load it in."),
    ("The big data lake's main weakness was…", ["It was expensive", "No guarantees, so it often became a swamp", "It couldn't store files"], 1,
     "Cheap and flexible, but without transactions or ownership it got messy."),
    ("What did cloud warehouses change?", ["They removed SQL", "They separated storage from compute", "They stored only images"], 1,
     "You rent compute when you need it, and storage stays cheap."),
    ("What does an open table format like Delta add to plain files?", ["A change log giving transactions, history and updates", "Faster hardware", "A new programming language"], 0,
     "The log is what turns a lake into a lakehouse."),
    ("Which system suits a small firm that only needs SQL reports and has one part-time IT person?", ["Always a lakehouse", "Possibly a cloud warehouse: it depends on requirements", "A data lake with no tables"], 1,
     "Lakehouse is not automatically right; low effort may matter more."),
    ("The six steps of the lakehouse we follow are…", ["Sources, ingest and land, bronze, silver, gold, serving", "Gold, silver, bronze, sources, serving, ingest", "Land, report, sources, clean, bronze, gold"], 0,
     "From source to serving, with raw first, then clean, then ready."),
]

CAPSTONE = r"""
A friend who runs a small online shop asks you: *"I keep hearing about data warehouses, lakes and lakehouses. What are they, and which one do I need?"*

Write **one page** (about 300 words) in plain words, with these parts:

1. **The problem in one sentence:** why the shop's own database isn't enough for reports.
2. **A four-row table:** warehouse, lake, cloud warehouse, lakehouse. For each: the problem it solved and the problem it left. Use your own words.
3. **A recommendation for your friend's shop,** with two questions you would ask before being sure (for example: how much data, and does the shop need streaming or machine learning?).
4. **One thing you're still unsure about.** Honest gaps are a good sign.

**Done when:** a person who has never heard of OLTP or OLAP could read it and explain it to someone else. Then continue to the next module on the roadmap: it takes you through the lakehouse step by step, from source to dashboard.
"""

ROUTE = [("lesson", "what-a-data-engineer-does"), ("lesson", "oltp"), ("lesson", "olap"),
         ("lesson", "why-not-report-from-oltp"), ("lesson", "warehouse-and-big-data"),
         ("lesson", "modern-warehouse-and-lakehouse"), ("lesson", "which-one-and-why-lakehouse"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
