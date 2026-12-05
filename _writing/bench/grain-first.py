"""Grain first: two analysts, the same two tables, two revenue numbers.

Builds a tiny shop in an in-memory sqlite3 database (Python's standard library only):
  orders       one row per order        (grain: order)
  order_lines  one row per item in it   (grain: order line)
Then runs the two analysts' queries and the fixed one, and writes the numbers to grain-first.json.
Run: python3 _writing/bench/grain-first.py
"""
import json
import random
import sqlite3
from pathlib import Path

rng = random.Random(42)
PRODUCTS = [("Running shoes", 2499), ("Socks, 3 pairs", 399), ("Water bottle", 549), ("Cap", 699), ("Gym bag", 1899)]

db = sqlite3.connect(":memory:")
db.executescript("""
create table orders (order_id integer primary key, customer text, order_date text, order_total integer);
create table order_lines (order_id integer, line_no integer, product text, qty integer, line_amount integer,
                          primary key (order_id, line_no));
""")

N_ORDERS = 1000
for oid in range(1, N_ORDERS + 1):
    n_lines = rng.choice([1, 1, 2, 2, 3, 4])
    total = 0
    for ln in range(1, n_lines + 1):
        product, price = rng.choice(PRODUCTS)
        qty = rng.choice([1, 1, 1, 2])
        amt = price * qty
        total += amt
        db.execute("insert into order_lines values (?,?,?,?,?)", (oid, ln, product, qty, amt))
    db.execute("insert into orders values (?,?,?,?)", (oid, f"C{rng.randint(1, 300):03d}", "2026-11-%02d" % rng.randint(1, 30), total))

q = lambda sql: db.execute(sql).fetchone()

orders_rows = q("select count(*) from orders")[0]
lines_rows = q("select count(*) from order_lines")[0]
joined_rows = q("select count(*) from orders o join order_lines l on l.order_id = o.order_id")[0]

# Analyst A (Meera): revenue straight from orders. One row = one order, so summing order_total is right.
meera = q("select sum(order_total) from orders")[0]

# Analyst B (Arjun): joins to order_lines first (he wanted to filter by product later),
# then sums the ORDER total. Each order now appears once per line, so its total is counted once per line.
arjun = q("select sum(o.order_total) from orders o join order_lines l on l.order_id = o.order_id")[0]

# The fix: after the join the grain is the order line, so sum the measure that belongs to that grain.
fixed = q("select sum(l.line_amount) from orders o join order_lines l on l.order_id = o.order_id")[0]

# The same mistake on a question that needs the join: revenue from orders that contain running shoes.
shoes_wrong = q("""select sum(o.order_total) from orders o join order_lines l on l.order_id = o.order_id
                   where l.product = 'Running shoes'""")[0]
shoes_right = q("""select sum(order_total) from orders where order_id in
                   (select order_id from order_lines where product = 'Running shoes')""")[0]

# How many orders have more than one line (the ones that get counted twice or more)
multi = q("select count(*) from (select order_id from order_lines group by order_id having count(*) > 1)")[0]

# A three-order sample for the drawing
sample_orders = db.execute("select order_id, order_total from orders where order_id <= 3").fetchall()
sample_lines = db.execute("select order_id, product, line_amount from order_lines where order_id <= 3 order by order_id, line_no").fetchall()

out = {
    "what": "sqlite3 in memory, Python standard library, one run; data generated with random seed 42",
    "orders_rows": orders_rows,
    "order_lines_rows": lines_rows,
    "rows_after_join": joined_rows,
    "orders_with_more_than_one_line": multi,
    "revenue_meera_sum_orders": meera,
    "revenue_arjun_sum_order_total_after_join": arjun,
    "revenue_fixed_sum_line_amount_after_join": fixed,
    "arjun_over_meera": round(arjun / meera, 3),
    "shoe_orders_revenue_wrong": shoes_wrong,
    "shoe_orders_revenue_right": shoes_right,
    "sample_orders": sample_orders,
    "sample_lines": sample_lines,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
