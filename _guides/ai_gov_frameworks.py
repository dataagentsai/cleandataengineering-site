"""NIST AI RMF, NIST AI 600-1, OWASP LLM Top 10, EU AI Act and ISO/IEC 42001 in plain words, with the
official PDFs on the page, plus the certifications. Writes /learn/ai-governance-frameworks/.

    python3 _guides/ai_gov_frameworks.py

The PDFs in learn/ai-governance-frameworks/pdfs/ are unchanged copies of the official files, kept
in the repo (this script does not download them). Sources, all checked 3 Dec 2026:
  nist-ai-100-1.pdf            https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf    (US government work)
  nist-ai-600-1.pdf            https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf    (US government work)
  owasp-llm-top10-2025.pdf     https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf  (CC BY-SA 4.0)
  eu-ai-act-2024-1689.pdf      Publications Office copy of OJ L 2024/1689 (reuse allowed with source, Decision 2011/833/EU)
ISO/IEC 42001 is a paid standard, so it is linked, never copied.
Article numbers, list items and counts in the summaries were checked against the PDF text.
Certification facts come from the bodies' pages and their guides; they change, so the page says so.
"""
import html
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
E = html.escape
BASE = "/learn/ai-governance-frameworks/"
OUT = ROOT / BASE.strip("/")
PDF = BASE + "pdfs/"

CSS = """<style>
  .crumbs { font-size:14px; color:var(--muted); margin-top:26px; }
  .strip { display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px; margin:20px 0; }
  .strip a { border:var(--line); border-radius:var(--wob); padding:10px 12px; text-decoration:none; color:var(--ink); background:var(--peri-wash); font-size:13.5px; line-height:1.4; }
  .strip a b { display:block; font-family:var(--hand); font-weight:400; font-size:20px; }
  section.s { margin-top:34px; padding-top:30px; }
  .tw { overflow-x:auto; margin:10px 0 18px; }
  .tw table { border-collapse:collapse; width:100%; font-size:15px; }
  .tw th, .tw td { border-bottom:1px solid var(--rule-firm); padding:8px 10px; text-align:left; vertical-align:top; }
  .tw th { background:var(--surface-2); }
  .note { background:var(--mint-wash); border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:18px 0; }
  .warn { background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:18px 0; }
  .note p, .warn p { margin:4px 0; }
  .minute { background:var(--peri-wash); border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:14px 0; font-size:16.5px; }
  .facts { font-size:14px; color:var(--muted); }
  details.pdf { border:var(--line); border-radius:var(--wob); margin:16px 0; background:#fff; }
  details.pdf > summary { cursor:pointer; padding:12px 18px; font-weight:700; }
  details.pdf iframe { width:100%; height:82vh; border:0; border-top:1px solid var(--rule-firm); display:block; }
  .btns a { display:inline-block; border:var(--line); border-radius:999px; background:var(--peri); color:var(--ink); font-weight:700; padding:6px 16px; text-decoration:none; margin:4px 8px 4px 0; font-size:14.5px; }
  .btns a.alt { background:#fff; }
  .tag { display:inline-block; font-size:12.5px; font-weight:700; border-radius:999px; padding:1px 9px; border:1px solid var(--rule-firm); white-space:nowrap; }
  .go { background:#dff3e4; } .no { background:#f9e0e0; } .maybe { background:#fdf1cf; }
</style>"""

GO, NO, MAYBE = '<span class="tag go">Pursue</span>', '<span class="tag no">Drop</span>', '<span class="tag maybe">Sometimes</span>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><tr>{th}</tr>{tr}</table></div>'


def sec(i, title, body):
    return f'<section class="s" id="{i}"><h2>{title}</h2>{body}</section>'


def pdf(file, label, pages, source, licence):
    return f"""<details class="pdf"><summary>Read the original here: {label} ({pages} pages)</summary>
<iframe src="{PDF}{file}#view=FitH" title="{E(label)}" loading="lazy"></iframe></details>
<p class="btns"><a href="{PDF}{file}" target="_blank" rel="noopener">Open the PDF in a new tab</a><a class="alt" href="{source}">Official source</a></p>
<p class="facts">{licence}</p>"""


