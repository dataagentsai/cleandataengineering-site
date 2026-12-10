"""Page: why Direct Lake over S3 is not the same as native OneLake, and why Power BI cannot use metric views.
Built on facts already on the other pages (read 9-10 Dec 2026); statements marked 'my analysis' are reasoning, not vendor claims."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import rvl_draw as D  # noqa: E402

FAQ = [
    ("Does Direct Lake solve all the Power BI problems?", "No. It removes the choice between a stale copy (Import) and a slow live query (DirectQuery) when the data is Delta files in OneLake. It does not remove the Fabric capacity bill, the model size limits, the cold start after a pause, or the need to rebuild security in OneLake."),
    ("Is Delta on S3 through a OneLake shortcut the same as data stored in OneLake?", "Direct Lake reads it the same way, but the bytes stay in S3. Every cold read crosses clouds, V-Order is not applied, the shortcut reads with one IAM key so Unity Catalog rules do not apply, and no public production case was found."),
    ("Why can Power BI not use a Databricks metric view?", "A metric view is a definition that needs queries written with MEASURE(). Power BI writes its own SQL such as SUM(), so it cannot ask for the measures, and Databricks removed the connector compatibility mode. The documented route, publishing to a Power BI semantic model, is Beta and one way."),
]


def page(mod):
    sec, p, ul, fig, tb = mod.sec, mod.p, mod.ul, mod.fig, mod.tb
    B = mod.BASE
    url = mod.SITE + B + "why-gaps/"
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{B}">Redshift vs lakehouse</a> › Why the two gaps exist</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · the reasons behind the limits</p>
<h1>Why Direct Lake is not magic, and why Power BI cannot use a metric view</h1>
<p class="lede">Two questions keep coming back. <b>Why does Direct Lake feel like it solves everything</b>, and why is Databricks Delta on S3 reaching it through OneLake not the same as data that lives in OneLake? And <b>why can Power BI not use the Databricks semantic layer</b>, the metric view? Both come down to <i>where the data or the logic physically lives</i>.</p>
<div class="box"><b>The short answers.</b> (1) Direct Lake is fast because Power BI loads columns into its own memory. It fixes the Import-versus-DirectQuery trade-off, but only for Delta files it can reach cheaply, and you pay for a Fabric capacity. (2) Over an S3 shortcut the files stay in AWS, so cold reads, security and file layout all differ from native OneLake. (3) A metric view is a definition, not a table, and Power BI neither writes the query it needs nor can read files that do not exist.</div>
<ul class="toc"><li><a href="#why">Why Direct Lake helps</a></li><li><a href="#how">How it works</a></li><li><a href="#s3">S3 shortcut vs native OneLake</a></li><li><a href="#mv">Why metric views do not reach Power BI</a></li><li><a href="#do">What to do</a></li><li><a href="#faq">Questions</a></li></ul>
{sec("why", "Problem solved", "The choice Direct Lake removes", tb(["Mode", "Speed", "Freshness", "Cost of the choice"], [
 ("Import", "Fast: answered in memory", "Stale between refreshes", "A copy of the data, refresh jobs, size limits"),
 ("DirectQuery", "Slow: one SQL query per visual", "Always current", "A warehouse awake for every click; 1M-row result limit"),
 ("Direct Lake", "Fast once columns are in memory", "Current after a metadata refresh (framing)", "A Fabric capacity bill; data must be Delta in OneLake; guardrails by capacity size")], last_v=True)
 + p("Direct Lake keeps the data as files in a lake and gives Power BI's own engine a way to read them directly. It is <b>not faster than Import</b>; it is Import without the copy step."))}
{sec("how", "Under the hood", "Framing, transcoding, residency", fig(D.d_directlake(), "Bytes move only on a cold or evicted read. Framing moves metadata.")
 + tb(["Step", "What happens", "Why it matters"], [
 ("Framing", "Power BI reads the small Delta log and learns which Parquet files make up the table now.", "A refresh is seconds, not a copy of the data."),
 ("Transcoding", "On first use, it loads only the columns a query needs and rebuilds them in its in-memory column format.", "Page speed depends on how many columns a page touches, not on table size."),
 ("Residency", "Columns go cold, then warm, then hot as they stay in memory.", "The first user after a pause or eviction waits; later users do not."),
 ("Guardrails", "Each capacity size limits rows per table and memory. On OneLake a breach fails the query; on the SQL endpoint it falls back to DirectQuery.", "Size is bought with the capacity: F64 allows 1,500 M rows a table, F128 3,000 M.")], last_v=False)
 + p("See <a href=\"" + B + "direct-lake/\">Direct Lake under the hood</a> for the capacity table and prices."))}
{sec("s3", "Where the bytes live", "Delta on S3 through OneLake is not the same as native OneLake", tb(["Question", "Data written into OneLake", "S3 shortcut into OneLake (Databricks Delta)", "Evidence"], [
 ("Where are the bytes?", "In OneLake, next to the capacity", "In your S3 bucket; OneLake holds a pointer", "Docs"),
 ("Cold load", "Reads storage Fabric controls", "Reads across clouds from AWS; about $0.09 per GB leaving AWS, so about $90 per cold terabyte before caching", "Docs plus list price"),
 ("File layout", "Fabric can write V-Order, about 40 to 60% faster cold loads", "Databricks does not write V-Order, so that gain is lost", "Docs"),
 ("Caching", "Native", "Shortcut cache of 1 to 28 days; files over 1 GB are not cached", "Docs"),
 ("Security", "OneLake and workspace rules", "One IAM key reads the shortcut; Unity Catalog row and column rules are bypassed", "My analysis"),
 ("Writes", "Fabric can write", "Read-only", "Docs"),
 ("Delta features", "Fully supported", "Deletion vectors, column mapping and liquid clustering readable; TIMESTAMP_NTZ not supported by Direct Lake", "Docs"),
 ("Proven in production?", "Widely used on Azure", "No public production case or independent benchmark found", "Unverified")], last_v=False)
 + p("<b>My analysis.</b> The S3 route is the same Direct Lake engine with a slower, less governed place to read from. UniForm adds Iceberg metadata beside the Delta files; since Fabric can read the Delta directly, the Iceberg layer may add nothing here. Use plain Delta unless a second engine needs Iceberg.")
 + p("<b>Pilot checks:</b> time a cold load of a real table, measure bytes leaving AWS with and without the cache, and test whether a user who should not see a row can see it. The <a href=\"" + B + "test-plan/\">cheap test plan</a> shows how."))}
{sec("mv", "The semantic layers", "Why a metric view cannot be used by Power BI", fig(D.d_metric_gap(), "Power BI's SQL cannot use a metric view directly. Four ways round it, none perfect.")
 + tb(["Reason", "What it means", "Evidence"], [
 ("Different shape", "A Power BI model is tables, relationships and DAX measures run by Power BI's engine. A metric view is a definition of measures and dimensions that Databricks SQL expands at query time.", "Docs"),
 ("Power BI writes the wrong SQL", "A visual becomes SELECT SUM(amount) ... GROUP BY. A metric view needs MEASURE(revenue). The connector's compatibility mode was removed.", "Docs"),
 ("Measures cannot be flattened", "Ratios, distinct counts and year-to-date measures are not additive. Exported as a table at one grain, they give wrong results at any other filter or grouping.", "My analysis"),
 ("Direct Lake has no files to read", "A metric view stores no data, only a definition, so there is nothing for Direct Lake to load. Mirroring also leaves out views and metric views.", "Docs plus my analysis"),
 ("Import fixes one grain", "Import copies the result of one query, so the same problem returns.", "My analysis"),
 ("The bridge is early", "Publish to Power BI is Beta (30 Nov 2026), one way, one table per view, drops multi-window measures and UDFs, creates no relationships.", "Docs")], last_v=False)
 + p("The four ways round it, with verdicts, are on <a href=\"" + B + "power-bi-limits/#mv\">Power BI limits</a>; the two-places problem is on <a href=\"" + B + "semantic-and-security/\">Logic and security</a>."))}
{sec("do", "What to do", "Practical stance for a Power BI-heavy client (my analysis)", ul([
 "<b>Keep the DAX model in Power BI</b> for the rich reports; use metric views for Genie, SQL users and agents. Add a test that the same KPI gives the same number in both.",
 "<b>Put shared grain, joins and conformed dimensions in gold tables</b> that both tools read.",
 "<b>Treat Direct Lake over S3 as a pilot</b>, not a default. If the client already needs a Fabric capacity, the capacity bill is shared and the case improves.",
 "<b>Test the metric view publish route</b> on one simple KPI before planning around it."]))}
{sec("faq", "Questions", "Short answers", mod.C.faq(FAQ))}"""
    return url, mod.shell("why-gaps/", "", inner, ""), FAQ
