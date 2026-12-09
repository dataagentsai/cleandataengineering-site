"""Evidence pages 2: which company runs which architecture, why teams leave Redshift, and Genie adoption.
Built from the research notes of 10 Dec 2026 (r7 to r12). Each row says who wrote the source and whether the page was opened.
Where a note said 'snippet only', the row says so. Re-check quotes against the pages before relying on them.
"""

LEG = ("<p>Source types: <b>Vendor</b> = the platform company wrote it · <b>Partner</b> = a consultancy that sells the work · <b>Commissioned</b> = paid for by a vendor · "
       "<b>Community</b> = a practitioner post or forum · <b>Analyst</b> = a neutral publisher · <b>Independent</b> = no vendor money. "
       "<b>Opened</b> = the page text was read; <b>Snippet</b> = only a search summary was seen.</p>")

FAQ_MAP = [
    ("Which companies run Power BI on Redshift?", "Return-It is the only named client found, in a partner case study (Data Elephant) that says query times fell by up to 90%; it does not say whether Power BI uses Import or DirectQuery. Other cases are anonymous. AWS publishes reference builds (a gateway on EC2 with DirectQuery) but no customer numbers."),
    ("Which companies run Power BI on Databricks?", "UK Power Networks (Databricks refreshes Power BI through its API; about 98% on-time refreshes; 602 users across 44 reporting systems), Hershey (Azure, 2,000+ users) and Fizz.hu are the named ones. No named customer on Databricks on AWS with Power BI at scale and a stated storage mode was found."),
    ("Has anyone published a Direct Lake architecture on S3 data?", "No. The one named Databricks plus Direct Lake case found is PERI SE on Azure Databricks, written by Microsoft. No source was found for S3 shortcuts feeding Direct Lake in production."),
]


