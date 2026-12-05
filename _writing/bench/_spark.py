"""Shared helper for blog benchmarks: a small local Spark session and the metrics Spark's own REST API reports.

Every benchmark runs on a laptop (8 GB RAM, Apple M2) with PySpark 3.5.1 and delta-spark 3.2.0 from
~/CostIntelligence1/.venv, in local mode, heap kept at 1 GB or less. Numbers are from one run; the posts say so.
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


def session(name, heap="1g", cores=4, delta=False, conf=None):
    from pyspark.sql import SparkSession
    b = (SparkSession.builder.master(f"local[{cores}]").appName(name)
         .config("spark.driver.memory", heap)
         .config("spark.ui.enabled", "true").config("spark.ui.port", "0")
         .config("spark.sql.adaptive.enabled", "false"))
    for k, v in (conf or {}).items():
        b = b.config(k, v)
    if delta:
        from delta import configure_spark_with_delta_pip
        b = (b.config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
              .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
        b = configure_spark_with_delta_pip(b)
    spark = b.getOrCreate()
    spark.sparkContext.setLogLevel("OFF")
    return spark


def _api(spark, path):
    sc = spark.sparkContext
    return json.loads(urllib.request.urlopen(f"{sc.uiWebUrl}/api/v1/applications/{sc.applicationId}{path}", timeout=60).read())


def stage_ids(spark):
    return {s["stageId"] for s in _api(spark, "/stages")}


def measure(spark, fn):
    """Run fn(), return (result, seconds, list of new stages with their metrics and task durations)."""
    before = stage_ids(spark)
    t = time.perf_counter()
    result = fn()
    secs = time.perf_counter() - t
    time.sleep(0.5)  # the REST API is fed by an async listener
    stages = []
    for s in _api(spark, "/stages"):
        if s["stageId"] in before or s.get("status") != "COMPLETE":
            continue
        tasks = _api(spark, f"/stages/{s['stageId']}/{s['attemptId']}/taskList?length=20000")
        durs = sorted(t_["duration"] for t_ in tasks if "duration" in t_)
        stages.append({"stage": s["stageId"], "name": s.get("name", "")[:80], "tasks": s["numTasks"],
                       "shuffle_write_bytes": s.get("shuffleWriteBytes", 0), "shuffle_read_bytes": s.get("shuffleReadBytes", 0),
                       "input_bytes": s.get("inputBytes", 0), "output_bytes": s.get("outputBytes", 0),
                       "spill_disk_bytes": s.get("diskBytesSpilled", 0),
                       "task_ms_max": durs[-1] if durs else 0, "task_ms_median": durs[len(durs) // 2] if durs else 0,
                       "task_ms_sum": sum(durs)})
    return result, round(secs, 2), sorted(stages, key=lambda x: x["stage"])


def save(slug, data):
    import pyspark
    data = {"slug": slug, "spark": pyspark.__version__, "python": sys.version.split()[0],
            "machine": "laptop, 8 GB RAM, Apple M2, local mode", **data}
    (HERE / f"{slug}.json").write_text(json.dumps(data, indent=2) + "\n")
    print("wrote", HERE / f"{slug}.json")
