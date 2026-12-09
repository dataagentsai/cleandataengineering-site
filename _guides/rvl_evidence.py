"""Evidence page for the Redshift vs lakehouse guide: who migrated, who runs Power BI on Databricks,
what benchmarks exist, what the industry recommends. Every source carries a label for who wrote it.
Written from the research briefings of 9 Dec 2026."""

LEGEND = ("<p><span class=\"tag\">Vendor</span> the platform company wrote it · <span class=\"tag\">Partner</span> a consultancy that sells the work · "
          "<span class=\"tag\">Commissioned</span> paid for by a vendor, written by others · <span class=\"tag\">Community</span> a practitioner post or forum thread · "
          "<span class=\"tag\">Analyst</span> a neutral publisher · <span class=\"tag\">Independent</span> no money from a platform vendor. "
          "Where a page could not be opened and only a search summary was seen, it says so.</p>")

FAQ = [
    ("Has anyone migrated from Redshift to Databricks?", "Yes, but every named case found is written by Databricks or a consulting partner, and none of the verified ones uses Power BI. Red Ventures and Discount Tire (both written up by a partner) used Tableau. The headline savings in these stories are mostly projected or have no stated baseline."),
    ("Are there companies running Power BI heavily on Databricks?", "Yes, on Azure. Hershey has more than 2,000 users on Databricks SQL with Power BI and Tableau (a Databricks customer page). No named customer on Databricks on AWS with Power BI scale and architecture details was found."),
    ("Is there an independent benchmark of Redshift against Databricks for Power BI?", "No. A consultancy stated in May 2026 that no vendor-neutral benchmark compares these engines head to head. The one Power BI storage-mode benchmark on Databricks was commissioned by Microsoft, covers Azure Databricks only and does not cover Import or cost."),
]


def tb_(mod, head, rows):
    return mod.tb(head, rows, last_v=False)


