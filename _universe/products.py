"""The big vendors' AI products, each placed in the AI Universe (family, bucket, kind) with what it plugs into.

Written 22 Dec 2026 from the authors' knowledge; product names and features change fast and were not tested one by one.
Items marked VERIFY were named by the site owner and are described only in general terms.
Tuple: (name, family id, bucket, kind, plugs into)
"""

VENDORS = [
    ("Anthropic", "Claude models and the agent tooling around them. Created the Model Context Protocol (MCP).", [
        ("Claude models (Fable, Opus, Sonnet, Haiku)", "model", "The models", "model", "Messages API; also Bedrock, Vertex AI, Microsoft Foundry"),
        ("Claude API and SDKs", "access", "Inference API", "implementation", "HTTPS and Python/TypeScript SDKs; tool use, streaming, prompt caching, batch"),
        ("Claude Agent SDK", "harness", "Control loop", "bundle", "Your code; MCP servers, skills, permissions, subagents, hooks"),
        ("Model Context Protocol (MCP)", "harness", "Tools and protocols", "protocol", "The common plug between an agent and tools or data; most vendors here support it"),
        ("Agent Skills", "harness", "Context assembly", "implementation", "Folders of instructions and scripts an agent loads on demand"),
        ("Claude Code", "experience", "Coding agents", "bundle", "Terminal, IDE, desktop, web; MCP, hooks, GitHub"),
        ("Claude apps and connectors", "experience", "Chat and assistants", "bundle", "Chat with Projects and artifacts; MCP connectors to work tools"),
        ("Claude Design (VERIFY)", "experience", "Copilots in apps", "bundle", "A Claude product for design work; details to be confirmed"),
        ("Claude Marketing (VERIFY)", "experience", "Copilots in apps", "bundle", "A Claude product for marketing work; details to be confirmed"),
    ]),
    ("OpenAI", "Models, an agent toolkit and a wide chat-app family. Its API format is the most widely copied.", [
        ("GPT and reasoning models", "model", "The models", "model", "Responses and Chat Completions APIs; also Azure"),
        ("Responses API", "access", "Inference API", "implementation", "HTTPS and SDKs; built-in web and file search; remote MCP"),
        ("Agents SDK", "harness", "Control loop", "implementation", "Python/TypeScript; handoffs, guardrails, tracing; MCP"),
        ("Embeddings and hosted file search", "data", "Knowledge and retrieval", "implementation", "Feeds the Responses API or your own store"),
        ("Evals and moderation", "assurance", "Evaluation", "implementation", "API calls before and after a model step"),
        ("ChatGPT and Codex", "experience", "Chat and assistants", "bundle", "Chat app; a coding agent for repositories; connectors and MCP"),
    ]),
    ("Google", "Models plus a full cloud platform for building and running agents.", [
        ("Gemini and Gemma models", "model", "The models", "model", "Gemini API and Vertex AI; Gemma has open weights"),
        ("Vertex AI", "access", "Inference API", "bundle", "Model garden, tuning, endpoints, evaluation; Google Cloud identity"),
        ("TPUs", "compute", "Chips", "implementation", "Google Cloud; JAX and PyTorch"),
        ("Agent Development Kit and Agent Engine", "harness", "Control loop", "bundle", "Open framework plus managed runtime; MCP and A2A; any model"),
        ("Agent2Agent (A2A)", "harness", "Tools and protocols", "protocol", "Agent to agent, the way MCP is agent to tool"),
        ("BigQuery and Vertex AI Search", "data", "Knowledge and retrieval", "bundle", "SQL, APIs; a retrieval source for agents"),
        ("Model Armor", "security", "Runtime defence", "implementation", "Screens prompts and answers for attacks and leaks"),
        ("Gemini app, NotebookLM, Workspace AI", "experience", "Chat and assistants", "bundle", "Google Workspace data"),
    ]),
    ("Microsoft", "Reaches users through Microsoft 365 and developers through Azure.", [
        ("Azure OpenAI and Foundry models", "model", "The models", "model", "OpenAI models plus a catalog of others, under Azure terms"),
        ("Microsoft Foundry", "access", "Inference API", "bundle", "Models, agents, evaluation and safety; Azure identity and networking"),
        ("Foundry Agent Service and Agent Framework", "harness", "Control loop", "bundle", ".NET and Python; MCP and A2A"),
        ("Azure AI Search", "data", "Knowledge and retrieval", "implementation", "Vector and keyword index for retrieval"),
        ("Azure API Management", "access", "Gateway", "implementation", "AI gateway policies in front of model calls"),
        ("Azure AI Content Safety and Prompt Shields", "security", "Runtime defence", "implementation", "Call before and after a model step"),
        ("Purview", "security", "Data protection", "bundle", "Data classification and policy across Microsoft data"),
        ("Microsoft 365 Copilot and Copilot Studio", "experience", "Copilots in apps", "bundle", "Microsoft Graph, connectors, MCP"),
        ("GitHub Copilot", "experience", "Coding agents", "bundle", "GitHub, IDEs, MCP"),
    ]),
    ("Amazon (AWS)", "A neutral shelf: many vendors' models behind one service, plus agent runtime pieces.", [
        ("Amazon Bedrock", "access", "Inference API", "bundle", "One API to Anthropic, Meta, Amazon, Mistral and other models; AWS identity"),
        ("Amazon Nova", "model", "The models", "model", "Through Bedrock"),
        ("Trainium and Inferentia", "compute", "Chips", "implementation", "AWS's own AI chips; SageMaker and Bedrock"),
        ("Bedrock Knowledge Bases", "data", "Knowledge and retrieval", "bundle", "Managed retrieval over documents; Bedrock agents or your code"),
        ("Bedrock Guardrails", "harness", "Guardrails and policy", "implementation", "Attach to Bedrock calls or call standalone"),
        ("Bedrock AgentCore", "harness", "Control loop", "bundle", "Runtime, memory, identity, gateway, observability for agents on any framework"),
        ("Strands Agents", "harness", "Control loop", "implementation", "Open-source agent SDK; Bedrock or other models; MCP"),
        ("SageMaker", "model", "Fine-tuning and alignment", "bundle", "Train, fine-tune and serve your own models"),
        ("Amazon Q and Kiro", "experience", "Coding agents", "bundle", "AWS accounts; MCP"),
    ]),
    ("Meta", "Open-weight models you can run anywhere. Models, not a managed platform.", [
        ("Llama models", "model", "The models", "model", "Run yourself, or via Bedrock, Azure, Vertex AI, Databricks"),
        ("Llama Guard and Llama Stack", "security", "Runtime defence", "implementation", "Safety classifier models; reference APIs; self-hosted"),
        ("PyTorch", "model", "Pre-training", "implementation", "The training and serving library under most open models"),
    ]),
    ("NVIDIA", "The hardware and serving layer under almost everyone above.", [
        ("GPUs and CUDA", "compute", "Chips", "implementation", "Every cloud above rents them"),
        ("NIM microservices", "compute", "Serving engine", "bundle", "Prebuilt containers serving models with an OpenAI-style API"),
        ("NeMo Guardrails", "security", "Runtime defence", "implementation", "Rules layer wrapped around your model calls"),
        ("Nemotron models", "model", "The models", "model", "Via NIM, Hugging Face and clouds"),
    ]),
    ("Databricks", "A data and AI platform: the data, models, agents and governance in one place.", [
        ("Lakehouse (Delta, Unity Catalog)", "data", "Lakehouse layers", "bundle", "Spark, SQL, Iceberg; governance across data and AI assets"),
        ("Mosaic AI (Model Serving, AI Gateway, Agent Framework)", "access", "Gateway", "bundle", "Hosted and external models; agents with MCP"),
        ("Vector Search", "data", "Knowledge and retrieval", "implementation", "Indexes over lakehouse tables"),
        ("Genie", "experience", "Conversational analytics", "bundle", "Ask your data in words, over a semantic layer"),
    ]),
    ("Snowflake", "A data cloud that brings models and agents to where the data already sits.", [
        ("Cortex AI (functions, Search, Analyst)", "data", "Knowledge and retrieval", "bundle", "SQL functions for models; search; text-to-SQL over a semantic model"),
        ("Snowflake governance and Horizon", "data", "Quality and governance", "bundle", "Access rules, lineage and classification on Snowflake data"),
    ]),
]

