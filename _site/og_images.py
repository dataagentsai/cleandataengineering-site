"""Draw a share picture (og:image) for every page, so a link on LinkedIn, WhatsApp or Slack shows what the page is about.

    python3 _site/og_images.py            # draw new or changed cards, then run _site/seo.py to point pages at them
    python3 _site/og_images.py --only writing/genie-metric-views/index.html   # one page
    python3 _site/og_images.py --force    # redraw everything
    python3 _site/og_images.py --force --list pages.txt   # redraw the pages listed in a file
    add --workers 1 to keep the Mac responsive (default 3 Chrome renders at once)

Each card is 1200 x 630: the page title and section on the left, the page's first hand-drawn figure on the right
(or the site illustration when the page has none). Cards are rendered by headless Chrome and saved as JPEG in
assets/og/<path>.jpg. assets/og/manifest.json keeps a hash per page, so only cards whose title or drawing
changed are drawn again. seo.py then sets each page's og:image to its card when one exists.
"""
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og"
MANIFEST = OUT / "manifest.json"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SECTIONS = ("writing/", "learn/", "paths/", "concepts/", "problems/", "projects/", "leaders/", "platforms/",
            "simulators/", "how-we-work/", "research/", "forward-deployed/", "data-engineering/", "ai-engineering/")
LABELS = {"writing": "Writing", "learn": "Learn", "paths": "Learning path", "concepts": "Key concept",
          "problems": "Hard problem", "projects": "Project", "leaders": "For leaders", "platforms": "Platforms",
          "simulators": "Simulators", "research": "Research", "forward-deployed": "Forward-deployed engineering",
          "data-engineering": "Data engineering", "ai-engineering": "AI engineering", "how-we-work": "How we work"}
VERSION = "3"  # bump to redraw every card after a layout change
WORKERS = 3


def card_name(rel):
    s = str(rel)
    s = s[: -len("index.html")] if s.endswith("index.html") else s
    s = s.strip("/").replace("/", "--").replace(".html", "") or "home"
    return s + ".jpg"


def pages():
    yield Path("index.html")
    for sec in SECTIONS:
        for p in sorted((ROOT / sec).rglob("index.html")):
            rel = p.relative_to(ROOT)
            if any(x.startswith((".", "_")) or x == "preview" for x in rel.parts):
                continue
            yield rel


def title_of(s):
    m = re.search(r'<meta property="og:title" content="([^"]*)"', s) or re.search(r"<title>(.*?)</title>", s, re.S)
    t = html.unescape(m.group(1).strip()) if m else ""
    return re.sub(r"\s*·\s*Clean Data Engineering\s*$", "", t)


def drawing_of(s):
    """The first hand-drawn figure on the page, as HTML, or ''. Captions are dropped."""
    body = s[s.find("<body"):] if "<body" in s else s
    m = re.search(r'<figure class="((?:drawing|diagram)[^"]*)">(.*?)</figure>', body, re.S)
    if m:  # keep the figure's class: the page scopes the drawing's colours to it
        inner = re.sub(r"<figcaption.*?</figcaption>", "", m.group(2), flags=re.S)
        return f'<figure class="{m.group(1)} ogfig">{inner}</figure>'
    for m in re.finditer(r"<svg\b[^>]*viewBox=\"0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)\"[^>]*>.*?</svg>", body, re.S):
        w, h = float(m.group(1)), float(m.group(2))
        if w >= 400 and h >= 160 and 'aria-hidden="true"' not in m.group(0)[:300]:
            return m.group(0)
    return ""


def styles_of(s):
    return "\n".join(re.findall(r"<style[^>]*>.*?</style>", s, re.S))


def desc_of(s):
    m = re.search(r'<meta (?:name="description"|property="og:description") content="([^"]*)"', s)
    d = html.unescape(m.group(1).strip()) if m else ""
    return d if len(d) <= 170 else d[:167].rsplit(" ", 1)[0] + "…"


WASH = {"learn": "#eef2fa", "concepts": "#eef8f3", "paths": "#fff7e3", "problems": "#fbf1f6", "writing": "#fbf1f6",
        "projects": "#fff7e3", "leaders": "#eef8f3"}


def label_of(rel):
    first = rel.parts[0]
    if str(rel) == "index.html":
        return "Free courses and simulators"
    return LABELS.get(first, first.replace("-", " ").capitalize())


def card_html(title, label, drawing, styles, desc="", wash="#eef2fa"):
    size = 66 if len(title) <= 34 else 56 if len(title) <= 58 else 46 if len(title) <= 90 else 38
    if not drawing:
        size = 76 if len(title) <= 34 else 64 if len(title) <= 60 else 54 if len(title) <= 90 else 44
        return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,600&family=Patrick+Hand&display=swap">
