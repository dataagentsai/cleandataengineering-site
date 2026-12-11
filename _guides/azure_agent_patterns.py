"""Agent patterns on Azure: every sensible way to build, host and run an agent, one table, one page per pattern.

    python3 _guides/azure_agent_patterns.py && python3 _site/nav.py

Writes learn/azure-agent-patterns/index.html (the table of patterns, with agent examples by shape) and
learn/azure-agent-patterns/<slug>/index.html for each pattern that has a page. Copies the site's <head>, top bar and
footer from mindset/index.html, like vertical_agents.py. To add a pattern page, give the pattern a slug in PATTERNS and
add a builder to PAGES. Facts checked on Microsoft Learn on 6 and 7 December 2026; recheck before relying on one.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "mindset" / "index.html").read_text()
BASE = "/learn/azure-agent-patterns/"
OUT = ROOT / "learn" / "azure-agent-patterns"
E = html.escape

CSS = """
  .ap-note { background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:16px 22px; margin:22px 0; }
  .ap-note p { margin:6px 0; }
  .ap-fig { border:var(--line); border-radius:var(--wob); padding:18px; margin:18px 0; background:#fff; }
  .ap-fig svg { width:100%; height:auto; display:block; }
  .ap-fig figcaption { font-size:14px; color:var(--muted); margin-top:8px; }
  .ap-table { overflow-x:auto; margin:10px 0 0; }
  .ap-table table { border-collapse:collapse; width:100%; font-size:15px; }
  .ap-table th, .ap-table td { border-bottom:1px solid var(--rule-firm); padding:9px 10px; text-align:left; vertical-align:top; }
  .ap-table th { background:var(--surface-2); font-weight:700; }
  .ap-table td small { display:block; color:var(--muted); margin-top:4px; }
  .ap-table tr.first td { background:var(--mint-wash); }
  .ap-badge { display:inline-block; font-size:12.5px; font-weight:700; padding:1px 10px; border:1.5px solid var(--ink); border-radius:14px; white-space:normal; line-height:1.3; }
  .ap-patterns table { font-size:13.5px; }
  .ap-patterns th, .ap-patterns td { padding:8px 7px; }
  .ap-patterns td.ap-loop { background:var(--peri-wash); min-width:170px; }
  .ap-yes { background:var(--mint-wash); } .ap-maybe { background:var(--butter-wash); } .ap-no { background:var(--rose-wash); }
  .ap-cols { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:16px; margin:14px 0; }
  .ap-box { border:var(--line); border-radius:var(--wob); padding:16px 20px; background:#fff; }
  .ap-box h3 { font-size:24px; margin:0 0 6px; }
  .ap-box ul { margin:6px 0 0; padding-left:20px; }
  .ap-box li { margin:4px 0; font-size:15.5px; }
  .ap-use { background:var(--mint-wash); } .ap-avoid { background:var(--rose-wash); }
  .ap-steps { margin:10px 0; padding-left:22px; } .ap-steps li { margin:7px 0; }
  .ap-fine { font-size:14px; color:var(--muted); }
  .ap-chip { display:inline-block; font-size:12.5px; font-weight:700; padding:0 8px; border:1.5px solid var(--ink); border-radius:6px; background:var(--peri-wash); margin-right:4px; }
"""

# ---------------------------------------------------------------- the patterns
# id, slug (None = no page yet), name, how it is built and who runs it, who owns the loop, how it reaches the model,
# where the model runs, Foundry safety checks that apply, evidence (yes = documented, maybe = possible / check, pre = preview)
PATTERNS = [
    (1, "managed-prompt-agent", "Managed prompt agent", "Configure it in Foundry. Foundry runs it.", "Microsoft", "Direct to Foundry", "Serverless in Foundry",
     "Agent guardrail (preview) and model guardrail", "yes", "Documented"),
    (2, "open-model-prompt-agent", "Prompt agent on an open-source model", "Configure it in Foundry. Foundry runs it.", "Microsoft", "As a connected model", "Managed compute",
     "None from Foundry. Your own checks", "yes", "Documented (connected model)"),
    (3, "gateway-prompt-agent", "Prompt agent behind your gateway", "Configure it in Foundry. Foundry runs it.", "Microsoft", "Through your gateway (connected model)", "A Foundry deployment behind the gateway",
     "No agent guardrail. Gateway policy, and the deployment's own model guardrail", "yes", "Documented"),
    (4, "outside-model-prompt-agent", "Prompt agent on an outside model", "Configure it in Foundry. Foundry runs it.", "Microsoft", "Through your gateway (connected model)", "Another provider",
     "None from Foundry. Gateway policy or your own checks", "yes", "Documented (bring your own model)"),
    (5, "hosted-code-agent", "Hosted code agent", "Your code, hosted by Foundry", "You, or your framework", "Direct to Foundry", "Serverless in Foundry",
     "Agent guardrail (preview) and model guardrail", "yes", "Documented"),
    (6, "hosted-agent-open-model", "Hosted code agent on an open-source model", "Your code, hosted by Foundry", "You, or your framework", "Direct to Foundry", "Managed compute",
     "Agent guardrail (preview) only", "maybe", "Possible"),
    (7, "hosted-agent-gateway", "Hosted code agent behind a gateway", "Your code, hosted by Foundry", "You, or your framework", "Through a gateway", "Serverless in Foundry",
     "Agent guardrail (preview), model guardrail, gateway policy", "maybe", "Possible: your code calls the gateway"),
    (8, "hosted-agent-outside-model", "Hosted code agent on an outside model", "Your code, hosted by Foundry", "You, or your framework", "Through a gateway", "Another provider",
     "Agent guardrail (preview) and gateway policy", "maybe", "Possible"),
    (9, "own-agent-calling-foundry", "Own agent calling Foundry", "Your code, hosted by you", "You, or your framework", "Direct to Foundry", "Serverless in Foundry",
     "Model guardrail only, plus your own checks", "yes", "Documented (Responses API)"),
    (10, "own-agent-open-model", "Own agent on an open-source model in Foundry", "Your code, hosted by you", "You, or your framework", "Direct to Foundry", "Managed compute",
     "None built-in. Your own checks", "yes", "Documented"),
    (11, "governed-own-agent", "Governed own agent, Foundry models", "Your code, hosted by you", "You, or your framework", "Through a gateway", "Serverless in Foundry",
     "Model guardrail, gateway policy, your own checks", "yes", "Documented pattern. Production target for our claims agent"),
    (12, "governed-own-agent-outside-model", "Governed own agent, outside model", "Your code, hosted by you", "You, or your framework", "Through a gateway", "Another provider",
     "Gateway policy and your own checks only", "yes", "Documented pattern. Our free-tier dev setup"),
    (13, "governed-own-agent-managed-compute", "Governed own agent, managed compute", "Your code, hosted by you", "You, or your framework", "Through a gateway", "Managed compute",
     "None built-in. Gateway policy and your own checks", "maybe", "Possible"),
    (14, "own-agent-own-gpus", "Own agent on your own GPUs", "Your code, hosted by you", "You, or your framework", "Through a gateway", "A model you host (for example vLLM on AKS)",
     "Gateway policy and your own checks only", "maybe", "Open-source option"),
    (15, "own-agent-direct-provider", "Own agent, direct to a provider", "Your code, hosted by you", "You, or your framework", "Direct to the provider", "Another provider",
     "Your own checks only", "yes", "Local development"),
    (16, "azure-local-agent", "Agent with the model on Azure Local", "Your code, or a local agent service (preview)", "You, or Microsoft on your cluster", "To the model endpoint on your cluster", "Your Azure Local clusters (preview)",
     "Foundry Local guardrails (preview), plus your own checks", "pre", "Preview"),
]

# who writes the agent loop: the short answer is in PATTERNS, this is the one-line detail shown under it
_PROMPT_LOOP = "Foundry Agent Service runs it. You write only the instructions and choose the tools."
_HOSTED_LOOP = ("Your code in the container runs it, usually through a framework such as Microsoft Agent Framework or LangGraph. "
                "Foundry only hosts the container.")
_OWN_LOOP = "Your code runs it where you host it, by hand or through a framework such as Microsoft Agent Framework or LangGraph."
LOOP = {1: _PROMPT_LOOP, 2: _PROMPT_LOOP, 3: _PROMPT_LOOP, 4: _PROMPT_LOOP, 5: _HOSTED_LOOP, 6: _HOSTED_LOOP, 7: _HOSTED_LOOP,
        8: _HOSTED_LOOP,
        9: "Your code runs it, in your own process. Only Foundry's built-in tools, such as web search, run inside a single model call.",
        10: _OWN_LOOP, 11: _OWN_LOOP, 12: _OWN_LOOP, 13: _OWN_LOOP, 14: _OWN_LOOP, 15: _OWN_LOOP,
        16: "Your own code, or the Agent Service in Agents and Tools with Foundry Local (preview), which Microsoft ships and you run on your cluster."}

CHOICES = [
    ("1 · How the agent is built and who runs it",
     [("Configure it in Foundry", "You write no code. You set instructions, a model and tools. Foundry runs the agent. Foundry's name: prompt agent."),
      ("Your code, hosted by Foundry", "You write the agent in a container. Foundry runs the container. Foundry's name: hosted agent."),
      ("Your code, hosted by you", "You write and run the agent, for example on Azure Container Apps. Foundry supplies models and tools through the Responses API.")]),
    ("2 · How the agent reaches the model",
     [("Direct to Foundry", "It calls the Foundry project endpoint."),
      ("Through a gateway", "It calls an AI gateway, which forwards the call."),
      ("As a connected model", "A prompt agent only. You add the model to the project as a connection, either behind a gateway or from a deployment such as managed compute."),
      ("Direct to the provider", "Code you run calls another provider's own endpoint.")]),
    ("3 · Where the model runs",
     [("Serverless in Foundry", "Microsoft hosts it. You pay per token or for reserved capacity."),
      ("Managed compute", "Open-source or custom models on GPUs Foundry manages. You pay per hour per GPU."),
      ("Another provider, or a model you host", "Outside Foundry."),
      ("Your Azure Local clusters", "Preview. You own and run the hardware.")]),
]

# shape, example agents, pattern ids, why, switch when
SHAPES = [
    ("A1", "Single-turn transform", "Summarise a claim note. Classify an inbound email.", "1",
     "There are no tools and no loop, so there is little to host. Saved instructions and versions are enough.",
     "If it runs over thousands of items, call the model from your own pipeline (pattern 9) and use a batch deployment."),
    ("A2", "Structured extractor", "Pull fields from a repair estimate into JSON. Fill a form.", "9",
     "The output feeds code, so you want your own schema checks and retries around the call.",
     "For documents and images, use Azure Content Understanding or Document Intelligence first. They are services, not agents."),
    ("A3", "Grounded answerer", "Policy-wording Q&amp;A with citations. A handbook assistant for staff.", "1",
     "Retrieval is a built-in tool: Foundry IQ (Azure AI Search) or file search.",
     "If the model sits behind a gateway as a connected model, Foundry IQ knowledge bases are not supported (patterns 3 and 4)."),
    ("A4", "Conversational assistant", "Customer support chat. Guided intake. Tutoring.", "1",
     "Foundry keeps the conversation, versions and identity for you.",
     "Use pattern 5 if you need your own channel logic, webhooks or a framework."),
    ("A5", "Deterministic workflow", "Enrich 40,000 claim notes overnight. A document intake chain.", "9",
     "The control flow is your code. The model is one step in it.",
     "Use a batch deployment for the overnight runs to lower the cost."),
    ("A6", "Tool-using agent, low risk", "Read-only claim status lookup. An FAQ agent with one API.", "1",
     "The model chooses tools, but nothing it does changes a record or moves money.",
     "Move to pattern 5 or 11 when a tool call changes something."),
    ("A6", "Tool-using agent, high risk", "A first-notice-of-loss agent that registers claims and pays small payouts.", "11 (production), 12 (free dev)",
     "You need approval waits, rules between tool calls, caller-token tools, and step and cost limits. Only your own loop gives those.",
     "Pattern 1 is fine to prototype the same agent. See the detail page."),
    ("A6", "Tool-using agent, framework-based", "A support agent built with Microsoft Agent Framework or LangGraph.", "5",
     "Foundry hosts your framework code and gives it an endpoint, an identity and scaling.",
     "Use pattern 9 if you already run the agent elsewhere and only want Foundry's models."),
    ("A7", "Multi-agent system", "An intake agent hands suspicious claims to a fraud agent.", "5 or 11",
     "You control the supervisor, budgets and hand-offs. Agent-to-agent calls are supported.",
     "Pattern 1 can call another agent as a tool, but you cannot control the hand-off logic."),
    ("A8", "Artifact producer", "Code generation. Text-to-SQL. Infrastructure as code.", "5",
     "You need a sandbox with file and shell tools. A hosted agent can run a coding-agent SDK.",
     "For small tasks, the code interpreter tool in pattern 1 is enough."),
    ("A9", "Autonomous operator", "A scheduled remediation job. A background worker.", "5, or 1 with routines",
     "It runs unattended, so you need triggers and resilience. Hosted agents have background mode. Routines can run an existing agent on a schedule.",
     "If it moves money, use pattern 11 with your own approval and kill switch."),
    ("A10", "Classifier, router or judge", "A safety classifier. A model router. An LLM judge.", "9",
     "Its output steers other machinery, so you want a typed result and your own evaluation of it.",
     "For judging quality, Foundry's built-in evaluators already exist. You may not need to build one."),
]

RULES = [
    ("You only need instructions and standard tools", "1"),
    ("You need your own framework or custom protocol, but want Foundry to run it", "5"),
    ("You already run an agent elsewhere", "9"),
    ("Many apps or teams share models, with shared limits and logs", "3, 7 or 11"),
    ("The model must stay outside Foundry", "4, 8 or 12"),
    ("You need an open-source model that Foundry offers serverless", "1"),
    ("You need an open-source or custom model on dedicated GPUs", "2, 6, 10, 13 or 14"),
    ("An action moves money or changes a record, and a person must approve", "11 or 12"),
    ("The model must run on your own hardware", "16 (preview) or 14"),
]


def e(x):
    return E(x)


def pill(kind, text):
    return f'<span class="ap-badge ap-{kind}">{e(text)}</span>'


# ---------------------------------------------------------------- pictures
def tag(x, y, w, text):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="10" fill="#DFF3E4" stroke="#2E7D4F" stroke-width="1.3"/>'
            f'<text x="{x + w / 2}" y="{y + 14}" text-anchor="middle" font-size="12" font-weight="700" fill="#1F5C39">{text}</text>')


def svg_pattern1():
    def box(x, y, w, h, fill, title, lines, stroke="#1F1F1F"):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="var({fill})" stroke="{stroke}" stroke-width="1.5"/>'
        s += f'<text x="{x+14}" y="{y+26}" font-weight="700" font-size="15">{title}</text>'
        for i, ln in enumerate(lines):
            s += f'<text x="{x+14}" y="{y+48+i*19}" font-size="13.5" fill="#3D3D3D">{ln}</text>'
        return s

    def arrow(x1, y1, x2, y2):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="1.8" marker-end="url(#ah)"/>'

    def dot(cx, cy, txt):
        return (f'<circle cx="{cx}" cy="{cy}" r="13" fill="#FFD98A" stroke="#1F1F1F" stroke-width="1.3"/>'
                f'<text x="{cx}" y="{cy+4.5}" text-anchor="middle" font-size="11.5" font-weight="700">{txt}</text>')

    s = ('<svg viewBox="0 0 920 320" role="img" aria-label="A managed prompt agent: your app calls the Foundry project endpoint, '
         'Foundry runs the agent, and the agent calls a serverless model and tools, with guardrail checks at each step">'
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')
    s += box(15, 105, 170, 130, "--butter-wash", "Your app", ["or the portal playground", "Signed in with Entra ID"])
    s += '<rect x="215" y="15" width="690" height="290" rx="16" fill="var(--sky-wash)" stroke="#1F1F1F" stroke-width="1.8"/>'
    s += '<text x="235" y="42" font-weight="700" font-size="15">Foundry project (Microsoft runs it)</text>'
    s += box(240, 60, 250, 225, "--paper", "Prompt agent", ["Instructions", "A model to use", "Tools it may call", "", "Foundry also keeps:", "the conversation, versions,", "identity and traces"])
    s += box(620, 55, 265, 100, "--paper", "Model deployment", ["Serverless, Microsoft-hosted", "Global Standard or Data Zone"])
    s += box(620, 180, 265, 120, "--paper", "Tools", ["File search, web search, code", "interpreter, Foundry IQ, MCP,", "OpenAPI, Azure Functions"])
    s += arrow(185, 140, 240, 140) + arrow(240, 175, 185, 175)
    s += arrow(490, 100, 620, 100) + arrow(620, 130, 490, 130)
    s += arrow(490, 215, 620, 215) + arrow(620, 250, 490, 250)
    s += tag(25, 183, 150, "Runs where you host it") + tag(25, 208, 150, "Pay your host")
    s += tag(255, 228, 220, "Agent runs here, in Foundry") + tag(255, 254, 220, "No charge to run the agent")
    s += tag(635, 130, 235, "Pay Microsoft, per token") + tag(635, 275, 235, "Pay Microsoft, per use")
    s += dot(212, 140, "G1") + dot(212, 175, "G4") + dot(555, 100, "M") + dot(555, 215, "G2") + dot(555, 250, "G3")
    s += '</g></svg>'
    return s


# ---------------------------------------------------------------- the mind map
MIND = [
    ("How it is built", "--peri-wash", [("Configure in Foundry (prompt agent)", 1), ("Your code, hosted by Foundry", 0), ("Your code, hosted by you", 0)]),
    ("How it reaches the model", "--mint-wash", [("Direct to Foundry", 1), ("Through an AI gateway", 0), ("Connected model (prompt agents only)", 0), ("Direct to the provider", 0)]),
    ("Where the model runs", "--rose-wash", [("Serverless in Foundry", 1), ("Managed compute (open source)", 0), ("Another provider", 0), ("A model you host", 0), ("Azure Local (preview)", 0)]),
    ("Safety checks", "--butter-wash", [("Agent guardrail G1 to G4", 1), ("Model guardrail M", 1), ("Gateway policy W", 0), ("Egress control E", 0), ("Your own code C", 0)]),
    ("Tools", "--lilac-wash", [("Search, code interpreter, web", 1), ("MCP servers", 0), ("OpenAPI and Azure Functions", 0), ("Other agents (A2A)", 0), ("Your own functions", 0)]),
    ("Around every agent", "--sky-wash", [("Identity: Entra, roles", 0), ("Network: private endpoints", 0), ("Tracing: App Insights", 0), ("Evaluation, red teaming", 0), ("Quota and budget", 0)]),
]


def _wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def _lines(x, y, h, lines, size, bold=False):
    out = ""
    start = y + h / 2 - (len(lines) - 1) * size * 0.6 + size * 0.35
    for i, ln in enumerate(lines):
        out += (f'<text x="{x}" y="{start + i * size * 1.2:.1f}" text-anchor="middle" font-size="{size}"'
                f'{" font-weight=\"700\"" if bold else ""}>{E(ln)}</text>')
    return out


def mindmap_svg():
    W, bw, gap = 880, 136, 10
    s = (f'<svg viewBox="0 0 {W} 470" role="img" aria-label="Mind map of an agent on Azure: how it is built, how it reaches the model, '
         'where the model runs, safety checks, tools, and what surrounds every agent. The path of pattern 1 is outlined in green.">'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')
    cx = W / 2
    s += (f'<rect x="{cx-120}" y="8" width="240" height="56" rx="28" fill="var(--paper)" stroke="#1F1F1F" stroke-width="2"/>'
          f'<text x="{cx}" y="33" text-anchor="middle" font-size="18" font-weight="700">An agent on Azure</text>'
          f'<text x="{cx}" y="52" text-anchor="middle" font-size="12.5" fill="#555">its shape decides the pattern</text>')
    for i, (title, fill, leaves) in enumerate(MIND):
        x = 10 + i * (bw + gap)
        mid = x + bw / 2
        s += f'<path d="M{cx} 64 C{cx} 95 {mid} 85 {mid} 118" fill="none" stroke="#9A9A9A" stroke-width="2"/>'
        n = len(leaves)
        last_top = 190 + (n - 1) * 52
        s += f'<line x1="{mid}" y1="170" x2="{mid}" y2="{last_top}" stroke="#9A9A9A" stroke-width="2"/>'
        s += f'<rect x="{x}" y="118" width="{bw}" height="52" rx="14" fill="var({fill})" stroke="#1F1F1F" stroke-width="1.8"/>'
        s += _lines(mid, 118, 52, _wrap(title, 17), 13.5, True)
        for k, (label, hot) in enumerate(leaves):
            y = 190 + k * 52
            stroke, sw, f2 = ("#2E7D4F", 3, "var(--mint-wash)") if hot else ("#1F1F1F", 1.3, "var(--paper)")
            s += f'<rect x="{x}" y="{y}" width="{bw}" height="44" rx="10" fill="{f2}" stroke="{stroke}" stroke-width="{sw}"/>'
            s += _lines(mid, y, 44, _wrap(label, 19), 11.5)
    s += '</g></svg>'
    return s


# ---------------------------------------------------------------- main page
MS = "Microsoft"
SPLIT = "The model provider for tokens. Microsoft for the Azure parts"
PAY = {1: MS, 2: "Microsoft, per GPU hour", 3: "Microsoft. A non-Microsoft gateway is paid to its vendor", 4: SPLIT, 5: MS, 6: MS, 7: MS,
       8: SPLIT, 9: MS, 10: MS, 11: MS, 12: SPLIT, 13: MS, 14: "Microsoft, for GPUs on Azure",
       15: "The model provider, plus whoever hosts your code", 16: "Microsoft for Azure services. You also own the hardware"}


def table_patterns():
    rows = []
    for n, slug, name, built, loop, reach, model, safety, kind, status in PATTERNS:
        cls = ' class="first"' if n == 1 else ""
        if slug in PAGES:
            link = f'<a href="{BASE}{slug}/">{e(name)}</a><small><a href="{BASE}{slug}/">Read the details</a></small>'
        else:
            link = f'{e(name)}<small class="ap-fine">Page coming</small>'
        rows.append(f'<tr{cls}><td><b>{n}</b></td><td><b>{link}</b></td><td>{e(built)}</td>'
                    f'<td class="ap-loop"><b>{e(loop)}</b><small>{e(LOOP[n])}</small></td>'
                    f'<td>{e(reach)}</td><td>{e(model)}<small>Pay: {e(PAY[n])}</small></td><td>{e(safety)}</td><td>{pill(kind, status)}</td></tr>')
    head = ("<tr><th>#</th><th>Pattern</th><th>Built and run by</th><th>Who writes the loop</th><th>Model call</th>"
            "<th>Model runs, and who you pay</th><th>Foundry safety checks</th><th>Evidence</th></tr>")
    return f'<div class="ap-table ap-patterns"><table><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>'


def table_choices():
    out = ""
    for title, items in CHOICES:
        lis = "".join(f"<li><b>{e(a)}.</b> {e(b)}</li>" for a, b in items)
        out += f'<div class="ap-box"><h3>{e(title)}</h3><ul>{lis}</ul></div>'
    return f'<div class="ap-cols">{out}</div>'


def table_shapes():
    rows = ""
    for sid, name, examples, pats, why, switch in SHAPES:
        first = pats.strip() == "1"
        cls = ' class="first"' if first else ""
        rows += (f"<tr{cls}><td><span class=\"ap-chip\">{sid}</span><b>{e(name)}</b></td><td>{examples}</td><td><b>Pattern {e(pats)}</b></td>"
                 f"<td>{e(why)}</td><td>{e(switch)}</td></tr>")
    head = "<tr><th>Shape</th><th>Example agents</th><th>Go for</th><th>Why</th><th>Switch when</th></tr>"
    return f'<div class="ap-table"><table><thead>{head}</thead><tbody>{rows}</tbody></table></div>'


def table_rules():
    rows = "".join(f"<tr><td>{e(a)}</td><td><b>Pattern {e(b)}</b></td></tr>" for a, b in RULES)
    return f'<div class="ap-table"><table><thead><tr><th>If you need this</th><th>Go to</th></tr></thead><tbody>{rows}</tbody></table></div>'


def claude_section():
    heads = ["Question", "A · Foundry, hosted on Azure", "B · Foundry, hosted on Anthropic", "C · Anthropic API, called from Azure", "D · Your gateway in front of A, B or C"]
    cost = [
        ("Who you pay", "Microsoft, on your Azure invoice. Anthropic is the seller", "Microsoft, on your Azure invoice. Anthropic is the seller", "Anthropic", "As for the route behind it, plus the gateway"),
        ("Token price", "Anthropic's standard rates", "Anthropic's standard rates", "Anthropic's standard rates", "The same, plus the gateway's own charge"),
        ("Keeping processing in the US", "Data Zone Standard (US), 1.1 times the price", "Not offered", "US-only inference option, 1.1 times the price", "As for the route behind it"),
        ("Counts towards an Azure spend commitment", "Yes", "Yes", "No", "Only the Azure parts"),
        ("Which subscriptions can buy", "Not free trial, student, credit-based or CSP, among others", "Same as A", "No Azure subscription needed", "As for the route behind it"),
        ("Seeing the cost", "Azure Cost Management", "Azure Cost Management", "Anthropic's console", "Gateway logs can split it by team"),
    ]
    sec = [
        ("Where prompts are processed", "On Azure", "On Anthropic's servers, possibly outside your region", "On Anthropic's service", "As for the route behind it"),
        ("Who processes the data", "Anthropic", "Anthropic", "Anthropic", "Anthropic, and whoever runs the gateway"),
        ("Sign-in", "Microsoft Entra ID or a key", "Microsoft Entra ID or a key", "An Anthropic key, or workload identity federation", "Your gateway decides. It can keep the provider key away from apps"),
        ("Private network", "The Foundry resource can sit in an Azure virtual network", "Same, but processing still happens outside Azure", "Not an Azure resource, so Azure private endpoints do not cover it", "The way into the gateway can be private. The way out depends on the route"),
        ("Content filtering", "No built-in Foundry filter. Anthropic's safeguards apply", "Same as A", "Anthropic's safeguards", "You can add checks here. Confirm they handle Claude's message format"),
        ("Zero data retention", "Not stated for Foundry", "Not stated for Foundry", "Available on request for eligible organisations and models", "Check the route behind it, and what the gateway logs"),
    ]
    build = [
        ("Models", "A shorter list, including Opus 5.5, Sonnet 5.5 and Haiku 5.5", "A longer list, including Fable", "All current models, subject to your access", "As for the route behind it"),
        ("API features", "Core set. No Files, Skills or code execution", "More features, including Files and Skills", "The widest set", "Only what the gateway passes through"),
        ("Support", "Microsoft Support", "Microsoft Support", "Anthropic", "Plus whoever runs the gateway"),
        ("Service level agreement", "From Anthropic", "From Anthropic", "From Anthropic's terms", "Add the gateway's own"),
        ("Verdict", "Start here for an Azure client", "Only for a model or feature A lacks, after the client accepts data leaving Azure", "For the newest features, or where Foundry cannot be bought", "Add when several teams share limits, keys and logs"),
    ]
    models = [("Claude Haiku 5.5", 0.10, 0.50), ("Claude Sonnet 5.5", 2.00, 10.00), ("Claude Opus 5.5", 4.00, 20.00)]
    tin, tout = 10000 * 4 * 3500 / 1e6, 10000 * 4 * 400 / 1e6      # millions of tokens a month
    money = [(n, f"${a:.2f} in, ${b:.2f} out", f"${tin * a + tout * b:,.0f}", f"${(tin * a + tout * b) * 1.1:,.0f}") for n, a, b in models]
    return f"""<section id="claude"><p class="eyebrow">One model, several routes</p><h2>Reaching Claude from Azure, compared</h2>
<p>An agent running on Azure can reach Claude in four ways. A, B and C are three places that serve the model. D is a gateway that you can put in front of any of them.</p>
<h3>Cost</h3>
{table(heads, cost)}
<h3>What 10,000 conversations a month cost in tokens</h3>
{table(["Model", "Price per million tokens", "Routes A, B and C", "US-only on A or C"], money)}
<p class="ap-fine">A conversation is 4 turns, each with about 3,500 input and 400 output tokens, with no prompt caching. Haiku 5.5 rates are for prompts up to 100,000 tokens. Tools, hosting, logs, the gateway, tax and discounts are extra.</p>
<h3>Security and data</h3>
{table(heads, sec)}
<h3>Building and running</h3>
{table(heads, build)}
<p class="ap-fine">Which patterns these are: A and B are patterns 5, 9 and 11. C is patterns 8, 12 and 15. A prompt agent reaching Claude through a gateway is pattern 3 or 4. Verdicts and the notes on gateways are design advice. Checked on 7 December 2026:
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison">Foundry hosting options</a>,
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models">Claude models in Foundry</a>,
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models-billing">Claude billing in Foundry</a>,
<a href="https://platform.claude.com/docs/en/about-claude/pricing">Anthropic pricing</a>,
<a href="https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry">Claude in Microsoft Foundry</a>,
<a href="https://platform.claude.com/docs/en/manage-claude/api-and-data-retention">API data retention</a>.
Prices and features change.</p></section>"""


def main_page():
    title = "Agent patterns on Azure: how to build, host and run an agent"
    desc = "Sixteen ways to build, host and run an AI agent on Azure in one table, with agent examples by shape and which pattern to pick for each."
    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">AI Engineering · agent patterns on Azure</p><h1>Agent patterns on Azure</h1>
<p class="thesis">There is no single way to build and run an agent on Azure. There are <em>three separate choices</em>: how the agent is built and who runs it, how it reaches the model, and where the model runs. They combine into <b>sixteen sensible patterns</b>. This page lists them all. <b>Start at pattern 1.</b> Move to another only when a real need forces you.</p></div>

<div class="ap-note"><p><b>How to use this page.</b> Read the three choices. Find your agent's shape in the examples table. It names the pattern to go for. Then open that pattern's page for when to use it, when not to, and its limits.</p>
<p>Choosing how to reach Claude? See <a href="#claude">the four routes compared on cost and security</a>.</p>
<p>Every pattern has its own page. Patterns 1 and 2 go deepest, with full cost models.</p></div>

<section><p class="eyebrow">The map</p><h2>Everything on one picture</h2>
<figure class="ap-fig">{mindmap_svg()}<figcaption>Six branches. Pick one option from each of the first three to get a pattern. The last three are what you add around it. <b>Green outline = the path of pattern 1</b>, the simplest pattern.</figcaption></figure></section>

<section><p class="eyebrow">The three choices</p><h2>What you choose, in plain words</h2>
{table_choices()}</section>

<section><p class="eyebrow">All the patterns</p><h2>The sixteen patterns</h2>
<p>Out of 48 raw combinations, five rules leave sixteen that make sense. A prompt agent can reach a gateway only as a connected model. A connected model works with prompt agents only. A prompt agent also reaches a managed compute model as a connected model, even though that model is inside Foundry. Direct to Foundry reaches only models in Foundry. A model outside Foundry needs a gateway, a connected model, or a direct call from code you run. Azure Local is preview.</p>
<div class="ap-note"><p><b>What "the loop" is, and why it matters who writes it.</b> Every agent runs the same cycle. Some code sends the conversation to the model, reads the tool calls the model asks for, runs those tools, sends the results back, and decides when to stop. That code is the agent loop. Whoever writes it decides what can happen between two steps. If Microsoft runs it (patterns 1 to 4), you get the least to build, but you cannot add your own rules, approval waits, step limits or cost limits between tool calls, and you can only hook in where Foundry offers a hook, such as its guardrails and tracing. If your code runs it, by hand or through a framework such as Microsoft Agent Framework or LangGraph (patterns 5 to 15), you can add any check, wait or limit you need, and you can move the agent to another host more easily. The price is that you build, test and debug that code yourself. When something goes wrong, the owner of the loop is who you debug: Foundry's traces, or your own code. The column below gives the answer for each pattern.</p></div>
{table_patterns()}
<p class="ap-fine">Evidence: <b>Documented</b> means Microsoft's docs describe it. <b>Possible</b> means nothing prevents it, but the docs do not spell it out. <b>Preview</b> means the feature is in preview.</p>
<p class="ap-fine">Not every place offers every model. <b>Claude is one exception on safety checks:</b> Foundry applies no built-in content filtering to Claude deployments, so where this table says "model guardrail", add your own content safety check for Claude.</p>
<p class="ap-fine"><b>Who you pay:</b> "Microsoft" means your Azure invoice. Claude bought through Foundry is also on that invoice, although Anthropic is the seller. Where your own code runs outside Azure, you pay that host.</p></section>

<section><p class="eyebrow">Settings inside a pattern</p><h2>What is not a new pattern</h2>
<p>These choices change cost, data location or where your container runs. They do not change the pattern. Treat them as a checklist inside the pattern you pick.</p>
<div class="ap-box"><ul>
<li><b>Deployment type:</b> Global Standard, Data Zone Standard, Standard, Provisioned or Batch.</li>
<li><b>Where your own code runs:</b> Container Apps, AKS, App Service, another cloud or on-premises.</li>
<li><b>How you develop it:</b> the portal, an SDK, REST or azd, or a framework such as Microsoft Agent Framework or LangGraph.</li>
<li><b>Model family and region:</b> OpenAI, Claude, open-source models, limited by what each deployment type offers.</li>
</ul></div></section>

<section id="shapes"><p class="eyebrow">Agent examples</p><h2>Which pattern for which agent</h2>
<p>Agents come in ten shapes, defined in the open <a href="https://dataagentsai.github.io/ai-harness-catalog/">AI Harness Catalog</a>. The shape says who owns the control flow and what the output touches. That is what decides the pattern. The first row of each shape shows the pattern to go for.</p>
{table_shapes()}</section>

<section><p class="eyebrow">Quick rules</p><h2>If you only remember one table</h2>
{table_rules()}</section>

{claude_section()}

<section><p class="eyebrow">Related pages</p><h2>Read next</h2>
<ul>{"".join(f'<li><a href="{BASE}{p[1]}/">Pattern {p[0]}: {e(p[2])}</a></li>' for p in PATTERNS)}
<li><a href="/learn/ai-gateways/">AI gateways: which one to use</a></li>
<li><a href="/learn/agent-guardrails/">Agent guardrails</a></li>
<li><a href="/learn/agent-frameworks/">Agent frameworks: when to use which</a></li>
<li><a href="/projects/claims-fnol-azure/">The claims first-notice-of-loss agent on Azure</a></li>
<li><a href="/certifications/azure-ai-engineer/Big-Picture/">AI-103 prep: the big picture</a></li></ul>
<p class="ap-fine">Checked against Microsoft Learn on 6 and 7 December 2026, and again on 11 December 2026 for the loop column and safety checks:
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-guardrails">Hosted agent content safety</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api">Build agents using the Responses API</a>,
<a href="https://learn.microsoft.com/azure/ai-gateway/overview">What is AI Gateway?</a>,
<a href="https://learn.microsoft.com/azure/azure-sovereign-clouds/private/foundry-local/overview">Foundry Local on Azure Local</a>,
<a href="https://learn.microsoft.com/azure/azure-arc/agents-tools-foundry-local/overview">Agents and Tools with Foundry Local</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/overview">Agents in Foundry</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents">Hosted agents</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents">Prompt agents</a>,
<a href="https://learn.microsoft.com/azure/foundry/concepts/deployments-overview">Deployment overview</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway">Bring your own model</a>,
<a href="https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview">Guardrails overview</a>.
Product names belong to their owners.</p></section>
</main>
"""
    return title, desc, body


# ---------------------------------------------------------------- pattern 1
def pattern1_page():
    title = "Pattern 1: Managed prompt agent on Azure"
    desc = "The simplest way to build an agent on Azure: configure a prompt agent in Foundry, call a serverless model directly. When to use it, when not to, and its limits."

    decisions = [
        ("How you develop it", "You configure it. You write instructions, pick a model and attach tools in the Foundry portal, an SDK, REST or azd. No agent code.", "Foundry Agent Service"),
        ("Programming language", "None for the agent. Your app and any tool servers use any language the SDK supports. Python is the usual choice.", "not applicable"),
        ("SDK or not", "Yes: the azure-ai-projects SDK with azure-identity. REST and azd also work.", "Foundry SDK"),
        ("Who writes the loop", "Microsoft. Foundry Agent Service runs it, and you write only the instructions and choose the tools. You cannot add steps between tool calls.", "Foundry Agent Service"),
        ("Where the agent runs", "Inside Foundry. Foundry scales it and keeps conversations, versions and identity.", "Foundry Agent Service"),
        ("Where the model runs", "Serverless in Foundry. Global Standard to start. Data Zone if data must stay in a region group.", "Foundry Models"),
        ("How the agent reaches the model", "Directly, inside Foundry. You choose the model by name. No gateway.", "Foundry"),
        ("Where tools run", "Search, code interpreter and web search run in Foundry. MCP servers, OpenAPI services and Azure Functions run where you put them, for example Container Apps.", "Foundry, Container Apps, Azure Functions"),
        ("How the agent reaches tools", "Through the tool's configuration. Sign-in can use the agent's identity, the project's identity, a key, or the caller's identity passed through.", "Entra ID, managed identity"),
        ("How users reach the agent", "Through your own app, which calls the Foundry project endpoint. Or publish the agent to Teams or Microsoft Copilot.", "Container Apps or App Service, Entra ID"),
        ("Who may do what", "Foundry User builds. Agent Consumer only calls the agent, and can be limited to one agent.", "Azure RBAC"),
        ("Safety checks", "The agent guardrail and the model guardrail. See the table below.", "Foundry guardrails (Content Safety)"),
        ("Watching it", "Traces and metrics in Application Insights. Evaluations score quality. Continuous evaluation samples live traffic.", "Application Insights, Foundry evaluation"),
        ("What you pay", "Model calls plus tool use. No container or compute bill.", "Azure meters"),
    ]
    dtab = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in decisions)

    guard = [
        ("Harmful content and prompt attacks on the input", "G1: guardrail on the agent, user input", "Build, then Guardrails, then create one and assign it to the agent. Guided set-up (preview) also works. Agent guardrails as a whole are still preview."),
        ("What the agent sends to a tool, and what comes back", "G2 and G3 (preview)", "Same guardrail. They work only for tools that support moderation: Foundry IQ, Azure Functions, OpenAPI, SharePoint, Fabric, Bing and browser automation. MCP is not on that list."),
        ("The final answer", "G4: output", "Same guardrail."),
        ("Content going into and out of the model", "M: guardrail on the model deployment", "Assigned to the deployment. The default, Microsoft.DefaultV2, is already there. An agent's own guardrail replaces it for that agent."),
        ("Hidden instructions in documents", "Document attack detection", "Off by default. Turn it on in the guardrail."),
        ("Money limits, who may be paid", "Your tool's code, not the instructions", "A prompt cannot enforce a limit. Enforce it in the service the tool calls."),
        ("Personal data such as national ID numbers", "Your app, before the agent", "Azure AI Language PII detection, or an open-source detector."),
        ("A person approving an action", "Outside the agent", "Logic Apps with Teams cards, or a workflow engine. The tool refuses until it is approved."),
        ("Quality", "After the turn", "Foundry evaluators and continuous evaluation score answers. They never block. Run the AI Red Teaming Agent before release."),
        ("Spend", "The platform", "Deployment quota and an Azure budget alert."),
    ]
    gtab = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in guard)

    lim = [
        ("Foundry owns the loop", "You cannot set a step budget, a no-progress check or a per-turn cost ceiling, and you cannot run your own rules between tool calls."),
        ("Supported tools only", "You can use the tools Foundry lists, such as search, code interpreter, MCP, OpenAPI and Azure Functions. Some are preview."),
        ("Tool-call safety checks are partial", "G2 and G3 are preview and cover only tools that support moderation. MCP is not on that list."),
        ("No durable wait for a person", "A tool call that needs approval cannot pause the agent for hours. The wait has to live outside it."),
        ("Instructions are not enforcement", "Anything the agent must never do has to be enforced in the tool's code, not asked for in the prompt."),
        ("A paid Foundry model", "The model is a Foundry deployment, billed per token. A free outside model means pattern 4, which loses Foundry's guardrails."),
        ("Claude", "Microsoft's Claude pages name Microsoft Agent Framework and the Claude Agent SDK as ways to build agents. They do not name prompt agents, so check before assuming it works."),
        ("Memory is preview", "Agent memory is a preview feature with its own limits. Check the current limits before relying on it."),
    ]
    ltab = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in lim)



    # ---- cost model (unit prices from the Azure retail price list, 7 Dec 2026, USD; see the table on the page)
    INR = 88                                   # rough rupees per US dollar
    IN_TOK, OUT_TOK, TURNS = 3500, 400, 4     # per turn: input tokens, output tokens; turns per conversation
    models = {"GPT-4.1 mini": (0.40, 1.60), "GPT-4.1": (2.00, 8.00)}   # dollars per million tokens, Global Standard
    sizes = [("Small", 1000), ("Medium", 10000), ("Large", 100000)]
    SEARCH_BASIC = 0.133 * 730                 # Azure AI Search Basic, Central India, 730 hours
    APP = {"Small": 2, "Medium": 4, "Large": 10}   # front-end Container App, scale to zero
    LOG_GB_PER_CONV = 0.00012                  # about 120 KB of traces per conversation
    LOG_PRICE = 2.30                           # dollars per GB ingested
    def money(x):
        if x < 1:
            return f"${x:.3f}"
        return f"${x:,.0f}" if x >= 100 else f"${x:,.2f}"
    def inr(x):
        v = x * INR
        return f"₹{v/100000:.1f} lakh" if v >= 100000 else f"₹{v:,.0f}"
    cost_rows = ""
    for mname, (pin, pout) in models.items():
        for sname, convs in sizes:
            tok = convs * TURNS * IN_TOK / 1e6 * pin + convs * TURNS * OUT_TOK / 1e6 * pout
            logs = convs * LOG_GB_PER_CONV * LOG_PRICE
            total = tok + SEARCH_BASIC + APP[sname] + logs
            cost_rows += (f"<tr><td><b>{e(mname)}</b><small>{e(sname)}: {convs:,} conversations a month</small></td>"
                          f"<td>{money(tok)}</td><td>{money(SEARCH_BASIC)}</td><td>{money(APP[sname])}</td><td>{money(logs)}</td>"
                          f"<td><b>{money(total)}</b><small>about {inr(total)}</small></td></tr>")
    per_conv = {m: TURNS * IN_TOK / 1e6 * a + TURNS * OUT_TOK / 1e6 * b for m, (a, b) in models.items()}
    proto = per_conv["GPT-4.1 mini"] * 1000 + APP["Small"] + 1000 * LOG_GB_PER_CONV * LOG_PRICE

    # example, shape, verdict (use / care / avoid), why, what to do
    examples = [
        ("Policy-wording assistant for staff", "A3", "use",
         "It only reads documents and answers. Retrieval is a built-in tool, and nothing it does changes a record.",
         "Attach Foundry IQ or file search. Turn on document attack detection."),
        ("IT or HR helpdesk chat", "A4", "use",
         "It holds a conversation and answers from a handbook. Foundry keeps the history, and you can publish it to Teams or Microsoft Copilot.",
         "Give the Teams app the Agent Consumer role only."),
        ("Data helper that analyses a spreadsheet", "A8 (small)", "use",
         "The code interpreter tool writes and runs Python in a sandbox that Foundry manages. You host nothing.",
         "Use it for small tasks. For larger code work, see the coding agent below."),
        ("Web research assistant", "A6 (read only)", "use",
         "The web search tool is built in, and the agent only reads. A wrong answer is annoying, not harmful.",
         "Tell users the answers come from the web. Check the tool's terms for your region."),
        ("Voice agent for simple questions", "A4 (voice)", "use",
         "A voice-based prompt agent lets Foundry run the voice orchestration, so you host nothing for it.",
         "You connect through Voice Live. Keep actions out of it."),
        ("Public product FAQ chat on a website", "A3 or A4", "care",
         "The agent is fine, but anyone on the internet can reach your page. Rate limits and personal-data scrubbing are not part of the agent.",
         "Put your own small web app in front. Add rate limits and scrub personal data there."),
        ("Meeting-room or leave booking assistant", "A6 (reversible write)", "care",
         "It changes a record, but the change is easy to undo and low in value. No approval wait is needed.",
         "Make the tool enforce who may book what. Do not rely on the instructions for permissions."),
        ("Claims first-notice-of-loss agent that pays", "A6 (high risk)", "avoid",
         "A payout above a limit must wait for a person, and the limit must be enforced by code. Foundry owns the loop, so you cannot add that wait or your own rules between tool calls.",
         "Prototype here. Build the real one as pattern 11 or 12."),
        ("Refund or bank transfer agent", "A6 (high risk)", "avoid",
         "It moves money. You need approvals, an audit trail you control, and limits that cannot be talked around.",
         "Pattern 11: your own loop behind a gateway, with the limit and approval in the service the tool calls."),
        ("Overnight job that enriches 40,000 notes", "A5", "avoid",
         "There is no conversation and no tool choice. A saved agent per note adds cost for nothing.",
         "Pattern 9: call the model from your own pipeline with a batch deployment, which is half the price."),
        ("Coding agent that edits a repository", "A8", "avoid",
         "It needs a sandbox with file and shell tools and long-running work. A prompt agent has neither.",
         "Pattern 5: host a coding-agent SDK as a hosted agent."),
        ("Agent that reacts to GitHub or payment webhooks", "A9", "avoid",
         "A webhook sends its own payload format. A prompt agent speaks the Responses protocol only.",
         "Pattern 5: a hosted agent with the Invocations protocol."),
        ("Supervisor agent that directs three specialist agents", "A7", "avoid",
         "You need control over hand-offs, budgets and stopping. A prompt agent can call another agent as a tool, but you cannot control the logic around it.",
         "Pattern 5 or 11, depending on how much control and governance you need."),
        ("Agent on a free outside model", "any", "avoid",
         "A free outside model means a connected model, and Foundry guardrails are not supported for it.",
         "Pattern 4 loses the guardrails, so use pattern 12 and add your own checks."),
    ]
    verdict = {"use": ("yes", "Use it"), "care": ("maybe", "Use it, with care"), "avoid": ("no", "Avoid it")}
    etab = "".join(
        f"<tr><td><b>{e(a)}</b><small>Shape {e(b)}</small></td><td>{pill(*verdict[c])}</td><td>{e(d)}</td><td>{e(f)}</td></tr>"
        for a, b, c, d, f in examples)

    nxt = [
        ("You need your own framework, protocol or loop controls, and Foundry should run it", "Pattern 5: hosted code agent"),
        ("The model must sit behind your gateway", "Pattern 3, or pattern 4 for an outside model. Foundry guardrails stop applying."),
        ("An action moves money and a person must approve", "Pattern 11 or 12: your own loop, with a gateway"),
        ("You already run the agent elsewhere", "Pattern 9: own agent calling Foundry"),
        ("You need an open-source or custom model on dedicated GPUs", "Pattern 2, or patterns 6 and 10"),
    ]
    ntab = "".join(f"<tr><td>{e(a)}</td><td><b>{e(b)}</b></td></tr>" for a, b in nxt)

    steps = ["Create a Foundry resource and a project. The project gives you an endpoint.",
             "Deploy a model as a serverless deployment. Global Standard is the usual start. Use Data Zone Standard if data must stay in a region group such as the EU.",
             "Create a prompt agent: a name, the model deployment, the instructions, and any tools.",
             "Give people roles. A builder needs Foundry User. An app that only calls the agent needs Agent Consumer.",
             "Create a guardrail if the default is not enough, and assign it to the agent. Turn on document attack detection if the agent reads documents.",
             "Connect Application Insights so you can see traces.",
             "Call the agent from your app with the project endpoint, signed in with Entra ID."]
    stl = "".join(f"<li>{e(s)}</li>" for s in steps)

    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">AI Engineering · <a href="{BASE}">agent patterns on Azure</a> · pattern 1</p><h1>Pattern 1: Managed prompt agent</h1>
