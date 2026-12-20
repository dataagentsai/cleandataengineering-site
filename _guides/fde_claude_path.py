"""Claude Forward Deployed Engineer learning path, at /forward-deployed/claude-fde-path/.

    python3 _guides/fde_claude_path.py

Facts from the Anthropic partner path page as reported by news.sulat.com, techcareers.io and channeldive.com, 20 Dec 2026.
We have not opened the Skilljar page ourselves. Launch date is not printed on it; sources differ, so we give none.
"""
import fde_t_shape as F
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, svg, text

fig, ROOT = F.fig, F.ROOT
URL_PATH = "/forward-deployed/claude-fde-path/"
TITLE = "Claude FDE learning path"
DESC = ("Anthropic's free Claude Forward Deployed Engineer learning path: 11 courses in three blocks, "
        "who can take it, and how it fits our FDE training.")

# block, course, minutes, public on Claude Academy?, what it gives an FDE (ours)
COURSES = [
    ("Core", "AI Capabilities and Limitations", 60, True, "The limits you explain to users from day one"),
    ("Core", "AI Fluency for Builders", 45, True, "The 4D framework: delegation, description, discernment, diligence"),
    ("Core", "Claude Platform and Model Foundations", 60, False, "How the platform and models fit together"),
    ("Core", "Choosing the right Claude model", 10, True, "Model choice"),
    ("Build", "Claude Platform 101", 90, True, "Build against the API"),
    ("Build", "Claude Code 101", 60, True, "Claude Code basics"),
    ("Build", "Claude Code in action", 60, True, "Working inside a customer's repository"),
    ("Build", "Introduction to Model Context Protocol", 60, True, "Connect Claude to the customer's systems"),
    ("Build", "Introduction to agent skills", 30, True, "Package repeatable know-how"),
    ("Deliver", "Delivery Methodology", 40, False, "How to run an engagement (page suggests about 2h 20m in practice)"),
    ("Deliver", "Driving enterprise adoption of Claude", 60, False, "Getting a customer's people to use it"),
]
BLOCK_FILL = {"Core": LAV, "Build": BLUE, "Deliver": MINT}

# what we already teach vs what the path adds (our judgement)
FIT = [
    ("AI engineering", "Core + Build", "Covered by the path, Claude-specific"),
    ("Software engineering", "Claude Code in action", "Path covers the tool, not the craft"),
    ("Discovery, scoping, pilot", "Delivery Methodology", "Compare with our customer-facing group"),
    ("Data end to end", "Not in the path", "Our gap-filler: this is where data FDEs differ"),
    ("Evaluation and cost proof", "Not in the path", "Ours: prove it works and what it costs"),
    ("Thinking skills", "Not in the path", "Ours"),
]

SOURCES = [
    ("Anthropic partner path page (Skilljar)", "https://anthropic-partners.skilljar.com/path/claude-fde"),
    ("Sulat: the path, explained", "https://news.sulat.com/2026/11/20/claude-forward-deployed-engineer-path/"),
    ("Tech Careers: what's inside", "https://techcareers.io/forward-deployed/become-forward-deployed-engineer-claude-fde-path"),
    ("Channel Dive: Anthropic and AWS step up FDE push", "https://www.channeldive.com/news/anthropic-aws-forward-deployed-engineer-certifications/832157/"),
    ("Cred Farmer: is there an FDE certification?", "https://credfarmer.com/blog/claude-forward-deployed-engineer-certification"),
]


