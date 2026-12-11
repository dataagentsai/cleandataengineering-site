"""Module: Data engineering from zero (newcomer). Content only; _modules/build.py renders it.

Labs run SQL in the learner's browser with DuckDB-WASM: no sign-up, no install, nothing sent anywhere.
Each task is checked by running its solution on the same data (modes: value, set, ordered, count) or,
for tasks that create tables, by a check query with a fixed expected answer (mode "after").
Validate every solution with: python3 _modules/check_from_zero.py
"""

SLUG = "from-zero"
TITLE = "Data engineering from zero"
LEVEL = "Newcomer"
HOURS = "about 4 hours"
SUMMARY = ("What data engineers actually do, and your first real taste of it: ask questions of tables with SQL, find the mess "
           "in real-looking data, and build a tiny pipeline from raw files to a revenue report. Everything runs in your browser.")
FOR_WHOM = ("You're curious about data engineering, studying, or moving in from another job. You don't need to know SQL or "
            "Python yet. You need a laptop and a browser, and nothing to install or sign up for.")
OUTCOMES = [
    "Explain what a data engineer does, using a kitchen as the picture",
    "Read and write simple SQL: filter, sort, count, group and join",
    "Spot the five common kinds of messy data, and say why you don't just delete them",
    "Explain raw, clean and ready (bronze, silver, gold) in plain words",
    "Build a tiny pipeline that turns two raw files into a correct revenue report",
]
OVERVIEW_DRAWING = "kitchen"
ROUTE_BLURB = ("Six short lessons, four practicals that run right here in your browser, two simulations, two situations to "
               "reason through, a quiz and a small capstone.")
LAB_STYLE = "browser"
CAPSTONE_TITLE = "Answer the shop owner's three questions"