<p class="thesis">You write <em>no agent code and run no servers</em>. You tell Foundry the instructions, the model and the tools, and Foundry runs the agent. Your app calls it directly. It is the simplest pattern, and the right place to start.</p></div>

<div class="ap-note"><p><b>In short.</b> Configure the agent in Foundry. It calls a serverless model directly. Foundry owns the loop. It suits agents that instructions and standard tools can handle. It does not suit an agent that moves money or needs your own control between steps.</p></div>

<section><p class="eyebrow">The picture</p><h2>How it fits together</h2>
<figure class="ap-fig">{svg_pattern1()}<figcaption>Your app calls the project endpoint. Foundry runs the agent. The agent calls a serverless model and tools. Amber markers show where a Foundry guardrail checks: <b>G1</b> user input, <b>G2</b> tool call, <b>G3</b> tool response, <b>G4</b> output, <b>M</b> the model deployment. Green tags show where things run and who you pay. If your app runs on Azure, your host is Microsoft. A tool you connect from another company is paid to that company.</figcaption></figure></section>

<section><p class="eyebrow">The decisions</p><h2>Every question, answered for this pattern</h2>
<div class="ap-table"><table><thead><tr><th>Question</th><th>Answer</th><th>Azure service</th></tr></thead><tbody>{dtab}</tbody></table></div></section>