def page(mod):
    p, sec, fig = mod.p, mod.sec, mod.fig
    SITE, BASE = mod.SITE, mod.BASE
    url = SITE + BASE + "evidence/"
    mig = tb_(mod, ["Company", "Move", "Reported result", "BI tool", "Who wrote it"], [
        ("Red Ventures (Home vertical)", "143 Redshift tables and about 70 procedures to Databricks on AWS, about 4 months", "Delivered: 99% source-to-target match. Cost, latency and report-time gains (40 to 50% cost, 50 to 60% lower latency, 70 to 80% faster reports) are labelled projected from an internal business case, not measured", "Tableau", "Partner (Lovelytics), page opened"),
        ("Discount Tire", "Redshift with Matillion and MicroStrategy to Databricks, about 6 months against 1 to 2 years planned", "AI-assisted code conversion accuracy 85%+. No cost or performance numbers", "Tableau", "Partner (Lovelytics), page opened"),
        ("Vivriti Capital", "Redshift to lakehouse, about 8 weeks", "25 to 30% lower total cost, no baseline", "Not stated", "Vendor (Databricks blog, 6 Oct 2026)"),
        ("HP (Print)", "Shared Redshift to modular lakehouse; dbt, liquid clustering, serverless SQL", "'30 to 40% cost savings', no method or baseline", "Not stated", "Vendor (Databricks blog and a Data + AI Summit 2025 session)"),
        ("Flock Safety", "200 TB Redshift to Snowflake in about 4 months, four people", "Up to 60% lower warehouse cost", "Not stated", "Vendor (Snowflake); search summary only"),
        ("Faire, Typeform, Tide, Zocdoc", "Redshift to Snowflake, mostly before 2025", "Faire: about 9 months; each BI report needed cloning and fixing (Mode)", "Not Power BI", "Community and company engineering blogs; summaries only"),
        ("Guitar Center", "From Redshift and Databricks to Snowflake", "No numbers found", "Not stated", "Session listing only"),
    ])
    hyb = tb_(mod, ["Company", "What they run", "What is known", "Who wrote it"], [
        ("United Airlines", "Redshift Serverless querying Databricks-managed data on S3 (Delta with UniForm read as Iceberg) through Glue catalog federation and Lake Formation, no copy", "About 100 analysts in phase 1, 30 tables in production, about $30,000 a month of duplicate ETL removed. Needs UniForm and a resource link. No latency benchmark; Power BI not mentioned", "Vendor (AWS Big Data Blog, co-written with United, 15 Sep 2026); read through a mirror"),
        ("Razor Group", "Moved off always-on Redshift to Iceberg and S3 Tables with Spark, but analysts still query through Redshift Serverless", "Page body did not load, so details are unverified", "Vendor (AWS blog); search summary only"),
        ("Stayed on Redshift, or Databricks back to Redshift", "No named public case found in either direction", "The evidence for staying is the absence of counter-evidence, not a story", "-"),
    ])
    pbi = tb_(mod, ["Company", "Cloud", "Scale", "What is known", "Who wrote it"], [
        ("Hershey", "Azure", "2,000+ users; Power BI and Tableau on Databricks SQL; a weekly executive Power BI dashboard", "No storage mode, semantic-model placement or problems given", "Vendor (Databricks customer page), page opened"),
        ("A logistics company", "Azure", "Thousands of Power BI users; refresh went from 1 to 3 times a day", "Not stated", "Partner (Informatec); summary only"),
        ("A global sportswear retailer", "Azure", "4,000+ users; Power BI over Analysis Services over Delta (Import, not DirectQuery)", "Anonymous", "Community; summary only"),
        ("Pandora, PepsiCo", "Not verified", "PepsiCo: core tables built once in Databricks SQL, served to Power BI and Tableau, about 50% faster processing", "Not stated", "Vendor and Databricks community post; summaries only"),
        ("Databricks on AWS with Power BI at scale", "AWS", "No named customer with published users, reports or storage modes was found", "Gap, not a finding", "-"),
    ])
    bench = tb_(mod, ["Benchmark", "Who and when", "What it shows", "Why to be careful"], [
        ("Power BI storage modes on Azure Databricks", "Written by an independent expert, commissioned by Microsoft, 3 Sep 2026", "Direct Lake on OneLake best across the widest range; composite models with aggregations fastest at billions of rows, under 100 ms when the aggregations answer; DirectQuery catches up on an X-Large warehouse", "Azure only; Import excluded; cost excluded; compute sized differently per arm; I could not read the tables, only summaries by Microsoft staff and consultants"),
        ("Cloud data warehouse benchmark (Fivetran and Brooklyn Data)", "Commissioned by a vendor, 2022", "Redshift, Snowflake, Databricks, BigQuery and Synapse were close on 1 TB; Redshift's configurations could not all be reproduced", "Four years old, before serverless Redshift and Photon"),
        ("Estuary and CorrDyn data warehouse benchmark", "Sponsored by Estuary, dated Oct 2026", "Seven engines, 244 queries, untuned defaults; per-engine results not retrievable", "Sponsored; no figures to quote"),
        ("Databricks '2026 benchmarks and proof'", "Vendor, 6 Oct 2026", "77% faster production SQL against its own 2022 baseline; up to 12,000 queries a second on a Beta engine", "No Redshift comparison; the post itself concedes warehouses have more predictable out-of-the-box SQL and mature high-concurrency BI"),
        ("Databricks TPC-DS 100 TB record", "Vendor, 2021, audited", "Record claim on Databricks SQL on AWS", "Five years old; Snowflake disputed it; no Redshift comparison"),
        ("ClickHouse multi-warehouse comparison", "Competitor", "Redshift Serverless 128 RPU about 64 s and $0.85 against Databricks Large about 80 s and $0.62 at 1 billion rows; mixed at 10 billion", "Written by a rival to both; directional"),
        ("A consultancy statement (DoiT, May 2026)", "Independent", "'No vendor-neutral benchmark compared these engines head to head'", "A statement of absence, which is the finding"),
    ])
    why = p("The honest answer is mostly structural (my analysis, with two sourced anchors):") + mod.ul([
        "<b>Money.</b> A fair three-way test with tuning and concurrency costs real money and weeks. Vendors fund only tests they expect to win, which is why published results name no baseline.",
        "<b>What public benchmarks measure.</b> TPC-style tests measure a few large analytical queries. A 2024 research paper from Amazon (using Redshift telemetry) found the median Redshift query is about 100 milliseconds and that many queries repeat. Your pain is many small, repeated queries generated by Power BI under a concurrency limit, which no public benchmark measures.",
        "<b>Setup beats product.</b> Warehouse size, clustering or sort keys, caches, Import or DirectQuery, and model design each move results more than the gap between products.",
        "<b>The products change faster than studies.</b> Redshift Serverless scaling changed in April 2026 and Databricks has a new BI tier in Beta.",
        "<b>Licence terms.</b> Some vendors' terms have historically limited publishing benchmark results (the 'DeWitt clause'). Check yours before publishing results of your own.",
        "<b>Power BI is a third moving part.</b> Every result mixes engine, connector and semantic model.",
    ])
    lessons = mod.ul([
        "Slow reports are mostly warehouse queueing, and the first open after auto-stop is slow (Databricks guidance and partner checklists).",
        "DirectQuery keeps the warehouse awake because every slicer change sends a query per visual.",
        "'Test as role' does not work for DirectQuery with single sign-on.",
        "A slow Redshift to Power BI connection is often the gateway, not Redshift. Use a dedicated gateway for DirectQuery.",
        "Power BI has no native S3 or S3 Tables connector. The usual path is Athena over ODBC, billed per data scanned.",
        "On migrations: do not copy Redshift table definitions as they are, avoid a big-bang cutover, rewrite procedures that touch system tables, run old and new in parallel and compare numbers, and budget for training. Nobody published a post-mortem with real overrun numbers.",
    ])
    suggest = tb_(mod, ["Who", "What they suggest", "Why", "Kind"], [
        ("Microsoft", "Import by default; star schema; a warehouse and ETL before the model when volumes are large; composite models with aggregations for the biggest facts", "Fast clicks, fewer limits, and the model is the asset", "Vendor docs"),
        ("Databricks", "Power BI on serverless SQL warehouses; DirectQuery for large facts with Dual dimensions; separate warehouses for DirectQuery and Import; auto-stop 15 to 30 minutes", "Queueing is the main cause of slow reports", "Vendor docs"),
        ("AWS", "Keep Redshift as the query engine and read lakehouse data through Iceberg and catalog federation; Import for small, DirectQuery for large", "Works with what customers already run", "Vendor docs and customer stories"),
        ("Thoughtworks Radar (April 2026)", "Apache Iceberg in Adopt as a default for vendor-neutral lakehouses", "Open table format that many engines read", "Analyst, search summary only"),
        ("Practitioner write-ups", "Lakehouse for ML and streaming, warehouse for high-concurrency BI, Iceberg as the shared format", "Each is best at a different job", "Community, no survey data"),
        ("Analysts", "No Gartner or Forrester content could be verified", "-", "Gap"),
    ])
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{BASE}">Redshift vs lakehouse</a> › Who did what</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · evidence, with who wrote it</p>
<h1>Who migrated, who runs Power BI on Databricks, and what the benchmarks say</h1>
<p class="lede">The short version: the evidence is thin and almost all of it is written by the people selling the platform. This page lists what exists, who wrote each source, and what it can and cannot support. Gathered 9 December 2026.</p>
<div class="box"><b>The finding that matters.</b> The one named Redshift and Power BI client found (Return-It) is in a partner case study with no storage mode and no cost, and the verified Redshift migrations used Tableau or did not name a BI tool. No named customer on Databricks on AWS publishes a Power BI architecture. No vendor-neutral benchmark compares the engines. Newer research is on the <a href="{BASE}company-map/">company map</a>. Every source that gives advice says to test on your own workload, with your own Power BI queries replayed at your own concurrency. That is the evidence this research could not find, and the one you can produce yourself (see the <a href="{BASE}test-plan/">test plan</a>).</div>
{LEGEND}
{sec("mig", "Migrations", "Who moved off Redshift", mig + p("Page checks: the Red Ventures page states 80% in its title and 75% in a statistic box, so it is not consistent with itself. Savings in these stories are the figures a vendor or partner chooses to publish."))}
{sec("hyb", "Hybrid, and the other direction", "Who runs both, or stayed", hyb)}
{sec("pbi", "Power BI on Databricks", "Who runs it heavily", pbi)}
{sec("bench", "Benchmarks", "What exists, and what each can support", bench)}
{sec("why", "Your question", "Why the industry has not published a fair benchmark", why)}
{sec("lessons", "Practitioner lessons", "What people who ran it report", lessons + p("Source types are partner checklists, vendor guidance and community posts; no Reddit or Hacker News threads surfaced."))}
{sec("suggest", "What the industry suggests, and why", "Recommended patterns by source", suggest + p("<b>Reading across them (my analysis).</b> Nobody recommends moving a large Power BI estate first. The pattern all sources point to is: keep Power BI models as they are, use Import and aggregates for hot pages, give each workload its own compute, and add a lakehouse where ML and open formats pay for themselves."))}
{sec("faq", "FAQ", "Questions people ask", mod.C.faq(FAQ))}"""
    return url, mod.shell("evidence/", "", inner, ""), FAQ
