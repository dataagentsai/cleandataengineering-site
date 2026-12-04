"""Spill is a memory-per-task problem: the same shuffle-heavy job, five ways. A small, real PySpark run.

Run:  python demo.py        (needs pyspark; tested on PySpark 3.5.1, local mode, Python 3.9)

It writes results.json next to this file. The page shows the numbers from one run on a laptop.

Local mode has one Java process, so "a machine" here is the heap (spark.driver.memory) and "task slots" are the cores in
local[N]. Spark keeps 300 MB of the heap in reserve and shares 60% of the rest between execution and storage, so the
memory a running task can use is about (heap - 300 MB) x 0.6 / N. That is the number that decides spill. The runs:

  baseline          600 MB heap, 4 slots, 8 shuffle partitions   about 45 MB usable per slot
  twice_the_slots   900 MB heap, 8 slots, 8 shuffle partitions   "add workers": twice the slots, the SAME usable MB per slot
  more_per_slot    1200 MB heap, 4 slots, 8 shuffle partitions   "memory-optimized": same slots, 3x the usable MB per slot
  more_partitions   600 MB heap, 4 slots, 64 shuffle partitions  less data per task instead of more memory
  fewer_partitions  600 MB heap, 4 slots, 2 shuffle partitions   the wrong way: more data per task

The sizes are kept small on purpose so it runs on an 8 GB laptop; only the ratios matter.

Spill is read from Spark's own REST API (/api/v1/.../stages: memoryBytesSpilled, diskBytesSpilled), the same numbers the
Spark UI shows as "Spill (Memory)" and "Spill (Disk)". Each run is its own process because heap size is fixed at start.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ.pop("SPARK_HOME", None)

HERE = Path(__file__).resolve().parent
ROWS = 3_000_000            # about 3 million rows of ~100 bytes: roughly 0.3 GB to shuffle and sort

RUNS = [  # (id, heap, slots, shuffle partitions, what it stands for)
    ("baseline", "600m", 4, 8, "Starting point"),
    ("twice_the_slots", "900m", 8, 8, "Add workers: twice the task slots, same memory per task slot"),
    ("more_per_slot", "1200m", 4, 8, "Memory-optimized: same task slots, more memory per slot"),
    ("more_partitions", "600m", 4, 64, "Same machine, 64 shuffle partitions: less data per task"),
    ("fewer_partitions", "600m", 4, 2, "Same machine, 2 shuffle partitions: more data per task"),
]


def one(heap, slots, parts):
    """Run the job once in this process and return spill and timing."""
    from pyspark.sql import SparkSession, functions as F
    spark = (SparkSession.builder.master(f"local[{slots}]").appName("spill-demo")
             .config("spark.driver.memory", heap)
             .config("spark.sql.shuffle.partitions", str(parts))
             .config("spark.sql.adaptive.enabled", "false")      # AQE would merge or split partitions and hide the effect
             .config("spark.ui.enabled", "true").config("spark.ui.port", "0")
             .getOrCreate())
    spark.sparkContext.setLogLevel("OFF")
    df = (spark.range(0, ROWS, numPartitions=16)
          .withColumn("caller", (F.col("id") % 50_000))                         # 50,000 callers
          .withColumn("detail", F.sha2(F.col("id").cast("string"), 256)))      # 64 hex chars of call detail
    t = time.perf_counter()
    # a sort-heavy shuffle: every caller's calls in time order, like building per-caller call sequences
    (df.repartition("caller").sortWithinPartitions("caller", "id")
       .write.format("noop").mode("overwrite").save())
    secs = time.perf_counter() - t
    sc = spark.sparkContext
    url = f"{sc.uiWebUrl}/api/v1/applications/{sc.applicationId}/stages"
    stages = json.loads(urllib.request.urlopen(url, timeout=30).read())
    mem = sum(s.get("memoryBytesSpilled", 0) for s in stages)
    disk = sum(s.get("diskBytesSpilled", 0) for s in stages)
    shuffle = sum(s.get("shuffleWriteBytes", 0) for s in stages)
    spark.stop()
    return {"seconds": round(secs, 1), "spill_memory_bytes": mem, "spill_disk_bytes": disk, "shuffle_write_bytes": shuffle}


if __name__ == "__main__":
    if len(sys.argv) == 5:  # child: python demo.py <heap> <slots> <parts> <out.json>
        Path(sys.argv[4]).write_text(json.dumps(one(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))))
        sys.exit(0)
    import pyspark
    out = {"spark": pyspark.__version__, "python": sys.version.split()[0], "rows": ROWS, "runs": []}
    for rid, heap, slots, parts, meaning in RUNS:
        tmp = HERE / f".{rid}.json"
        subprocess.run([sys.executable, __file__, heap, str(slots), str(parts), str(tmp)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        r = json.loads(tmp.read_text())
        tmp.unlink()
        heap_mb = int(heap.rstrip("m"))
        r.update({"id": rid, "heap": heap, "slots": slots, "partitions": parts, "meaning": meaning,
                  "usable_mb_per_slot": round((heap_mb - 300) * 0.6 / slots)})
        out["runs"].append(r)
        print(f"{rid:17} {r['usable_mb_per_slot']:4} MB/slot heap {heap} slots {slots} parts {parts:3}  spill disk {r['spill_disk_bytes'] / 1e6:8.1f} MB  "
              f"memory {r['spill_memory_bytes'] / 1e6:8.1f} MB  {r['seconds']} s")
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", HERE / "results.json")