<section><p class="eyebrow">How you build it</p><h2>Seven steps</h2><ol class="ap-steps">{stl}</ol></section>

<section><p class="eyebrow">When to use it, and when not</p><h2>Use it. Avoid it.</h2>
<div class="ap-cols">
<div class="ap-box ap-use"><h3>Use it when</h3><ul>
<li><b>A grounded answerer (shape A3):</b> a policy-wording assistant that answers from your documents with Foundry IQ or file search.</li>
<li><b>A conversational assistant (A4):</b> a staff helpdesk or a customer FAQ chat that holds a conversation.</li>
<li><b>A single-turn transform (A1):</b> summarising or classifying text, where a saved prompt and versions are enough.</li>
<li><b>A low-risk tool-using agent (A6):</b> a read-only lookup, such as claim status, through one API.</li>
<li><b>A prototype</b> of any agent, to test instructions and tools in an afternoon.</li>
<li>You want the least to run: no container, no compute bill, and built-in identity, versions, tracing and guardrails.</li></ul></div>
<div class="ap-box ap-avoid"><h3>Avoid it when</h3><ul>
<li>An action <b>moves money or changes a record</b> and a person must approve it. You need a durable wait and rules between tool calls.</li>
<li>You need <b>loop controls</b>: a step budget, a no-progress check or a per-turn cost ceiling.</li>
<li>The model must be <b>outside Foundry</b> and you still want Foundry guardrails. They do not apply to connected models.</li>
<li>You need your <b>own framework, a webhook or a custom protocol</b>. That is a hosted code agent.</li>
<li>The work is <b>long-running and unattended</b> and must survive restarts. Use a hosted agent.</li>
<li>You must stay on a <b>free model</b>. This pattern needs a paid Foundry deployment.</li></ul></div></div></section>

