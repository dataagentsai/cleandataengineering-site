"""Same burst, any engine. Prints p50/p95 and total seconds. Cost is up to you: keep N small first.

   pip install databricks-sql-connector redshift_connector pyathena
   ENGINE=databricks|redshift|athena  N=200  PARALLEL=50  SQL_FILE=page.sql python loadtest.py
Credentials come from environment variables or your own config, never from this file.
"""
import os, time, statistics, concurrent.futures as cf

ENGINE = os.environ["ENGINE"]
N = int(os.environ.get("N", "100"))
PAR = int(os.environ.get("PARALLEL", "50"))
SQLS = [s.strip() for s in open(os.environ["SQL_FILE"]).read().split(";") if s.strip()]  # one visual per statement


def connect():
    if ENGINE == "databricks":
        from databricks import sql
        return sql.connect(server_hostname=os.environ["DBX_HOST"], http_path=os.environ["DBX_HTTP_PATH"],
                           access_token=os.environ["DBX_TOKEN"])
    if ENGINE == "redshift":
        import redshift_connector
        return redshift_connector.connect(host=os.environ["RS_HOST"], database=os.environ["RS_DB"],
                                          user=os.environ["RS_USER"], password=os.environ["RS_PASSWORD"])
    from pyathena import connect as ac
    return ac(s3_staging_dir=os.environ["ATHENA_OUT"], region_name=os.environ["AWS_REGION"], work_group=os.environ.get("ATHENA_WG", "primary"))


def one(i):
    t0 = time.time()
    try:
        conn = connect()
        cur = conn.cursor()
        cur.execute(SQLS[i % len(SQLS)])
        cur.fetchall()
        conn.close()
        return time.time() - t0, None
    except Exception as e:  # queue rejections and quota errors are findings, count them
        return time.time() - t0, type(e).__name__


if __name__ == "__main__":
    start = time.time()
    with cf.ThreadPoolExecutor(PAR) as ex:
        res = list(ex.map(one, range(N)))
    ok = sorted(t for t, e in res if e is None)
    errs = [e for _, e in res if e]
    print(f"{ENGINE}: {len(ok)}/{N} ok, errors={len(errs)} {set(errs)}")
    if ok:
        print(f"p50={statistics.median(ok):.1f}s p95={ok[int(len(ok)*0.95)-1]:.1f}s wall={time.time()-start:.0f}s")
