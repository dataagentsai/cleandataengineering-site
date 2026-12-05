"""The pipeline that ran green for 30 days and loaded nothing: a tiny measured example.

Python's built-in sqlite3 only (no Spark, no installs). Run:  python3 _writing/bench/green-pipeline-loaded-nothing.py
Writes green-pipeline-loaded-nothing.json next to this file.

The story: a source system drops one file of orders per day into a folder. The nightly job reads
"orders/" and appends to bronze. On day 12 the source team starts writing to "orders_v2/" instead.
The job keeps reading "orders/", finds nothing new, appends 0 rows and exits successfully.
We run 30 nightly loads and, after each one, four checks:
  1. job status          : did the job finish without an error?
  2. table not empty     : SELECT COUNT(*) > 0 on the whole bronze table (a common, weak check)
  3. rows loaded today   : rows appended by this run >= 50% of the trailing 7-day average
  4. freshness           : newest order in bronze is less than 24 hours old at check time
"""
import json
import random
import sqlite3
import time
from datetime import datetime, timedelta
from pathlib import Path

DAYS, MOVE_DAY = 30, 12
START = datetime(2026, 11, 1)
random.seed(42)

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE landing (folder TEXT, file_day INTEGER, order_id INTEGER, order_ts TEXT, amount REAL);
CREATE TABLE bronze_orders (order_id INTEGER, order_ts TEXT, amount REAL, load_day INTEGER);
CREATE TABLE load_log (load_day INTEGER, status TEXT, rows_loaded INTEGER);
""")

# the source writes one day of orders per file; from MOVE_DAY on it writes to a new folder
oid = 0
for day in range(1, DAYS + 1):
    folder = "orders/" if day < MOVE_DAY else "orders_v2/"
    rows = []
    for _ in range(random.randint(900, 1300)):
        oid += 1
        ts = START + timedelta(days=day - 1, seconds=random.randint(0, 86399))
        rows.append((folder, day, oid, ts.isoformat(sep=" "), round(random.uniform(150, 2500), 2)))
    db.executemany("INSERT INTO landing VALUES (?,?,?,?,?)", rows)


def nightly_job(day):
    """Reads yesterday's file from the folder it was configured with. Never raises when the folder is empty."""
    cur = db.execute("""INSERT INTO bronze_orders
                        SELECT order_id, order_ts, amount, ? FROM landing WHERE folder = 'orders/' AND file_day = ?""",
                     (day, day))
    db.execute("INSERT INTO load_log VALUES (?, 'SUCCEEDED', ?)", (day, cur.rowcount))
    return "SUCCEEDED", cur.rowcount


results = []
t0 = time.perf_counter()
for day in range(1, DAYS + 1):
    status, loaded = nightly_job(day)
    check_time = START + timedelta(days=day, hours=2)          # checks run at 02:00 the next morning
    total = db.execute("SELECT COUNT(*) FROM bronze_orders").fetchone()[0]
    avg7 = db.execute("""SELECT AVG(rows_loaded) FROM load_log
                         WHERE load_day BETWEEN ? AND ?""", (day - 7, day - 1)).fetchone()[0]
    newest = db.execute("SELECT MAX(order_ts) FROM bronze_orders").fetchone()[0]
    age_h = (check_time - datetime.fromisoformat(newest)).total_seconds() / 3600
    results.append({
        "day": day,
        "job_status": status,
        "rows_loaded": loaded,
        "bronze_total_rows": total,
        "trailing_7day_avg": round(avg7, 1) if avg7 is not None else None,
        "newest_order": newest,
        "newest_order_age_hours": round(age_h, 1),
        "check_table_not_empty": "pass" if total > 0 else "FAIL",
        "check_rows_loaded_vs_avg": "pass" if avg7 is None or loaded >= 0.5 * avg7 else "FAIL",
        "check_freshness_24h": "pass" if age_h < 24 else "FAIL",
    })
elapsed_ms = (time.perf_counter() - t0) * 1000


def first_fail(key):
    return next((r["day"] for r in results if r[key] == "FAIL"), None)


summary = {
    "days": DAYS,
    "source_moved_on_day": MOVE_DAY,
    "orders_written_by_source": oid,
    "orders_in_bronze_after_30_days": results[-1]["bronze_total_rows"],
    "days_with_zero_rows_loaded": sum(1 for r in results if r["rows_loaded"] == 0),
    "job_succeeded_days": sum(1 for r in results if r["job_status"] == "SUCCEEDED"),
    "table_not_empty_pass_days": sum(1 for r in results if r["check_table_not_empty"] == "pass"),
    "first_fail_day": {
        "job_status": None,
        "table_not_empty": first_fail("check_table_not_empty"),
        "rows_loaded_vs_avg": first_fail("check_rows_loaded_vs_avg"),
        "freshness_24h": first_fail("check_freshness_24h"),
    },
    "fail_days": {k: sum(1 for r in results if r["check_" + k] == "FAIL")
                  for k in ("table_not_empty", "rows_loaded_vs_avg", "freshness_24h")},
    "last_fail_day_rows_loaded_vs_avg": max((r["day"] for r in results if r["check_rows_loaded_vs_avg"] == "FAIL"), default=None),
    "newest_order_age_hours_on_day_30": results[-1]["newest_order_age_hours"],
    "elapsed_ms_all_30_loads_and_checks": round(elapsed_ms, 1),
}

out = {
    "what": "30 nightly loads into SQLite; the source moves to a new folder on day 12; four checks after each load",
    "how": "python3 _writing/bench/green-pipeline-loaded-nothing.py (Python sqlite3, in memory, one run, random seed 42)",
    "machine": "laptop, Apple M2, 8 GB RAM",
    "notes": "Order counts per day are random (seed 42) between 900 and 1,300. The job never raises on an empty folder, "
             "which is the default behaviour of most 'read every file in this folder' loaders.",
    "summary": summary,
    "days": results,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
print(json.dumps(summary, indent=2))
