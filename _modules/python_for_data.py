"""Module: Python for data work (newcomer). Content only; _modules/build.py renders it.

Labs are notebooks in github.com/dataagentsai/cde-labs (labs/py_*.ipynb) with exercise cells and check cells.
Test them with: python tools/test_python_labs.py  (in that repo): it solves each lab, runs it, and also runs it
unsolved to prove every check can fail.
"""

SLUG = "python-for-data"
TITLE = "Python for data work"
LEVEL = "Newcomer"
HOURS = "about 5 hours"
SUMMARY = ("Python, pandas and DuckDB for the everyday job of a data engineer: read files, look before you trust them, "
           "clean them, set bad rows aside with reasons, answer questions in SQL, and write tests so a pipeline can run without you.")
FOR_WHOM = ("You've done [Data engineering from zero](/learn/modules/from-zero/) or you know basic SQL, and you've seen a little Python. "
            "You don't need Spark or a cluster: everything runs free on Google Colab, Databricks or your laptop.")
OUTCOMES = [
    "Read a CSV into a pandas table and look at its shape, types and first rows before trusting it",
    "Clean messy data in pandas: bad numbers, bad dates, missing values and duplicates",
    "Set bad rows aside with a reason, and prove that no row was lost",
    "Run SQL on a DataFrame or a Parquet file with DuckDB, and get the same answer two ways",
    "Write a table of test cases and daily checks, and know a test must be able to fail",
]
OVERVIEW_DRAWING = "quarantine"
ROUTE_BLURB = ("Five short lessons, four practicals in notebooks (free, no install on Colab), a simulation, two situations to "
               "reason through, a quiz and a capstone.")
LAB_STYLE = "notebook"
LAB_WHERE = "on Colab, Databricks or your laptop"
LABS_TITLE = "Four labs: from a file to a tested pipeline"
LABS_LEDE = ("Each lab is a notebook with the coffee shop's messy orders. Some cells are left for you to fill in, and "
             "<b>check cells print PASSED or TRY AGAIN</b> with a hint, so you know when you've got it right. Do them in order: each builds on the last.")
LABS_DESC = "Four free Python notebooks: pandas, cleaning, DuckDB SQL and tests, on Google Colab, Databricks or your laptop."
CAPSTONE_TITLE = "Add a rule, and prove nothing else broke"
CAPSTONE_MINS = 45
LABS_REPO = "https://github.com/dataagentsai/cde-labs"
LAB_RUN_HTML = """<h2 id="run">How to run a lab</h2>
<h3>Google Colab (easiest)</h3>
<p>Click <b>Open in Colab</b>, sign in with any Google account, then choose <b>Runtime → Run all</b>, or run the cells one at a time with Shift+Enter. Nothing to install: the first cell fetches the data and the two libraries. Your edits aren't saved to the lab itself; use <b>File → Save a copy in Drive</b> if you want to keep them.</p>
<h3>Databricks Free Edition</h3>
<p>Sign up free at <a href="https://www.databricks.com/learn/free-edition">databricks.com/learn/free-edition</a>. In your workspace choose <b>Workspace → Create → Git folder</b> and paste <code>https://github.com/dataagentsai/cde-labs</code>. Open a notebook in <code>labs/</code>, attach any compute, and run it.</p>
<h3>Your laptop</h3>
<p>You need Python 3.9 or newer. Then <code>pip install pandas duckdb jupyter</code>, download the repository (<code>git clone</code> or the ZIP from GitHub), and open <code>labs/py_01_read_and_look.ipynb</code> in Jupyter.</p>
<p>Stuck on a check? Read its hint, fix the cell above it and run again. A <b>TRY AGAIN</b> is information, not failure.</p>"""

