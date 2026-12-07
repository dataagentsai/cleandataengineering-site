"""Microsoft Foundry on one page: the parts, the people, the work, and the nearest service on other clouds.

    python3 _guides/azure_foundry.py && python3 _site/nav.py

Reuses the page writer and table helpers of azure_agent_patterns.py. Facts checked on vendor documentation on
7 December 2026; recheck before relying on one.
"""
from azure_agent_patterns import OUT, ROOT, e, table, write

BASE = "/learn/azure-foundry/"


def card(x, y, w, h, fill, title, lines):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="var({fill})" stroke="#1F1F1F" stroke-width="1.4"/>'
    s += f'<text x="{x + w / 2}" y="{y + 23}" text-anchor="middle" font-weight="700" font-size="14">{title}</text>'
    for i, ln in enumerate(lines):
        s += f'<text x="{x + w / 2}" y="{y + 45 + i * 18}" text-anchor="middle" font-size="12.5" fill="#3D3D3D">{ln}</text>'
    return s


def num(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="#FFD98A" stroke="#1F1F1F" stroke-width="1.3"/>'
            f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="12" font-weight="700">{n}</text>')


def picture():
    s = ('<svg viewBox="0 0 960 800" role="img" aria-label="Microsoft Foundry on one picture: people at the top, the ways they work, '
         'the Foundry resource with models, agents, tools and knowledge, ready-made AI services, and trust and operations, '
         'resting on Azure identity and networking, with connected Azure resources below">'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')

    def band(y, text):
        return f'<text x="12" y="{y}" font-size="12" font-weight="700" fill="#6B6B6B">{text}</text>'

    s += band(16, "PEOPLE")
    people = [("IT admin", "sets the rules"), ("Account owner", "deploys models"), ("Team lead", "creates projects"),
              ("Developer", "builds agents"), ("User or app", "calls an agent")]
    for i, (a, b) in enumerate(people):
        s += card(12 + i * 189, 24, 180, 56, "--butter-wash", a, [b])
    s += band(106, "HOW THEY WORK")
    ways = ["Foundry portal", "SDKs and REST", "Azure Developer CLI", "VS Code", "Coding agents (MCP)"]
    for i, w in enumerate(ways):
        s += card(12 + i * 189, 114, 180, 36, "--paper", w, [])

    s += '<rect x="12" y="170" width="936" height="440" rx="18" fill="var(--sky-wash)" stroke="#1F1F1F" stroke-width="2"/>'
    s += '<text x="32" y="196" font-weight="700" font-size="15">Foundry resource, split into projects (one per team or use case)</text>'

    s += card(30, 212, 290, 180, "--peri-wash", "Models", ["Catalog: OpenAI, Anthropic,", "Meta, Microsoft and others", "Serverless deployments", "Managed compute (your GPUs)", "Fine-tuning", "Instant access (preview)"])
    s += card(335, 212, 290, 180, "--mint-wash", "Agent Service", ["Prompt agents", "Voice-based prompt agents", "Hosted agents (your code)", "Responses API for your own", "agent running elsewhere", "Versions and publishing"])
    s += card(640, 212, 290, 180, "--lilac-wash", "Tools and knowledge", ["Toolbox", "MCP, OpenAPI, Azure Functions", "File search, web search", "Code interpreter", "Foundry IQ (AI Search)", "Agent memory (preview)"])
    s += card(30, 408, 290, 130, "--rose-wash", "Ready-made AI (Foundry Tools)", ["Speech", "Vision and Language", "Content Understanding", "Called as services, not agents"])
    s += card(335, 408, 290, 130, "--butter-wash", "Trust", ["Guardrails and content filters", "Evaluations", "Red teaming", "Agent identity"])
    s += card(640, 408, 290, 130, "--paper", "Operate", ["Tracing and metrics", "Dashboards (preview)", "Quota and cost", "Control plane for the fleet"])
    s += card(30, 552, 900, 46, "--paper", "Foundations: Microsoft Entra ID, role-based access, private networking, encryption keys, Azure Policy", [])
    for x, y, n in [(30, 212, 1), (335, 212, 2), (640, 212, 3), (30, 408, 4), (335, 408, 5), (640, 408, 6), (30, 552, 7)]:
        s += num(x + 6, y + 4, n)

    s += band(634, "CONNECTED AZURE RESOURCES (managed and secured separately)")
    linked = [("Storage", "files"), ("Key Vault", "secrets"), ("AI Search", "indexes"), ("Cosmos DB", "agent state"), ("App Insights", "traces")]
    for i, (a, b) in enumerate(linked):
        s += card(12 + i * 189, 642, 180, 56, "--paper", a, [b])
    s += band(724, "WHERE AGENTS AND MODELS ARE USED")
    used = ["Your web or mobile app", "Microsoft Teams", "Microsoft Copilot", "Behind an AI gateway"]
    for i, w in enumerate(used):
        s += card(12 + i * 236, 732, 228, 40, "--butter-wash", w, [])
    s += '</g></svg>'
    return s


def foundry_page():
    title = "Microsoft Foundry on one page"
    desc = "A big picture of Microsoft Foundry: its parts, who does what, the work from model choice to monitoring, and the nearest services on AWS, Google Cloud and Databricks."

    parts = [
        ("1 · Models", "Find a model, deploy it and call it.", "You pay per token, for reserved capacity, or per GPU hour."),
        ("2 · Agent Service", "Runs agents: ones you configure, and ones you write in code.", "A configured agent has no charge of its own. A hosted agent adds compute."),
        ("3 · Tools and knowledge", "What an agent can do and look up.", "Charged per use, and for the search service behind it."),
        ("4 · Foundry Tools", "Ready-made speech, vision, language and document services.", "Charged per use."),
        ("5 · Trust", "Checks what goes in and out, scores quality and tests for attacks.", "Evaluations and some checks use tokens."),
        ("6 · Operate", "Shows what happened and what it cost.", "Logs are charged by volume."),
        ("7 · Foundations", "The Azure controls every part sits on.", "Private networking and your own keys can add cost."),
    ]

    personas = [
        ("IT administrator", "Owner, on the subscription", "Makes the Foundry resource meet company standards and gives others their roles."),
        ("Manager", "Foundry Account Owner, on the resource", "Manages the resource, deploys models, creates shared connections. Does not build in projects."),
        ("Team lead", "Foundry Project Manager, on the resource", "Creates projects, adds developers, publishes agents."),
        ("Developer", "Foundry User on the project, Reader on the resource", "Builds and tests agents with models and connections already set up."),
        ("User or calling app", "Foundry Agent Consumer, on the project or one agent", "Only talks to agents."),
    ]
    others = [
        ("Security and risk", "Decides which guardrails, networks and data locations are required. Reviews red-team results."),
        ("Data owner", "Decides what an agent may read, and keeps those sources correct."),
        ("Business owner", "Says what a good answer looks like, and supplies the test questions."),
        ("Finance or platform operations", "Sets budgets and quota, and splits the bill."),
    ]

    work = [
        ("1. Set up", "IT administrator, manager", "Resource, projects, roles, network, connections", "Foundations"),
        ("2. Choose a model", "Developer, with the business owner", "Compare in the catalog and playground", "Models"),
        ("3. Deploy it", "Manager", "Pick the deployment type and quota", "Models"),
        ("4. Build the agent", "Developer", "Instructions or code, then tools", "Agent Service"),
        ("5. Give it knowledge", "Developer, data owner", "Files, search indexes, MCP servers", "Tools and knowledge"),
        ("6. Make it safe", "Developer, security and risk", "Guardrails, permissions, red teaming", "Trust"),
        ("7. Prove it works", "Developer, business owner", "Evaluations on real questions", "Trust"),
        ("8. Publish it", "Team lead", "A stable endpoint, Teams or Microsoft Copilot", "Agent Service"),
        ("9. Run it", "Platform operations", "Traces, quality, cost, model retirements", "Operate"),
    ]

    nc = "Not checked"
    compare = [
        ("Closest equivalent overall", "Microsoft Foundry", "Amazon Bedrock with Bedrock AgentCore, plus SageMaker AI for your own GPUs", "Gemini Enterprise Agent Platform, formerly Vertex AI", "Agent Bricks, with Unity Gateway, Model Serving and MLflow"),
        ("Model catalog", "Foundry Models", "Amazon Bedrock models", "Model Garden", "Hosted and external models, through Unity Gateway"),
        ("Pay-per-use models", "Serverless deployments", "Bedrock inference", "Model as a Service", "Foundation Model APIs"),
        ("Your own GPUs, managed", "Managed compute", "SageMaker AI real-time inference", "Open models deployed from Model Garden", "Model Serving"),
        ("Configured agent", "Prompt agent", "AgentCore harness. Bedrock Agents is now 'Classic' and closed to new customers", "Agent Studio and the Managed Agents API", "Genie Agents"),
        ("Hosting your agent code", "Hosted agent", "AgentCore Runtime", "Agent Runtime", "Agent Runtime on Databricks Apps"),
        ("Tools", "Toolbox", "AgentCore Gateway", "Agent Gateway and Agent Registry", "MCP servers and agent tools"),
        ("Knowledge", "Foundry IQ", "Bedrock Knowledge Bases", "RAG Engine and Vector Search", "Databricks AI Search"),
        ("Memory", "Agent memory (preview)", "AgentCore Memory", "Memory Bank and Sessions", "Agent memory and sessions"),
        ("Guardrails", "Foundry guardrails", "Bedrock Guardrails", "Model Armor and governance policies", "Guardrails in Unity Gateway"),
        ("Evaluation", "Foundry evaluations", "AgentCore Evaluations", "Agent evaluation and Gen AI evaluation service", "MLflow evaluation"),
        ("Tracing", "Foundry tracing with Application Insights", "AgentCore Observability", "Observability and trace viewer", "MLflow Tracing"),
        ("Model gateway", "Azure AI Gateway or API Management", nc, nc, "Unity Gateway"),
        ("Fine-tuning", "Fine-tuning in Foundry", "Bedrock model customisation", "Model tuning", nc),
    ]

    pick = [
        ("The company is on Azure and uses Entra ID and Microsoft 365", "Microsoft Foundry"),
        ("The company is on AWS", "Bedrock with AgentCore"),
        ("The company is on Google Cloud", "Gemini Enterprise Agent Platform"),
        ("The data and its governance already live in Databricks", "Agent Bricks"),
    ]

    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">AI Engineering · Azure</p><h1>Microsoft Foundry on one page</h1>
<p class="thesis">Foundry is Azure's place to <em>choose models, build agents and run them under company controls</em>. This page shows its parts, the people who use it, the work they do, and what plays the same role on other clouds.</p></div>

<div class="ap-note"><p><b>Names have changed.</b> Azure AI Studio and Azure AI Foundry are now Microsoft Foundry. Azure AI Services are now Foundry Tools. The role names that started "Azure AI" now start "Foundry".</p></div>

<section><p class="eyebrow">The big picture</p><h2>Parts, people and connections</h2>
<figure class="ap-fig">{picture()}<figcaption>Read from the top. People work through one of five tools. Everything inside the blue box belongs to one Foundry resource. The resources below it are separate Azure services, with their own security settings. The picture is a simplification of Microsoft's documentation.</figcaption></figure></section>

<section><p class="eyebrow">The parts</p><h2>What each numbered box does</h2>
{table(["Part", "What it does", "How it is charged"], parts)}</section>

<section><p class="eyebrow">Structure</p><h2>Resource, project, asset</h2>
<div class="ap-cols">
<div class="ap-box"><h3>Foundry resource</h3><p>The Azure resource that IT governs: network, security and model deployments.</p></div>
<div class="ap-box"><h3>Project</h3><p>A team's workspace inside the resource. It reuses the shared models and connections.</p></div>
<div class="ap-box"><h3>Assets</h3><p>Agents, files and evaluations. They belong to one project.</p></div></div>
<p class="ap-fine">If two groups of callers must not see each other's files, give them separate projects. A role on one agent does not separate project files.</p></section>

<section><p class="eyebrow">People</p><h2>Who does what</h2>
{table(["Person", "Azure role", "What they do"], personas)}
<p>Four more people matter to a real project, although Foundry has no built-in role named for them.</p>
{table(["Person", "What they decide or supply"], others)}
<p class="ap-fine">The first table follows Microsoft's sample role mapping. The second is our advice.</p></section>

<section><p class="eyebrow">The work</p><h2>From setup to running</h2>
{table(["Step", "Who leads", "What happens", "Part of Foundry"], work)}
<p class="ap-fine">Who leads each step is a suggested way of working, not a Microsoft rule. Which agent design to choose is covered in <a href="/learn/azure-agent-patterns/">agent patterns on Azure</a>.</p></section>

<section><p class="eyebrow">Other clouds</p><h2>What compares with Foundry</h2>
<p>No other product matches it box for box. The nearest is usually a set of services.</p>
{table(["Need", "Azure", "AWS", "Google Cloud", "Databricks"], compare)}
<p class="ap-fine">A row means the services do a similar job, not that their features are equal. "Not checked" means we did not confirm it in the documentation. Preview status on the other clouds was not checked.</p>
<h3>Which to pick</h3>
{table(["If this is true", "Start with"], pick)}
<p class="ap-fine">This is design advice. Where the data, identity and invoice already are usually matters more than any single feature.</p></section>

<section><p class="eyebrow">Sources</p>
<p class="ap-fine">Checked on 7 December 2026.
Azure: <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry">What is Microsoft Foundry?</a>,
<a href="https://learn.microsoft.com/azure/foundry/concepts/architecture">Foundry architecture</a>,
<a href="https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry">Roles in Foundry</a>.
AWS: <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html">Amazon Bedrock</a>,
<a href="https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html">AgentCore</a>,
<a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html">Bedrock Agents Classic</a>.
Google: <a href="https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview">Gemini Enterprise Agent Platform</a>.
Databricks: <a href="https://docs.databricks.com/aws/en/agents/concepts/">Agent concepts</a>,
<a href="https://docs.databricks.com/aws/en/unity-gateway/">Unity Gateway</a>,
<a href="https://docs.databricks.com/aws/en/machine-learning/model-serving/">Model Serving</a>.
Product names belong to their owners.</p></section>
</main>
"""
    return title, desc, body


if __name__ == "__main__":
    write(ROOT / "learn" / "azure-foundry", f"https://cleandataengineering.ai{BASE}", *foundry_page())