<section><p class="eyebrow">Limitations</p><h2>What this pattern cannot do</h2>
<div class="ap-table"><table><thead><tr><th>Limit</th><th>What it means</th></tr></thead><tbody>{ltab}</tbody></table></div></section>

<section><p class="eyebrow">Safety checks</p><h2>Where the guardrails sit and how to adopt them</h2>
<div class="ap-table"><table><thead><tr><th>Need</th><th>Where it sits</th><th>How to adopt it</th></tr></thead><tbody>{gtab}</tbody></table></div>
<p class="ap-fine">Azure provides the guardrail detectors and the built-in evaluators. You choose and assign them. You do not build them. The rows about money limits, personal data, approvals and the kill switch are design advice, not Microsoft statements.</p></section>

<section><p class="eyebrow">Two scenarios</p><h2>One that fits, one that does not</h2>
<div class="ap-cols">
<div class="ap-box ap-use"><h3>Fits: a policy-wording assistant</h3>
<p>Staff ask what a policy covers. The agent searches the policy documents and answers with citations. It takes no action and changes nothing.</p>
<ul><li>Shape A3, grounded answerer.</li><li>Instructions plus the Foundry IQ tool over an Azure AI Search index.</li>
<li>Default guardrail, with document attack detection turned on.</li><li>Agent Consumer role for the staff app. Tracing to Application Insights.</li></ul>
<p><b>Verdict:</b> use pattern 1. There is nothing here that needs your own loop.</p></div>
<div class="ap-box ap-avoid"><h3>Does not fit: a claims first-notice-of-loss agent</h3>
<p>A policyholder reports a loss. The agent registers the claim, answers status questions and pays small payouts. A bigger payout waits for a person.</p>
<ul><li><b>Works:</b> chat, registering a claim through a tool, status answers, the default guardrail.</li>
<li><b>Does not work:</b> a payout limit held only in the prompt, a durable wait for approval, rules between tool calls, a no-model-call answer for simple status, a per-turn cost ceiling.</li>
<li><b>Extra work:</b> the limit lives in the claims service, approval lives in a workflow outside the agent, and the status shortcut moves into your app.</li></ul>
<p><b>Verdict:</b> prototype on pattern 1. For production, use <a href="{BASE}">pattern 11 or 12</a>: your own loop behind a gateway. See <a href="/projects/claims-fnol-azure/">the claims agent on Azure</a>.</p></div></div></section>

