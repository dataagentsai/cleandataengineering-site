"""SCD types 1, 2 and 3 in one picture: one customer moves from Pune to Sydney.

The same customer dimension kept three ways in an in-memory sqlite3 database (Python standard library only),
the same two orders, and the "sales by city" report each way gives. Writes scd-types-in-one-picture.json.
Run: python3 _writing/bench/scd-types-in-one-picture.py
"""
import json
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
db.executescript("""
-- Type 1: overwrite. One row per customer; the old city is gone.
create table dim_customer_t1 (customer_id text primary key, name text, city text);
insert into dim_customer_t1 values ('C042', 'Asha', 'Pune');
update dim_customer_t1 set city = 'Sydney' where customer_id = 'C042';   -- the move, 1 July 2026

-- Type 2: new row. A surrogate key per version, with valid_from, valid_to and a current flag.
create table dim_customer_t2 (customer_key integer primary key, customer_id text, name text, city text,
                              valid_from text, valid_to text, is_current integer);
insert into dim_customer_t2 values (101, 'C042', 'Asha', 'Pune', '2024-01-15', '9999-12-31', 1);
update dim_customer_t2 set valid_to = '2026-06-30', is_current = 0 where customer_key = 101;  -- the move
insert into dim_customer_t2 values (102, 'C042', 'Asha', 'Sydney', '2026-07-01', '9999-12-31', 1);

-- Type 3: previous-value column. One row; room for exactly one old value.
create table dim_customer_t3 (customer_id text primary key, name text, current_city text, previous_city text, moved_on text);
insert into dim_customer_t3 values ('C042', 'Asha', 'Pune', null, null);
update dim_customer_t3 set previous_city = current_city, current_city = 'Sydney', moved_on = '2026-07-01'
 where customer_id = 'C042';

-- Orders. customer_key is looked up from the type 2 dimension when the order is loaded,
-- so it points at the version that was true on the order date.
create table fact_orders (order_id text, order_date text, customer_id text, customer_key integer, amount integer);
insert into fact_orders values ('O-1001', '2026-03-10', 'C042', 101, 4000);   -- before the move
insert into fact_orders values ('O-1002', '2026-09-15', 'C042', 102, 6500);   -- after the move
""")

rows = lambda sql: [list(r) for r in db.execute(sql).fetchall()]

out = {
    "what": "sqlite3 in memory, Python standard library, one run; one made-up customer and two made-up orders",
    "dim_t1": rows("select * from dim_customer_t1"),
    "dim_t2": rows("select * from dim_customer_t2 order by customer_key"),
    "dim_t3": rows("select * from dim_customer_t3"),
    "orders": rows("select order_id, order_date, amount from fact_orders"),
    # Where does the March order (before the move) land?
    "march_order_city_t1": rows("""select d.city from fact_orders f join dim_customer_t1 d using (customer_id)
                                   where f.order_id = 'O-1001'""")[0][0],
    "march_order_city_t2": rows("""select d.city from fact_orders f join dim_customer_t2 d using (customer_key)
                                   where f.order_id = 'O-1001'""")[0][0],
    "march_order_city_t3_current": rows("""select d.current_city from fact_orders f join dim_customer_t3 d using (customer_id)
                                           where f.order_id = 'O-1001'""")[0][0],
    # Sales by city for the year, each way
    "sales_by_city_t1": rows("""select d.city, sum(f.amount) from fact_orders f join dim_customer_t1 d using (customer_id)
                                group by d.city order by d.city"""),
    "sales_by_city_t2_as_was": rows("""select d.city, sum(f.amount) from fact_orders f join dim_customer_t2 d using (customer_key)
                                       group by d.city order by d.city"""),
    "sales_by_city_t2_as_is": rows("""select d.city, sum(f.amount) from fact_orders f
                                      join dim_customer_t2 d on d.customer_id = f.customer_id and d.is_current = 1
                                      group by d.city order by d.city"""),
    "sales_by_city_t2_wrong_join_on_customer_id": rows("""select d.city, sum(f.amount) from fact_orders f
                                      join dim_customer_t2 d on d.customer_id = f.customer_id
                                      group by d.city order by d.city"""),
    "total_sales": rows("select sum(amount) from fact_orders")[0][0],
    "sales_by_city_t3_current": rows("""select d.current_city, sum(f.amount) from fact_orders f join dim_customer_t3 d using (customer_id)
                                        group by d.current_city"""),
    "sales_by_city_t3_dated": rows("""select case when f.order_date < d.moved_on then d.previous_city else d.current_city end as city,
                                             sum(f.amount)
                                      from fact_orders f join dim_customer_t3 d using (customer_id)
                                      group by city order by city"""),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