def body():
    strip = "".join(f'<a href="#{i}"><b>{t}</b>{d}</a>' for i, t, d in [
        ("plan", "Reading plan", "order and time"),
        ("nist", "NIST AI RMF", "the vocabulary"),
        ("genai", "NIST AI 600-1", "generative AI risks"),
        ("owasp", "OWASP LLM Top 10", "how apps get attacked"),
        ("euact", "EU AI Act", "the law"),
        ("iso", "ISO/IEC 42001", "proving it, every year"),
        ("data", "Training data", "who must disclose it"),
        ("certs", "Certifications", "which, cost, format"),
        ("build", "Learn by building", "seven small projects")])
    return f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="/learn/ai-governance/">AI governance</a> › The frameworks, summarised</p>
<div class="hero" style="padding-top:20px">
<h1>AI governance frameworks, summarised</h1>
<p class="thesis">The five documents people mean when they say "AI governance and security": NIST AI RMF, its generative AI profile, the OWASP LLM Top 10, the EU AI Act and ISO/IEC 42001. Each gets a summary in plain words, what to read and what to skip, and the original PDF on the page. Then the certifications, and small projects to learn by doing.</p>
</div>
<div class="strip">{strip}</div>
""" + sec("plan", "The reading plan", """
<p>Each document answers a different question, so the order matters. Read the summary here first. Then open the PDF and read only the parts listed under "Read". After each one, apply it to a system you know, even a toy one. Filling in a real checklist teaches more than a second reading.</p>""" + table(
        ["Order", "Document", "The question it answers", "Kind", "Time"], [
            ["1", "NIST AI RMF 1.0 (AI 100-1)", "What words and steps does an AI risk programme use?", "Voluntary US framework, free", "1 day"],
            ["2", "NIST AI 600-1, the generative AI profile", "What new risks does generative AI bring?", "Voluntary, free", "1 day"],
            ["3", "OWASP Top 10 for LLM Applications 2025", "How do LLM apps get attacked, and how do I stop it?", "Community security list, free", "1 day, then practice"],
            ["4", "EU AI Act (Regulation (EU) 2024/1689)", "What does the law require, and from whom?", "Law, binding in the EU", "4 to 5 days"],
            ["5", "ISO/IEC 42001:2023", "How does an organisation prove all of this, every year?", "Certifiable standard, paid", "2 days with summaries"],
        ]) + """
<div class="note"><p><strong>How they fit together.</strong> NIST gives the shared words. OWASP lists what can go wrong in the software. The EU AI Act says what you must do by law. ISO 42001 asks you to prove, to an auditor, that a working process does all of it. None of them tells you how to test a model; that is what <a href="/learn/choose-an-llm/">your own test set</a> and the <a href="/projects/aac/">AI Assurance Catalog</a> are for.</p></div>""") + sec(
        "nist", "1 · NIST AI Risk Management Framework 1.0 (NIST AI 100-1)", """
<div class="minute"><strong>In one minute.</strong> A free US guide, published January 2023, for managing the risks of any AI system. It is voluntary and certifies nothing. Its value is a clear vocabulary and four functions that organise all the work. Most companies use it as the backbone of their AI policy, even outside the US.</div>
<h3>The four functions</h3>""" + table(
        ["Function", "In plain words", "Example of the work", "Categories"], [
            ["<strong>Govern</strong>", "Set up the people, rules and culture. It runs through all the others", "An AI policy, named owners, training, a way to report problems", "6"],
            ["<strong>Map</strong>", "Understand the system and its setting before judging risk", "What is it for, who uses it, who could be hurt, what data it uses", "5"],
            ["<strong>Measure</strong>", "Test and track the risks with methods and numbers", "Accuracy tests, bias checks, red-teaming, monitoring after launch", "4"],
            ["<strong>Manage</strong>", "Decide what to do about each risk, and keep watching", "Fix it, accept it, or don't launch; an incident plan; retiring a system", "4"],
        ]) + """
