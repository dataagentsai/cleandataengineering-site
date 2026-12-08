"""What the industry says about the forward deployed engineer, at /forward-deployed/industry/.

    python3 _guides/fde_industry.py

Sources re-opened on 8 Dec 2026. Palantir's blog refuses automated reading, so its wording is paraphrased and
said to be unconfirmed. Gartner's abandonment percentage could not be read at any source and is left out.
"""
import fde_t_shape as F
from team_talks_kit import BLUE, BUTTER, LAV, MINT, ROSE, arrow, box, svg, text

fig, ROOT = F.fig, F.ROOT
URL_PATH = "/forward-deployed/industry/"
TITLE = "What the industry says about FDE"
DESC = ("How Palantir and others describe the forward deployed engineer: its two roles, what employers ask for, "
        "travel and experience expectations, and what critics say.")

# label, postings out of 11 that asked for it, whether the figure is a minimum
ASKS = [("Customer work", 11, False), ("Own production", 11, False), ("AI models, agents", 6, True),
        ("Evaluation", 6, True), ("Python", 5, True)]

# claim, who says it, link
CRITICS = [
    ("Old consulting, new name", "Ben Piper", "https://benpiper.com/post/2026/forward-deployed-engineers-the-new-job-title-for-work-consultants-have-always-do/"),
    ("Copies miss the point", "Ted Mabrey, Palantir", "https://tedmabrey.substack.com/p/sorry-that-isnt-an-fde"),
    ("Bespoke work piles up", "Marty Cagan, if there is no platform", "https://www.svpg.com/forward-deployed-engineers"),
    ("Lock-in and IP risk", "Gartner, as reported by The Register", "https://www.theregister.com/ai-and-ml/2026/10/22/vendors-asking-forward-deployed-engineers-to-make-good-on-trillion-dollar-ai-bet/5304366"),
]

SOURCES = [
    ("Palantir: Forward Deployed Software Engineer posting", "https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0"),
    ("Palantir: Deployment Strategist posting", "https://jobs.lever.co/palantir/79c3f906-622b-4261-8fc6-8af0028caa27"),
    ("Palantir blog: Dev versus Delta", "https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87"),
    ("Nabeel Qureshi: reflections on Palantir", "https://nabeelqu.substack.com/p/reflections-on-palantir"),
    ("The Register: where the term came from", "https://www.theregister.com/a/5300360"),
    ("OpenAI: Forward Deployed Engineer posting", "https://openai.com/careers/forward-deployed-engineer-(fde)-nyc-new-york-city/"),
    ("Pragmatic Engineer: forward deployed engineers", "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"),
]


def d_contrast():
    b = text(250, 36, "Product engineer", 28) + text(750, 36, "Forward deployed", 28)
    b += box(60, 58, 380, 90, BLUE, ["One capability"], 29) + box(560, 58, 380, 90, MINT, ["One customer"], 29)
    for i in range(3):
        b += arrow(f"M250,152 L{110 + i * 140},224") + box(60 + i * 133, 230, 118, 80, "#fff", ["Cust."], 24)
        b += arrow(f"M750,152 L{610 + i * 140},224") + box(560 + i * 133, 230, 118, 80, "#fff", ["Cap."], 24)
    b += text(250, 356, "many customers", 27) + text(750, 356, "many capabilities", 27)
    return svg(374, "A product engineer builds one capability for many customers. A forward deployed engineer brings many capabilities to one customer.", b)


def d_pair():
    b = box(6, 6, 480, 90, MINT, ["Delta"], 34) + box(514, 6, 480, 90, LAV, ["Echo"], 34)
    for i, (left, right) in enumerate([("Software engineer", "Deployment strategist"), ("Integrates data", "Meets users"),
                                       ("Builds applications", "Shapes workflows"), ("Works with executives", "Trains and presents")]):
        y = 108 + i * 92
        b += box(6, y, 480, 80, "#fff", [left], 27) + box(514, y, 480, 80, "#fff", [right], 27)
    return svg(470, "Palantir's two roles. Delta, the software engineer: integrates data, builds applications, works with executives. "
               "Echo, the deployment strategist: meets users, shapes workflows, trains and presents.", b)


