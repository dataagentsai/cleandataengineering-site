"""Which operations pull data to the Spark driver? A small, real PySpark run.

Run:  python demo.py            (needs pyspark; tested on PySpark 3.5.1, local mode, Python 3.9)
      python demo.py --oom      (also runs the real OutOfMemoryError case in a second, tiny-heap driver)

It writes results.json next to this file. The page shows the numbers from one run on a laptop.

Part 1 sets spark.driver.maxResultSize to 4 MB, so any action that ships more than 4 MB of results to the
driver is stopped by Spark's own guard. That makes the difference between "pulls to driver" and "stays on
executors" visible in seconds, without needing a huge dataset or a crash.
Part 2 (--oom) removes the guard and gives the driver a 512 MB heap (Spark's floor is about 450 MB), then collects
about 1.1 GB of rows (3,000,000 rows of 384 hex characters, in 4 partitions),
to show the real java.lang.OutOfMemoryError.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

os.environ["PYSPARK_PYTHON"] = sys.executable          # workers must run the same Python as the driver
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ.pop("SPARK_HOME", None)  # use the pip-installed Spark, not a system one

HERE = Path(__file__).resolve().parent
ROWS = 200_000          # 200,000 rows x ~210 bytes = about 42 MB of data
PARTS = 40              # 40 partitions of about 1 MB each
LIMIT = "4m"            # spark.driver.maxResultSize for part 1


KEYS = ("maxResultSize", "OutOfMemoryError", "Java heap space", "Exception:", "Error:")


def first_line(exc):
    """The useful line of a Spark error: the first line naming the cause, not the Py4J wrapper."""
    text = str(exc)
    for key in KEYS:
        for line in text.splitlines():
            line = line.strip()
            if key in line and "An error occurred while calling" not in line:
                return line[:240]
    return text.strip().splitlines()[0][:240] if text.strip() else type(exc).__name__


def part1():
    from pyspark.sql import SparkSession, functions as F

    spark = (SparkSession.builder.master("local[4,3]").appName("driver-oom-demo")   # 4 cores, retry a task up to 3 times
             .config("spark.python.worker.reuse", "false")   # a killed job must not leave a broken worker for the next case
             .config("spark.driver.memory", "1g")
             .config("spark.driver.maxResultSize", LIMIT)
             .config("spark.sql.shuffle.partitions", "8")
             .config("spark.sql.adaptive.enabled", "false")      # keep plans simple and repeatable
             .config("spark.sql.autoBroadcastJoinThreshold", "-1")
             .config("spark.ui.enabled", "false")
             .getOrCreate())
    spark.sparkContext.setLogLevel("OFF")

    big = (spark.range(0, ROWS, numPartitions=PARTS)
           .withColumn("region", F.element_at(F.array(*[F.lit(r) for r in ["North", "South", "East", "West"]]), (F.col("id") % 4 + 1).cast("int")))
           .withColumn("amount", (F.col("id") % 997).cast("double"))
           .withColumn("note", F.concat(F.sha2(F.col("id").cast("string"), 256), F.sha2(F.col("id").cast("string"), 512)))  # 192 hex chars, hard to compress
           .cache())
    big.count()
    small = spark.createDataFrame([("North", "N"), ("South", "S"), ("East", "E"), ("West", "W")], ["region", "code"])
    out_dir = tempfile.mkdtemp(prefix="driver_oom_")

    def it_all():
        n = 0
        for _ in big.toLocalIterator():
            n += 1
        return f"{n:,} rows, one partition at a time"

    def write_it():
        big.write.mode("overwrite").parquet(os.path.join(out_dir, "big"))
        return "written by executors"

    def bcast_big():
        # the aggregate reads note2, so the whole text column must travel to the driver to be broadcast
        other = big.select("id", F.col("note").alias("note2"))
        return big.join(F.broadcast(other), "id").agg(F.max("note2")).collect()[0][0][:8] + "..."

    cases = [
        # (case id, code shown on the page, what it does, function)
        ("collect", "big.collect()", lambda: f"{len(big.collect()):,} rows"),
        ("topandas", "big.toPandas()", lambda: f"{len(big.toPandas()):,} rows"),
        ("rdd_collect", "big.rdd.map(lambda r: r.note).collect()", lambda: f"{len(big.rdd.map(lambda r: r.note).collect()):,} rows"),
        ("collectasmap", "big.rdd.map(lambda r: (r.id, r.note)).collectAsMap()", lambda: f"{len(big.rdd.map(lambda r: (r.id, r.note)).collectAsMap()):,} keys"),
        ("broadcast_big", "big.join(broadcast(other), 'id')", bcast_big),
        ("take", "big.take(5)", lambda: f"{len(big.take(5))} rows"),
        ("limit_collect", "big.limit(1000).collect()", lambda: f"{len(big.limit(1000).collect()):,} rows"),
        ("count", "big.count()", lambda: f"{big.count():,}"),
        ("agg_collect", "big.groupBy('region').sum('amount').collect()", lambda: f"{len(big.groupBy('region').sum('amount').collect())} rows"),
        ("broadcast_small", "big.join(broadcast(small), 'region')", lambda: f"{big.join(F.broadcast(small), 'region').count():,} rows"),
        ("tolocaliterator", "big.toLocalIterator()", it_all),
        ("write", "big.write.parquet(path)", write_it),
    ]
    results = []
    for cid, code, fn in cases:
        t = time.perf_counter()
        try:
            got = fn()
            status, detail = "ok", str(got)
        except Exception as exc:  # noqa: BLE001 — we want to record any Spark error
            status, detail = "failed", first_line(exc)
        results.append({"id": cid, "code": code, "status": status, "detail": detail, "seconds": round(time.perf_counter() - t, 2)})
        print(f"{cid:16} {status:7} {detail[:110]}")

    plan_small = big.join(F.broadcast(small), "region")._jdf.queryExecution().executedPlan().toString()
    shutil.rmtree(out_dir, ignore_errors=True)
    spark.stop()
    return {"rows": ROWS, "partitions": PARTS, "max_result_size": LIMIT, "cases": results,
            "broadcast_plan_has_exchange": "BroadcastExchange" in plan_small}


OOM_CHILD = r"""
import os, sys
os.environ.pop("SPARK_HOME", None)
os.environ["PYSPARK_PYTHON"] = sys.executable
from pyspark.sql import SparkSession, functions as F
spark = (SparkSession.builder.master("local[2]").appName("driver-oom-real")
         .config("spark.driver.memory", "512m")           # smallest heap Spark accepts is about 450 MB
         .config("spark.driver.maxResultSize", "0")       # 0 = guard switched off
         .config("spark.ui.enabled", "false").getOrCreate())