<h3>The seven qualities of trustworthy AI</h3>
<p>Valid and reliable · safe · secure and resilient · accountable and transparent · explainable and interpretable · privacy-enhanced · fair, with harmful bias managed. Valid and reliable is the base the others stand on, and accountable and transparent runs across all of them. The document says these qualities pull against each other; for example, more explanation can cost some privacy. Governance means making those trade-offs on purpose.</p>
<h3>What to read, what to skip</h3>
<p><strong>Read:</strong> section 1 on framing risk, section 3 on the seven qualities, and section 5, the core, with the tables of categories. <strong>Skim:</strong> sections 2 and 4, and appendices A to D. <strong>Add later:</strong> the online <a href="https://airc.nist.gov/airmf-resources/playbook/">AI RMF Playbook</a>, which gives suggested actions for every subcategory.</p>
""" + pdf("nist-ai-100-1.pdf", "NIST AI 100-1, AI RMF 1.0", 48, "https://doi.org/10.6028/NIST.AI.100-1",
          "A US government work, copied unchanged from nvlpubs.nist.gov.")) + sec(
        "genai", "2 · NIST AI 600-1: the Generative AI Profile", """
<div class="minute"><strong>In one minute.</strong> A companion to the AI RMF, published July 2024, for chatbots, image generators and other generative AI. It names 12 risks that are new or worse with generative AI, then lists suggested actions for each, sorted under Govern, Map, Measure and Manage. If you build with LLMs, this is the NIST document closest to your daily work.</div>
<h3>The 12 risks</h3>""" + table(
        ["#", "Risk", "In plain words"], [
            ["1", "CBRN information or capabilities", "Making it easier to get dangerous chemical, biological, radiological or nuclear know-how"],
            ["2", "Confabulation", "Confidently stated false content: NIST's word for hallucination"],
            ["3", "Dangerous, violent or hateful content", "Making it easy to produce content that incites or threatens"],
            ["4", "Data privacy", "Leaking or inferring personal data, including from training data"],
            ["5", "Environmental impacts", "The energy and water used to train and run models"],
            ["6", "Harmful bias or homogenisation", "Repeating unfair patterns, and everyone getting the same narrow answers"],
            ["7", "Human-AI configuration", "People trusting the system too much or too little, or treating it as human"],
            ["8", "Information integrity", "Cheap, convincing false or misleading content at scale"],
            ["9", "Information security", "Helping attackers, and new attacks on the AI itself, such as prompt injection"],
            ["10", "Intellectual property", "Producing copies of copyrighted or trademarked work"],
            ["11", "Obscene, degrading or abusive content", "Including synthetic sexual images made without consent"],
            ["12", "Value chain and component integration", "Third-party models, data and tools you cannot fully see or check"],
        ]) + """
<p><strong>Read:</strong> section 2, the 12 risks, in full. <strong>Then:</strong> the actions in section 3 are long tables; search them for the risks that apply to your system rather than reading straight through.</p>
""" + pdf("nist-ai-600-1.pdf", "NIST AI 600-1, Generative AI Profile", 64, "https://doi.org/10.6028/NIST.AI.600-1",
          "A US government work, copied unchanged from nvlpubs.nist.gov.")) + sec(
        "owasp", "3 · OWASP Top 10 for LLM Applications 2025", """
<div class="minute"><strong>In one minute.</strong> A free list from the OWASP GenAI Security Project of the ten most important weaknesses in apps built on LLMs. Each entry explains the weakness, gives examples and attack stories, and lists defences. It is the most hands-on of these documents: every item can be tested.</div>""" + table(
        ["#", "Weakness", "What goes wrong", "Main defence"], [
            ["LLM01", "Prompt injection", "Text from a user, a web page or a document changes what the model does", "Treat all outside text as untrusted; least privilege; check outputs; ask a person before risky actions"],
            ["LLM02", "Sensitive information disclosure", "The model reveals personal data, secrets or confidential content", "Keep secrets out of prompts and training data; filter outputs; control access"],
            ["LLM03", "Supply chain", "A poisoned or tampered model, dataset, plugin or library", "Use trusted sources, check signatures and hashes, keep an inventory of components"],
            ["LLM04", "Data and model poisoning", "Bad data planted in training, tuning or RAG documents changes behaviour", "Check where data comes from; test for odd behaviour; separate trusted and untrusted data"],
            ["LLM05", "Improper output handling", "Model output is passed into a browser, shell or SQL without checks", "Treat output like user input: validate, escape, use parameters"],
            ["LLM06", "Excessive agency", "An agent has more tools, permissions or freedom than the task needs", "Fewest tools, narrowest permissions, human approval for high-impact steps"],
            ["LLM07", "System prompt leakage", "The hidden instructions get revealed, along with any secrets in them", "Never put secrets or security rules only in the prompt; enforce them in code"],
            ["LLM08", "Vector and embedding weaknesses", "RAG stores leak across users, or get poisoned", "Access control on the vector store per user; check what is indexed"],
            ["LLM09", "Misinformation", "False but convincing answers that people act on", "Ground answers in sources, show citations, test for it, warn users"],
            ["LLM10", "Unbounded consumption", "Huge or endless requests run up cost or take the service down, or copy the model", "Rate limits, size limits, timeouts, budgets per user, monitoring"],
        ]) + """
