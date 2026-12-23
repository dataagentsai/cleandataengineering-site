"""Verticals: how an industry works, makes money, who is in it, what is hard, where agents and data fit.

    python3 _verticals/build.py && python3 _site/nav.py && python3 _site/seo.py

Reads _verticals/v_<id>.py (each defines V), writes verticals/index.html (the hub) and
verticals/<id>/index.html. Shell (head, top bar, footer) is copied from mindset/index.html, like
_guides/vertical_agents.py. Every page has the same 8 sections; see SCHEMA below.

SCHEMA of V:
  id, name, short (menu name), tagline (one plain sentence), agents_slug (page under /ai-engineering/vertical-agents/)
  flow:   [(step, plain sentence)]                 5-7 steps, left to right: how the industry works
  money:  {"unit": str, "streams": [(name, who pays, how, note)], "costs": [(name, note)], "levers": [str]}
  actors: [(name, layer, role)]  layer in LAYERS; 10-16 actors
  hard:   [(title, why it is hard)]                6 items
  ai:     [(name, what it does, who it helps, human step, readiness)]  readiness: now / next / later
  data:   [(problem, what goes wrong, where it lives)]  6-8 items
  Optional "extra" dict (rendered after the Agentic AI table, numbered on): 
    levers: [(kind rev|cost, lever, how an agent moves it, example agent, evidence grade)]
    cases:  [(who, what they did, result claimed, grade: independent|company|vendor|failure)]
    caps:   [(capability, plain meaning, used today, new idea (ours, untested), readiness)]
    rooms:  {"intro": str, "rows": [(lead time, tactics, where AI plugs in)], "cautions": [str]}
Plain words, no invented statistics. Say "typically" for ranges and mark anything that varies by country.
"""
import html
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
SRC = (ROOT / "mindset" / "index.html").read_text()
BASE = "/verticals/"
OUT = ROOT / "verticals"
E = html.escape

ORDER = ["hospitality", "retail", "banking", "insurance", "healthcare", "pharma", "logistics", "manufacturing", "telecom", "property"]
LAYERS = {  # layer: (heading, fill, column x)
    "regulator": ("Rules and oversight", "#FCF2F7"),
    "upstream": ("Suppliers and inputs", "#FFF8E8"),
    "core": ("The business itself", "#F0F8F3"),
    "channel": ("Channels and partners", "#F6F2FC"),
    "customer": ("Customers", "#F1F4FB"),
    "enabler": ("Technology and services behind it", "#EFF8FB"),
}
READY = {"now": ("Ready now", "--mint-wash", "Data and tools exist today; a careful team can build and test it."),
         "next": ("Next", "--butter-wash", "Possible, but needs cleaner data or a connector first."),
         "later": ("Later", "--rose-wash", "Needs data or trust that mostly does not exist yet.")}

