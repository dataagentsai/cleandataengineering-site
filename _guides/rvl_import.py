"""Page: Import mode on a Databricks Unity Catalog lakehouse, metric views, the SQL Power BI generates, workarounds, dbt.
Docs read 10 Dec 2026 (docs.databricks.com AWS pages, docs.getdbt.com, GitHub issue 1106). Illustrative SQL is marked as such; it was not captured from a live trace."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import rvl_draw as D  # noqa: E402

FAQ = [
    ("Can Power BI import a Databricks metric view?", "Not by pointing at it like a table. You can import the result of a hand-written MEASURE() query (a fixed grain), import a wrapper view over it, or publish the metric view as a Power BI semantic model in Import mode. Databricks' own BI compatibility mode is DirectQuery only."),
    ("Does a metric view work with DirectQuery?", "Only through a hand-written native query with MEASURE(), or through the published semantic model, which sends ordinary SUM-style SQL over the underlying columns. Power BI's own generated SQL cannot call MEASURE()."),
    ("Does dbt on Databricks work with Power BI?", "Yes for tables and views: dbt builds gold models in Unity Catalog and Power BI reads them like any table. The dbt Semantic Layer connector for Power BI is DirectQuery only and needs a paid dbt tier."),
]


def code(mod, s):
    return '<pre style="background:#f7f9fd;border:1px solid #ccc;border-radius:8px;padding:8px 10px;overflow:auto;font-size:12.5px">' + mod.E(s) + "</pre>"


def page(mod):
    sec, p, ul, fig, tb = mod.sec, mod.p, mod.ul, mod.fig, mod.tb
    B = mod.BASE
    url = mod.SITE + B + "import-and-metric-views/"
    c = lambda s: code(mod, s)  # noqa: E731
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{B}">Redshift vs lakehouse</a> › Import and metric views</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · Import, metric views, dbt</p>
<h1>Power BI Import on a Databricks lakehouse, with and without a metric view</h1>
<p class="lede">This page follows one example, hop by hop, through <b>Import mode</b> on Delta tables (Unity Catalog, S3, optionally UniForm), first as plain tables and then with a metric view. It shows the SQL Power BI sends, why a metric view breaks it, each workaround with an example, where dbt fits, and what the evidence says about production use. Cost and performance stay in view throughout. Databricks docs read 10 December 2026.</p>
<div class="box"><b>The short answers.</b> (1) Import on plain Delta tables is a normal, documented path, but no named company case or independent benchmark was found, and Databricks' own guidance prefers DirectQuery for facts. (2) A metric view cannot be imported like a table: it stores no rows, and it must be queried with <code>MEASURE()</code>. (3) The usable routes are a hand-written MEASURE() query (fixed grain), a wrapper view, or publishing to a Power BI semantic model. (4) dbt works for building tables and views; its own Power BI connector is DirectQuery only.</div>
<div class="box" style="background:#fff3d6"><b>The docs disagree in two places.</b> Databricks pages still describe a <i>BI compatibility mode</i> (Beta, DirectQuery, SUM only), while Microsoft's Azure Databricks pages say Microsoft removed that option from the connector. I treat it as unavailable. Databricks' desktop page says the <code>Databricks.Query</code> data source is not supported with DirectQuery, yet its BI-tools page recommends the native query option in DirectQuery. Test both before relying on either.</div>
<ul class="toc"><li><a href="#plain">Import, plain tables</a></li><li><a href="#mv">Import, with a metric view</a></li><li><a href="#dq">Does DirectQuery work?</a></li><li><a href="#sql">The SQL, and why it fails</a></li><li><a href="#fix">The workarounds in detail</a></li><li><a href="#dbt">dbt on Databricks</a></li><li><a href="#evidence">Production evidence</a></li><li><a href="#cost">Cost and performance</a></li><li><a href="#faq">Questions</a></li></ul>
{sec("plain", "Case 1", "Import without a metric view: every hop", p("<b>Example.</b> The Sales fact (2 billion rows, about 200 GB of Parquet) and its dimensions, as Delta tables in Unity Catalog on S3. Power BI imports the 8 of 20 columns the report uses, once a day with the last 10% refreshed incrementally.")
 + tb(["Hop", "What runs", "What moves", "Cost or limit"], [
 ("1. Tables in S3", "Databricks jobs (or dbt) write Delta; UniForm may add Iceberg metadata", "Nothing at read time", "S3 storage, about $0.023 per GB-month"),
 ("2. Refresh starts", "Power BI service (through a gateway if the warehouse is private) opens a connection with OAuth or a service principal", "Credentials, query text", "Gateway VM cost if private (about $150 a month in the model)"),
 ("3. SQL runs", "A Databricks SQL warehouse runs a SELECT of the chosen columns, with a date filter for the changed partitions", "Reads only the needed columns and partitions from S3", "Warehouse minutes (a Medium is about $16.8 an hour in the model)"),
 ("4. Rows travel", "The warehouse returns rows to the Power BI service over the connector (ADBC or ODBC)", "Result set, billions of rows on first load; leaves AWS", "About $0.09 per GB leaving AWS; about 99 GB a month in the medium example"),
 ("5. Compression", "Power BI's engine (VertiPaq) dictionary-encodes and compresses each column in memory", "Memory, not S3", "Size must fit the licence or capacity limit"),
 ("6. Clicks", "The formula engine (DAX) answers from memory", "Nothing leaves Power BI", "About 0.15 s a visual in the model; no warehouse involved")], last_v=False)
 + p("Three consequences. <b>Freshness</b> equals the refresh schedule. <b>Unity Catalog rules do not follow the data:</b> row filters and column masks are applied while the warehouse runs the refresh query, so who the refresh runs as decides what is imported, and viewers are then governed by Power BI roles. <b>Networking:</b> a community report says Power BI Desktop's import fetches results from storage, so client IPs may need storage access (Secondary).")
 + p("Databricks' own cheat sheet recommends DirectQuery for facts and Dual for dimensions, not Import, and lists partitioning or incremental refresh if you do import (Docs). Community threads report incremental-refresh and query-folding trouble on the Databricks connector (Secondary)."))}
{sec("mv", "Case 2", "Import with a metric view", p("A metric view is a YAML definition in Unity Catalog: dimensions, measures, and an optional join. It has <b>no rows of its own</b>. Databricks expands it into real SQL when someone asks for measures with <code>MEASURE()</code>. Docs: <i>All measure evaluations in a metric view query must use the MEASURE aggregate function</i>, and <code>SELECT *</code> is not supported on a metric view.")
 + tb(["Route to Import", "How it works", "Result", "Docs say"], [
 ("Point Power BI at the metric view as a table", "The connector lists it with plain columns and Power BI writes SUM(...) over them", "Fails or wrong: measure columns are not ordinary columns", "Power BI cannot produce MEASURE()"),
 ("BI compatibility mode", "Databricks rewrites SUM over a measure column into MEASURE()", "DirectQuery only; Import not supported; SUM only (AVG, distinct count, median give wrong results or errors)", "Beta on Databricks pages; removed per Microsoft pages"),
 ("Native query with MEASURE(), Import", "You write the MEASURE() query; the connector runs it at refresh", "A table at the grain you chose. Works, but frozen at that grain", "Native query option recommended on the BI-tools page"),
 ("Wrapper view over the metric view", "A normal Unity Catalog view with MEASURE() columns; Power BI imports it like a table", "Same as above: frozen grain, but no special connector option", "Docs: works with any tool that reads a table"),
 ("Publish to Power BI, storage mode Import", "Measures become DAX; Power BI copies the underlying data into the model", "Rich Power BI model; data copied; Unity Catalog policies do not apply to the imported data; model empty until first refresh", "Publish page")], last_v=False)
 + p("<b>My analysis, in one line:</b> Import works only when the metric view's logic is baked into a table first (native query or wrapper) or re-expressed as DAX (publish). You lose the main benefit of a metric view, which is one definition answering any grouping."))}
{sec("dq", "Case 3", "Does a metric view work with DirectQuery?", ul([
 "<b>Power BI's own SQL: no.</b> See the SQL below.",
 "<b>Native query with MEASURE(): yes in principle.</b> Each visual's filters then apply to a fixed result, so Power BI re-aggregates the output of your query. That is only correct for additive measures (a revenue SUM is fine; a margin % or distinct count is not).",
 "<b>Published semantic model: yes.</b> Docs: Power BI sends queries to the metric view through Databricks SQL when a visual runs; Power BI calculates measures from the columns of the model table.",
 "<b>Compatibility mode:</b> it rewrote SUM to MEASURE() in DirectQuery, no joins, SUM only; treat as unavailable."]))}
{sec("sql", "The SQL", "What Power BI sends, and why a metric view rejects it", p("<b>Illustrative shape of the SQL</b> Power BI's Databricks connector sends for a bar chart of revenue by month in DirectQuery over an ordinary table. I did not capture this from a live trace; the shape (nested subquery, aliases C1 and C2, a row limit) is typical of DirectQuery.")
 + c("""select `C1`, `C2`