def page_map(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "company-map/"
    A = tb(["Company", "Architecture", "Power BI?", "What they published", "Who wrote it", "Read"], [
        ("Return-It", "Redshift Serverless fed by Glue; logic moved from Power BI into Redshift", "Yes, mode not stated", "Query times reduced by up to 90%; 1 to 2 month timeline", "Partner (Data Elephant)", "Opened"),
        ("Anonymous US data-storage company (the page does not name it)", "Redshift replacing Oracle BI Apps; Athena, Denodo, Airflow (400+ jobs)", "Yes, mode not stated", "No metrics", "Partner (KPI Partners)", "Opened"),
        ("Anonymous US healthcare revenue-cycle firm", "Glue to Redshift; Power BI dashboards", "Yes, mode not stated", "No metrics", "Partner (Sparity)", "Opened"),
        ("AWS reference builds (no customer)", "Redshift in a private subnet; gateway on EC2; DirectQuery; Entra ID federation; Network Load Balancer for many workgroups", "Yes, DirectQuery", "No performance figures", "Vendor (AWS Big Data Blog)", "Opened"),
    ], )
    mov = tb(["Company", "Move", "BI tool", "What they published", "Who wrote it", "Read"], [
        ("Ströer", "Redshift to Databricks SQL (ETL and BI reporting)", "Not named", "EUR 3.5M annual savings (mixed with campaign optimisation); report creation 25% faster; 500+ employees on the dataset; Redshift cost rose because clusters ran continuously and storage and compute were coupled", "Vendor (Databricks)", "Opened"),
        ("FanDuel", "Redshift to Databricks", "Not mentioned", "Redshift 'was not able to address all the needs, especially on these peaks of demand'; feedback loop 20 to 5 minutes", "Partner (Qubika talk)", "Opened"),
        ("Red Ventures", "143 Redshift tables, about 70 procedures to Databricks", "Tableau", "99% source-to-target match; savings partly projected", "Partner (Lovelytics)", "Opened"),
        ("AnyClip", "Redshift to Databricks SQL", "Not named", "About 25% cheaper, queries about 50% faster; extra machines 'would double and triple our costs'", "Vendor (Databricks)", "Opened"),
        ("HP", "Redshift to Databricks", "Not named", "30 to 40% cost savings, no method", "Vendor and partner", "Opened"),
        ("Anonymous global media streaming provider", "Redshift to Fabric OneLake, Power BI in Direct Lake", "Power BI", "40% lower total cost; refresh latency 'from four hours to seconds'; ten weeks", "Partner marketing", "Opened"),
        ("Rocket Learning", "Five Power BI dashboards on Redshift rebuilt in QuickSight", "QuickSight replaced Power BI", "45% faster queries, no baseline", "Partner (CloudThat)", "Opened"),
        ("Discord", "Redshift to BigQuery", "Not stated", "Hundreds of thousands of dollars a month; 12-hour nightly maintenance", "Vendor-hosted (Google Cloud) first person", "Opened"),
    ])
    hyb = tb(["Company", "Architecture", "BI tool", "What they published", "Who wrote it", "Read"], [
        ("United Airlines", "Databricks gold on S3 (Delta with UniForm) read by Redshift Serverless through Glue catalog federation", "Not named", "About 30 tables federated, 70 more rolling out; Redshift RG instances up to 2x faster lake queries", "Vendor (AWS Big Data Blog)", "Opened"),
        ("Razor Group", "S3 Tables (Iceberg), Spark ETL, Redshift Serverless as the BI serving layer, Athena ad hoc", "Tableau", "P95 query runtime 180 s to 63 s; infrastructure cost down 63%; freshness 4 to 6 h to 15 min", "Vendor (AWS Big Data Blog, co-authored)", "Opened"),
    ])
    lake = tb(["Company", "Architecture", "BI tool", "What they published", "Who wrote it", "Read"], [
        ("Engie", "Athena over an AWS data lake; Power BI DirectQuery through a gateway on EC2", "Power BI", "Reference cost about $18 a day, mostly the two EC2 instances; the worked example used public taxi data, not Engie data", "Vendor (AWS Big Data Blog, Engie authors)", "Opened"),
        ("Anonymous client of Algoscale", "Athena with Lake Formation; Power BI through a gateway role, so row filters did not apply and Power BI roles carried security", "Power BI", "20+ dashboards, 14+ subsidiaries; '70% less reporting preparation time', no baseline", "Partner (Algoscale)", "Opened"),
        ("Natural Intelligence", "Iceberg on S3 with Glue; gold consumed by Snowflake, Athena, Tableau, Druid", "Tableau", "Migration write-up", "Vendor (AWS Big Data Blog)", "Opened"),
        ("Tubular Labs, Seltz, Amica, Indeed, Cloudinary", "Iceberg on S3 Tables or S3, Glue, Athena or Spark", "None named", "Tubular: 70 TB, repair time 12 to 16 h down to about 40 min. Amica: monthly infrastructure cost down 83%. Indeed: 101 PB, 190,000 queries a day. Cloudinary: Athena $0.02 to $1.22 per query on a benchmark", "Vendor (AWS blogs and case studies)", "Opened (Indeed through a summary)"),
    ])
    dbx = tb(["Company", "Architecture", "Power BI?", "What they published", "Who wrote it", "Read"], [
        ("UK Power Networks", "Databricks tables with full history; Databricks manages Power BI partitions and triggers refresh through the Power BI API; serverless pipelines (cloud not stated)", "Yes, mode not stated", "About 98% on-time refreshes; deadline moved 10am to 9am to 8am; 602 users of the tables across 44 reporting systems; a ledger table of about 100 million rows", "Vendor (Databricks customer page)", "Opened"),
        ("Hershey", "Databricks SQL on Azure", "Yes, with Tableau", "2,000+ users", "Vendor (Databricks customer page)", "Opened via a summarising tool"),
        ("Fizz.hu", "Databricks SQL; old warehouse was SQL Server, not Redshift", "Yes, stayed", "About 10 TB; nightly processing 3 to 4 h down to about 90 min; refresh cycles cut roughly 50%", "Vendor (Databricks)", "Opened"),
        ("Mercedes-Benz Korea", "KPI logic moved from Power BI into Unity Catalog metric views", "Yes", "About 40% of 600+ DAX measures converted automatically (a conference abstract: claims, not results)", "Vendor (Data + AI Summit)", "Opened"),
        ("A 20-report estate (unnamed)", "Power BI moved to Databricks", "Yes", "6 weeks against a planned 23; define metric views before Genie; validate against old outputs", "Community (Databricks community post)", "Snippet"),
    ])
    dl = tb(["Source", "Setup", "What it found", "Who wrote it", "Read"], [
        ("PERI SE", "Fabric with Azure Databricks, Power BI Direct Lake", "Time to insight from 3 to 4 days to 1 day; does not say how tables reach OneLake", "Vendor (Microsoft customer story)", "Opened"),
        ("AtScale benchmark, Jan 2024", "TPC-DS on a trial capacity equal to F64, Snowflake as the source", "About 500 ms at 100 GB; at 1 TB and 10 TB queries fell back to DirectQuery and up to 49% timed out at 10 TB; F256 was 25% better at 10 TB with the same failures", "Vendor (AtScale sells a competing semantic layer); old SQL-endpoint variant", "Text extracted locally; charts not readable"),
        ("Personal test of a 99 million-row table", "Undisclosed Fabric size", "Page load 1.8 to 2.9 s in Direct Lake against 0.7 to 1.2 s in Import", "Community opinion post (a retail BI engineer)", "Opened"),
        ("SQLBI", "Qualitative comparison", "Import is generally at least as fast; says Direct Lake 'solves problems for 2-3% of models' (as extracted, re-check)", "Independent", "Opened, no numbers"),
        ("Microsoft-commissioned benchmark", "Azure Databricks, storage modes", "Direct Lake on OneLake best across the widest range; composite with aggregations fastest at billions of rows", "Commissioned", "Summaries only"),
        ("Databricks community thread", "Materialised views copied out for Direct Lake", "Direct Lake needs plain Delta tables; a full overwrite forced a cold start on every query", "Community", "Opened"),
        ("Fabric community: S3 shortcut feeding Power BI", "S3 shortcut to a lakehouse", "Reported a very large compute spike; advice to land data as native Delta first", "Community", "Snippet only"),
    ])
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Which company, which architecture</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · companies and their own papers</p>
<h1>Which company runs which architecture, from their own papers</h1>
<p class="lede">The question was who has run each of these architectures and what they said. Researched 10 December 2026 by reading the original pages, not summaries. Almost all are written by the platform seller or a consultancy; no case publishes enough numbers to settle the choice.</p>
<div class="box"><b>What the evidence supports (my analysis).</b> Each architecture has named users, but <b>nobody publishes Power BI storage mode, concurrency and cost together</b>. Redshift with Power BI: one named client, partner-written, no mode. Databricks with Power BI: a few named customers, mostly on Azure, no mode stated. AWS-native Iceberg with Power BI: one reference build. Direct Lake on S3 data: no production case. Treat every number below as a claim by its author.</div>
{LEG}
{sec("a", "A. Redshift", "Redshift as the warehouse, with Power BI on top", A)}
{sec("move", "Moves", "Companies that left Redshift, and where they went", mov)}
{sec("hyb", "Hybrid", "Open tables on S3, a warehouse engine serving BI", hyb)}
{sec("b", "B. AWS-native lakehouse", "Iceberg on S3 and S3 Tables, with Athena", lake + p("The only S3 Tables story with an explicit BI serving engine is Razor Group, which put Redshift Serverless in front of Tableau, not Athena. AWS's own S3 Tables path to BI is Amazon Quick (a direct-query source announced May 2026, snippet only). AWS states in its Power BI whitepaper that the gateway does not support trusted identity propagation, so all viewers share the gateway role."))}
{sec("c", "C. Databricks", "Databricks with Power BI", dbx + p("No named customer on <b>Databricks on AWS</b> with Power BI at scale and a stated storage mode was found. Every named customer with a stated cloud is on Azure. Reddit could not be reached by the search tools, so practitioner threads are unchecked."))}
{sec("d", "D. Direct Lake", "Direct Lake: customers, benchmarks and field reports", dl)}
{sec("faq", "FAQ", "Questions people ask", mod.C.faq(FAQ_MAP))}"""
    return url, mod.shell("company-map/", "", inner, ""), FAQ_MAP


FAQ_WHY = [
    ("Why do companies leave Amazon Redshift?", "The reasons stated most often are cost (clusters sized for peak and always on, storage and compute scaled together), tuning and maintenance (vacuum, sort and distribution keys, workload queues), concurrency under spikes, and lock-in to closed storage. Almost every source is a rival vendor or a consultancy; the first-person accounts are few (Discord, FunCorp, Vantage)."),
    ("Is the move worth it?", "Only when the pain matches the cure. Cost and tuning pain can often be reduced inside Redshift (Serverless, RA3, workload queues, the Iceberg support added in November 2025). ML and AI on the same data, and open formats for several engines, are reasons a lakehouse solves and Redshift does not."),
]


def page_why(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "why-move/"
    rk = tb(["Rank", "Reason", "Sources that say it", "Strongest evidence", "How to read it"], [
        ("1", "Cost: sized for peak, always on, compute and storage scaled together", "About 9", "Discord: 'hundreds of thousands of dollars a month'. FunCorp: ClickHouse would be half the cost. AnyClip: more machines 'would double and triple our costs'. HP: 30 to 40% savings", "Real, but the new platform's price is also vendor-quoted; Fivetran (a connector vendor) says Redshift and Snowflake cost about the same"),
        ("2", "Tuning and maintenance: vacuum, sort and distribution keys, workload queues", "About 8", "Discord: over 12-hour nightly maintenance windows that could fail and slip SLAs; FunCorp split data into 90 daily tables; Vantage: unsorted inserts needed back-fills", "First-person and credible, but these are 2018 to 2023 era accounts on older node types"),
        ("3", "Concurrency and spikes", "About 6", "FanDuel: Redshift 'was not able to address all the needs, especially on these peaks of demand'; AnyClip: scheduled reports stalled the system", "The much-repeated 'maxes out at 50' comes from one vendor (ClickHouse)"),
        ("4", "Hitting scale limits", "About 4", "Discord: about to hit the 128-node DC2 ceiling in six months", "Old node type"),
        ("5", "Lock-in and open formats", "About 5", "LatentView: open Delta and Iceberg files are 'the bigger difference today'; an analyst notes Iceberg 'enables teams to avoid lock-in' (not Redshift-specific)", "Weakened by Redshift's own Iceberg reads and writes (writes GA 17 Nov 2025)"),
        ("6", "Real-time and update-heavy workloads", "About 3", "Vantage and a ClickHouse guide", "Vendor-hosted"),
        ("7", "ML and AI on the same governed data", "2", "LatentView and Sunnydata (partners): data scientists want to train 'without exporting it'", "Few sources, but this is the reason the client in this guide gave"),
        ("8", "Python UDF end of support (30 Jun 2026), zero-ETL limits, Serverless pricing", "0 as stated drivers", "AWS documents the Python UDF end of support (enforced in phases)", "Real facts, but no company cited them as a reason to leave")], last_v=False)
    stay = tb(["Reason to stay", "Evidence", "Who wrote it"], [
        ("A good fit for AWS-native batch BI", "Even ClickHouse's 2026 guide says Redshift fits 'AWS-native, latency-tolerant' batch BI and reporting", "Vendor (a competitor)"),
        ("Cost can be fixed in place", "Moovit reports over 30% lower RA3 compute cost (snippet); DoiT found Concurrency Scaling running 18 to 20 hours a day because of queue routing, a configuration issue", "Vendor (AWS); Partner (DoiT)"),
        ("Open tables arrived", "Redshift Iceberg writes GA 17 Nov 2025; Iceberg v3 announced Aug 2026", "Vendor (AWS)"),
        ("Moving is expensive", "An analyst warns Iceberg conversion 'takes up a lot of engineering time' and advises a cost-benefit analysis", "Analyst (ESG, TechTarget)"),
        ("Fix the bill first", "A 2023 Hacker News commenter: understand and track Redshift spending before moving", "Community")], last_v=False)
    diag = tb(["Symptom at the client", "Likely cause", "Try first, inside Redshift", "A lakehouse helps when"], [
        ("The bill is high", "Provisioned or always-on compute sized for peak", "Serverless, pause, reserved pricing, right-size", "The bill is storage plus several engines duplicating the same data"),
        ("Reports stall at 9 am", "Many queries in one queue; Power BI sends about 26 queries a page", "Separate queues, Import for hot pages, aggregates, result caching", "You want elastic separate compute for BI, ETL and ML on one copy"),
        ("Maintenance windows", "Vacuum, sort keys on older node types", "RA3 and automatic table optimisation (verify for your version)", "-"),
        ("Python UDFs stop", "End of support after 30 Jun 2026", "Move to Lambda UDFs", "Logic belongs in Spark with the ML code"),
        ("Data scientists export data", "No ML platform on the warehouse", "UNLOAD to S3, SageMaker", "You want one governed copy for BI, ML and agents"),
        ("Several engines need the data", "Closed storage", "Iceberg tables with Redshift writes", "Open tables become the standard; this is the main reason")], last_v=False)
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Why teams leave Redshift</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · the push behind the question</p>
<h1>Why people want to move away from Redshift, and why others stay</h1>
<p class="lede">The reasons stated in public, ranked by how often they appear, with the weight each deserves. Researched 10 December 2026. Nearly every source is a rival vendor or a consultancy, so frequency measures marketing themes as much as real pain.</p>
{LEG}
{sec("rank", "Reasons to leave", "Ranked by how often they are stated", rk)}
{sec("stay", "Reasons to stay", "What the other side says", stay)}
{sec("diag", "Use it on your client (my analysis)", "Match the symptom to the cure", diag + p("The pattern: leave Redshift for <b>ML and AI on one governed copy</b> and for <b>open formats</b>; stay for <b>BI cost and speed</b> unless a measured pilot shows otherwise. The single most useful question to ask the client is which of these symptoms they actually have."))}
{sec("gaps", "What could not be found", "Gaps", ul(["Reddit and most community pages could not be reached by the search tools, so practitioner threads are underrepresented.", "No first-person account about moving to Fabric, or about Serverless bill shock.", "No current Gartner or Forrester caution text on Redshift could be read.", "Several headline claims (75% cost cut, 20x concurrency, 40% total cost) are vendor claims with no method."]))}
{sec("faq", "FAQ", "Questions people ask", mod.C.faq(FAQ_WHY))}"""
    return url, mod.shell("why-move/", "", inner, ""), FAQ_WHY


FAQ_GENIE = [
    ("Why is Databricks Genie not getting wider success?", "The premise is not supported as stated and not refuted either. Evidence shows Genie's accuracy depends almost entirely on setup: Microsoft's test measured 9.5% on an empty space, 69% with descriptions and instructions, and 88.5% after three rounds of feedback. Databricks publishes counts of spaces created (1.5 million in 2026 by April) but no active-user or query figures, so broad business-user adoption is unproven in public data."),
    ("How should a Genie space be set up?", "Databricks advises five or fewer tables, pre-joined with views or metric views, example SQL and SQL expressions in preference to text instructions, a benchmark of 10 to 20 expert-written questions with more than 80% accuracy before user testing, and monitoring as a living asset."),
]


def page_genie(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "genie/"
    ev = tb(["Evidence", "What it says", "Who wrote it", "Read"], [
        ("Databricks blog, 26 Apr 2026", "More than 1.5 million Genie Spaces created in 2026 so far", "Vendor", "Opened"),
        ("Databricks press release, Jun 2026", "Genie One, Agents and Code reach general availability; no Genie user, space or query counts; company-wide figures only", "Vendor", "Opened"),
        ("diginomica, 18 Nov 2026", "Advises CIOs to ask vendors for their own usage data; the author disclosed Databricks covered event costs", "Press, partly sponsored", "Opened"),
        ("Gartner abstract, Jan 2026", "Genie 'one of the fastest growing products'; early adopters' experience 'varied widely'", "Analyst", "Snippet only (page blocked)"),
        ("Databricks blog, 6 Feb 2026", "On 13 benchmark questions an unprepared space scored 0%; join keys and value sampling 54%; example SQL 77%; domain rules 100%. Target above 80% before user testing", "Vendor", "Opened"),
        ("Microsoft engineering blog, 7 May 2026", "Test on messy 10+ table databases: 9.5% empty space; 69.23% with column descriptions and instructions; 88.5% after three feedback rounds; most remaining errors were business-logic mistakes; improving the space is 'largely manual'. A small sample (about 26 questions, my inference)", "Independent (Microsoft is a partner and a BI competitor)", "Opened"),
        ("Databricks Community, Sep 2026", "'The challenge is trust': weak modelling, poor metadata, undefined metrics, missing relationships, no benchmark testing; joins across six or seven tables raise wrong-join risk", "Community, Databricks-hosted", "Opened"),
        ("Databricks Community, Apr 2026", "A practitioner asks if Genie should stay with power users; says it 'adds little value for standard metrics, which BI tools already cover'; a Databricks reply says aim for five or fewer tables", "Community plus vendor reply", "Opened"),
        ("Enterprise DNA, Jun 2026", "70 to 85% accuracy on simple well-modelled questions and 30 to 50% on multi-table joins, 'the failure mode is silent'; no method, treat as anecdote", "Training vendor blog", "Opened"),
        ("Databricks consumption guide", "Multi-turn chats cost more; warehouse compute is billed separately and does not count against a Genie budget; budgets are not hard caps; no per-question price", "Vendor docs", "Opened"),
        ("Databricks, 8 May 2026", "Genie accuracy rose from 32% to over 90% on an internal benchmark against a leading coding agent; size not stated", "Vendor", "Opened"),
    ], )
    why = tb(["Why it can look unsuccessful", "Evidence strength", "Fix"], [
        ("Accuracy depends on a skilled author curating a small space", "Strong: Databricks, Microsoft and community agree", "Five or fewer tables, metric views, example SQL, benchmarks over 80%"),
        ("Wrong answers can look plausible", "Moderate, mostly anecdote", "Show the SQL; trusted-asset labels; review requests; keep a benchmark set running"),
        ("Cost has two bills", "Moderate; documented", "Track warehouse compute separately from Genie's AI budget"),
        ("Standard metrics already exist in BI tools", "One practitioner", "Point Genie at questions dashboards cannot answer"),
        ("Permissions work: Can Run, table permissions, warehouse access", "Documented; no evidence it blocks adoption", "Plan it in the rollout"),
        ("No public usage figures", "Gap", "Ask Databricks for your peers' usage, not space counts")], last_v=False)
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Genie</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · conversational AI</p>
<h1>Databricks AI/BI Genie: why is it not getting wider success?</h1>
<p class="lede">The claim is common; the evidence is thin. Researched 10 December 2026 from Databricks documentation and blogs, the Databricks community, a Microsoft engineering test, and analyst coverage. The finding: <b>Genie works when a skilled author curates a small space, and fails quietly when nobody does</b>. Whether business users broadly adopt it is not shown either way.</p>
<div class="box"><b>Verdict (my analysis).</b> "Not getting broad success" is not supported as stated and not refuted. No independent source reports Genie failing broadly or succeeding broadly. What the evidence supports is conditional success with a heavy setup cost and no public usage data. For a Power BI-heavy client, Genie is a complement for questions dashboards cannot answer, not a replacement for the Power BI model.</div>
{LEG}
{sec("ev", "The evidence", "What exists, and who wrote it", ev)}
{sec("why", "Reading it", "Why it can look unsuccessful", why)}
{sec("setup", "What Databricks says to do", "Setup rules, in the vendor's own words", ul(["Start small: aim for five or fewer tables; pre-join with views or metric views; Genie Agents support up to 50 tables, views or metric views.", "Prefer SQL expressions and example SQL; use text instructions only as a last resort.", "Benchmark: up to 500 questions, with a SQL answer on each; 10 to 20 expert-written questions and more than 80% before user acceptance testing; rerun after each change.", "Treat the space as a living asset: business users give feedback, authors monitor."]) + p("The vendor itself frames curation as a prerequisite. Free usage of Genie One and Agents runs through 31 January 2027 per the consumption guide, so current usage is a weak signal of paid demand."))}
{sec("link", "Where it fits", "Genie, metric views and Power BI", p(f'Genie answers well over Databricks metric views and Unity Catalog rules; Power BI Copilot and the Fabric data agent answer over the Power BI model. A company running both will get two answers to one question unless one place owns each KPI. See <a href="{mod.BASE}conversational-ui/">Conversational UI</a> and <a href="{mod.BASE}power-bi-basics/#semantic">the two semantic layers</a>. No independent comparison of Genie with Cortex Analyst, Copilot, the Fabric data agent or ThoughtSpot exists.'))}
{sec("gaps", "What could not be found", "Gaps", ul(["No Genie active-user, query-volume or retention figures from any source.", "Reddit, LinkedIn and Hacker News were not reached; no practitioner thread bodies from them.", "No Genie entry on public text-to-SQL leaderboards (BIRD, Spider 2.0); a January 2026 academic paper puts their annotation error rates at 52.8% and 62.8%, so they are unreliable anyway.", "Cost per question has no authoritative figure."]))}
{sec("faq", "FAQ", "Questions people ask", mod.C.faq(FAQ_GENIE))}"""
    return url, mod.shell("genie/", "", inner, ""), FAQ_GENIE
