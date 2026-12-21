"""Weekly usage report for cleandataengineering.ai, from the GoatCounter API.

    python3 _site/usage_report.py                       # writes ~/cleandataengineering-usage-report.html
    python3 _site/usage_report.py --out /tmp/r.html --since 2026-11-01

Reads the API token from ~/.goatcounter-token (never stored in this repo). Counts are GoatCounter "visits":
one per page per session, no cookies, so they are not unique people.

Bot bursts: crawlers that run a real browser get counted. The report marks a (day, country) as a likely bot
burst when a country that is normally quiet (median under 4 a day) sends 15 or more visits in one day and that
day holds at least 60% of the country's total. Other countries whose whole total falls on that same day are
marked with it. "Real visits" = all visits minus marked ones; it is an estimate, and the report says so.
Past days' per-country counts are cached in ~/.cache/cde-usage/ so weekly runs make few calls.
"""
import collections
import datetime as dt
import html
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

API = "https://cleandataengineering.goatcounter.com/api/v0"
TOKEN = (Path.home() / ".goatcounter-token").read_text().strip()
CACHE = Path.home() / ".cache" / "cde-usage"
SEARCH = {"Google", "www.bing.com", "Bing", "duckduckgo.com", "DuckDuckGo", "search.yahoo.com", "Yahoo", "Ecosia", "www.ecosia.org", "yandex.ru", "Yandex"}
E = html.escape
ACC, MUTED, BOT, GRID = "#1f5fbf", "#9db7e0", "#e8a23a", "#e6e9ef"


def get(path, **q):
    qs = "&".join(f"{k}={v}" for k, v in q.items())
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "-H", f"Authorization: Bearer {TOKEN}", f"{API}{path}?{qs}"],
                           capture_output=True, text=True)
        try:
            return json.loads(r.stdout)
        except json.JSONDecodeError:
            time.sleep(2 + attempt * 3)  # the API rate-limits; back off and retry
    raise SystemExit(f"GoatCounter API failed for {path}: {r.stdout[:200]}")


def all_hits(start, end):
    out, seen = [], []
    while True:
        q = {"limit": 100, "start": start, "end": end}
        if seen:
            q["exclude_paths"] = ",".join(map(str, seen))
        d = get("/stats/hits", **q)
        for h in d["hits"]:
            out.append({"path": h["path"], "title": h["title"], "count": h["count"],
                        "daily": {s["day"]: s["daily"] for s in h["stats"] if s["daily"]}})
            seen.append(h["path_id"])
        if not d["more"]:
            return out
        time.sleep(0.5)


def stats(kind, start, end, limit=50):
    return get(f"/stats/{kind}", start=start, end=end, limit=limit)["stats"]


def country_day(day, today):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"loc-{day}.json"
    if f.exists() and day < (today - dt.timedelta(days=2)).isoformat():
        return json.loads(f.read_text())
    d = {s["id"]: s["count"] for s in stats("locations", day, day, 60)}
    f.write_text(json.dumps(d))
    time.sleep(0.4)
    return d


def find_bursts(by_day, names):
    tot = collections.Counter()
    for d in by_day.values():
        tot.update(d)
    marked = {}  # (day, country) -> reason
    for c in tot:
        series = [by_day[d].get(c, 0) for d in by_day]
        med = statistics.median(series) if series else 0  # quiet days count as 0, so a burst can't hide itself
        for day, d in by_day.items():
            n = d.get(c, 0)
            if n >= 15 and n >= 0.6 * tot[c] and med < 4:
                marked[(day, c)] = f"{n} visits from {names.get(c, c)} in one day ({n * 100 // tot[c]}% of all its visits)"
    for day in {d for d, _ in marked}:
        for c, n in by_day[day].items():
            if (day, c) not in marked and n >= 5 and n == tot[c]:
                marked[(day, c)] = f"{n} visits from {names.get(c, c)}, all on the same day as the burst above"
    return marked