from (
  select `Order Month` as `C1`, sum(`Total Revenue`) as `C2`
  from `main`.`sales`.`orders_metric_view`
  where `Region` = 'EMEA'
  group by `Order Month`
) as `ITBL`
limit 1000001""")
 + p("What a metric view needs instead (Docs, bi-tools page):")
 + c("""SELECT `Order Month`,
       MEASURE(`Total Revenue`)
FROM main.sales.orders_metric_view
WHERE `Region` = 'EMEA'
GROUP BY ALL;""")
 + p("The difference is one word, but it is a different contract:")
 + tb(["Point", "What goes wrong"], [
 ("SUM(`Total Revenue`)", "Total Revenue is a measure, a rule for aggregating, not a stored column. Databricks requires every measure to be wrapped in MEASURE(), so the query is rejected."),
 ("Even if it ran", "SUM over a ratio or distinct count is the wrong number. MEASURE() lets Databricks evaluate the rule at the grain of the GROUP BY. SUM of a per-row value cannot."),
 ("Power BI cannot be told to emit MEASURE()", "The connector builds SQL from model metadata. It has no concept of a measure living in the source, so there is no setting to produce MEASURE(). This is why compatibility mode (rewrite SUM into MEASURE() on the Databricks side) existed."),
 ("SELECT * and metadata calls", "Docs: SELECT * is not supported on a metric view. A tool that explores the table with wildcards breaks (my analysis: Power BI usually names columns, but check the schema-discovery step in a trace).")], last_v=False)
 + p("To capture the real SQL, run a query history export in Databricks while clicking one visual, and compare it with the two forms above. The <a href=\"" + B + "test-plan/\">test plan</a> shows how."))}
{sec("fix", "Workarounds", "The four routes, with examples", p("All examples use one metric view, <code>main.sales.orders_metric_view</code>, with dimensions <i>Order Month</i>, <i>Region</i>, <i>Category</i> and measures <i>Total Revenue</i> (SUM), <i>Order Count</i> (COUNT DISTINCT), <i>AOV</i> (revenue divided by orders).")
 + "<h3>1. Publish to Power BI as a semantic model</h3>"
 + p("Databricks creates a Power BI semantic model from the metric view. Eligible measures become DAX; columns become the model's table. Choose DirectQuery (default) or Import.")
 + c("""# metric view YAML (fragment)