CSS = """
  .vt-cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:16px; margin-top:16px; }
  .vt-card { border:var(--line); border-radius:var(--wob); padding:16px 20px; background:#fff; display:block; color:inherit; text-decoration:none; }
  .vt-card:hover { background:var(--peri-wash); } .vt-card h3 { font-size:25px; margin:0 0 6px; line-height:1.15; } .vt-card p { margin:6px 0; font-size:15px; }
  .vt-fig { border:var(--line); border-radius:var(--wob); padding:14px; margin:16px 0; background:#fff; } .vt-fig svg { width:100%; height:auto; display:block; }
  .vt-fig figcaption { font-size:14px; color:var(--muted); margin-top:8px; }
  .vt-toc { display:flex; flex-wrap:wrap; gap:8px; margin:18px 0 6px; } .vt-toc a { border:1.5px solid var(--rule-firm); border-radius:999px; padding:3px 12px; font-size:14px; text-decoration:none; color:var(--ink); background:#fff; }
  .vt-toc a:hover { background:var(--butter-wash); border-color:var(--ink); }
  .vt-tiles { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:12px; margin:12px 0; }
  .vt-tile { border:var(--line); border-radius:var(--wob); padding:12px 16px; font-size:14.5px; line-height:1.5; } .vt-tile b { display:block; font-family:var(--hand); font-size:21px; font-weight:400; line-height:1.15; margin-bottom:2px; }
  .vt-tile small { display:block; color:var(--muted); margin-top:4px; font-size:13.5px; }
  .vt-tile.rev { background:var(--mint-wash); } .vt-tile.cost { background:var(--rose-wash); } .vt-tile.hard { background:var(--butter-wash); } .vt-tile.data { background:var(--sky-wash); }
  .vt-table { overflow-x:auto; margin:10px 0 0; } .vt-table table { border-collapse:collapse; width:100%; font-size:15px; }
  .vt-table th, .vt-table td { border-bottom:1px solid var(--rule-firm); padding:9px 10px; text-align:left; vertical-align:top; } .vt-table th { background:var(--surface-2); font-weight:700; }
  .vt-table td small { display:block; color:var(--muted); margin-top:3px; }
  .vt-badge { display:inline-block; font-size:12.5px; font-weight:700; padding:1px 10px; border:1.5px solid var(--ink); border-radius:999px; white-space:nowrap; }
  .vt-fine { font-size:14px; color:var(--muted); } .vt-unit { background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:12px 20px; margin:14px 0; }
  .vt-g { display:inline-block; font-size:12px; font-weight:700; padding:1px 8px; border:1.5px solid var(--ink); border-radius:999px; white-space:nowrap; }
  .vt-idea { background:var(--lilac-wash); }
  .vt-note { background:var(--peri-wash); border:var(--line); border-radius:var(--wob); padding:14px 22px; margin:18px 0; }
"""


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def flow_svg(V):
    """The value chain as hand-drawn chevrons, left to right."""
    steps = V["flow"]
    n = len(steps)
    w = 900 / n
    fills = ["#F1F4FB", "#FFF8E8", "#F0F8F3", "#FCF2F7", "#F6F2FC", "#EFF8FB", "#FFF8E8"]
    g = [f'<svg viewBox="0 0 900 225" role="img" aria-label="How {E(V["short"].lower())} works, step by step">',
         '<g stroke="#1F1F1F" stroke-width="1.5" stroke-linejoin="round">']
    for i, (t, _) in enumerate(steps):
        x = i * w
        g.append(f'<path d="M{x + 4:.0f} 40 L{x + w - 18:.0f} 38 L{x + w - 2:.0f} 80 L{x + w - 18:.0f} 124 L{x + 4:.0f} 122 L{x + 18:.0f} 80 Z" fill="{fills[i % 7]}"/>')
    g.append('</g><g font-family="Patrick Hand, cursive" fill="#1F1F1F" text-anchor="middle">')
    for i, (t, _) in enumerate(steps):
        cx = i * w + w / 2 + 2
        g.append(f'<text x="{cx:.0f}" y="24" font-size="15" fill="#555">step {i + 1}</text>')
        ls = wrap(t, max(9, int(w / 9.5)))[:3]
        y0 = 80 - (len(ls) - 1) * 10 + 5
        for j, l in enumerate(ls):
            g.append(f'<text x="{cx:.0f}" y="{y0 + j * 20:.0f}" font-size="18">{E(l)}</text>')
    g.append('</g><g font-family="DM Sans, sans-serif" font-size="13" fill="#3D3D3D" text-anchor="middle">')
    for i, (_, d) in enumerate(steps):
        cx = i * w + w / 2 + 2
        for j, l in enumerate(wrap(d, max(12, int(w / 7.3)))[:6]):
            g.append(f'<text x="{cx:.0f}" y="{146 + j * 15}">{E(l)}</text>')
    g.append('</g></svg>')
    return "".join(g)