spark.sparkContext.setLogLevel("ERROR")                  # keep ERROR so the JVM's OutOfMemoryError is printed
s = F.sha2(F.col("id").cast("string"), 512)
df = spark.range(0, 3_000_000, numPartitions=4).withColumn("note", F.concat(s, s, F.sha2(s, 512)))  # about 1.1 GB
try:
    rows = df.collect()
    print("RESULT ok", len(rows))
except Exception as exc:
    print("PYTHON_SAW", type(exc).__name__, str(exc).strip().splitlines()[0][:160])
"""


def part2():
    """Run the tiny-heap driver in its own process: when its JVM dies, this script must live on to report it."""
    t = time.perf_counter()
    try:
        p = subprocess.run([sys.executable, "-c", OOM_CHILD], capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "jvm_said": "", "python_saw": "no answer in 300 s", "seconds": 300}
    lines = (p.stdout + p.stderr).splitlines()
    ok = next((l for l in lines if l.startswith("RESULT ok")), "")
    jvm = next((l.strip() for l in lines if l.strip().startswith("java.lang.OutOfMemoryError")), "")
    py = next((l[len("PYTHON_SAW "):] for l in lines if l.startswith("PYTHON_SAW")), "")
    return {"status": "ok" if ok else "failed", "jvm_said": jvm, "python_saw": py,
            "seconds": round(time.perf_counter() - t, 1), "rows": 3_000_000, "partitions": 4,
            "driver_memory": "512m", "approx_mb": 1100}


if __name__ == "__main__":
    res = {"spark": __import__("pyspark").__version__, "python": sys.version.split()[0], "part1": part1()}
    if "--oom" in sys.argv:
        res["part2"] = part2()
        print("real OOM:", res["part2"])
    (HERE / "results.json").write_text(json.dumps(res, indent=2) + "\n")
    print("wrote", HERE / "results.json")