dimensions:
  - name: store_sales
    expr: store_sales
  - name: online_sales
    expr: online_sales
measures:
  - name: total_sales
    expr: SUM(store_sales + online_sales)""")
 + p("Docs: the measure becomes a DAX measure and Power BI sends SQL like <code>SUM(store_sales + online_sales)</code>; Databricks evaluates it. <b>If a column a measure reads is not declared as a dimension, the measure is dropped.</b> Also dropped: measures with more than one window spec (year to date plus prior year), UDFs, geospatial functions, <code>MEASURE(x)</code> on another metric view, cyclic measures, row counts over one-to-many joins. Multi-fact views and views without dimensions fail to publish. Republishing adds new measures and keeps existing fields. In Import mode, Unity Catalog policies do not apply to the imported data. Status: Beta or Private Preview, depending on the page; Docs do not state capacity and XMLA requirements on the page I read, so confirm them on the Power BI service page.")
 + ul(["<b>Good for:</b> simple, new KPIs; a team that wants one definition to start from.", "<b>Not for:</b> year-to-date and prior-year logic, multi-fact models, estates with existing relationships between Power BI tables (the published model is one table per view; check this)."])
 + "<h3>2. Native query with MEASURE(), in Power BI</h3>"
 + p("In Power Query, choose the Databricks connector, open Advanced options and paste a native query. Import runs it at refresh.")
 + c("""SELECT `Order Month`, `Region`, `Category`,
       MEASURE(`Total Revenue`) AS revenue,
       MEASURE(`Order Count`)   AS orders,
       MEASURE(`AOV`)           AS aov