def eco_svg(V):
    """All actors on one picture: rules on top, four columns in the middle, technology underneath."""
    by = {k: [a for a in V["actors"] if a[1] == k] for k in LAYERS}
    cols = ["upstream", "core", "channel", "customer"]
    BW, BH, GAP = 196, 44, 10

    def box(x, y, name, fill, w=BW):
        ls = wrap(name, 24)[:2]
        s = (f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="12" fill="{fill}" stroke="#1F1F1F" stroke-width="1.5"/>')
        for j, l in enumerate(ls):
            yy = y + (BH / 2 + 5 if len(ls) == 1 else BH / 2 - 3 + j * 16)
            s += f'<text x="{x + w / 2}" y="{yy:.0f}" text-anchor="middle" font-family="DM Sans, sans-serif" font-size="13.5" fill="#1F1F1F">{E(l)}</text>'
        return s
    mid_n = max(1, max(len(by[c]) for c in cols))
    top_h = 92 if by["regulator"] else 0
    mid_y = top_h + 36
    mid_h = mid_n * (BH + GAP) + 6
    bot_y = mid_y + mid_h + 18
    H = bot_y + (92 if by["enabler"] else 10)
    g = [f'<svg viewBox="0 0 900 {H}" role="img" aria-label="Everyone in {E(V["short"].lower())} and how they connect">']
    if by["regulator"]:
        g.append('<text x="450" y="22" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="21" fill="#1F1F1F">Rules and oversight</text>')
        n = len(by["regulator"])
        per = min(n, 4)
        rows = (n + per - 1) // per
        for i, a in enumerate(by["regulator"]):
            r, c = divmod(i, per)
            rowlen = per if r < rows - 1 else n - per * (rows - 1)
            bw = 200
            x0 = 450 - rowlen * (bw + 8) / 2 + 4
            g.append(box(x0 + c * (bw + 8), 34 + r * 54, a[0], LAYERS["regulator"][1], bw))
        top_h = 34 + rows * 54 + 12
        mid_y = top_h + 34
        bot_y = mid_y + mid_h + 18
        H = bot_y + (92 if by["enabler"] else 10)
        g[0] = f'<svg viewBox="0 0 900 {H}" role="img" aria-label="Everyone in {E(V["short"].lower())} and how they connect">'
    xs = [8, 238, 468, 698]
    for k, x in zip(cols, xs):
        g.append(f'<text x="{x + BW / 2}" y="{mid_y - 12}" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="21" fill="#1F1F1F">{LAYERS[k][0]}</text>')
        for i, a in enumerate(by[k]):
            g.append(box(x, mid_y + i * (BH + GAP), a[0], LAYERS[k][1]))
    ay = mid_y + mid_h / 2
    g.append('<g stroke="#1F1F1F" stroke-width="1.5" fill="none" stroke-linecap="round">')
    for x in (xs[0] + BW, xs[1] + BW, xs[2] + BW):
        g.append(f'<path d="M{x + 3} {ay - 8} C {x + 14} {ay - 14}, {x + 18} {ay - 4}, {x + 27} {ay - 8}"/><path d="M{x + 21} {ay - 13} L{x + 28} {ay - 8} L{x + 21} {ay - 3}"/>')
        g.append(f'<path d="M{x + 27} {ay + 10} C {x + 16} {ay + 5}, {x + 12} {ay + 16}, {x + 3} {ay + 10}" stroke-dasharray="3 3"/><path d="M{x + 9} {ay + 5} L{x + 2} {ay + 10} L{x + 9} {ay + 15}"/>')
    g.append('</g>')
    if by["enabler"]:
        g.append(f'<text x="450" y="{bot_y + 6}" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="21" fill="#1F1F1F">{LAYERS["enabler"][0]}</text>')
        n = len(by["enabler"])
        per = min(n, 4)
        rows = (n + per - 1) // per
        for i, a in enumerate(by["enabler"]):
            r, c = divmod(i, per)
            rowlen = per if r < rows - 1 else n - per * (rows - 1)
            bw = 200
            x0 = 450 - rowlen * (bw + 8) / 2 + 4
            g.append(box(x0 + c * (bw + 8), bot_y + 16 + r * 54, a[0], LAYERS["enabler"][1], bw))
        H = bot_y + 16 + rows * 54 + 6
        g[0] = f'<svg viewBox="0 0 900 {H}" role="img" aria-label="Everyone in {E(V["short"].lower())} and how they connect">'
    g.append('</svg>')
    return "".join(g)


def fig(svg, cap):
    return f'<figure class="vt-fig">{svg}<figcaption>{E(cap)}</figcaption></figure>'


GRADE = {"independent": ("Independent", "--mint-wash"), "company": ("Company-reported", "--butter-wash"),
         "vendor": ("Vendor claim", "--rose-wash"), "failure": ("Failure", "--peri-wash"),
         "none": ("No evidence found", "#fff"), "inference": ("Our inference", "--lilac-wash")}


def gbadge(k):
    n, w = GRADE[k]
    return f'<span class="vt-g" style="background:var({w})">{n}</span>'


def extras(V, n0):
    """Optional sections after the AI table. Returns (toc links, html)."""
    x = V.get("extra")
    if not x:
        return "", "", n0
    toc, out, n = "", "", n0
    if x.get("levers"):
        rows = "".join(f'<tr><td><span class="vt-badge" style="background:var({"--mint-wash" if k == "rev" else "--rose-wash"})">{"More money" if k == "rev" else "Lower cost"}</span></td>'
                       f'<td><b>{E(l)}</b></td><td>{E(h)}</td><td>{E(a)}</td><td>{gbadge(g)}</td></tr>' for k, l, h, a, g in x["levers"])
        toc += f'<a href="#levers">{n} Agents and the money</a>'
        out += f"""<section id="levers"><p class="eyebrow">{n} · Agents and the money</p><h2>Where agents can earn or save</h2>
<p>Every agent has to move one lever from section 2: more rooms sold, a higher rate, more extras, or a lower cost to serve. If you cannot name the lever, do not build the agent. Evidence labels say who measured the result.</p>
<div class="vt-table"><table><tr><th></th><th>Lever</th><th>How an agent moves it</th><th>Example agent</th><th>Evidence</th></tr>{rows}</table></div></section>
"""
        n += 1
    if x.get("cases"):
        rows = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td>{gbadge(g)}</td></tr>' for a, b, c, g in x["cases"])
        toc += f'<a href="#cases">{n} What others did</a>'
        out += f"""<section id="cases"><p class="eyebrow">{n} · What others did</p><h2>Agents and automation in real hotels</h2>
<p>From our <a href="#">research</a> of public sources. Almost every number below was published by the company or vendor that sold the tool. Read them as claims, not proof. We found no independent audit of any voice-AI revenue figure.</p>
<div class="vt-table"><table><tr><th>Who</th><th>What they did</th><th>Result reported</th><th>Evidence</th></tr>{rows}</table></div></section>
""".replace('<a href="#">research</a>', 'research')
        n += 1
    if x.get("caps"):
        rows = "".join(f'<tr><td><b>{E(a)}</b><small>{E(b)}</small></td><td>{E(c)}</td><td class="vt-idea">{E(d)}</td>'
                       f'<td><span class="vt-badge" style="background:var({READY[r][1]})">{READY[r][0]}</span></td></tr>' for a, b, c, d, r in x["caps"])
        toc += f'<a href="#caps">{n} What AI can do, and new ideas</a>'
        out += f"""<section id="caps"><p class="eyebrow">{n} · AI capabilities</p><h2>What AI can do, applied to a hotel</h2>
<p>Summarizing is one skill. A language model has about a dozen. For each, the column <b>Used today</b> is what hotels already do. The shaded column is <b>our new ideas</b>: untested, and meant as a starting list for a build.</p>
<div class="vt-table"><table><tr><th>Capability</th><th>Used today</th><th>New ideas (ours, untested)</th><th>Readiness</th></tr>{rows}</table></div></section>
"""
        n += 1
    if x.get("rooms"):
        r = x["rooms"]
        rows = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in r["rows"])
        cs = "".join(f"<li>{E(c)}</li>" for c in r["cautions"])
        toc += f'<a href="#rooms">{n} Empty rooms and last-minute</a>'
        out += f"""<section id="rooms"><p class="eyebrow">{n} · Empty rooms</p><h2>Attacking empty rooms, and where AI plugs in</h2>
<p>{E(r["intro"])}</p>
<div class="vt-table"><table><tr><th>Days before the night</th><th>What hotels do</th><th>Where AI plugs in</th></tr>{rows}</table></div>
<h3>Cautions</h3><ul>{cs}</ul></section>
"""
        n += 1
    return toc, out, n