def bars(rows, labelw=200, pct_of=None, maxn=10):
    rows = rows[:maxn]
    if not rows:
        return '<p class="note">Nothing yet.</p>'
    mx = max(v for _, v in rows) or 1
    W, rh = 560, 26
    s = [f'<svg viewBox="0 0 {W} {rh * len(rows) + 4}" role="img" aria-label="Bar chart">']
    for i, (name, v) in enumerate(rows):
        y = i * rh + 4
        w = (W - labelw - 90) * v / mx
        pct = f' <tspan class="pct">({v * 100 / pct_of:.0f}%)</tspan>' if pct_of else ""
        s.append(f'<text x="{labelw - 8}" y="{y + 15}" text-anchor="end" class="name">{E(str(name)[:32])}</text>'
                 f'<rect x="{labelw}" y="{y + 3}" width="{w:.1f}" height="16" fill="{ACC}" rx="2"/>'
                 f'<text x="{labelw + w + 6:.1f}" y="{y + 15}" class="val">{v}{pct}</text>')
    return "".join(s) + "</svg>"


def daily_chart(days, bot_by_day, today):
    W, H, L, R, T, B = 900, 250, 40, 12, 16, 34
    mx = max([d["visits"] for d in days] + [10])
    step = 10 ** max(1, len(str(int(mx))) - 1) // (2 if mx < 2 * 10 ** (len(str(int(mx))) - 1) else 1)
    top = ((mx // step) + 1) * step
    bw = (W - L - R) / len(days)
    y = lambda v: T + (H - T - B) * (1 - v / top)
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Daily visits with likely bot visits marked">']
    for v in range(0, int(top) + 1, int(step)):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}"/>'
                 f'<text x="{L - 6}" y="{y(v) + 4:.1f}" text-anchor="end" class="tick">{v}</text>')
    for i, d in enumerate(days):
        x, v, b = L + i * bw, d["visits"], min(bot_by_day.get(d["day"], 0), d["visits"])
        part = d["day"] == today.isoformat()
        s.append(f'<rect x="{x + 1:.1f}" y="{y(v - b):.1f}" width="{max(bw - 2, 1):.1f}" height="{y(0) - y(v - b):.1f}" '
                 f'fill="{MUTED if part else ACC}" rx="1.5"><title>{d["day"]}: {v} visits</title></rect>')
        if b:
            s.append(f'<rect x="{x + 1:.1f}" y="{y(v):.1f}" width="{max(bw - 2, 1):.1f}" height="{y(v - b) - y(v):.1f}" fill="{BOT}" rx="1.5">'
                     f'<title>{d["day"]}: about {b} likely bot visits</title></rect>')
        day = dt.date.fromisoformat(d["day"])
        if day.weekday() == 0:
            s.append(f'<text x="{x + bw / 2:.1f}" y="{H - 12}" text-anchor="middle" class="tick">{day.strftime("%-d %b")}</text>')
    return "".join(s) + "</svg>"