def d_blocks():
    b = ""
    x = 6
    for name, n, w in [("Core", 4, 320), ("Build", 5, 430), ("Deliver", 2, 200)]:
        mins = sum(c[2] for c in COURSES if c[0] == name)
        b += box(x, 20, w, 110, BLOCK_FILL[name], [name, f"{n} courses"], 28) + text(x + w // 2, 168, f"{mins} min", 26)
        x += w + 12
    b += text(500, 230, "11 courses · about 9.5 hours · free · self-paced", 28)
    return svg(250, "The path has three blocks. Core: 4 courses, 175 minutes. Build: 5 courses, 300 minutes. Deliver: 2 courses, 100 minutes. "
               "Eleven courses, about 9.5 hours.", b)


def d_access():
    b = box(6, 6, 600, 110, MINT, ["8 courses", "free for anyone on Claude Academy"], 26)
    b += box(634, 6, 360, 110, BUTTER, ["3 courses", "Partner Network only"], 26)
    b += box(6, 150, 988, 90, "#fff", ["The whole path: register only if you are in the Claude Partner Network"], 25, dash=True)
    return svg(260, "Eight of the eleven courses are free for anyone on Claude Academy. Three are for Claude Partner Network members only. "
               "Registering for the whole path needs Partner Network membership.", b)


def d_fit():
    b = box(6, 6, 480, 90, LAV, ["Claude FDE path"], 30) + box(514, 6, 480, 90, MINT, ["Our FDE training"], 30)
    for i, (l, r) in enumerate([("The Claude tools", "Any model, any cloud"), ("Build and deliver", "Plus data end to end"),
                                ("No exam of its own", "Plus evaluation, cost, thinking")]):
        y = 108 + i * 92
        b += box(6, y, 480, 80, "#fff", [l], 27) + box(514, y, 480, 80, "#fff", [r], 27)
    return svg(390, "The Claude path teaches the Claude tools, build and deliver, and has no exam of its own. Our training adds any model or "
               "cloud, data end to end, evaluation, cost and thinking.", b)


DRAWINGS = [d_blocks, d_access, d_fit]


def body():
    s = F.section
    rows = "".join(f"<tr><td>{blk}</td><td>{c}</td><td>{m}</td><td>{'Public' if pub else 'Partners'}</td><td>{note}</td></tr>"
                   for blk, c, m, pub, note in COURSES)
    table = ('<div style="overflow-x:auto"><table><thead><tr><th>Block</th><th>Course</th><th>Min</th><th>Access</th>'
             f'<th>What it gives an FDE</th></tr></thead><tbody>{rows}</tbody></table></div>')
    fit = ('<div style="overflow-x:auto"><table><thead><tr><th>Our stream</th><th>Path course</th><th>Verdict</th></tr></thead><tbody>'
           + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in FIT) + "</tbody></table></div>")
    sources = "<ul>" + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES) + "</ul>"
    return f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · Anthropic's path</p>
<h1>{TITLE}</h1>
<p class="lede">Anthropic now has a free, self-paced learning path for engineers who build software with client teams. Sources read on 20 December 2026.</p>
<p><a href="{F.URL_PATH}">Our FDE T</a> · <a href="/forward-deployed/training/">Training, week by week</a> · <a href="/forward-deployed/industry/">What the industry says</a></p>
<div class="tf">
{s("shape", "The shape", fig(d_blocks(), "Course names and minutes as reported by Sulat; they add to 575 minutes."))}
{s("courses", "The 11 courses", table + "<p>The only stated prerequisite: you build software and have worked directly with client teams.</p>")}
{s("access", "Who can take it", fig(d_access(), "Nine of the courses overlap with Anthropic's Claude Developer path, per Tech Careers.")
   + "<p>It prepares you for the Claude Certified Developer - Foundations exam. There is no separate FDE exam.</p>")}
{s("fit", "How it fits our training", fig(d_fit(), "Our judgement, not Anthropic's.") + fit)}
{s("academy", "Related, but different", "<p>Anthropic's Claude Frontier Academy has $100 million of initial funding and aims to train 10,000 "
   "&quot;Frontier Deployed Engineers&quot; by the end of next year; the first cohort includes engineers from Accenture, Bain, Capgemini, Deloitte, "
   "McKinsey, Morgan Stanley and Novo Nordisk. AWS has also announced FDE credentials and three free pathways (ground, orchestrate, prove). "
   "Both are separate from this path.</p>")}
{s("unknown", "What we could not confirm", "<p>The launch date: sources say anywhere from early to late November 2026 and the path page prints none. "
   "We have not opened the course pages ourselves, so check the official page before you rely on the course list.</p>")}
{s("sources", "Sources", sources)}
</div>"""


def page():
    return F.wrap(URL_PATH, TITLE, DESC, [("Claude FDE learning path", URL_PATH)], body())


def main():
    out = ROOT / URL_PATH.strip("/")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print(out / "index.html")


if __name__ == "__main__":
    main()