LESSONS = [
    ("what-data-engineers-do", "What a data engineer does", 7, r"""
Every company runs on decisions: what to stock, whom to hire, where to open next. Decisions need numbers, and the numbers come from data scattered across apps, spreadsheets and systems. **A data engineer builds and runs the kitchen that turns that scattered data into numbers people can trust.**

{{drawing: kitchen}}

## The kitchen, room by room

- **Deliveries arrive** (files and feeds from apps, shops, websites). You don't refuse a delivery because one box is damaged.
- **The store room keeps everything as it came.** If a recipe goes wrong, you can start again.
- **The prep counter cleans and checks** each ingredient: wash it, throw out what's spoiled, label it.
- **The dish is shaped for the person eating it**: a sales report, a dashboard, an answer.
- **The menu names each dish once**, so "revenue" means the same thing to everyone.

## The four parts of the job

| Part | In plain words |
|---|---|
| Get data in | Copy it from where it lives, on time, without losing or doubling anything |
| Make it right | Fix types, remove duplicates, catch impossible values, and keep a note of what was wrong |
| Make it easy to use | Shape tables so people can answer questions quickly and get the same answer |
| Keep it running | Run it every day, notice when something breaks, and fix it before anyone is misled |

## Who you work with

Analysts and business people *use* the numbers. Software engineers *build the apps* the data comes from. Data scientists and AI engineers *build models* on top of your tables. You sit in the middle, and everyone depends on your tables being right.

## Check yourself

1. In the kitchen picture, which room keeps everything exactly as it arrived?
   *The store room. In data engineering it's called bronze, or raw.*
2. Name the four parts of the job.
   *Get data in, make it right, make it easy to use, keep it running.*
3. Why does the menu matter?
   *So everyone uses one definition for each number, like "revenue".*
"""),
    ("tables-and-files", "Tables, files and where data lives", 7, r"""
Almost all the data you'll touch ends up as a **table**: rows and columns, like a spreadsheet with rules.

## Rows, columns and keys

In our coffee shop, the `orders` table has one **row** per order and **columns** like `order_id`, `customer_id`, `product_id`, `quantity` and `order_ts` (when it was placed).

- A **key** is a column that identifies a row: `order_id` names exactly one order.
- A column in one table can point at a key in another: `orders.product_id` points at `products.product_id`. That's how you'll later join an order to its product's price.
- Every column has a **type**: whole numbers, decimals, text, dates. Types matter. `'3' + '4'` as text is `'34'`, not `7`.

## Files you'll meet

| File | What it is | Good for |
|---|---|---|
| CSV | Plain text, one row per line, commas between values | Simple exports; anyone can open it. No types, easy to break |
| JSON | Text with nested fields | Data from apps and web APIs |
| Parquet | Binary, stored **column by column**, with types | Analysis: reading 2 columns out of 50 reads only those 2 |

## Where tables live

- A **database** (like Postgres) runs an app: many small reads and writes.
- A **data warehouse** is built for analysis: big questions over lots of rows.
- A **lakehouse** (like Databricks) keeps tables as open files (Parquet plus a log) in cheap cloud storage, and gives them warehouse powers.

You don't need to choose one today. In this module the "database" is **DuckDB, running inside your browser tab**.

## Check yourself

1. What does a key do?
   *It identifies exactly one row, like `order_id` for an order.*
2. Why is Parquet faster than CSV for analysis?
   *It stores each column together with its type, so a query reads only the columns it needs.*
3. Which column in `orders` lets you find an order's price?
   *`product_id`, which points at the `products` table.*
"""),
    ("sql-in-fifteen", "SQL: asking questions of tables", 12, r"""
SQL is how you ask a table a question. It reads almost like English, and five ideas cover most of what you'll write for your first year.

## 1. Pick columns and rows

```
SELECT order_id, quantity      -- which columns
FROM orders                    -- which table
WHERE customer_id = 'C005'     -- which rows
ORDER BY order_ts DESC         -- in what order
LIMIT 10;                      -- how many
```

Text goes in single quotes. `--` starts a comment.

## 2. Count and add up

```
SELECT COUNT(*) AS orders, SUM(quantity) AS items FROM orders;
```

## 3. Group

"Per product" or "per city" means `GROUP BY`. Every column you select must be either grouped or added up:

```
SELECT product_id, COUNT(*) AS orders
FROM orders
GROUP BY product_id;
```

## 4. Join

An order knows its `product_id`, and the price lives in `products`. `JOIN` puts the two side by side where the keys match:

```
SELECT o.order_id, p.name, o.quantity * p.unit_price AS revenue
FROM orders o JOIN products p ON o.product_id = p.product_id;
```

## 5. Filter after grouping

`WHERE` filters rows before grouping. `HAVING` filters groups after it: "products ordered more than 5 times".

```
SELECT product_id, COUNT(*) AS n FROM orders GROUP BY product_id HAVING COUNT(*) > 5;
```

You'll practise all five in **Lab 1** and **Lab 2**. Every task checks your answer for you.

## Check yourself

1. Which clause picks rows: SELECT, WHERE or ORDER BY?
   *WHERE.*
2. You want revenue per category. Which two ideas do you need?
   *JOIN (to get the price and category) and GROUP BY (per category).*
3. What's the difference between WHERE and HAVING?
   *WHERE filters rows before grouping; HAVING filters groups after.*
"""),
    ("data-is-messy", "Real data is messy", 9, r"""
Day 1 at our coffee shop was tidy. Day 2 is what real data looks like. Almost every problem you'll meet is one of five kinds:

| Kind | Example in our data | Why it happens |
|---|---|---|
| Duplicates | The same order sent twice | Retries, re-sent files |
| Versions | An order placed on day 1, cancelled on day 2 | Things change after they happen |
| Wrong types | Quantity `abc` | Free-text fields, bad exports |
| Missing or impossible values | No customer; the date `2026-13-45`; quantity `-1` | Bugs, manual entry, defaults |
| Broken links | An order for product `P99`, which isn't in the catalogue | Systems out of step |

## Don't just delete it

Deleting bad rows feels tidy, but it hides problems:

- **The numbers stop adding up.** The shop sent 50 rows, and you can account for only 46.
- **Nobody fixes the cause**, so the same bad rows arrive tomorrow.

Instead, keep bad rows aside **with the reason**, so you can count them, report them and replay them once the source is fixed.

{{drawing: quarantine}}

## Versions need a rule

When the same order appears twice with different details, you need a rule to pick one. The usual rule is **the latest `updated_at` wins**. That's how the cancellation beats the original order.

In **Lab 3** you'll hunt down every one of these problems in day 2's file with SQL.

## Check yourself

1. Which kind of problem is an order for product `P99`?
   *A broken link: it points at a product that doesn't exist.*
2. Why keep bad rows with a reason instead of deleting them?
   *So the numbers still add up, and the source can be fixed.*
3. An order appears twice, once "placed" and later "cancelled". Which wins?
   *The one with the later `updated_at`: cancelled.*
"""),
    ("raw-clean-ready", "Raw, clean, ready: the layers", 8, r"""
Data teams keep data in three layers. You'll hear them called **bronze, silver and gold** (the "medallion" layers).

| Layer | Kitchen room | What's in it | The rule |
|---|---|---|---|
| Bronze (raw) | Store room | Every row exactly as it arrived, plus which file it came from | Never change it |
| Silver (clean) | Prep counter | One correct row per real thing: right types, rules checked, latest version | Fix things here, once |
| Gold (ready) | The dish | Tables shaped for a question: revenue per day, orders per city | Totals must add up |

## Why three layers, not one?

- If a cleaning rule turns out to be wrong, **bronze lets you rebuild** silver without asking the source to send everything again.
- Because silver is trustworthy, **gold is quick to build** and easy to change when people ask new questions.
- When a number looks wrong, you can trace it back: gold → silver → bronze → the source file.

{{drawing: spine-readers}}

Notice the crossed-out line in the drawing: **people shouldn't build reports on bronze.** It still has duplicates and bad rows.

In **Lab 4** you'll build all three, in SQL, and get the shop's real revenue to the cent.

## Check yourself

1. Where do duplicates get removed?
   *Silver.*
2. Why shouldn't an analyst report straight from bronze?
   *It still has duplicates, wrong types and bad rows, so the numbers would be wrong.*
3. What makes it safe to change a cleaning rule later?
   *Bronze still holds the original data, so silver can be rebuilt.*
"""),
    ("keep-it-running", "Keeping it running, and what's next", 7, r"""
A pipeline you ran once is a demo. A pipeline that runs **every day, on time, correctly, and tells you when it isn't** is data engineering.

## What makes it run every day

- **A schedule:** "every morning at 6". On Databricks that's a Job; elsewhere, tools like Airflow.
- **Only new data:** load just today's files, not everything again. Faster and cheaper.
- **Safe to rerun:** if a run fails halfway, running it again must not double anything.

## How you know it worked

| Check | Question it answers |
|---|---|
| Freshness | Is the newest data from today? |
| Counts | Rows received = rows accepted + rows set aside? |
| Rules | Did any rule fail more than usual? |
| Totals | Does revenue match the shop's own till? |

When a check fails, the pipeline should **stop or warn loudly**, not quietly publish wrong numbers.

## What a normal week looks like

Building new pipelines, fixing ones that broke overnight, answering "why is this number different?", and talking to the people who own the source systems. The best data engineers are **curious and careful**: they ask where every number came from.

## Where to go next

- Read [the whole data system, end to end](/learn/data-systems/) to see the bigger picture.
- When SQL feels comfortable, take the mid-level module [From sources to gold on Databricks](/learn/modules/sources-to-gold/). It's the same coffee shop, on real Databricks.
- Find your route in [Find your path](/paths/).

## Check yourself

1. Why must a pipeline be safe to rerun?
   *Because runs fail halfway. A rerun must not double the data.*
2. Name two checks that tell you a run worked.
   *Any two of: freshness, counts, rules, totals.*
3. A check fails at 6 am. What should the pipeline do?
   *Stop or warn loudly, rather than publish wrong numbers.*
"""),
]