LESSONS = [
    ("python-you-need", "The Python you actually need", 8, r"""
Data engineering Python is a small slice of the language. You can do real work with these six things.

| Piece | Looks like | Used for |
|---|---|---|
| Variables | `n = 90` | Giving a result a name |
| Lists and dicts | `["O1", "O2"]`, `{"qty": 3}` | Holding several values; looking up by name |
| Loops and comprehensions | `[x * 2 for x in nums]` | Doing the same step to many items |
| Functions | `def clean(df): ...` | A named, reusable, testable step |
| Imports | `import pandas as pd` | Borrowing a library someone else wrote |
| `if` and `assert` | `assert n == 90` | Making a pipeline stop when something is wrong |

## Notebooks

A notebook mixes notes and code in **cells**. Run a cell with Shift+Enter, and the last line's value is printed under it. Cells share memory, so a variable made in one cell is there in the next. Because order matters, **Run all from the top** before you trust a result.

## Errors are normal

Read a Python error from the **bottom**: the last line says what went wrong, and the lines above say where. `KeyError: 'qty'` means the column isn't called that. `NameError` means you didn't run the cell that defines it.

## Check yourself

1. In a notebook, why should you "Run all" from the top before trusting a result?
   *Cells share memory in whatever order you ran them, so a result might depend on a cell you changed or skipped.*
2. Which line of a Python error tells you what went wrong?
   *The last one.*
3. What does `assert x == 90` do when x is 89?
   *It stops the program with an error, which is how a pipeline refuses to continue on bad data.*
"""),
    ("tables-in-pandas", "Tables in pandas", 9, r"""
**pandas** gives Python a table type called a **DataFrame**: named columns, numbered rows, a type for each column. It's the same idea as the tables you queried in SQL.

## The first four things to do with any file

```python
df = pd.read_csv("orders.csv")
df.shape        # (rows, columns)
df.dtypes       # the type pandas chose for each column
df.head()       # the first 5 rows
```

**Look before you trust.** A column you expect to be numbers that shows up as text is your first warning that something is wrong in the file.

## SQL and pandas side by side

| You want | SQL | pandas |
|---|---|---|
| Rows that match | `WHERE qty >= 3` | `df[df["qty"] >= 3]` |
| Order them | `ORDER BY qty DESC` | `df.sort_values("qty", ascending=False)` |
| Join two tables | `JOIN p ON ...` | `df.merge(p, on="product_id")` |
| Total per group | `GROUP BY cat` + `SUM` | `df.groupby("cat")["revenue"].sum()` |
| Count rows | `COUNT(*)` | `len(df)` |

## Two traps

- **Types:** `"3"` and `3` are different things. Add up text and you get `"33"`, not `6`.
- **Missing values:** an empty cell becomes `NaN`. `NaN == NaN` is false, so test with `.isna()`, not `==`.

## Check yourself

1. You read a file and the `quantity` column shows as `object` (text). What does it mean?
   *Some values aren't numbers, or the whole column was read as text. Check before adding anything up.*
2. What's the pandas version of SQL's `GROUP BY`?
   *`groupby`.*
3. How do you test for a missing value?
   *`.isna()`. Comparing with `==` doesn't work, because NaN isn't equal to anything.*

Practise it in **Lab 1**.
"""),
    ("cleaning-in-pandas", "Cleaning: the five kinds of mess, in code", 10, r"""
You met the five kinds of messy data in the newcomer module. Here is how each one looks in pandas.

| Mess | Detect | Handle |
|---|---|---|
| Wrong type (`abc` as a quantity) | `pd.to_numeric(s, errors="coerce").isna()` | Quarantine the row |
| Impossible date (`2026-13-45`) | `pd.to_datetime(s, errors="coerce").isna()` | Quarantine the row |
| Missing value (no customer) | `s.isna()` | Quarantine, or fill if the rule allows |
| Duplicate or updated row | `df["id"].duplicated(keep=False)` | Keep the latest by `updated_at` |
| Broken link (product not in the product table) | `~df["product_id"].isin(products["product_id"])` | Keep it, label it **Unknown**, report it |

## Read as text first

Let pandas guess types and one bad value changes the whole column. So read **everything as text** (`dtype=str`), then convert on purpose with `errors="coerce"`: anything that won't convert becomes `NaN`, which you can find.

## Quarantine, don't delete

Rows you set aside go in their own table **with a reason**. Then three things stay true:
1. Counts add up: rows received = good + repeats removed + quarantined.
2. The source team can fix what you report.
3. If a rule was too strict, you can fix the rule and bring the rows back.

{{drawing: quarantine}}

## Check yourself

1. Why read a CSV as text before converting?
   *So one bad value can't change a whole column's type, and so you can find the bad values yourself.*
2. 90 rows arrive, 81 orders come out and 4 are quarantined. What else must you be able to say?
   *That the other 5 were repeats of an order already kept: 90 = 81 + 5 + 4.*
3. An order's `product_id` isn't in the products table. Delete it?
   *No. It's real money. Keep it, label it Unknown and report it.*

Practise it in **Lab 2**.
"""),
    ("sql-from-python", "SQL from Python: DuckDB", 8, r"""
**DuckDB** is a fast SQL database that runs **inside your Python process**: no server, no setup. It can query a pandas DataFrame by its variable name, and read CSV and Parquet files directly.

```python
import duckdb
duckdb.sql("SELECT status, COUNT(*) FROM good GROUP BY status").df()
duckdb.sql("SELECT * FROM 'orders_clean.parquet' LIMIT 5").df()
```

## Parquet

**Parquet** is a column-based file format: compressed, typed and fast, and it's how pipelines hand data to each other. Unlike CSV, it remembers that a quantity is a number and a timestamp is a time.

## Which one when

| Reach for | When |
|---|---|
| SQL | joins, group-bys and reports: it reads like the question |
| pandas | odd cleaning rules, reshaping, functions, loops |
| Both | clean in pandas, report in SQL, and compare the two answers |

**Two routes to one number is one of the cheapest checks there is.** If the SQL total and the pandas total differ, one of them has a bug, and you've found it before a customer did.

## A bridge to Spark

Everything here is single-machine. When data outgrows one machine you'll write the same ideas in Spark: `groupBy` and `join` are the same words and mean the same things. That's the next level: [From sources to gold on Databricks](/learn/modules/sources-to-gold/).

## Check yourself

1. How does DuckDB find a DataFrame called `good`?
   *By its variable name: you write `FROM good` in the SQL.*
2. Why is Parquet better than CSV for handing data on?
   *It's compressed, fast and keeps the types, so nothing gets re-guessed.*
3. Why compute the same total in SQL and in pandas?
   *If they disagree, one has a bug, and you catch it before anyone relies on the number.*

Practise it in **Lab 3**.
"""),
    ("tests-and-pipelines", "Tests, checks and a tiny pipeline", 9, r"""
In a notebook you check your work by eye. A pipeline runs at 3 am with nobody watching, so the checks must be **code**.

## Two kinds of check

| Kind | Checks | Runs |
|---|---|---|
| **Test** | the *code*: a tiny input with a known right answer | when you change the code |
| **Reconciliation check** | the *data*: do the numbers add up? | every run, on the real data |

## A table of test cases

Put each case on one line of a table and loop over it:

```python
CASES = [
    ("clean row",     [row()],                 1, 0),   # name, input, good, quarantined
    ("text quantity", [row(quantity="abc")],   0, 1),
    ("duplicate",     [row(), row()],          1, 0),
]
```

Adding a case is one new line. A failing case prints its **name**, so you know what broke.

## A test that can't fail proves nothing

Break your function on purpose (say, stop de-duplicating) and check that your cases **fail**. If they still pass, they weren't testing that.

## Reconciliation checks to run every day

- Nothing lost: received = good + repeats + quarantined.
- Keys are unique where they should be.
- Totals match a trusted source (the shop's till).
- Nothing impossible: no quantity below 1, no date in the future.

## Stop loudly

When a check fails, the pipeline should **stop or warn**, not quietly write a wrong number. In Python that's `assert` or raising an error with a clear message.

## Check yourself

1. What's the difference between a test and a reconciliation check?
   *A test checks the code on a tiny known input. A reconciliation check checks the real data on every run.*
2. Why break your code on purpose to see the tests fail?
   *A test that can't fail proves nothing. This shows the tests really watch what you think they watch.*
3. A check fails at 3 am. What should the pipeline do?
   *Stop or warn loudly, rather than publish a wrong number.*

Practise it in **Lab 4**.
"""),
]