<section><p class="eyebrow">More examples</p><h2>Fourteen agents, and what to do with each</h2>
<div class="ap-note"><p><b>Three questions decide most of it.</b></p>
<ol class="ap-steps"><li><b>Does the agent change anything?</b> If it only reads and answers, pattern 1 is usually enough.</li>
<li><b>Can instructions and Foundry's supported tools do the whole job?</b> If you need your own steps, rules or waits between tool calls, you need your own loop.</li>
<li><b>Must the model sit outside Foundry?</b> If yes, you lose Foundry's guardrails, so you add your own.</li></ol></div>
<div class="ap-table"><table><thead><tr><th>Example</th><th>Pattern 1?</th><th>Why</th><th>What to do</th></tr></thead><tbody>{etab}</tbody></table></div></section>

<section id="cost"><p class="eyebrow">Cost and total cost of ownership</p><h2>What pattern 1 costs to run and to own</h2>
<p>Pattern 1 has <b>no compute bill</b> for the agent itself. You pay for model tokens, the tools you use, and a small amount of hosting and logging around it. For a small agent, the people cost is often larger than the monthly bill, depending on your day rate.</p>

<div class="ap-note"><p><b>The example priced below:</b> the staff policy-wording assistant (shape A3). Foundry IQ over an Azure AI Search index, a small web app in front, traces in Application Insights. These numbers are estimates from stated assumptions, not a quote. Use the <a href="https://azure.microsoft.com/pricing/calculator/">Azure pricing calculator</a> with your own volumes.</p></div>