# ------------------------------------------------------------------ browser labs
FILES = ["customers.csv", "products.csv", "orders_2026-11-01.csv", "orders_2026-11-02.csv"]
SETUP_DAY1 = """
CREATE TABLE customers AS SELECT * FROM read_csv('customers.csv');
CREATE TABLE products AS SELECT * FROM read_csv('products.csv');
CREATE TABLE orders AS SELECT * FROM read_csv('orders_2026-11-01.csv');
"""
SETUP_RAW = """
CREATE TABLE customers AS SELECT * FROM read_csv('customers.csv');
CREATE TABLE products AS SELECT * FROM read_csv('products.csv');
CREATE TABLE raw_orders AS SELECT * FROM read_csv(['orders_2026-11-01.csv', 'orders_2026-11-02.csv'], all_varchar = true, filename = true);
"""

LABS = [
    {"id": "lab-1-look", "title": "Look at the data", "mins": 25, "what": "SELECT, WHERE, ORDER BY, LIMIT and COUNT on day 1's orders.",
     "intro": "Three tables are loaded for you: `orders` (day 1, 40 orders), `products` (8) and `customers` (20). Write SQL in each box, press **Run** (or Ctrl+Enter) to see the result, then **Check**.",
     "setup": SETUP_DAY1,
     "tasks": [
         {"id": "t1", "ask": "Show the first 5 rows of `orders`, all columns.", "starter": "SELECT * FROM orders LIMIT ", "mode": "count", "expect": 5,
          "solution": "SELECT * FROM orders LIMIT 5", "hint": "`LIMIT 5` at the end."},
         {"id": "t2", "ask": "How many orders were placed on day 1? Return one number.", "starter": "SELECT COUNT(*) FROM ", "mode": "value",
          "solution": "SELECT COUNT(*) FROM orders", "hint": "`COUNT(*)` counts rows."},
         {"id": "t3", "ask": "List the `order_id` and `quantity` of every order by customer `C005`.", "starter": "SELECT order_id, quantity\nFROM orders\nWHERE ", "mode": "set",
          "solution": "SELECT order_id, quantity FROM orders WHERE customer_id = 'C005'", "hint": "Text goes in single quotes: `customer_id = 'C005'`."},
         {"id": "t4", "ask": "List `order_id` and `quantity` for orders of 3 or more items, **largest quantity first**, and then by `order_id`.", "starter": "SELECT order_id, quantity\nFROM orders\nWHERE quantity >= 3\nORDER BY ", "mode": "ordered",
          "solution": "SELECT order_id, quantity FROM orders WHERE quantity >= 3 ORDER BY quantity DESC, order_id", "hint": "`ORDER BY quantity DESC, order_id`."},
         {"id": "t5", "ask": "Which products cost less than 15 dollars? Show `name` and `unit_price`.", "starter": "SELECT name, unit_price FROM products WHERE ", "mode": "set",
          "solution": "SELECT name, unit_price FROM products WHERE unit_price < 15", "hint": "`unit_price < 15`."},
     ]},
    {"id": "lab-2-questions", "title": "Answer business questions", "mins": 30, "what": "GROUP BY, SUM and JOIN: revenue by category, top customers, orders by city.",
     "intro": "Same three tables as Lab 1. Now answer the questions a shop owner actually asks. Revenue is `quantity × unit_price`, and the price is in `products`.",
     "setup": SETUP_DAY1,
     "tasks": [
         {"id": "t1", "ask": "How many orders does each product have? Show `product_id` and the count.", "starter": "SELECT product_id, COUNT(*) AS orders\nFROM orders\nGROUP BY ", "mode": "set",
          "solution": "SELECT product_id, COUNT(*) FROM orders GROUP BY product_id", "hint": "`GROUP BY product_id`."},
         {"id": "t2", "ask": "Total items sold per product **name**. Show `name` and the total `quantity`.", "starter": "SELECT p.name, SUM(o.quantity) AS items\nFROM orders o JOIN products p ON ", "mode": "set",
          "solution": "SELECT p.name, SUM(o.quantity) FROM orders o JOIN products p ON o.product_id = p.product_id GROUP BY p.name", "hint": "Join on `o.product_id = p.product_id`, then `GROUP BY p.name`."},
         {"id": "t3", "ask": "Revenue per product **category**. Show `category` and revenue.", "starter": "SELECT p.category, SUM(o.quantity * p.unit_price) AS revenue\nFROM orders o JOIN products p ON o.product_id = p.product_id\n", "mode": "set",
          "solution": "SELECT p.category, SUM(o.quantity * p.unit_price) FROM orders o JOIN products p ON o.product_id = p.product_id GROUP BY p.category", "hint": "Add `GROUP BY p.category`."},
         {"id": "t4", "ask": "The top 3 customers by revenue: `customer_id` and revenue, highest first.", "starter": "SELECT o.customer_id, SUM(o.quantity * p.unit_price) AS revenue\nFROM orders o JOIN products p ON o.product_id = p.product_id\nGROUP BY o.customer_id\n", "mode": "ordered",
          "solution": "SELECT o.customer_id, SUM(o.quantity * p.unit_price) AS revenue FROM orders o JOIN products p ON o.product_id = p.product_id GROUP BY o.customer_id ORDER BY revenue DESC LIMIT 3", "hint": "`ORDER BY revenue DESC LIMIT 3`."},
         {"id": "t5", "ask": "How many orders came from each **city**? Show `city` and the count.", "starter": "SELECT c.city, COUNT(*) AS orders\nFROM orders o JOIN customers c ON ", "mode": "set",
          "solution": "SELECT c.city, COUNT(*) FROM orders o JOIN customers c ON o.customer_id = c.customer_id GROUP BY c.city", "hint": "Join on `customer_id`, group by `c.city`."},
     ]},
    {"id": "lab-3-mess", "title": "Find the mess", "mins": 30, "what": "Hunt duplicates, bad types, missing values, impossible dates and broken links in day 2.",
     "intro": "Now both days are loaded into `raw_orders`, **every column as text**, exactly as received, plus a `filename` column saying which file each row came from. Day 2 has problems. Find them all.",
     "setup": SETUP_RAW,
     "tasks": [
         {"id": "t1", "ask": "How many rows arrived in total, across both files?", "starter": "SELECT COUNT(*) FROM raw_orders", "mode": "value",
          "solution": "SELECT COUNT(*) FROM raw_orders", "hint": "Just count them."},
         {"id": "t2", "ask": "Which `order_id`s appear more than once? Return just the `order_id`s.", "starter": "SELECT order_id\nFROM raw_orders\nGROUP BY order_id\nHAVING ", "mode": "set",
          "solution": "SELECT order_id FROM raw_orders GROUP BY order_id HAVING COUNT(*) > 1", "hint": "`HAVING COUNT(*) > 1`."},
         {"id": "t3", "ask": "Which rows have a quantity that isn't a positive whole number? Return the `order_id`s. Tip: `TRY_CAST(quantity AS INTEGER)` gives NULL when the text isn't a number.", "starter": "SELECT order_id FROM raw_orders\nWHERE TRY_CAST(quantity AS INTEGER) IS NULL\n   OR ", "mode": "set",
          "solution": "SELECT order_id FROM raw_orders WHERE TRY_CAST(quantity AS INTEGER) IS NULL OR TRY_CAST(quantity AS INTEGER) <= 0", "hint": "Add `OR TRY_CAST(quantity AS INTEGER) <= 0`."},
         {"id": "t4", "ask": "Which rows have no customer? Return the `order_id`s.", "starter": "SELECT order_id FROM raw_orders WHERE ", "mode": "set",
          "solution": "SELECT order_id FROM raw_orders WHERE customer_id IS NULL OR trim(customer_id) = ''", "hint": "Missing values are `NULL`: use `customer_id IS NULL`."},
         {"id": "t5", "ask": "Which rows have a date that isn't a real date? Return the `order_id`s.", "starter": "SELECT order_id FROM raw_orders WHERE TRY_CAST(order_ts AS TIMESTAMP) ", "mode": "set",
          "solution": "SELECT order_id FROM raw_orders WHERE TRY_CAST(order_ts AS TIMESTAMP) IS NULL", "hint": "`... IS NULL`."},
         {"id": "t6", "ask": "Which orders are for a product that isn't in `products`? Return the `order_id`s.", "starter": "SELECT r.order_id\nFROM raw_orders r LEFT JOIN products p ON r.product_id = p.product_id\nWHERE ", "mode": "set",
          "solution": "SELECT r.order_id FROM raw_orders r LEFT JOIN products p ON r.product_id = p.product_id WHERE p.product_id IS NULL", "hint": "With a LEFT JOIN, unmatched rows have `p.product_id IS NULL`."},
     ]},
    {"id": "lab-4-pipeline", "title": "Your first pipeline", "mins": 40, "what": "Raw to clean to ready, in four SQL steps, ending with revenue correct to the cent.",
     "intro": "`raw_orders` is your **bronze** table: everything as received. Build **silver** in three steps, then a **gold** revenue table. Each step creates a table, and **Check** inspects it. Run the steps in order.",
     "setup": SETUP_RAW,
     "tasks": [
         {"id": "t1", "ask": "**Types.** Create `typed_orders` with every raw row, where `quantity` becomes an INTEGER and `order_ts` and `updated_at` become TIMESTAMPs. Use `TRY_CAST` so bad values become NULL instead of failing.",
          "starter": "CREATE OR REPLACE TABLE typed_orders AS\nSELECT order_id, customer_id, product_id, status,\n       TRY_CAST(quantity AS INTEGER) AS quantity,\n       TRY_CAST(order_ts AS TIMESTAMP) AS order_ts,\n       TRY_CAST(updated_at AS TIMESTAMP) AS updated_at\nFROM raw_orders;",
          "mode": "after", "check": "SELECT COUNT(*) || ' rows, ' || COUNT(*) FILTER (WHERE quantity IS NULL OR order_ts IS NULL) || ' with a bad value' FROM typed_orders", "expect": "90 rows, 2 with a bad value",
          "solution": "CREATE OR REPLACE TABLE typed_orders AS SELECT order_id, customer_id, product_id, status, TRY_CAST(quantity AS INTEGER) AS quantity, TRY_CAST(order_ts AS TIMESTAMP) AS order_ts, TRY_CAST(updated_at AS TIMESTAMP) AS updated_at FROM raw_orders",
          "hint": "The starter is already correct. Run it as it is, then Check."},
         {"id": "t2", "ask": "**Rules.** Create `valid_orders`: only rows where quantity is above 0, there is a customer, and `order_ts` is a real date.",
          "starter": "CREATE OR REPLACE TABLE valid_orders AS\nSELECT * FROM typed_orders\nWHERE quantity > 0\n  AND ",
          "mode": "after", "check": "SELECT COUNT(*) || ' valid rows' FROM valid_orders", "expect": "86 valid rows",
          "solution": "CREATE OR REPLACE TABLE valid_orders AS SELECT * FROM typed_orders WHERE quantity > 0 AND customer_id IS NOT NULL AND trim(customer_id) <> '' AND order_ts IS NOT NULL",
          "hint": "Add `customer_id IS NOT NULL AND order_ts IS NOT NULL`. Four rows should drop out."},
         {"id": "t3", "ask": "**One row per order.** Create `clean_orders` (your silver table): for each `order_id`, keep only the row with the latest `updated_at`.",
          "starter": "CREATE OR REPLACE TABLE clean_orders AS\nSELECT * FROM valid_orders\nQUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) = 1;",
          "mode": "after", "check": "SELECT COUNT(*) || ' orders, ' || COUNT(DISTINCT order_id) || ' distinct, ' || COUNT(*) FILTER (WHERE status = 'cancelled') || ' cancelled' FROM clean_orders", "expect": "81 orders, 81 distinct, 2 cancelled",
          "solution": "CREATE OR REPLACE TABLE clean_orders AS SELECT * FROM valid_orders QUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) = 1",
          "hint": "The starter is correct. `QUALIFY` keeps rows where the numbering is 1, meaning the newest version."},
         {"id": "t4", "ask": "**Gold.** Create `daily_revenue`: for **placed** orders only, revenue (`quantity × unit_price`) per order date. Use `CAST(order_ts AS DATE) AS order_date`.",
          "starter": "CREATE OR REPLACE TABLE daily_revenue AS\nSELECT CAST(o.order_ts AS DATE) AS order_date,\n       SUM(o.quantity * p.unit_price) AS revenue\nFROM clean_orders o JOIN products p ON o.product_id = p.product_id\nWHERE ",
          "mode": "after", "check": "SELECT 'total revenue ' || ROUND(SUM(revenue), 2) FROM daily_revenue", "expect": "total revenue 2822.7",
          "solution": "CREATE OR REPLACE TABLE daily_revenue AS SELECT CAST(o.order_ts AS DATE) AS order_date, SUM(o.quantity * p.unit_price) AS revenue FROM clean_orders o JOIN products p ON o.product_id = p.product_id WHERE o.status = 'placed' GROUP BY 1",
          "hint": "Finish with `o.status = 'placed' GROUP BY 1`."},
         {"id": "t5", "ask": "**Ask gold a question.** What was the revenue on 2 November 2026? Return one number.",
          "starter": "SELECT revenue FROM daily_revenue WHERE order_date = DATE '2026-11-02'", "mode": "value",
          "solution": "SELECT revenue FROM daily_revenue WHERE order_date = DATE '2026-11-02'", "hint": "The starter works. Run it."},
     ]},
]

