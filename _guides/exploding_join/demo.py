"""Total calories per workout session from a nested array: five ways, measured. A small, real PySpark run.

Run:  python demo.py        (needs pyspark; tested on PySpark 3.5.1, local mode, Python 3.9)

It writes results.json next to this file. The page shows the numbers from one run on a laptop.

The data: 200,000 workout sessions, each with an array of 5 to 15 exercise records (type, minutes, calories).
A reference table gives calories per minute for each of 50 exercise types. Five ways to get total calories per session:

  A  explode_shuffle   explode, shuffle join to the reference, collect_list to rebuild, sum      (the job in the question)
  B  duplicate_keys    the same, but the reference has 2 rows per type (a second "version")      (the exploding join)
  C  explode_broadcast explode, broadcast join to a unique reference, sum per session            (better, still explodes)
  D  hof_map           no explode: look up the rate in a map inside the array, sum with aggregate (higher-order functions)
  E  hof_inline        no explode, no lookup: the calories are already in the array, sum them   (best when you can)

For each: rows in and out of the join, shuffle bytes written (from Spark's REST API, as in the Spark UI), time, and
whether every session's total matches the correct answer.
"""
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ.pop("SPARK_HOME", None)

HERE = Path(__file__).resolve().parent
SESSIONS = 200_000
TYPES = 50