<style>
html, body {{ margin:0; width:1200px; height:630px; overflow:hidden; background:#fff; }}
.ogc {{ position:absolute; inset:34px; border:1.5px solid #1F1F1F; border-radius:28px 14px 32px 12px/14px 30px 12px 28px;
  background:{wash}; padding:46px 56px; box-sizing:border-box; display:flex; flex-direction:column; gap:22px; justify-content:center; }}
.lab {{ font:600 22px "DM Sans", sans-serif; letter-spacing:.08em; text-transform:uppercase; color:#5d6574; }}
h1 {{ font:400 {size}px/1.06 "Patrick Hand", cursive; color:#1F1F1F; margin:0; max-width:1020px; }}
p {{ font:400 26px/1.4 "DM Sans", sans-serif; color:#3D3D3D; margin:0; max-width:1000px; }}
.url {{ align-self:flex-start; font:600 22px "DM Sans", sans-serif; color:#3B4F8F; border:1.5px solid #1F1F1F;
  border-radius:255px 18px 225px 18px/18px 225px 18px 255px; padding:8px 20px; background:#fff; }}
</style></head><body><div class="ogc"><div class="lab">{html.escape(label)}</div><h1>{html.escape(title)}</h1>
{f"<p>{html.escape(desc)}</p>" if desc else ""}<div class="url">cleandataengineering.ai</div></div></body></html>"""
    art = f'<div class="art">{drawing}</div>'
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,600;9..40,700&family=Patrick+Hand&family=JetBrains+Mono:wght@500&display=swap">
{styles}
<style>
html, body {{ margin:0 !important; padding:0 !important; width:1200px !important; height:630px !important; overflow:hidden !important;
  background:#fff !important; display:block !important; }}
body > *:not(.ogc) {{ display:none !important; }}
.ogc {{ position:fixed; inset:0; display:flex; align-items:center; gap:30px; padding:0 48px; box-sizing:border-box; background:#fff; }}
.ogc .txt {{ flex:0 0 {470 if drawing else 560}px; display:flex; flex-direction:column; gap:22px; }}
.ogc .lab {{ font:600 22px "DM Sans", sans-serif; letter-spacing:.08em; text-transform:uppercase; color:#5d6574; }}
.ogc h1 {{ font:400 {size}px/1.08 "Patrick Hand", cursive; color:#1F1F1F; margin:0; }}
.ogc .url {{ align-self:flex-start; font:600 22px "DM Sans", sans-serif; color:#3B4F8F; border:1.5px solid #1F1F1F;
  border-radius:255px 18px 225px 18px/18px 225px 18px 255px; padding:8px 20px; background:#F1F4FB; }}
.ogc .art {{ flex:1; height:560px; display:flex; align-items:center; justify-content:center; min-width:0; }}
.ogc .art .ogfig {{ margin:0 !important; padding:0 !important; border:0 !important; background:none !important; width:100%; }}
.ogc .art svg:not([width="0"]), .ogc .art img {{ min-width:0 !important; width:100% !important; height:auto !important; max-height:540px !important; max-width:100% !important; }}
</style></head><body><div class="ogc"><div class="txt"><div class="lab">{html.escape(label)}</div>
<h1>{html.escape(title)}</h1><div class="url">cleandataengineering.ai</div></div>{art}</div></body></html>"""


def render(job):
    rel, doc, tmp = job
    src = tmp / (card_name(rel) + ".html")
    png = tmp / (card_name(rel) + ".png")
    src.write_text(doc)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1200,630", "--virtual-time-budget=4000", f"--screenshot={png}", f"file://{src}"],
                   capture_output=True, timeout=90)
    if not png.exists():
        return rel, False
    out = OUT / card_name(rel)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "78", str(png), "--out", str(out)],
                   capture_output=True)
    return rel, out.exists()


def main():
    force = "--force" in sys.argv
    only = {sys.argv[sys.argv.index("--only") + 1]} if "--only" in sys.argv else None
    if "--list" in sys.argv:  # a file of page paths, one per line
        only = set(Path(sys.argv[sys.argv.index("--list") + 1]).read_text().split())
    OUT.mkdir(parents=True, exist_ok=True)
    seen = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    tmp = Path(tempfile.mkdtemp(prefix="ogcards-"))
    jobs, keep = [], set()
    for rel in pages():
        if only and str(rel) not in only:
            continue
        s = (ROOT / rel).read_text(errors="ignore")
        if 'http-equiv="refresh"' in s[:2000]:
            continue
        title = title_of(s)
        if not title:
            continue
        drawing = drawing_of(s)
        desc = "" if drawing else desc_of(s)
        key = hashlib.sha1((VERSION + title + label_of(rel) + drawing + desc).encode()).hexdigest()[:16]
        keep.add(str(rel))
        if not force and seen.get(str(rel)) == key and (OUT / card_name(rel)).exists():
            continue
        jobs.append(((rel, card_html(title, label_of(rel), drawing, styles_of(s) if drawing else "", desc,
                                         WASH.get(rel.parts[0], "#eef2fa")), tmp), key))
    print(f"{len(keep)} pages, {len(jobs)} cards to draw")
    keys = {str(j[0]): k for j, k in jobs}
    done = fail = 0
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else WORKERS
    with ThreadPoolExecutor(workers) as ex:
        for rel, ok in ex.map(render, [j for j, _ in jobs]):
            if ok:
                seen[str(rel)] = keys[str(rel)]
                done += 1
            else:
                fail += 1
                print("  failed:", rel)
            if (done + fail) % 50 == 0:
                print(f"  {done + fail}/{len(jobs)}")
    if not only:  # forget pages that no longer exist, and their cards
        for rel in [r for r in seen if r not in keep]:
            (OUT / card_name(Path(rel))).unlink(missing_ok=True)
            del seen[rel]
    MANIFEST.write_text(json.dumps(seen, indent=0, sort_keys=True))
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"drawn {done}, failed {fail}; cards in assets/og/. Now run: python3 _site/seo.py")


if __name__ == "__main__":
    main()