<p><strong>Read:</strong> every entry's description and prevention list. <strong>Skim:</strong> the attack scenarios. <strong>Next:</strong> for agents, OWASP has since published a separate <a href="https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/">Top 10 for Agentic Applications (2026 edition)</a>; its first item is agent goal hijack.</p>
""" + pdf("owasp-llm-top10-2025.pdf", "OWASP Top 10 for LLM Applications 2025", 45, "https://genai.owasp.org/llm-top-10/",
          "© OWASP Foundation, licensed CC BY-SA 4.0, copied unchanged. About 11 MB, so it may take a moment to load.")) + sec(
        "euact", "4 · The EU AI Act (Regulation (EU) 2024/1689)", """
<div class="minute"><strong>In one minute.</strong> A law that applies to anyone who sells or uses AI in the EU, wherever the company is based. It sorts AI by risk. A few uses are banned. "High-risk" uses must meet strict requirements before they can be sold. Chatbots and generated content must be labelled. Everything else is left alone. Makers of general-purpose models, such as the big LLMs, have their own duties. It has 113 articles, 13 annexes and 180 recitals (the explanations at the front), but most readers need fewer than 25 articles.</div>
<h3>The four tiers</h3>""" + table(
        ["Tier", "Examples", "What the law says", "Where"], [
            ["<strong>Banned</strong>", "Social scoring; manipulation that causes harm; scraping faces from the internet for recognition databases; emotion recognition at work or school; most real-time face recognition by police in public", "Not allowed at all", "Article 5"],
            ["<strong>High-risk</strong>", "AI in the 8 areas of Annex III: biometrics; critical infrastructure; education; employment; access to essential services such as credit and benefits; law enforcement; migration and borders; justice and elections. Also AI that is a safety part of regulated products (Annex I)", "Strict requirements before sale, plus duties for users", "Article 6, Annexes I and III"],
            ["<strong>Transparency</strong>", "Chatbots; deepfakes; AI-generated text published to inform the public; emotion recognition", "Tell people they are dealing with AI; mark generated content", "Article 50"],
            ["<strong>Minimal</strong>", "Spam filters, game AI, most business tools", "No new duties (AI literacy still applies)", "-"],
        ]) + """
<h3>What a high-risk system needs</h3>""" + table(
        ["Article", "Requirement", "In plain words"], [
            ["9", "Risk management system", "Find, judge and reduce risks across the whole life of the system"],
            ["10", "Data and data governance", "Training and test data that is relevant, representative and checked for bias"],
            ["11", "Technical documentation", "A file describing the system, written before it is sold (Annex IV lists the contents)"],
            ["12", "Record-keeping", "Automatic logs, so events can be traced"],
            ["13", "Transparency to deployers", "Clear instructions: what it is for, how accurate it is, its limits"],
            ["14", "Human oversight", "People can understand, monitor, override and stop it"],
            ["15", "Accuracy, robustness and cybersecurity", "It performs as stated and resists errors and attacks"],
            ["17", "Quality management system", "A documented process for all of the above, kept up"],
            ["43, 47 to 49", "Conformity assessment, declaration, CE mark, registration", "Check it, declare it, mark it, register it in the EU database"],
            ["72, 73", "Post-market monitoring and serious incidents", "Keep watching after launch; report serious incidents"],
        ]) + """
