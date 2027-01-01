"""The code, start to finish: /learn/databricks-end-to-end/code/.

    python3 _guides/databricks_code_walkthrough.py

Snippets are read from ~/investment-lakehouse at build time, so the page shows the real code.
"""
import ast
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import databricks_end_to_end as G  # noqa: E402  (fig, flow, page CSS)
from diagrams import arrow, box, svg, text  # noqa: E402

C, M, wb, E = G.C, G.M, G.wb, G.E
REPO_DIR = Path.home() / "investment-lakehouse"
URL = G.URL + "code/"
BASE = "/learn/databricks-end-to-end/"


def read(path):
    return (REPO_DIR / path).read_text()


def fn(path, name):
    """(signature, source) of one function in the repo."""
    source = read(path)
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return f"{name}({', '.join(a.arg for a in node.args.args)})", ast.get_source_segment(source, node)
    raise KeyError(name)


def chunk(path, start, end):
    """The part of a file from `start` up to (not including) `end`."""
    source = read(path)
    a = source.index(start)
    return source[a:source.index(end, a + len(start)) if end else len(source)].rstrip()


def show(path, name):
    signature, source = fn(path, name)
    return C.code(source, f"{signature}  ·  {path}")


def io(inputs, call, outputs, note):
    """Inputs on the left, the function in the middle, outputs on the right."""
    rows = max(len(inputs), len(outputs))
    height = rows * 58
    b = ""
    for column, items, x, fill in ((0, inputs, 10, "grey"), (1, outputs, 770, "mint")):
        start = 8 + (height - len(items) * 58) / 2
        for i, item in enumerate(items):
            y = start + i * 58
            b += box(x, y, 260, 48, item, "", fill)
            b += arrow(x + 264, y + 24, 346, 8 + height / 2 - 5) if column == 0 else arrow(694, 8 + height / 2 - 5, x - 4, y + 24)
    b += box(350, 8 + height / 2 - 38, 340, 66, call, "", "butter")
    return G.fig(svg(1040, height + 12, b, note), note)


def steps(items, note):
    """A vertical list of stages: (title, detail, fill)."""
    b = ""
    for i, (title, detail, fill) in enumerate(items):
        y = 8 + i * 80
        b += box(30, y, 330, 58, title, "", fill) + text(390, y + 35, detail, 17, "start", "#1F1F1F")
        if i < len(items) - 1:
            b += arrow(195, y + 60, 195, y + 78)
    return G.fig(svg(1040, len(items) * 80, b, note), note)


