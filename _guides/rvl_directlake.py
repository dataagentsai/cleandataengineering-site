"""New pages for /learn/redshift-vs-lakehouse/: how Power BI works, Direct Lake, all paths, concerns, path simulator.

Facts marked Docs were read on 10 Dec 2026 on learn.microsoft.com (Direct Lake overview, how it works, security,
OneLake shortcuts, Iceberg tables, aggregations, licences). Numbers marked 'my analysis' or 'assumption' are modelling choices.
The worked example (a 2-billion-row sales fact and four dimensions) is illustrative, not a client's data.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import rvl_draw as D  # noqa: E402

EX_NOTE = ("<p><b>Worked example used on these pages (illustrative, not a client's data).</b> One fact table, <b>Sales</b>: 2,000,000,000 rows "
           "(five years at about 1.1 million rows a day), about 200 GB stored as compressed Parquet. Four dimensions: <b>Date</b> 3,650 rows, "
           "<b>Store</b> 5,000, <b>Product</b> 200,000, <b>Customer</b> 8,000,000 (together about 6 GB). A Power BI aggregate table "
           "(day by product category by region) would hold about 18 million rows, under 1% of the fact.</p>")

EX_TABLE = [
    ("Sales (fact)", "2,000,000,000", "about 200 GB", "20 columns; a typical page touches about 8", "Where the cost and the limits come from"),
    ("Customer (dimension)", "8,000,000", "about 4 GB", "Many text columns, high cardinality", "Big for a dimension; slow to filter in DirectQuery"),
    ("Product (dimension)", "200,000", "under 1 GB", "Category, brand, size", "Fits any mode easily"),
    ("Store (dimension)", "5,000", "tiny", "Region, format", "Dual or Import"),
    ("Date (dimension)", "3,650", "tiny", "Day, month, year, fiscal", "Always Import or Dual"),
    ("Sales aggregate", "18,000,000", "about 2 GB", "Day x category x region", "Answers about 70% of clicks if built well (my analysis)"),
]


def _faq(mod, items):
    return mod.C.faq(items)


# ================================================================= how Power BI works
FAQ_B = [
    ("How does Power BI actually answer a click?", "A visual sends a DAX query to the semantic model. In Import and Direct Lake the model's in-memory column store (VertiPaq) answers it. In DirectQuery the model translates the query to SQL and the source database answers it. Either way the formula engine works out the measure and the result comes back as a table of numbers for the visual."),
    ("What is the difference between a semantic model and a metric view?", "A Power BI semantic model holds tables, relationships, DAX measures and row-level security roles inside Power BI. A Databricks metric view holds measure and dimension definitions in Unity Catalog, queried with MEASURE() in SQL. They solve the same problem in two places, and they do not read each other directly today."),
    ("Why do the Power BI limits matter more than the database?", "Because Power BI decides how many queries one page sends, how many run at once, how big a result can be, and whether the database ever sees the viewer's identity. The database only answers what it is asked."),
]


def page_basics(mod):
    sec, p, ul, fig, tb = mod.sec, mod.p, mod.ul, mod.fig, mod.tb
    url = mod.SITE + mod.BASE + "power-bi-basics/"
    modes = [
        ("Import", "A compressed copy of the data inside Power BI memory", "At refresh: 8 a day on Pro, 48 on Premium or Fabric (confirm limits)", "Power BI's own engine, in memory", "Model size: about 1 GB on Pro; up to the capacity's memory on Premium or Fabric (25 GB at F64, 400 GB at F1024)", "Fast clicks and every DAX feature; stale between refreshes; refresh costs the source", "Pursue for hot pages"),
        ("DirectQuery", "Nothing copied; each visual becomes a SQL query to the source", "Live, as fresh as the source", "The source database, one query per visual", "Max 1 million rows returned per query; about 4 minutes timeout; default 10 connections per source (the site's earlier pages)", "Always fresh and no size cap; slow when the source queues; some DAX unavailable; the source is billed per click", "Pursue for small fresh pages"),
        ("Direct Lake (Fabric only)", "Lake files are loaded into Power BI memory column by column, on first use", "Automatic reframing when the Delta log changes (metadata only)", "Power BI's own engine, in memory, after loading", "Rows per table and memory by capacity size (F64: 1,500 million rows, 25 GB; F128: 3,000 million, 50 GB)", "Import speed without a copy job; needs a Fabric capacity and Delta tables in OneLake; fails (on OneLake) when a table exceeds a limit", "Pilot"),
        ("Composite", "Import for some tables, DirectQuery or Direct Lake for others", "Mixed", "Both, query by query", "Aggregates should be at least 10 times smaller than the detail table (Docs)", "Best for very large facts; most complex to build; aggregates are ignored when the source uses single sign-on (Docs, since Aug 2022)", "Pursue for large facts"),
    ]
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › How Power BI works</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · start here</p>
<h1>How Power BI works, from zero</h1>
<p class="lede">Every comparison on this site rests on a few facts about Power BI. This page teaches them with one worked example, so the other pages make sense: what a click does, where numbers come from, what the engine inside Power BI is, what each mode costs, and where the meaning of a number should live.</p>
<ul class="toc"><li><a href="#anatomy">Four layers</a></li><li><a href="#example">The example data</a></li><li><a href="#click">One click, step by step</a></li><li><a href="#engine">The engine inside</a></li><li><a href="#modes">The modes, with numbers</a></li><li><a href="#semantic">Two semantic layers</a></li><li><a href="#perf">Performance objects</a></li><li><a href="#capacity">Capacity and licences</a></li><li><a href="#faq">Questions</a></li></ul>
{sec("anatomy", "The big picture", "Four layers, and who does the work", fig(D.d_pbi_anatomy(), "Report, semantic model, storage mode, source. The storage mode decides who answers.")
 + p("<b>Plain words.</b> A <b>report</b> is pictures. Behind it sits a <b>semantic model</b>: the tables, how they join, the measures (such as revenue) and who may see which rows. The model gets its numbers according to a <b>storage mode</b>. The <b>source</b> is where the data really lives."))}
{sec("example", "A worked example", "The data we will use on every page", EX_NOTE + tb(["Table", "Rows", "Stored size", "Shape", "Why it matters"], EX_TABLE, last_v=False))}
{sec("click", "What happens on a click", "One visual, step by step", tb(["Step", "Import or Direct Lake (warm)", "DirectQuery", "Who works"], [
    ("1 A person picks region = West", "A filter is applied in the report", "Same", "Browser"),
    ("2 The visual asks for revenue by month", "A DAX query goes to the semantic model", "Same", "Power BI service"),
    ("3 The model works out the measure", "Formula engine plans it; the storage engine scans only the needed columns in memory", "Formula engine plans it, then the SQL generator writes a query", "Power BI engine"),
    ("4 Data is read", "Compressed columns in memory (about 8 of 20 columns for this page)", "The source scans its own storage; Power BI waits", "Memory vs the source"),
    ("5 A table of numbers returns", "Typically a fraction of a second (assumed 0.15 s)", "Source latency plus network (assumed 0.8 to 3 s, longer if queued)", "-"),
    ("6 One page is 20 to 30 visuals", "All answered in the same engine", "20 to 30 SQL queries; Power BI lets about 6 per person run at once", "This is how a rush becomes a queue")], last_v=False)
 + p("Direct Lake adds one case: if a needed column is not yet in memory, it is first loaded from the lake files (the <b>cold</b> case), then answered like Import. For the example, the first page needs about 20 GB of columns, so a cold start can take minutes when the files sit in another cloud. See the <a href=\"" + mod.BASE + "direct-lake/\">Direct Lake page</a>."))}
{sec("engine", "Under the hood", "The engine inside Power BI", ul([
    "<b>Two engines.</b> The <b>formula engine</b> understands DAX, works out measures and decides what to fetch. The <b>storage engine</b> fetches and scans data. In Import and Direct Lake the storage engine is <b>VertiPaq</b>, a column store that works on compressed data. In DirectQuery the storage engine is replaced by SQL sent to the source (Docs: Direct Lake and Import queries are processed by VertiPaq, DirectQuery federates queries to the source). DAX Studio shows the split.",
    "<b>Compression.</b> VertiPaq stores each column separately and encodes it with a dictionary of distinct values, so a column of 8 million customer names becomes a list of numbers. It works best on low-cardinality columns and worst on unique ones (Docs: high-cardinality columns slow performance; integers beat strings). This is why Direct Lake and Import care so much about column types and cardinality.",
    "<b>Memory is the budget.</b> Everything answered in memory must fit, so size limits come from memory: 25 GB per model at F64, 400 GB at the top sizes (Docs). Import above about 1 GB needs more than a Pro licence (Secondary, confirm).",
    "<b>Why one click can be many queries.</b> Each visual is its own DAX query; DirectQuery turns each into SQL. A 20-visual page is about 26 queries (assumed 1.3 per visual) before caches answer some of them."])
 + p("<b>Pros and cons of the in-memory engine, with numbers.</b> Pro: about 0.15 s a visual and thousands of concurrent clicks without touching the source (assumed, the Direct Lake and Import path). Con: it must fit in memory, refresh or reframing is needed, and a capacity or memory limit shows up as failure or paging, not as a slow query."))}
{sec("modes", "Compare the modes", "Import, DirectQuery, Direct Lake and composite, with the numbers", tb(["Mode", "Where the data is", "Freshness", "Who answers", "Size limit", "In one line", "Verdict"], modes) + mod.CHECK_NOTE)}
{sec("semantic", "Two semantic layers", "The meaning of a number can live in Power BI or in Databricks", tb(["", "Power BI semantic model", "Databricks metric view", "Redshift or S3 Tables"], [
    ("What it is", "Tables, relationships, DAX measures, hierarchies, row-level security roles, calculation groups", "YAML definition of measures and dimensions in Unity Catalog, queried with MEASURE() in SQL (GA 2 Apr 2026)", "No native layer: views and materialized views only"),
    ("Who can use it", "Power BI reports, Excel, Copilot and data agents", "Genie, SQL, dashboards and notebooks; Power BI only through a one-way Beta publish", "Anything that can run SQL; no shared definitions"),
    ("Security", "Roles filter rows in Import; engine rules apply in DirectQuery with single sign-on", "Unity Catalog row filters and column masks for the asker", "Redshift rules or Lake Formation"),
    ("Strength", "Richest authoring, the most used BI front end", "One definition for every consumer on the platform", "Simple"),
    ("Weakness", "Definitions are invisible to non-Power BI tools", "Power BI cannot write MEASURE(); publish drops some measures", "Each tool re-defines revenue"),
    ("Rule (my analysis)", "Own each KPI in exactly one place, and generate the other from it; two hand-written definitions will drift", "Same", "Add a layer or accept drift")], last_v=False)
 + p(f'More on this in <a href="{mod.BASE}semantic-and-security/">logic and security in two places</a>.'))}
{sec("perf", "Performance objects", "The things you build to make clicks fast", tb(["Object", "Where it lives", "What it does", "Numbers and limits", "Works with"], [
    ("Power BI aggregation table", "Inside the Power BI model", "An Import summary answers queries that match its grain; misses fall through to DirectQuery detail", "Aim for at least 10 times fewer rows (18 M against 2,000 M here). The detail table must be DirectQuery. Ignored when the source uses single sign-on (Docs)", "Composite over Redshift, Databricks, Athena"),
    ("Automatic aggregations", "Power BI Premium or Fabric", "Power BI learns from query logs and builds system aggregates itself", "Needs a capacity; refreshed with the model (Docs)", "DirectQuery sources"),
    ("Dual dimensions", "Power BI", "Slicers answer from memory, facts go to the source in one joined query", "Keep fact tables DirectQuery (Docs)", "Composite"),
    ("Redshift materialized view", "Redshift", "Stores a query result; Redshift can refresh it incrementally", "Incremental refresh falls back to full with outer joins or mutable functions; auto refresh default interval 300 s and not allowed with mutable functions or a view on a view (Docs, via search summary)", "DirectQuery, Import refresh"),
    ("Databricks materialized view", "Databricks SQL (Unity Catalog managed table)", "Stores a query result, refreshed by a serverless pipeline", "Incremental refresh needs serverless compute; sources with row filters or column masks refresh in full (Docs, via search summary)", "DirectQuery, Import refresh"),
    ("Databricks metric view", "Unity Catalog", "A governed definition of measures, not a stored result", "Power BI cannot query it directly (Beta publish only)", "Genie, SQL"),
    ("Table layout: sort or distribution keys, liquid clustering, Z-order, V-Order, compaction", "Redshift, Delta, Iceberg", "Lets the engine skip data, or lets Direct Lake load fewer, larger segments", "Direct Lake prefers row groups of 1 to 16 million rows, under 10,000 files at the top sizes (Docs)", "All"),
    ("Result and query cache", "Redshift, Databricks SQL, Power BI", "Repeats are free", "Power BI per-user SSO fragments caches (my analysis)", "DirectQuery")], last_v=False)
 + p("<b>What this means for the example.</b> The 18-million-row aggregate answers day-by-category-by-region visuals from memory in a fraction of a second; a drill to one customer misses the aggregate and runs a SQL query against the 2-billion-row fact. That split, not the engine brand, usually decides how a DirectQuery estate feels."))}
{sec("capacity", "Fabric capacity and licences", "What a capacity is, in two paragraphs", p("A <b>Fabric capacity</b> is a block of compute you rent in Azure, measured in capacity units (CU): F2 is 2 CU, F64 is 64 CU. Power BI queries, refreshes, Spark jobs and SQL queries all draw from the same pool; busy periods are smoothed and, if you overspend, operations are delayed or rejected (Docs). It is billed per second, can be paused, and a reservation lowers the price (Docs). The full guardrail table is on the <a href=\"" + mod.BASE + "direct-lake/\">Direct Lake page</a>.")
 + p("<b>Licences.</b> On F64 and larger, viewers need only a free licence plus the Viewer role. Below F64 every viewer needs Pro or Premium per user. Authors need Pro or PPU everywhere. PPU does not provide a Fabric capacity (all Docs). Direct Lake needs a Fabric capacity; Import and DirectQuery do not."))}
{sec("faq", "FAQ", "Questions people ask", _faq(mod, FAQ_B))}"""
    return url, mod.shell("power-bi-basics/", "", inner, ""), FAQ_B


