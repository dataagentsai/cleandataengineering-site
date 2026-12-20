"""Software Factories: the hub at /learn/software-factories/ (first page of a 9-page set).

    python3 _guides/software_factories.py && python3 _site/nav.py && python3 _site/seo.py

Plan agreed with the owner on 20 Dec 2026: a factory takes specs in (common concerns, domain
specifics, binding), processes them, and puts software out; a twin tests the output in a pretend
world. Agent Factory (AHC, AAC, Agent Harness, AgentTwin, Eval Harness) and Data Platform Factory
(Data Platform Suite, DataTwin) are two instances. Drawing helpers: sf_kit.py.
Pages 1 to 8 are listed as coming until they exist (PAGES below: set the href when built).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import sf_kit as sd  # noqa: E402

box, t, arrow, svg, WASH, INK = sd.box, sd.t, sd.arrow, sd.svg, sd.WASH, sd.INK

OUT = ROOT / "learn" / "software-factories" / "index.html"
URL = "https://cleandataengineering.ai/learn/software-factories/"
TITLE = "Software Factories"
DESC = ("A software factory takes specs in, processes them, and puts software out. "
        "Agents and data platforms are two factories built on the same idea: specs, bindings and twins.")

# (no, title, one line, href or None if not built yet)
PAGES = [
    (1, "The factory idea", "Inputs, a processing unit, an output, drawn beside a car factory.", "/learn/software-factories/factory-idea/"),
    (2, "What goes in: the specs", "Common concerns, domain specifics and binding.", "/learn/software-factories/specs/"),
    (3, "Binding", "One spec, many platforms: only the adapter changes.", "/learn/software-factories/binding/"),
    (4, "Twins", "Test the factory's output in a pretend world before it ships.", "/learn/software-factories/twins/"),
    (5, "Spec-driven development and the AI SDLC", "Where the factory sits in the lifecycle.", "/learn/software-factories/ai-sdlc/"),
    (6, "The Agent Factory", "Agent Harness, the catalogs, AgentTwin and Eval Harness as one factory.", "/learn/software-factories/agent-factory/"),
    (7, "The Data Platform Factory", "The Data Platform Suite and DataTwin as one factory.", "/learn/software-factories/data-platform-factory/"),
    (8, "Side by side, and build your own", "The two factories on one page, and a blank template for a third.", "/learn/software-factories/side-by-side/"),
    (9, "The whole thing on one page", "Every part and every name, placed on one picture, with links.", "/learn/software-factories/on-one-page/"),
    (10, "A third factory: cost engineering", "The pattern applied to cloud cost, a plan with built and unbuilt parts marked.", "/learn/software-factories/cost-factory/"),
]
EXISTING = [
    ("Spec-driven development, for leaders", "/leaders/spec-driven/"),
    ("Agent Harness", "/learn/agent-harness/"),
    ("AgentTwin", "/learn/agenttwin/"),
    ("DataTwin", "/learn/datatwin/"),
    ("Data Platform Suite", "/learn/data-platform-suite/"),
    ("Eval Harness", "/learn/eval-harness/"),
]

CSS = sd.CSS + """
  .sd-table + p { margin-top:16px; }
  .sf-next { border:1.5px dashed var(--ink); border-radius:var(--wob); padding:12px 16px; background:#fff; }
  .sf-next h3 { font-size:21px; margin:0 0 4px; } .sf-next p { margin:4px 0; font-size:15px; }
  .sf-next .lbl { font-size:11.5px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; color:var(--faint); }
"""


def fig_factory():
    n = 11
    b = t(145, 38, "Specs in", 24, hand=True) + t(515, 38, "The factory", 24, hand=True) + t(850, 38, "Software out", 24, hand=True)
    specs = [("Common concerns", "true for every product", WASH["peri"], 60, 150),
             ("Domain specifics", "one industry, one product", WASH["rose"], 185, 233),
             ("Binding", "which cloud, which tools", WASH["mint"], 310, 300)]
    for title, sub, fill, y, ty in specs:
        b += box(n, 30, y, 230, 96, fill)
        b += t(145, y + 42, title, 23, hand=True) + t(145, y + 66, sub, 13.5, fill="#444")
        b += arrow(n, f"M265,{y + 48} L365,{ty}")
    b += box(n, 370, 60, 290, 346, WASH["lilac"])
    steps = [("1", "Read the specs"), ("2", "Generate and build"), ("3", "Check against the specs")]
    for k, (no, label) in enumerate(steps):
        y = 100 + k * 100
        b += f'<rect x="395" y="{y}" width="240" height="62" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        b += sd.num(420, y + 31, no) + t(535, y + 37, label, 16.5)
        if k < 2:
            b += arrow(n, f"M515,{y + 64} L515,{y + 98}")
    b += arrow(n, "M665,190 L725,190")
    b += box(n, 730, 60, 240, 150, WASH["butter"])
    b += t(850, 112, "Software", 25, hand=True) + t(850, 140, "agents", 15) + t(850, 160, "data platforms", 15) + t(850, 180, "apps and services", 15)
    b += arrow(n, "M850,218 L850,262")
    b += box(n, 730, 268, 240, 138, WASH["sky"])
    b += t(850, 312, "The twin", 25, hand=True) + t(850, 340, "a pretend world that", 14.5) + t(850, 360, "tests the software", 14.5) + t(850, 380, "before it ships", 14.5)
    b += arrow(n, "M726,340 L664,340", dash=True) + t(695, 330, "proof", 12.5, fill="#444")
    b += arrow(n, "M850,412 C850,452 145,452 145,414", dash=True)
    b += t(500, 478, "A gap the twin finds is fixed in the spec first, then the factory runs again", 15, hand=True)
    return svg(n, 1000, 490, b, "Three kinds of spec flow into a factory with three stations, which outputs software; a twin tests the software and sends gaps back to the specs")


def fig_two():
    n = 12
    b = ""
    for x, label in [(215, "Specs in"), (450, "Factory"), (685, "Twin"), (880, "Software out")]:
        b += t(x, 34, label, 21, hand=True)
    rows = [
        ("Agent Factory", WASH["peri"], 50,
         ["Catalogs: AHC and AAC", "Agent spec", "Binding per cloud"], "Agent Harness", "AgentTwin", "Eval Harness", "A deployed agent"),
        ("Data Platform Factory", WASH["rose"], 215,
         ["Platform catalog", "Data contracts", "Binding per cloud"], "Data Platform Suite", "DataTwin", "its own checks", "A data platform"),
    ]
    for name, fill, y, specs, fac, twin, twin2, out in rows:
        b += f'<rect x="20" y="{y}" width="960" height="140" rx="16" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
        b += t(40, y + 26, name, 20, hand=True, anchor="start")
        for k, s in enumerate(specs):
            b += t(215, y + 60 + k * 24, s, 14.5)
        b += arrow(n, f"M300,{y + 82} L360,{y + 82}")
        b += f'<rect x="365" y="{y + 52}" width="170" height="60" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + t(450, y + 88, fac, 15, bold=True)
        b += arrow(n, f"M540,{y + 82} L600,{y + 82}")
        b += f'<rect x="605" y="{y + 52}" width="160" height="60" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        b += t(685, y + 78, twin, 15, bold=True) + t(685, y + 98, twin2, 13)
        b += arrow(n, f"M770,{y + 82} L810,{y + 82}")
        b += t(890, y + 88, out, 16, hand=True)
    return svg(n, 1000, 370, b, "The same three-part shape drawn twice: the Agent Factory and the Data Platform Factory")


def body():
    nxt = "".join((f'<div class="sd-card mint"><span class="lbl">Page {no}</span><h3><a href="{h}">{ti}</a></h3><p>{one}</p></div>' if h else
                   f'<div class="sf-next"><span class="lbl">Page {no} · coming</span><h3>{ti}</h3><p>{one}</p></div>')
                  for no, ti, one, h in PAGES)
    old = " · ".join(f'<a href="{h}">{n}</a>' for n, h in EXISTING)
    return f"""<main id="main" class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Software Factories</p>
<p class="eyebrow" style="margin-top:22px">One idea behind our agents and our data platforms</p>
<h1>Software Factories</h1>
<p class="lede">A factory takes <b>specs</b> in, processes them, and puts <b>software</b> out. A <b>twin</b> tests the output in a pretend world before it ships. Our agent harness and our data platform are two factories built the same way.</p>

<figure class="sd-fig">{fig_factory()}<figcaption>The whole idea on one page. Everything else on this site is a closer look at one box.</figcaption></figure>

<section><p class="eyebrow">Read it left to right</p><h2>Three things in, one thing out</h2>
<div class="sd-cards">
<div class="sd-card peri"><h3>Common concerns</h3><p>Rules that hold for every product: security, cost, testing, how it is run. Written once, shared by all.</p></div>
<div class="sd-card rose"><h3>Domain specifics</h3><p>What this one product must do for this one business: claims, hotel bookings, tyre sales.</p></div>
<div class="sd-card mint"><h3>Binding</h3><p>Which cloud and which tools do each job. Change the binding and the same specs build on a different platform.</p></div>
<div class="sd-card butter"><h3>The twin</h3><p>A pretend world with pretend customers and pretend faults. The software runs in it first, and the twin says what held and what broke.</p></div>
</div></section>

<section><p class="eyebrow">Two factories, one shape</p><h2>Agents and data platforms</h2>
<figure class="sd-fig">{fig_two()}<figcaption>Same three parts, different contents.</figcaption></figure>
<p>This is spec-driven development at the scale of a factory, not a single project. The method is in <a href="/leaders/spec-driven/">Spec-driven development, for leaders</a>.</p></section>

<section><p class="eyebrow">The set</p><h2>The ten pages</h2>
<p>Ten pages, each led by one drawing. Read them in order, or start with page 9 for everything at once.</p>
<div class="sd-cards">{nxt}</div>
<p style="margin-top:18px"><b>Already on the site:</b> {old}.</p></section>
</main>
"""


def shell(title, desc, url, body_html, out):
    src = sd.SRC
    head_end = src.index("</style>")
    head = src[:head_end] + CSS + src[head_end:src.index("<main")]
    head = re.sub(r"<title>.*?</title>", f"<title>{title} · Clean Data Engineering</title>", head, count=1)
    head = re.sub(r'(<meta name="description" content=")[^"]*', rf"\g<1>{desc}", head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', rf"\g<1>{title}", head, count=1)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', rf"\g<1>{desc}", head, count=1)
    head = head.replace("https://cleandataengineering.ai/mindset/", url)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + body_html + src[src.index("<footer>"):])
    print("wrote", out.relative_to(ROOT))


def main():
    shell(TITLE, DESC, URL, body(), OUT)


if __name__ == "__main__":
    main()