<h3>Other articles to read</h3>
<ul>
<li><strong>Article 3:</strong> definitions. Learn "AI system", "provider" (who builds it or puts it on the market) and "deployer" (who uses it at work). Your duties depend on which one you are.</li>
<li><strong>Article 4:</strong> AI literacy for staff who work with AI.</li>
<li><strong>Article 26:</strong> duties of deployers of high-risk AI: use it as instructed, assign trained human overseers, keep logs, tell affected workers. <strong>Article 27:</strong> fundamental rights impact assessment for some deployers, such as public bodies and firms that score credit or price life and health insurance.</li>
<li><strong>Articles 51 to 55:</strong> general-purpose AI models. All of them must have technical documentation, a copyright policy and a public summary of training content (Article 53). Models with systemic risk, presumed above 10<sup>25</sup> training operations, must also run evaluations including adversarial testing, track and report serious incidents, and secure the model (Article 55). A voluntary Code of Practice explains how.</li>
<li><strong>Article 99:</strong> fines of up to €35 million or 7% of worldwide turnover for banned uses; €15 million or 3% for most other breaches; €7.5 million or 1% for misleading information to authorities.</li>
</ul>
<p><strong>Skip for now:</strong> the recitals (come back when an article is unclear), notified bodies (Articles 28 to 39), EU governance bodies (64 to 70) and amendments to other laws (102 to 110).</p>
<h3>Dates, after the 2026 amendment</h3>""" + table(
        ["When", "What applies"], [
            ["1 Aug 2024", "In force"],
            ["2 Feb 2025", "Banned uses (Article 5) and AI literacy (Article 4)"],
            ["2 Aug 2025", "General-purpose AI model duties; penalties; national authorities"],
            ["2 Aug 2026", "Transparency duties (Article 50) and most of the remaining rules"],
            ["2 Dec 2027", "High-risk systems in the Annex III areas (moved from 2 Aug 2026)"],
            ["2 Aug 2028", "High-risk AI inside regulated products, Annex I (moved from 2 Aug 2027)"],
        ]) + """
<div class="warn"><p><strong>The PDF below is the original 2024 text.</strong> The "Digital Omnibus on AI", Regulation (EU) 2026/1744, in force since 27 July 2026, moved the high-risk dates above, softened the AI literacy duty and added a ban on generating non-consensual intimate images and child sexual abuse material. For the current wording, read the consolidated version on <a href="https://eur-lex.europa.eu/eli/reg/2024/1689/oj">EUR-Lex</a>. The dates come from law-firm summaries of the amendment; check the Official Journal before relying on them for compliance.</p></div>
""" + pdf("eu-ai-act-2024-1689.pdf", "EU AI Act, Official Journal text of 12 July 2024", 144, "https://eur-lex.europa.eu/eli/reg/2024/1689/oj",
          "© European Union. Reuse is allowed with the source named (Commission Decision 2011/833/EU). Only the Official Journal version is authentic.")) + sec(
        "iso", "5 · ISO/IEC 42001:2023, the AI management system", """
<div class="minute"><strong>In one minute.</strong> An international standard, published December 2023, for running AI responsibly as a repeatable company process. It is built like ISO 27001 for security. An outside auditor can certify a company against it, and big buyers now ask suppliers for it. It checks that policies, roles, risk assessments, records and reviews exist and are kept up. It does not say how to test a model or what score is good enough.</div>
<h3>The clauses: what an auditor checks</h3>""" + table(
        ["Clause", "Name", "What it asks for"], [
            ["4", "Context of the organisation", "Your role (builder, user or both), who cares about your AI, and the scope of the system"],
            ["5", "Leadership", "Top management commitment, an AI policy, named roles and authority"],
            ["6", "Planning", "AI risk assessment and risk treatment, an AI system impact assessment, objectives, and the <strong>Statement of Applicability</strong>: which Annex A controls apply, and why"],
            ["7", "Support", "Resources, competence, awareness, communication, and documented information"],
            ["8", "Operation", "Actually running the risk and impact assessments and the controls you planned"],
            ["9", "Performance evaluation", "Monitoring and measurement, internal audit, management review"],
            ["10", "Improvement", "Fix problems, find their causes, keep getting better"],
        ]) + """