FROM main.sales.orders_metric_view
GROUP BY ALL;""")
 + p("The result is one table at month by region by category. A visual that shows only Region now sums the monthly rows: revenue is fine, <b>orders and AOV are wrong</b> (distinct counts and ratios do not add). Fix: import one query per grain, or keep only additive measures here. The Databricks.Query-versus-DirectQuery conflict above applies if you try DirectQuery.")
 + "<h3>3. A wrapper view</h3>"
 + c("""CREATE VIEW main.sales.orders_report AS
SELECT `Order Month`, `Region`,
       MEASURE(`Total Revenue`) AS revenue,
       MEASURE(`Order Count`)   AS orders
FROM main.sales.orders_metric_view
GROUP BY ALL;""")
 + p("Power BI connects to <code>orders_report</code> like any table, in Import or DirectQuery, with no special connector option and normal Unity Catalog permissions on the view. The grain is frozen in the view. Each extra grouping needs another view, or a wider view that multiplies rows (add Category and the row count can grow by the number of categories). Good for one fixed report.")
 + "<h3>4. Keep the model in Power BI; metric views for everything else</h3>"
 + p("The Power BI model defines <code>Revenue = SUM(Sales[Amount])</code> and the rest in DAX over gold tables. The metric view serves Genie, SQL users and agents. A scheduled test keeps them equal:")
 + c("""-- Databricks