SIMULATIONS = [
    ("/learn/data-platform-sim/", "Sources to gold, step by step",
     "Play scenario 1 (a normal run) and watch one file become a dashboard number. Then play scenario 3: the same file arrives twice and a naive pipeline doubles revenue. Which lesson's idea would have stopped it?"),
    ("/learn/data-platform-sim/data-quality/", "Data quality, recorded",
     "Find the rule that catches a missing customer. Does the run stop, or set the row aside?"),
]

SCENARIOS = [
    ("stale-dashboard", "The dashboard still shows yesterday",
     "It's 10 am. The shop owner says the sales dashboard still shows yesterday's numbers. Nobody changed anything.",
     ["List three things that could cause this.", "What would you check first, and how?", "What would stop it surprising the owner next time?"],
     """**Possible causes:** the scheduled run didn't start (scheduler off, permissions expired); it started and failed (a bad file, a full disk); or it ran fine, but the shop's file arrived late, so there was nothing new to load.

**Check first:** the job's run history (did it run, and did it succeed?), then the newest date in each layer, for example `SELECT MAX(order_ts) FROM clean_orders`. That shows where the data stopped: landing, bronze, silver or gold.

**Prevent it:** a **freshness check** that warns the team by 7 am if today's data is missing, and an "as of" timestamp on the dashboard, so the owner can see how fresh the numbers are."""),
    ("two-numbers", "Two reports, two revenue numbers",
     "The sales report says yesterday's revenue was 1,480 dollars. The finance report says 1,410. Both are built from the same orders.",
     ["What questions would you ask about how each report defines revenue?", "Which differences from this module could explain it?", "How do you stop this happening again?"],
     """**Ask:** does each report include cancelled orders? Does it count duplicates once? What does it do with orders for unknown products? Which date does it use: when the order was placed, or when it was updated?

**Likely explanations from this module:** one report counts cancelled orders (the cancellation wasn't applied, or the report reads before silver), or it reads from raw data with duplicates.

**Prevent it:** define "revenue" **once**, in gold or a semantic layer (the "menu" in the kitchen picture), and point both reports at that one definition. Write the definition down where everyone can see it."""),
]