def page(V, vs):
    n = V["name"]
    streams = "".join(f'<div class="vt-tile rev"><b>{E(a)}</b>Paid by: {E(b)}.<br>{E(c)}<small>{E(d)}</small></div>' for a, b, c, d in V["money"]["streams"])
    costs = "".join(f'<div class="vt-tile cost"><b>{E(a)}</b>{E(b)}</div>' for a, b in V["money"]["costs"])
    levers = "".join(f"<li>{E(x)}</li>" for x in V["money"]["levers"])
    actors = {k: [a for a in V["actors"] if a[1] == k] for k in LAYERS}
    arows = "".join(f'<tr><td><b>{E(a[0])}</b></td><td>{LAYERS[a[1]][0]}</td><td>{E(a[2])}</td></tr>' for k in LAYERS for a in actors[k])
    hard = "".join(f'<div class="vt-tile hard"><b>{i + 1}. {E(t)}</b>{E(d)}</div>' for i, (t, d) in enumerate(V["hard"]))
    ai_rows = ""
    for a, w, who, human, r in sorted(V["ai"], key=lambda x: list(READY).index(x[4])):
        nm, wash, _ = READY[r]
        ai_rows += (f'<tr><td><b>{E(a)}</b></td><td>{E(w)}</td><td>{E(who)}</td><td>{E(human)}</td>'
                    f'<td><span class="vt-badge" style="background:var({wash})">{nm}</span></td></tr>')
    ai_legend = " ".join(f'<span class="vt-badge" style="background:var({w})">{n_}</span> {E(d)}' for n_, w, d in READY.values())
    data = "".join(f'<div class="vt-tile data"><b>{E(a)}</b>{E(b)}<small>Lives in: {E(c)}</small></div>' for a, b, c in V["data"])
    xtoc, xhtml, nxt = extras(V, 7)
    others = " · ".join(f'<a href="{BASE}{o["id"]}/">{E(o["short"])}</a>' for o in vs if o["id"] != V["id"])
    ag = f'/ai-engineering/vertical-agents/{V["agents_slug"]}/'
    title = f"{n}: how it works, how it makes money, and where AI fits"
    desc = f"{n} in pictures: the steps, the money, every actor, the hardest problems, the data problems and the AI agents that are possible."
    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow"><a href="{BASE}">Vertical</a> · {E(V["short"])}</p><h1>{E(n)}</h1>