<h3>Assumptions</h3>
<div class="ap-box"><ul>
<li><b>One conversation</b> is {TURNS} turns. Each turn sends about {IN_TOK:,} input tokens (instructions, retrieved passages and history) and returns about {OUT_TOK} output tokens.</li>
<li><b>Model:</b> Global Standard deployment, no prompt caching. Data Zone costs about 10% more per token.</li>
<li><b>Search:</b> one Azure AI Search Basic service, running all month, Central India price.</li>
<li><b>Web app:</b> one small Container App that scales to zero.</li>
<li><b>Logging:</b> about 120 KB of traces per conversation, at $2.30 per GB.</li></ul></div>

<h3>Unit prices used</h3>
<div class="ap-table"><table><thead><tr><th>Item</th><th>Price</th><th>Notes</th></tr></thead><tbody>
<tr><td>GPT-4.1 mini, Global Standard</td><td>$0.40 in, $1.60 out per million tokens</td><td>Cached input is $0.10 per million. Data Zone is $0.44 and $1.76.</td></tr>
<tr><td>GPT-4.1, Global Standard</td><td>$2.00 in, $8.00 out per million tokens</td><td>Cached input is $0.50 per million. Data Zone is $2.20 and $8.80.</td></tr>
<tr><td>GPT-4o mini, Global Standard</td><td>$0.15 in, $0.60 out per million tokens</td><td>The cheapest of the three.</td></tr>
<tr><td>Azure AI Search, Basic</td><td>$0.133 per hour, about $97 a month</td><td>Free tier is $0 but small. Standard S1 is $0.444 per hour.</td></tr>
<tr><td>File search storage</td><td>$0.10 per GB per day, about $3 per GB a month</td><td>A cheaper alternative to AI Search for a small set of documents.</td></tr>
<tr><td>Code interpreter</td><td>$0.03 per session</td><td>Only if the agent uses it.</td></tr>
<tr><td>Agent memory (preview)</td><td>$0.275 per 1,000 events stored, $0.25 per 1,000 memories a month, $0.605 per 1,000 retrievals</td><td>Only if you turn memory on.</td></tr>
<tr><td>Container Apps, consumption</td><td>$0.000024 per vCPU-second, $0.000003 per GiB-second, $0.40 per million requests</td><td>A free monthly grant also applies. Check the pricing page.</td></tr>
<tr><td>Logs in Log Analytics or Application Insights</td><td>About $2.30 per GB ingested</td><td>Sampling lowers it.</td></tr>
<tr><td>Content Safety, if you call it yourself</td><td>$0.375 per 1,000 text records</td><td>The default guardrail on a Foundry deployment has no separate line on the price list I checked. Look at your invoice.</td></tr>
</tbody></table></div>
<p class="ap-fine">Source: the public Azure retail prices list, USD, checked on 7 December 2026. Prices change. Rupee figures use about ₹88 per dollar.</p>

<h3>Monthly run cost</h3>
<div class="ap-table"><table><thead><tr><th>Model and size</th><th>Model tokens</th><th>Search</th><th>Web app</th><th>Logs</th><th>Total a month</th></tr></thead><tbody>{cost_rows}</tbody></table></div>
<p>One conversation costs about <b>{money(per_conv["GPT-4.1 mini"])}</b> in tokens with GPT-4.1 mini, and about <b>{money(per_conv["GPT-4.1"])}</b> with GPT-4.1. For a prototype, use the Free search tier and the first row costs about <b>{money(proto)}</b> a month.</p>

<h3>What is not in those numbers</h3>
<div class="ap-table"><table><thead><tr><th>Cost</th><th>Estimate</th></tr></thead><tbody>
<tr><td><b>Building it</b></td><td>About 3 to 5 person-days: create the project and model, write the instructions, load and index the documents, build the front end, set roles and guardrails.</td></tr>
<tr><td><b>Testing and evaluation</b></td><td>About 2 person-days to write a set of test questions, plus judge-model tokens each time you run them. Continuous evaluation adds tokens on a sample of live traffic.</td></tr>
<tr><td><b>Running it</b></td><td>About half a person-day a month: review traces, update documents and instructions, handle model retirements.</td></tr>
<tr><td><b>Not covered</b></td><td>Tax, support plans, network add-ons such as private endpoints, and your engineers' day rate. Multiply the person-days by your own day rate.</td></tr>
</tbody></table></div>
<p class="ap-fine">The person-day figures are my estimates for a small agent, not Microsoft figures.</p>

<h3>What drives the cost</h3>
<ol class="ap-steps">
<li><b>Input tokens.</b> Retrieved passages and conversation history are most of every call. Fewer, shorter passages cut the bill the most.</li>
<li><b>Which model.</b> GPT-4.1 costs five times GPT-4.1 mini per token. Try the smaller model first and compare answers.</li>
<li><b>The search service.</b> A fixed monthly charge that does not fall when traffic is low. At small volumes it can be bigger than the tokens.</li>
<li><b>Long conversations.</b> History is sent again on every turn, so cost grows faster than the number of turns.</li>
<li><b>Logging.</b> Small at first, but it grows with traffic. Sample the traces.</li></ol>

<h3>How to lower it</h3>
<div class="ap-table"><table><thead><tr><th>Lever</th><th>What it does</th></tr></thead><tbody>
<tr><td>Prompt caching</td><td>Repeated input, such as long instructions, is billed at a quarter of the normal input price for GPT-4.1 and GPT-4.1 mini.</td></tr>
<tr><td>Model router</td><td>Sends simple questions to cheaper models and hard ones to stronger models.</td></tr>
<tr><td>Quota and budgets</td><td>A deployment's token quota caps throughput. An Azure budget alerts you. Cost controls (preview) can block requests when a budget is reached.</td></tr>
<tr><td>Cost view per agent</td><td>The Foundry portal shows cost by project, agent and model deployment (preview). Cost appears 8 to 24 hours after usage.</td></tr>
<tr><td>Batch deployment</td><td>Half price, but results take up to a day. It suits overnight jobs, not chat.</td></tr></tbody></table></div>

<h3>How it compares with the other patterns</h3>
<div class="ap-table"><table><thead><tr><th>Pattern</th><th>What is different about the cost</th></tr></thead><tbody>
<tr><td><b>1. Managed prompt agent</b></td><td>Tokens, tools and a little logging. No compute for the agent. The lowest build and run effort.</td></tr>
<tr><td><b>5. Hosted code agent</b></td><td>Adds a sandbox per session: $0.109 per vCPU-hour, plus $0.0118 an hour for memory (the price list does not say whether that is per GiB). One always-on session with 1 vCPU and 2 GiB is about $97 a month if memory is per GiB. A shorter idle timeout lowers it. Adds the cost of maintaining your code.</td></tr>
<tr><td><b>11 or 12. Governed own agent</b></td><td>Adds your own hosting, an API Management gateway, a database for state and approvals, and the most engineering time. Costs the most to build, and gives the most control.</td></tr></tbody></table></div>
<p class="ap-fine">Cost figures checked on the Azure retail price list on 7 December 2026, and <a href="https://learn.microsoft.com/azure/foundry/concepts/manage-costs">Cost and FinOps in Microsoft Foundry</a>. The comparison for patterns 11 and 12 is qualitative.</p></section>

<section><p class="eyebrow">When you outgrow it</p><h2>Where to go next</h2>
<div class="ap-table"><table><thead><tr><th>If you need this</th><th>Move to</th></tr></thead><tbody>{ntab}</tbody></table></div>
<p><a href="{BASE}">See all sixteen patterns</a>.</p></section>

