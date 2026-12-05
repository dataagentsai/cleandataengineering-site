"""Post: The shuffle, slowed down. About 1 GB of rows re-partitioned by key: what the map side writes and the reduce side reads.

8,000,000 rows of ~130 bytes in 16 input partitions are grouped by customer into 200 shuffle partitions.
Measured from Spark's REST API: map stage and reduce stage tasks, bytes written and read, and time.
Also a narrow step on the same rows for contrast: it builds and hashes every row too, but moves nothing between partitions.
"""
from _spark import measure, save, session


def main():
    from pyspark.sql import functions as F
    spark = session("shuffle", conf={"spark.sql.shuffle.partitions": "200", "spark.sql.autoBroadcastJoinThreshold": "-1"})
    n = 8_000_000
    df = (spark.range(0, n, numPartitions=16)
          .withColumn("customer_id", (F.col("id") * 7919 % 1_000_000))
          .withColumn("note", F.concat(F.sha2(F.col("id").cast("string"), 256), F.sha2(F.col("id").cast("string"), 224))))
    raw = df.select(F.sum(F.length("note") + 16)).first()[0]

    # the narrow step touches EVERY row and computes the same hashes, so the only difference from the wide step is the shuffle
    narrow = lambda: df.select("id", "customer_id", F.upper("note").alias("note")).write.format("noop").mode("overwrite").save()  # noqa: E731
    wide = lambda: df.repartition(200, "customer_id").sortWithinPartitions("customer_id").write.format("noop").mode("overwrite").save()  # noqa: E731
    narrow()
    out = {}
    for name, fn in [("narrow_step", narrow), ("shuffle_by_customer", wide)]:
        runs = sorted((measure(spark, fn) for _ in range(3)), key=lambda r: r[1])   # median of three timed runs
        _, secs, stages = runs[1]
        out[name] = {"seconds": secs, "all_seconds": [r[1] for r in runs], "stages": stages}
        print(name, secs, [(s["tasks"], s["shuffle_write_bytes"], s["shuffle_read_bytes"]) for s in stages])
    spark.stop()
    save("shuffle", {"rows": n, "approx_raw_bytes": raw, "input_partitions": 16, "shuffle_partitions": 200, "cores": 4, "runs": out,
                     "note": "Median of three timed runs. The narrow step builds and hashes every row too, so the gap is the shuffle itself. The laptop was shared with other work, so times vary run to run."})


if __name__ == "__main__":
    main()
