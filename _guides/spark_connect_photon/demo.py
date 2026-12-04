"""SparkContext vs Spark Connect: the same operations, run both ways. A small, real PySpark run.

Run:  python demo.py      (needs pyspark 3.5 with the connect extras: grpcio, grpcio-status, googleapis-common-protos,
                           pandas, pyarrow; the first run downloads org.apache.spark:spark-connect_2.12 from Maven Central)

It writes results.json next to this file. The page shows the results of one run on a laptop.

For the Connect run the server is a local one started by builder.remote("local[2]"), on the same laptop. On Databricks
serverless the server is Databricks' own, somewhere else, but the client side behaves the same way.
Photon is not open source, so it is not in this run. The plans captured here show the nodes where, on Databricks,
Photon hands work back to the normal Spark engine (BatchEvalPython, ArrowEvalPython, the RDD scan).
"""
import json
import os
import sys
import time
from pathlib import Path

os.environ["PYSPARK_PYTHON"] = sys.executable          # workers must run the same Python as the driver
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ.pop("SPARK_HOME", None)                     # use the pip-installed Spark, not a system one

HERE = Path(__file__).resolve().parent
CONNECT_JAR = "org.apache.spark:spark-connect_2.12:3.5.1"


def short(exc):
    """The error class and its first line, without the Py4J or gRPC wrapping."""
    text = str(exc).strip().splitlines()[0] if str(exc).strip() else ""
    return f"{type(exc).__name__}: {text}"[:200]


def cases(spark):
    """(id, code shown on the page, function). Each function returns a short string describing the result."""
    from pyspark.sql import functions as F
    from pyspark.sql.functions import pandas_udf, udf

    df = spark.range(0, 1000).withColumn("g", F.col("id") % 4)

    @udf("long")
    def plus_one(x):            # a plain Python UDF: rows go to a Python worker one batch at a time
        return x + 1

    @pandas_udf("long")
    def plus_one_vec(s):        # a pandas UDF: column batches go to Python through Arrow
        return s + 1

    def acc():
        a = spark.sparkContext.accumulator(0)
        df.rdd.foreach(lambda r: a.add(1))
        return f"{a.value:,} counted"

    return [
        ("df_agg", "df.groupBy('g').count().collect()", lambda: f"{len(df.groupBy('g').count().collect())} rows"),
        ("sql", "spark.sql('SELECT 1 + 1').collect()", lambda: str(spark.sql("SELECT 1 + 1 AS two").collect()[0]["two"])),
        ("conf", "spark.conf.set('spark.sql.shuffle.partitions', '4')", lambda: (spark.conf.set("spark.sql.shuffle.partitions", "4"), "set")[1]),
        ("python_udf", "df.select(plus_one('id'))", lambda: f"sum {df.select(plus_one('id').alias('x')).agg(F.sum('x')).collect()[0][0]:,}"),
        ("pandas_udf", "df.select(plus_one_vec('id'))", lambda: f"sum {df.select(plus_one_vec('id').alias('x')).agg(F.sum('x')).collect()[0][0]:,}"),
        ("cache", "df.cache().count()", lambda: f"{df.cache().count():,} rows"),
        ("topandas", "df.toPandas()", lambda: f"{len(df.toPandas()):,} rows"),
        ("sparkcontext", "spark.sparkContext", lambda: type(spark.sparkContext).__name__),
        ("rdd", "df.rdd.map(lambda r: r.id).sum()", lambda: f"{df.rdd.map(lambda r: r.id).sum():,}"),
        ("parallelize", "spark.sparkContext.parallelize([1, 2, 3]).sum()", lambda: str(spark.sparkContext.parallelize([1, 2, 3]).sum())),
        ("accumulator", "spark.sparkContext.accumulator(0)", acc),
        ("jvm", "df._jdf  (the JVM object behind the DataFrame)", lambda: type(df._jdf).__name__),
    ]


def run_all(spark):
    out = []
    for cid, code, fn in cases(spark):
        t = time.perf_counter()
        try:
            status, detail = "ok", fn()
        except Exception as exc:  # noqa: BLE001 — record whatever this API refuses
            status, detail = "failed", short(exc)
        out.append({"id": cid, "code": code, "status": status, "detail": detail, "seconds": round(time.perf_counter() - t, 2)})
        print(f"  {cid:13} {status:7} {detail[:100]}")
    return out


def plan_lines(text, keys):
    return [ln.strip() for ln in text.splitlines() if any(k in ln for k in keys)]


def classic():
    from pyspark.sql import SparkSession, functions as F
    from pyspark.sql.functions import pandas_udf, udf
    spark = (SparkSession.builder.master("local[2]").appName("classic").config("spark.ui.enabled", "false")
             .config("spark.sql.adaptive.enabled", "false").getOrCreate())
    spark.sparkContext.setLogLevel("OFF")
    print("classic:")
    res = {"session": type(spark).__module__ + "." + type(spark).__name__, "cases": run_all(spark)}

    # The physical plans where Python code interrupts the engine. On Databricks these are the Photon boundaries.
    df = spark.range(0, 1000).withColumn("g", F.col("id") % 4)
    plus_one = udf(lambda x: x + 1, "long")
    plus_one_vec = pandas_udf(lambda s: s + 1, "long")
    qe = lambda d: d._jdf.queryExecution().executedPlan().toString()  # noqa: E731
    res["plans"] = {
        "builtin": qe(df.filter("g = 1").groupBy("g").count()),
        "python_udf": qe(df.select(plus_one("id").alias("x")).filter("x > 5")),
        "pandas_udf": qe(df.select(plus_one_vec("id").alias("x")).filter("x > 5")),
        "rdd": qe(spark.createDataFrame(df.rdd.map(lambda r: (r.id, r.g)), "id long, g long").groupBy("g").count()),
    }
    res["plan_markers"] = {k: plan_lines(v, ["BatchEvalPython", "ArrowEvalPython", "Scan ExistingRDD", "HashAggregate", "Filter", "Range"])
                           for k, v in res["plans"].items()}
    spark.stop()
    return res


def connect():
    from pyspark.sql import SparkSession
    spark = SparkSession.builder.remote("local[2]").config("spark.jars.packages", CONNECT_JAR).getOrCreate()
    print("connect:")
    res = {"session": type(spark).__module__ + "." + type(spark).__name__, "cases": run_all(spark)}
    # What the client actually sends: a protobuf description of the query, not Python code.
    df = spark.range(0, 1000).filter("id % 4 = 1").groupBy().count()
    proto = df._plan.to_proto(spark.client)
    res["proto_bytes"] = len(proto.SerializeToString())
    res["proto_text"] = str(proto)[:1500]
    spark.stop()
    return res


if __name__ == "__main__":
    import subprocess

    import pyspark
    if len(sys.argv) == 3 and sys.argv[1] in ("classic", "connect"):   # child: one mode per process, one JVM each
        Path(sys.argv[2]).write_text(json.dumps(classic() if sys.argv[1] == "classic" else connect()))
        sys.exit(0)
    out = {"spark": pyspark.__version__, "python": sys.version.split()[0]}
    for mode in ("classic", "connect"):
        tmp = HERE / f".{mode}.json"
        subprocess.run([sys.executable, __file__, mode, str(tmp)], check=True)
        out[mode] = json.loads(tmp.read_text())
        tmp.unlink()
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", HERE / "results.json")