def main():
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1]) if "--out" in args else Path.home() / "cleandataengineering-usage-report.html"
    since = args[args.index("--since") + 1] if "--since" in args else "2026-11-01"
    today = dt.date.today()
    end = today.isoformat()
    last7 = [(today - dt.timedelta(days=i)).isoformat() for i in range(7, 0, -1)]   # 7 full days before today
    prev7 = [(today - dt.timedelta(days=i)).isoformat() for i in range(14, 7, -1)]

    tot = get("/stats/total", start=since, end=end)
    days = [{"day": s["day"], "visits": s["daily"]} for s in tot["stats"]]
    hits = all_hits(since, end)
    names = {}
    for s in stats("locations", since, end, 100):
        names[s["id"]] = s["name"]
    by_day = {d["day"]: country_day(d["day"], today) for d in days}
    marked = find_bursts(by_day, names)
    bot_by_day = collections.Counter()
    for (day, c) in marked:
        bot_by_day[day] += by_day[day].get(c, 0)

    vis = {d["day"]: d["visits"] for d in days}
    wk = lambda ds: sum(vis.get(d, 0) for d in ds)
    real = lambda ds: sum(max(vis.get(d, 0) - bot_by_day.get(d, 0), 0) for d in ds)
    l7s, l7e = last7[0], last7[-1]
    refs7 = stats("toprefs", l7s, l7e, 50)
    refs_all = stats("toprefs", since, end, 100)
    search7 = sum(r["count"] for r in refs7 if r["name"] in SEARCH)
    search_p = sum(r["count"] for r in stats("toprefs", prev7[0], prev7[-1], 50) if r["name"] in SEARCH)
    camp7 = [(r["name"], r["count"]) for r in refs7 if r.get("ref_scheme") == "c"]
    camp_all = [(r["name"], r["count"]) for r in refs_all if r.get("ref_scheme") == "c"]
    top7 = sorted(((sum(h["daily"].get(d, 0) for d in last7), h) for h in hits), key=lambda x: -x[0])
    top7 = [(n, h) for n, h in top7 if n][:20]
    posts = sorted(((sum(h["daily"].get(d, 0) for d in last7), h["count"], h) for h in hits
                    if h["path"].startswith("/writing/") and h["path"].strip("/") != "writing"), key=lambda x: -x[0])
    ctry7 = collections.Counter()
    for d in last7:
        ctry7.update(by_day.get(d, {}))

    weeks = collections.OrderedDict()
    for d in days:
        day = dt.date.fromisoformat(d["day"])
        w = (day - dt.timedelta(days=day.weekday())).isoformat()
        weeks.setdefault(w, [0, 0])
        weeks[w][0] += d["visits"]
        weeks[w][1] += min(bot_by_day.get(d["day"], 0), d["visits"])
    week_rows = "".join(f'<tr><td>{dt.date.fromisoformat(w).strftime("%-d %b %Y")}</td><td class="num">{a}</td>'
                        f'<td class="num">{b or ""}</td><td class="num"><b>{a - b}</b></td></tr>'
                        for w, (a, b) in reversed(weeks.items()))
    l, p = real(last7), real(prev7)
    chg = f'{(l - p) * 100 / p:+.0f}%' if p else "n/a"
    cls = "up" if l >= p else "down"
    page_rows = "".join(f'<tr><td class="num">{i + 1}</td><td><div class="pt">{E(h["title"].replace(" · Clean Data Engineering", ""))}</div>'
                        f'<div class="pp">{E(h["path"])}</div></td><td class="num">{n}</td><td class="num">{h["count"]}</td></tr>'
                        for i, (n, h) in enumerate(top7))
    post_rows = "".join(f'<tr><td><div class="pt">{E(h["title"].replace(" · Clean Data Engineering", ""))}</div>'
                        f'<div class="pp">{E(h["path"])}</div></td><td class="num">{n}</td><td class="num">{h["count"]}</td></tr>'
                        for n, _, h in posts[:25])
    burst_rows = "".join(f'<li><b>{dt.date.fromisoformat(d).strftime("%-d %b")}</b>: {E(r)}</li>'
                         for (d, c), r in sorted(marked.items()))

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>cleandataengineering.ai Usage Report</title>
<style>
:root {{ --fg:#1b2430; --muted:#5b6676; --line:#e3e7ee; --panel:#f7f9fc; --ok:#1d8a4e; --bad:#c2412d; color-scheme:light; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:#fff; color:var(--fg); font:15px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif; }}
.wrap {{ max-width:1080px; margin:0 auto; padding:30px max(16px, env(safe-area-inset-left)) 60px; }}
h1 {{ font-size:28px; margin:0 0 4px; }} h2 {{ font-size:18px; margin:32px 0 4px; }}
.sub, .note {{ color:var(--muted); font-size:14px; }} .note {{ margin:0 0 10px; max-width:82ch; }}
.tiles {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:14px; margin:18px 0 8px; }}
.tile {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:14px 16px; }}
.tile .k {{ font-size:12px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }}
.tile .v {{ font-size:28px; font-weight:600; font-variant-numeric:tabular-nums; }}
.tile .c {{ font-size:13px; color:var(--muted); }} .up {{ color:var(--ok); }} .down {{ color:var(--bad); }}
.grid2 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr)); gap:18px 34px; }} .grid2 > div {{ min-width:0; }}
svg {{ width:100%; height:auto; display:block; }} svg .tick {{ font-size:11px; fill:var(--muted); }}
svg .name {{ font-size:12.5px; fill:var(--fg); }} svg .val {{ font-size:12px; fill:var(--fg); }} svg .pct {{ fill:var(--muted); }}
.legend {{ font-size:12.5px; color:var(--muted); display:flex; gap:16px; flex-wrap:wrap; margin-top:6px; }}
.sw {{ display:inline-block; width:12px; height:10px; border-radius:2px; vertical-align:middle; margin-right:5px; }}
.tw {{ overflow-x:auto; }} table {{ border-collapse:collapse; width:100%; font-size:14px; }}
th {{ text-align:left; font-size:12px; text-transform:uppercase; letter-spacing:.05em; color:var(--muted); border-bottom:1px solid var(--line); padding:6px 8px; }}
td {{ border-bottom:1px solid var(--line); padding:6px 8px; vertical-align:top; }} td.num, th.num {{ text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }}
.pt {{ font-weight:500; }} .pp {{ color:var(--muted); font-size:12.5px; font-family:ui-monospace, Menlo, monospace; word-break:break-all; }}
.box {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:12px 18px; margin-top:28px; font-size:14px; }}
</style></head><body><div class="wrap">
<h1>cleandataengineering.ai usage report</h1>
<p class="sub">Generated {today.strftime("%-d %b %Y")} · data since {dt.date.fromisoformat(since).strftime("%-d %b %Y")} · "this week" = {dt.date.fromisoformat(l7s).strftime("%-d %b")} to {dt.date.fromisoformat(l7e).strftime("%-d %b")} · source: GoatCounter</p>
<div class="tiles">
 <div class="tile"><div class="k">Real visits this week</div><div class="v">{l}</div><div class="c"><span class="{cls}">{chg}</span> vs the week before ({p})</div></div>
 <div class="tile"><div class="k">From search engines</div><div class="v">{search7}</div><div class="c">this week; week before {search_p}</div></div>
 <div class="tile"><div class="k">From tagged links</div><div class="v">{sum(v for _, v in camp7)}</div><div class="c">this week, from utm_source links</div></div>
 <div class="tile"><div class="k">Likely bot visits</div><div class="v">{sum(bot_by_day.get(d, 0) for d in last7)}</div><div class="c">this week, left out of real visits</div></div>
 <div class="tile"><div class="k">All visits since start</div><div class="v">{sum(vis.values()):,}</div><div class="c">{len(hits)} pages visited</div></div>