def page():
    the_map = steps([
        ("1. Metadata store", "Postgres: what to pull. sql/metadata_store.sql (not run)", "lilac"),
        ("2. Ingestion", "Azure Data Factory: source to drop point. adf/*.json (not run)", "lilac"),
        ("3. Drop point", "files in a volume. src/generate.py stands in for ingestion", "white"),
        ("4. Bronze", "notebooks/02_bronze.py", "bronze"),
        ("5. Silver", "notebooks/03_silver.py and src/pipeline.py", "silver"),
        ("6. Gold", "notebooks/04_gold.py and src/pipeline.py", "gold"),
        ("7. Quality and governance", "config/feeds.json, sql/governance.sql", "rose"),
        ("8. Serve", "sql/materialized_views.sql, then Power BI", "mint"),
    ], "Start at the top. Purple steps are written but not run; the rest has run on Databricks (Power BI is yours to build).")

    adf = steps([
        ("lkp_datasets (Lookup)", "SELECT * FROM ingest.datasets_to_load()", "lilac"),
        ("fe_dataset (ForEach)", "runs pl_ingest_one once per row, with parameters item and run_date", "white"),
        ("scr_start_run (Script)", "ingest.start_run(source, dataset) returns run_id", "lilac"),
        ("sw_type (Switch on item.type)", "file: binary copy · api: REST to JSON · database: query to Parquet", "white"),
        ("scr_succeeded / scr_failed", "ingest.finish_run(...); the watermark moves only on success", "lilac"),
        ("dbx_medallion (Databricks Job)", "jobId, jobParameters: catalog = invest", "bronze"),
    ], "pl_ingest calls pl_ingest_one for each dataset, then starts the Databricks job.")

    child = json.loads(read("adf/pl_ingest_one.json"))
    parent = json.loads(read("adf/pl_ingest.json"))
    by_name = {a["name"]: a for a in parent["properties"]["activities"] + child["properties"]["activities"]}
    database_case = next(c for c in by_name["sw_type"]["typeProperties"]["cases"] if c["value"] == "database")

    adf_params = C.table(["Parameter", "Where", "Example"], [
        ["run_date", "both pipelines", "2026-03-02"],
        ["databricks_job_id", "pl_ingest", "the id of the daily job"],
        ["item", "pl_ingest_one", "one row: source, dataset, type, format, object, watermark"],
    ])

    rules = []
    for feed in json.loads(read("config/feeds.json")):
        names = [r["name"] for r in feed["rules"]] + (["bad_isin"] if "isin_column" in feed else []) + ["duplicate"]
        rules.append([feed["name"], ", ".join(feed["keys"]), ", ".join(names), feed["owner"]])

    quality_map = steps([
        ("Drop point", "file arrived? size and row count in run_log (design)", "white"),
        ("Bronze", "nothing rejected; unexpected values kept in _rescued_data; profile per column", "bronze"),
        ("Silver", "duplicates, required fields, allowed values, dates, prices, ISIN check digit", "silver"),
        ("Gold", "unknown security, unknown account, no price; completeness and accuracy scores", "gold"),
        ("Reporting", "view total must equal fact total (a query, run by hand)", "mint"),
    ], "Quality is checked at every stage, and a failure is recorded, not hidden.")

    decisions = C.table(["Decision", "Implemented with", "State"], [
        ["One catalog, a schema per layer", "Unity Catalog three-level names", "built"],
        ["Bronze and silver are for engineers", "No grants to consumers", "built"],
        ["Consumers read views, never tables", "GRANT SELECT on each view", "built"],
        ["Client identifier is masked", "View with is_account_group_member('data_stewards')", "built; create the group to unmask"],
        ["Data is classified", "Tags: domain, classification, sensitive", "built"],
        ["Every dataset has an owner", "Table comments; owner in feeds.json", "built"],
        ["Lineage from file to report", "Unity Catalog lineage, plus _file in bronze", "built"],
        ["Managed tables only", "No LOCATION clause anywhere", "built"],
        ["Passwords never in metadata", "secret_name points to Key Vault", "design"],
        ["Dev and prod kept apart", "A catalog per environment, set by the catalog parameter", "design"],
        ["Who read what", "Unity Catalog audit system tables", "not tried"],
    ])

    ai = C.table(["Where", "What AI does", "State"], [
        ["Building this project", "An AI coding assistant wrote code, tests and diagrams; results were checked by tests and runs", "used"],
        ["Inside the pipeline", "Nothing. Every rule and number is plain, repeatable code", "not used"],
        ["PDF statements", "ai_parse_document turns a PDF into fields, then the same rules check them", "can use"],
        ["Ask questions in English", "A Genie space over the gold views", "can use"],
        ["Dashboards", "AI/BI dashboard on the same views, with Genie beside it", "can use"],
        ["Exception triage", "ai_query suggests a likely cause; a person decides", "can use"],
        ["Quality monitoring", "Databricks data quality monitoring flags unusual volume or values", "can use"],
        ["Documentation", "AI-suggested table and column comments, reviewed by the owner", "can use"],
    ])

    genie = steps([
        ("User asks", "\"What was the value of the Income fund on 3 March?\"", "sky"),
        ("Genie space", "knows the four gold views, their comments and example questions", "butter"),
        ("SQL warehouse", "runs the SQL Genie wrote; Unity Catalog permissions still apply", "white"),
        ("Answer", "a table or chart, with the SQL shown so it can be checked", "mint"),
    ], "A conversational agent over governed views (not set up yet).")

    index = C.table(["Function", "Parameters", "What it gives back", "Called by"], [
        [name, ", ".join(a for a in fn(path, name)[0].split("(")[1].rstrip(")").split(", ")), gives, by] for path, name, gives, by in [
            ("src/generate.py", "write", "files in the drop point", "01_source_drop"),
            ("src/pipeline.py", "load_feeds", "feed settings by name", "every notebook"),
            ("src/pipeline.py", "profile", "empty and distinct counts per column", "03_silver"),
            ("src/pipeline.py", "check", "good rows, exceptions", "03_silver"),
            ("src/pipeline.py", "isin_ok", "true or false", "check"),
            ("src/pipeline.py", "golden_securities", "one row per security", "04_gold"),
            ("src/pipeline.py", "positions_with_value", "valued positions, exceptions", "04_gold"),
            ("src/pipeline.py", "add_analytics", "market value, yield, duration", "positions_with_value"),
            ("src/pipeline.py", "scorecard", "completeness and accuracy", "04_gold"),
        ]])

    body = f"""{M.CSS}
<style>pre.code {{ overflow-x:auto; font-size:12.5px; line-height:1.5; background:#F7F7F5; border:1.5px solid #1F1F1F; border-radius:10px; padding:12px 14px; max-width:100%; }}</style>
<p class="crumbs"><a href="/learn/">Learn</a> / <a href="{BASE}">Databricks end to end</a> / The code</p>
<h1>The code, start to finish</h1>
<p class="lede">One diagram and one snippet per step: what goes in, which function runs, what comes out.</p>
{the_map}

<h2>1. Metadata store (Postgres)</h2>
{io(["ingest.source", "ingest.dataset"], "datasets_to_load()", ["one row per dataset"], "Data Factory asks the metadata store what to pull.")}
{C.code(chunk("sql/metadata_store.sql", "CREATE TABLE ingest.source", "CREATE TABLE ingest.run_log"), "Who sends data, and what they send")}
{C.code(chunk("sql/metadata_store.sql", "-- What should be loaded now?", "INSERT INTO ingest.source"), "The three functions Data Factory calls")}

<h2>2. Ingestion (Azure Data Factory)</h2>
{adf}
{adf_params}
{C.code(json.dumps(by_name["set_folder"]["typeProperties"], indent=2), "The drop point folder, built from parameters")}
{C.code(json.dumps(database_case["activities"][0]["typeProperties"], indent=2), "Database copy: only rows newer than the watermark")}
{C.code(json.dumps(by_name["dbx_medallion"]["typeProperties"], indent=2), "Hand over to Databricks")}
<p class="note">Not deployed. Linked services and datasets are yours to create. To join it to the Databricks job: give each feed a folder path and format in feeds.json, read those in the bronze notebook, and remove the sample source_drop task.</p>

<h2>3. Drop point</h2>
{io(["root: the volume path", "day: 1 or 2"], "generate.write(root, day)", ["<feed>/<feed>_<date>.csv"], "In the practice run, sample files replace the ingestion above.")}
{show("src/generate.py", "write")}

<h2>4. Bronze</h2>
{io(["files in the drop point", "feed: name, format"], "Auto Loader loop", ["invest.bronze.<feed>"], "One loop loads every feed. A rerun loads nothing twice.")}
{C.code(chunk("notebooks/02_bronze.py", "for name, feed in FEEDS.items():", None), "notebooks/02_bronze.py")}

<h2>5. Silver</h2>
{io(["bronze: DataFrame", "cfg: one feed entry"], "check(bronze, cfg)", ["good rows", "exceptions"], "One function, every feed. The rules come from the metadata.")}
{show("src/pipeline.py", "check")}
{C.code(chunk("notebooks/03_silver.py", "profiles, exceptions", "spark.createDataFrame"), "How the notebook calls it")}

<h2>6. Gold</h2>
{io(["silver.vendor_a", "silver.vendor_b"], "golden_securities(a, b)", ["gold.dim_security"], "Golden copy: vendor A wins, vendor B fills gaps.")}
{show("src/pipeline.py", "golden_securities")}
{io(["positions", "securities", "accounts", "prices"], "positions_with_value(...)", ["gold.fact_position", "exceptions"], "Join, then calculate. A position that cannot be linked is set aside.")}
{show("src/pipeline.py", "positions_with_value")}
{show("src/pipeline.py", "add_analytics")}

<h2>7. Data quality: where, and which checks</h2>
{quality_map}
{C.table(["Feed", "Key", "Rules in silver", "Owner"], rules)}
{show("src/pipeline.py", "scorecard")}

<h2>8. Governance with Unity Catalog</h2>
{decisions}
{C.code(chunk("sql/governance.sql", "-- 2. Classify", "-- 4."), "Classify and mask · sql/governance.sql")}
{C.code(chunk("sql/governance.sql", "-- 4. Least privilege", None), "Least privilege")}
<p class="note">Applied on the practice workspace; tags, comments, the masked view and the grants were still there after the job ran again.</p>

<h2>9. Serve</h2>
{io(["gold.fact_position", "gold dimensions", "silver.exceptions"], "materialized views", ["mv_fund_value", "mv_sector_exposure", "mv_open_exceptions"], "Pre-calculated totals for reports. Refresh them after each load.")}
{C.code(chunk("sql/materialized_views.sql", "CREATE OR REPLACE MATERIALIZED VIEW invest.gold.mv_sector_exposure", "CREATE OR REPLACE MATERIALIZED VIEW invest.gold.mv_open"), "sql/materialized_views.sql")}

<h2>10. Where AI is used, and could be</h2>
{ai}
{genie}
<p>To try Genie: open Genie in the workspace, make a space, add the four gold views, add a few example questions, then check every answer's SQL before you trust it.</p>

<h2>Run it all</h2>
{C.code('''git clone {G.REPO}
cd investment-lakehouse
pytest -q                                              # table-driven tests, no cluster
databricks bundle deploy -p free
databricks bundle run daily -p free                    # day 1
databricks bundle run daily -p free --params day=2     # corrections
# then in the SQL warehouse: sql/materialized_views.sql, then sql/governance.sql''', "Order matters: job, views, governance")}
<h3>Every function on one screen</h3>
{index}
<p><a href="{BASE}">Back to the design guide and interview practice</a></p>
"""
    body = body.replace("{G.REPO}", G.REPO)
    desc = "Diagram-first code walkthrough: metadata store, Data Factory ingestion, medallion on Databricks, data quality, Unity Catalog governance and AI."
    return wb.page("Databricks end to end: the code, start to finish", desc, URL, body)


if __name__ == "__main__":
    out = G.ROOT / "learn" / "databricks-end-to-end" / "code"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("walkthrough ->", out)
