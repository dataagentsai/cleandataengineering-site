"""The site's top bar, left panel and footer, in one place.

    python3 _site/nav.py

Writes the header (top bar + left panel) and footer into every site page that carries the site
menu (a <header> with class="brand"), starting with the home page. Generators copy the header and
footer from the home page (_writing/build.py site_parts), so a rebuild keeps them. The CSS and the
small script sit inside the header block on purpose: anything that copies the header copies them.

Layout: a left panel on every page, grouped by purpose
(Concepts · On your cloud · Your role · How we work · Causes and deep tech · About; see SECTIONS), fixed and scrolling on its own on wide
screens, opened from a Menu button below 900px. The page's own link is marked and its group
opened. The top bar keeps the name, Training roadmap, Certifications, Blog, Find my path and For leaders.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

import sys
sys.path.insert(0, str(ROOT / "_paths"))
from data import DISCIPLINES, PLATFORMS  # noqa: E402
sys.path.insert(0, str(Path(__file__).parent))
import registry as REG  # noqa: E402

# Menu structure agreed with the owner on 10 Nov 2026. One tree of ideas shown twice:
#   CONCEPTS (platform-agnostic): for leaders, data systems, the data and AI platform with its
#     capabilities (data engineering, BI, ML, AI, across all), key concepts.
#   ON YOUR CLOUD: the same headings per platform (/platforms/<id>/#systems, #de, #bi, #ml, #ai, #across).
#   YOUR ROLE: paths through both trees, plus practice and projects. HOW WE WORK: skills that aren't a
#   technology. Open specs and code sit in the capability they serve. URLs never move; only the menu.
# Item: (name, href, children[, "cap"]); a child with href None is a small heading; "cap" indents an item.

CLOUD_HEADS = [("Data systems", "systems"), ("Data engineering", "de"), ("BI and analytics", "bi"), ("ML", "ml"),
               ("AI", "ai"), ("Across all of them", "across"), ("Learning paths", "paths"), ("Certifications", "certs")]


def cloud(name, pid, heads=None, extra=()):
    keys = heads or [k for _, k in CLOUD_HEADS]
    return (name, f"/platforms/{pid}/", [(n, f"/platforms/{pid}/#{k}") for n, k in CLOUD_HEADS if k in keys] + list(extra))


ROLE_KIDS = {
    "data-engineering": [("Start here", "/data-engineering/"), ("Learning path", "/paths/data-engineering/"),
                         ("Practice and simulators", "/data-engineering/#tools"), ("Projects to join", "/projects/?subject=data")],
    "ai-engineering": [("Learning path", "/paths/ai-engineering/"), ("Simulator: Agent Harness", "/learn/agent-harness-sim/"),
                       ("Vertical agents", "/ai-engineering/vertical-agents/"),
                       ("Choosing a model", "/ai-engineering/choosing-a-model/"), ("The architect's bar", "/ai-engineering/architects-bar/"),
                       ("Projects to join", "/projects/?subject=ai")],
    "forward-deployed": [("Start here: the FDE series", "/forward-deployed/series/"), ("Earlier roadmap: eight tracks", "/forward-deployed/"), ("The FDE T", "/forward-deployed/t-shape/"), ("Training: 12 weeks", "/forward-deployed/training/"), ("What the industry says", "/forward-deployed/industry/"), ("Anthropic's Claude FDE path", "/forward-deployed/claude-fde-path/"), ("Learning path", "/paths/forward-deployed/")],
    "llm-engineering": [("Learning path", "/paths/llm-engineering/"), ("Frontier AI roadmaps", "/learn/frontier-ai-roadmaps/"), ("Simulator: Claude API", "/learn/llm-api-sim/"),
                        ("Projects to join", "/projects/?subject=llm")],
}
ROLES = [(d["name"], "/data-engineering/" if d["id"] == "data-engineering" else "/forward-deployed/" if d["id"] == "forward-deployed" else f"/paths/{d['id']}/",
          ROLE_KIDS.get(d["id"], [("Learning path", f"/paths/{d['id']}/")]) + [("Key concepts", f"/concepts/#{d['id']}")])
         for d in DISCIPLINES]

SECTIONS = [
    ("Concepts", [
        ("For leaders", "/leaders/", [
            ("The one-minute version", "/leaders/"),
            ("Questions leaders ask", "/leaders/#questions"),
            ("Spec-driven development: agents", "/leaders/spec-driven/"),
            ("Spec-driven development: data platforms", "/leaders/spec-driven/data-platform/"),
            ("Technical papers", "/papers/"),
        ]),
        ("Fundamentals", "/learn/fundamentals/", [
            ("All fundamentals", "/learn/fundamentals/"),
            ("Performance", "/learn/fundamentals/performance/"),
            ("Cost", "/learn/fundamentals/cost/"),
            ("Processing", "/learn/fundamentals/processing/"),
            ("Security", "/learn/fundamentals/security/"),
            ("Storage", "/learn/fundamentals/storage/"),
            ("Database families", "/learn/fundamentals/database-families/"),
        ]),
        ("Data systems", "/learn/data-systems/", [
            ("The whole system, end to end", "/learn/data-systems/"),
            ("Where data engineering time goes", "/learn/where-data-engineering-time-goes/"),
            ("Upstreams", None),
            ("Know your sources", "/learn/data-systems/upstreams/"),
            ("Upstreams, the big picture", "/learn/data-systems/upstreams/big-picture/"),
            ("API sources", "/learn/data-systems/upstreams/apis/"),
            ("File sources", "/learn/data-systems/upstreams/files/"),
            ("Learning the joins", "/learn/data-systems/upstreams/joins/"),
            ("Where the answers go", "/learn/data-systems/upstreams/answers/"),
            ("Source system questionnaire", "/learn/data-systems/upstreams/questionnaire/"),
            ("Downstreams", None),
            ("Know your consumers", "/learn/data-systems/downstreams/"),
        ]),
        ("Data and AI platform", "/learn/data-systems/platform/", [
            ("Conceptual architecture", None),
            ("The platform, whole", "/learn/data-systems/platform/"),
            ("Data platform architecture", "/learn/data-platform-architecture/"),
            ("Medallion architecture", "/learn/medallion-architecture/"),
            ("Real-time analytics", "/learn/real-time-analytics/"),
        ]),
        ("Data engineering", "/learn/data-systems/platform/#hops", [
            ("Our platform, picture to code", "/learn/data-platform-suite/"),
            ("The hops", None),
            ("Hop 1: sources to bronze", "/learn/data-platform-architecture/ingestion/"),
            ("Hop 2: bronze to silver", "/learn/data-platform-architecture/bronze-to-silver/"),
            ("Hop 3: silver to gold", "/learn/data-platform-architecture/gold/"),
            ("The metadata store", "/learn/data-platform-architecture/metadata-store/"),
            ("Tables and formats", None),
            ("Delta vs Iceberg", "/learn/delta-vs-iceberg/"),
            ("Row vs column storage", "/learn/row-vs-column-storage/"),
            ("How reads and writes work: Delta and Spark", "/learn/how-delta-works/"),
            ("Who maintains your tables", "/learn/table-maintenance/"),
            ("Iceberg lakehouse: who owns the catalog?", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS-native vs Databricks lakehouse", "/learn/databricks-vs-aws-lakehouse/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Databricks permissions", "/learn/databricks-permissions/"),
            ("Table, view, materialized view or metric view", "/learn/table-view-materialized-view-metric-view/"),
            ("Databricks materialized views", "/learn/materialized-views/"),
            ("Databricks compute and cost", None),
            ("All compute and cost pages", "/learn/databricks-compute/"),
            ("Cluster architecture, memory, machine types", "/learn/databricks-compute/cluster-architecture/"),
            ("SQL warehouses and serverless", "/learn/databricks-compute/warehouses-and-serverless/"),
            ("Choosing compute: serverless, classic, warehouses", "/learn/databricks-compute/choosing-compute/"),
            ("Serverless vs classic: same job, two behaviours", "/learn/serverless-vs-classic-compute/"),
            ("Compute settings: warehouses, jobs, node types", "/learn/databricks-compute/compute-settings/"),
            ("Cost map: workloads, compute and DBU rates", "/learn/databricks-compute/cost-by-workload/"),
            ("Photon and every cache", "/learn/databricks-compute/photon-and-caches/"),
            ("Photon fallback, Spark Connect, SparkContext", "/learn/sparkcontext-spark-connect-photon/"),
            ("How billing works: DBUs, SKUs, autoscaling", "/learn/databricks-compute/how-billing-works/"),
            ("Dividing the bill (chargeback)", "/learn/databricks-compute/dividing-the-bill/"),
            ("System tables and what reading them costs", "/learn/databricks-compute/system-tables/"),
            ("Serverless visibility and logs", "/learn/databricks-compute/logs-and-visibility/"),
            ("Delta Sharing and cross-region cost", "/learn/databricks-compute/delta-sharing-and-regions/"),
            ("Sharing data in and out (all ways)", "/learn/databricks-compute/sharing-data-out/"),
            ("Backup and recovery architecture", "/learn/databricks-compute/backup-and-recovery-architecture/"),
            ("Cost-saving hacks", "/learn/databricks-compute/cost-saving-hacks/"),
            ("Databricks interview prep", None),
            ("All interview topics", "/learn/databricks-interview/"),
            ("OPTIMIZE, VACUUM, compaction", "/learn/databricks-interview/delta-maintenance/"),
            ("Table maintenance in pictures (real runs)", "/learn/databricks-interview/table-maintenance-pictures/"),
            ("Compaction, partitioning, Z-order, liquid", "/learn/databricks-interview/clustering-and-compaction/"),
            ("Maintenance strategy: auto or scheduled", "/learn/databricks-interview/maintenance-strategy/"),
            ("Why writes are slow", "/learn/databricks-interview/slow-writes/"),
            ("Backup and recovery on Azure", "/learn/databricks-interview/backup-and-recovery-azure/"),
            ("Tagging best practices", "/learn/databricks-interview/tagging-best-practices/"),
            ("Row-level security and masking", "/learn/databricks-interview/row-level-security/"),
            ("Which compute for which job", "/learn/databricks-interview/compute-choice/"),
            ("Join types", "/learn/databricks-interview/joins/"),
            ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
            ("AQE, Photon, Predictive Optimization", "/learn/databricks-interview/aqe-photon-po/"),
            ("Biggest cost and performance levers", "/learn/databricks-interview/cost-and-performance/"),
            ("What declarative means + semantic example", "/learn/databricks-interview/declarative-and-semantic/"),
            ("Asset Bundles", "/learn/databricks-interview/asset-bundles/"),
            ("Lakeflow Connect", "/learn/databricks-interview/lakeflow-connect/"),
            ("UniForm", "/learn/databricks-interview/uniform/"),
            ("Vector Search", "/learn/databricks-interview/vector-search/"),
            ("dbt and ODCS", "/learn/databricks-interview/dbt-and-odcs/"),
            ("Egress and ingress cost", "/learn/databricks-interview/egress-and-ingress/"),
            ("Hard problems and question bank", "/learn/databricks-interview/hard-problems-and-questions/"),
            ("History, SCD and facts", None),
            ("Gold data modelling", "/learn/gold-data-modelling/"),
            ("Silver to gold: the harness", "/learn/silver-to-gold/"),
            ("› Worked example (start here)", "/learn/silver-to-gold/worked-example/"),
            ("› Six kinds of fact", "/learn/silver-to-gold/kinds-of-fact/"),
            ("› Fact examples in SQL", "/learn/silver-to-gold/fact-examples/"),
            ("› Dimension examples in SQL", "/learn/silver-to-gold/dimension-examples/"),
            ("› Rulebook: the harness", "/learn/silver-to-gold/rulebook-harness/"),
            ("Declarative pipelines: open source vs Lakeflow", "/learn/spark-declarative-pipelines/"),
            ("SCD2: AUTO CDC or own PySpark?", "/learn/scd2-auto-cdc-vs-pyspark/"),
            ("Gold harness spec: facts and SCD2", "/learn/gold-harness-spec/"),
            ("Time travel as SCD Type 2?", "/learn/time-travel-vs-scd2/"),
            ("Streaming and real time", None),
            ("Streaming on AWS and Databricks", "/learn/streaming/"),
            ("Streaming: all options", "/learn/streaming/options/"),
            ("Streaming simulator", "/learn/streaming/sim/"),
            ("Databricks real time: RTM and Lakehouse//RT", "/learn/streaming/real-time-mode/"),
            ("Quality and testing", None),
            ("Shift left: fail fast on data code", "/learn/shift-left/"),
            ("Data quality, metadata-driven", "/learn/data-platform-sim/data-quality/"),
            ("Hands-on simulators", None),
            ("One batch through Spark and Delta", "/learn/data-platform-sim/"),
            ("Spark internals", "/learn/data-platform-sim/spark/"),
            ("Delta Lake internals", "/learn/data-platform-sim/delta/"),
            ("Spark performance: 12 problems", "/learn/data-platform-sim/performance/"),
            ("Spark driver out of memory", "/learn/spark-driver-out-of-memory/"),
            ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/"),
            ("Exploding joins and nested arrays", "/learn/exploding-join-nested-arrays/"),
            ("Problems solved: SCD2, late data, duplicates", "/learn/data-platform-sim/problems/"),
            ("On AWS", None),
            ("AWS + Databricks, ETL end to end", "/learn/data-platform-architecture/aws-databricks/"),
            ("Iceberg lakehouse on AWS: A vs B", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS-native vs Databricks, all concerns", "/learn/databricks-vs-aws-lakehouse/"),
            ("AWS data services catalog", "/learn/aws-data-services/"),
            ("Open specs", None),
            ("DataTwin", "/learn/datatwin/"),
            ("Clean Data Engineering specs", "/projects/data-eng-specs/"),
        ], "cap"),
        ("BI and analytics", "/concepts/semantic-layer/", [
            ("Hop 4: the semantic layer", "/concepts/semantic-layer/"),
            ("Genie and metric views", "/writing/genie-metric-views/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Power BI vs Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"),
            ("Power BI and Fabric, in depth", "/learn/power-bi-vs-databricks-ai-bi/power-bi/"),
            ("Databricks AI/BI, in depth", "/learn/power-bi-vs-databricks-ai-bi/ai-bi/"),
            ("Redshift or lakehouse, with Power BI", None),
            ("The decision: three architectures", "/learn/redshift-vs-lakehouse/"),
            ("› How Power BI works", "/learn/redshift-vs-lakehouse/power-bi-basics/"),
            ("› Dashboard demo", "/learn/redshift-vs-lakehouse/dashboard-demo/"),
            ("› Under the hood", "/learn/redshift-vs-lakehouse/under-the-hood/"),
            ("› Power BI limits", "/learn/redshift-vs-lakehouse/power-bi-limits/"),
            ("› Direct Lake", "/learn/redshift-vs-lakehouse/direct-lake/"),
            ("› Why the gaps exist", "/learn/redshift-vs-lakehouse/why-gaps/"),
            ("› Import and metric views", "/learn/redshift-vs-lakehouse/import-and-metric-views/"),
            ("› Logic and security in two places", "/learn/redshift-vs-lakehouse/semantic-and-security/"),
            ("› All paths end to end", "/learn/redshift-vs-lakehouse/all-paths/"),
            ("› Concurrency, performance, cost", "/learn/redshift-vs-lakehouse/performance-and-cost/"),
            ("› Every concern", "/learn/redshift-vs-lakehouse/concerns/"),
            ("› Twelve worst cases", "/learn/redshift-vs-lakehouse/worst-cases/"),
            ("› Sample cost estimations", "/learn/redshift-vs-lakehouse/cost-examples/"),
            ("› Why leave Redshift", "/learn/redshift-vs-lakehouse/why-move/"),
            ("› ML and AI readiness", "/learn/redshift-vs-lakehouse/ml-ai/"),
            ("› Conversational UI: who wins", "/learn/redshift-vs-lakehouse/conversational-ui/"),
            ("› Genie", "/learn/redshift-vs-lakehouse/genie/"),
            ("› Company map", "/learn/redshift-vs-lakehouse/company-map/"),
            ("› Who did what: evidence", "/learn/redshift-vs-lakehouse/evidence/"),
            ("› Cheap test plan", "/learn/redshift-vs-lakehouse/test-plan/"),
            ("› Path simulator", "/learn/redshift-vs-lakehouse/paths-simulator/"),
            ("› Rush simulator", "/learn/redshift-vs-lakehouse/simulator/"),
            ("Know your consumers", "/learn/data-systems/downstreams/"),
        ]),
        ("Data and AI platform", "/learn/data-systems/platform/", [
            ("Conceptual architecture", None),
            ("The platform, whole", "/learn/data-systems/platform/"),
            ("Data platform architecture", "/learn/data-platform-architecture/"),
            ("Medallion architecture", "/learn/medallion-architecture/"),
            ("Real-time analytics", "/learn/real-time-analytics/"),
        ]),
        ("Data engineering", "/learn/data-systems/platform/#hops", [
            ("Our platform, picture to code", "/learn/data-platform-suite/"),
            ("The hops", None),
            ("Hop 1: sources to bronze", "/learn/data-platform-architecture/ingestion/"),
            ("Hop 2: bronze to silver", "/learn/data-platform-architecture/bronze-to-silver/"),
            ("Hop 3: silver to gold", "/learn/data-platform-architecture/gold/"),
            ("The metadata store", "/learn/data-platform-architecture/metadata-store/"),
            ("Tables and formats", None),
            ("Delta vs Iceberg", "/learn/delta-vs-iceberg/"),
            ("Row vs column storage", "/learn/row-vs-column-storage/"),
            ("How reads and writes work: Delta and Spark", "/learn/how-delta-works/"),
            ("Who maintains your tables", "/learn/table-maintenance/"),
            ("Iceberg lakehouse: who owns the catalog?", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS-native vs Databricks lakehouse", "/learn/databricks-vs-aws-lakehouse/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Databricks permissions", "/learn/databricks-permissions/"),
            ("Table, view, materialized view or metric view", "/learn/table-view-materialized-view-metric-view/"),
            ("Databricks materialized views", "/learn/materialized-views/"),
            ("Databricks compute and cost", None),
            ("All compute and cost pages", "/learn/databricks-compute/"),
            ("Cluster architecture, memory, machine types", "/learn/databricks-compute/cluster-architecture/"),
            ("SQL warehouses and serverless", "/learn/databricks-compute/warehouses-and-serverless/"),
            ("Choosing compute: serverless, classic, warehouses", "/learn/databricks-compute/choosing-compute/"),
            ("Serverless vs classic: same job, two behaviours", "/learn/serverless-vs-classic-compute/"),
            ("Compute settings: warehouses, jobs, node types", "/learn/databricks-compute/compute-settings/"),
            ("Cost map: workloads, compute and DBU rates", "/learn/databricks-compute/cost-by-workload/"),
            ("Photon and every cache", "/learn/databricks-compute/photon-and-caches/"),
            ("Photon fallback, Spark Connect, SparkContext", "/learn/sparkcontext-spark-connect-photon/"),
            ("How billing works: DBUs, SKUs, autoscaling", "/learn/databricks-compute/how-billing-works/"),
            ("Dividing the bill (chargeback)", "/learn/databricks-compute/dividing-the-bill/"),
            ("System tables and what reading them costs", "/learn/databricks-compute/system-tables/"),
            ("Serverless visibility and logs", "/learn/databricks-compute/logs-and-visibility/"),
            ("Delta Sharing and cross-region cost", "/learn/databricks-compute/delta-sharing-and-regions/"),
            ("Sharing data in and out (all ways)", "/learn/databricks-compute/sharing-data-out/"),
            ("Backup and recovery architecture", "/learn/databricks-compute/backup-and-recovery-architecture/"),
            ("Cost-saving hacks", "/learn/databricks-compute/cost-saving-hacks/"),
            ("Databricks interview prep", None),
            ("All interview topics", "/learn/databricks-interview/"),
            ("OPTIMIZE, VACUUM, compaction", "/learn/databricks-interview/delta-maintenance/"),
            ("Table maintenance in pictures (real runs)", "/learn/databricks-interview/table-maintenance-pictures/"),
            ("Compaction, partitioning, Z-order, liquid", "/learn/databricks-interview/clustering-and-compaction/"),
            ("Maintenance strategy: auto or scheduled", "/learn/databricks-interview/maintenance-strategy/"),
            ("Why writes are slow", "/learn/databricks-interview/slow-writes/"),
            ("Backup and recovery on Azure", "/learn/databricks-interview/backup-and-recovery-azure/"),
            ("Tagging best practices", "/learn/databricks-interview/tagging-best-practices/"),
            ("Row-level security and masking", "/learn/databricks-interview/row-level-security/"),
            ("Which compute for which job", "/learn/databricks-interview/compute-choice/"),
            ("Join types", "/learn/databricks-interview/joins/"),
            ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
            ("AQE, Photon, Predictive Optimization", "/learn/databricks-interview/aqe-photon-po/"),
            ("Biggest cost and performance levers", "/learn/databricks-interview/cost-and-performance/"),
            ("What declarative means + semantic example", "/learn/databricks-interview/declarative-and-semantic/"),
            ("Asset Bundles", "/learn/databricks-interview/asset-bundles/"),
            ("Lakeflow Connect", "/learn/databricks-interview/lakeflow-connect/"),
            ("UniForm", "/learn/databricks-interview/uniform/"),
            ("Vector Search", "/learn/databricks-interview/vector-search/"),
            ("dbt and ODCS", "/learn/databricks-interview/dbt-and-odcs/"),
            ("Egress and ingress cost", "/learn/databricks-interview/egress-and-ingress/"),
            ("Hard problems and question bank", "/learn/databricks-interview/hard-problems-and-questions/"),
            ("History, SCD and facts", None),
            ("Gold data modelling", "/learn/gold-data-modelling/"),
            ("Silver to gold: the harness", "/learn/silver-to-gold/"),
            ("› Worked example (start here)", "/learn/silver-to-gold/worked-example/"),
            ("› Six kinds of fact", "/learn/silver-to-gold/kinds-of-fact/"),
            ("› Fact examples in SQL", "/learn/silver-to-gold/fact-examples/"),
            ("› Dimension examples in SQL", "/learn/silver-to-gold/dimension-examples/"),
            ("› Rulebook: the harness", "/learn/silver-to-gold/rulebook-harness/"),
            ("Declarative pipelines: open source vs Lakeflow", "/learn/spark-declarative-pipelines/"),
            ("SCD2: AUTO CDC or own PySpark?", "/learn/scd2-auto-cdc-vs-pyspark/"),
            ("Gold harness spec: facts and SCD2", "/learn/gold-harness-spec/"),
            ("Time travel as SCD Type 2?", "/learn/time-travel-vs-scd2/"),
            ("Streaming and real time", None),
            ("Streaming on AWS and Databricks", "/learn/streaming/"),
            ("Streaming: all options", "/learn/streaming/options/"),
            ("Streaming simulator", "/learn/streaming/sim/"),
            ("Databricks real time: RTM and Lakehouse//RT", "/learn/streaming/real-time-mode/"),
            ("Quality and testing", None),
            ("Shift left: fail fast on data code", "/learn/shift-left/"),
            ("Data quality, metadata-driven", "/learn/data-platform-sim/data-quality/"),
            ("Hands-on simulators", None),
            ("One batch through Spark and Delta", "/learn/data-platform-sim/"),
            ("Spark internals", "/learn/data-platform-sim/spark/"),
            ("Delta Lake internals", "/learn/data-platform-sim/delta/"),
            ("Spark performance: 12 problems", "/learn/data-platform-sim/performance/"),
            ("Spark driver out of memory", "/learn/spark-driver-out-of-memory/"),
            ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/"),
            ("Exploding joins and nested arrays", "/learn/exploding-join-nested-arrays/"),
            ("Problems solved: SCD2, late data, duplicates", "/learn/data-platform-sim/problems/"),
            ("On AWS", None),
            ("AWS + Databricks, ETL end to end", "/learn/data-platform-architecture/aws-databricks/"),
            ("Iceberg lakehouse on AWS: A vs B", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS-native vs Databricks, all concerns", "/learn/databricks-vs-aws-lakehouse/"),
            ("AWS data services catalog", "/learn/aws-data-services/"),
            ("Open specs", None),
            ("DataTwin", "/learn/datatwin/"),
            ("Clean Data Engineering specs", "/projects/data-eng-specs/"),
        ], "cap"),
        ("BI and analytics", "/concepts/semantic-layer/", [
            ("Hop 4: the semantic layer", "/concepts/semantic-layer/"),
            ("Genie and metric views", "/writing/genie-metric-views/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Power BI vs Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"),
            ("Power BI and Fabric, in depth", "/learn/power-bi-vs-databricks-ai-bi/power-bi/"),
            ("Databricks AI/BI, in depth", "/learn/power-bi-vs-databricks-ai-bi/ai-bi/"),
            ("Redshift or lakehouse, with Power BI", None),
            ("The decision: three architectures", "/learn/redshift-vs-lakehouse/"),
            ("› How Power BI works", "/learn/redshift-vs-lakehouse/power-bi-basics/"),
            ("› Dashboard demo", "/learn/redshift-vs-lakehouse/dashboard-demo/"),
            ("› Under the hood", "/learn/redshift-vs-lakehouse/under-the-hood/"),
            ("› Power BI limits", "/learn/redshift-vs-lakehouse/power-bi-limits/"),
            ("› Direct Lake", "/learn/redshift-vs-lakehouse/direct-lake/"),
            ("› Why the gaps exist", "/learn/redshift-vs-lakehouse/why-gaps/"),
            ("› Import and metric views", "/learn/redshift-vs-lakehouse/import-and-metric-views/"),
            ("› Logic and security in two places", "/learn/redshift-vs-lakehouse/semantic-and-security/"),
            ("› All paths end to end", "/learn/redshift-vs-lakehouse/all-paths/"),
            ("› Concurrency, performance, cost", "/learn/redshift-vs-lakehouse/performance-and-cost/"),
            ("› Every concern", "/learn/redshift-vs-lakehouse/concerns/"),
            ("› Twelve worst cases", "/learn/redshift-vs-lakehouse/worst-cases/"),
            ("› Sample cost estimations", "/learn/redshift-vs-lakehouse/cost-examples/"),
            ("› Why leave Redshift", "/learn/redshift-vs-lakehouse/why-move/"),
            ("› ML and AI readiness", "/learn/redshift-vs-lakehouse/ml-ai/"),
            ("› Conversational UI: who wins", "/learn/redshift-vs-lakehouse/conversational-ui/"),
            ("› Genie", "/learn/redshift-vs-lakehouse/genie/"),
            ("› Company map", "/learn/redshift-vs-lakehouse/company-map/"),
            ("› Who did what: evidence", "/learn/redshift-vs-lakehouse/evidence/"),
            ("› Cheap test plan", "/learn/redshift-vs-lakehouse/test-plan/"),
            ("› Path simulator", "/learn/redshift-vs-lakehouse/paths-simulator/"),
            ("› Rush simulator", "/learn/redshift-vs-lakehouse/simulator/"),
            ("Know your consumers", "/learn/data-systems/downstreams/"),
        ], "cap"),
        ("ML", "/concepts/#ml-engineering", [
            ("Key ML ideas (pages coming)", "/concepts/#ml-engineering"),
        ], "cap"),
        ("AI", "/learn/ai-universe/", [
            ("The AI Universe", "/learn/ai-universe/"),
            ("AI products: the Lego blocks", "/learn/ai-universe/products/"),
            ("Physical AI: crawl, walk, fly", "/learn/physical-ai/"),
            ("Local LLM: desktop, mobile, offline", "/learn/local-llm/"),
            ("Agent Harness, the big picture", "/learn/agent-harness-intro/"),
            ("Agent Harness", "/learn/agent-harness/"),
            ("Agent Harness: architecture map", "/learn/agent-harness-stack-map/"),
            ("Drug-safety agent on Databricks: the tour", "/learn/drug-safety-agent-databricks/"),
            ("Agent frameworks: when to use which", "/learn/agent-frameworks/"),
            ("Agents in production: what we learn", "/learn/agents-in-production/"),
            ("Video, edge and IoT AI: learn by building", "/learn/edge-video-ai/"),
            ("Microsoft Foundry on one page", "/learn/azure-foundry/"),
            ("Agent patterns on Azure: 16 ways, one table", "/learn/azure-agent-patterns/"),
            ("› Pattern 1: Managed prompt agent", "/learn/azure-agent-patterns/managed-prompt-agent/"),
            ("› Pattern 2: Prompt agent on an open-source model", "/learn/azure-agent-patterns/open-model-prompt-agent/"),
            ("› Pattern 3: Prompt agent behind your gateway", "/learn/azure-agent-patterns/gateway-prompt-agent/"),
            ("› Pattern 4: Prompt agent on an outside model", "/learn/azure-agent-patterns/outside-model-prompt-agent/"),
            ("› Pattern 5: Hosted code agent", "/learn/azure-agent-patterns/hosted-code-agent/"),
            ("› Pattern 6: Hosted code agent on an open-source model", "/learn/azure-agent-patterns/hosted-agent-open-model/"),
            ("› Pattern 7: Hosted code agent behind a gateway", "/learn/azure-agent-patterns/hosted-agent-gateway/"),
            ("› Pattern 8: Hosted code agent on an outside model", "/learn/azure-agent-patterns/hosted-agent-outside-model/"),
            ("› Pattern 9: Own agent calling Foundry", "/learn/azure-agent-patterns/own-agent-calling-foundry/"),
            ("› Pattern 10: Own agent on an open-source model", "/learn/azure-agent-patterns/own-agent-open-model/"),
            ("› Pattern 11: Governed own agent, Foundry models", "/learn/azure-agent-patterns/governed-own-agent/"),
            ("› Pattern 12: Governed own agent, outside model", "/learn/azure-agent-patterns/governed-own-agent-outside-model/"),
            ("› Pattern 13: Governed own agent, managed compute", "/learn/azure-agent-patterns/governed-own-agent-managed-compute/"),
            ("› Pattern 14: Own agent on your own GPUs", "/learn/azure-agent-patterns/own-agent-own-gpus/"),
            ("› Pattern 15: Own agent, direct to a provider", "/learn/azure-agent-patterns/own-agent-direct-provider/"),
            ("› Pattern 16: Agent with the model on Azure Local", "/learn/azure-agent-patterns/azure-local-agent/"),
            ("Which AI model for which job", "/learn/which-model/"),
            ("Frontier AI roadmaps: four roles", "/learn/frontier-ai-roadmaps/"),
            ("Eval Harness", "/learn/eval-harness/"),
            ("Agent guardrails", "/learn/agent-guardrails/"),
            ("Responsible AI, explained", "/learn/responsible-ai/"),
            ("AI ops dashboard: seven sample views", "/learn/ai-ops-dashboard/"),
            ("AI governance: running AI you can trust", "/learn/ai-governance/"),
            ("AI governance as code", "/learn/ai-governance-as-code/"),
            ("AI gateways: which one to use", "/learn/ai-gateways/"),
            ("Open spec: AI Assurance Catalog", "https://dataagentsai.github.io/ai-assurance-catalog/"),
            ("Open spec: AI Harness Catalog", "https://dataagentsai.github.io/ai-harness-catalog/"),
            ("Open spec: AgentTwin", "/learn/agenttwin/"),
            ("The AgentTwin Lab", "/lab/"),
            ("Code: Reference Agent", "https://github.com/dataagentsai/reference-agent"),
            ("Code: AgentTwin library", "https://github.com/dataagentsai/agenttwin"),
            ("Code: Eval Harness Framework", "https://github.com/dataagentsai/eval-harness-framework"),
        ], "cap"),
        ("Across all of them", "/learn/data-systems/platform/#concerns", [
            ("All 24 concerns", "/learn/data-systems/platform/#concerns"),
            ("Mind map: every concern, every cloud", "/learn/data-platform-mind-map/"),
            ("Layout: catalogs and schemas", "/learn/data-systems/platform/layout/"),
            ("Environments and CI/CD", "/learn/data-systems/platform/environments/"),
            ("Cost and FinOps", "/learn/data-systems/platform/cost/"),
            ("Cost best practices", "/learn/data-platform-cost-best-practices/"),
            ("Test architecture for data", "/learn/data-platform-architecture/testing/"),
            ("Test strategy in practice", "/learn/data-platform-architecture/test-strategy/"),
        ], "cap"),
        ("Key concepts, A to Z", "/concepts/#a-z", []),
    ]),
    ("On your cloud", [
        cloud("Databricks", "databricks"),
        cloud("AWS", "aws", extra=[("AWS data services: all 66", "/learn/aws-data-services/")]),
        cloud("Azure and Fabric", "azure", extra=[("Microsoft Foundry on one page", "/learn/azure-foundry/"), ("Agent patterns on Azure", "/learn/azure-agent-patterns/")]),
        cloud("Google Cloud", "gcp"),
        cloud("Open source", "open"),
        cloud("Claude (Anthropic)", "anthropic", ["ai", "certs"]),
        ("Certifications", "/certifications/", [
            ("All certifications", "/certifications/"),
            ("Databricks Data Engineer Associate prep", "/certifications/databricks-data-engineer-associate/"),
            ("Databricks Data Engineer Professional prep", "/certifications/databricks-data-engineer-professional/"),
            ("Databricks GenAI Engineer prep", "/certifications/databricks-genai-engineer/"),
            ("Claude Certified Architect prep", "/certifications/claude-certified-architect/"),
            ("Claude Certified Developer – Foundations prep", "/certifications/claude-certified-developer/CCDV-F/"),
            ("Azure AI Engineer (AI-103) prep", "/certifications/azure-ai-engineer/"),
        ], "cap"),
    ]),
    ("Your role", [
        ("Training roadmap", "/learn/modules/", [
            ("The whole roadmap", "/learn/modules/"),
            ("Newcomer: How data systems evolved", "/learn/modules/how-data-systems-evolved/"),
            ("Newcomer: Data engineering from zero", "/learn/modules/from-zero/"),
            ("Newcomer: Python for data work", "/learn/modules/python-for-data/"),
            ("Mid-level: From sources to gold on Databricks", "/learn/modules/sources-to-gold/"),
            ("Mid-level: Spark performance, measured", "/learn/modules/spark-performance/"),
            ("Senior: Design and cost a data platform", "/learn/modules/platform-design-cost/"),
        ]),
        ("Find your path", "/paths/", []),
        *ROLES,
        ("Worried about AI?", "/mindset/", []),
        ("All projects to join", "/projects/", []),
    ]),
    ("How we work", [
        ("Data project essentials", "/how-we-work/data-essentials/", [
            ("The roadmap: 15 topics", "/how-we-work/data-essentials/"),
            ("The programme: 6 weeks", "/how-we-work/data-essentials/programme/"),
            ("The starter kit", "/how-we-work/data-essentials/starter-kit/"),
            ("The cast", "/how-we-work/data-essentials/cast/"),
            ("The three seats", "/how-we-work/data-essentials/seats/"),
            ("Stakeholders", "/how-we-work/data-essentials/stakeholders/"),
            ("Alignment", "/how-we-work/data-essentials/alignment/"),
            ("A project in one picture", "/how-we-work/data-essentials/picture/"),
            ("Why projects fail", "/how-we-work/data-essentials/why-fail/"),
            ("DDLC by seat", "/how-we-work/data-essentials/ddlc/"),
            ("Upstream: sources", "/how-we-work/data-essentials/layers/sources/"),
            ("The ecosystem (big picture)", "/how-we-work/data-essentials/ecosystem/"),
            ("Gather information", "/how-we-work/data-essentials/gather/"),
            ("Extraction in depth", "/how-we-work/data-essentials/extraction/"),
            ("Landing to people use it", "/how-we-work/data-essentials/layers/landing/"),
            ("Across everything", "/how-we-work/data-essentials/layers/across/"),
            ("The corpus backlog", "/how-we-work/data-essentials/backlog/"),
            ("Plan and estimates", "/how-we-work/data-essentials/plan/"),
            ("Reviews and sign-offs", "/how-we-work/data-essentials/reviews/"),
            ("Fail fast", "/how-we-work/data-essentials/fail-fast/"),
        ]),
        ("Thinking principles", "/how-we-work/#thinking", [
            ("All thinking principles", "/how-we-work/#thinking"),
            ("Learn to learn", "/how-we-work/learn-to-learn/"),
            ("Thinking frameworks", "/how-we-work/thinking-frameworks/"),
            ("Critical thinking in data projects", "/how-we-work/critical-thinking/"),
        ]),
        ("Business analysis", "/how-we-work/#ba", []),
        ("Project management", "/how-we-work/#pm", [
            ("All project management", "/how-we-work/#pm"),
            ("Estimation mistakes in data projects", "/how-we-work/estimation/"),
            ("Top project management mistakes", "/how-we-work/project-management-mistakes/"),
            ("Where data engineering time goes", "/learn/where-data-engineering-time-goes/"),
        ]),
        ("The technical anchor", "/learn/technical-anchor/", [
            ("The role", "/learn/technical-anchor/"),
            ("Discovery", "/learn/technical-anchor/discovery/"),
            ("Project review", "/learn/technical-anchor/project-review/"),
            ("Project review: the checks", "/learn/technical-anchor/project-review/checks/"),
            ("Checks as code, and the Ops gate", "/learn/checks-as-code/"),
        ]),
    ]),
    ("Causes and deep tech", [
        ("AI for a cause", "/ai-for-cause/", [
            ("Babu, companion for elders", "/projects/babu-companion/"),
            ("AI for road safety", "/road-safety/"),
            ("Raah, guide for blind people", "/ai-for-cause/raah/"),
        ]),
        ("Deep tech", "/deep-tech/", [
            ("Hard problems", "/problems/"),
            ("Hard problems by layer", "/learn/hard-problems/"),
            ("Hinglish pre-training data", "/projects/hinglish-pretraining-data/"),
            ("Robot data benchmark", "/projects/robotics-data-benchmark/"),
        ]),
    ]),
    ("About", [
        ("About this site", "/about/", []),
        ("Write or teach", "/about/#join", []),
        ("Blog", "/writing/", []),
        ("All open specifications", "/research/", []),
        ("All open-source code", "/assets/", []),
    ]),
]

CSS = """<style>
  .topbar { display:flex; align-items:center; gap:10px; padding:4px 0; }
  .topbar .brand { font-family:var(--hand); font-size:25px; color:var(--ink); text-decoration:none; margin-right:auto; line-height:1.2; }
  .topbar .lnk { font-size:14.5px; color:var(--ink-soft); text-decoration:none; padding:4px 6px; }
  .topbar .lnk:hover { text-decoration:underline; text-decoration-style:wavy; }
  .topbar .act { font-size:14px; font-weight:400; text-decoration:none; border:1.5px solid var(--ink); border-radius:999px; padding:4px 13px; color:var(--ink); background:#fff; white-space:nowrap; }
  .topbar .act.dark { background:var(--ink); color:#fff; }
  .sxbtn { font:inherit; font-size:14px; color:var(--ink-soft); border:1.5px solid var(--rule-firm); border-radius:999px; padding:4px 12px; background:#fff; cursor:pointer; white-space:nowrap; }
  .sxbtn:hover { border-color:var(--ink); } .sxbtn kbd { font:inherit; font-size:12px; color:var(--faint); margin-left:6px; }
  .sx-modal { display:none; position:fixed; inset:0; z-index:100; } .sx-modal.open { display:block; }
  .sx-bg { position:absolute; inset:0; background:rgba(0,0,0,.28); }
  .sx-panel { position:relative; margin:7vh auto 0; width:min(720px,94vw); max-height:84vh; display:flex; flex-direction:column; background:#fff; border:1.5px solid var(--ink); border-radius:16px; box-shadow:5px 5px 0 var(--ink); padding:14px; font-family:var(--sans); }
  #sx-page .sx-list { max-height:none; }
  .sx-box { display:flex; gap:8px; } .sx-in { flex:1; font:inherit; font-size:17px; padding:10px 14px; border:1.5px solid var(--ink); border-radius:12px; outline:none; background:var(--butter-wash); }
  .sx-x { font:inherit; font-size:12px; border:1.5px solid var(--rule-firm); background:#fff; border-radius:8px; padding:0 10px; cursor:pointer; color:var(--faint); }
  .sx-chips { display:flex; flex-wrap:wrap; gap:6px; margin:10px 0 2px; } .sx-chips button { font:inherit; font-size:13px; border:1.5px solid var(--rule-firm); background:#fff; border-radius:999px; padding:2px 10px; cursor:pointer; color:var(--ink-soft); }
  .sx-chips button.on { background:var(--ink); color:#fff; border-color:var(--ink); }
  .sx-list { overflow-y:auto; margin-top:6px; } .sx-hint { color:var(--muted); margin:14px 4px; font-size:15px; }
  a.sx-r { display:block; padding:9px 12px; border-radius:10px; text-decoration:none; color:var(--ink); border:1.5px solid transparent; }
  a.sx-r:hover, a.sx-r.on { background:var(--peri-wash); border-color:var(--rule-firm); }
  .sx-t { font-weight:700; font-size:16px; } .sx-s { margin-left:8px; font-size:11px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--faint); }
  .sx-e { display:block; font-size:14px; color:var(--muted); line-height:1.5; margin-top:2px; } .sx-e mark { background:var(--butter); color:var(--ink); border-radius:3px; padding:0 1px; }
  .menubtn { font:inherit; font-size:14px; font-weight:400; border:1.5px solid var(--ink); border-radius:999px; padding:4px 12px; background:var(--butter-wash); cursor:pointer; color:var(--ink); }
  .sidepanel { position:fixed; top:0; left:0; bottom:0; width:248px; overflow-y:auto; overscroll-behavior:contain; background:#fff;
    border-right:1.5px dashed var(--rule-firm); padding:22px 12px 40px 16px; z-index:60; font-family:var(--sans); font-size:14.5px; line-height:1.4; }
  .sidepanel .sbrand { font-family:var(--hand); font-size:22px; color:var(--ink); text-decoration:none; display:block; margin:0 0 6px 8px; }
  .sidepanel .navhead { font-family:var(--hand); font-size:21px; line-height:1.15; font-weight:400; letter-spacing:0; text-transform:none; color:var(--ink); background:var(--cw,var(--peri)); border:1.5px solid var(--ink); border-radius:var(--wob); padding:5px 12px 4px; margin:18px 2px 4px; }
  .sidepanel .sbrand + .navhead { margin-top:10px; }
  .sidepanel .navsub { font-family:var(--sans); font-size:12px; line-height:1.35; color:var(--faint); margin:0 8px 4px; }
  .sidepanel ul { list-style:none; margin:0; padding:0; } .sidepanel li { margin:0; }
  .sidepanel a { display:block; padding:4px 8px; border-radius:9px; color:var(--ink); text-decoration:none; }
  .sidepanel a:hover { background:var(--peri-wash); }
  .sidepanel a.on { background:var(--ink); color:#fff; }
  .sidepanel details > summary { list-style:none; display:flex; align-items:center; cursor:pointer; }
  .sidepanel details > summary::-webkit-details-marker { display:none; }
  .sidepanel details > summary a { flex:1; }
  .sidepanel details > summary::after { content:"›"; font-size:17px; color:var(--faint); padding:0 6px; transition:transform .15s; }
  .sidepanel details[open] > summary::after { transform:rotate(90deg); }
  .sidepanel details ul { margin:0 0 4px 12px; border-left:1.5px dashed var(--rule-firm); padding-left:4px; font-size:13.5px; }
  .sidepanel li.cap { margin-left:12px; border-left:1.5px dashed var(--rule-firm); padding-left:2px; }
  .sidepanel li.sub { font-size:10.5px; font-weight:400; letter-spacing:.1em; text-transform:uppercase; color:var(--faint); padding:9px 8px 2px; }
  .sidepanel .close { display:none; }
  .scrim { display:none; }
  @media (min-width:900px) {
    body { padding-left:248px; }
    .menubtn { display:none; } .topbar .brand { visibility:hidden; }
  }
  @media (max-width:899px) {
    .sidepanel { display:none; width:min(300px,86vw); box-shadow:4px 0 0 var(--ink); border-right:1.5px solid var(--ink); }
    .sidepanel.open { display:block; } .sidepanel .close { display:block; float:right; font:inherit; border:0; background:none; font-size:24px; line-height:1; cursor:pointer; }
    .scrim.open { display:block; position:fixed; inset:0; background:rgba(0,0,0,.18); z-index:55; }
  }
  @media (max-width:640px) { .sxbtn kbd { display:none; } .topbar .lnk, .topbar .act:not(.dark) { display:none; } .topbar .brand { font-size:17px; } .topbar .act.dark { padding:3px 10px; font-size:13px; } .menubtn { padding:3px 9px; font-size:13px; } }
  :root { --faint:#6B6B6B; }
  .sidepanel summary.grp { padding:4px 8px; border-radius:9px; font-weight:400; cursor:pointer; color:var(--ink); }
  .sidepanel summary.grp:hover { background:var(--peri-wash); }
  .sidepanel details > ul { margin:0 0 4px 10px; padding-left:8px; border-left:1.5px solid var(--rule); }
  .skip { position:absolute; left:-9999px; top:8px; z-index:200; background:#fff; color:var(--ink); border:2px solid var(--ink); border-radius:10px; padding:8px 14px; font:700 15px var(--sans); text-decoration:none; }
  .skip:focus { left:8px; }
  a:focus-visible, button:focus-visible, summary:focus-visible, .sx-in:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
  @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation:none !important; transition:none !important; scroll-behavior:auto !important; } }
</style>"""

JS = """<script>
(function(){
  (function(){ var loaded = false;
    function go(){ if (document.getElementById('sx-page')) { var i = document.querySelector('.sx-in'); if (i) i.focus(); return; } if (window.cdeSearch) return window.cdeSearch.open(); if (loaded) return; loaded = true; window.__sxOpen = true;
      var sc = document.createElement('script'); sc.src = '/search/search.js'; document.head.appendChild(sc); }
    document.querySelectorAll('.sxbtn').forEach(function(b){ b.onclick = function(){ if (location.pathname.indexOf('/search/') === 0) { var i = document.querySelector('.sx-in'); if (i) i.focus(); } else go(); }; });
    if (location.pathname.indexOf('/search/') !== 0) document.addEventListener('keydown', function h(e){ var a = document.activeElement || {};
      if (/INPUT|TEXTAREA|SELECT/.test(a.tagName) || a.isContentEditable) return;
      if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || e.key === '/') { e.preventDefault(); document.removeEventListener('keydown', h); go(); } });
  })();
  var p = document.getElementById('sidepanel'), s = document.getElementById('scrim');
  function t(o){ p.classList.toggle('open', o); s.classList.toggle('open', o); }
  document.getElementById('menubtn').onclick = function(){ t(true); };
  p.querySelector('.close').onclick = s.onclick = function(){ t(false); };
  var here = location.pathname.replace(/index\\.html$/, '') + location.hash, best = null, len = 0;
  p.querySelectorAll('a[href^="/"]').forEach(function(a){
    var h = a.getAttribute('href');
    if (h !== '/' && here.indexOf(h) === 0 && h.length > len) { best = a; len = h.length; }
  });
  if (best) { best.classList.add('on'); for (var e = best.parentElement; e && e !== p; e = e.parentElement) if (e.tagName === 'DETAILS') e.open = true;
    if (best.getBoundingClientRect().bottom > innerHeight) best.scrollIntoView({block:'center'}); }
})();
</script>"""


def panel():
    """One menu, by subject, generated from _site/registry.py (every page has one home)."""
    out = ['<aside class="sidepanel" id="sidepanel" aria-label="Site sections"><button class="close" aria-label="Close menu">×</button>',
           '<a class="sbrand" href="/">Clean Data Engineering</a>']

    def links(pages):
        return "<ul>" + "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in pages) + "</ul>"
    for i, (sec, groups) in enumerate(REG.SECTIONS):
        out.append(f'<p class="navhead" style="--cw:var(--{["rose", "butter", "peri", "mint", "lilac", "sky"][i % 6]})">{sec}</p>')
        if sec in REG.SECTION_BLURBS:
            out.append(f'<p class="navsub">{REG.SECTION_BLURBS[sec]}</p>')
        for grp, pages in groups:
            if len(groups) == 1:
                out.append(links(pages))
            elif len(pages) == 1:
                out.append(links(pages))
            else:
                out.append(f'<details><summary class="grp">{grp}</summary>{links(pages)}</details>')
    out.append("</aside>")
    return "".join(out)


def header():
    return ("<header>\n  <a class=\"skip\" href=\"#skip-target\">Skip to main content</a>\n  <div class=\"wrap\">\n    " + CSS + "\n"
            "    <nav class=\"topbar\" aria-label=\"Site\"><button class=\"menubtn\" id=\"menubtn\" aria-label=\"Open menu\">☰ Menu</button>"
            "<a class=\"brand\" href=\"/\">Clean Data Engineering</a>"
            "<button class=\"sxbtn\" type=\"button\" aria-label=\"Search the site\">🔍 Search<kbd>/</kbd></button><a class=\"lnk\" href=\"/learn/modules/\">Training roadmap</a><a class=\"lnk\" href=\"/certifications/\">Certifications</a><a class=\"lnk\" href=\"/writing/\">Blog</a><a class=\"act\" href=\"/paths/\">Find my path</a>"
            "<a class=\"act dark\" href=\"/leaders/\">For leaders</a></nav>\n"
            "    " + panel() + "<div class=\"scrim\" id=\"scrim\"></div>\n    " + JS + "\n  </div>\n</header>")


def footer():
    cols = []
    for sec, groups in REG.SECTIONS:
        if len(groups) == 1:
            items = groups[0][1][:6]
        else:
            items = [(grp, pages[0][1]) for grp, pages in groups]
        links = "".join(f'<a href="{h}">{t}</a>' for t, h in items)
        cols.append(f"<div><b>{sec}</b>{links}</div>")
    return ("<footer>\n  <div class=\"wrap\">\n    <style>.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px 20px;margin-bottom:18px}"
            ".fcols div{display:flex;flex-direction:column;gap:3px;font-size:13.5px}.fcols b{color:var(--ink)}</style>\n"
            "    <div class=\"fcols\">" + "".join(cols) + "</div>\n"
            "    &copy; 2026 Clean Data Engineering &middot; Everything here is free &middot;\n"
            "    <a href=\"https://github.com/dataagentsai\">GitHub</a> &middot;\n"
            "    <a href=\"/writing/feed.xml\">RSS</a> &middot;\n"
            "    <a href=\"mailto:basant@cleandataengineering.ai\">basant@cleandataengineering.ai</a>\n  </div>\n</footer>")


HEAD_RE = re.compile(r"<header>(?:(?!</header>).)*?class=\"brand\".*?</header>", re.S)
FOOT_RE = re.compile(r"<footer>(?:(?!</footer>).)*?Everything here is free.*?</footer>", re.S)


def main():
    h, f = header(), footer()
    n = 0
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "_")) or "/_" in rel:
            continue
        s = p.read_text()
        t = HEAD_RE.sub(lambda m: h, s, count=1)
        t = FOOT_RE.sub(lambda m: f, t, count=1)
        if t != s:
            p.write_text(t)
            n += 1
    print("top bar, left panel and footer written to", n, "pages")
    import hub_search
    hub_search.main()
    import home_map
    home_map.main()


if __name__ == "__main__":
    main()
