"""Post: What actually happens when you UPDATE one row in a Delta table.

A 1,000,000-row Delta table written as 10 files. UPDATE one row by id, twice: once on a table without deletion vectors
(the file holding the row is rewritten), once on a table with deletion vectors on (the old row is marked deleted
instead). Read straight from the _delta_log: files added and removed, bytes, and the commit's operation metrics.
"""
import glob
import json
import os
import shutil
import tempfile

from _spark import measure, save, session


def log_commits(path):
    out = []
    for f in sorted(glob.glob(os.path.join(path, "_delta_log", "*.json"))):
        acts = [json.loads(l) for l in open(f)]
        out.append({"version": int(os.path.basename(f).split(".")[0]),
                    "operation": next((a["commitInfo"]["operation"] for a in acts if "commitInfo" in a), ""),
                    "metrics": next((a["commitInfo"].get("operationMetrics", {}) for a in acts if "commitInfo" in a), {}),
                    "adds": [{"path": a["add"]["path"][-24:], "size": a["add"]["size"], "dv": bool(a["add"].get("deletionVector"))} for a in acts if "add" in a],
                    "removes": [{"path": a["remove"]["path"][-24:], "size": a["remove"].get("size", 0)} for a in acts if "remove" in a]})
    return out


def main():
    from pyspark.sql import functions as F
    spark = session("delta-update", delta=True)
    base = tempfile.mkdtemp(prefix="delta_update_")
    out = {}
    for name, dv in [("no_deletion_vectors", False), ("deletion_vectors", True)]:
        path = os.path.join(base, name)
        (spark.range(0, 1_000_000, numPartitions=10).withColumn("city", F.lit("Pune"))
         .withColumn("note", F.sha2(F.col("id").cast("string"), 256))
         .write.format("delta").save(path))
        spark.sql(f"ALTER TABLE delta.`{path}` SET TBLPROPERTIES ('delta.enableDeletionVectors' = '{str(dv).lower()}')")
        _, secs, stages = measure(spark, lambda: spark.sql(f"UPDATE delta.`{path}` SET city = 'Sydney' WHERE id = 424242"))
        commits = log_commits(path)
        files = len(glob.glob(os.path.join(path, "*.parquet")))
        dvs = glob.glob(os.path.join(path, "*.bin"))
        check = spark.read.format("delta").load(path).filter("id = 424242").select("city").first()[0]
        out[name] = {"seconds": secs, "commits": commits, "parquet_files_on_disk": files, "dv_files_on_disk": len(dvs),
                     "dv_bytes": sum(os.path.getsize(d) for d in dvs), "row_now_says": check,
                     "bytes_written": sum(s["output_bytes"] for s in stages)}
        last = commits[-1]
        print(name, secs, last["operation"], "adds", len(last["adds"]), "removes", len(last["removes"]), "dv files", len(dvs), check)
    spark.stop()
    shutil.rmtree(base, ignore_errors=True)
    save("delta_update", {"rows": 1_000_000, "files": 10, "delta": "delta-spark 3.2.0", "runs": out})


if __name__ == "__main__":
    main()
