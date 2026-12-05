"""Post: Broadcast join vs sort-merge join at three sizes.

A 5,000,000-row fact table joins a dimension of 10,000, 500,000 and 3,000,000 rows (each row ~80 bytes), once with a
broadcast hint and once forced to sort-merge. Each size runs in its own Spark process (1 GB heap), so a broadcast that
runs out of memory cannot spoil the next run. Measured: time, shuffle bytes, and whether it finished.
"""
import json
import subprocess
import sys
from pathlib import Path

from _spark import measure, save, session

SIZES = [10_000, 500_000, 3_000_000]


def one(dim_rows, how):
    from pyspark.sql import functions as F
    spark = session(f"join-{how}-{dim_rows}", conf={"spark.sql.autoBroadcastJoinThreshold": "-1", "spark.sql.shuffle.partitions": "64",
                                                    "spark.sql.join.preferSortMergeJoin": "true"})
    fact = (spark.range(0, 5_000_000, numPartitions=16).withColumn("k", (F.col("id") * 31) % dim_rows)
            .withColumn("amount", (F.col("id") % 997).cast("double")))
    dim = (spark.range(0, dim_rows, numPartitions=8).withColumnRenamed("id", "k")
           .withColumn("label", F.sha2(F.col("k").cast("string"), 256)))
    d = F.broadcast(dim) if how == "broadcast" else dim
    q = lambda: fact.join(d, "k").groupBy((F.col("k") % 10).alias("b")).agg(F.sum("amount"), F.max("label")).collect()  # noqa: E731
    q()
    runs = [measure(spark, q) for _ in range(3)]          # three timed runs; the median is reported
    runs.sort(key=lambda r: r[1])
    res, secs, stages = runs[1]
    all_secs = [r[1] for r in runs]
    dim_bytes = dim.select(F.sum(F.length("label") + 8)).first()[0]
    plan = q.__self__ if False else fact.join(d, "k")._jdf.queryExecution().executedPlan().toString()
    spark.stop()
    return {"seconds": secs, "all_seconds": all_secs, "shuffle_write_bytes": sum(s["shuffle_write_bytes"] for s in stages),
            "join": "BroadcastHashJoin" if "BroadcastHashJoin" in plan else "SortMergeJoin" if "SortMergeJoin" in plan else "?",
            "dim_bytes": dim_bytes, "finished": True}


if __name__ == "__main__":
    if len(sys.argv) == 4:
        Path(sys.argv[3]).write_text(json.dumps(one(int(sys.argv[1]), sys.argv[2])))
        sys.exit(0)
    out = []
    here = Path(__file__).resolve().parent
    for rows in SIZES:
        for how in ("broadcast", "sortmerge"):
            tmp = here / f".j-{rows}-{how}.json"
            p = subprocess.run([sys.executable, __file__, str(rows), how, str(tmp)], capture_output=True, text=True, timeout=900)
            if p.returncode == 0 and tmp.exists():
                r = json.loads(tmp.read_text())
                tmp.unlink()
            else:
                lines = [l.strip() for l in (p.stdout + p.stderr).splitlines() if not l.strip().startswith("at ")]
                keys = ("OutOfMemoryError", "Not enough memory", "maxResultSize", "Exception:", "Error:")
                err = next((l for k in keys for l in lines if k in l and "WARN" not in l), f"process failed, exit code {p.returncode}")
                r = {"finished": False, "error": err[:200]}
            r.update({"dim_rows": rows, "how": how})
            out.append(r)
            print(rows, how, r.get("seconds"), r.get("join"), r.get("shuffle_write_bytes"), r.get("error", ""))
    save("broadcast_vs_smj", {"fact_rows": 5_000_000, "sizes": SIZES, "heap": "1g", "cores": 4, "runs": out,
                              "note": "Median of three timed runs after one warm-up. Sizes are scaled to a laptop with a 1 GB driver; on a cluster the crossover moves with executor and driver memory."})