<p class="thesis">{E(V["tagline"])}</p>
<div class="vt-toc"><a href="#works">1 How it works</a><a href="#money">2 How it makes money</a><a href="#ecosystem">3 The whole ecosystem</a><a href="#hard">4 Hardest problems</a><a href="#data">5 Data problems</a><a href="#ai">6 Agentic AI</a>{xtoc}<a href="#start">{nxt} Where to start</a></div></div>

<section id="works"><p class="eyebrow">1 · How it works</p><h2>The steps, left to right</h2>
{fig(flow_svg(V), "The core loop of the industry. Each step hands work to the next.")}
</section>

<section id="money"><p class="eyebrow">2 · How it makes money</p><h2>Who pays, and where the money goes</h2>
<div class="vt-unit"><b>The unit of money:</b> {E(V["money"]["unit"])}</div>
<h3>Where revenue comes from</h3><div class="vt-tiles">{streams}</div>
<h3>Where the money goes</h3><div class="vt-tiles">{costs}</div>
<h3>The levers that move profit</h3><ul>{levers}</ul>
<p class="vt-fine">Shapes of business, not statistics. Exact numbers differ by country, size and year.</p></section>

<section id="ecosystem"><p class="eyebrow">3 · The whole ecosystem</p><h2>Everyone in the picture</h2>
{fig(eco_svg(V), "Solid arrows: money and orders flow left to right. Dashed arrows: goods, service and data flow back.")}
<div class="vt-table"><table><tr><th>Actor</th><th>Where they sit</th><th>What they do</th></tr>{arows}</table></div></section>

<section id="hard"><p class="eyebrow">4 · Hardest problems</p><h2>What makes this industry difficult</h2>
<div class="vt-tiles">{hard}</div></section>

<section id="data"><p class="eyebrow">5 · Data problems</p><h2>Why the data is a mess, and where</h2>
<p>Every AI idea below stands on data. These are the problems a data team meets first in this industry.</p>
<div class="vt-tiles">{data}</div>
<p>See also: <a href="/learn/data-systems/upstreams/">know your sources</a> and <a href="/learn/data-platform-architecture/">data platform architecture</a>.</p></section>

