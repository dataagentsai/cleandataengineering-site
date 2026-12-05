"""Post: Text-to-SQL vs a semantic layer: we asked 50 questions both ways. (Also the source of real failures for the Genie post.)

A made-up sales database in SQLite (standard library): customers, products, orders, order_lines, returns, with the traps
real data has: cancelled orders, line discounts, returns, an April-to-March financial year, and a one-to-many join.
Both ways get the SAME written business glossary. The difference is only what the model is allowed to produce:
  A  text_to_sql    the model writes SQL itself
  B  semantic       the model picks metrics, group-bys and filters from a fixed list (JSON); code compiles the SQL
Every answer is compared with a hand-written correct SQL answer (GOLD), written separately from both ways.
Model: openai/gpt-oss-120b (open weights) on Groq's free tier, temperature 0. The key is read from an .env file, never printed.
"""
import json
import random
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = "openai/gpt-oss-120b"
ENV = Path.home() / "LearnLangGraph" / ".env"

# ------------------------------------------------------------------ data
CITIES = ["Pune", "Mumbai", "Bengaluru", "Delhi", "Chennai", "Hyderabad", "Sydney", "Dubai"]
SEGMENTS = ["consumer", "small business", "enterprise"]
CATEGORIES = ["shoes", "bags", "watches", "phones", "books", "kitchen"]