<h3>Annex A: 38 controls in 9 areas</h3>""" + table(
        ["Area", "About"], [
            ["A.2", "Policies related to AI"], ["A.3", "Internal organisation: roles, reporting concerns"],
            ["A.4", "Resources for AI systems: data, tools, computing, people"], ["A.5", "Assessing the impacts of AI systems on people and society"],
            ["A.6", "The AI system life cycle: requirements, design, testing, release, operation, monitoring"],
            ["A.7", "Data for AI systems: quality, provenance, preparation"], ["A.8", "Information for interested parties: documentation for users, incident communication"],
            ["A.9", "Use of AI systems: responsible use, intended use"], ["A.10", "Third-party and customer relationships: suppliers and customers"],
        ]) + """
<p>Annex B gives guidance for putting each control in place. Annexes C and D list typical objectives, risk sources and sectors. Related standards: ISO/IEC 23894 (AI risk management), ISO/IEC 42005 (AI impact assessment) and ISO/IEC 42006 (rules for the bodies that certify).</p>
<div class="warn"><p><strong>No PDF here.</strong> ISO/IEC 42001 is sold by ISO and national standards bodies, and copying it is not allowed. You can buy it from <a href="https://www.iso.org/standard/81230.html">iso.org</a>, and ISO's <a href="https://www.iso.org/obp/ui/en/#iso:std:iso-iec:42001:ed-1:v1:en">Online Browsing Platform</a> shows the opening sections free. For learning, the clause and Annex A outline above is enough; buy the text when you implement or audit it.</p></div>""") + sec(
        "data", "Across all five: where did the training data come from?", """
<div class="minute"><strong>In one minute.</strong> Every one of these documents asks you to know where an AI system's data came from and whether it can be trusted. This is called <strong>data provenance</strong>. Model makers disclose it only partly, and the model itself cannot tell you. You have to get it from the maker's documents, or choose a model whose data is published.</div>
<h3>Where it is written</h3>""" + table(
        ["Document", "Where", "What it asks"], [
            ["EU AI Act", "Article 53(1)(d)", "Every maker of a general-purpose model must \"draw up and make publicly available a sufficiently detailed summary about the content used for training\", using a template from the EU AI Office"],
            ["", "Article 53(1)(c)", "A policy to respect copyright, including website owners who opt out of text and data mining"],
            ["", "Article 10(2)(b)", "For high-risk systems, record \"data collection processes and the origin of data\", and for personal data, the purpose it was first collected for"],
            ["NIST AI 600-1", "Risks 4, 10 and 12, and many actions", "Track where data came from, its licence and how it was changed. The word \"provenance\" appears 67 times"],
            ["OWASP LLM Top 10", "LLM03 and LLM04", "A model or dataset whose origin you cannot check is a supply-chain and poisoning risk"],
            ["ISO/IEC 42001", "Annex A.7, data for AI systems", "Controls on getting data, its quality and its provenance, with records kept"],
        ]) + """
<h3>Do model makers make it transparent?</h3>""" + table(
        ["Kind of model", "Examples", "What you can see about the data"], [
            ["Closed", "GPT, Claude, Gemini", "General categories only: public web data, licensed data, synthetic data, and user data where allowed. The EU training-content summary adds the main sources, but not a full list of datasets"],
            ["Open weights", "Llama, Qwen, Mistral, Gemma", "You can download the model, but the data is usually still secret. Open weights do not mean open data"],
            ["Fully open", "OLMo (its Dolma dataset), Pythia (The Pile), BLOOM, SmolLM (FineWeb), Apertus", "The data, the code and the training recipe are all published, so you can check the data yourself"],
        ]) + """
<p>Stanford's <a href="https://crfm.stanford.edu/fmti/">Foundation Model Transparency Index</a> has found again and again that training data is the area big model makers disclose least. The usual reasons are competition and copyright lawsuits.</p>
<div class="warn"><p><strong>The model cannot tell you.</strong> Ask a model "what were you trained on?" and you get a guess, which may be invented. A model keeps no record of its sources. Our <a href="/learn/small-llm-from-scratch/">one-sentence model</a> has no idea that it learned from one sentence. Transparency comes from documents the maker writes, never from the model's own answers.</p></div>
<h3>How to trust a model whose data you cannot see</h3>
<ol>
<li><strong>Documents:</strong> the model card, the system card, and the EU training-content summary.</li>
<li><strong>Contract:</strong> some large providers promise to defend customers who are sued over copyright in the model's output. Read the conditions.</li>
<li><strong>Audits:</strong> an ISO/IEC 42001 or SOC 2 certificate shows that a process exists. It does not show what the data was.</li>
<li><strong>Your own tests:</strong> check for leaked benchmark answers, memorised private text and biased behaviour. The model's behaviour is evidence you can collect yourself.</li>
</ol>
<p>If knowing the data is a hard rule, as in some regulated work or when making a research claim, choose a fully open model.</p>
<h3>A data card: being transparent about your own data</h3>
<p>When you train or tune a model, write a short <strong>data card</strong> beside it. It answers the questions these documents ask, in one page:</p>""" + table(
        ["Field", "Example: the TinyStories file used in our small model"], [
            ["Name and source", "TinyStories, validation file, from <a href=\"https://huggingface.co/datasets/roneneldan/TinyStories\">huggingface.co/datasets/roneneldan/TinyStories</a>"],
            ["Who made it, and how", "Researchers at Microsoft. The stories were <em>written by GPT-3.5 and GPT-4</em>, so this data itself came from other models"],
            ["Licence", "CDLA-Sharing-1.0, as stated on the dataset page"],
            ["Fingerprint", "The SHA-256 hash of the exact file, so anyone can confirm it is the same one"],
            ["What was done to it", "Nothing removed; the first 90% used for training, the last 10% held back for testing"],
            ["Personal data", "None expected: invented children's stories"],
            ["Known limits", "Simple English only; the vocabulary of small children; any bias of the models that wrote it"],
        ]) + """
<p>Even a tiny "own" model depends on someone else's model through its data. That is the value chain risk, number 12 in NIST's list, in its smallest form.</p>""") + sec(
        "certs", "Certifications", """
<p>No certificate is needed to do this work, and projects prove more. One governance certificate is still worth having, because hiring managers and buyers recognise it.</p>""" + table(
        ["Certificate", "Body", "What it proves", "Prerequisite", "Verdict"], [
            ["<strong>AIGP</strong>, Artificial Intelligence Governance Professional", "IAPP", "You understand AI governance across laws, standards and the AI life cycle", "None", GO + " the one to take"],
            ["ISO/IEC 42001 Lead Implementer", "PECB, BSI and others", "You can set up an AI management system", "None to sit the exam; experience for the full title", MAYBE + " if you sell 42001 work"],
            ["ISO/IEC 42001 Lead Auditor", "PECB, BSI and others", "You can audit others against 42001", "Similar", NO + " an auditor career"],
            ["AAISM, Advanced in AI Security Management", "ISACA", "AI security management", "An active CISM or CISSP", NO + " needs another certificate first"],
            ["AAIA, Advanced in AI Audit", "ISACA", "Auditing AI", "An audit certificate such as CISA, CIA or CPA", NO + " needs another certificate first"],
            ["Cloud AI certificates (Azure AI-103, Databricks GenAI)", "Microsoft, Databricks", "You can build AI on a platform", "None", GO + " already on your plan"],
        ]) + """
<h3>AIGP in detail</h3>""" + table(
        ["Item", "Detail"], [
            ["Exam", "100 multiple-choice questions (85 scored, 15 unscored trial questions), 2 hours 45 minutes, online or at a test centre"],
            ["Pass mark", "300 on a scale of 100 to 500"],
            ["Fee", "US$649 for IAPP members, US$799 for others; a retake is cheaper"],
            ["Syllabus", "Body of Knowledge version 2.1, for exams from 2 February 2026"],
            ["Keeping it", "20 hours of continuing education every two years, plus a fee unless you are an IAPP member"],
        ]) + table(
        ["Domain (BoK 2.1)", "Questions"], [
            ["I · Understanding the foundations of AI governance", "16 to 20"],
            ["II · Understanding how laws, standards and frameworks apply to AI", "19 to 23"],
            ["III · Understanding how to govern AI development", "21 to 25"],
            ["IV · Understanding how to govern AI deployment and use", "21 to 25"],
        ]) + """
<p><strong>How to prepare:</strong> download the free <a href="https://iapp.org/certify/body-of-knowledge-aigp">Body of Knowledge</a> and exam details on the <a href="https://iapp.org/certify/aigp">IAPP AIGP page</a>. This page covers much of domain II. Domains III and IV are about the life cycle of real systems, which the projects below practise. Plan about 4 to 6 weeks part-time.</p>
<h3>ISO/IEC 42001 Lead Implementer in detail (PECB)</h3>
<p>A course of about five days and an exam of about 3 hours, mostly multiple choice, with a pass mark of 70%. Passing first gives a lower title. The full "Lead Implementer" title needs about 5 years of work experience, 2 of them in AI, and 300 hours of implementation work. It lasts 3 years, with continuing education. Course prices vary by provider.</p>
<p class="facts">Checked 3 Dec 2026 against the IAPP Body of Knowledge 2.1, ISACA's AAISM page, PECB's 42001 certification scheme and several exam guides. Fees, formats and rules change, so confirm on the official page before you book.</p>""") + sec(
        "build", "Learn by building: seven small projects", """
<p>Each takes a few days and makes one framework concrete. Together they add up to an assurance pack for one system.</p>""" + table(
        ["#", "Project", "Framework it teaches", "Verdict"], [
            ["G1", "<strong>OWASP attack suite</strong>: one test per item, run against a small LLM app you own, using promptfoo's red-team mode or garak", "OWASP LLM Top 10", GO],
            ["G2", "<strong>EU AI Act classifier</strong>: a fixed question flow that returns the tier and the duties with article numbers. No LLM inside", "EU AI Act", GO],
            ["G3", "<strong>Guardrail gateway</strong> in front of a model server: hide personal data, catch prompt injection, rate and cost limits, with counts on a metrics page", "OWASP 01, 02, 10; NIST Manage", GO],
            ["G4", "<strong>Model card, system card and <a href=\"#data\">data card</a></strong> for a small model: the 12 NIST generative AI risks answered, and where every byte of training data came from, with its licence and SHA-256 fingerprint", "NIST AI 600-1; EU AI Act Articles 10 and 53; ISO/IEC 42001 A.7", GO],
            ["G5", "<strong>Safety test</strong>: run the Do-Not-Answer set on three open models with Inspect", "NIST Measure", GO],
            ["G6", "<strong>Fairness check</strong> on a small loan classifier with Fairlearn", "EU AI Act Article 10; responsible AI", MAYBE],
            ["G7", "<strong>Statement of Applicability</strong> for an imagined company: the 38 controls, each marked applies or not, with evidence", "ISO/IEC 42001", GO],
        ]) + """
<div class="note"><p><strong>The capstone.</strong> Take one real LLM agent and produce its full assurance pack automatically: its EU AI Act classification, its ISO 42001 Statement of Applicability, its NIST risk profile and its OWASP test results, with every failure listed, owned and dated, and rebuilt in CI on every change. The <a href="/projects/aac/">AI Assurance Catalog</a> is the join table that makes this possible: it maps each test to the clause it satisfies in all of these frameworks.</p></div>
<p>Related: <a href="/learn/ai-governance/">Running AI you can trust</a> · <a href="/learn/responsible-ai/">Responsible AI, explained</a> · <a href="/learn/choose-an-llm/">Which LLM should I use?</a></p>""")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    missing = [f for f in ("nist-ai-100-1.pdf", "nist-ai-600-1.pdf", "owasp-llm-top10-2025.pdf", "eu-ai-act-2024-1689.pdf")
               if not (OUT / "pdfs" / f).exists()]
    if missing:
        raise SystemExit(f"missing PDFs in {OUT / 'pdfs'}: {missing} (sources in this file's docstring)")
    (OUT / "index.html").write_text(wb.page(
        "AI Governance Frameworks, Summarised",
        "NIST AI RMF, NIST AI 600-1, OWASP LLM Top 10, the EU AI Act and ISO 42001 in plain words, with the official PDFs, plus the AIGP and other certifications.",
        f"{wb.SITE}{BASE}", body(), CSS))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
