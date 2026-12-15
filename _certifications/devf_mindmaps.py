"""Adds a drawn mind map above each "Mind map: which answer wins when" table in index.html.

    python3 _certifications/devf_mindmaps.py

The drawing is built from that line's own table: a hub with the deciding question, one amber box per "when the
stem says" signal, an arrow, and a green box with the answer that wins. It replaces any diagram it added before,
so it can be run again after the walkthrough is regenerated. Text is wrapped to fit its box.
"""
import html
import re
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parent / "certifications" / "claude-certified-developer" / "CCDV-F" / "Guide-Walkthrough" / "index.html"

# the question each mind map answers (short)
HUB = {
    "1.1": "Workflow or agent?", "1.2": "What must run every time?", "1.3": "Which pattern is missing?",
    "2.1": "What does the response tell us?", "2.2": "Where does the fault sit?", "2.3": "Where does the setting live?",
    "2.4": "Which errors do we retry?", "3.1": "How do we run it in a pipeline?", "3.2": "Skill, hook or plugin?",
    "4.1": "How do we trust the score?", "4.2": "Where does the fault start?", "5.1": "Which option fits the call?",
    "5.2": "Which tier, and why?", "5.3": "Where does the money go?", "6.1": "What stays in context?",
    "6.2": "How do we revise a prompt?", "6.3": "How do we parse safely?", "6.4": "How do we ground answers?",
    "7.1": "How do we stop injection?", "7.2": "What do we enforce in code?", "7.3": "Where does a key live?",
    "8.1": "Why is the tool misused?", "8.2": "How do we build and connect it?", "8.3": "Tool, Skill or MCP?",
}

SIG, PICK, HUBC = "#fff4d6", "#eaf6ef", "#eef3fb"
ARROW = ('<defs><marker id="mma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>')
CSS = ("<style>.mm{margin:14px 0 8px}.mm svg{display:block;width:100%;height:auto}.mm text{font-family:system-ui,-apple-system,"
       "'Segoe UI',Roboto,sans-serif;font-weight:600}.mm p{font-size:.85rem;color:var(--muted);text-align:center;margin:4px 0 0}</style>")
MARK = "<!--mm-->"


def clean(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).replace("’", "'").strip().rstrip(".")


def wrap(s, n):
    return textwrap.wrap(s, n, break_long_words=False) or [s]


def text_lines(x, y, h, lines, size, anchor="middle"):
    lh = size + 5
    y0 = y + h / 2 - (len(lines) - 1) * lh / 2 + size * 0.35
    return "".join(f'<text x="{x}" y="{y0 + i * lh:.0f}" text-anchor="{anchor}" font-size="{size}">{html.escape(t)}</text>' for i, t in enumerate(lines))


def drawing(id_, rows):
    sig_w, pick_w, sx, px, size = 330, 354, 232, 640, 18
    items = []
    for sig, pick in rows:
        a, b = wrap(sig, 32), wrap(pick, 34)
        h = max(len(a), len(b)) * (size + 5) + 22
        items.append((a, b, h))
    gap = 14
    total = sum(h for *_, h in items) + gap * (len(items) - 1) + 44 + 10
    hub_y = (total - 54) / 2 + 44
    out = [f'<svg viewBox="0 0 1000 {total:.0f}" role="img" aria-label="Mind map for {id_}: ' +
           html.escape(HUB[id_] + " " + " ".join(f"When the stem says {clean(s)}, pick {clean(p)}." for s, p in rows)) + '">', ARROW]
    out.append(f'<text x="{sx}" y="26" font-size="19" fill="#555">When the stem says</text><text x="{px}" y="26" font-size="19" fill="#555">Pick</text>')
    hub = wrap(HUB[id_], 13)
    hh = len(hub) * 26 + 34
    out.append(f'<rect x="6" y="{hub_y - hh / 2:.0f}" width="196" height="{hh}" rx="18" fill="{HUBC}" stroke="#111" stroke-width="2"/>')
    out.append(text_lines(104, hub_y - hh / 2, hh, hub, 21))
    y = 44
    for a, b, h in items:
        mid = y + h / 2
        out.append(f'<path d="M204,{hub_y:.0f} C222,{hub_y:.0f} 214,{mid:.0f} {sx - 4},{mid:.0f}" fill="none" stroke="#111" stroke-width="1.6"/>')
        out.append(f'<rect x="{sx}" y="{y}" width="{sig_w}" height="{h}" rx="10" fill="{SIG}" stroke="#111" stroke-width="1.6"/>')
        out.append(text_lines(sx + sig_w / 2, y, h, a, size))
        out.append(f'<line x1="{sx + sig_w + 2}" y1="{mid:.0f}" x2="{px - 4}" y2="{mid:.0f}" stroke="#111" stroke-width="2" marker-end="url(#mma)"/>')
        out.append(f'<rect x="{px}" y="{y}" width="{pick_w}" height="{h}" rx="10" fill="{PICK}" stroke="#111" stroke-width="1.6"/>')
        out.append(text_lines(px + pick_w / 2, y, h, b, size))
        y += h + gap
    out.append("</svg>")
    return "".join(out)


def main():
    s = PAGE.read_text()
    s = re.sub(re.escape(MARK) + r'<div class="mm">.*?</div>' + re.escape(MARK), "", s, flags=re.S)
    if CSS not in s:
        s = s.replace("</head>", CSS + "</head>", 1)
    done = 0

    def sub(m):
        nonlocal done
        id_, block = m.group(1), m.group(0)
        mm = re.search(r"(<h4>Mind map: which answer wins when</h4>)(<div class=\"tablewrap\"><table>.*?</table></div>)", block, flags=re.S)
        rows = re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td><td>.*?</td></tr>", mm.group(2), flags=re.S)
        rows = [(clean(a), clean(b)) for a, b in rows]
        fig = (f'{MARK}<div class="mm">{drawing(id_, rows)}<p>The same map as the table below: the stem signal on the left, the answer that wins on the right.</p></div>{MARK}')
        done += 1
        return block.replace(mm.group(0), mm.group(1) + fig + mm.group(2), 1)

    s = re.sub(r'<div class="line" id="l(\d\.\d)">.*?(?=<div class="line" id="l|<h2 id="d|<p><a href="\.\./D|\s*<p>Source:)', sub, s, flags=re.S)
    PAGE.write_text(s)
    print("diagrams:", done)


if __name__ == "__main__":
    main()