def build_db():
    rnd = random.Random(42)
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT, segment TEXT, signup_date TEXT);
    CREATE TABLE products (product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, list_price REAL);
    CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, status TEXT, channel TEXT);
    CREATE TABLE order_lines (order_id INTEGER, line_no INTEGER, product_id INTEGER, qty INTEGER, unit_price REAL, discount REAL,
                              PRIMARY KEY (order_id, line_no));
    CREATE TABLE returns (order_id INTEGER, line_no INTEGER, return_date TEXT, qty INTEGER, PRIMARY KEY (order_id, line_no));
    """)
    for c in range(1, 501):
        db.execute("INSERT INTO customers VALUES (?,?,?,?,?)", (c, f"Customer {c}", rnd.choice(CITIES), rnd.choice(SEGMENTS),
                                                               f"{rnd.choice([2023, 2024, 2025])}-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}"))
    for p in range(1, 61):
        db.execute("INSERT INTO products VALUES (?,?,?,?)", (p, f"Product {p}", CATEGORIES[p % 6], float(rnd.choice([199, 499, 999, 1999, 4999]))))
    oid = 0
    for _ in range(12000):
        oid += 1
        y = rnd.choice([2024, 2025, 2026]) if rnd.random() < 0.9 else 2025
        m = rnd.randint(1, 3) if y == 2026 else rnd.randint(1, 12)
        status = rnd.choices(["delivered", "shipped", "cancelled"], [80, 12, 8])[0]
        db.execute("INSERT INTO orders VALUES (?,?,?,?,?)", (oid, rnd.randint(1, 500), f"{y}-{m:02d}-{rnd.randint(1, 28):02d}", status,
                                                             rnd.choice(["web", "app", "store"])))
        for ln in range(1, rnd.randint(1, 4) + 1):
            p = rnd.randint(1, 60)
            price = db.execute("SELECT list_price FROM products WHERE product_id=?", (p,)).fetchone()[0]
            qty = rnd.randint(1, 3)
            db.execute("INSERT INTO order_lines VALUES (?,?,?,?,?,?)", (oid, ln, p, qty, price, rnd.choice([0, 0, 0, 0.1, 0.2])))
            if status == "delivered" and rnd.random() < 0.06:
                db.execute("INSERT INTO returns VALUES (?,?,?,?)", (oid, ln, f"{y}-{m:02d}-28", rnd.randint(1, qty)))
    db.commit()
    return db


SCHEMA = """customers(customer_id, name, city, segment, signup_date)       -- one row per customer; segment is consumer, small business or enterprise
products(product_id, name, category, list_price)                 -- category is shoes, bags, watches, phones, books or kitchen
orders(order_id, customer_id, order_date, status, channel)       -- order_date 'YYYY-MM-DD'; status delivered, shipped or cancelled; channel web, app or store
order_lines(order_id, line_no, product_id, qty, unit_price, discount)  -- one row per product in an order; discount is a fraction, e.g. 0.1
returns(order_id, line_no, return_date, qty)                     -- at most one row per order line; qty returned"""

GLOSSARY = """Business glossary (the company's agreed definitions):
- Revenue = sum of qty * unit_price * (1 - discount) over order lines, excluding cancelled orders. Returns do NOT reduce revenue.
- Orders = number of distinct orders, excluding cancelled orders.
- Average order value (AOV) = revenue / orders.
- Units = sum of qty over order lines, excluding cancelled orders.
- Returned units = sum of returns.qty. Return rate = returned units / units.
- Buying customers = number of distinct customers with at least one non-cancelled order.
- Cancelled orders = number of distinct orders with status 'cancelled'.
- The financial year runs April to March: FY 2025-26 is 2025-04-01 to 2026-03-31.
- "Sales", "turnover" and "how much we made" all mean revenue."""

# ------------------------------------------------------------------ the semantic layer (way B)
BASE = """FROM order_lines l JOIN orders o ON o.order_id = l.order_id JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = l.product_id LEFT JOIN returns r ON r.order_id = l.order_id AND r.line_no = l.line_no"""
METRICS = {  # name: (SQL expression at order-line grain, includes cancelled orders?)
    "revenue": ("SUM(l.qty * l.unit_price * (1 - l.discount))", False),
    "orders": ("COUNT(DISTINCT o.order_id)", False),
    "aov": ("SUM(l.qty * l.unit_price * (1 - l.discount)) / COUNT(DISTINCT o.order_id)", False),
    "units": ("SUM(l.qty)", False),
    "returned_units": ("COALESCE(SUM(r.qty), 0)", False),
    "return_rate": ("1.0 * COALESCE(SUM(r.qty), 0) / SUM(l.qty)", False),
    "buying_customers": ("COUNT(DISTINCT o.customer_id)", False),
    "cancelled_orders": ("COUNT(DISTINCT CASE WHEN o.status = 'cancelled' THEN o.order_id END)", True),
}
DIMS = {
    "city": "c.city", "segment": "c.segment", "category": "p.category", "channel": "o.channel", "status": "o.status",
    "product": "p.name", "customer": "c.name", "order_date": "o.order_date",
    "year": "substr(o.order_date, 1, 4)", "month": "substr(o.order_date, 1, 7)",
    "quarter": "substr(o.order_date, 1, 4) || '-Q' || ((CAST(substr(o.order_date, 6, 2) AS INTEGER) + 2) / 3)",
    "fiscal_year": "CASE WHEN CAST(substr(o.order_date, 6, 2) AS INTEGER) >= 4 THEN 'FY ' || substr(o.order_date, 1, 4) || '-' || substr(CAST(substr(o.order_date, 1, 4) + 1 AS TEXT), 3, 2) "
                   "ELSE 'FY ' || CAST(substr(o.order_date, 1, 4) - 1 AS TEXT) || '-' || substr(o.order_date, 3, 2) END",
}
SEMANTIC_DOC = ("Metrics: " + ", ".join(METRICS) + ".\nDimensions (for group_by and filters): " + ", ".join(DIMS) +
                ".\nDimension values: year '2025'; month '2025-03'; quarter '2025-Q4'; fiscal_year 'FY 2025-26'; order_date 'YYYY-MM-DD'.")


def compile_semantic(spec):
    ms = spec.get("metrics") or []
    if not ms or any(m not in METRICS for m in ms):
        raise ValueError(f"unknown metric in {ms}")
    gb = spec.get("group_by") or []
    if any(g not in DIMS for g in gb):
        raise ValueError(f"unknown dimension in {gb}")
    where = [] if any(METRICS[m][1] for m in ms) else ["o.status <> 'cancelled'"]
    for f in spec.get("filters") or []:
        col, op, v = DIMS[f["field"]], f.get("op", "="), f.get("value")
        q = lambda x: "'" + str(x).replace("'", "''") + "'"  # noqa: E731
        if op == "in":
            where.append(f"{col} IN ({', '.join(q(x) for x in v)})")
        elif op == "between":
            where.append(f"{col} BETWEEN {q(v[0])} AND {q(v[1])}")
        elif op in ("=", ">=", "<=", ">", "<", "<>"):
            where.append(f"{col} {op} {q(v)}")
        else:
            raise ValueError(f"bad op {op}")
    sel = [f"{DIMS[g]} AS {g}" for g in gb] + [f"{METRICS[m][0]} AS {m}" for m in ms]
    sql = f"SELECT {', '.join(sel)} {BASE}" + (f" WHERE {' AND '.join(where)}" if where else "")
    if gb:
        sql += " GROUP BY " + ", ".join(DIMS[g] for g in gb)
    ob = spec.get("order_by")
    if ob:
        sql += f" ORDER BY {ob['field']} {'DESC' if ob.get('desc') else 'ASC'}"
    if spec.get("limit"):
        sql += f" LIMIT {int(spec['limit'])}"
    return sql


# ------------------------------------------------------------------ 50 questions with hand-written correct answers
REV = "SUM(l.qty * l.unit_price * (1 - l.discount))"
J = "FROM order_lines l JOIN orders o ON o.order_id = l.order_id"
JC = J + " JOIN customers c ON c.customer_id = o.customer_id"
JP = J + " JOIN products p ON p.product_id = l.product_id"
NC = "o.status <> 'cancelled'"
Y25 = "o.order_date BETWEEN '2025-01-01' AND '2025-12-31'"
FY25 = "o.order_date BETWEEN '2025-04-01' AND '2026-03-31'"
GOLD = [  # (question, gold SQL, ordered?)
    ("What was total revenue in 2025?", f"SELECT {REV} {J} WHERE {NC} AND {Y25}", False),
    ("How much did we make in FY 2025-26?", f"SELECT {REV} {J} WHERE {NC} AND {FY25}", False),
    ("How many orders did we get in 2025?", f"SELECT COUNT(*) FROM orders o WHERE {NC} AND {Y25}", False),
    ("What was the average order value in 2025?", f"SELECT {REV} / COUNT(DISTINCT o.order_id) {J} WHERE {NC} AND {Y25}", False),
    ("Revenue by city for 2025.", f"SELECT c.city, {REV} {JC} WHERE {NC} AND {Y25} GROUP BY c.city", False),
    ("Which 3 cities had the highest revenue in 2025?", f"SELECT c.city, {REV} AS r {JC} WHERE {NC} AND {Y25} GROUP BY c.city ORDER BY r DESC LIMIT 3", True),
    ("Total revenue by product category, all time.", f"SELECT p.category, {REV} {JP} WHERE {NC} GROUP BY p.category", False),
    ("Monthly revenue for 2025.", f"SELECT substr(o.order_date,1,7), {REV} {J} WHERE {NC} AND {Y25} GROUP BY 1", False),
    ("How many different customers bought something in 2025?", f"SELECT COUNT(DISTINCT o.customer_id) FROM orders o WHERE {NC} AND {Y25}", False),
    ("Revenue from the app channel in Q4 2025.", f"SELECT {REV} {J} WHERE {NC} AND o.channel='app' AND o.order_date BETWEEN '2025-10-01' AND '2025-12-31'", False),
    ("Which product category sold the most units in 2025?", f"SELECT p.category, SUM(l.qty) AS u {JP} WHERE {NC} AND {Y25} GROUP BY p.category ORDER BY u DESC LIMIT 1", True),
    ("What was the return rate in 2025?", f"SELECT 1.0*COALESCE(SUM(r.qty),0)/SUM(l.qty) {J} LEFT JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} AND {Y25}", False),
    ("Revenue in Pune in March 2025.", f"SELECT {REV} {JC} WHERE {NC} AND c.city='Pune' AND o.order_date BETWEEN '2025-03-01' AND '2025-03-31'", False),
    ("Number of orders by customer segment in 2025.", f"SELECT c.segment, COUNT(DISTINCT o.order_id) FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE {NC} AND {Y25} GROUP BY c.segment", False),
    ("How many orders were cancelled in 2025?", f"SELECT COUNT(*) FROM orders o WHERE o.status='cancelled' AND {Y25}", False),
    ("Enterprise revenue in FY 2024-25.", f"SELECT {REV} {JC} WHERE {NC} AND c.segment='enterprise' AND o.order_date BETWEEN '2024-04-01' AND '2025-03-31'", False),
    ("Units sold per channel in 2024.", f"SELECT o.channel, SUM(l.qty) {J} WHERE {NC} AND o.order_date BETWEEN '2024-01-01' AND '2024-12-31' GROUP BY o.channel", False),
    ("Turnover by quarter for 2025.", f"SELECT substr(o.order_date,1,4)||'-Q'||((CAST(substr(o.order_date,6,2) AS INTEGER)+2)/3), {REV} {J} WHERE {NC} AND {Y25} GROUP BY 1", False),
    ("Average order value by channel in 2025.", f"SELECT o.channel, {REV}/COUNT(DISTINCT o.order_id) {J} WHERE {NC} AND {Y25} GROUP BY o.channel", False),
    ("How many units were returned in 2025?", f"SELECT COALESCE(SUM(r.qty),0) {J} JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} AND {Y25}", False),
    # labels for financial years vary ("FY 2024-25", "2024-25"), so this answer is graded on the numbers only
    ("Revenue by fiscal year.", f"SELECT {REV} {J} WHERE {NC} GROUP BY CASE WHEN CAST(substr(o.order_date,6,2) AS INTEGER)>=4 "
     "THEN substr(o.order_date,1,4) ELSE CAST(substr(o.order_date,1,4)-1 AS TEXT) END", False),
    ("Which channel had the most buying customers in 2025?", f"SELECT o.channel, COUNT(DISTINCT o.customer_id) AS n FROM orders o WHERE {NC} AND {Y25} GROUP BY o.channel ORDER BY n DESC LIMIT 1", True),
    ("Return rate by product category in 2025.", f"SELECT p.category, 1.0*COALESCE(SUM(r.qty),0)/SUM(l.qty) {JP} LEFT JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} AND {Y25} GROUP BY p.category", False),
    ("Sales of watches in 2025.", f"SELECT {REV} {JP} WHERE {NC} AND p.category='watches' AND {Y25}", False),
    ("How many orders did Sydney customers place in FY 2025-26?", f"SELECT COUNT(DISTINCT o.order_id) FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE {NC} AND c.city='Sydney' AND {FY25}", False),
    ("Top 5 products by revenue in 2025.", f"SELECT p.name, {REV} AS r {JP} WHERE {NC} AND {Y25} GROUP BY p.name ORDER BY r DESC LIMIT 5", True),
    ("Revenue by segment and channel for 2025.", f"SELECT c.segment, o.channel, {REV} {JC} WHERE {NC} AND {Y25} GROUP BY c.segment, o.channel", False),
    ("Monthly order count for the first quarter of 2026.", f"SELECT substr(o.order_date,1,7), COUNT(*) FROM orders o WHERE {NC} AND o.order_date BETWEEN '2026-01-01' AND '2026-03-31' GROUP BY 1", False),
    ("What share of 2025 units were returned in Mumbai?", f"SELECT 1.0*COALESCE(SUM(r.qty),0)/SUM(l.qty) {JC} LEFT JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} AND c.city='Mumbai' AND {Y25}", False),
    ("Average order value for enterprise customers in 2025.", f"SELECT {REV}/COUNT(DISTINCT o.order_id) {JC} WHERE {NC} AND c.segment='enterprise' AND {Y25}", False),
    ("Revenue from shoes and bags together in 2024.", f"SELECT {REV} {JP} WHERE {NC} AND p.category IN ('shoes','bags') AND o.order_date BETWEEN '2024-01-01' AND '2024-12-31'", False),
    ("Number of cancelled orders by channel, all time.", "SELECT o.channel, COUNT(*) FROM orders o WHERE o.status='cancelled' GROUP BY o.channel", False),
    ("How much did store customers spend in December 2025?", f"SELECT {REV} {J} WHERE {NC} AND o.channel='store' AND o.order_date BETWEEN '2025-12-01' AND '2025-12-31'", False),
    ("Units sold by category in FY 2025-26.", f"SELECT p.category, SUM(l.qty) {JP} WHERE {NC} AND {FY25} GROUP BY p.category", False),
    ("Which city had the lowest revenue in 2025?", f"SELECT c.city, {REV} AS r {JC} WHERE {NC} AND {Y25} GROUP BY c.city ORDER BY r ASC LIMIT 1", True),
    ("Buying customers by segment in FY 2025-26.", f"SELECT c.segment, COUNT(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE {NC} AND {FY25} GROUP BY c.segment", False),
    ("Revenue for delivered orders only in 2025.", f"SELECT {REV} {J} WHERE o.status='delivered' AND {Y25}", False),
    ("What was revenue in 2024 compared with 2025? Give both years.", f"SELECT substr(o.order_date,1,4), {REV} {J} WHERE {NC} AND o.order_date BETWEEN '2024-01-01' AND '2025-12-31' GROUP BY 1", False),
    ("Average order value per month in 2025.", f"SELECT substr(o.order_date,1,7), {REV}/COUNT(DISTINCT o.order_id) {J} WHERE {NC} AND {Y25} GROUP BY 1", False),
    ("How many orders contained phones in 2025?", f"SELECT COUNT(DISTINCT o.order_id) {JP} WHERE {NC} AND p.category='phones' AND {Y25}", False),
    ("Revenue by city for enterprise customers in Q1 2026.", f"SELECT c.city, {REV} {JC} WHERE {NC} AND c.segment='enterprise' AND o.order_date BETWEEN '2026-01-01' AND '2026-03-31' GROUP BY c.city", False),
    ("Total units returned by category, all time.", f"SELECT p.category, SUM(r.qty) {JP} JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} GROUP BY p.category", False),
    ("What was the busiest month of 2025 by number of orders?", f"SELECT substr(o.order_date,1,7), COUNT(*) AS n FROM orders o WHERE {NC} AND {Y25} GROUP BY 1 ORDER BY n DESC LIMIT 1", True),
    ("Revenue per buying customer in 2025.", f"SELECT {REV}/COUNT(DISTINCT o.customer_id) {J} WHERE {NC} AND {Y25}", False),
    ("Web revenue by category in FY 2024-25.", f"SELECT p.category, {REV} {JP} WHERE {NC} AND o.channel='web' AND o.order_date BETWEEN '2024-04-01' AND '2025-03-31' GROUP BY p.category", False),
    ("How many orders in 2025 had more than one line?", f"SELECT COUNT(*) FROM (SELECT o.order_id FROM orders o JOIN order_lines l ON l.order_id=o.order_id WHERE {NC} AND {Y25} GROUP BY o.order_id HAVING COUNT(*)>1)", False),
    ("Revenue lost to discounts in 2025.", f"SELECT SUM(l.qty*l.unit_price*l.discount) {J} WHERE {NC} AND {Y25}", False),
    ("Top 3 customers by revenue in FY 2025-26.", f"SELECT c.name, {REV} AS r {JC} WHERE {NC} AND {FY25} GROUP BY c.name ORDER BY r DESC LIMIT 3", True),
    ("Return rate for the app channel in 2025.", f"SELECT 1.0*COALESCE(SUM(r.qty),0)/SUM(l.qty) {J} LEFT JOIN returns r ON r.order_id=l.order_id AND r.line_no=l.line_no WHERE {NC} AND o.channel='app' AND {Y25}", False),
    ("Revenue by month for Bengaluru in FY 2025-26.", f"SELECT substr(o.order_date,1,7), {REV} {JC} WHERE {NC} AND c.city='Bengaluru' AND {FY25} GROUP BY 1", False),
]
assert len(GOLD) == 50, len(GOLD)


# ------------------------------------------------------------------ the model
def key():
    return next(l.split("=", 1)[1].strip().strip('"\'') for l in ENV.read_text().splitlines() if l.startswith("GROQ_API_KEY"))


def ask(system, user, k):
    body = json.dumps({"model": MODEL, "temperature": 0, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}).encode()
    for attempt in range(8):
        req = urllib.request.Request("https://api.groq.com/openai/v1/chat/completions", data=body,
                                     headers={"Authorization": f"Bearer {k}", "Content-Type": "application/json", "User-Agent": "bench-client"})
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=120).read())
            return r["choices"][0]["message"]["content"], r.get("usage", {})
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503):
                time.sleep(min(60, 5 * (attempt + 1)))
                continue
            raise
    raise RuntimeError("rate limited too long")


SYS_A = ("You write SQLite SQL for a sales database. Reply with ONE SQL query only, no explanation, no code fences.\n\nTables:\n"
         + SCHEMA + "\n\n" + GLOSSARY)
SYS_B = ("You answer business questions by choosing from a semantic layer. You never write SQL. Reply with ONE JSON object only:\n"
         '{"metrics": [...], "group_by": [...], "filters": [{"field": ..., "op": "=|in|between|>=|<=", "value": ...}], '
         '"order_by": {"field": <a metric or dimension in the query>, "desc": true|false} or null, "limit": <number> or null}\n\n'
         + SEMANTIC_DOC + "\n\n" + GLOSSARY)


def strip(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    m = re.search(r"```(?:sql|json)?\s*(.*?)```", text, re.S)
    return (m.group(1) if m else text).strip().rstrip(";")


def norm(rows, ordered):
    out = [tuple(round(v, 2) if isinstance(v, float) else v for v in r) for r in rows]
    return out if ordered else sorted(out, key=repr)


def same(got, gold, ordered, question=""):
    """Fair grading: right when every label and every number of each correct row appears in the matching answer row.
    Extra columns (an id, a label) are fine. For "which ..." questions the label alone is enough, since that is what was asked."""
    if got is None or len(got) != len(gold):
        return False
    labels_only = question.lower().startswith(("which", "what was the busiest"))

    def parts(r):
        strs = {str(v) for v in r if isinstance(v, str)}
        nums = sorted(round(float(v), 2) for v in r if isinstance(v, (int, float)) and not isinstance(v, bool))
        return strs, nums

    def fits(g, w):
        gs, gn = parts(g)
        ws, wn = parts(w)
        if not gs <= ws:
            return False
        if labels_only and gs:
            return True
        pool = list(wn)
        for x in gn:
            hit = next((y for y in pool if abs(y - x) <= 0.011 + abs(x) * 1e-9), None)
            if hit is None:
                return False
            pool.remove(hit)
        return True
    g, w = list(gold), list(got)
    if ordered:
        return all(fits(a, b) for a, b in zip(g, w))
    remaining = list(w)
    for a in g:
        m = next((b for b in remaining if fits(a, b)), None)
        if m is None:
            return False
        remaining.remove(m)
    return True


def regrade():
    """Re-run every stored model output against the database and grade it again; no model calls."""
    db = build_db()
    data = json.loads((HERE / "text_to_sql.json").read_text())
    for r, (q, gold_sql, ordered) in zip(data["results"], GOLD):
        gold = db.execute(gold_sql).fetchall()
        r["gold"] = [list(x) for x in gold][:12]
        for way in ("text_to_sql", "semantic"):
            x = r[way]
            got, err = None, None
            try:
                sql = x["output"] if way == "text_to_sql" else compile_semantic(json.loads(x["output"]))
                got = db.execute(sql).fetchall()
            except Exception as e:  # noqa: BLE001
                err = f"{type(e).__name__}: {e}"[:200]
            x.update({"got": [list(y) for y in got][:12] if got is not None else None, "right": same(got, gold, ordered, q), "error": err})
    data["score"] = {w: sum(r[w]["right"] for r in data["results"]) for w in ("text_to_sql", "semantic")}
    data["grading"] = "right when every label and number of each correct row appears in the answer row; extra columns allowed; for 'which' questions the label alone counts"
    (HERE / "text_to_sql.json").write_text(json.dumps(data, indent=2, default=str) + "\n")
    return data


def main():
    db = build_db()
    k = key()
    results = []
    for i, (q, gold_sql, ordered) in enumerate(GOLD, 1):
        gold = db.execute(gold_sql).fetchall()
        row = {"n": i, "question": q, "gold": [list(r) for r in gold][:12], "ordered": ordered}
        for way, system in [("text_to_sql", SYS_A), ("semantic", SYS_B)]:
            out, usage = ask(system, q, k)
            gen, got, err = strip(out), None, None
            try:
                sql = gen if way == "text_to_sql" else compile_semantic(json.loads(gen))
                got = db.execute(sql).fetchall()
            except Exception as e:  # noqa: BLE001
                sql, err = (gen if way == "text_to_sql" else None), f"{type(e).__name__}: {e}"[:200]
            row[way] = {"output": gen[:900], "sql": (sql or "")[:900], "got": [list(r) for r in got][:12] if got is not None else None,
                        "right": same(got, gold, ordered, q), "error": err, "tokens": usage.get("total_tokens")}
        results.append(row)
        print(f"{i:2} A {'ok ' if row['text_to_sql']['right'] else 'BAD'}  B {'ok ' if row['semantic']['right'] else 'BAD'}  {q}")
    score = {w: sum(r[w]["right"] for r in results) for w in ("text_to_sql", "semantic")}
    data = {"slug": "text_to_sql", "model": MODEL, "provider": "Groq (free tier)", "temperature": 0, "questions": 50,
            "score": score, "tables": {"customers": 500, "products": 60, "orders": 12000},
            "both_ways_got": "the same schema description and business glossary", "results": results,
            "schema": SCHEMA, "glossary": GLOSSARY, "semantic_doc": SEMANTIC_DOC}
    (HERE / "text_to_sql.json").write_text(json.dumps(data, indent=2, default=str) + "\n")
    print("score", score, "wrote", HERE / "text_to_sql.json")


if __name__ == "__main__":
    if "--regrade" in sys.argv:
        d = regrade()
        print("score", d["score"])
    else:
        main()
