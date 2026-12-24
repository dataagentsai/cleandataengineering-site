"""The home page's "What's on this site" map, generated from the same registry as the left menu.

    python3 _site/home_map.py      (nav.py runs it too, so the menu and the map never drift apart)

Rewrites the block between <!--home-map:start--> and <!--home-map:end--> in index.html (inserted before the first
<section> of <main> on first run). Each section card: its plain-English line, page count, the topic groups inside,
and a few hand-picked doors (FEATURED). Every featured link is checked against the registry.
"""
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import registry as REG  # noqa: E402

WASH = ["rose", "butter", "peri", "mint", "lilac", "sky"]
FEATURED = {
    "Forward deployed engineering": [("The FDE series: ocean to pond", "/forward-deployed/series/"), ("Training: 12 weeks", "/forward-deployed/training/"),
                                     ("The FDE T: depth, breadth, ownership", "/forward-deployed/t-shape/"), ("Claude FDE learning path", "/forward-deployed/claude-fde-path/")],
    "Data Platform Factory": [("All materials", "/data-platform-factory/"), ("The story in five minutes", "/data-platform-factory/story/"), ("The slide deck", "/data-platform-factory/deck/"), ("ROI calculator", "/data-platform-factory/roi/")],
    "Spec-driven engineering": [("Software factories: start here", "/learn/software-factories/"), ("The whole thing on one page", "/learn/software-factories/on-one-page/"),
                                ("The Agent Factory", "/learn/software-factories/agent-factory/"), ("Spec-driven development and the AI SDLC", "/learn/software-factories/ai-sdlc/")],
    "Vertical": [("All verticals", "/verticals/"), ("Hospitality", "/verticals/hospitality/"), ("Retail and e-commerce", "/verticals/retail/"), ("Banking", "/verticals/banking/")],
    "Domain and business": [("For leaders: the one-minute version", "/leaders/"), ("AI agents by industry", "/ai-engineering/vertical-agents/"),
                            ("Worried about AI?", "/mindset/"), ("Drug-safety agent: the tour", "/learn/drug-safety-agent-databricks/")],
    "Data engineering": [("Training modules (free)", "/learn/modules/"), ("The whole system, end to end", "/learn/data-systems/"),
                         ("Medallion architecture", "/learn/medallion-architecture/"), ("Databricks compute and cost", "/learn/databricks-compute/")],
    "BI engineering": [("Metric views, from zero", "/learn/metric-views/"), ("Power BI vs Databricks AI/BI", "/learn/power-bi-vs-databricks-ai-bi/"),
                       ("The semantic layer", "/concepts/semantic-layer/")],
    "ML engineering": [("Supervised, unsupervised and reinforcement learning", "/concepts/ml-types/"), ("Overfitting and underfitting", "/concepts/overfitting/"),
                       ("Data leakage", "/concepts/leakage/")],
    "AI engineering": [("The AI Universe", "/learn/ai-universe/"), ("Agent Harness, the big picture", "/learn/agent-harness-intro/"),
                       ("Eval Harness", "/learn/eval-harness/"), ("Agent guardrails", "/learn/agent-guardrails/")],
    "LLM engineering": [("Which LLM to use", "/learn/choose-an-llm/"), ("Simulator: Claude API", "/learn/llm-api-sim/"),
                        ("A language model from scratch", "/learn/small-llm-from-scratch/")],
    "Software engineering": [("Python vs Rust", "/learn/python-vs-rust/"), ("The testing pyramid", "/concepts/testing/"), ("CI/CD", "/concepts/ci-cd/")],
    "Robotics and Physical AI": [("The roadmap", "/learn/physical-ai/"), ("Robot basics", "/learn/robotics/robot-basics/"), ("Crawl: the basics", "/learn/physical-ai/crawl/"), ("Video, edge and IoT AI", "/learn/edge-video-ai/"), ("Robot data benchmark", "/projects/robotics-data-benchmark/")],
    "System design": [("All topics", "/system-design/"), ("Caching", "/system-design/caching/"), ("A URL shortener, worked", "/system-design/url-shortener/"), ("Book summaries", "/system-design/books/")],
    "Certifications": [("All certifications", "/certifications/"), ("Claude Certified Architect", "/certifications/claude-certified-architect/"),
                       ("Databricks Data Engineer Associate", "/certifications/databricks-data-engineer-associate/"), ("Claude Certified Developer – Foundations", "/certifications/claude-certified-developer/CCDV-F/"), ("Databricks Data Engineer Professional", "/certifications/databricks-data-engineer-professional/"), ("Azure AI Engineer (AI-103)", "/certifications/azure-ai-engineer/")],
    "Project delivery": [("The roadmap: 15 topics", "/how-we-work/data-essentials/"), ("Thinking frameworks", "/how-we-work/thinking-frameworks/"),
                         ("The technical anchor", "/learn/technical-anchor/"), ("Estimation mistakes", "/how-we-work/estimation/")],
    "Community": [("Projects to join", "/projects/"), ("Open specifications", "/research/"), ("AI for a cause", "/ai-for-cause/"), ("Hard problems", "/problems/")],
}
CSS = """<style>
.hmap { margin:0 0 8px; } .hmap .lead { font-size:17px; color:var(--ink-soft); max-width:78ch; margin:4px 0 16px; }
.hgrid { display:grid; grid-template-columns:repeat(auto-fill,minmax(290px,1fr)); gap:14px; }
.hcard { border:var(--line); border-radius:var(--wob); padding:14px 16px 12px; background:var(--w); display:flex; flex-direction:column; }
.hcard h3 { margin:0 0 2px; font-size:20px; line-height:1.2; } .hcard h3 a { color:var(--ink); text-decoration:none; }
.hcard .what { margin:0 0 8px; font-size:15px; color:var(--ink-soft); line-height:1.4; }
.hcard ul { list-style:none; margin:0 0 8px; padding:0; font-size:15px; } .hcard li { margin:0; padding:1.5px 0; }
.hcard li a { color:var(--accent); text-decoration:none; } .hcard li a:hover { text-decoration:underline; }
.hcard .inside { margin:auto 0 0; font-size:12.5px; color:var(--muted); line-height:1.45; }
.hcard .n { color:var(--ink); }
</style>"""


