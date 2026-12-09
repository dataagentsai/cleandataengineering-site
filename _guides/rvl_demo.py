"""Two more pages: a Power BI dashboard demo (fact, dimensions, KPIs, slicers) and sample cost estimations.
The cost page runs the same model as the path simulator (_tools/rvl_sim/paths.js) with Node, so the two cannot disagree."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIM = ROOT / "_tools" / "rvl_sim"


def page_dashboard(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "dashboard-demo/"
    css = """<style>
.dash { border:1.5px solid #111; border-radius:12px; padding:12px 14px; background:#fff; margin:12px 0; }
.dash .dh { font-weight:700; font-size:18px; margin-bottom:8px; } .dash .dh span { font-weight:400; font-size:13px; color:#555; margin-left:8px; }
.dash .slic { display:flex; gap:14px; flex-wrap:wrap; margin-bottom:10px; } .dash .slic label { font-size:14px; }
.dash .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin:6px 0; } @media (max-width:700px){ .dash .kpis { grid-template-columns:repeat(2,1fr); } }
.dash .kpi { border:1.5px solid #111; border-radius:10px; padding:8px 10px; background:#FFF3D6; } .dash .kpi span { display:block; font-size:13px; } .dash .kpi b { font-size:22px; }
.dash .vis { display:flex; gap:20px; flex-wrap:wrap; } .dash h4 { margin:10px 0 2px; font-size:15px; }
.dash details.tp { border:1px dashed #555; border-radius:8px; padding:4px 8px; margin:6px 0; background:#f7f9fd; font-size:13.5px; } .dash details.tp pre { background:#fff; border:1px solid #ccc; padding:6px; overflow:auto; font-size:12.5px; }
.sumbox { border:1.5px solid #111; border-radius:10px; padding:8px 12px; background:#eaf6ef; margin:8px 0; }
</style>"""
    inner = css + f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Dashboard demo</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · see it work</p>
<h1>A Power BI report, opened up: KPIs, filters, fact and dimensions</h1>
<p class="lede">This is a small working report with a Sales fact table and Date, Product and Region dimensions. Change a filter and open the grey <b>Under the hood</b> box under any visual to see the DAX Power BI sends, the SQL it becomes in DirectQuery, who answers, and how much data is scanned at the <a href="{mod.BASE}power-bi-basics/#example">example volumes</a> (a 2-billion-row fact). Switch the storage mode and the engine to see the same page behave differently.</p>
<div class="sim"><div class="grid2">
<label>Storage mode<select id="d_mode"><option value="import">Import</option><option value="directquery">DirectQuery</option><option value="directlake">Direct Lake, warm</option><option value="directlakecold">Direct Lake, cold (first query)</option><option value="composite">Composite: Import aggregate + DirectQuery</option></select></label>
<label>Engine behind DirectQuery<select id="d_engine"><option value="redshift">Redshift Serverless</option><option value="databricks">Databricks SQL</option><option value="athena">Athena on S3 Tables</option></select></label></div>
<div id="dash"></div></div>
{sec("read", "What to notice", "Four things the demo shows", ul([
 "<b>One page is four or more queries.</b> The three visuals and the KPI row each send their own query. A real page has 20 visuals.",
 "<b>A slicer repeats them all.</b> In DirectQuery every slicer change sends the queries again; in Import and Direct Lake it costs nothing at the source.",
 "<b>The aggregate answers three visuals and misses one.</b> In the composite mode, month, category and the KPIs match the aggregate's grain and are answered from memory; Top 5 products is finer, so it falls through to the 2,000 M-row fact. That one visual decides how the page feels.",
 "<b>A filter on year prunes the scan.</b> Pick a single year and the scan drops to a fifth, because the fact is organised by date. Without that, the same click scans all five years.",
 "<b>Columns, not tables, are the unit.</b> Each visual touches only a few of the 20 fact columns; that is why column stores, Import and Direct Lake are fast."]))}
{sec("model", "The model behind it", "Fact, dimensions and the relationships", tb(["Table", "Role", "Key columns", "Example volume"], [
 ("Sales", "Fact: one row per order line", "date_key, product_key, region, amount, margin, order_id", "2,000,000,000 rows, about 200 GB"),
 ("Date", "Dimension", "date_key, month, year, fiscal period", "3,650 rows"),
 ("Product", "Dimension", "product_key, name, category", "200,000 rows"),
 ("Region", "Dimension (here a column on the fact)", "region name", "4 values"),
 ("Sales aggregate", "Summary at day by category by region", "date_key, category, region, amount, orders", "18,000,000 rows, about 2 GB")], last_v=False)
 + p("The report data on this page is generated and tiny (a few thousand rows); only the volume figures in the grey boxes come from the worked example. The measures are <b>Revenue</b> = SUM(Sales[Amount]), <b>Orders</b> = DISTINCTCOUNT(Sales[OrderID]), <b>AOV</b> = DIVIDE([Revenue],[Orders]) and <b>Margin %</b> = DIVIDE([Margin],[Revenue]). In Power BI they live in the semantic model; in Databricks they could live in a metric view. See <a href=\"" + mod.BASE + "power-bi-basics/#semantic\">the two semantic layers</a>."))}
<script src="dashboard.js"></script>"""
    return url, mod.shell("dashboard-demo/", "", inner, ""), []


def page_costs(mod):
    sec, p, ul, tb = mod.sec, mod.p, mod.ul, mod.tb
    url = mod.SITE + mod.BASE + "cost-examples/"
    try:
        data = json.loads(subprocess.run(["node", str(SIM / "dump_examples.js")], capture_output=True, text=True, check=True).stdout)
    except (OSError, subprocess.CalledProcessError, ValueError):
        data = None
    if not data:
        return url, mod.shell("cost-examples/", "", "<p>Cost examples need Node to build.</p>", ""), []
    names = {"small": "Small estate", "medium": "Medium estate (the worked example)", "large": "Large estate"}
    desc = {"small": "40 GB gold, a 300 M-row fact, 100 licensed and 40 daily viewers, a Fabric F32.",
            "medium": "206 GB gold, a 2,000 M-row fact, 500 licensed and 200 daily viewers, a Fabric F128.",
            "large": "2 TB gold, a 20,000 M-row fact, 5,000 licensed and 2,000 daily viewers, 6 refreshes a day, a Fabric F1024."}

    def money(x):
        return f"${x:,.0f}"

    blocks = ""
    for k in ("small", "medium", "large"):
        d = data[k]
        rows = []
        for r in sorted(d["rows"], key=lambda r: r["total"]):
            c = r["cost"]
            rows.append((r["id"] + " " + r["name"], money(c["storage"]), money(c["compute"] + c["scan"]), money(c["egress"]), money(c["fabric"]), money(c["gateway"]), f"{r['cross']:,.0f} GB", f"{r['visual']:.2f} s", r["status"], money(r["total"])))
        blocks += sec(k, names[k], names[k], p(desc[k] + f" About {d['queries']:,.0f} queries a month before caches.") + tb(["Path", "Storage", "Engine compute or scan", "Leaving AWS", "Fabric capacity", "Gateway", "GB leaving AWS", "Typical visual", "Evidence", "Month total"], rows, last_v=True))
    inner = f"""<p class="crumbs"><a href="/">Home</a> › <a href="{mod.BASE}">Redshift vs lakehouse</a> › Sample cost estimations</p>
<p class="eyebrow" style="margin-top:22px">Redshift vs lakehouse · sample numbers</p>
<h1>Sample cost estimations for every path</h1>
<p class="lede">Three sample estates, twelve paths each, from the same model as the <a href="{mod.BASE}paths-simulator/">path simulator</a>. It adds up storage, engine compute or scan charges, data leaving AWS and Fabric capacity, so you can see which line drives each path. <b>A model, not a quote</b>: list prices of December 2026 and stated assumptions; confirm before a decision. Cheapest first.</p>
<div class="box"><b>How to read the totals.</b> Power BI Pro licences are left out because a large Import model needs Premium per user or a capacity on every path, so including them would not compare like with like; tick the box in the simulator to add them. Direct Lake paths (B3, D1) carry a Fabric capacity line that the others do not, which is the real price of that mode. If the client already needs a Fabric capacity (for Copilot, a data agent, or large Import models), that line is shared, and the comparison shifts.</div>
{blocks}
{sec("read", "What the numbers say", "Five patterns (my analysis, from the model)", ul([
 "<b>Import is cheapest in engine terms</b> (A1, C1, B1): the source is read only at refresh, and only the changed fraction of the data is read when refreshes are incremental. Its costs are staleness and the size limits of the model.",
 "<b>DirectQuery costs come from keeping an engine awake</b> (A2, C2): at 200 daily viewers the warehouse hours, not the scan, are the bill. Athena DirectQuery (B2) is cheaper at this size but its scan charge has no ceiling; it grows with the large estate.",
 "<b>Direct Lake costs are the capacity</b> (B3, D1): about $5,000 a month for an F128 in the medium estate, regardless of how many clicks. Data leaving AWS is small when the shortcut cache is on, and larger without it (try it in the simulator).",
 "<b>Composite adds an aggregate refresh and a residual query load</b> (A3, C3): it is more expensive than pure Import and cheaper than a busy DirectQuery estate, and it is the only mode that handles very large facts without a capacity.",
 "<b>Size changes the ranking.</b> The large estate forces F1024 because the fact has 20,000 M rows (a table limit at 24,000 M); aggregating the gold table down would avoid that."]))}
{sec("limits", "What the estimates leave out", "Not included", ul(["ETL and ML compute, raw data storage, authoring licences, support plans, taxes, discounts, private connectivity, Fabric reservations.", "Cache effects inside Redshift, Databricks and Power BI beyond a single hit-rate figure.", "Peak-hour scale-out: concurrency scaling and extra clusters are not priced. The <a href=\"" + mod.BASE + "simulator/\">rush simulator</a> shows queueing separately."]))}"""
    return url, mod.shell("cost-examples/", "", inner, ""), []
