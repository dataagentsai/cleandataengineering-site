"""Post: One slow task holds 199 others hostage. A skewed join, then the same join salted, then with AQE skew handling.

4,000,000 order rows join 100,000 customers. 40% of orders belong to one customer (a marketplace's own house account).
Shuffle join with 200 partitions (the default), so one of 200 tasks gets the hot key. Measured per task from Spark's REST API.
"""
from _spark import measure, save, session


def main():
    from pyspark.sql import functions as F
    spark = session("skew", conf={"spark.sql.autoBroadcastJoinThreshold": "-1", "spark.sql.shuffle.partitions": "200"})
    n, hot_share, salt_n = 4_000_000, 0.40, 32
    orders = (spark.range(0, n, numPartitions=16)
              .withColumn("customer_id", F.when(F.rand(7) < hot_share, F.lit(0)).otherwise((F.rand(11) * 100_000).cast("long")))
              .withColumn("amount", (F.rand(3) * 1000).cast("double"))
              .withColumn("note", F.sha2(F.col("id").cast("string"), 256))
              .repartition(16).cache())
    orders.count()
    customers = spark.range(0, 100_000).withColumnRenamed("id", "customer_id").withColumn("city", F.lit("Pune")).cache()
    customers.count()

    def plain():
        return orders.join(customers, "customer_id").groupBy("city").agg(F.sum("amount")).collect()

    def salted():
        o = orders.withColumn("salt", F.when(F.col("customer_id") == 0, (F.rand(5) * salt_n).cast("int")).otherwise(F.lit(0)))
        c = customers.withColumn("salt", F.when(F.col("customer_id") == 0, F.sequence(F.lit(0), F.lit(salt_n - 1))).otherwise(F.array(F.lit(0))))
        c = c.withColumn("salt", F.explode("salt"))
        return o.join(c, ["customer_id", "salt"]).groupBy("city").agg(F.sum("amount")).collect()

    plain()  # warm-up, untimed
    out = {}
    for name, fn in [("skewed", plain), ("salted", salted)]:
        res, secs, stages = measure(spark, fn)
        join_stage = max(stages, key=lambda s: s["shuffle_read_bytes"])  # the join reads the shuffle
        out[name] = {"seconds": secs, "total": round(res[0][1], 2), "join_stage": join_stage}
        print(name, secs, join_stage["tasks"], join_stage["task_ms_max"], join_stage["task_ms_median"])
    spark.stop()

    # AQE's own skew-join handling, in a fresh session with AQE on
    spark = session("skew-aqe", conf={"spark.sql.autoBroadcastJoinThreshold": "-1", "spark.sql.shuffle.partitions": "200",
                                      "spark.sql.adaptive.enabled": "true", "spark.sql.adaptive.skewJoin.enabled": "true",
                                      "spark.sql.adaptive.coalescePartitions.enabled": "false",
                                      # defaults only split partitions over 256 MB; this laptop-sized hot partition is ~20 MB
                                      "spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes": "4m",
                                      "spark.sql.adaptive.advisoryPartitionSizeInBytes": "2m"})
    orders = (spark.range(0, n, numPartitions=16)
              .withColumn("customer_id", F.when(F.rand(7) < hot_share, F.lit(0)).otherwise((F.rand(11) * 100_000).cast("long")))
              .withColumn("amount", (F.rand(3) * 1000).cast("double"))
              .withColumn("note", F.sha2(F.col("id").cast("string"), 256)).repartition(16).cache())
    orders.count()
    customers = spark.range(0, 100_000).withColumnRenamed("id", "customer_id").withColumn("city", F.lit("Pune")).cache()
    customers.count()
    f = lambda: orders.join(customers, "customer_id").groupBy("city").agg(F.sum("amount")).collect()  # noqa: E731
    f()
    res, secs, stages = measure(spark, f)
    join_stage = max(stages, key=lambda s: s["shuffle_read_bytes"])  # the join reads the shuffle
    out["aqe_skew_join"] = {"seconds": secs, "total": round(res[0][1], 2), "join_stage": join_stage}
    print("aqe", secs, join_stage["tasks"], join_stage["task_ms_max"], join_stage["task_ms_median"])
    spark.stop()
    save("skew", {"rows": n, "hot_key_share": hot_share, "customers": 100_000, "shuffle_partitions": 200, "salt_buckets": salt_n,
                  "runs": out, "note": "AQE off for the first two runs so the plain plan is visible; the third turns AQE skew join on, with its size threshold lowered from the 256 MB default to 4 MB because the hot partition here is only about 20 MB."})


if __name__ == "__main__":
    main()