# ================================================================= Direct Lake
FAQ_DL = [
    ("Is Direct Lake available for data in AWS?", "Not natively. Direct Lake reads Delta tables in OneLake, which runs in Azure. Data in S3 can be reached through an S3 shortcut, so Power BI loads the Parquet files across clouds, read-only, using an IAM key, with optional caching of 1 to 28 days. It is documented, but no public production case at scale was found."),
    ("Is Direct Lake faster than Import?", "Not on independent evidence. SQLBI, an independent consultancy, reports Import is generally at least as fast; Direct Lake is similar only in the best case. Direct Lake's advantage is no copy job and fast reframing, not faster clicks."),
    ("What happens if my table is too big for the capacity?", "On Direct Lake over OneLake the model fails to refresh and cannot be queried until the Delta table is brought inside the limits or the capacity is raised. There is no DirectQuery fallback (Docs). Only the older SQL-endpoint variant falls back."),
    ("Does Unity Catalog security apply in Direct Lake?", "Not when files are read through a shortcut: access is decided by the IAM key on the shortcut, OneLake security and the Power BI model, not by Unity Catalog row filters or column masks (my analysis from how shortcuts authorise). Test it with a restricted user."),
]


def page_dl(mod):
    sec, p, ul, fig, tb = mod.sec, mod.p, mod.ul, mod.fig, mod.tb
    url = mod.SITE + mod.BASE + "direct-lake/"
    sku_rows = []
    sku = [("F2 to F8", 2, 8, "1,000", "300", "10", "3"), ("F32", 32, 32, "1,000", "300", "40", "10"), ("F64", 64, 64, "5,000", "1,500", "Unlimited", "25"),
           ("F128", 128, 128, "5,000", "3,000", "Unlimited", "50"), ("F256", 256, 256, "5,000", "6,000", "Unlimited", "100"),
           ("F512", 512, 512, "10,000", "12,000", "Unlimited", "200"), ("F1024 and up", 1024, 1024, "10,000", "24,000", "Unlimited", "400")]
    for n, lo, hi, files, rows, size, mem in sku:
        price = f"${hi * 0.18:,.2f}" if lo == hi else f"${lo * 0.18:,.2f} to ${hi * 0.18:,.2f}"
        month = f"${hi * 0.18 * 730:,.0f}" if lo == hi else f"${lo * 0.18 * 730:,.0f} to ${hi * 0.18 * 730:,.0f}"
        sku_rows.append((n, files, rows, size, mem, price, month, "Free viewers" if hi >= 64 else "Pro for every viewer"))
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Direct Lake</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · the mode people ask about</p>
<h1>Direct Lake under the hood, and is S3 to OneLake to Power BI a proven path?</h1>
<p class="lede">Direct Lake is the Fabric mode that promises Import speed without a copy job. This page explains how it works, which lake it reads, why it is fast, what limits it, how it differs from Import and DirectQuery, what it costs, and whether the route <b>Delta tables in S3 written by Databricks, to OneLake, to Power BI</b> is proven. Read 10 December 2026 from Microsoft documentation unless marked.</p>
<div class="box"><b>The short answer.</b> Every hop is documented, but no public case was found of this route in production at scale, and no independent benchmark covers it. Direct Lake is fast because data sits in Power BI memory; it is not faster than Import. The route adds a second cloud, a Fabric capacity bill, read-only IAM keys and cross-cloud transfer on every cold read. Treat it as a pilot, not a default.</div>
<ul class="toc"><li><a href="#how">How it works</a></li><li><a href="#lakes">Which lake</a></li><li><a href="#fast">Why it is fast</a></li><li><a href="#vs">Against Import and DirectQuery</a></li><li><a href="#big">Big data</a></li><li><a href="#capacity">Fabric capacity</a></li><li><a href="#concurrency">Concurrency</a></li><li><a href="#security">Security</a></li><li><a href="#limits">Limitations</a></li><li><a href="#proven">Is the path proven?</a></li><li><a href="#complex">Complex Power BI scenarios</a></li><li><a href="#faq">Questions</a></li></ul>
{sec("how", "Under the hood", "Four ideas: shortcut, framing, transcoding, residency", fig(D.d_directlake(), "Bytes move only on a cold or evicted read. Framing moves metadata.")
 + ul(["<b>Delta files are the storage.</b> A Delta table is Parquet files plus a log that says which files are current (Docs).",
 "<b>Transcoding</b> loads a whole column from Parquet into memory the first time a query needs it, merging each file's local dictionaries into one global dictionary. More row groups means more merging (Docs).",
 "<b>Framing</b> is the Direct Lake refresh: it reads the Delta log and updates which files are current, usually in seconds. Only columns that changed are evicted (Docs).",
 "<b>Residency</b> has four states: cold (nothing loaded), semiwarm (only changed data loads), warm (columns loaded), hot (caches also filled). The first query after a pause or eviction pays the cold cost (Docs)."]))}
{sec("lakes", "Which lake", "Azure, Databricks and AWS: what Direct Lake can read", tb(["Where the data is", "How Power BI reaches it", "Status", "Catch"], [
    ("OneLake (Azure, Fabric native)", "Directly; Delta tables in a lakehouse or warehouse", "Docs", "The designed path; needs a Fabric capacity"),
    ("Azure Databricks Unity Catalog", "Fabric mirroring of the catalog, then shortcuts", "Docs", "Mirroring is documented for Azure Databricks only"),
    ("Databricks on AWS: Delta files in your S3", "An Amazon S3 shortcut to the table folder in a Fabric lakehouse", "Docs for the shortcut; end to end Unverified", "Read-only; one IAM key for everyone; bytes cross clouds; Unity Catalog rules are not applied"),
    ("Databricks on AWS: UniForm (Iceberg metadata)", "An Iceberg shortcut: OneLake writes a virtual Delta log", "Docs, with limits", "Iceberg V2 only; fewer than 5,000 commits; conversion takes 5 s to 2 min; equality deletes fail; V3 columns are dropped"),
    ("Amazon S3 Tables", "Iceberg shortcut, if S3 Tables is a supported shortcut source", "Unverified", "Not confirmed in the docs read"),
    ("Redshift", "None; UNLOAD to S3 as Parquet, then an S3 shortcut", "Own analysis", "A copy job returns; you lose the point of zero-copy")], last_v=False)
 + p("<b>Note on UniForm.</b> The Fabric interoperability page lists <i>Delta Lake 3.x UniForm</i> as unsupported outside Spark compute (Docs). That wording concerns Fabric writing UniForm, but test early: a table that Databricks writes with deletion vectors, column mapping or liquid clustering must be on the supported list for Direct Lake. Direct Lake reads deletion vectors, name and id column mapping and liquid clustering (Docs matrix); it does not read TIMESTAMP_NTZ."))}
{sec("fast", "Why it is fast", "Six reasons, none of them magic", ul([
    "<b>Columns, not rows.</b> Parquet and VertiPaq are both columnar, so a page loads about 8 of 20 columns and skips the rest (Docs).",
    "<b>Memory.</b> Once resident, a query never touches the lake; it scans compressed columns in RAM, the same engine as Import (Docs).",
    "<b>Compression.</b> Dictionary-encoded columns load quickly and are scanned without decompressing; V-Order, written by Fabric Spark, improves cold-cache queries 40 to 60% (Docs best-practice page). Databricks does not write V-Order, so tables it writes load slower cold (my analysis).",
    "<b>Cheap refresh.</b> Framing reads only the Delta log, so \"refresh\" is seconds, not the full copy that Import needs (Docs).",
    "<b>Incremental updates.</b> Appends reload only new row groups; dictionaries are usually kept. In the Docs example, a rolling-window change to a 1-billion-row table reloaded about 17 million rows instead of 1 billion.",
    "<b>No SQL hop.</b> On Direct Lake over OneLake there is no SQL endpoint in the query path (Docs)."])
 + p("<b>What it is not.</b> It is not faster than Import: SQLBI (independent) reports Import is generally faster, with Direct Lake similar only in the best case. The honest claim is Import-like speed without the copy and refresh window."))}
{sec("vs", "Against Import and DirectQuery", "Side by side, with the example data", tb(["", "Import", "DirectQuery", "Direct Lake"], [
    ("Copy of the data", "Yes, a full copy in Power BI", "None", "Loaded columns only, in memory, never persisted as a second copy"),
    ("Refresh", "Reads all or changed rows from the source (for 2,000 M rows, hours)", "None", "Framing: seconds; columns reload on demand"),
    ("Engine", "VertiPaq", "The source's SQL engine", "VertiPaq"),
    ("Typical visual (assumed)", "0.15 s", "0.8 to 3 s, queue-dependent", "0.15 s warm; minutes cold when files sit in S3"),
    ("Size ceiling", "Memory", "None, but 1 M rows per result", "Memory and guardrails by capacity: the 2,000 M-row fact needs F128 (3,000 M rows)"),
    ("Cost driver", "Refresh compute plus data leaving AWS", "A query on the source per click", "Fabric capacity plus data leaving AWS on each cold load"),
    ("Security", "Power BI roles", "Source rules with SSO", "OneLake security or Power BI roles; shortcut key decides raw access"),
    ("Fits the example", "Pro cannot hold it; Premium or Fabric needed", "Slow on 2 B rows without aggregates", "Fits F128 on rows, but not in 50 GB of memory if 80 GB of columns are used")], last_v=False))}
{sec("big", "Big data", "How it handles the 2-billion-row fact", p("Direct Lake loads only the columns a query needs, never whole tables, so data bigger than memory can still work, but the columns in use must fit or they are paged in and out (Docs). Guardrails are checked per query: parquet files, row groups and rows per table. The Docs show a 1-billion-row table of 60 row groups and 7.4 GB as a well-laid-out example, with 16-million-row groups. Layout rules: aim for large row groups of 1 to 16 million rows, few files, append-friendly updates, partition by a column with under 100 to 200 values, and run OPTIMIZE and VACUUM. A streaming table with many tiny files breaks the file guardrail. For the example (2,000 M rows, about 200 GB, 8 of 20 columns, about 80 GB in use), Direct Lake over OneLake passes the row limit only at F128 and above, and the memory limit only at F256 (100 GB), or after aggregating down. This is my analysis; the memory in use is an assumption, so measure it with DAX Studio's VertiPaq Analyzer."))}
{sec("capacity", "Fabric capacity", "The bill and the guardrails", tb(["Capacity", "Files per table", "Rows per table (millions)", "Model size on OneLake (GB)", "Memory (GB)", "List price per hour", "Per month if always on", "Viewer licence"], sku_rows, last_v=False)
 + p("<b>List price per hour is my calculation:</b> capacity units times $0.18 (US pay-as-you-go list; confirm on the Azure price page). Per month assumes 730 hours; pausing outside 10 working hours cuts it by about 70%, but a pause empties memory, so every morning is a cold load. A reservation lowers the rate (Docs, no percentage read). Everything in the table except the price is from the Direct Lake overview page, read 10 Dec 2026.")
 + ul(["<b>What draws on a capacity:</b> Power BI queries and refreshes, Spark jobs, SQL endpoint queries and Copilot. Interactive work is delayed or rejected when the pool is overspent; background work is smoothed (Docs).",
 "<b>Memory per model, not per capacity:</b> 25 GB on F64. Two big models compete for the same capacity memory, and a model is evicted under pressure (Docs).",
 "<b>Capacity controls:</b> query memory limit, query timeout, max rows returned and surge protection are set per capacity (Docs)."]))}
{sec("concurrency", "Concurrency and number of users", "What limits users in Direct Lake", ul([
    "<b>Not warehouse slots.</b> Warm queries run inside the Power BI engine on capacity cores, so thousands of clicks do not queue at an engine such as Redshift (about 15 parallel before scaling) or Athena (20 queries by default, 200 in us-east-1). The limit is the capacity's compute and memory.",
    "<b>The rush is a cold-start problem.</b> If the morning capacity is just resumed or models were evicted, the first people trigger column loads across clouds while everyone else waits. A warm-up query after resume avoids it.",
    "<b>Viewers.</b> On F64 and above, any number of free-licence viewers; below F64 each needs Pro (Docs).",
    "<b>No public benchmark</b> of Direct Lake concurrency was found. The simulator on this site models it only by assumption."]))}
{sec("security", "Security", "Four places a rule can live", tb(["Place", "How it works with Direct Lake", "Catch"], [
    ("Power BI roles (semantic model)", "Row and object rules in the model; recommended with a fixed identity cloud connection", "You maintain rules in Power BI, as with Import"),
    ("OneLake security", "Table, column and row rules for Viewers on the Fabric item, applied on every Fabric engine (Docs)", "No dynamic rules; roles consolidated to one per user; refresh models after changes"),
    ("SQL endpoint rules", "Only for the older SQL-endpoint variant; triggers DirectQuery fallback (Docs)", "Falls back 100% when OneLake roles become SQL rules"),
    ("The S3 shortcut", "One IAM key reads for everyone (Docs); Unity Catalog row filters and masks are not applied (my analysis)", "Treat raw reads as full access; govern with the layers above"),
    ("Network", "S3 access must not be blocked by a firewall or VPC unless a data gateway is configured (Docs)", "Locked-down AWS accounts need extra setup")], last_v=False))}
{sec("limits", "Limitations", "What Direct Lake cannot do (Docs, 10 Dec 2026)", ul([
    "Needs a Fabric capacity; not available on Pro or PPU alone. No gateway: cloud connections only.",
    "No user-defined aggregations, hybrid tables, or model partitions; no incremental refresh (framing replaces it).",
    "Calculated columns are user-context only (preview); complex Delta types, binary and GUID columns are unsupported; strings are limited to 32,764 characters; one-side relationship columns must be unique or queries fail.",
    "User-defined hierarchies on Direct Lake tables, and session-scoped MDX in Excel, are not supported.",
    "The semantic model and the data source must be in the same region.",
    "On OneLake: exceeded guardrails mean failure, not fallback. On the SQL endpoint variant: fallback to DirectQuery, silently, unless you set DirectLakeOnly.",
    "S3 shortcuts are read-only, need an IAM key, and files over 1 GB are not cached; Iceberg shortcuts convert metadata in 5 s to 2 min and need updates less often than every 2 minutes."]))}
{sec("proven", "The question", "Is S3 Delta (Databricks) to OneLake to Power BI Direct Lake a proven path?", tb(["Hop", "Evidence", "Status"], [
    ("Databricks writes Delta (and UniForm) to your S3", "Standard Databricks practice", "Proven (vendor)"),
    ("OneLake S3 shortcut to that folder appears as a table", "Fabric docs; Delta folders appear under Tables", "Docs"),
    ("Direct Lake reads tables that come through a shortcut", "Fabric docs: shortcuts can be used as semantic model sources", "Docs"),
    ("Databricks-written Delta features read correctly", "Interoperability matrix lists deletion vectors, column mapping, liquid clustering as supported on read; Databricks-specific features are not listed", "Test"),
    ("Performance of cold loads from S3 at 200 GB", "A Fabric community post reports a large compute spike with an S3 shortcut feeding Power BI and advises landing the data as native Delta first (Community, snippet only)", "Unverified"),
    ("Cross-cloud cost at scale", "No published figure; AWS egress applies unless cached (shortcut cache 1 to 28 days, Docs)", "Unverified"),
    ("A named production customer", "None found. PERI SE uses Fabric with Azure Databricks (Microsoft story), not S3", "Not found"),
    ("An independent benchmark", "None; the one storage-mode benchmark was commissioned by Microsoft, on Azure Databricks", "Not found")], last_v=False)
 + p("<b>Verdict (my analysis).</b> Pursue only as a measured pilot: one gold table, F64 or F128, shortcut cache on, a warm-up query, and a restricted-user test. The community advice to materialise gold into native OneLake Delta before Power BI reads it shows the safer pattern, but that is a copy, so you have then rebuilt Import with extra steps. Ten tests are listed on the <a href=\"" + mod.BASE + "test-plan/\">test plan</a>; the cost model is in the <a href=\"" + mod.BASE + "paths-simulator/\">path simulator</a>."))}
{sec("complex", "Complex Power BI scenarios", "What works with Direct Lake and what does not", tb(["Scenario", "Direct Lake on OneLake", "Note"], [
    ("Star schema, DAX measures, calculation groups, field parameters", "Supported", "Same DAX as Import"),
    ("Row-level and object-level security", "Supported", "Use a fixed identity connection; avoid bidirectional relationships with OneLake RLS"),
    ("Mix with Import tables (composite)", "Supported on OneLake", "Not with DirectQuery tables in web modelling; XMLA tools can"),
    ("Aggregations and hybrid tables", "Not supported", "Use a smaller gold table instead"),
    ("Incremental refresh", "Not applicable", "Incremental framing instead"),
    ("Excel Analyze, MDX clients", "Same limits as DirectQuery", "Named sets and calculated members unsupported"),
    ("Embedding for customers", "Supported", "Needs a V2 embed token; service principal needs a fixed identity"),
    ("Hundreds of reports on one model", "Supported", "The model, not the report, holds the memory")], last_v=False))}
{sec("faq", "FAQ", "Questions people ask", _faq(mod, FAQ_DL))}"""
    return url, mod.shell("direct-lake/", "", inner, ""), FAQ_DL


# ================================================================= all paths
def _drain(users, qpv_total, slots, svc, clusters):
    q = users * qpv_total
    qps = slots * clusters / svc
    return q, q / qps


def page_paths(mod):
    sec, p, ul, fig, tb = mod.sec, mod.p, mod.ul, mod.fig, mod.tb
    url = mod.SITE + mod.BASE + "all-paths/"
    per_page = 26
    engines = [("Redshift Serverless", 15, 0.8, 4), ("Athena on demand", 20, 3.0, 1), ("Databricks SQL Medium", 10, 0.8, 4), ("Power BI memory (Import, Direct Lake warm)", 40, 0.15, 1)]
    conc = []
    for u in (20, 200, 1000, 5000):
        row = [f"{u:,} people open a page in the same minute", f"{u * per_page:,}"]
        for _, s, v, c in engines:
            _, one = _drain(u, per_page, s, v, 1)
            _, many = _drain(u, per_page, s, v, c)
            row.append(f"{one:,.0f} s" if c == 1 else f"{one:,.0f} s one cluster; {many:,.0f} s at {c}")
        conc.append(tuple(row))
    paths = [
        ("A1", "Raw S3, Redshift gold, Import", "Raw S3 to Redshift (ELT); Redshift to Power BI memory at refresh", "Redshift for refresh, then Power BI", "Power BI model; no platform layer", "Source rows leave AWS at refresh (about 4 times the stored size)", "Proven", "Pursue (baseline)"),
        ("A2", "Redshift, DirectQuery", "Redshift answers every uncached click", "Redshift", "Power BI model; RLS only with SSO", "Small results leave AWS per click", "Proven", "Pursue for small fresh pages"),
        ("A3", "Redshift, composite", "Aggregates imported; misses to Redshift", "Both", "Power BI model; aggregates ignored with SSO", "Aggregate refresh plus misses", "Proven", "Pursue"),
        ("B1", "S3 Tables gold, Import via Athena", "Athena ODBC through a gateway VM to Power BI memory", "Athena then Power BI", "Power BI model; no Lake Formation per viewer", "Rows leave AWS at refresh", "Docs", "Drop as serving path"),
        ("B2", "S3 Tables, DirectQuery via Athena", "Athena scans on every click, billed per TB", "Athena", "Gateway role is every viewer", "Small results per click", "Docs", "Drop"),
        ("B3", "S3 Tables, OneLake Iceberg shortcut, Direct Lake", "Iceberg to virtual Delta; columns loaded into memory", "Power BI memory", "OneLake security or Power BI roles", "Parquet bytes on each cold load", "Unverified", "Test first"),
        ("C1", "Databricks Delta gold, Import", "Databricks SQL warehouse reads Delta; Power BI imports", "Databricks then Power BI", "Power BI model or metric view published (Beta)", "Rows leave AWS at refresh", "Proven", "Pursue"),
        ("C2", "Databricks, DirectQuery", "Databricks SQL answers each uncached click", "Databricks SQL", "Unity Catalog rules with SSO (Preview on AWS)", "Small results per click", "Proven", "Pursue with limits"),
        ("C3", "Databricks, composite", "Aggregates imported; misses to Databricks", "Both", "Power BI model", "Aggregate refresh plus misses", "Proven", "Pursue"),
        ("D1", "Databricks Delta on S3, OneLake shortcut, Direct Lake", "S3 shortcut in Fabric; columns load into memory", "Power BI memory on a Fabric capacity", "OneLake security or Power BI roles; Unity Catalog bypassed", "Parquet bytes on each cold load", "End to end Unverified", "Pilot"),
        ("D2", "Same shortcut, Import via Fabric SQL endpoint", "SQL endpoint reads S3, Power BI imports in Azure", "Fabric SQL endpoint then Power BI", "Power BI model", "Parquet at refresh", "Docs", "Drop: an extra hop"),
        ("D3", "Same shortcut, DirectQuery via SQL endpoint", "SQL endpoint scans S3 on every click", "Fabric SQL endpoint", "SQL endpoint rules (fall back risk)", "Scanned bytes per click (cache helps)", "Docs", "Drop"),
    ]
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › All paths</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · the big picture</p>
<h1>Every path from raw S3 to Power BI, end to end</h1>
<p class="lede">Four architectures and twelve ways to reach a Power BI visual: where data is copied, which engine does the work, where the meaning and the security live, what crosses clouds, and what each path costs and risks. The <a href="{mod.BASE}paths-simulator/">path simulator</a> runs the numbers for every path at once.</p>
<ul class="toc"><li><a href="#map">The map</a></li><li><a href="#table">All twelve paths</a></li><li><a href="#e2e">One day in the life</a></li><li><a href="#users">Concurrency and users</a></li><li><a href="#proscons">Pros and cons with numbers</a></li><li><a href="#why">Why teams leave Redshift</a></li><li><a href="#ml">Best for ML</a></li><li><a href="#chat">Best for conversational AI</a></li></ul>
{sec("map", "The map", "Raw S3 to Power BI: four routes", fig(D.d_paths(), "Row B marks where Direct Lake may work; row D's dashed line is where bytes leave AWS on every read.") + EX_NOTE)}
{sec("table", "All paths", "Twelve paths, side by side", tb(["Id", "Path", "Data movement", "Who processes the query", "Semantic model and security", "What leaves AWS", "Evidence", "Verdict"], paths, last_v=True) + mod.CHECK_NOTE)}
{sec("e2e", "End to end", "One day in the life of the example, per architecture", tb(["Time", "A. Redshift", "B. S3 Tables", "C. Databricks", "D. Databricks + OneLake"], [
    ("01:00 raw files land in S3", "COPY into Redshift staging (about 1.1 M new fact rows)", "Spark or Glue writes Iceberg, compaction runs", "Auto Loader or a job appends to Delta", "Same as C"),
    ("02:00 build gold", "SQL ELT inside Redshift", "Athena CTAS or Spark", "Spark or SQL job; liquid clustering", "Same as C; OPTIMIZE for row groups of 1 to 16 M rows"),
    ("05:00 refresh the model", "Power BI Import pulls changes (about 0.1% of rows) through the gateway or public endpoint", "ODBC through the gateway VM, billed by data scanned", "Databricks SQL warehouse wakes; the connector reads changes", "Framing reads the Delta log; nothing is copied"),
    ("08:30 the rush", "Import: from memory. DirectQuery: the queue forms at about 15 parallel queries", "Import: from memory. DirectQuery: Athena scans on every click", "Import: from memory. DirectQuery: queue at about 10 per cluster", "Cold columns load from S3 for the first people (about 20 GB for the first page); then memory"),
    ("12:00 someone drills to a customer", "A SQL query against 2 B rows, helped by sort keys", "Scans files, billed", "Scans files, helped by clustering", "Memory answers if the columns are resident"),
    ("18:00 auto-stop or pause", "Serverless idles", "Nothing to stop", "Warehouse stops after 15 to 30 minutes", "If the capacity is paused, memory is emptied: tomorrow starts cold")], last_v=False))}
{sec("users", "Concurrency", "How the number of people changes everything (my analysis, assumptions shown)", p("A page is about 26 queries (20 visuals at 1.3 queries each). If N people open a page in the same minute and nothing is cached, the engine has N times 26 queries to clear. The table divides that by an engine's throughput, which is its parallel slots divided by seconds per query (Redshift 15 slots at 0.8 s, Athena 20 at 3.0 s, Databricks 10 at 0.8 s, Power BI memory 40 at 0.15 s). The slots come from the documented limits the simulator uses; the seconds per query are assumptions. Real engines cache and scale, so read it as a stress picture, not a forecast.")
 + tb(["Burst", "Queries"] + [e[0] for e in engines], conc, last_v=False)
 + ul(["<b>Licensed is not concurrent.</b> 500 licensed viewers might be 200 a day and 40 in the same minute.",
 "<b>Power BI limits the burst per person</b> (about 6 queries at once), which spreads each person's page over a few seconds.",
 "<b>Memory-answered paths absorb a rush</b> (Import, warm Direct Lake). DirectQuery turns the rush into the engine's queue; Redshift and Databricks scale out after a delay, Athena has a fixed query quota.",
 "<b>Direct Lake changes where the rush hurts</b>: not at an engine queue, but at the first cold load and at capacity throttling."]))}
{sec("proscons", "Pros and cons", "The four architectures, with the numbers behind each", tb(["", "Pros (with numbers)", "Cons (with numbers)"], [
    ("A. Redshift", "Lowest change; Serverless at $0.375 per RPU-hour (32 RPU is $12 an hour); about 15 parallel queries before scaling; every Power BI mode except Direct Lake", "Closed storage; no ML platform; Python UDFs ended 30 Jun 2026; RLS reaches the engine only in DirectQuery with SSO"),
    ("B. S3 Tables + Athena", "Cheapest storage ($0.023 per GB-month); open Iceberg; Athena $5 per TB scanned, no idle cost", "No Power BI connector; gateway VM; one shared identity for all viewers (Docs); Athena quota 20 queries (200 in us-east-1); scan cost has no ceiling"),
    ("C. Databricks", "One platform for ETL, ML and AI; Unity Catalog; serverless SQL that autoscales (about 10 queries per cluster); ADBC connector GA", "Metric views reach Power BI only by Beta publish; about $16.8 an hour for a Medium warehouse (assumed $0.70 per DBU); DirectQuery keeps the warehouse awake; Entra SSO on AWS is Preview"),
    ("D. Databricks + OneLake", "Import speed without a copy job; one Delta copy; Fabric Copilot and data agents available", "A second cloud and a second bill (F128 about $23 an hour list); bytes cross clouds on cold loads (about $0.09 per GB); table limits fail hard; 2 B-row fact needs F128 or higher; no production case found")], last_v=False))}
{sec("why", "Why teams leave Redshift", "Reasons, and why many stay", p(f'See the dedicated page <a href="{mod.BASE}why-move/">Why teams leave Redshift</a>.'))}
{sec("ml", "Best for ML engineering", "Verdict (my analysis)", p("Databricks (C or D) when ML is a goal: notebooks, feature engineering, MLflow, model serving and agents under one governance model; AWS-native (B) can match it with 8 to 12 services you integrate; Redshift (A) exports data to a separate platform. Details on the <a href=\"" + mod.BASE + "ml-ai/\">ML and AI page</a>. A Redshift-free design is valid for ML, but it moves the BI estate; the staged hybrid keeps BI where it is and lets ML work on the same open tables."))}
{sec("chat", "Best for conversational AI", "Verdict (my analysis)", p("For questions about platform data, Databricks Genie over metric views. For questions about existing reports, a Power BI data agent or Copilot, which needs a Fabric capacity. No independent accuracy benchmark exists. See <a href=\"" + mod.BASE + "conversational-ui/\">Conversational UI</a>."))}"""
    return url, mod.shell("all-paths/", "", inner, ""), []


