"""Post: MERGE is slower than you think: 4 ways to make upserts fast.

Target: a 3,000,000-row Delta table of orders over 30 days, partitioned by order_date (one 100,000-row file per day, 30 files).
Source: 28,572 changed rows from the last 2 days plus 5,000 new rows. The same MERGE, five ways, each on a fresh copy:
  baseline            MERGE ON t.id = s.id
  date_in_condition   MERGE ON t.id = s.id AND t.order_date >= <2 days ago>   (prunes 28 of 30 days)
  deletion_vectors    baseline, with deletion vectors on (rows marked deleted instead of files rewritten)
  broadcast_source    baseline, with the small source broadcast so the target is not shuffled
  all_three           date in the condition + deletion vectors + broadcast
Measured: time, and from the commit's operation metrics: files scanned/removed/added, rows updated/inserted, bytes added.
"""
import os
import shutil
import tempfile

from _spark import measure, save, session


def main():
    from pyspark.sql import functions as F
    spark = session("merge", delta=True, conf={"spark.sql.shuffle.partitions": "32", "spark.sql.autoBroadcastJoinThreshold": "-1"})
    base = tempfile.mkdtemp(prefix="merge_")
    src_path = os.path.join(base, "gold")
    orders = (spark.range(0, 3_000_000, numPartitions=30)
              .withColumn("order_date", F.date_add(F.lit("2026-11-01"), (F.col("id") % 30).cast("int")))
              .withColumn("amount", (F.col("id") % 997).cast("double"))
              .withColumn("status", F.lit("placed"))
              .withColumn("note", F.sha2(F.col("id").cast("string"), 256)))
    orders.repartition(120, "order_date").write.format("delta").partitionBy("order_date").save(src_path)
    changes = (spark.range(0, 3_000_000).filter((F.col("id") % 30 >= 28) & (F.col("id") % 30 < 30) & (F.col("id") % 7 == 0))
               .limit(30_000)
               .withColumn("order_date", F.date_add(F.lit("2026-11-01"), (F.col("id") % 30).cast("int")))
               .withColumn("amount", F.lit(1.0)).withColumn("status", F.lit("shipped")).withColumn("note", F.lit("x")))
    new = (spark.range(3_000_000, 3_005_000).withColumn("order_date", F.lit("2026-11-30").cast("date"))
           .withColumn("amount", F.lit(5.0)).withColumn("status", F.lit("placed")).withColumn("note", F.lit("n")))
    source = changes.unionByName(new).cache()
    n_source = source.count()
    cutoff = "2026-11-29"
    ways = {
        "baseline": (False, False, False),
        "date_in_condition": (True, False, False),
        "deletion_vectors": (False, True, False),
        "broadcast_source": (False, False, True),
        "all_three": (True, True, True),
    }
    from delta.tables import DeltaTable
    out = {}
    for name, (date_cond, dv, bcast) in ways.items():
        path = os.path.join(base, name)
        shutil.copytree(src_path, path)
        spark.sql(f"ALTER TABLE delta.`{path}` SET TBLPROPERTIES ('delta.enableDeletionVectors' = '{str(dv).lower()}')")
        cond = "t.id = s.id" + (f" AND t.order_date >= '{cutoff}'" if date_cond else "")
        s = F.broadcast(source) if bcast else source

        def run():
            (DeltaTable.forPath(spark, path).alias("t").merge(s.alias("s"), cond)
             .whenMatchedUpdate(set={"status": "s.status", "amount": "s.amount"}).whenNotMatchedInsertAll().execute())
        _, secs, stages = measure(spark, run)
        m = DeltaTable.forPath(spark, path).history(1).select("operationMetrics").first()[0]
        keep = ["numTargetFilesAdded", "numTargetFilesRemoved", "numTargetRowsUpdated", "numTargetRowsInserted", "numTargetBytesAdded",
                "numTargetRowsCopied", "numTargetDeletionVectorsAdded", "numTargetFilesScanned" if "numTargetFilesScanned" in m else "scanTimeMs"]
        out[name] = {"seconds": secs, "metrics": {k: m.get(k) for k in keep if k in m},
                     "shuffle_write_bytes": sum(x["shuffle_write_bytes"] for x in stages)}
        print(name, secs, out[name]["metrics"])
    spark.stop()
    shutil.rmtree(base, ignore_errors=True)
    save("merge", {"target_rows": 3_000_000, "target_files": 30, "days": 30, "source_rows": n_source, "runs": out,
                   "note": "Each way runs on a fresh copy of the same table. Z-ordering or liquid clustering by id would be a fifth fix; not run here."})


if __name__ == "__main__":
    main()