SELECT MEASURE(`Total Revenue`) FROM main.sales.orders_metric_view
WHERE `Order Month` = '2026-11-01';
-- Power BI (DAX Studio / Execute Queries API)
EVALUATE ROW("Revenue", CALCULATE([Revenue], 'Date'[Month] = DATE(2026,11,1)))
-- fail the run if the two differ by more than 0.01%""")
 + p("This is the one I recommend today (my analysis): it keeps the rich Power BI experience and accepts two definitions with a test that catches drift. Where it hurts: every new KPI is written twice.")
 + tb(["Route", "Import works?", "DirectQuery works?", "Grain", "Maintenance", "Verdict"], [
 ("1. Publish", "Yes", "Yes (default)", "Flexible, within eligible measures", "Re-publish on changes", "Pursue for simple KPIs"),
 ("2. Native query", "Yes", "Conflicting docs", "One fixed query per grain", "Edit queries in each report", "Drop beyond one report"),
 ("3. Wrapper view", "Yes", "Yes", "Frozen in the view", "One view per grouping", "Pursue for one fixed report"),
 ("4. Keep DAX + test", "Yes", "Yes", "Fully flexible", "Two definitions plus a test", "Pursue (default)")], last_v=True))}
{sec("dbt", "dbt", "Does dbt on Databricks work with Power BI?", tb(["Question", "Answer", "Evidence"], [
 ("dbt builds tables and views in Unity Catalog, Power BI reads them", "Yes. dbt is upstream of Power BI; Power BI sees ordinary Delta tables or views, in Import or DirectQuery. dbt tests give you the 'same number' checks.", "My analysis (mainstream pattern)"),
 ("dbt Semantic Layer (MetricFlow) connector for Power BI", "Power BI sends SQL to dbt's Semantic Layer, which compiles the metric query. Import mode is not supported (an import tries to select a whole table, which is not a valid metric query); use DirectQuery. Aggregations defined in Power BI are ignored. Needs a dbt Starter or Enterprise account and an installed connector; the page is marked Preview, an older page says private beta.", "Docs (dbt)"),
 ("dbt materialization for Databricks metric views", "No shipped 'metric_view' materialization found. A GitHub issue (1106) proposes it. Until then, create the metric view with a post-hook or macro.", "Secondary (issue)"),
 ("Where it fits", "Use dbt for gold tables and tests. Put shared meaning in dbt's semantic layer or in metric views, not both; Power BI still needs a bridge from either.", "My analysis")], last_v=False))}
{sec("evidence", "Evidence", "Is Databricks Unity Catalog to Power BI Import proven?", tb(["Question", "What I found", "Type"], [
 ("Named company, Databricks to Power BI Import", "None found in this research. Earlier company-map work found no named Databricks-on-AWS plus Power BI customer either.", "Gap"),
 ("Vendor guidance", "Databricks' Power BI cheat sheet: DirectQuery for facts, Dual for dimensions, not Import; partitioning or incremental refresh if you import.", "Vendor, opened via search result"),
 ("Practitioner reports", "Threads on incremental refresh and query folding with the Databricks connector; one write-up got incremental refresh working on a partitioned Delta table.", "Community"),
 ("Benchmark", "None independent for Import from Databricks. Import itself is the mode with the best-known behaviour: in-memory column store answers clicks.", "Gap"),
 ("Redshift comparison", "Return-It is the one named Redshift plus Power BI client in the earlier research; mode and cost not stated.", "Partner")], last_v=False)
 + p("See the <a href=\"" + B + "company-map/\">company map</a> for every named company and the <a href=\"" + B + "evidence/\">evidence page</a> for how each source was classified. <b>Treat Import from a Unity Catalog lakehouse as technically routine but unproven in public;</b> run a pilot."))}
{sec("cost", "Comparison", "Cost and performance, side by side (medium estate, from the simulator)", tb(["Path or workaround", "Monthly cost", "Visual speed", "GB leaving AWS", "Notes"], [
 ("A1 Redshift, Import", "$86", "0.15 s", "99", "Model, list prices"),
 ("C1 Databricks SQL, Import (plain tables)", "$114", "0.15 s", "99", "Warehouse minutes at refresh only"),
 ("Native query or wrapper view, Import", "about C1", "0.15 s", "about 99", "My analysis: same refresh cost, fixed grain"),
 ("Published metric view, Import", "about C1", "0.15 s", "about 99", "My analysis; data copied, policies not applied"),
 ("C2 Databricks SQL, DirectQuery", "$1,305", "1 s", "70", "Warehouse awake for clicks"),
 ("Wrapper view or published model, DirectQuery", "about C2", "about 1 s", "about 70", "My analysis; metric-view expansion adds warehouse work"),
 ("C3 Import aggregates plus DirectQuery detail", "$1,490", "0.3 s", "989", "Composite"),
 ("D1 Delta on S3 via OneLake, Direct Lake", "$5,075", "0.15 s warm", "12", "Fabric F128; end to end unverified")], last_v=False)
 + p("The medium estate is the worked example (2,000 M-row fact, 500 licensed and 200 daily viewers). Totals exclude Power BI licences. Run your own numbers in the <a href=\"" + B + "paths-simulator/\">path simulator</a>; see <a href=\"" + B + "cost-examples/\">sample costs</a> for small and large estates. <b>The point:</b> Import is the cheapest and fastest at click time on every engine, and the cost of a metric view is not money but the loss of its flexible grain."))}
{sec("faq", "Questions", "Short answers", mod.C.faq(FAQ))}"""
    return url, mod.shell("import-and-metric-views/", "", inner, ""), FAQ
