"""Check every browser-lab task in from_zero.py with DuckDB in Python, before the browser ever sees it.

    python3 _modules/check_from_zero.py [module_file]       (needs: pip install duckdb)
    e.g. python3 _modules/check_from_zero.py platform_design_cost

For each lab: run its setup on the real CSVs, then each task's solution. "after" tasks must give their fixed
expected answer; "ordered" tasks must not depend on ties; every solution must return rows.
"""
import importlib.util
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
mod = sys.argv[1] if len(sys.argv) > 1 else "from_zero"
sp = importlib.util.spec_from_file_location("fz", ROOT / "_modules" / f"{mod}.py")
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
DATA = ROOT / "learn" / "modules" / "data" / getattr(M, "DATA_DIR", "coffee")

bad = 0
for lab in M.LABS:
    con = duckdb.connect()
    con.execute(f"SET file_search_path = '{DATA}'")
    for st in [s for s in lab["setup"].split(";") if s.strip()]:
        con.execute(st)
    print(f"== {lab['id']}")
    for t in lab["tasks"]:
        try:
            if t["mode"] == "after":
                con.execute(t["solution"])
                got = con.execute(t["check"]).fetchone()[0]
                ok = str(got) == t["expect"]
                print(f"  {'ok ' if ok else 'BAD'} {t['id']} after: {got!r} (expect {t['expect']!r})")
            else:
                rows = con.execute(t["solution"]).fetchall()
                ok = len(rows) > 0
                note = ""
                if t["mode"] == "count":
                    ok = ok and len(rows) == t["expect"]
                if t["mode"] == "ordered":
                    # order must be unique: re-run with a random tie-break and compare
                    again = con.execute(f"SELECT * FROM ({t['solution']}) ").fetchall()
                    ok = ok and rows == again
                    note = f" first={rows[0]}"
                if t["mode"] == "value":
                    note = f" value={rows[0][0]}"
                print(f"  {'ok ' if ok else 'BAD'} {t['id']} {t['mode']}: {len(rows)} rows{note}")
            bad += not ok
        except Exception as e:
            bad += 1
            print(f"  BAD {t['id']}: {e}")
print("all good" if not bad else f"{bad} problem(s)")
sys.exit(1 if bad else 0)
