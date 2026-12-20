"""Drawing kit for the Software Factories pages: the helpers and styles of spec_driven.py, copied so
these pages do not import that file. Keep in step by hand if the kit changes."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_site"))
import illustrations as I  # noqa: E402

SRC = (ROOT / "mindset" / "index.html").read_text()
INK = "#1F1F1F"
WASH = dict(peri="#E4EAF8", butter="#FFF0CC", rose="#F8E1EC", mint="#DDF0E4", lilac="#ECE5F8", sky="#E0F1F7")

CSS = """
  .sd-answer { background:var(--butter-wash); border:var(--line); border-radius:var(--wob); padding:16px 22px; margin:22px 0; }
  .sd-answer p { margin:6px 0; }
  .sd-fig { border:var(--line); border-radius:var(--wob); padding:18px; margin:18px 0; background:#fff; }
  .sd-fig svg { width:100%; height:auto; display:block; }
  .sd-fig figcaption { font-size:14px; color:var(--muted); margin-top:8px; }
  .sd-table { overflow-x:auto; margin:10px 0 0; }
  .sd-table table { border-collapse:collapse; width:100%; font-size:15px; }
  .sd-table th, .sd-table td { border-bottom:1px solid var(--rule-firm); padding:9px 10px; text-align:left; vertical-align:top; }
  .sd-table th { background:var(--surface-2); font-weight:700; }
  .sd-cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:16px; margin-top:16px; }
  .sd-card { border:var(--line); border-radius:var(--wob); padding:14px 18px; background:var(--mint-wash); }
  .sd-card.peri { background:var(--peri-wash); } .sd-card.rose { background:var(--rose-wash); }
  .sd-card.butter { background:var(--butter-wash); } .sd-card.lilac { background:var(--lilac-wash); }
  .sd-card h3 { font-size:23px; margin:0 0 4px; line-height:1.15; }
  .sd-card p { margin:7px 0; font-size:15px; }
  .sd-card .lbl { display:block; font-size:11.5px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; color:var(--faint); }
  .sd-check { list-style:none; padding:0; margin:14px 0; border:var(--line); border-radius:16px; background:#fff; }
  .sd-check li { display:grid; grid-template-columns:28px 1fr; gap:6px 10px; padding:10px 16px; border-bottom:1px dashed var(--rule-firm); font-size:15px; }
  .sd-check li:last-child { border-bottom:0; }
  .sd-check .box { width:18px; height:18px; border:1.5px solid var(--ink); border-radius:5px; margin-top:2px; background:var(--mint-wash); text-align:center; line-height:15px; font-size:13px; font-weight:700; }
  .sd-check .from { grid-column:2; font-size:13px; color:var(--muted); }
  .sd-steps { counter-reset:s; list-style:none; padding:0; display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px; }
  .sd-steps li { border:var(--line); border-radius:var(--wob); padding:14px 18px; background:var(--sky-wash); }
  .sd-steps li h3 { font-size:23px; margin:0 0 6px; }
  .sd-steps li p { margin:6px 0; font-size:15px; }
  .sd-qa h3 { font-size:21px; margin:18px 0 4px; }
  .sd-qa p { margin:4px 0 10px; }
"""
# ---------------------------------------------------------------- drawing helpers
def rough(n):
    return (f'<filter id="rough{n}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="{n}"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="2"/></filter>'
            f'<marker id="ah{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M1,1 L9,5 L1,9" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/></marker>')


def svg(n, w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{I.STYLE}{rough(n)}</defs>{body}</svg>')


def box(n, x, y, w, h, fill, r=14):
    """Pastel pencil fill offset under a hand-drawn outline."""
    return (f'<rect x="{x + 5}" y="{y + 5}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{INK}" stroke-width="1.6" filter="url(#rough{n})"/>')


def t(x, y, s, size=14, hand=False, anchor="middle", bold=False, fill=INK):
    fam = "Patrick Hand, cursive" if hand else "DM Sans, sans-serif"
    wt = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{wt}>{s}</text>'


def arrow(n, d, dash=False):
    da = ' stroke-dasharray="6 6"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"{da} marker-end="url(#ah{n})"/>'


def paper(x, y, w, h, tab):
    lines = "".join(f'<line x1="{x + 9}" y1="{y + 22 + i * 10}" x2="{x + w - 9 - (i % 2) * 10}" y2="{y + 22 + i * 10}" stroke="#B9B6CC" stroke-width="1.6"/>'
                    for i in range(int((h - 28) / 10)))
    return (f'<path d="M{x},{y} L{x + w - 12},{y} L{x + w},{y + 12} L{x + w},{y + h} L{x},{y + h} Z" fill="#fff" class="o"/>'
            f'<rect x="{x + 8}" y="{y + 7}" width="{w * .45}" height="7" rx="3" fill="{tab}"/>{lines}')


def num(x, y, k):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="{I.PAL["yellow"]}" class="o"/>' + t(x, y + 5, k, 15, bold=True)

