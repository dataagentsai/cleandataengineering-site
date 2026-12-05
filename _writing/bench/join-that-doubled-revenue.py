"""The join that doubled revenue: fan-out in SQL, measured.

An in-memory sqlite3 database (Python standard library only) with
  orders    one row per order
  payments  one row per payment EVENT from the gateway: 'authorised' then 'captured' for every paid order,
            and for some orders an earlier 'failed' attempt with another method.
An analyst adds "payment method" to the revenue report by joining orders to payments. Writes join-that-doubled-revenue.json.
Run: python3 _writing/bench/join-that-doubled-revenue.py
"""
import json
import random
import sqlite3
from pathlib import Path

rng = random.Random(7)
PRICES = [499, 899, 1299, 2499, 3499, 5999]
METHODS = ["UPI"] * 6 + ["Card"] * 3 + ["Netbanking"]

db = sqlite3.connect(":memory:")
db.executescript("""
create table orders (order_id integer primary key, order_date text, amount integer);
create table payments (payment_id integer primary key, order_id integer, method text, status text);
""")
pid = 0
for oid in range(1, 1001):
    db.execute("insert into orders values (?,?,?)", (oid, "2026-11-%02d" % rng.randint(1, 30), rng.choice(PRICES)))
    method = rng.choice(METHODS)
    if rng.random() < 0.08:  # a failed first attempt with a different method
        pid += 1
        db.execute("insert into payments values (?,?,?,?)", (pid, oid, rng.choice([m for m in set(METHODS) if m != method]), "failed"))
    for status in ("authorised", "captured"):
        pid += 1
        db.execute("insert into payments values (?,?,?,?)", (pid, oid, method, status))

one = lambda sql: db.execute(sql).fetchone()
rows = lambda sql: [list(r) for r in db.execute(sql).fetchall()]

out = {"what": "sqlite3 in memory, Python standard library, one run; 1,000 made-up orders, random seed 7"}
out["orders_rows"] = one("select count(*) from orders")[0]
out["payments_rows"] = one("select count(*) from payments")[0]
out["revenue_true"] = one("select sum(amount) from orders")[0]

# The innocent change: add payment method to the revenue report.
out["rows_after_join"] = one("select count(*) from orders o join payments p on p.order_id = o.order_id")[0]
out["revenue_after_join"] = one("select sum(o.amount) from orders o join payments p on p.order_id = o.order_id")[0]
out["after_over_true"] = round(out["revenue_after_join"] / out["revenue_true"], 3)
out["by_method_wrong"] = rows("""select p.method, sum(o.amount) from orders o join payments p on p.order_id = o.order_id
                                 group by p.method order by 2 desc""")

# Check 2: is the join key unique on the payments side?
out["order_ids_repeated_in_payments"] = one("select count(*) from (select order_id from payments group by order_id having count(*) > 1)")[0]
out["rows_per_order_distribution"] = rows("""select n, count(*) from (select order_id, count(*) n from payments group by order_id)
                                             group by n order by n""")

# Fix A: filter to the one row per order that means 'paid', and prove it is unique.
out["captured_repeats"] = one("""select count(*) from (select order_id from payments where status = 'captured'
                                 group by order_id having count(*) > 1)""")[0]
out["rows_fix_filter"] = one("""select count(*) from orders o join payments p on p.order_id = o.order_id and p.status = 'captured'""")[0]
out["revenue_fix_filter"] = one("""select sum(o.amount) from orders o join payments p on p.order_id = o.order_id and p.status = 'captured'""")[0]

# Fix B: aggregate payments to one row per order first, then join.
out["revenue_fix_aggregate_first"] = one("""
    with pay as (select order_id, max(case when status = 'captured' then method end) as paid_method,
                        count(*) as attempts
                 from payments group by order_id)
    select sum(o.amount) from orders o join pay on pay.order_id = o.order_id""")[0]
out["by_method_right"] = rows("""
    with pay as (select order_id, max(case when status = 'captured' then method end) as paid_method
                 from payments group by order_id)
    select paid_method, sum(o.amount) from orders o join pay on pay.order_id = o.order_id
    group by paid_method order by 2 desc""")

# One order with a failed attempt, for the drawing
ex = one("select order_id from payments where status = 'failed' order by order_id limit 1")[0]
out["example_order"] = rows(f"select order_id, amount from orders where order_id = {ex}")[0]
out["example_payments"] = rows(f"select method, status from payments where order_id = {ex} order by payment_id")

Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