PLUGS = [
    ("Model Context Protocol (MCP)", "agent ↔ tool or data", "Supported by Anthropic, OpenAI, Google, Microsoft and AWS. The best first bet for anything that gives an agent a capability."),
    ("Agent2Agent (A2A)", "agent ↔ agent", "Led by Google with Microsoft and AWS support. Lets agents built on different stacks hand work over."),
    ("OpenAI-compatible API", "app ↔ model", "Copied by many hosts and open-model servers, so swapping the model behind a call is often a base-URL change. Test tool calls and streaming."),
    ("OpenTelemetry", "everything ↔ observability", "One trace format for model calls, tool calls and agent steps, so your logs stay yours whichever block you swap."),
    ("Cloud identity (IAM, Entra, Google IAM)", "who may call what", "Not portable. Expect one adapter per cloud."),
]

RECIPES = [
    ("A grounded Q&A agent", "A Claude model on Bedrock or Vertex AI  +  your documents in a search index (Azure AI Search, Bedrock Knowledge Bases, Vertex AI Search)  +  an MCP server for your internal tools  +  a guardrail layer  +  OpenTelemetry traces."),
    ("A coding or operations agent", "Claude Agent SDK or OpenAI Agents SDK  +  MCP servers for repo, tickets and cloud  +  skills for house rules  +  a permission layer you control."),
    ("Agents that must work across vendors", "ADK, Microsoft Agent Framework or Strands for each agent  +  A2A between them  +  one gateway in front of all model calls."),
    ("Ask-your-data on a lakehouse", "Databricks or Snowflake as the governed data layer  +  a semantic layer  +  Genie or Cortex Analyst  +  a model through the platform's gateway."),
    ("A private model on your own hardware", "Llama or Nemotron open weights  +  NIM or vLLM with an OpenAI-style API  +  the same MCP tools and guardrails as above."),
]