LABS = [
    ("py_01_read_and_look", "Read a file and look at it", 25, "read_csv, shape and types, filter, sort, merge and groupby on the shop's products and day-1 orders."),
    ("py_02_clean_the_mess", "Clean the mess", 35, "Find duplicates, bad numbers, bad dates and orphans in day 2; quarantine with reasons; keep the latest version."),
    ("py_03_sql_from_python", "SQL from Python with DuckDB", 30, "Query DataFrames and Parquet with SQL; get revenue two ways and make them agree."),
    ("py_04_tests_and_a_pipeline", "Tests and a tiny pipeline", 35, "A table of test cases, a test that must fail, daily reconciliation checks and an end-to-end run."),
]

SIMULATIONS = [
    ("/learn/data-platform-sim/data-quality/", "Data quality, recorded",
     "Watch which rule catches each bad row. For each one, say whether you would quarantine it, fix it or keep it, and what reason you would write."),
    ("/learn/data-platform-sim/", "Sources to gold, step by step",
     "Play the scenario where the same file arrives twice. Which function from Lab 2 or Lab 4 stops revenue being counted twice?"),
]

SCENARIOS = [
    ("totals-dont-match", "The Python total and the SQL total disagree",
     "Your pandas revenue is 2,822.70 and your DuckDB revenue is 2,861.20. Both read the same cleaned table.",
     ["What would you check first?", "Give two likely causes.", "What would you add so you notice next time?"],
     """**Check first:** the row counts going into each calculation. If one side has more rows, the difference is in a filter or a join.

**Likely causes:** one query filters to placed orders and the other doesn't (cancelled orders add the difference); or a join multiplies rows because the lookup table has a repeated key; or one side treats the Unknown product differently (inner join drops it, left join keeps it).

**Add:** a reconciliation check that computes the total both ways and **stops the run** if they differ by more than a cent, with a message that prints both numbers and both row counts."""),
    ("quarantine-grows", "The quarantine file doubled overnight",
     "Normally 4 rows out of 90 are set aside. This morning it is 38 out of 90. Nothing in your code changed.",
     ["What do you look at first?", "What does the reason column tell you?", "Who needs to hear about it?"],
     """**Look first:** the `reason` column, grouped: `quarantined["reason"].value_counts()`. One reason jumping from 1 to 34 points straight at the cause.

**What it tells you:** if it's "bad date", the source probably changed its date format. If it's "no customer", a field stopped being filled. Either way **your rule is working** and the data changed.

**Who:** the owner of the source system, with three example rows and the count. Add a daily check that warns when the quarantined share goes above, say, 10% (the usual rate plus a margin), so a change like this wakes someone up instead of sitting unnoticed."""),
]