<section><p class="eyebrow">Sources</p>
<p class="ap-fine">Checked against Microsoft Learn on 6 and 7 December 2026:
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents">What are prompt agents?</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/overview">Agents in Foundry</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/toolbox-overview">Toolbox in Foundry</a>,
<a href="https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview">Guardrails overview</a>,
<a href="https://learn.microsoft.com/azure/foundry/guardrails/intervention-points">Intervention points</a>,
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types">Deployment types</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway">Bring your own model</a>,
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models">Claude models in Foundry</a>.
Features marked preview may change. Product names belong to their owners.</p></section>
</main>
"""
    return title, desc, body


# ---------------------------------------------------------------- pattern 2
def svg_pattern2():
    def box(x, y, w, h, fill, title, lines):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="var({fill})" stroke="#1F1F1F" stroke-width="1.5"/>'
        s += f'<text x="{x+14}" y="{y+26}" font-weight="700" font-size="15">{title}</text>'
        for i, ln in enumerate(lines):
            s += f'<text x="{x+14}" y="{y+48+i*19}" font-size="13.5" fill="#3D3D3D">{ln}</text>'
        return s

    def arrow(x1, y1, x2, y2):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="1.8" marker-end="url(#ah2)"/>'

    def dot(cx, cy, txt):
        return (f'<circle cx="{cx}" cy="{cy}" r="13" fill="#FFD98A" stroke="#1F1F1F" stroke-width="1.3"/>'
                f'<text x="{cx}" y="{cy+4.5}" text-anchor="middle" font-size="11.5" font-weight="700">{txt}</text>')

    s = ('<svg viewBox="0 0 920 320" role="img" aria-label="A prompt agent on an open-source model: your app does the safety checks and calls '
         'the Foundry agent. The agent reaches the model on managed compute through a connection, and calls tools.">'
         '<defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')
    s += box(15, 95, 175, 125, "--butter-wash", "Your app", ["Signed in with Entra ID", "Checks what goes in", "and what comes out"])
    s += '<rect x="215" y="15" width="690" height="290" rx="16" fill="var(--sky-wash)" stroke="#1F1F1F" stroke-width="1.8"/>'
    s += '<text x="235" y="42" font-weight="700" font-size="15">Foundry (Microsoft runs it)</text>'
    s += box(240, 60, 240, 225, "--paper", "Prompt agent", ["Instructions", "A connected model", "Tools it may call", "", "No Foundry guardrail", "on this agent"])
    s += box(615, 55, 270, 122, "--paper", "Managed compute", ["An open-source model on GPUs", "Billed per GPU hour", "No content filter"])
    s += box(615, 183, 270, 118, "--paper", "Tools", ["File search, code interpreter,", "web search, AI Search, MCP,", "OpenAPI, Azure Functions"])
    s += arrow(190, 140, 240, 140) + arrow(240, 175, 190, 175)
    s += arrow(480, 100, 615, 100) + arrow(615, 130, 480, 130)
    s += arrow(480, 220, 615, 220) + arrow(615, 255, 480, 255)
    s += '<text x="548" y="90" text-anchor="middle" font-size="12.5" font-weight="700">connection</text>'
    s += tag(25, 192, 155, "Pay your host")
    s += tag(250, 226, 220, "Agent runs here, in Foundry") + tag(250, 252, 220, "No charge to run the agent")
    s += tag(630, 150, 240, "Pay Microsoft, per GPU hour") + tag(630, 276, 240, "Pay Microsoft, per use")
    s += dot(212, 140, "C1") + dot(212, 175, "C2") + dot(548, 237, "T")
    s += '</g></svg>'
    return s


def table(head, rows):
    ths = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + f"<td><b>{e(r[0])}</b></td>" + "".join(f"<td>{e(c)}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="ap-table"><table><thead><tr>{ths}</tr></thead><tbody>{body}</tbody></table></div>'


def pattern2_page():
    title = "Pattern 2: Prompt agent on an open-source model"
    desc = "Run an Azure Foundry prompt agent on an open-source model on managed compute: how it connects, what you lose, the safety checks you must add, and what the GPUs cost."

    decisions = [
        ("How you develop it", "You configure it, as in pattern 1. No agent code.", "Foundry Agent Service"),
        ("Which models", "Models from the Hugging Face collection in the Foundry catalog, such as Qwen, NVIDIA Nemotron, and selected Meta and Mistral models. Gated models are not available.", "Foundry model catalog"),
        ("Where the model runs", "On GPUs that Foundry manages: A100, H100, H200 or MI300X. Global, or Data Zone for the US or EU.", "Foundry managed compute"),
        ("How the agent reaches the model", "As a connected model. You add the deployment as a connection, and the agent names it as connection-name/model-name.", "Foundry connections"),
        ("What the model must offer", "A chat completions interface. For an agent with tools it must also call tools well, so test that first.", "Deployment template"),
        ("Who writes the loop", "Microsoft. Foundry Agent Service runs it, as in pattern 1. You cannot add steps between tool calls.", "Foundry Agent Service"),
        ("Which tools work", "Function calling, code interpreter, file search, web search, Azure AI Search, MCP, OpenAPI, Azure Functions, browser automation and agent-to-agent.", "Foundry tools"),
        ("Safety checks", "None from Foundry. You add your own.", "Azure AI Content Safety, called by you"),
        ("What you pay", "GPU hours for as long as the deployment runs, plus tools, your app and logs. No charge per token for this model.", "Azure meters"),
    ]

    steps = [
        "Check you really need it. If the model you want is offered serverless in Foundry, use pattern 1.",
        "Request managed compute quota. It is counted in GPUs and is separate from virtual machine quota.",
        "In the model catalog, filter to Hugging Face and managed compute. Check the model's licence.",
        "Deploy it with one instance. Pick the deployment template and accelerator. It typically takes 10 to 15 minutes.",
        "Add the deployment to your project as a model connection, signed in with Microsoft Entra ID or a key.",
        "Create the prompt agent and choose the connected model. Test a plain question, then each tool.",
        "Add safety checks in your app, then run evaluations and red teaming.",
        "Set a budget alert, and delete test deployments when you finish. The meter runs until you do.",
    ]
    stl = "".join(f"<li>{e(x)}</li>" for x in steps)

    lost = [
        ("Foundry guardrails", "Not supported for connected models. Managed compute also has no content filter of its own."),
        ("Foundry IQ knowledge bases", "Not supported. The Azure AI Search tool still works, and so does file search."),
        ("Agent memory", "Not supported."),
        ("Agent optimisation and synthetic data generation", "Not supported."),
        ("Some tools", "Grounding with Bing, image generation and computer use are not supported with a connected model."),
        ("Paying only for what you use", "A quiet night costs the same as a busy day."),
    ]

    guard = [
        ("Harmful content and prompt attacks in the question", "C1: your app, before it calls the agent", "Azure AI Content Safety, including Prompt Shields. You call it and you decide what to block."),
        ("The answer", "C2: your app, before the user sees it", "Azure AI Content Safety. Streaming needs care, because text arrives before you have checked all of it."),
        ("What the agent sends to a tool, and what comes back", "T: the tool's own code", "Your app does not sit between the agent and its tools. Put the checks in the service or MCP server the tool calls."),
        ("Money limits and permissions", "T: the tool's own code", "A prompt cannot enforce a limit."),
        ("Personal data", "Your app, before the agent", "Azure AI Language PII detection, or an open-source detector."),
        ("Whether the model itself is safe enough", "Before release", "Microsoft does not test or evaluate Hugging Face models. Run your own evaluations and red teaming."),
        ("People calling the agent without your app", "Roles", "A direct caller skips C1 and C2. Give the right to call the agent to your app's identity only."),
    ]

    # ---- cost (Azure retail price list, 7 Dec 2026, USD, Global managed compute)
    INR, HOURS = 88, 730
    gpus = [("A100 80 GB", 3.95), ("H100 80 GB", 7.91), ("MI300X 192 GB", 7.91), ("H200 141 GB", 9.10)]
    per_conv = 4 * 3500 / 1e6 * 0.40 + 4 * 400 / 1e6 * 1.60      # GPT-4.1 mini, same conversation as pattern 1
    a100 = gpus[0][1] * HOURS

    def month(x):
        return f"${x:,.0f}, about ₹{x * INR / 100000:.1f} lakh"

    cost = [(n, f"${r:.2f}", month(r * HOURS), month(r * HOURS * 2), f"about {round(r * HOURS / per_conv, -3):,.0f}") for n, r in gpus]

    # example, verdict (use / care / avoid), why, what to do
    examples = [
        ("An assistant on your own fine-tuned or custom-weight model", "use", "Your model is not sold per token, and you still want Foundry to run the agent.", "Check the weights can be deployed on managed compute. Add your own safety checks."),
        ("A specialist open model for one language or domain", "use", "The serverless models do not do the job well, and your tests show the open model does.", "Keep the comparison results. Recheck when new serverless models arrive."),
        ("An internal document assistant with heavy, steady traffic", "care", "The GPU bill is flat, so heavy use can make it cheaper than tokens. That depends on how many requests one GPU serves.", "Load test first, then compare with a serverless model on your real volume."),
        ("A public chat on a website", "care", "There are no Foundry guardrails, and anyone can reach your page.", "Only with input and output checks, rate limits and red teaming in place."),
        ("A staff assistant with 1,000 conversations a month", "avoid", f"One A100 costs about ${a100:,.0f} a month. The same tokens on GPT-4.1 mini cost about ${per_conv * 1000:.0f}.", "Use pattern 1."),
        ("An open model that Foundry already sells serverless", "avoid", "You would pay for GPUs and lose guardrails for no gain.", "Use pattern 1 and pick that model, after checking which tools it supports."),
        ("A product that must use platform guardrails", "avoid", "Foundry guardrails cannot be attached.", "Use pattern 1."),
        ("An agent that moves money", "avoid", "Foundry owns the loop, and there are no platform checks.", "Pattern 13: your own governed agent with the model on managed compute."),
    ]
    verdict = {"use": ("yes", "Use it"), "care": ("maybe", "Use it, with care"), "avoid": ("no", "Avoid it")}
    etab = "".join(f"<tr><td><b>{e(a)}</b></td><td>{pill(*verdict[b])}</td><td>{e(c)}</td><td>{e(d)}</td></tr>" for a, b, c, d in examples)

    nxt = [
        ("The model you want is sold serverless in Foundry", "Pattern 1"),
        ("You need your own loop or framework, and Foundry should run it", "Pattern 6"),
        ("You already run the agent, and only need the model", "Pattern 10"),
        ("Several teams share the model, with limits and logs", "Pattern 13: your own agent behind a gateway"),
        ("You must control the GPUs and the serving software", "Pattern 14: your own GPUs"),
    ]

    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">AI Engineering · <a href="{BASE}">agent patterns on Azure</a> · pattern 2</p><h1>Pattern 2: Prompt agent on an open-source model</h1>
<p class="thesis">The agent is still <em>configuration, not code</em>. What changes is the model: an open-source model on GPUs that Foundry manages. That one change costs you the platform guardrails and turns a per-token bill into an hourly one.</p></div>

<div class="ap-note"><p><b>In short.</b> Deploy the model on managed compute, add it to your project as a connected model, and build the agent as usual. Choose this only when you need a model you cannot get serverless, and you are ready to build the safety checks yourself.</p>
<p><b>An open-source model does not always mean this pattern.</b> Foundry offers some open models without your own GPUs, such as Llama 3.3 70B and gpt-oss-120b. Using one of those is pattern 1.</p></div>

<section><p class="eyebrow">The picture</p><h2>How it fits together</h2>
<figure class="ap-fig">{svg_pattern2()}<figcaption>Your app calls the agent. The agent reaches the model through a connection. Amber markers are checks <b>you</b> build: <b>C1</b> on the way in, <b>C2</b> on the way out, <b>T</b> inside the tools. Green tags show where things run and who you pay. The open model has its own licence, and the GPU hours are paid to Microsoft.</figcaption></figure></section>

<section><p class="eyebrow">The decisions</p><h2>Every question, answered for this pattern</h2>
{table(["Question", "Answer", "Azure service"], decisions)}</section>

<section><p class="eyebrow">How you build it</p><h2>Eight steps</h2><ol class="ap-steps">{stl}</ol></section>

<section><p class="eyebrow">Compared with pattern 1</p><h2>What you give up</h2>
{table(["You lose", "What it means"], lost)}</section>

<section><p class="eyebrow">Safety checks</p><h2>What you have to build</h2>
{table(["Need", "Where it sits", "How to do it"], guard)}
<p class="ap-fine">Microsoft states that Foundry guardrails and content filtering do not apply here. Where to put your own checks is design advice.</p></section>

<section><p class="eyebrow">Examples</p><h2>Use it, or not</h2>
<div class="ap-table"><table><thead><tr><th>Example</th><th>Pattern 2?</th><th>Why</th><th>What to do</th></tr></thead><tbody>{etab}</tbody></table></div></section>

<section><p class="eyebrow">Two scenarios</p><h2>One that fits, one that does not</h2>
<div class="ap-cols">
<div class="ap-box ap-use"><h3>Fits: a plant-maintenance helper on a custom model</h3>
<p>A company has tuned an open model on its own maintenance language. Technicians ask it questions all day. It reads manuals and changes nothing.</p>
<ul><li>The model is not sold per token, so you serve it on GPUs.</li><li>File search or Azure AI Search holds the manuals.</li><li>A small web app does the content checks and is the only caller of the agent.</li></ul>
<p><b>Verdict:</b> pattern 2 fits.</p></div>
<div class="ap-box ap-avoid"><h3>Does not fit: a policy assistant, to save on tokens</h3>
<p>A small team wants the staff policy assistant from pattern 1 and picks an open model because it is free to download.</p>
<ul><li>The model is free. The GPU is not.</li><li>One A100 running all month is about ${a100:,.0f}.</li><li>Guardrails and Foundry IQ are lost as well.</li></ul>
<p><b>Verdict:</b> stay on <a href="{BASE}managed-prompt-agent/">pattern 1</a>.</p></div></div></section>

<section id="cost"><p class="eyebrow">Cost</p><h2>What the GPUs cost</h2>
<p>You pay for <b>accelerators per instance × instances × hours × the hourly rate</b>. The table assumes a model that fits on one accelerator. A larger model, or a longer context, can need two or more.</p>
{table(["Accelerator", "Per hour", "One instance, a month", "Two instances, a month", "GPT-4.1 mini conversations for the price of one instance"], cost)}
<p>The last column is the monthly traffic at which pattern 1 with GPT-4.1 mini would cost as much as one always-on instance. A conversation here is the same as on the pattern 1 page: 4 turns, each with about 3,500 input and 400 output tokens. <b>It says nothing about whether one GPU can serve that traffic.</b> Load test your own model to find out.</p>
<p class="ap-fine">Global managed compute, USD, 730 hours a month, from the public Azure retail price list on 7 December 2026. Data Zone costs more. Rupee figures use about ₹88 per dollar. Tools, your web app, logs, content checks and engineering time are extra. Prices change.</p>
<div class="ap-box"><ul>
<li><b>One instance is for testing.</b> Microsoft suggests two or more for production, which doubles the bill.</li>
<li><b>Delete what you are not using.</b> Deleting a deployment stops its billing.</li>
<li><b>More to own than pattern 1:</b> choosing and testing the model, sizing it, building the safety checks and handling upgrades.</li></ul></div></section>

<section><p class="eyebrow">When it is the wrong choice</p><h2>Where to go instead</h2>
{table(["If this is true", "Go to"], nxt)}
<p><a href="{BASE}">See all sixteen patterns</a>.</p></section>

<section><p class="eyebrow">Sources</p>
<p class="ap-fine">Checked against Microsoft Learn on 7 December 2026:
<a href="https://learn.microsoft.com/azure/foundry/concepts/managed-compute-overview">Managed compute</a>,
<a href="https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed">Deploy with managed compute</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models">Connect models to Agent Service</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway">Bring your own model</a>,
<a href="https://learn.microsoft.com/azure/foundry/foundry-models/how-to/hugging-face-models">Hugging Face models</a>,
<a href="https://learn.microsoft.com/azure/foundry/agents/concepts/limits-quotas-regions">Agent limits and supported models</a>.
This page is based on the documentation, not on a deployment of our own. At least one Microsoft page labels managed compute as preview and the main managed compute page does not, so check its status before using it in production. Product names belong to their owners.</p></section>
</main>
"""
    return title, desc, body