</div>
<h2>Daily visits</h2>
<p class="note">Orange is the part of a day's visits from a marked bot burst (see the list at the end). Today's partial day is pale.</p>
{daily_chart(days, bot_by_day, today)}
<div class="legend"><span><span class="sw" style="background:{ACC}"></span>Real visits</span><span><span class="sw" style="background:{BOT}"></span>Likely bot burst</span></div>
<div class="grid2">
 <div><h2>Weeks</h2><div class="tw"><table><thead><tr><th>Week of</th><th class="num">All</th><th class="num">Bots</th><th class="num">Real</th></tr></thead><tbody>{week_rows}</tbody></table></div></div>
 <div><h2>Tagged links (campaigns)</h2><p class="note">Visits that arrived on a link with utm_source, this week and since the start. ChatGPT tags its own links.</p>
  {bars(camp7, 160)}<p class="note" style="margin-top:12px">Since the start:</p>{bars(camp_all, 160)}</div>
</div>
<h2>Top pages this week</h2>
<div class="tw"><table><thead><tr><th class="num">#</th><th>Page</th><th class="num">This week</th><th class="num">Since start</th></tr></thead><tbody>{page_rows}</tbody></table></div>
<h2>Articles (/writing/)</h2>
<p class="note">Every article with at least one visit, sorted by this week's visits.</p>
<div class="tw"><table><thead><tr><th>Article</th><th class="num">This week</th><th class="num">Since start</th></tr></thead><tbody>{post_rows or '<tr><td colspan="3">No article visits yet.</td></tr>'}</tbody></table></div>
<div class="grid2">
 <div><h2>Where readers came from this week</h2>{bars([(r["name"] or "Direct or unknown", r["count"]) for r in refs7], 180)}</div>
 <div><h2>Countries this week</h2>{bars([(names.get(c, c), n) for c, n in ctry7.most_common(10)], 150, sum(ctry7.values()) or 1)}</div>
</div>
<div class="box"><b>Likely bot bursts</b> (left out of "real visits")<ul>{burst_rows or "<li>None found.</li>"}</ul>
How a burst is marked: a country that is normally quiet sends 15 or more visits in one day, and that day holds most of its visits. This is an estimate. GoatCounter keeps no IP addresses, so it cannot be proved either way.
Your own visits are only left out if you opened <code>cleandataengineering.ai/#toggle-goatcounter</code> in each browser.</div>
</div></body></html>"""
    out.write_text(page)
    print(f"wrote {out}: real visits this week {l} ({chg}), search {search7}, tagged {sum(v for _, v in camp7)}, "
          f"bursts marked {len(marked)}")


if __name__ == "__main__":
    main()
