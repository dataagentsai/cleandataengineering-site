"""Data platform and database migrations: /learn/data-migrations/.

    python3 _guides/migrations.py

Real, publicly documented moves from platform A to platform B, with the reason the company gave and a link
to the source. Data lives in migrations_data.py; every row there was read against its source page.
"""
import importlib.util
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_paths"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
spec = importlib.util.spec_from_file_location("writing_build", ROOT / "_writing" / "build.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
from diagrams import arrow, box, svg, text  # noqa: E402
from migrations_data import KINDS, ROWS, TAGS  # noqa: E402

E = wb.E
SITE = wb.SITE
URL = f"{SITE}/learn/data-migrations/"
CHECKED = "24 December 2026"

CSS = """<style>
  .crumbs { font-size:13.5px; color:var(--faint); margin:28px 0 0; } .crumbs a { color:var(--muted); }
  .lede { font-size:20px; color:var(--ink-soft); }
  .diagram { margin:18px 0; border:var(--line); border-radius:var(--wob); padding:14px 16px; background:#fff; overflow-x:auto; }
  .diagram svg { width:100%; min-width:640px; height:auto; display:block; } .diagram text { font-family:var(--hand); }
  .diagram figcaption { font-size:13.5px; color:var(--muted); margin-top:6px; }
  .callout { border:var(--line); border-radius:var(--wob); padding:12px 18px; margin:16px 0; background:var(--butter-wash); font-size:15.5px; }
  .callout b { font-family:var(--hand); font-size:20px; }
  .why { margin:14px 0 6px; } .why .bar { display:grid; grid-template-columns:210px 1fr 40px; gap:10px; align-items:center; margin:5px 0; font-size:15px; cursor:pointer; background:none; border:0; width:100%; text-align:left; padding:0; font-family:inherit; color:inherit; }
  .why .track { height:16px; border:1.5px solid var(--ink); border-radius:999px; background:#fff; overflow:hidden; }
  .why .fill { height:100%; background:var(--peri, #A3B5DF); } .why .n { font-family:var(--mono); font-size:13px; color:var(--faint); }
  .why .bar:hover b, .why .bar.on b { text-decoration:underline; }
  .chips { display:flex; flex-wrap:wrap; gap:8px; margin:8px 0 4px; align-items:center; } .chips .lab { font-size:12px; letter-spacing:.08em; text-transform:uppercase; color:var(--faint); min-width:70px; }
  .chips button { font:inherit; font-size:14px; border:1.5px solid var(--ink); border-radius:999px; padding:2px 12px; background:#fff; color:var(--ink); cursor:pointer; }
  .chips button.on { background:var(--butter, #FFD98A); color:#1a1a1a; font-weight:600; }
  .chips input { font:inherit; font-size:14px; border:1.5px solid var(--ink); border-radius:999px; padding:3px 14px; min-width:220px; }
  .count { font-size:14px; color:var(--muted); margin:10px 0; }
  .mig { border:var(--line); border-radius:var(--wob); padding:14px 20px; margin:12px 0; background:#fff; }
  .mig.k-warehouse { background:var(--peri-wash, #F1F4FB); } .mig.k-database { background:var(--rose-wash, #FCF2F7); }
  .mig.k-pipeline { background:var(--mint-wash, #F0F8F3); } .mig.k-hosting { background:var(--butter-wash, #FFF8E8); }
  .mig .top { display:flex; flex-wrap:wrap; gap:6px 12px; align-items:baseline; justify-content:space-between; }
  .mig h3 { font-size:25px; margin:0; } .mig .yr { font-family:var(--mono); font-size:13px; color:var(--faint); }
  .mig .path { font-size:17px; margin:2px 0 8px; } .mig .path b { font-weight:700; } .mig .path .ar { font-family:var(--hand); font-size:22px; padding:0 6px; }
  .mig ul { margin:4px 0 8px; padding-left:20px; font-size:15px; } .mig li { margin:2px 0; }
  .mig .lab { font-size:11.5px; letter-spacing:.08em; text-transform:uppercase; color:var(--faint); font-weight:700; }
  .mig .out { font-size:15px; margin:6px 0; } .mig .src { font-size:14px; margin-top:8px; } .mig .src .caveat { color:var(--faint); }
  .mig .tags { display:flex; flex-wrap:wrap; gap:6px; margin-top:8px; } .mig .tags span { font-size:12.5px; border:1.5px solid var(--ink); border-radius:999px; padding:0 9px; background:#fff; }
  .note { font-size:14px; color:var(--faint); }
  .care li { margin:6px 0; }
  @media (max-width:640px) { .why .bar { grid-template-columns:130px 1fr 30px; } }
</style>"""

JS = """<script>
(function(){
  var kind='all', tag='all', q='';
  var cards=[].slice.call(document.querySelectorAll('.mig'));
  function apply(){
    var n=0;
    cards.forEach(function(c){
      var ok=(kind==='all'||c.dataset.kind===kind)&&(tag==='all'||(' '+c.dataset.tags+' ').indexOf(' '+tag+' ')>-1)&&(!q||c.textContent.toLowerCase().indexOf(q)>-1);
      c.hidden=!ok; if(ok)n++;
    });
    document.getElementById('count').textContent='Showing '+n+' of '+cards.length+' migrations';
    [].forEach.call(document.querySelectorAll('[data-kind-btn]'),function(b){b.classList.toggle('on',b.dataset.kindBtn===kind);});
    [].forEach.call(document.querySelectorAll('[data-tag-btn]'),function(b){b.classList.toggle('on',b.dataset.tagBtn===tag);});
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest('[data-kind-btn],[data-tag-btn]'); if(!b) return;
    if(b.dataset.kindBtn){kind=b.dataset.kindBtn;} else {tag=(tag===b.dataset.tagBtn&&b.classList.contains('bar'))?'all':b.dataset.tagBtn;
      if(b.classList.contains('bar')){var l=document.getElementById('list'); if(l) l.scrollIntoView({behavior:'smooth'});}}
    apply();
  });
  document.getElementById('q').addEventListener('input',function(e){q=e.target.value.toLowerCase().trim();apply();});
  apply();
})();
</script>"""


def picture():
    b = ""
    b += box(20, 22, 200, 96, "Platform A", "what the team\nhad been running", "rose")
    b += arrow(222, 70, 392, 70, "the reason")
    b += box(394, 22, 200, 96, "Platform B", "what the team\nmoved to", "mint")
    b += text(700, 54, "cost  ·  scale  ·  speed", 17)
    b += text(700, 78, "operations  ·  fit  ·  lock-in", 17)
    b += text(700, 102, "fewer tools  ·  end of support", 17)
    b += text(400, 150, "Every card below is one real move, in the company's own words, with the link.", 15)
    return svg(900, 165, b, "Platform A, an arrow labelled the reason, and platform B, with the common reasons listed beside them."), \
        "A migration in one picture: the team leaves A for B because of one or more reasons. This page collects the reasons, as the companies themselves gave them."


def card(r):
    tags = "".join(f"<span>{E(TAGS[t])}</span>" for t in r["tags"])
    why = "".join(f"<li>{E(w)}</li>" for w in r["why"])
    year = f'<span class="yr">{E(r["year"])}</span>' if r["year"] else ""
    out = f'<p class="out"><span class="lab">What happened</span><br>{E(r["out"])}</p>' if r["out"] else ""
    caveat = f' <span class="caveat">· {E(r["note"])}</span>' if r["note"] else ""
    return f"""<article class="mig k-{r['kind']}" data-kind="{r['kind']}" data-tags="{' '.join(r['tags'])}">
<div class="top"><h3>{E(r['company'])}</h3>{year}</div>
<p class="path"><b>{E(r['frm'])}</b><span class="ar">&rarr;</span><b>{E(r['to'])}</b></p>
<span class="lab">Why they said they moved</span><ul>{why}</ul>{out}
<p class="src">Source: <a href="{E(r['url'])}" rel="noopener">{E(r['src'])}</a>{caveat}</p>
<div class="tags">{tags}</div></article>"""


def page():
    d_svg, d_cap = picture()
    counts = Counter(t for r in ROWS for t in r["tags"])
    top = max(counts.values())
    bars = "".join(
        f'<button class="bar" data-tag-btn="{k}" title="Show only these"><b>{E(TAGS[k])}</b>'
        f'<span class="track"><span class="fill" style="display:block;width:{round(100 * counts[k] / top)}%"></span></span><span class="n">{counts[k]}</span></button>'
        for k in sorted(counts, key=lambda k: -counts[k]))
    kinds = "".join(f'<button data-kind-btn="{k}">{E(v)}</button>' for k, v in KINDS.items())
    cards = "".join(card(r) for r in ROWS)
    vendor = sum(1 for r in ROWS if r["src"] in ("Customer story", "Vendor blog", "Vendor case study", "Project blog"))
    body = f"""<p class="crumbs"><a href="/">Home</a> › <a href="/learn/">Learn</a> › Data platform and database migrations</p>
<p class="eyebrow" style="margin-top:22px">Data engineering · research · checked {CHECKED}</p>
<h1>Who moved from what to what, and why</h1>
<p class="lede">{len(ROWS)} real migrations between data platforms and databases, each with the reason the company gave, what changed, and a link to where they said it. Warehouses and lakehouses, operational databases, pipelines and BI.</p>
<figure class="diagram">{d_svg}<figcaption>{E(d_cap)}</figcaption></figure>

<div class="callout"><b>How this page was built.</b> Each entry comes from a page that was opened and read: the company's own engineering blog where one exists, otherwise a customer story published by the vendor. Reasons are kept close to the source's own words. Anything a page did not say is left blank, not guessed. Where a page is undated, the year is marked "c.".</div>
<div class="callout"><b>A gap to know about.</b> Databricks to Microsoft Fabric is the pair most people ask about, and this page has no named company for it. The only Fabric cases that could be verified are from Azure Synapse. Consultancy write-ups about Databricks to Fabric exist, but they describe unnamed clients, and a Microsoft community post about one shipping company could not be opened by the tools used, so none of them are listed.</div>

<h2>Why companies move</h2>
<p>Our own reading of the stated reasons, counted across all {len(ROWS)} entries. One move often has several reasons. Click a bar to see those cases.</p>
<div class="why">{bars}</div>
<p class="note">Cost is the most common reason given, but it is also the easiest one to say in public. The reasons that decide a move in practice, such as a team that already knows one engine, rarely make it into a blog post.</p>

<h2 id="list">The migrations</h2>
<div class="chips"><span class="lab">Type</span><button data-kind-btn="all" class="on">All</button>{kinds}</div>
<div class="chips"><span class="lab">Reason</span><button data-tag-btn="all" class="on">Any</button>{"".join(f'<button data-tag-btn="{k}">{E(v)}</button>' for k, v in TAGS.items())}</div>
<div class="chips"><span class="lab">Search</span><input id="q" type="search" placeholder="Snowflake, Postgres, ClickHouse..." aria-label="Search migrations"></div>
<p class="count" id="count"></p>
{cards}

<h2>Read these with care</h2>
<ul class="care">
<li><b>Most of these are success stories.</b> Teams write up moves that went well. Moves that were abandoned, or that cost more than expected, are rarely published.</li>
<li><b>{vendor} of {len(ROWS)} are published by a vendor</b> of the product the company moved to, or by a project that promotes it. Their figures are self-reported. Each card names the publisher.</li>
<li><b>A reason is not a verdict.</b> Uber's move from Postgres to MySQL was about one workload and one era of Postgres. It does not show that one database beats the other.</li>
<li><b>Numbers do not transfer.</b> A saving of 50% depends on what the team ran before. Several teams saved money mostly by fixing a mismatch, such as running analytics on a transactional database.</li>
<li><b>Direction depends on the workload.</b> The same pair appears in both directions on this page (Databricks to Snowflake, and Snowflake to Databricks). Both are right for their own workload.</li>
</ul>

<h2>What would add to this list</h2>
<p>Missing pairs that were searched for and not found with a readable first-party source: Databricks to Fabric, Looker or Tableau to Power BI, Kafka to Kinesis or Pulsar, Redis to Valkey, SQL Server to Postgres, and Delta to Iceberg. If you know a public write-up, email it to the address on the <a href="/about/">About</a> page and it will be read and added.</p>
""" + JS
    head = CSS
    desc = (f"{len(ROWS)} real data platform and database migrations, such as Postgres to MySQL, Snowflake to ClickHouse and Synapse to Fabric, "
            "with the reason each company gave and a link to the source.")
    return wb.page("Data platform and database migrations: who moved from what to what, and why", desc, URL, body, head)


def main():
    out = ROOT / "learn" / "data-migrations"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("migrations page ->", out, f"({len(ROWS)} rows)")


if __name__ == "__main__":
    main()