# ---------------------------------------------------------------- patterns 3 to 16: one renderer, content in azure_agent_patterns_pages.py
import azure_agent_patterns_pages as AP  # noqa: E402  (data only, lives next to this file)


def svg_flow(boxes, loop_box, label):
    """Boxes left to right with two-way arrows. The box where the loop runs gets a green outline and a tag."""
    n, W, gap = len(boxes), 920, 46
    bw = (W - 30 - gap * (n - 1)) / n
    mid = "ahf"  # one marker per page, so a fixed id is safe
    s = (f'<svg viewBox="0 0 {W} 230" role="img" aria-label="{E(label)}">'
         f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>'
         '<g font-family="DM Sans, Arial, sans-serif" fill="#1F1F1F">')
    for i, (title, lines, fill) in enumerate(boxes):
        x = 15 + i * (bw + gap)
        hot = i == loop_box
        stroke, sw = ("#2E7D4F", 3) if hot else ("#1F1F1F", 1.5)
        s += f'<rect x="{x:.0f}" y="30" width="{bw:.0f}" height="140" rx="12" fill="var({fill})" stroke="{stroke}" stroke-width="{sw}"/>'
        s += f'<text x="{x + 14:.0f}" y="58" font-weight="700" font-size="15">{E(title)}</text>'
        for k, ln in enumerate(lines):
            s += f'<text x="{x + 14:.0f}" y="{82 + k * 20}" font-size="13.5" fill="#3D3D3D">{E(ln)}</text>'
        if hot:
            s += tag(x + 8, 182, bw - 16, "The loop runs here")
        if i < n - 1:
            x2 = x + bw
            s += (f'<line x1="{x2 + 4:.0f}" y1="88" x2="{x2 + gap - 4:.0f}" y2="88" stroke="#555" stroke-width="1.8" marker-end="url(#{mid})"/>'
                  f'<line x1="{x2 + gap - 4:.0f}" y1="118" x2="{x2 + 4:.0f}" y2="118" stroke="#555" stroke-width="1.8" marker-end="url(#{mid})"/>')
    return s + '</g></svg>'


def boxes_html(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def scenario(kind, data):
    head, text, bullets, verdict = data
    lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
    return (f'<div class="ap-box ap-{kind}"><h3>{e(head)}</h3><p>{e(text)}</p><ul>{lis}</ul>'
            f'<p><b>Verdict:</b> {verdict}</p></div>')


def make_page(slug):
    d = AP.PAGES[slug]
    n = d["n"]
    row = next(p for p in PATTERNS if p[0] == n)
    stl = "".join(f"<li>{e(x)}</li>" for x in d["steps"])
    src = ",\n".join(f'<a href="{AP.L[k][1]}">{e(AP.L[k][0])}</a>' for k in d["sources"])
    caveat = f'<div class="ap-note"><p><b>Check before you build.</b> {e(d["caveat"])} Test it in your own subscription first.</p></div>' if d.get("caveat") else ""
    cost = "".join(f"<li>{e(x)}</li>" for x in d["cost"])
    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">AI Engineering · <a href="{BASE}">agent patterns on Azure</a> · pattern {n}</p><h1>{e(d["title"])}</h1>
<p class="thesis">{d["thesis"]}</p></div>

<div class="ap-note"><p><b>In short.</b> {e(d["short"])}</p>
<p><b>Who writes the loop:</b> {e(row[4])}. <b>Evidence:</b> {e(row[9])}.</p></div>
{caveat}
<section><p class="eyebrow">The picture</p><h2>How it fits together</h2>
<figure class="ap-fig">{svg_flow(d["boxes"], d["loop_box"], d["title"] + ": " + d["short"])}<figcaption>Arrows show requests and replies. The green outline marks where the agent loop runs.</figcaption></figure></section>

<section><p class="eyebrow">The agent loop</p><h2>Who writes the loop</h2>
<p>The loop is the code that calls the model, reads the tool calls it asks for, runs those tools, sends the results back, and decides when to stop. {e(d["loop"])}</p></section>

<section><p class="eyebrow">The decisions</p><h2>Every question, answered for this pattern</h2>
{table(["Question", "Answer", "Azure service"], d["decisions"])}</section>

<section><p class="eyebrow">How you build it</p><h2>The steps</h2><ol class="ap-steps">{stl}</ol></section>

<section><p class="eyebrow">When to use it, and when not</p><h2>Use it. Avoid it.</h2>
<div class="ap-cols">
<div class="ap-box ap-use"><h3>Use it when</h3>{boxes_html(d["use"])}</div>
<div class="ap-box ap-avoid"><h3>Avoid it when</h3>{boxes_html(d["avoid"])}</div></div></section>

<section><p class="eyebrow">Limitations</p><h2>What this pattern cannot do</h2>
{table(["Limit", "What it means"], d["limits"])}</section>

<section><p class="eyebrow">Safety checks</p><h2>Where the checks sit</h2>
{table(["Need", "Where it sits", "How to do it"], d["guard"])}
<p class="ap-fine">{e(d["guard_note"])}</p></section>

<section><p class="eyebrow">Two scenarios</p><h2>One that fits, one that does not</h2>
<div class="ap-cols">{scenario("use", d["fits"])}{scenario("avoid", d["notfit"])}</div></section>

<section id="cost"><p class="eyebrow">Cost</p><h2>What you pay for</h2>
<div class="ap-box"><ul>{cost}</ul></div>
<p class="ap-fine">Prices are from the public Azure retail price list where stated, and change. Engineering time is not included.</p></section>

<section><p class="eyebrow">When it is the wrong choice</p><h2>Where to go instead</h2>
{table(["If this is true", "Go to"], d["nxt"])}
<p><a href="{BASE}">See all sixteen patterns</a>.</p></section>

<section><p class="eyebrow">Sources</p>
<p class="ap-fine">Checked against Microsoft Learn on 11 December 2026:
{src}.
Features marked preview may change. Where a row says design advice, it is our advice, not a Microsoft statement. Product names belong to their owners.</p></section>
</main>
"""
    return d["title"], d["desc"], body


PAGES = {"managed-prompt-agent": pattern1_page, "open-model-prompt-agent": pattern2_page}
PAGES.update({slug: (lambda s=slug: make_page(s)) for slug in AP.PAGES})


# ---------------------------------------------------------------- writing
def write(path, url, title, desc, body):
    head_end = SRC.index("</style>")
    head = SRC[:head_end] + CSS + SRC[head_end:SRC.index("<main")]
    head = re.sub(r"<title>.*?</title>", f"<title>{E(title)} · Clean Data Engineering</title>", head, count=1)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*'):
        head = re.sub(pat, lambda m: m.group(1) + E(desc), head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title), head, count=1)
    head = head.replace("https://cleandataengineering.ai/mindset/", url)
    foot = SRC[SRC.index("<footer>"):]
    path.mkdir(parents=True, exist_ok=True)
    (path / "index.html").write_text(head + body + foot)
    print("wrote", (path / "index.html").relative_to(ROOT))


def main():
    write(OUT, f"https://cleandataengineering.ai{BASE}", *main_page())
    for slug, build in PAGES.items():
        write(OUT / slug, f"https://cleandataengineering.ai{BASE}{slug}/", *build())


if __name__ == "__main__":
    main()