def main():
    from pyspark.sql import SparkSession, functions as F

    spark = (SparkSession.builder.master("local[4]").appName("exploding-join")
             .config("spark.driver.memory", "1g")
             .config("spark.sql.shuffle.partitions", "16")
             .config("spark.sql.adaptive.enabled", "false")          # keep the plans exactly as written
             .config("spark.sql.autoBroadcastJoinThreshold", "-1")   # no automatic broadcast: way A really shuffles
             .config("spark.ui.enabled", "true").config("spark.ui.port", "0")
             .getOrCreate())
    spark.sparkContext.setLogLevel("OFF")
    sc = spark.sparkContext
    api = f"{sc.uiWebUrl}/api/v1/applications/{sc.applicationId}/stages"

    def stages():
        return {s["stageId"]: s for s in json.loads(urllib.request.urlopen(api, timeout=30).read())}

    # ---------------------------------------------------------------- data
    rate = lambda t: 3 + t % 9  # noqa: E731  calories per minute for exercise type t
    ex = F.transform(F.sequence(F.lit(1), (F.col("session_id") % 11 + 5).cast("int")), lambda i: F.struct(
        ((F.col("session_id") * 7 + i) % TYPES).cast("int").alias("type"),
        ((F.col("session_id") + i) % 40 + 5).cast("int").alias("minutes")))
    workouts = (spark.range(0, SESSIONS, numPartitions=8).withColumnRenamed("id", "session_id")
                .withColumn("exercises", ex)
                # way E's version: calories already worked out and stored inside each exercise record
                .withColumn("exercises", F.transform("exercises", lambda e: e.withField(
                    "calories", e["minutes"] * (F.lit(3) + e["type"] % 9))))
                # spark.range tells the planner its rows are already split by id, which would let a later groupBy on
                # session_id skip its shuffle. Data read from files carries no such promise, so scramble it like files.
                .repartition(8)
                .cache())
    n_ex = workouts.select(F.sum(F.size("exercises"))).first()[0]
    ref = spark.createDataFrame([(t, rate(t), "v1") for t in range(TYPES)], "type int, cal_per_min int, version string")
    ref_dup = ref.unionByName(spark.createDataFrame([(t, rate(t), "v2") for t in range(TYPES)], ref.schema))  # 2 rows per type

    # the correct answer per session, computed without Spark's joins at all
    truth = workouts.select("session_id", F.aggregate("exercises", F.lit(0).cast("long"),
                                                      lambda acc, e: acc + e["minutes"] * (F.lit(3) + e["type"] % 9)).alias("ok"))

    def exploded():
        return workouts.select("session_id", F.explode("exercises").alias("e")).select("session_id", "e.type", "e.minutes")

    def way_a(r):
        j = exploded().join(r, "type")
        rebuilt = j.groupBy("session_id").agg(F.collect_list(F.struct("type", "minutes", "cal_per_min")).alias("exercises"))
        return j, rebuilt.select("session_id", F.aggregate("exercises", F.lit(0).cast("long"),
                                                            lambda acc, e: acc + e["minutes"] * e["cal_per_min"]).alias("total"))

    def way_c():
        j = exploded().join(F.broadcast(ref.select("type", "cal_per_min")), "type")
        return j, j.groupBy("session_id").agg(F.sum(F.col("minutes") * F.col("cal_per_min")).cast("long").alias("total"))

    def way_d():
        rates = {r["type"]: r["cal_per_min"] for r in ref.collect()}                  # 50 rows: tiny, safe to bring to the driver
        m = F.create_map(*[x for t, c in rates.items() for x in (F.lit(t), F.lit(c))])
        return None, workouts.select("session_id", F.aggregate(
            "exercises", F.lit(0).cast("long"), lambda acc, e: acc + e["minutes"] * F.element_at(m, e["type"])).alias("total"))

    def way_e():
        return None, workouts.select("session_id", F.aggregate(
            "exercises", F.lit(0).cast("long"), lambda acc, e: acc + e["calories"]).alias("total"))

    ways = [
        ("explode_shuffle", "Explode, shuffle join, collect_list, sum", lambda: way_a(ref)),
        ("duplicate_keys", "The same, with 2 reference rows per type", lambda: way_a(ref_dup)),
        ("explode_broadcast", "Explode, broadcast join, sum per session", way_c),
        ("hof_map", "No explode: map lookup inside the array", way_d),
        ("hof_inline", "No explode: calories already in the array", way_e),
    ]
    way_a(ref)[1].write.format("noop").mode("overwrite").save()      # untimed warm-up, so the first way does not pay for it
    out = []
    for wid, name, fn in ways:
        join_df, result = fn()
        join_rows = join_df.count() if join_df is not None else None
        before = set(stages())
        t = time.perf_counter()
        result.write.format("noop").mode("overwrite").save()         # the real work, timed and measured
        secs = time.perf_counter() - t
        new = [s for sid, s in stages().items() if sid not in before]
        shuffle = sum(s.get("shuffleWriteBytes", 0) for s in new)
        wrong = result.join(truth, "session_id").filter(F.col("total") != F.col("ok")).count()
        ratio = result.join(truth, "session_id").select((F.sum("total") / F.sum("ok")).alias("r")).first()["r"]
        plan = result._jdf.queryExecution().executedPlan().toString()
        markers = [k for k in ["Generate explode", "Exchange hashpartitioning", "BroadcastExchange", "SortMergeJoin",
                               "BroadcastHashJoin", "ObjectHashAggregate", "HashAggregate"] if k in plan]
        out.append({"id": wid, "name": name, "join_rows_in": n_ex if join_df is not None else None, "join_rows_out": join_rows,
                    "shuffle_bytes": shuffle, "seconds": round(secs, 2), "wrong_sessions": wrong,
                    "total_vs_correct": round(ratio, 4), "plan_markers": markers})
        print(f"{wid:18} join out {join_rows}  shuffle {shuffle / 1e6:7.1f} MB  {secs:5.2f} s  wrong {wrong:,}  x{ratio:.2f}  {markers}")

    sample = workouts.select("session_id", "exercises").first()
    res = {"spark": spark.version, "python": sys.version.split()[0], "sessions": SESSIONS, "exercise_rows": n_ex,
           "types": TYPES, "ways": out,
           "sample": {"session_id": sample["session_id"], "exercises": [r.asDict() for r in sample["exercises"][:3]],
                      "count": len(sample["exercises"])}}
    spark.stop()
    return res


if __name__ == "__main__":
    r = main()
    (HERE / "results.json").write_text(json.dumps(r, indent=2) + "\n")
    print("wrote", HERE / "results.json")