QUIZ = [
    ("In the kitchen picture, the store room is which layer?", ["Bronze (raw)", "Silver (clean)", "Gold (ready)"], 0,
     "The store room keeps everything as it arrived: bronze."),
    ("What does a key like order_id do?", ["Sorts the table", "Identifies exactly one row", "Encrypts the data"], 1,
     "A key names one row, so other tables can point at it."),
    ("Which file format stores data column by column?", ["CSV", "JSON", "Parquet"], 2,
     "Parquet is columnar, so analysis reads only the columns it needs."),
    ("Which SQL clause picks which rows you get?", ["SELECT", "WHERE", "ORDER BY"], 1,
     "WHERE filters rows. SELECT picks columns."),
    ("You need revenue per category. What do you need?", ["JOIN and GROUP BY", "Only ORDER BY", "Only LIMIT"], 0,
     "JOIN brings in the price and category, and GROUP BY makes one row per category."),
    ("TRY_CAST('abc' AS INTEGER) returns…", ["0", "An error", "NULL"], 2,
     "TRY_CAST returns NULL instead of failing, so you can find and handle bad values."),
    ("Why keep bad rows aside with a reason instead of deleting them?", ["It's required by law", "So counts add up and the source can be fixed", "It makes queries faster"], 1,
     "Received = accepted + set aside, and the reason tells the source what to fix."),
    ("An order appears as 'placed' and later as 'cancelled'. Which version should silver keep?", ["The first one", "The one with the latest updated_at", "Both"], 1,
     "Latest version wins, so the cancellation counts."),
    ("Why shouldn't reports be built straight from bronze?", ["Bronze is too small", "It still has duplicates and bad rows", "Bronze can't be queried"], 1,
     "Bronze is raw. Clean, correct numbers come from silver and gold."),
    ("A pipeline fails halfway and you run it again. What must be true?", ["It loads everything twice", "Rerunning doesn't double anything", "You must delete all tables first"], 1,
     "Safe reruns are a core property of a good pipeline."),
]