QUIZ = [
    ("What does pd.read_csv give you?", ["A DataFrame: a table with named columns", "A list of lines", "A SQL database"], 0,
     "A DataFrame, the table type of pandas."),
    ("A quantity column shows dtype 'object' (text). What's the likely cause?", ["The file is empty", "At least one value isn't a number", "pandas is out of date"], 1,
     "One bad value like 'abc' makes the whole column text."),
    ("How do you test for a missing value in pandas?", ["value == NaN", "value.isna()", "value is 0"], 1,
     "NaN is never equal to anything, so use isna()."),
    ("What does errors='coerce' do in pd.to_numeric?", ["Stops with an error", "Turns values that can't convert into NaN", "Deletes those rows"], 1,
     "Bad values become NaN, which you can then find and quarantine."),
    ("Why read a CSV with dtype=str first?", ["It's faster", "Bad values can't silently change a column's type", "Parquet needs it"], 1,
     "You convert on purpose, and you find the bad values yourself."),
    ("90 rows arrive. 81 orders are kept and 4 quarantined. How many were repeats?", ["5", "9", "0"], 0,
     "90 = 81 + 5 + 4."),
    ("An order has an unknown product. What should you do?", ["Delete it", "Keep it, label Unknown and report it", "Replace the product with the most common one"], 1,
     "It's real money; hiding it would make totals wrong."),
    ("How does DuckDB query a DataFrame called good?", ["You must load it into a table first", "FROM good, by its variable name", "Only through a CSV export"], 1,
     "DuckDB looks up DataFrame variables by name."),
    ("What's the main idea of a table of test cases?", ["It runs faster", "Adding a case is one new line, and a failure prints its name", "It replaces data checks"], 1,
     "Cheap to extend, and clear when it fails."),
    ("A pipeline check fails. What should happen?", ["Carry on and hope", "Stop or warn loudly, and don't publish", "Delete the failing rows"], 1,
     "A wrong number published quietly is worse than a late number."),
]

CAPSTONE = r"""
The shop's day-3 file arrives with a **new kind of mess**. Add a rule for it, and prove nothing else broke.

1. **Invent the mess.** In Lab 4, add a row to your test cases that breaks a rule you haven't written yet. For example, `status` is `"refunded"` (not `placed` or `cancelled`), or a `quantity` of `500`, which is probably a typo.
2. **Watch it fail.** Run the cases. The new case should fail, because the code doesn't know about the rule.
3. **Write the rule** inside `clean_orders`, with a clear reason in the quarantine table (for example `"unknown status"`).
4. **Run everything again.** All old cases must still pass, and the new one now passes too.
5. **Reconcile.** Run the pipeline on the real files. The revenue must still be 2,822.70 and the counts must still add up: 90 = 81 + 5 + 4.

Then write **three sentences** a teammate could read: what the new rule is, why you chose it, and which test proves it.

**Done when:** the new case failed before your change and passes after, every old case still passes, and the revenue didn't move. Ready for more? Take the mid-level module [From sources to gold on Databricks](/learn/modules/sources-to-gold/).
"""

ROUTE = [("lesson", "python-you-need"), ("lesson", "tables-in-pandas"), ("lab", "py_01_read_and_look"),
         ("lesson", "cleaning-in-pandas"), ("lab", "py_02_clean_the_mess"),
         ("lesson", "sql-from-python"), ("lab", "py_03_sql_from_python"),
         ("lesson", "tests-and-pipelines"), ("lab", "py_04_tests_and_a_pipeline"),
         ("simulations",), ("scenarios",), ("quiz",), ("capstone",)]
