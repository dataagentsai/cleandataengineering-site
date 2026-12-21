"""The big search box on the top pages (the home page has its own, in index.html).

    python3 _site/hub_search.py        (nav.py runs it, so a regenerated page gets its box back)

Inserts a marked block right after the first <h1> inside <main> on each page in HUBS. Idempotent: the block between
<!--hub-search:start--> and <!--hub-search:end--> is replaced, never duplicated. The search itself is /search/search.js in
its in-page mode (a #sx-page element); the header script sends the top-bar Search button and the "/" key to this box.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUBS = ["learn", "concepts", "certifications", "paths", "platforms", "forward-deployed", "data-engineering", "leaders", "projects",
        "research", "writing", "problems", "ai-for-cause", "deep-tech", "how-we-work", "simulators", "papers", "mindset", "about"]
BLOCK = """<!--hub-search:start--><style>
  .homesearch { margin:14px 0 4px; max-width:760px; }
  .homesearch .sx-box { display:block; }
  .homesearch .sx-in { width:100%; box-sizing:border-box; font-size:19px; padding:14px 22px 14px 54px; border:1.5px solid var(--ink); border-radius:999px; background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%231F1F1F' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-4-4'/%3E%3C/svg%3E") no-repeat 20px center; box-shadow:0 2px 0 var(--ink); }
  .homesearch .sx-in:focus { box-shadow:0 3px 0 var(--accent); border-color:var(--accent); outline:none; }
  .homesearch .sx-chips { justify-content:flex-start; }
  .homesearch .sx-list { background:#fff; border-radius:16px; margin-top:8px; max-height:60vh; overflow-y:auto; }
  .homesearch .sx-list:not(:empty) { border:1.5px solid var(--rule-firm); box-shadow:0 6px 0 var(--rule); padding:6px; }
  .trysearch { font-size:14.5px; color:var(--muted); margin:6px 0 14px; }
  .trysearch button { font:inherit; font-size:14px; border:1.5px solid var(--rule-firm); background:#fff; border-radius:999px; padding:2px 12px; margin:3px 2px; cursor:pointer; color:var(--ink); }
  .trysearch button:hover { background:var(--peri-wash); border-color:var(--ink); }
  .topbar .sxbtn { display:none; }
</style>
<div id="sx-page" class="homesearch" role="search"></div>
<p class="trysearch" id="trysearch">Try: <button>delta vs iceberg</button><button>agent guardrails</button><button>databricks cost</button><button>data contracts</button><button>forward deployed engineer</button><button>which LLM to use</button></p>
<script src="/search/search.js"></script>
<script>(function(){var i=document.querySelector('.homesearch .sx-in');if(!i)return;i.placeholder='Search all the pages on this site, for example: skew, medallion, guardrails';
document.getElementById('trysearch').onclick=function(e){var b=e.target.closest('button');if(!b)return;i.value=b.textContent;i.dispatchEvent(new Event('input'));i.focus();};})();</script><!--hub-search:end-->"""


def main():
    done = 0
    for t in HUBS:
        p = ROOT / t / "index.html"
        if not p.is_file():
            continue
        h = p.read_text()
        if "<!--hub-search:start-->" in h:
            new = re.sub(r"<!--hub-search:start-->.*?<!--hub-search:end-->", lambda m: BLOCK, h, flags=re.S)
        else:
            m = re.search(r"<main[^>]*>", h)
            i = h.find("<h1", m.end()) if m else -1
            e = h.find("</h1>", i) if i > 0 else -1
            if e < 0 or 'id="sx-page"' in h[m.end():]:
                continue
            e += len("</h1>")
            new = h[:e] + "\n" + BLOCK + h[e:]
        if new != h:
            p.write_text(new)
            done += 1
    print("hub search box on", done, "pages (changed)")


if __name__ == "__main__":
    main()