CAPSTONE = r"""
The shop owner has three questions. Answer them with SQL in the **Your own queries** box at the bottom of [Lab 4](/learn/modules/from-zero/labs/lab-4-pipeline/), after finishing its steps, so `clean_orders` exists.

1. **Which city brings in the most revenue from placed orders?** Join `clean_orders` to `customers` and `products`.
2. **Which product was cancelled most often?** Look at `status` in `clean_orders`.
3. **What share of the rows that arrived were set aside, and for which reasons?** Compare `raw_orders` with `valid_orders`, and use your Lab 3 queries for the reasons.

Then write **five sentences to the owner** in plain words: the three answers, one thing in their data they should fix at the source, and how confident you are in the numbers.

**Check your work:** the answer to question 3 is 4 rows out of 90 (about 4.4%), for four different reasons. If you get that, your pipeline is right. Ready for more? Take the mid-level module [From sources to gold on Databricks](/learn/modules/sources-to-gold/), with the same shop on real Databricks.
"""

ROUTE = [("lesson", "what-data-engineers-do"), ("lesson", "tables-and-files"), ("lesson", "sql-in-fifteen"),
         ("lab", "lab-1-look"), ("lab", "lab-2-questions"),
         ("lesson", "data-is-messy"), ("lab", "lab-3-mess"),
         ("lesson", "raw-clean-ready"), ("lab", "lab-4-pipeline"),
         ("lesson", "keep-it-running"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
