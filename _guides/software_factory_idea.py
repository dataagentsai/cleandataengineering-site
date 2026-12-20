"""Software Factories, page 1: the factory idea, at /learn/software-factories/factory-idea/.

    python3 _guides/software_factory_idea.py && python3 _site/nav.py

Two drawings: a car factory beside a software factory (same shape), and a workshop versus a factory
(second product cheaper). The cost bars are ILLUSTRATIVE, not measured; the page says so.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_guides"))
import sf_kit as sd  # noqa: E402
import software_factories as hub  # noqa: E402

box, t, arrow, svg, WASH, INK = sd.box, sd.t, sd.arrow, sd.svg, sd.WASH, sd.INK
OUT = ROOT / "learn" / "software-factories" / "factory-idea" / "index.html"
URL = "https://cleandataengineering.ai/learn/software-factories/factory-idea/"
TITLE = "The factory idea"
DESC = ("Every factory has inputs, a processing unit and an output. Drawn beside a car factory, "
        "a software factory has the same parts: specs in, a build line, software out, and a test track.")


def fig_pair():
    n = 21
    b = ""
    for x, label in [(150, "Inputs"), (440, "Processing unit"), (700, "Output"), (880, "Test")]:
        b += t(x, 30, label, 21, hand=True)
    rows = [
        (46, WASH["butter"], "A car factory",
         [("Safety rules", "every car must meet"), ("Design drawings", "this model"), ("Tooling", "this plant's machines")],
         "Assembly line", "A car", "Crash-test track"),
        (232, WASH["peri"], "A software factory",
         [("Common concerns", "every product must meet"), ("Domain specifics", "this product"), ("Binding", "this cloud, these tools")],
         "Generate, build, check", "Software", "The twin"),
    ]
    for y, fill, name, ins, proc, out, test in rows:
        b += f'<rect x="14" y="{y}" width="972" height="170" rx="16" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
        b += t(32, y + 28, name, 22, hand=True, anchor="start")
        for k, (a, c) in enumerate(ins):
            yy = y + 56 + k * 38
            b += f'<rect x="40" y="{yy - 18}" width="220" height="32" rx="9" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
            b += t(150, yy + 3, f"<tspan font-weight='700'>{a}</tspan>", 13.5)
            b += t(150, yy + 24, c, 11.5, fill="#555") if False else ""
        b += arrow(n, f"M268,{y + 98} L340,{y + 98}")
        b += f'<rect x="345" y="{y + 62}" width="190" height="72" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + t(440, y + 104, proc, 16, bold=True)
        b += arrow(n, f"M540,{y + 98} L620,{y + 98}")
        b += f'<rect x="625" y="{y + 68}" width="150" height="60" rx="30" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + t(700, y + 105, out, 18, hand=True)
        b += arrow(n, f"M780,{y + 98} L820,{y + 98}", dash=True)
        b += t(895, y + 98, test, 16, hand=True)
    return svg(n, 1000, 414, b, "A car factory and a software factory drawn in the same shape: inputs, a processing unit, an output and a test")


def fig_bars():
    n = 22
    b = t(260, 34, "A workshop", 24, hand=True) + t(740, 34, "A factory", 24, hand=True)
    b += f'<line x1="60" y1="330" x2="470" y2="330" stroke="{INK}" stroke-width="1.5"/><line x1="530" y1="330" x2="940" y2="330" stroke="{INK}" stroke-width="1.5"/>'
    for k, (h2, h1) in enumerate([(220, 220), (220, 130), (220, 90)]):
        x = 100 + k * 120
        b += box(n, x, 330 - h2, 90, h2, WASH["rose"], r=8) + t(x + 45, 354, f"Product {k + 1}", 14)
        x = 580 + k * 120
        b += box(n, x, 330 - h1, 90, h1, WASH["mint"], r=8) + t(x + 45, 354, f"Product {k + 1}", 14)
    b += t(260, 92, "every product starts from nothing", 15, fill="#444")
    b += t(740, 92, "shared specs: each next one is cheaper", 15, fill="#444")
    b += t(500, 392, "Effort to build each product. Illustrative shape, not measured.", 13.5, fill="#555")
    return svg(n, 1000, 410, b, "Three equal bars for a workshop, three shrinking bars for a factory")


def body():
    return f"""<main id="main" class="wrap">
<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › <a href="/learn/software-factories/">Software Factories</a> › The factory idea</p>
<p class="eyebrow" style="margin-top:22px">Software Factories · page 1 of 9</p>
<h1>The factory idea</h1>
<p class="lede">Every factory has the same three parts: things that go in, a unit that processes them, and a thing that comes out. A good factory also tests what it makes. A software factory is no different.</p>

<figure class="sd-fig">{fig_pair()}<figcaption>Read each row left to right. The inputs line up one to one: safety rules with common concerns, design drawings with domain specifics, tooling with binding.</figcaption></figure>

<section><p class="eyebrow">Why it matters</p><h2>A workshop starts again each time. A factory does not.</h2>
<p>In a workshop each product is made by hand, from nothing, and what was learned stays in people's heads. In a factory the rules, drawings and tooling are written down once. The second product reuses them, so it costs less. The third costs less again.</p>
<figure class="sd-fig">{fig_bars()}<figcaption>Why we build factories and not one-off projects.</figcaption></figure></section>

<section><p class="eyebrow">Five questions</p><h2>Ask them of any factory</h2>
<div class="sd-table"><table>
<tr><th>Question</th><th>Car factory</th><th>Software factory</th></tr>
<tr><td>What goes in?</td><td>Safety rules, drawings, tooling</td><td>Specs: common, domain, binding</td></tr>
<tr><td>What does the work?</td><td>The assembly line</td><td>The generate, build and check steps</td></tr>
<tr><td>What comes out?</td><td>A car</td><td>An agent, a data platform, an app</td></tr>
<tr><td>How is it tested?</td><td>A crash-test track</td><td>A twin: a pretend world</td></tr>
<tr><td>What flows back?</td><td>A design fix</td><td>A spec fix, then run again</td></tr>
</table></div>
<p>The next page looks at the first column of that table: <a href="/learn/software-factories/">what goes in</a>. It is coming soon.</p></section>

<p><a href="/learn/software-factories/">Back to Software Factories</a></p>
</main>
"""


def main():
    hub.shell(TITLE, DESC, URL, body(), OUT)


if __name__ == "__main__":
    main()