# ================================================================= concerns
def page_concerns(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "concerns/"
    func = [
        ("Power BI modes available", "Import, DirectQuery, composite", "Same, via Athena and a gateway; Direct Lake unverified", "Import, DirectQuery, composite (ADBC connector)", "Direct Lake, Import and DirectQuery via SQL endpoint, composite on OneLake"),
        ("Where the KPI logic lives", "Power BI model only", "Power BI model only", "Power BI model or metric views (Beta publish)", "Power BI model; metric views unreachable"),
        ("DAX and modelling richness", "Full in Import; some DAX unavailable in DirectQuery", "Same", "Same", "Same DAX; calculated columns user-context only; no user hierarchies; no aggregations"),
        ("Aggregations for huge facts", "Import aggregates over DirectQuery, 10 times smaller", "Same", "Same", "Not supported: shrink the gold table"),
        ("Refresh model", "Scheduled refresh, incremental refresh", "Same", "Same", "Framing; no incremental refresh needed"),
        ("Freshness", "DirectQuery live; Import 4 to 48 a day", "Same", "Same", "Seconds after a Delta commit, if auto update is on"),
        ("Result size", "1 M rows per DirectQuery result", "Same", "Same", "Table row limit by capacity (1,500 M at F64)"),
        ("Paginated and Excel", "Via the model", "Via the model", "Via the model", "Excel MDX limits as DirectQuery"),
        ("ML on the same data", "Export or Redshift ML", "SageMaker and others on Iceberg", "Native", "Native on Databricks; Fabric Spark also available"),
        ("Conversational AI", "Quick topics, Copilot on the model", "Build your own", "Genie, plus Copilot on the model", "Genie on Databricks plus Fabric data agent on the model"),
    ]
    nonf = [
        ("Concurrent users", "About 15 parallel queries, then scaling after a delay", "20 active queries (200 in us-east-1)", "About 10 per cluster, scales out", "In memory; limit is capacity compute and memory"),
        ("Typical visual (assumed)", "0.8 s DirectQuery; 0.15 s Import", "3 s DirectQuery; 0.15 s Import", "0.8 s DirectQuery; 0.15 s Import", "0.15 s warm; minutes cold"),
        ("Cold start", "Serverless resumes in seconds (assumed)", "None, but no warm cache", "About 5 s for serverless SQL (assumed)", "Cold column load from S3; minutes for 20 GB"),
        ("Data size ceiling", "Petabytes", "Unlimited", "Unlimited", "24,000 M rows per table and 400 GB memory at the top sizes"),
        ("Cost model", "RPU-hours ($0.375 each)", "$5 per TB scanned", "DBU-hours plus AWS", "Fabric CU-hours plus AWS egress"),
        ("Cost predictability", "Good with a cap", "Poor without scan limits", "Medium; DirectQuery keeps it awake", "Fixed capacity plus variable egress"),
        ("Row-level security", "Engine with SSO; else Power BI roles", "Gateway role; Power BI roles", "Unity Catalog with SSO (Preview on AWS); else Power BI roles", "OneLake security or Power BI roles; Unity Catalog bypassed"),
        ("Audit and lineage", "CloudTrail and Redshift logs", "CloudTrail and Lake Formation", "Unity Catalog lineage and audit", "Split across Unity Catalog, Fabric and AWS logs"),
        ("Network", "Gateway or allow-listed IPs", "Gateway VM required", "Private Link or gateway", "S3 must be reachable by Fabric, or a gateway"),
        ("Operations", "Low to medium", "High (8 to 12 services)", "Medium", "Highest: two clouds, two bills, a capacity to size and pause"),
        ("Skills", "SQL, Redshift admin", "Spark, Iceberg, IAM", "Spark, SQL, Unity Catalog", "Plus Fabric and OneLake"),
        ("Open formats and lock-in", "Closed storage (Iceberg optional)", "Open", "Open (Delta, Iceberg)", "Open files; dependence on Fabric to serve"),
        ("Governance", "Redshift plus Lake Formation", "Glue and Lake Formation", "Unity Catalog", "Unity Catalog and OneLake: two catalogs"),
        ("Migration effort from today", "None", "High", "Medium to high: SQL rewrite, repoint reports, rebuild security", "High, plus Fabric adoption"),
        ("Evidence and maturity", "High", "Low for Power BI", "Medium, mostly on Azure", "Lowest: no production case found"),
    ]
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Every concern</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · functional and non-functional</p>
<h1>Every concern, every architecture</h1>
<p class="lede">A checklist of what the platform must <b>do</b> (functional) and how well it must do it (non-functional), answered for the four architectures. Numbers are the ones used throughout this guide; assumptions are marked. Use it to find the concern your client cares about most and see which architecture strains first.</p>
{sec("func", "Functional", "What each can do", tb(["Concern", "A. Redshift", "B. S3 Tables + Athena", "C. Databricks", "D. Databricks + OneLake"], func, last_v=False))}
{sec("nonf", "Non-functional", "How well, how fast, how safely, at what cost", tb(["Concern", "A. Redshift", "B. S3 Tables + Athena", "C. Databricks", "D. Databricks + OneLake"], nonf, last_v=False) + mod.CHECK_NOTE)}
{sec("read", "Reading across", "Where each one strains first (my analysis)", ul([
    "<b>A strains on</b> AI readiness and open formats, not on Power BI.",
    "<b>B strains on</b> Power BI itself: connector, identity, scan cost.",
    "<b>C strains on</b> the Power BI-to-metric-view gap and on keeping the warehouse awake under DirectQuery.",
    "<b>D strains on</b> operations and evidence: two clouds, a capacity to size, no production case found."]))}"""
    return url, mod.shell("concerns/", "", inner, ""), []


# ================================================================= simulator
def page_pathsim(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "paths-simulator/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Path simulator</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · data moved, processed and paid for</p>
<h1>Path simulator: every route, with data movement and cost</h1>
<p class="lede">Pick a path, then change the data size, refreshes, viewers and capacity. The simulator shows, for the chosen path, each hop with the gigabytes that cross it, and ranks all twelve paths by monthly cost with the parts stacked. <b>It is a model, not a measurement</b>: every rate is a list price or an assumption written below.</p>
<style>.chain {{ display:flex; flex-wrap:wrap; align-items:stretch; gap:6px; margin:10px 0; }} .hop {{ border:1.5px solid #111; border-radius:10px; padding:6px 8px; background:#fff; min-width:0; flex:1 1 110px; }} .hop span {{ display:block; font-size:13.5px; color:#444; }} .arr {{ align-self:center; font-size:20px; }} #p_all td, #p_all th {{ font-size:13.5px; }}</style>
<div class="sim"><div class="grid2"><div>
<label>Path<select id="p_path"></select></label>
<label>Gold data stored (GB), the 2 B-row example is about 206<input type="number" id="p_goldGB" value="206" min="1"></label>
<label>Rows in the largest table (millions)<input type="number" id="p_factRowsM" value="2000" min="1"></label>
<label>Share of columns the reports use<input type="number" id="p_colFrac" value="0.4" step="0.05" min="0.05" max="1"></label>
<label>Share of data the first page needs (cold start)<input type="number" id="p_firstPageFrac" value="0.1" step="0.05" min="0.01" max="1"></label>
<label>Data changing per refresh (%)<input type="number" id="p_changePct" value="0.1" step="0.05" min="0.01"></label>
<label>Refreshes a day<input type="number" id="p_refreshes" value="4" min="1"></label>
<label>Import refresh type<select id="p_refreshType"><option value="incr">Incremental</option><option value="full">Full reload</option></select></label>
<label>Power BI pull speed (GB an hour)<input type="number" id="p_importGBph" value="300" min="1"></label>
<label>S3 to Fabric read speed (GB a second)<input type="number" id="p_crossGBps" value="0.2" step="0.05" min="0.01"></label>
</div><div>
<label>Licensed viewers<input type="number" id="p_viewersLicensed" value="500" min="1"></label>
<label>Viewers active a day<input type="number" id="p_viewersDaily" value="200" min="1"></label>
<label>Pages each<input type="number" id="p_pages" value="3" min="1"></label>
<label>Visuals per page<input type="number" id="p_visuals" value="20" min="1"></label>
<label>Queries per visual<input type="number" id="p_qpv" value="1.3" step="0.1" min="1"></label>
<label>Clicks answered by caches (%)<input type="number" id="p_cacheHit" value="30" min="0" max="95"></label>
<label>Clicks answered by aggregates in composite (%)<input type="number" id="p_aggCover" value="70" min="0" max="95"></label>
<label>GB scanned per DirectQuery click<input type="number" id="p_scanGB" value="0.05" step="0.01" min="0.001"></label>
<label>MB returned per click<input type="number" id="p_resultMB" value="0.3" step="0.1" min="0.01"></label>
<label>Row expansion on the wire versus stored<input type="number" id="p_wireExp" value="4" min="1"></label>
<label>AWS data transfer out ($ per GB)<input type="number" id="p_egressRate" value="0.09" step="0.01" min="0"></label>
<label>Power BI Pro ($ per user a month)<input type="number" id="p_proPrice" value="14" min="0"></label>
<label>Hours open a day<input type="number" id="p_hoursOpen" value="10" min="1" max="24"></label>
<label>Fabric capacity (units)<select id="p_sku"><option>2</option><option>8</option><option>16</option><option>32</option><option>64</option><option selected>128</option><option>256</option><option>512</option></select></label>
<label><input type="checkbox" id="p_pause" checked> Pause the capacity outside open hours (empties memory)</label>
<label><input type="checkbox" id="p_shortcutCache" checked> OneLake shortcut cache on</label>
<label><input type="checkbox" id="p_autoStop" checked> Warehouse auto-stop on</label>
<label><input type="checkbox" id="p_heavy"> Heavy queries (3 times the scan and time)</label>
<label><input type="checkbox" id="p_includeLicences"> Include Power BI Pro licences (off by default: big Import models need Premium per user or a capacity on every path)</label>
</div></div>
<div id="p_out"></div><h3>All twelve paths, cheapest first</h3><div id="p_all"></div></div>
<h2>What is in the model</h2>
{tb(["Part", "How it is calculated", "Source"], [
    ("Storage", "Gold GB times $0.024 (Redshift) or $0.023 (S3) a month", "List prices, confirm"),
    ("Redshift compute", "32 RPU times $0.375 times hours; DirectQuery hours are the larger of busy time and open hours (35% when auto-stop is on)", "List price; hours assumed"),
    ("Databricks compute", "24 DBU times $0.70 = $16.8 an hour, same hours rule", "DBU rate assumed"),
    ("Athena", "$5 per TB scanned; Import scans the refreshed GB, DirectQuery scans GB per click", "List price"),
    ("Leaving AWS", "GB leaving times the egress rate. Import: refreshed GB times the wire expansion. DirectQuery: result MB. Direct Lake: columns loaded; with shortcut cache on, one initial load a year amortised plus changed files", "Rate list price; behaviour my analysis"),
    ("Fabric capacity", "Capacity units times $0.18 times hours (open hours if paused, else 730)", "List price, confirm"),
    ("Licences (optional)", "Off by default. When ticked: Pro for every licensed viewer, except on F64 or larger where viewers are free. Why off: an Import model above about 1 GB needs Premium per user or a capacity on every path, so the comparison is not like for like", "Docs for the rules"),
    ("Refresh floor", "Each Import refresh costs at least 3 minutes of engine time (wake-up, planning, minimum billing)", "Assumption"),
    ("Guardrails", "Rows and memory per capacity from the Direct Lake overview page; shown as warnings", "Docs"),
    ("Left out", "ETL and ML compute, raw storage, authoring licences, support plans, taxes, discounts, private connectivity", "-")], last_v=False)}
<p>Test cases for the model live in the site repository next to the script. Replace the assumptions with numbers from your <a href="{mod.BASE}test-plan/">own tests</a>; the ranking can flip when they change.</p>
<script src="paths.js"></script>"""
    return url, mod.shell("paths-simulator/", "", inner, ""), []
