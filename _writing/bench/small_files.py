"""Post: The small file problem in one picture: 10,000 files vs 40.

The same 4,000,000 rows written as Parquet twice: as 10,000 small files and as 40 right-sized ones. Then the same
query on each: count rows per city and sum an amount. Measured: files, total bytes, average file size, read time
(including listing), and the number of read tasks.
"""
import glob
import os
import shutil
import tempfile

from _spark import measure, save, session


def main():
    from pyspark.sql import functions as F
    spark = session("small-files", conf={"spark.sql.files.maxPartitionBytes": "128m"})
    base = tempfile.mkdtemp(prefix="small_files_")
    df = (spark.range(0, 4_000_000, numPartitions=40).withColumn("city", (F.col("id") % 50).cast("string"))
          .withColumn("amount", (F.col("id") % 997).cast("double")).withColumn("note", F.sha2(F.col("id").cast("string"), 256)))
    out = {}
    for name, n in [("many_small", 10_000), ("right_sized", 40)]:
        path = os.path.join(base, name)
        df.repartition(n).write.parquet(path)
        files = glob.glob(os.path.join(path, "*.parquet"))
        size = sum(os.path.getsize(f) for f in files)
        q = lambda: spark.read.parquet(path).groupBy("city").agg(F.count("*"), F.sum("amount")).collect()  # noqa: E731
        q()  # warm the OS file cache equally for both
        res, secs, stages = measure(spark, q)
        out[name] = {"files": len(files), "bytes": size, "avg_file_kb": round(size / len(files) / 1024, 1), "seconds": secs,
                     "rows": int(sum(r[1] for r in res))}
        print(name, out[name])
    spark.stop()
    shutil.rmtree(base, ignore_errors=True)
    save("small_files", {"rows": 4_000_000, "runs": out,
                         "note": "Local SSD with a warm file cache: on cloud object storage each file is also a network request, so the gap is usually wider."})


if __name__ == "__main__":
    main()
