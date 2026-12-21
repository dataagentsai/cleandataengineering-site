"""The site's one page registry (proposal, 5 Dec 2026): every page has exactly ONE home, by subject.

    python3 _site/nav_preview.py      builds a local preview of the menu and a hub page from this file (nothing published)

Why: the old menu (_site/nav.py SECTIONS) showed the site three ways at once (Concepts, On your cloud, Your role), so
"Data engineering" appeared 7 times and 32 pages sat in 2 to 9 places. Here the menu is by subject only:
  section -> group -> pages. A group is a hub page listing its pages with a one-line summary.
Platform (Databricks, AWS, Azure, any) is a FILTER on hub pages, worked out by platform_of(); role is the
"Find my path" picker. Pages reached that way (role paths, platform pages) are listed in REACHED_ELSEWHERE.
URLs never move. When this replaces nav.py, new pages are added here once, and the menu, hubs, SEO and related links
are generated from it.
"""

# (section, [(group, [(title, href)])]); a group of one page is shown as a plain link
SECTIONS = [
    ("Start here", [
        ("Start here", [
            ("Find your path", "/paths/"),
            ("For leaders: the one-minute version", "/leaders/"),
            ("Pick your cloud", "/platforms/"),
            ("Key concepts, A to Z", "/concepts/"),
            ("Worried about AI?", "/mindset/"),
            ("All courses and guides", "/learn/"),
            ("Simulators", "/simulators/"),
        ]),
    ]),
    ("Data engineering", [
        ("Training modules (free)", [
            ("The training roadmap: all modules", "/learn/modules/"),
            ("Data engineering from zero", "/learn/modules/from-zero/"),
            ("How data systems evolved", "/learn/modules/how-data-systems-evolved/"),
            ("Python for data work", "/learn/modules/python-for-data/"),
            ("From sources to gold on Databricks", "/learn/modules/sources-to-gold/"),
            ("Design and cost a data platform", "/learn/modules/platform-design-cost/"),
            ("Spark performance, measured", "/learn/modules/spark-performance/"),
        ]),
        ("Foundations", [
            ("Data engineering: the overview", "/data-engineering/"),
            ("All fundamentals", "/learn/fundamentals/"),
            ("Performance", "/learn/fundamentals/performance/"),
            ("Cost", "/learn/fundamentals/cost/"),
            ("Processing", "/learn/fundamentals/processing/"),
            ("Security", "/learn/fundamentals/security/"),
            ("Storage", "/learn/fundamentals/storage/"),
            ("Database families", "/learn/fundamentals/database-families/"),
            ("Row vs column storage", "/learn/row-vs-column-storage/"),
            ("Python vs Rust: where Rust belongs", "/learn/python-vs-rust/"),
        ]),
        ("Systems and architecture", [
            ("The whole system, end to end", "/learn/data-systems/"),
            ("Know your sources", "/learn/data-systems/upstreams/"),
            ("Upstreams, the big picture", "/learn/data-systems/upstreams/big-picture/"),
            ("API sources", "/learn/data-systems/upstreams/apis/"),
            ("File sources", "/learn/data-systems/upstreams/files/"),
            ("Learning the joins", "/learn/data-systems/upstreams/joins/"),
            ("Where the answers go", "/learn/data-systems/upstreams/answers/"),
            ("Source system questionnaire", "/learn/data-systems/upstreams/questionnaire/"),
            ("Know your consumers", "/learn/data-systems/downstreams/"),
            ("The platform, whole", "/learn/data-systems/platform/"),
            ("Data platform architecture", "/learn/data-platform-architecture/"),
            ("Medallion architecture", "/learn/medallion-architecture/"),
            ("Our platform, picture to code", "/learn/data-platform-suite/"),
            ("Mind map: every concern, every cloud", "/learn/data-platform-mind-map/"),
            ("Layout: catalogs and schemas", "/learn/data-systems/platform/layout/"),
            ("Environments and CI/CD", "/learn/data-systems/platform/environments/"),
            ("Data in motion: watch a row travel", "/learn/data-in-motion/"),
        ]),
        ("Pipelines", [
            ("Hop 1: sources to bronze", "/learn/data-platform-architecture/ingestion/"),
            ("Hop 2: bronze to silver", "/learn/data-platform-architecture/bronze-to-silver/"),
            ("Hop 3: silver to gold", "/learn/data-platform-architecture/gold/"),
            ("The metadata store", "/learn/data-platform-architecture/metadata-store/"),
            ("Declarative pipelines: open source vs Lakeflow", "/learn/spark-declarative-pipelines/"),
            ("Lakeflow Connect", "/learn/databricks-interview/lakeflow-connect/"),
            ("What declarative means + semantic example", "/learn/databricks-interview/declarative-and-semantic/"),
            ("dbt and ODCS", "/learn/databricks-interview/dbt-and-odcs/"),
        ]),
        ("Modelling and history", [
            ("Gold data modelling", "/learn/gold-data-modelling/"),
            ("Silver to gold: the harness", "/learn/silver-to-gold/"),
            ("Worked example (start here)", "/learn/silver-to-gold/worked-example/"),
            ("Six kinds of fact", "/learn/silver-to-gold/kinds-of-fact/"),
            ("Fact examples in SQL", "/learn/silver-to-gold/fact-examples/"),
            ("Dimension examples in SQL", "/learn/silver-to-gold/dimension-examples/"),
            ("Rulebook: the harness", "/learn/silver-to-gold/rulebook-harness/"),
            ("SCD2: AUTO CDC or own PySpark?", "/learn/scd2-auto-cdc-vs-pyspark/"),
            ("Gold harness spec: facts and SCD2", "/learn/gold-harness-spec/"),
            ("Time travel as SCD Type 2?", "/learn/time-travel-vs-scd2/"),
        ]),
        ("Tables and formats", [
            ("Delta vs Iceberg", "/learn/delta-vs-iceberg/"),
            ("How reads and writes work: Delta and Spark", "/learn/how-delta-works/"),
            ("Who maintains your tables", "/learn/table-maintenance/"),
            ("OPTIMIZE, VACUUM, compaction", "/learn/databricks-interview/delta-maintenance/"),
            ("Table maintenance in pictures (real runs)", "/learn/databricks-interview/table-maintenance-pictures/"),
            ("Compaction, partitioning, Z-order, liquid", "/learn/databricks-interview/clustering-and-compaction/"),
            ("Maintenance strategy: auto or scheduled", "/learn/databricks-interview/maintenance-strategy/"),
            ("Table, view, materialized view or metric view", "/learn/table-view-materialized-view-metric-view/"),
            ("Databricks materialized views", "/learn/materialized-views/"),
            ("UniForm", "/learn/databricks-interview/uniform/"),
            ("Delta in motion: watch a table change", "/learn/delta-in-motion/"),
        ]),
        ("Spark and performance", [
            ("One batch through Spark and Delta (simulator)", "/learn/data-platform-sim/"),
            ("Spark internals (simulator)", "/learn/data-platform-sim/spark/"),
            ("Delta Lake internals (simulator)", "/learn/data-platform-sim/delta/"),
            ("Spark performance: 12 problems", "/learn/data-platform-sim/performance/"),
            ("Join types", "/learn/databricks-interview/joins/"),
            ("Skew, salting and shuffle", "/learn/databricks-interview/skew-and-shuffle/"),
            ("Exploding joins and nested arrays", "/learn/exploding-join-nested-arrays/"),
            ("Spark driver out of memory", "/learn/spark-driver-out-of-memory/"),
            ("Why writes are slow", "/learn/databricks-interview/slow-writes/"),
            ("AQE, Photon, Predictive Optimization", "/learn/databricks-interview/aqe-photon-po/"),
            ("SparkContext, Spark Connect and Photon", "/learn/sparkcontext-spark-connect-photon/"),
            ("Shuffle in motion: watch a join hit skew", "/learn/shuffle-in-motion/"),
        ]),
        ("Streaming", [
            ("Real-time analytics, drawn simply", "/learn/real-time-analytics/"),
            ("Streaming on AWS and Databricks", "/learn/streaming/"),
            ("Streaming: all options", "/learn/streaming/options/"),
            ("Streaming simulator", "/learn/streaming/sim/"),
            ("Databricks real time: RTM and Lakehouse//RT", "/learn/streaming/real-time-mode/"),
        ]),
        ("Quality and testing", [
            ("Shift left: fail fast on data code", "/learn/shift-left/"),
            ("Data quality, metadata-driven", "/learn/data-platform-sim/data-quality/"),
            ("Problems solved: SCD2, late data, duplicates", "/learn/data-platform-sim/problems/"),
            ("Test architecture for data", "/learn/data-platform-architecture/testing/"),
            ("Test strategy in practice", "/learn/data-platform-architecture/test-strategy/"),
            ("Checks as code, and the Ops gate", "/learn/checks-as-code/"),
            ("DataTwin", "/learn/datatwin/"),
            ("Clean Data Engineering specs", "/projects/data-eng-specs/"),
        ]),
        ("Compute and cost", [
            ("All compute and cost pages", "/learn/databricks-compute/"),
            ("Cluster architecture, memory, machine types", "/learn/databricks-compute/cluster-architecture/"),
            ("SQL warehouses and serverless", "/learn/databricks-compute/warehouses-and-serverless/"),
            ("Choosing compute: serverless, classic, warehouses", "/learn/databricks-compute/choosing-compute/"),
            ("Serverless vs classic: same job, two behaviours", "/learn/serverless-vs-classic-compute/"),
            ("Which compute for which job", "/learn/databricks-interview/compute-choice/"),
            ("Compute settings: warehouses, jobs, node types", "/learn/databricks-compute/compute-settings/"),
            ("Cost map: workloads, compute and DBU rates", "/learn/databricks-compute/cost-by-workload/"),
            ("Photon and every cache", "/learn/databricks-compute/photon-and-caches/"),
            ("How billing works: DBUs, SKUs, autoscaling", "/learn/databricks-compute/how-billing-works/"),
            ("Dividing the bill (chargeback)", "/learn/databricks-compute/dividing-the-bill/"),
            ("System tables and what reading them costs", "/learn/databricks-compute/system-tables/"),
            ("Serverless visibility and logs", "/learn/databricks-compute/logs-and-visibility/"),
            ("Cost-saving hacks", "/learn/databricks-compute/cost-saving-hacks/"),
            ("Egress and ingress cost", "/learn/databricks-interview/egress-and-ingress/"),
            ("Biggest cost and performance levers", "/learn/databricks-interview/cost-and-performance/"),
            ("Cost and FinOps", "/learn/data-systems/platform/cost/"),
            ("Data platform cost best practices", "/learn/data-platform-cost-best-practices/"),
        ]),
        ("Security, sharing and recovery", [
            ("Databricks permissions", "/learn/databricks-permissions/"),
            ("Row-level security and masking", "/learn/databricks-interview/row-level-security/"),
            ("Tagging best practices", "/learn/databricks-interview/tagging-best-practices/"),
            ("Asset Bundles", "/learn/databricks-interview/asset-bundles/"),
            ("Delta Sharing and cross-region cost", "/learn/databricks-compute/delta-sharing-and-regions/"),
            ("Sharing data in and out (all ways)", "/learn/databricks-compute/sharing-data-out/"),
            ("Backup and recovery architecture", "/learn/databricks-compute/backup-and-recovery-architecture/"),
            ("Backup and recovery on Azure", "/learn/databricks-interview/backup-and-recovery-azure/"),
        ]),
        ("Cloud: AWS", [
            ("AWS + Databricks, ETL end to end", "/learn/data-platform-architecture/aws-databricks/"),
            ("AWS-native vs Databricks lakehouse", "/learn/databricks-vs-aws-lakehouse/"),
            ("Iceberg lakehouse on AWS: who owns the catalog?", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS data services: all 66", "/learn/aws-data-services/"),
            ("Redshift or a lakehouse with Power BI? Three architectures", "/learn/redshift-vs-lakehouse/"),
        ]),
        ("Interview prep", [
            ("Databricks interview prep: all topics", "/learn/databricks-interview/"),
            ("Hard problems and question bank", "/learn/databricks-interview/hard-problems-and-questions/"),
        ]),
    ]),
    ("BI and analytics", [
        ("BI and analytics", [
            ("Hop 4: the semantic layer", "/concepts/semantic-layer/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Genie and metric views", "/writing/genie-metric-views/"),
            ("Power BI vs Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"),
            ("Power BI and Fabric, in depth", "/learn/power-bi-vs-databricks-ai-bi/power-bi/"),
            ("Databricks AI/BI, in depth", "/learn/power-bi-vs-databricks-ai-bi/ai-bi/"),
        ]),
    ]),
    ("AI engineering", [
        ("Start with the map", [
            ("The AI Universe", "/learn/ai-universe/"),
            ("Agent frameworks: when to use which", "/learn/agent-frameworks/"),
            ("Big picture simulators: AI agents in ten industries", "/learn/big-picture/"),
            ("Video, edge and IoT AI: learn by building", "/learn/edge-video-ai/"),
            ("Microsoft Foundry on one page", "/learn/azure-foundry/"),
            ("Agent patterns on Azure: 16 ways, one table", "/learn/azure-agent-patterns/"),
            ("Pattern 1: Managed prompt agent", "/learn/azure-agent-patterns/managed-prompt-agent/"),
            ("Pattern 2: Prompt agent on an open-source model", "/learn/azure-agent-patterns/open-model-prompt-agent/"),
        ]),
        ("Agent harness", [
            ("Agent Harness, the big picture", "/learn/agent-harness-intro/"),
            ("Agent Harness", "/learn/agent-harness/"),
            ("Agent Harness: architecture map", "/learn/agent-harness-stack-map/"),
            ("Simulator: Agent Harness", "/learn/agent-harness-sim/"),
            ("AgentTwin", "/learn/agenttwin/"),
            ("The AgentTwin Lab", "/lab/"),
            ("The agent harness on AWS", "/learn/agent-harness-aws/"),
            ("The agent harness on Databricks", "/learn/agent-harness-databricks/"),
            ("Build an agent on Databricks", "/learn/databricks-ai-agent/"),
        ]),
        ("Evals and guardrails", [
            ("Eval Harness", "/learn/eval-harness/"),
            ("Agent guardrails", "/learn/agent-guardrails/"),
            ("AI Assurance Catalog", "https://dataagentsai.github.io/ai-assurance-catalog/"),
        ]),
        ("Agents in industries", [
            ("Vertical agents", "/ai-engineering/vertical-agents/"),
            ("Drug-safety agent on Databricks: the tour", "/learn/drug-safety-agent-databricks/"),
            ("Agents in production: what long-running ones teach us", "/learn/agents-in-production/"),
        ]),
        ("Trust and governance", [
            ("Responsible AI, explained", "/learn/responsible-ai/"),
            ("AI governance: running AI you can trust", "/learn/ai-governance/"),
            ("AI governance as code", "/learn/ai-governance-as-code/"),
            ("AI governance frameworks, summarised", "/learn/ai-governance-frameworks/"),
            ("AI gateways: which one to use", "/learn/ai-gateways/"),
            ("AI ops dashboard: seven sample views", "/learn/ai-ops-dashboard/"),
        ]),
        ("Open specs and code", [
            ("AI Harness Catalog", "https://dataagentsai.github.io/ai-harness-catalog/"),
            ("Code: Reference Agent", "https://github.com/dataagentsai/reference-agent"),
            ("Code: AgentTwin library", "https://github.com/dataagentsai/agenttwin"),
            ("Code: Eval Harness Framework", "https://github.com/dataagentsai/eval-harness-framework"),
        ]),
    ]),
    ("LLM engineering", [
        ("Choose a model", [
            ("Which AI model for which job", "/learn/which-model/"),
            ("Which LLM to use", "/learn/choose-an-llm/"),
            ("Frontier AI roadmaps: four roles", "/learn/frontier-ai-roadmaps/"),
        ]),
        ("Use and build", [
            ("Simulator: Claude API", "/learn/llm-api-sim/"),
            ("A language model from scratch", "/learn/small-llm-from-scratch/"),
            ("Vector Search on Databricks", "/learn/databricks-interview/vector-search/"),
        ]),
    ]),
    ("ML", [
        ("ML", [("Key ML ideas (pages coming)", "/concepts/#ml-engineering")]),
    ]),
    ("Forward deployed engineering", [
        ("The role and roadmap", [
            ("Start here: the roadmap", "/forward-deployed/"),
            ("The FDE T: depth, breadth, ownership", "/forward-deployed/t-shape/"),
            ("What the industry says", "/forward-deployed/industry/"),
        ]),
        ("Training", [
            ("Training: 12 weeks", "/forward-deployed/training/"),
            ("Sales, pre-sales and the FDE", "/forward-deployed/customer-facing/"),
        ]),
        ("The six streams", [
            ("Data Engineer", "/forward-deployed/streams/de/"),
            ("Data Scientist", "/forward-deployed/streams/ds/"),
            ("ML and AI Engineer", "/forward-deployed/streams/ml/"),
            ("BI Engineer", "/forward-deployed/streams/bi/"),
            ("Software Engineer (data and AI)", "/forward-deployed/streams/se/"),
            ("Solutions Engineer (pre-sales)", "/forward-deployed/streams/presales/"),
        ]),
        ("Claude FDE", [
            ("Claude FDE learning path", "/forward-deployed/claude-fde-path/"),
            ("Official: Anthropic Claude FDE path", "https://anthropic-partners.skilljar.com/path/claude-fde"),
        ]),
    ]),
    ("Certifications", [
        ("Certifications", [
            ("All certifications", "/certifications/"),
            ("Databricks Data Engineer Professional", "/certifications/databricks-data-engineer-professional/"),
            ("Databricks GenAI Engineer", "/certifications/databricks-genai-engineer/"),
            ("Claude Certified Architect", "/certifications/claude-certified-architect/"),
            ("Azure AI Engineer (AI-103)", "/certifications/azure-ai-engineer/"),
        ]),
    ]),
    ("How we work", [
        ("Data project essentials", [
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
        ("Thinking and project management", [
            ("All thinking, analysis and PM pages", "/how-we-work/"),
            ("Learn to learn", "/how-we-work/learn-to-learn/"),
            ("Thinking frameworks", "/how-we-work/thinking-frameworks/"),
            ("Critical thinking in data projects", "/how-we-work/critical-thinking/"),
            ("Estimation mistakes in data projects", "/how-we-work/estimation/"),
            ("Top project management mistakes", "/how-we-work/project-management-mistakes/"),
            ("Where data engineering time goes", "/learn/where-data-engineering-time-goes/"),
        ]),
        ("The technical anchor", [
            ("The role", "/learn/technical-anchor/"),
            ("Discovery", "/learn/technical-anchor/discovery/"),
            ("Project review", "/learn/technical-anchor/project-review/"),
            ("Project review: the checks", "/learn/technical-anchor/project-review/checks/"),
        ]),
        ("Spec-driven development", [
            ("Software Factories (hub)", "/learn/software-factories/"),
            ("The factory idea", "/learn/software-factories/factory-idea/"),
            ("What goes in: the specs", "/learn/software-factories/specs/"),
            ("Binding", "/learn/software-factories/binding/"),
            ("Twins", "/learn/software-factories/twins/"),
            ("Spec-driven development and the AI SDLC", "/learn/software-factories/ai-sdlc/"),
            ("The Agent Factory", "/learn/software-factories/agent-factory/"),
            ("The Data Platform Factory", "/learn/software-factories/data-platform-factory/"),
            ("Side by side, and build your own", "/learn/software-factories/side-by-side/"),
            ("The whole thing on one page", "/learn/software-factories/on-one-page/"),
            ("A third factory: cost engineering", "/learn/software-factories/cost-factory/"),
            ("Spec-driven development: agents", "/leaders/spec-driven/"),
            ("Spec-driven development: data platforms", "/leaders/spec-driven/data-platform/"),
        ]),
    ]),
    ("Community", [
        ("Build with us", [
            ("All projects to join", "/projects/"),
            ("All open specifications", "/research/"),
            ("All open-source code", "/assets/"),
            ("Technical papers", "/papers/"),
        ]),
        ("AI for a cause", [
            ("AI for a cause", "/ai-for-cause/"),
            ("Babu, companion for elders", "/projects/babu-companion/"),
            ("AI for road safety", "/road-safety/"),
            ("Raah, guide for blind people", "/ai-for-cause/raah/"),
        ]),
        ("Deep tech", [
            ("Deep tech", "/deep-tech/"),
            ("Hard problems", "/problems/"),
            ("Hard problems by layer", "/learn/hard-problems/"),
            ("Hinglish pre-training data", "/projects/hinglish-pretraining-data/"),
            ("Robot data benchmark", "/projects/robotics-data-benchmark/"),
        ]),
        ("About", [
            ("Blog", "/writing/"),
            ("About this site", "/about/"),
            ("Write or teach", "/about/#join"),
        ]),
    ]),
]

# Old menu targets that stay reachable, but from a page instead of the menu (no page loses its way in).
REACHED_ELSEWHERE = {
    "/data-engineering/": "becomes the Data engineering section's hub page",
    "/platforms/databricks/": "Pick your cloud, and the platform tab on every hub",
    "/platforms/aws/": "Pick your cloud, and the platform tab on every hub",
    "/platforms/azure/": "Pick your cloud, and the platform tab on every hub",
    "/platforms/gcp/": "Pick your cloud, and the platform tab on every hub",
    "/platforms/open/": "Pick your cloud, and the platform tab on every hub",
    "/platforms/anthropic/": "Pick your cloud",
    "/learn/data-systems/platform/#concerns": "section of The platform, whole",
}
REACHED_PREFIXES = ("/paths/", "/concepts/#", "/projects/?subject=", "/how-we-work/#", "/platforms/", "/leaders/#",
                    "/data-engineering/#", "/learn/data-systems/platform/#")

PLATFORM_WORDS = [
    ("Databricks", ["databricks", "lakeflow", "photon", "unity catalog", "genie", "metric view", "serverless", "dbu", "uniform",
                    "asset bundles", "delta sharing", "materialized view", "liquid", "predictive optimization", "ai/bi", "sql warehouse"]),
    ("AWS", ["aws", "s3 tables", "glue"]),
    ("Azure", ["azure", "fabric", "power bi"]),
]


def platform_of(title, href, desc=""):
    """Which platform tabs a page shows under: by words in its title, URL and description; 'Any' if none."""
    text = f"{title} {href} {desc}".lower()
    hits = [name for name, words in PLATFORM_WORDS if any(w in text for w in words)]
    return hits or ["Any platform"]


def pages():
    """Every (section, group, title, href) once."""
    return [(s, g, t, h) for s, groups in SECTIONS for g, items in groups for t, h in items]
