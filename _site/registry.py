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
        ("Concepts: Understand", [
            ("Discovery: the problem in their words", "/concepts/discovery/"),
            ("Agree the measure of success first", "/concepts/success-measure/"),
            ("Data map and owners", "/concepts/data-map/"),
            ("Scope by what it will not do", "/concepts/scope-out/"),
        ]),
        ("Concepts: Deliver", [
            ("Prototype vs product", "/concepts/prototype-product/"),
            ("Deploy in their cloud", "/concepts/deploy-their-cloud/"),
            ("Evidence, not demos", "/concepts/evidence/"),
        ]),
        ("Concepts: Scale", [
            ("Hand-over and runbooks", "/concepts/handover/"),
            ("One framework, many customers", "/concepts/reusable-assets/"),
        ]),
    ]),
    ("Spec-driven engineering", [
        ("The idea", [
            ("Software factories: start here", "/learn/software-factories/"),
            ("The whole thing on one page", "/learn/software-factories/on-one-page/"),
            ("The factory idea", "/learn/software-factories/factory-idea/"),
            ("What goes in: the specs", "/learn/software-factories/specs/"),
            ("Binding", "/learn/software-factories/binding/"),
            ("Twins", "/learn/software-factories/twins/"),
        ]),
        ("Spec-driven development", [
            ("Spec-driven development and the AI SDLC", "/learn/software-factories/ai-sdlc/"),
            ("Spec-driven development, explained simply", "/concepts/spec-driven-development/"),
            ("Spec-driven development: agents", "/leaders/spec-driven/"),
            ("Spec-driven development: data platforms", "/leaders/spec-driven/data-platform/"),
        ]),
        ("The factories", [
            ("The Agent Factory", "/learn/software-factories/agent-factory/"),
            ("The Data Platform Factory", "/learn/software-factories/data-platform-factory/"),
            ("A third factory: cost engineering", "/learn/software-factories/cost-factory/"),
            ("Side by side, and build your own", "/learn/software-factories/side-by-side/"),
        ]),
    ]),
    ("Vertical", [
        ("Industries", [
            ("All verticals: overview", "/verticals/"),
            ("Hospitality", "/verticals/hospitality/"),
            ("Retail and e-commerce", "/verticals/retail/"),
            ("Banking", "/verticals/banking/"),
            ("Insurance", "/verticals/insurance/"),
            ("Healthcare", "/verticals/healthcare/"),
            ("Pharma and life sciences", "/verticals/pharma/"),
            ("Logistics and freight", "/verticals/logistics/"),
            ("Manufacturing", "/verticals/manufacturing/"),
            ("Telecom", "/verticals/telecom/"),
            ("Property", "/verticals/property/"),
        ]),
    ]),
    ("Domain and business", [
        ("For business leaders", [
            ("For leaders: the one-minute version", "/leaders/"),
            ("Worried about AI?", "/mindset/"),
        ]),
        ("AI agents by industry", [
            ("AI agents by industry: overview", "/ai-engineering/vertical-agents/"),
            ("Banking", "/ai-engineering/vertical-agents/banking/"),
            ("Insurance", "/ai-engineering/vertical-agents/insurance/"),
            ("Hospitals and clinics", "/ai-engineering/vertical-agents/healthcare/"),
            ("Pharma and life sciences", "/ai-engineering/vertical-agents/pharma/"),
            ("Retail and e-commerce", "/ai-engineering/vertical-agents/retail/"),
            ("Hotels and hospitality", "/ai-engineering/vertical-agents/hotels/"),
            ("Logistics and freight", "/ai-engineering/vertical-agents/logistics/"),
            ("Manufacturing", "/ai-engineering/vertical-agents/manufacturing/"),
            ("Telecom", "/ai-engineering/vertical-agents/telecom/"),
            ("Property management", "/ai-engineering/vertical-agents/property/"),
        ]),
        ("Worked examples", [
            ("Drug-safety agent on Databricks: the tour", "/learn/drug-safety-agent-databricks/"),
            ("Big picture simulators: AI agents in ten industries", "/learn/big-picture/"),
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
            ("Spark performance: 12 problems (simulator)", "/learn/data-platform-sim/performance/"),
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
            ("Data quality, metadata-driven (simulator)", "/learn/data-platform-sim/data-quality/"),
            ("Problems solved: SCD2, late data, duplicates (simulator)", "/learn/data-platform-sim/problems/"),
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
            ("Databricks cost calculator", "/learn/data-systems/platform/cost/calculator/"),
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
        ("Clouds and platforms", [
            ("Pick your cloud", "/platforms/"),
            ("AWS + Databricks, ETL end to end", "/learn/data-platform-architecture/aws-databricks/"),
            ("AWS-native vs Databricks lakehouse", "/learn/databricks-vs-aws-lakehouse/"),
            ("Iceberg lakehouse on AWS: who owns the catalog?", "/learn/iceberg-lakehouse-aws-databricks/"),
            ("AWS data services: all 66", "/learn/aws-data-services/"),
            ("Redshift or a lakehouse with Power BI? Three architectures", "/learn/redshift-vs-lakehouse/"),
        ]),
        ("Data Platform Factory (Open Data Platform)", [
            ("The Data Platform Factory", "/learn/software-factories/data-platform-factory/"),
            ("Open source platforms", "/platforms/open/"),
            ("Our platform, picture to code", "/learn/data-platform-suite/"),
        ]),
        ("Interview prep", [
            ("Databricks interview prep: all topics", "/learn/databricks-interview/"),
            ("Hard problems and question bank", "/learn/databricks-interview/hard-problems-and-questions/"),
        ]),
        ("Concepts: Moving data", [
            ("ETL vs ELT", "/concepts/etl-elt/"),
            ("Full vs incremental loads", "/concepts/incremental-loads/"),
            ("Batch vs streaming", "/concepts/batch-streaming/"),
            ("Change data capture (CDC)", "/concepts/cdc/"),
            ("Idempotency", "/concepts/idempotency/"),
        ]),
        ("Concepts: Storing data", [
            ("Warehouse, lake and lakehouse", "/concepts/lakehouse/"),
            ("File formats: CSV, JSON, Avro, Parquet", "/concepts/file-formats/"),
            ("Open table formats and ACID", "/concepts/table-formats/"),
            ("Partitioning and clustering", "/concepts/partitioning/"),
            ("The small-files problem", "/concepts/small-files/"),
            ("Separating storage and compute", "/concepts/storage-compute/"),
        ]),
        ("Concepts: Shaping data", [
            ("Medallion architecture (bronze, silver, gold)", "/concepts/medallion/"),
            ("Dimensional modelling (star schema)", "/concepts/dimensional/"),
            ("Slowly changing dimensions", "/concepts/scd/"),
            ("Normalised vs denormalised", "/concepts/normalisation/"),
        ]),
        ("Concepts: Trusting data", [
            ("Data quality dimensions", "/concepts/data-quality/"),
            ("Data contracts", "/concepts/data-contracts/"),
            ("Schema evolution", "/concepts/schema-evolution/"),
            ("Lineage", "/concepts/lineage/"),
            ("Governance, access and personal data", "/concepts/governance/"),
        ]),
        ("Concepts: Running data", [
            ("Orchestration and DAGs", "/concepts/orchestration/"),
            ("Backfills and reprocessing", "/concepts/backfill/"),
            ("Freshness and SLAs", "/concepts/freshness/"),
            ("Where data costs come from", "/concepts/cost-drivers/"),
            ("Version control and pull requests", "/concepts/version-control/"),
            ("Infrastructure as code", "/concepts/iac/"),
        ]),
    ]),
    ("BI engineering", [
        ("Semantic layer", [
            ("Hop 4: the semantic layer", "/concepts/semantic-layer/"),
            ("Metric views, taught from zero", "/learn/metric-views/"),
            ("Genie and metric views", "/writing/genie-metric-views/"),
        ]),
        ("Power BI and Databricks AI/BI", [
            ("Power BI vs Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"),
            ("Power BI and Fabric, in depth", "/learn/power-bi-vs-databricks-ai-bi/power-bi/"),
            ("Databricks AI/BI, in depth", "/learn/power-bi-vs-databricks-ai-bi/ai-bi/"),
        ]),
    ]),
    ("ML engineering", [
        ("Concepts: Learning basics", [
            ("Supervised, unsupervised and reinforcement learning", "/concepts/ml-types/"),
            ("Train, validation and test sets", "/concepts/train-test-split/"),
            ("Start with a baseline", "/concepts/baseline/"),
            ("Overfitting and underfitting", "/concepts/overfitting/"),
            ("Data leakage", "/concepts/leakage/"),
            ("Choosing the right metric", "/concepts/metrics/"),
        ]),
        ("Concepts: Features and data", [
            ("Feature engineering", "/concepts/feature-engineering/"),
            ("Training-serving skew", "/concepts/train-serve-skew/"),
        ]),
        ("Concepts: Production ML", [
            ("Versioning data, code and models", "/concepts/versioning-ml/"),
            ("Batch vs online prediction", "/concepts/online-batch-inference/"),
            ("Drift", "/concepts/drift/"),
            ("CI/CD", "/concepts/ci-cd/"),
            ("Observability: logs, metrics, traces", "/concepts/observability/"),
        ]),
    ]),
    ("AI engineering", [
        ("Start with the map", [
            ("The AI Universe", "/learn/ai-universe/"),
            ("AI products: the Lego blocks", "/learn/ai-universe/products/"),
            ("Physical AI: crawl, walk, fly", "/learn/physical-ai/"),
            ("Local LLM: desktop, mobile, offline", "/learn/local-llm/"),
            ("Agent frameworks: when to use which", "/learn/agent-frameworks/"),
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
        ("Agent Factory", [
            ("The Agent Factory", "/learn/software-factories/agent-factory/"),
            ("Software factories: side by side", "/learn/software-factories/side-by-side/"),
        ]),
        ("Evals and guardrails", [
            ("Eval Harness", "/learn/eval-harness/"),
            ("Agent guardrails", "/learn/agent-guardrails/"),
            ("AI Assurance Catalog", "https://dataagentsai.github.io/ai-assurance-catalog/"),
        ]),
        ("Running agents", [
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
        ("Concepts: Working with models", [
            ("Deterministic first", "/concepts/deterministic-first/"),
            ("Context engineering", "/concepts/context-engineering/"),
            ("Structured output", "/concepts/structured-output/"),
        ]),
        ("Concepts: Tools and agents", [
            ("Tool calling", "/concepts/tool-calling/"),
            ("Model Context Protocol (MCP)", "/concepts/mcp/"),
            ("Agent skills", "/concepts/agent-skills/"),
            ("The agent loop", "/concepts/agent-loop/"),
            ("The harness", "/concepts/harness/"),
            ("Harness engineering", "/concepts/harness-engineering/"),
            ("Loop engineering", "/concepts/loop-engineering/"),
            ("Computer use", "/concepts/computer-use/"),
            ("Multi-agent systems", "/concepts/multi-agent/"),
            ("Agent-to-agent protocol (A2A)", "/concepts/a2a/"),
            ("State and durable waits", "/concepts/durable-state/"),
            ("Human approval", "/concepts/human-approval/"),
        ]),
        ("Concepts: Knowledge", [
            ("Chunking", "/concepts/chunking/"),
            ("Agentic RAG", "/concepts/agentic-rag/"),
            ("Agent memory", "/concepts/agent-memory/"),
        ]),
        ("Concepts: Safety and proof", [
            ("Checks before and after", "/concepts/guardrails/"),
            ("Prompt injection", "/concepts/prompt-injection/"),
            ("Agent identity", "/concepts/agent-identity/"),
            ("Tracing an AI system", "/concepts/tracing-ai/"),
        ]),
        ("Concepts: Engineering basics", [
            ("APIs and contracts", "/concepts/apis/"),
            ("Retries, timeouts and backoff", "/concepts/retries/"),
            ("Ports and adapters", "/concepts/ports-adapters/"),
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
        ("Concepts: How models work", [
            ("How a language model works", "/concepts/next-token/"),
            ("Attention and the transformer", "/concepts/attention/"),
            ("Tokens and the context window", "/concepts/tokens-context/"),
            ("Context rot", "/concepts/context-rot/"),
            ("Temperature and sampling", "/concepts/sampling/"),
            ("Reasoning models", "/concepts/reasoning-models/"),
            ("Embeddings", "/concepts/embeddings/"),
        ]),
        ("Concepts: Adapting models", [
            ("Prompt, retrieve or fine-tune?", "/concepts/prompt-rag-tune/"),
            ("Pre-training, fine-tuning and alignment", "/concepts/training-stages/"),
            ("LoRA and efficient fine-tuning", "/concepts/lora/"),
            ("Retrieval-augmented generation (RAG)", "/concepts/rag/"),
        ]),
        ("Concepts: Serving models", [
            ("Quantisation", "/concepts/quantisation/"),
            ("Serving: batching, KV cache, latency vs throughput", "/concepts/inference/"),
            ("Caching", "/concepts/caching/"),
            ("LLM cost: tokens, caching and routing", "/concepts/llm-cost/"),
        ]),
        ("Concepts: Quality and data", [
            ("Hallucination and grounding", "/concepts/hallucination/"),
            ("Evaluation", "/concepts/evals/"),
            ("LLM as judge", "/concepts/llm-as-judge/"),
            ("Benchmarks and contamination", "/concepts/benchmarks/"),
            ("Training data: collect, clean, dedupe, licence", "/concepts/training-data/"),
        ]),
    ]),
    ("Software engineering", [
        ("Languages and tools", [
            ("Python vs Rust: where Rust belongs", "/learn/python-vs-rust/"),
        ]),
        ("Concepts: Working together", [
            ("The testing pyramid", "/concepts/testing/"),
        ]),
        ("Concepts: Building services", [
            ("Queues and asynchronous work", "/concepts/queues/"),
            ("Transactions and consistency", "/concepts/transactions/"),
        ]),
        ("Concepts: Running services", [
            ("Identity, secrets and least privilege", "/concepts/least-privilege/"),
        ]),
    ]),
    ("Certifications", [
        ("Certifications and paths", [
            ("Find your path", "/paths/"),
            ("All certifications", "/certifications/"),
            ("Databricks Data Engineer Associate", "/certifications/databricks-data-engineer-associate/"),
            ("Databricks Data Engineer Professional", "/certifications/databricks-data-engineer-professional/"),
            ("Databricks GenAI Engineer", "/certifications/databricks-genai-engineer/"),
            ("Claude Certified Architect", "/certifications/claude-certified-architect/"),
            ("Claude Certified Developer – Foundations", "/certifications/claude-certified-developer/CCDV-F/"),
            ("Azure AI Engineer (AI-103)", "/certifications/azure-ai-engineer/"),
        ]),
    ]),
    ("Project delivery", [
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

# One plain-English line under each section name in the menu, for people who don't know the jargon.
SECTION_BLURBS = {
    "Forward deployed engineering": "Working inside a customer's business to make data and AI actually work for them",
    "Spec-driven engineering": "Write the spec, then let a software factory build from it: agents, data platforms, cost control",
    "Vertical": "How each industry works, makes money and where AI fits, in pictures",
    "Domain and business": "Start from your industry or your business question, in plain language, no code",
    "Data engineering": "Collecting, cleaning and organising a company's data so people can trust it",
    "BI engineering": "Turning that data into reports and dashboards that managers use",
    "ML engineering": "Teaching computers to predict things from data, and running that safely",
    "AI engineering": "Building AI assistants and agents that do real work, and keeping them under control",
    "LLM engineering": "How ChatGPT-style language models work, which to pick, and how to use them",
    "Software engineering": "The everyday craft of building and running dependable software",
    "Certifications": "Exams that prove your skills, and how to prepare",
    "Project delivery": "How data and AI projects are run: planning, people, leadership, risk",
    "Community": "Open projects, research, and AI used for good causes",
}

# Old menu targets that stay reachable, but from a page instead of the menu (no page loses its way in).
REACHED_ELSEWHERE = {
    "/simulators/": "each simulator sits in its own topic group, marked (simulator)",
    "/concepts/": "each concept sits in its own section, under Concepts: <topic>",
    "/learn/": "every course and guide sits in its own section; /learn/ stays as the all-pages index",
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
