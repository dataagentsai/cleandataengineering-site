"""Drawing helpers for the team talk content files in _guides/talks/."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_paths"))
import learn_to_learn as L  # noqa: E402

BLUE, MINT, BUTTER, ROSE, LAV = L.BLUE, L.MINT, L.BUTTER, L.ROSE, L.LAV
svg, box, text, arrow = L.svg, L.box, L.text, L.arrow


def person(x, y, mood="smile"):
    """A stick person whose head is centred at (x, y)."""
    mouth = {"smile": f"M{x - 7},{y + 5} q7,7 14,0", "worry": f"M{x - 7},{y + 10} q7,-7 14,0", "flat": f"M{x - 6},{y + 7} l12,0"}[mood]
    return (f'<g fill="none" stroke="#111" stroke-width="1.8"><circle cx="{x}" cy="{y}" r="17" fill="#fff"/>'
            f'<path d="{mouth}"/><path d="M{x},{y + 17} v40 M{x - 22},{y + 32} h44 M{x},{y + 57} l-17,30 M{x},{y + 57} l17,30"/></g>'
            f'<circle cx="{x - 6}" cy="{y - 4}" r="2" fill="#111"/><circle cx="{x + 6}" cy="{y - 4}" r="2" fill="#111"/>')


def shape(d, fill="none", dash=False):
    return (f'<path d="{d}" fill="{fill}" stroke="#111" stroke-width="1.8"' + (' stroke-dasharray="6 4"' if dash else "") + "/>")