<section id="ai"><p class="eyebrow">6 · Agentic AI</p><h2>What agents could do here</h2>
<p>An agent does a whole task, not just one answer. Rules decide anything that a rule can decide, the model handles language, and a named person approves anything risky.</p>
<div class="vt-table"><table><tr><th>Agent</th><th>What it does</th><th>Who it helps</th><th>The human step</th><th>Readiness</th></tr>{ai_rows}</table></div>
<p class="vt-fine">{ai_legend}</p></section>

{xhtml}
<section id="start"><p class="eyebrow">{nxt} · Where to start</p><h2>Our plans for this industry</h2>
<div class="vt-note"><p>The products, sandboxes and the status of the agents we are building are on <a href="{ag}">AI agents for {E(V["short"].lower())}</a>. Pick the agent whose data is cleanest first: data problems above decide the order, not the model.</p></div>
<p>Want to work on it with us? Write to <a href="mailto:basant@cleandataengineering.ai?subject={E(V["short"])}%20vertical">basant@cleandataengineering.ai</a>.</p>
<p class="vt-fine">Product and company names belong to their owners. Listing one does not mean we are partners with, or endorsed by, its maker.</p></section>

<section><p class="eyebrow">More verticals</p><p>{others}</p></section>
</main>
"""
    return title, desc, body


def hub(vs):
    cards = "".join(f'<a class="vt-card" href="{BASE}{v["id"]}/"><h3>{E(v["short"])}</h3><p>{E(v["tagline"])}</p></a>' for v in vs)
    title = "Verticals: how each industry works, makes money and where AI fits"
    desc = "Ten industries explained in pictures: steps, money, every actor, hardest problems, data problems and agentic AI ideas."
    body = f"""<main class="wrap">
<div class="hero"><p class="eyebrow">Vertical</p><h1>Verticals</h1>
<p class="thesis">Before building an AI agent for an industry, <em>understand the industry</em>. Each page here follows the same seven parts, so you can compare industries side by side.</p></div>
<section><p class="eyebrow">The seven parts of every page</p>
<div class="vt-tiles"><div class="vt-tile"><b>1 How it works</b>The steps from start to finish.</div><div class="vt-tile"><b>2 How it makes money</b>Who pays, where it goes, what moves profit.</div><div class="vt-tile"><b>3 The ecosystem</b>One picture with every actor.</div><div class="vt-tile"><b>4 Hardest problems</b>What makes the industry difficult.</div><div class="vt-tile"><b>5 Data problems</b>Why the data is a mess, and where it lives.</div><div class="vt-tile"><b>6 Agentic AI</b>Which agents are possible, and how ready.</div><div class="vt-tile"><b>7 Where to start</b>Links to what we are building.</div></div></section>
<section><p class="eyebrow">Pick an industry</p><h2>{len(vs)} verticals</h2><div class="vt-cards">{cards}</div></section>
<section><div class="vt-note"><p>Looking for products, sandboxes and the status of our agents? That is <a href="/ai-engineering/vertical-agents/">AI agents by industry</a>. This section is the layer beneath it: the industry itself.</p></div></section>
</main>
"""
    return title, desc, body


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


def check(V):
    for k in ("flow", "money", "actors", "hard", "ai", "data"):
        assert V.get(k), f"{V['id']}: missing {k}"
    assert 5 <= len(V["flow"]) <= 7, f"{V['id']}: flow must have 5-7 steps"
    assert all(a[1] in LAYERS for a in V["actors"]), f"{V['id']}: bad actor layer"
    assert len(V["hard"]) >= 6 and len(V["data"]) >= 6 and len(V["ai"]) >= 6, f"{V['id']}: too few hard/data/ai items"
    assert all(a[4] in READY for a in V["ai"]), f"{V['id']}: bad readiness"
    assert len(V["actors"]) >= 10, f"{V['id']}: too few actors"


def main():
    vs = []
    for vid in ORDER:
        if (Path(__file__).parent / f"v_{vid}.py").exists():
            V = importlib.import_module(f"v_{vid}").V
            check(V)
            vs.append(V)
    write(OUT, f"https://cleandataengineering.ai{BASE}", *hub(vs))
    for V in vs:
        write(OUT / V["id"], f"https://cleandataengineering.ai{BASE}{V['id']}/", *page(V, vs))


if __name__ == "__main__":
    main()