def build():
    hrefs = {h for _, gs in REG.SECTIONS for _, ps in gs for _, h in ps}
    internal = {h for h in hrefs if h.startswith("/")}
    cards = []
    for i, (sec, groups) in enumerate(REG.SECTIONS):
        pages = [h for _, ps in groups for _, h in ps]
        feat = FEATURED[sec]
        for _, h in feat:
            assert h in hrefs or Path(ROOT, h.strip("/"), "index.html").is_file(), (sec, h)
        names = [g for g, _ in groups]
        shown = ", ".join(names[:5]) + (f" and {len(names) - 5} more" if len(names) > 5 else "")
        first = feat[0][1]
        lis = "".join(f'<li><a href="{h}">{escape(t)}</a></li>' for t, h in feat)
        cards.append(
            f'<div class="hcard" style="--w:var(--{WASH[i % 6]}-wash)"><h3><a href="{first}">{escape(sec)}</a></h3>'
            f'<p class="what">{escape(REG.SECTION_BLURBS[sec])}</p><ul>{lis}</ul>'
            f'<p class="inside"><span class="n">{len(pages)} pages</span> · {escape(shown)}</p></div>')
    total = site_pages()
    return (f'<!--home-map:start-->{CSS}<section id="map" class="hmap" style="border-top:0;margin-top:8px;padding-top:24px">'
            f'<p class="eyebrow">What is on this site</p><h2>Twelve sections, {total}+ free pages</h2>'
            f'<p class="lead">Everything is free, with no sign-up. Pick the section that matches your job, your topic or your business question. '
            f'The same twelve sections are in the menu on the left of every page, so you can always find your way back here.</p>'
            f'<div class="hgrid">{"".join(cards)}</div></section><!--home-map:end-->')


def site_pages():
    n = sum(1 for f in ROOT.rglob("index.html") if "sidepanel" in f.read_text(errors="ignore")[:200000]
            and not any(part.startswith(("_", ".")) for part in f.relative_to(ROOT).parts))
    return n // 50 * 50


def proof():
    pages = site_pages()
    exams = len([h for _, gs in REG.SECTIONS for _, ps in gs for _, h in ps if h.startswith("/certifications/") and h != "/certifications/"])
    return (f'<span class="status" style="background:var(--mint)">Free</span> no sign-up, no ads &middot; <b>{pages}+</b> pages '
            f'&middot; <b>{len(REG.SECTIONS)}</b> sections &middot; <b>11</b> simulators &middot; <b>{exams}</b> exam preps')


def main():
    p = ROOT / "index.html"
    h = p.read_text()
    block = build()
    if "<!--home-map:start-->" in h:
        h = re.sub(r"<!--home-map:start-->.*?<!--home-map:end-->", lambda m: block, h, flags=re.S)
    else:
        i = h.index('<main class="wrap">') + len('<main class="wrap">')
        h = h[:i] + "\n  " + block + "\n" + h[i:]
    h = re.sub(r"<!--home-proof:start-->.*?<!--home-proof:end-->", lambda m: "<!--home-proof:start-->" + proof() + "<!--home-proof:end-->", h, flags=re.S)
    p.write_text(h)
    print("home map written:", len(REG.SECTIONS), "sections")


if __name__ == "__main__":
    main()