def d_loops():
    b = text(500, 34, "At the customer", 28)
    for i, t in enumerate(["Embed", "Scope", "Build", "Run"]):
        b += box(6 + i * 255, 52, 222, 90, MINT, [t], 29)
        if i < 3:
            b += arrow(f"M{232 + i * 255},97 H{256 + i * 255}")
    b += arrow("M882,146 V182 H372 V148", True) + text(630, 214, "next problem", 24)
    b += arrow("M940,146 V268") + box(574, 274, 420, 90, BLUE, ["Spot what repeats"], 27)
    b += arrow("M570,319 H432") + box(6, 274, 420, 90, BLUE, ["Improve the product"], 27)
    b += arrow("M60,270 V148") + text(215, 410, "Product loop: the next customer starts further on", 22, "start")
    return svg(426, "Two loops. At the customer: embed, scope, build, run, then the next problem. For the product: spot what "
               "repeats, improve the product, so the next customer starts further on.", b)


def d_asks():
    b = text(500, 34, "In 11 job postings", 28)
    for i, (label, n, at_least) in enumerate(ASKS):
        y = 54 + i * 90
        b += box(6, y, 330, 76, "#fff", [label], 27) + box(350, y, n * 48, 76, MINT if n == 11 else BUTTER, [f"{n}{'+' if at_least else ''}"], 30)
    return svg(504, "In 11 job postings: " + "; ".join(f"{l}: {'at least ' if a else ''}{n}" for l, n, a in ASKS) + ".", b)


def d_reality():
    b = ""
    for i, (big, small, fill) in enumerate([("25-50%", "travel, often", ROSE), ("4 years", "median experience asked", BLUE), ("Loose", "title, many jobs", BUTTER)]):
        y = 6 + i * 142
        b += box(6, y, 988, 128, fill, ["", ""], 20) + text(250, y + 80, big, 48) + text(660, y + 76, small, 28)
    return svg(430, "Reality check: travel of 25 to 50 percent is common, the median experience asked is four years, and the title covers different jobs.", b)


def d_test():
    b = ""
    for i, (q, no) in enumerate([("Writes production code there?", "No: advising or pre-sales"),
                                 ("Answers for the result?", "No: extra hands"),
                                 ("Can change the product?", "No: professional services")]):
        y = 6 + i * 130
        b += box(6, y, 520, 112, MINT, [q], 27) + arrow(f"M530,{y + 56} H566") + box(572, y, 422, 112, "#fff", [no], 24, dash=True)
    return svg(390, "Three questions. Writes production code at the customer? If not, it is advising or pre-sales. Answers for the "
               "result? If not, it is extra hands. Can change the product? If not, it is professional services.", b)


def d_critics():
    b = ""
    for i, (claim, _, _) in enumerate(CRITICS):
        b += box(6, 6 + i * 104, 988, 90, ROSE, [claim], 31)
    return svg(412, "Critics say: " + "; ".join(c for c, _, _ in CRITICS) + ".", b)


DRAWINGS = [d_contrast, d_pair, d_loops, d_asks, d_reality, d_test, d_critics]


def body():
    s = F.section
    critics = "<ul>" + "".join(f'<li>{c}: <a href="{u}">{who}</a></li>' for c, who, u in CRITICS) + "</ul>"
    sources = "<ul>" + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES) + "</ul>"
    return f"""<p class="eyebrow" style="margin-top:22px">Forward deployed engineering · what others say</p>
<h1>{TITLE}</h1>
<p class="lede">Embed with a customer, build there, and answer for whether it works. Sources checked on 8 December 2026.</p>
<p><a href="{F.URL_PATH}">Our FDE T</a> · <a href="/forward-deployed/training/">Training, week by week</a></p>
<div class="tf">
{s("palantir", "Palantir's contrast", fig(d_contrast(), "Paraphrased from Palantir's blog. We saw the wording only in search excerpts.")
   + "<p>Palantir's technology chief says he coined the term in 2007. That is his own account.</p>")}
{s("pair", "Palantir's two roles", fig(d_pair(), "From Palantir's two job postings. The Delta and Echo labels are Palantir's."))}
{s("loops", "Two loops", fig(d_loops(), "Our drawing, put together from several accounts."))}
{s("asks", "What employers ask", fig(d_asks(), "A small hand count, mostly from the United States. Not a market survey.")
   + "<p>OpenAI's posting measures success by production adoption, workflow impact and feedback from evaluations.</p>")}
{s("reality", "Reality check", fig(d_reality(), "Travel varies: Palantir states up to 25% for one engineering role and 25 to 75% for a strategist."))}
{s("test", "Is it really FDE?", fig(d_test(), "Our test, drawn from how sources tell the roles apart."))}
{s("critics", "What critics say", fig(d_critics(), "Worth answering before you copy the model.") + critics)}
{s("sources", "Sources", sources)}
</div>"""


def page():
    return F.wrap(URL_PATH, TITLE, DESC, [("What the industry says", URL_PATH)], body())


def main():
    out = ROOT / URL_PATH.strip("/")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print(out / "index.html")


if __name__ == "__main__":
    main()
