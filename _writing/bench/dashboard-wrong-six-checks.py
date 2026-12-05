"""Your dashboard is wrong and nobody knows: which of six checks catches which planted error.

Python's built-in sqlite3 only (no Spark, no installs). Run:  python3 _writing/bench/dashboard-wrong-six-checks.py
Writes dashboard-wrong-six-checks.json next to this file.

A small pipeline: landing files -> bronze -> silver orders -> gold fact (orders joined to customers) -> one
semantic metric, "net revenue" (completed orders only), which the board dashboard shows for November.
We build it clean once, then plant one error at a time and run the same six checks:
  1 freshness     : newest order in bronze is less than 24 hours old at report time (1 Dec, 09:00)
  2 duplicates    : no order_id appears twice in silver
  3 key unique    : customer_id is unique in the customer table before the join
  4 reconcile     : gold has the same row count and amount total as silver
  5 metric test   : the net revenue definition gives the hand-worked answer on a tiny fixed test set
  6 range         : average order value on the dashboard is between Rs 200 and Rs 3,000
"""
import json
import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

REPORT_TIME = datetime(2026, 12, 1, 9, 0)
GOOD_METRIC = "SELECT SUM(amount) FROM {t} WHERE status = 'completed'"
SCENARIOS = {
    "clean": "nothing planted",
    "fan_out": "25 customers who moved city get a second row in the customer table (no end date on the old row)",
    "resent_file": "the source re-sends the 15 November file, so its orders land twice",
    "paise": "from 20 November the source sends amounts in paise instead of rupees",
    "stale": "the files for 28, 29 and 30 November never arrive",
    "definition_drift": "someone edits net revenue and drops the 'completed only' filter",
}


def make_source(seed=7):
    rnd = random.Random(seed)
    customers = [(c, rnd.choice(["Pune", "Mumbai", "Bengaluru", "Delhi", "Chennai"])) for c in range(1, 301)]
    orders, oid = [], 0
    for day in range(1, 31):
        for _ in range(rnd.randint(60, 90)):
            oid += 1
            ts = datetime(2026, 11, day) + timedelta(seconds=rnd.randint(0, 86399))
            status = "cancelled" if rnd.random() < 0.08 else "completed"
            orders.append([day, oid, rnd.randint(1, 300), ts.isoformat(sep=" "), round(rnd.uniform(200, 2500), 2), status])
    return customers, orders


def run(scenario):
    customers, orders = make_source()
    if scenario == "fan_out":
        movers = random.Random(1).sample(customers, 25)
        customers = customers + [(c, "Sydney") for c, _ in movers]
    if scenario == "resent_file":
        orders = orders + [list(o) for o in orders if o[0] == 15]
    if scenario == "paise":
        for o in orders:
            if o[0] >= 20:
                o[4] = round(o[4] * 100)
    if scenario == "stale":
        orders = [o for o in orders if o[0] < 28]
    metric_sql = "SELECT SUM(amount) FROM {t}" if scenario == "definition_drift" else GOOD_METRIC

    db = sqlite3.connect(":memory:")
    db.executescript("""
      CREATE TABLE bronze_orders (file_day INT, order_id INT, customer_id INT, order_ts TEXT, amount REAL, status TEXT);
      CREATE TABLE dim_customer (customer_id INT, city TEXT);""")
    db.executemany("INSERT INTO bronze_orders VALUES (?,?,?,?,?,?)", orders)
    db.executemany("INSERT INTO dim_customer VALUES (?,?)", customers)
    db.executescript("""
      CREATE TABLE silver_orders AS SELECT order_id, customer_id, order_ts, amount, status FROM bronze_orders;
      CREATE TABLE gold_sales AS SELECT o.*, c.city FROM silver_orders o JOIN dim_customer c USING (customer_id);""")

    q = lambda sql: db.execute(sql).fetchone()[0]
    net_revenue = q(metric_sql.format(t="gold_sales"))
    completed = q("SELECT COUNT(*) FROM gold_sales WHERE status = 'completed'")
    aov = net_revenue / completed

    newest = datetime.fromisoformat(q("SELECT MAX(order_ts) FROM bronze_orders"))
    age_h = (REPORT_TIME - newest).total_seconds() / 3600
    dupes = q("SELECT COUNT(*) FROM (SELECT order_id FROM silver_orders GROUP BY order_id HAVING COUNT(*) > 1)")
    dup_keys = q("SELECT COUNT(*) FROM (SELECT customer_id FROM dim_customer GROUP BY customer_id HAVING COUNT(*) > 1)")
    s_rows, s_amt = db.execute("SELECT COUNT(*), ROUND(SUM(amount), 2) FROM silver_orders").fetchone()
    g_rows, g_amt = db.execute("SELECT COUNT(*), ROUND(SUM(amount), 2) FROM gold_sales").fetchone()

    # the metric test: a tiny fixed table where the right answer is worked out by hand
    db.executescript("""CREATE TABLE metric_fixture (order_id INT, amount REAL, status TEXT);
      INSERT INTO metric_fixture VALUES (1, 1000, 'completed'), (2, 500, 'completed'), (3, 700, 'cancelled');""")
    fixture_answer = q(metric_sql.format(t="metric_fixture"))

    checks = {
        "1_freshness": {"pass": age_h < 24, "seen": f"newest order {age_h:.1f} hours old"},
        "2_duplicates": {"pass": dupes == 0, "seen": f"{dupes} order ids appear more than once in silver"},
        "3_key_unique": {"pass": dup_keys == 0, "seen": f"{dup_keys} customer ids appear more than once"},
        "4_reconcile": {"pass": (s_rows, s_amt) == (g_rows, g_amt),
                        "seen": f"silver {s_rows} rows, Rs {s_amt:,.0f}; gold {g_rows} rows, Rs {g_amt:,.0f}"},
        "5_metric_test": {"pass": fixture_answer == 1500, "seen": f"fixture answer Rs {fixture_answer:,.0f} (expected Rs 1,500)"},
        "6_range": {"pass": 200 <= aov <= 3000, "seen": f"average order value Rs {aov:,.0f}"},
    }
    return {"planted": SCENARIOS[scenario], "dashboard_net_revenue_nov": round(net_revenue, 2),
            "average_order_value": round(aov, 2), "checks": checks,
            "fired": [k for k, v in checks.items() if not v["pass"]]}


results = {s: run(s) for s in SCENARIOS}
clean = results["clean"]["dashboard_net_revenue_nov"]
for r in results.values():
    r["dashboard_vs_clean_pct"] = round(100 * (r["dashboard_net_revenue_nov"] - clean) / clean, 1)

out = {
    "what": "one small order pipeline in SQLite, built clean and then with one planted error at a time; six checks run on each build",
    "how": "python3 _writing/bench/dashboard-wrong-six-checks.py (Python sqlite3, in memory, random seed 7)",
    "machine": "laptop, Apple M2, 8 GB RAM",
    "notes": "November orders: 60 to 90 per day, Rs 200 to Rs 2,500 each, about 8% cancelled, 300 customers. "
             "Silver is a plain copy of bronze on purpose, so the duplicates check is what enforces one row per order.",
    "results": results,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
for s, r in results.items():
    print(f"{s:17} Rs {r['dashboard_net_revenue_nov']:>14,.0f} ({r['dashboard_vs_clean_pct']:+6.1f}%)  fired: {', '.join(r['fired']) or '-'}")
