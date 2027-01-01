"""Databricks end to end, design first: /learn/databricks-end-to-end/.

    python3 _guides/databricks_end_to_end.py

A small investment-data platform on Databricks Free Edition, driven by metadata,
explained mostly with pictures, ending in interview practice. All data is made up.
Code: ~/investment-lakehouse (public repo dataagentsai/investment-lakehouse).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import components as C  # noqa: E402
import medallion as M  # noqa: E402  (page CSS)
from diagrams import FILL, arrow, box, svg, text  # noqa: E402

wb, E, ROOT = M.wb, M.E, M.ROOT
URL = f"{wb.SITE}/learn/databricks-end-to-end/"
REPO = "https://github.com/dataagentsai/investment-lakehouse"


def fig(s, cap):
    return f'<figure class="diagram">{s}<figcaption>{cap}</figcaption></figure>'


def flow(items, cap, w=160, h=84, gap=34):
    b, x = "", 10
    for i, (t, s, f) in enumerate(items):
        b += box(x, 14, w, h, t, s, f)
        if i < len(items) - 1:
            b += arrow(x + w + 2, 14 + h / 2, x + w + gap - 4, 14 + h / 2)
        x += w + gap
    return fig(svg(x - gap + 10, h + 28, b, cap), cap)


def big_picture():
    """The whole platform top to bottom: sources, folders, formats, transformations and what Unity Catalog holds."""
    out = []

    def panel(y, h, fill, dashed=False, x=190, w=640):
        dash = ' stroke-dasharray="7 5"' if dashed else ""
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{FILL[fill]}" stroke="#1F1F1F" stroke-width="1.4"{dash}/>')

    def label(y, title, sub=""):
        out.append(text(22, y, title, 20, "start", "#1F1F1F") + (text(22, y + 20, sub, 14, "start") if sub else ""))

    def step(y, lines):
        out.append(arrow(510, y, 510, y + 20))
        panel(y + 22, 14 + 20 * len(lines), "white", True)
        for i, line in enumerate(lines):
            out.append(text(510, y + 43 + i * 20, line, 16, fill="#1F1F1F"))
        out.append(arrow(510, y + 38 + 20 * len(lines), 510, y + 62 + 20 * len(lines)))

    # the Unity Catalog boundary, drawn first so everything inside sits on top of it
    out.append('<rect x="8" y="176" width="1044" height="864" rx="18" fill="#F1F4FB" fill-opacity="0.45" stroke="#3B4FA0" stroke-width="2.6"/>')
    out.append(text(1036, 202, "Unity Catalog: invest", 19, "end", "#3B4FA0"))

    label(34, "Sources", "outside")
    for i, (name, kind) in enumerate([("Bloomberg", "file, CSV"), ("Refinitiv", "API, JSON"), ("Account master", "database"),
                                      ("ICE", "file, CSV"), ("Custodians", "file, CSV")]):
        out.append(box(190 + i * 130, 10, 120, 58, name, kind, "grey"))
    step(70, ["Ingestors: copy, call or query, then write a file.", "No values are changed."])
    out.append(box(850, 82, 200, 72, "Postgres", "metadata store:\nwhat to pull, run log", "lilac"))
    out.append(arrow(848, 118, 834, 118))

    out.append(arrow(510, 172, 510, 188))
    label(226, "Drop point", "volume (files)")
    panel(190, 176, "white", w=640)
    out.append(text(206, 214, "ADLS Gen2:  landing/invest/<source>/<dataset>/<yyyy>/<mm>/<dd>/", 15, "start", "#1F1F1F"))
    for i, (path, name) in enumerate([("bloomberg/securities/2026/03/02/", "securities.csv"), ("refinitiv/securities/2026/03/02/", "securities.json"),
                                      ("account_master/accounts/2026/03/02/", "accounts.parquet"), ("ice/prices/2026/03/02/", "prices.csv"),
                                      ("custodian/positions/2026/03/02/", "positions.csv")]):
        y = 242 + i * 24
        out.append(text(222, y, path, 15, "start") + text(590, y, name, 15, "start", "#1F1F1F"))
    out.append(text(850, 286, "Also possible:", 14, "start") + text(850, 306, "Excel, PDF", 14, "start"))

    def tables(y, title, sub, items, fill):
        label(y + 26, title, sub)
        w = (640 - 10 * (len(items) - 1)) / len(items)
        for i, (t, s) in enumerate(items):
            out.append(box(190 + i * (w + 10), y, w, 60, t, s, fill))

    five = ["vendor_a", "vendor_b", "accounts", "prices", "positions"]
    step(368, ["Databricks job (Auto Loader): new files only, all columns as text,", "add file name and load time."])
    tables(470, "Bronze", "Delta tables", [(t, "raw") for t in five], "bronze")
    step(532, ["Remove duplicates, keep the newest per key, apply rules,", "send bad rows to silver.exceptions with the reason."])
    tables(634, "Silver", "Delta tables", [(t, "clean") for t in five] + [("exceptions", "rejected")], "silver")
    step(696, ["Merge the two vendors into a golden copy. Join positions to price,", "account and security. Calculate value, yield and duration."])
    tables(798, "Gold", "Delta tables", [("dim_security", "golden copy"), ("dim_account", "accounts"), ("fact_position", "star schema"),
                                         ("dq_scorecard", "quality")], "gold")
    step(860, ["SQL warehouse: join, total by fund and sector,", "count open exceptions."])
    tables(962, "Reporting", "materialized views", [("mv_fund_value", "per fund"), ("mv_sector_exposure", "per sector"),
                                                    ("mv_open_exceptions", "review")], "mint")
    label(1096, "Power BI", "outside")
    out.append(arrow(510, 1024, 510, 1070))
    out.append(box(190, 1072, 640, 58, "Power BI Desktop", "reads the views through the SQL warehouse", "sky"))

    return fig(svg(1060, 1140, "".join(out), "Sources, drop point folders and formats, each transformation, and which layers Unity Catalog holds"),
               "Everything inside the blue line is governed by Unity Catalog. Solid boxes are data, dashed boxes are what happens to it. "
               "Ingestors, Postgres, the ADLS Gen2 folders and non-CSV formats are design; the practice run used generated CSV files in a managed volume.")


def ingestion():
    b = text(130, 22, "Sources", 18, fill="#1F1F1F") + text(500, 22, "Ingestion", 18, fill="#1F1F1F") + text(880, 22, "Drop point", 18, fill="#1F1F1F")
    groups = [("API", 34, [("Refinitiv", "securities, ratings")], "Call the API,\nsave JSON", "peri"),
              ("Database", 142, [("Account master", "products, accounts")], "Query new rows,\nsave Parquet", "mint"),
              ("File", 250, [("Bloomberg", "securities"), ("ICE", "prices"), ("Custodians, brokers", "positions")],
               "Copy from SFTP,\nfile unchanged", "butter")]
    for kind, y, sources, how, f in groups:
        h = 82 if len(sources) == 1 else 232
        b += f'<rect x="8" y="{y}" width="250" height="{h + 12}" rx="14" fill="none" stroke="#1F1F1F" stroke-dasharray="6 5"/>'
        b += text(22, y + 18, kind, 13, "start")
        for i, (name, what) in enumerate(sources):
            b += box(48, y + 28 + i * 70, 200, 56, name, what, f)
        mid = y + (h + 12) / 2
        b += arrow(262, mid, 388, mid) + box(390, mid - 42, 220, 84, kind + " ingestor", how, "white")
        b += arrow(612, mid, 768, mid, "writes")
    b += box(770, 34, 260, 460, "ADLS Gen2", "files only,\nwritten once", "grey")
    return fig(svg(1040, 504, b, "API, database and file sources, each with an ingestor that writes files to the drop point"),
               "Sources differ, the landing rule does not: every ingestor writes a file to the drop point.")


def metadata_ingestion():
    b = box(330, 10, 380, 86, "Postgres: metadata", "ingest.source: who and how\ningest.dataset: what to pull", "lilac")
    for i, (t, sub) in enumerate([("API ingestor", "sources of type api"), ("Database ingestor", "sources of type database"),
                                  ("File ingestor", "sources of type file")]):
        x = 40 + i * 350
        b += arrow(520, 98, x + 130, 150) + box(x, 152, 260, 70, t, sub, "white") + arrow(x + 130, 224, 520, 282)
    b += text(770, 60, "read at the start of each run", 14, "start")
    b += box(330, 284, 380, 70, "ADLS Gen2 drop point", "source / dataset / yyyy / mm / dd", "grey")
    b += arrow(520, 356, 520, 398, "then record") + box(200, 400, 310, 76, "Postgres: run_log", "status, rows, file, error", "lilac")
    b += box(530, 400, 310, 76, "Postgres: schema_log", "columns seen, what changed", "lilac")
    return fig(svg(1060, 486, b, "Metadata in Postgres drives the API, database and file ingestors"),
               "Metadata driven ingestion: a new source or dataset is a new row, not a new pipeline.")


def folders():
    def node(x, y, w, label, f="white"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="8" fill="{FILL[f]}" stroke="#1F1F1F" stroke-width="1.3"/>'
                + text(x + 12, y + 20, label, 14, "start", "#1F1F1F"))

    def link(px, py, x, y):
        return f'<path d="M{px},{py} V{y} H{x}" fill="none" stroke="#1F1F1F" stroke-width="1.2"/>'

    tree = [("bloomberg/", "securities/", "securities_2026-03-02.csv"),
            ("refinitiv/", "securities/", "securities_2026-03-02.json"),
            ("ice/", "prices/", "prices_2026-03-02.csv"),
            ("account_master/", "accounts/", "accounts_2026-03-02.parquet"),
            ("custodian/", "positions/", "positions_2026-03-02.csv")]
    b = node(10, 10, 300, "landing/invest/   (root)", "lilac")
    for i, (source, dataset, name) in enumerate(tree):
        y = 56 + i * 44
        b += link(30, 40, 60, y + 15) + node(60, y, 160, source, "butter")
        b += arrow(222, y + 15, 258, y + 15) + node(260, y, 160, dataset, "peri")
        b += arrow(422, y + 15, 458, y + 15) + node(460, y, 170, "2026/03/02/", "mint")
        b += arrow(632, y + 15, 668, y + 15) + node(670, y, 300, name)
    b += text(140, 292, "source", 13) + text(340, 292, "dataset", 13) + text(545, 292, "arrival date", 13) + text(820, 292, "file", 13)
    return fig(svg(1000, 304, b, "Drop point folder structure: root, source, dataset, date, file"),
               "Folder structure: root, then source, dataset and date. Anyone can see who sent what, and when.")


def pipeline_map():
    """Stages as rows, sources as columns, and what happens to each one in between."""
    left, w, gap = 170, 190, 12
    out, y = [], 6

    def x(col):
        return left + col * (w + gap)

    def span(cols):
        return cols * w + (cols - 1) * gap

    def stage(name, items):
        nonlocal y
        out.append(text(10, y + 34, name, 19, "start", "#1F1F1F"))
        for col, cols, title, sub, fill in items:
            out.append(box(x(col), y, span(cols), 58, title, sub, fill))
        y += 58

    def transform(name, runner, items):
        nonlocal y
        h = 30 + 19 * max(len(lines) for _, _, lines in items)
        out.append(text(10, y + h / 2 + 14, name, 15, "start", "#1F1F1F") + text(10, y + h / 2 + 32, runner, 13, "start"))
        for col, cols, lines in items:
            mid = x(col) + span(cols) / 2
            out.append(arrow(mid, y + 2, mid, y + 24))
            out.append(f'<rect x="{x(col)}" y="{y + 27}" width="{span(cols)}" height="{h - 14}" rx="8" fill="#FFFFFF" '
                       'stroke="#1F1F1F" stroke-width="1" stroke-dasharray="6 4"/>')
            for i, line in enumerate(lines):
                out.append(text(mid, y + 45 + i * 19, line, 15, fill="#1F1F1F"))
            out.append(arrow(mid, y + h + 14, mid, y + h + 34))
        y += h + 37

    def each(texts):
        return [(i, 1, t) for i, t in enumerate(texts)]

    tables = ["vendor_a", "vendor_b", "accounts", "prices", "positions"]
    stage("Source", [(0, 1, "Bloomberg", "file", "grey"), (1, 1, "Refinitiv", "API", "grey"), (2, 1, "Account master", "database", "grey"),
                     (3, 1, "ICE", "file", "grey"), (4, 1, "Custodians", "file", "grey")])
    transform("SourceToDropPoint", "ingestors", each([["copy file", "unchanged"], ["call the API", "save the answer"], ["query new rows", "write a file"],
                                                    ["copy file", "unchanged"], ["copy file", "unchanged"]]))
    stage("Drop point", each_files())
    transform("DropPointToBronze", "Databricks job", [(0, 5, ["Auto Loader picks up new files only",
              "every column kept as text, nothing cleaned or filtered", "adds _file (where it came from) and _loaded_at (when)"])])
    stage("Bronze", [(i, 1, t, "as received", "bronze") for i, t in enumerate(tables)])
    transform("BronzeToSilver", "Databricks job", each([
        ["remove duplicates", "newest per ISIN", "name, class, currency", "ISIN check digit", "bond dates in order"],
        ["remove duplicates", "newest per ISIN", "name, class, currency", "ISIN check digit"],
        ["remove duplicates", "newest per account", "account id present"],
        ["remove duplicates", "newest per ISIN + date", "price above zero", "ISIN check digit"],
        ["remove duplicates", "one per account,", "ISIN and date", "quantity is a number", "ISIN check digit"]]))
    stage("Silver", [(i, 1, t, "clean rows", "silver") for i, t in enumerate(tables)])
    out.append(box(left, y + 8, span(5), 34, "failed rows go to silver.exceptions with the reason", "", "rose"))
    y += 46
    transform("SilverToGold", "Databricks job", [
        (0, 2, ["merge by ISIN", "vendor_a wins, vendor_b fills gaps", "result: one golden record"]),
        (2, 1, ["keep id,", "name, product"]),
        (3, 2, ["join position to price, account, security", "market value, yield, duration", "unmatched rows go to exceptions"])])
    stage("Gold", [(0, 2, "dim_security", "golden copy", "gold"), (2, 1, "dim_account", "dimension", "gold"), (3, 2, "fact_position", "account, security, day", "gold")])
    transform("GoldToViews", "SQL warehouse", [(0, 5, ["join the fact to both dimensions, then add up market value by fund, currency and day, and by sector",
              "count open exceptions by feed and rule", "refresh after each load"])])
    stage("Materialized views", [(0, 2, "mv_fund_value", "per fund and day", "mint"), (2, 1, "mv_sector_exposure", "per sector", "mint"),
                                 (3, 2, "mv_open_exceptions", "from silver.exceptions", "mint")])
    transform("ViewsToReport", "Power BI Desktop", [(0, 5, ["connect to the SQL warehouse, import the three views, build the visuals"])])
    stage("Power BI", [(0, 5, "Report", "fund value, sector mix, open exceptions", "sky")])
    width = left + span(5) + 10
    return fig(svg(width, y + 6, "".join(out), "Each stage from source to Power BI, with the transformation applied between them"),
               "Read top to bottom. Solid boxes are data, dashed boxes are what happens to it. The first step is design only "
               "(the practice run used generated CSV files), and the Power BI report is yours to build.")


def each_files():
    files = [("securities", ".csv"), ("securities", ".json"), ("accounts", ".parquet"), ("prices", ".csv"), ("positions", ".csv")]
    return [(i, 1, name, ext + " file", "white") for i, (name, ext) in enumerate(files)]


def drop_point():
    b = box(10, 20, 250, 250, "", "", "grey") + text(135, 44, "ADLS Gen2 container: landing", 15, fill="#1F1F1F")
    for i, f in enumerate(["CSV", "JSON", "Excel (xls, xlsx)", "Parquet", "PDF"]):
        b += box(35, 58 + i * 41, 200, 34, f, "", "white")
    b += arrow(264, 145, 338, 145) + box(340, 105, 190, 80, "External volume", "governed path\nin Unity Catalog", "lilac")
    b += arrow(534, 145, 608, 145) + box(610, 105, 180, 80, "Auto Loader", "only new files", "white")
    b += arrow(794, 145, 848, 145) + box(850, 105, 200, 80, "Bronze", "Delta, UC\nmanaged table", "bronze")
    b += text(950, 215, "silver and gold too:", 15) + text(950, 235, "Delta, managed", 15)
    return fig(svg(1060, 290, b, "Files land in ADLS Gen2; from bronze onwards everything is Delta"),
               "Any format at the drop point. One format after it: Delta, in Unity Catalog managed tables.")


def unity():
    b = box(420, 8, 220, 50, "catalog: invest", "", "peri")
    names = [("meta", "rules, profile", "lilac"), ("landing", "drop point", "white"), ("bronze", "raw tables", "bronze"),
             ("silver", "clean +\nexceptions", "silver"), ("gold", "dims, fact,\nscores", "gold")]
    for i, (t, s, f) in enumerate(names):
        x = 20 + i * 210
        b += arrow(530, 60, x + 90, 104) + box(x, 106, 180, 84, t, s, f)
    return fig(svg(1060, 200, b, "One catalog with five schemas"), "One catalog, five schemas. Consumers get read access to gold only.")


def metadata():
    b = box(10, 70, 230, 100, "feeds.json", "name, format, keys,\nrules, owner", "lilac")
    for i, (t, s) in enumerate([("Load", "one loop, every feed"), ("Check", "one function, every rule"), ("Score", "one scorecard")]):
        y = 10 + i * 80
        b += arrow(244, 120, 398, y + 32) + box(400, y, 260, 64, t, s, "white")
    b += arrow(664, 120, 748, 120) + box(750, 70, 290, 100, "New feed?", "add one entry.\nNo new code.", "mint")
    return fig(svg(1060, 250, b, "Metadata drives loading, checking and scoring"), "Metadata driven: the code stays still, the configuration changes.")


def checks():
    b = box(10, 60, 170, 74, "Bronze row", "", "bronze") + arrow(182, 97, 228, 97)
    b += box(230, 60, 170, 74, "Same key twice?", "in one file", "white") + arrow(402, 97, 448, 97)
    b += box(450, 60, 170, 74, "Newest version", "per key", "white") + arrow(622, 97, 668, 97)
    b += box(670, 60, 170, 74, "All rules pass?", "", "white")
    b += arrow(842, 97, 888, 97, "yes") + box(890, 60, 160, 74, "Silver", "", "silver")
    b += arrow(315, 136, 315, 198) + arrow(755, 136, 755, 198, "")
    b += box(230, 200, 610, 60, "silver.exceptions", "feed, record key, date, rule", "rose")
    return fig(svg(1060, 270, b, "Validation flow"), "Nothing is silently dropped. A bad row is set aside with the reason.")


def golden():
    b = box(10, 10, 220, 70, "Vendor A", "rating: empty", "grey") + box(10, 110, 220, 70, "Vendor B", "rating: A-", "grey")
    b += arrow(234, 45, 398, 85) + arrow(234, 145, 398, 105)
    b += box(400, 55, 240, 80, "Survivorship", "A wins,\nB fills gaps", "white") + arrow(644, 95, 768, 95)
    b += box(770, 55, 270, 80, "Golden copy", "one row per security\nrating: A-", "gold")
    return fig(svg(1060, 190, b, "Two vendors become one golden record"), "Golden copy: two opinions in, one trusted row out.")


def star():
    b = box(390, 66, 280, 160, "fact_position", "date, account, security\nquantity, price\nmarket value, yield,\nduration", "gold")
    b += box(20, 95, 240, 100, "dim_security", "golden copy: name,\nclass, sector, rating", "peri")
    b += box(800, 95, 240, 100, "dim_account", "account, product", "mint")
    b += arrow(262, 145, 386, 145, "isin") + arrow(798, 145, 674, 145, "account_id")
    b += text(530, 45, "grain: one row per account, security and day", 17, fill="#1F1F1F")
    return fig(svg(1060, 240, b, "Star schema with one fact and two dimensions"), "The data mart: say the grain first, then the facts, then the dimensions.")


def job():
    return flow([(t, s, f) for t, s, f in [("00 setup", "catalog,\nvolumes", "lilac"), ("01 drop", "files arrive", "grey"),
                 ("02 bronze", "Auto Loader", "bronze"), ("03 silver", "profile, check", "silver"),
                 ("04 gold", "model, score", "gold"), ("05 deliver", "export, grant", "mint")]],
                "One job, six tasks, serverless compute.", w=150)


def plan():
    return flow([("Day 1 morning", "read the design,\ndraw it yourself", "peri"), ("Day 1 evening", "run it, read\neach notebook", "bronze"),
                 ("Day 2 morning", "do the three\nchanges", "silver"), ("Day 2 evening", "say it aloud,\nanswer questions", "gold")],
                "Two days, four sittings.", w=230)


def page():
    decisions = C.table(["Question to ask", "Choice here", "Why"], [
        ["How often does data arrive?", "Daily files", "Batch is enough; streaming would add cost"],
        ["What makes a record unique?", "ISIN; account + ISIN + date", "Keys decide deduplication and joins"],
        ["Two sources disagree?", "Vendor A wins, B fills gaps", "A written rule beats a guess"],
        ["What happens to bad rows?", "Set aside with a reason", "Someone can fix and resend them"],
        ["Who reads it?", "Gold only", "Raw data stays private"],
        ["How do we rerun safely?", "Bronze skips read files; silver and gold are rebuilt", "Same input, same result"],
    ])
    changes = C.table(["Change", "What you touch", "What it shows"], [
        ["Add a rule: quantity must be above 0", "One line in config/feeds.json and one test row", "Metadata driven"],
        ["Add an FX rate feed, report in one currency", "A feed entry, sample rows, one gold join", "You can extend a design"],
        ["Keep rating history in dim_security (SCD2)", "Gold step", "Data modeling depth"],
    ])
    qa = [
        ("Why three layers?", "Bronze lets us replay, silver is where trust is earned, gold is shaped for one use. Each layer has one job."),
        ("Data lake, warehouse, data mart?", "A lake holds files of any shape. A warehouse holds modeled, governed tables. A mart is the slice for one domain; here, positions."),
        ("What does metadata driven buy you?", "A new feed is configuration, not a new pipeline. Rules are reviewable by data owners. The cost: complex logic does not fit in config, so keep it in code."),
        ("How do you profile new data?", "Row count, empty values and distinct values per column first. Then ranges, key uniqueness and joins that fail. Agree the rules with the owner."),
        ("How do you measure quality?", "Completeness: key fields filled. Accuracy here means records that passed every rule, which is really validity: say so."),
        ("Why managed tables, not external?", "Unity Catalog handles layout, optimisation and clean-up, and all access goes through it. Use external tables when another tool must own or read the files in place."),
        ("An Excel or PDF arrives. Then what?", "Excel reads directly, one sheet at a time. A PDF is stored as bytes in bronze, parsed with an AI function, and checked before anyone trusts the values."),
        ("How is it governed?", "Unity Catalog: one place for permissions and lineage. Consumers read gold only. Every feed has an owner."),
        ("RDBMS or document database?", "Relational for related data with firm keys and transactions. Document for nested, changing shapes read as one object. Analytics goes to the lakehouse."),
        ("Where would AI help?", "Drafting rules from a profile, explaining exceptions, writing tests. A person approves; AI never changes data by itself."),
        ("How would you split this by domain?", "Securities, clients and positions each have an owner, their own schemas and a published gold table others join to."),
        ("How would you mentor an analyst on it?", "Start with one feed: profile it, write two rules, add tests, review together. Then hand over the feed."),
        ("What would you change for production?", "Alerts, history for dimensions, secrets, a CI pipeline, separate dev and prod, and a real exception workflow with status and owner."),
    ]
    formats = C.table(["At the drop point", "Read in Databricks with", "Watch out for"], [
        ["CSV", "Built in. Auto Loader csv", "Headers, delimiters, quotes; load as text"],
        ["JSON", "Built in. Auto Loader json", "Nested fields; flatten in silver"],
        ["Excel (.xls, .xlsx)", "Built in from Runtime 17.1. Auto Loader excel", "One sheet per read; no password files; no schema evolution"],
        ["Parquet", "Built in. Auto Loader parquet", "Carries its own types; watch for type changes"],
        ["PDF", "Auto Loader binaryFile, then ai_parse_document", "Not a table until parsed; AI cost and region limits; check the output"],
    ])
    adls = """CREATE EXTERNAL VOLUME invest.landing.drop
  LOCATION 'abfss://landing@<storage-account>.dfs.core.windows.net/invest';
-- files are then read from /Volumes/invest/landing/drop/<feed>/"""
    source_rows = C.table(["source", "type", "connects to", "secret_name", "enabled"], [
        ["bloomberg", "file", "SFTP server", "sftp-bloomberg", "yes"],
        ["refinitiv", "api", "REST base URL", "api-refinitiv", "yes"],
        ["ice", "file", "SFTP server", "sftp-ice", "yes"],
        ["account_master", "database", "database server", "db-account-master", "yes"],
        ["custodian", "file", "SFTP server", "sftp-custodian", "yes"],
    ])
    dataset_rows = C.table(["source", "dataset", "format", "pulls", "schedule"], [
        ["bloomberg", "securities", "csv", "a folder", "daily"],
        ["refinitiv", "securities", "json", "an endpoint", "daily"],
        ["ice", "prices", "csv", "a folder", "daily"],
        ["account_master", "accounts", "parquet", "a table, new rows only", "daily"],
        ["custodian", "positions", "csv", "a folder", "daily"],
    ])
    log_rules = C.table(["What happens", "Run log", "Schema log", "What we do"], [
        ["File lands as expected", "succeeded, with row count", "no new row", "Carry on"],
        ["A column is added", "succeeded", "lists it as added", "Load it, tell the owner"],
        ["A column is removed or changes type", "failed, with the reason", "lists it", "Stop that dataset, ask the source"],
        ["Source cannot be reached", "failed, with the error", "no new row", "Retry, then alert"],
    ])
    ddl = """CREATE TABLE ingest.source (          -- who sends data, and how to reach them
    source      text    PRIMARY KEY,   -- bloomberg
    type        text    NOT NULL CHECK (type IN ('api', 'database', 'file')),
    connection  text    NOT NULL,      -- host or base URL
    secret_name text    NOT NULL,      -- name in the secret store, never the password
    enabled     boolean NOT NULL DEFAULT true
);

CREATE TABLE ingest.dataset (         -- what each source sends
    source    text NOT NULL REFERENCES ingest.source,
    dataset   text NOT NULL,           -- securities
    format    text NOT NULL,           -- csv, json, parquet, xlsx, pdf
    object    text NOT NULL,           -- folder, endpoint or table to pull
    schedule  text NOT NULL,
    watermark text,                    -- last value loaded (database and API)
    PRIMARY KEY (source, dataset)
);"""
    logs = """CREATE TABLE ingest.run_log (         -- one row per dataset per run
    run_id      bigint      GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source      text        NOT NULL,
    dataset     text        NOT NULL,
    started_at  timestamptz NOT NULL DEFAULT now(),
    finished_at timestamptz,
    status      text        NOT NULL CHECK (status IN ('running', 'succeeded', 'failed')),
    rows        bigint,
    file_path   text,                 -- what was written to the drop point
    error       text,
    FOREIGN KEY (source, dataset) REFERENCES ingest.dataset
);

CREATE TABLE ingest.schema_log (      -- a new row only when the columns change
    run_id    bigint      NOT NULL REFERENCES ingest.run_log,
    columns   jsonb       NOT NULL,   -- [{"name": "isin", "type": "string"}, ...]
    added     text[]      NOT NULL DEFAULT '{}',
    removed   text[]      NOT NULL DEFAULT '{}',
    retyped   text[]      NOT NULL DEFAULT '{}',
    seen_at   timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (run_id)
);"""
    read = """SELECT s.source, s.type, s.connection, s.secret_name,
       d.dataset, d.format, d.object, d.watermark
FROM ingest.source s
JOIN ingest.dataset d USING (source)
WHERE s.enabled AND s.type = 'api';   -- each ingestor asks for its own type"""
    steps = C.table(["Step", "Run by", "What we do", "What we do not do"], [
        ["Source to drop point", "Ingestors (API, database, file)", "Read metadata in Postgres, pull, write a file to source/dataset/date, log the run", "Change any value"],
        ["Drop point to bronze", "Databricks job, Auto Loader", "Load only new files, keep every column as text, add file name and load time", "Clean or filter"],
        ["Bronze to silver", "Same job", "Profile, remove duplicates, keep the newest version per key, apply rules, set bad rows aside", "Join sources"],
        ["Silver to gold", "Same job", "Merge the two vendors, build dimensions and the fact, calculate value, yield and duration, score quality", "Accept a position with no security, account or price"],
        ["Gold to materialized views", "SQL warehouse", "Pre-calculate the totals reports ask for, then refresh after each load", "Add new business rules"],
        ["Views to Power BI", "Power BI Desktop", "Charts and tables for people", "Recalculate what gold already did"],
    ])
    per_source = C.table(["Table", "Silver checks", "Goes into gold as"], [
        ["vendor_a (Bloomberg)", "Name, asset class, currency, ISIN check digit, bond dates", "dim_security; wins on conflict"],
        ["vendor_b (Refinitiv)", "Name, asset class, currency, ISIN check digit", "dim_security; fills gaps"],
        ["accounts (Account master)", "Account id present", "dim_account"],
        ["prices (ICE)", "Price above zero, ISIN check digit", "price in fact_position"],
        ["positions (Custodians)", "Quantity is a number, ISIN check digit, no duplicate", "rows of fact_position"],
    ])
    trace = C.table(["Stage", "One bond, Northwind 3% 2029, account ACC2, 3 March"], [
        ["Drop point", "quantity 20000 in the positions file; price 101.00 in the prices file"],
        ["Bronze", "The same values as text, plus file name and load time"],
        ["Silver", "Both rows pass. On 2 March the price was -101.00, so it went to exceptions"],
        ["Gold", "market value 20,200 EUR, yield 2.653%, modified duration 2.837; rating A- filled from vendor B"],
        ["Materialized view", "Income fund, EUR, 20,200"],
    ])
    mv = """CREATE OR REPLACE MATERIALIZED VIEW invest.gold.mv_fund_value AS
SELECT CAST(f.as_of_date AS DATE) AS as_of_date, a.account_name, a.product, s.currency,
       SUM(f.market_value) AS market_value, COUNT(*) AS holdings
FROM invest.gold.fact_position f
JOIN invest.gold.dim_account a USING (account_id)
JOIN invest.gold.dim_security s USING (isin)
GROUP BY ALL;

-- after each load
REFRESH MATERIALIZED VIEW invest.gold.mv_fund_value;"""
    body = f"""{M.CSS}
<p class="crumbs"><a href="/learn/">Learn</a> / Databricks end to end</p>
<h1>Databricks end to end: design it, then code it</h1>
<p class="lede">A small investment-data platform: sources, drop point, bronze, silver, gold, delivery. Metadata driven, Unity Catalog, made-up data.</p>
<p><a href="/learn/databricks-end-to-end/code/"><strong>Read the code, start to finish →</strong></a></p>
{big_picture()}
<p class="note">Tested: 25 table-driven tests on local Spark, and the job run on Databricks Free Edition for day 1, day 2 and a rerun.</p>

<h2>The pipeline, table by table</h2>
{pipeline_map()}
<h3>What each step does</h3>
{steps}
<h3>What happens to each source</h3>
{per_source}
<h3>Follow one row</h3>
{trace}
<h3>Materialized views, then Power BI</h3>
{C.code(mv, "One of the three views. All are in sql/materialized_views.sql")}
<ol>
<li>Install Power BI Desktop (it runs on Windows only).</li>
<li>Get data, then the Databricks connector. Enter the server hostname and HTTP path from your SQL warehouse's connection details, and sign in.</li>
<li>Pick catalog <code>invest</code>, schema <code>gold</code>, and the three views. Import is enough for daily data.</li>
<li>Build three visuals: fund value by date (one per currency), sector mix for the latest day, and a table of open exceptions.</li>
</ol>

<h2>1. Design</h2>
<p>Ask before you draw.</p>
{decisions}
{unity()}
{metadata()}

<h2>2. Sources, ingestion and drop point</h2>
{ingestion()}
<h3>Metadata driven ingestion</h3>
{metadata_ingestion()}
<p><strong>Sources</strong></p>
{source_rows}
<p><strong>Datasets</strong>, one or more per source</p>
{dataset_rows}
{C.code(ddl, "The metadata tables in Postgres")}
{C.code(read, "What an ingestor reads at the start of a run")}
<h3>Run log and schema log</h3>
{C.code(logs, "What the ingestors write back")}
{log_rules}
<p>Each ingestor reads its enabled datasets, pulls the data, writes the file to the folder built from the row, and records the run. Passwords stay in a secret store; the row only names the secret.</p>
<p class="note">Vendor and system names show the kinds of source. Nothing here connects to them and all data is made up. How each one really delivers depends on the contract.</p>
{folders()}
{C.code("""landing/invest/                      root
  <source>/                          who sent it
    <dataset>/                       what it is
      <yyyy>/<mm>/<dd>/              when it arrived
        <dataset>_<yyyy-mm-dd>.<ext>

landing/invest/bloomberg/securities/2026/03/02/securities_2026-03-02.csv
landing/invest/refinitiv/securities/2026/03/02/securities_2026-03-02.json
landing/invest/ice/prices/2026/03/02/prices_2026-03-02.csv
landing/invest/account_master/accounts/2026/03/02/accounts_2026-03-02.parquet
landing/invest/custodian/positions/2026/03/02/positions_2026-03-02.csv""", "Folder structure at the drop point")}
<h3>File formats</h3>
{drop_point()}
{formats}
<p><strong>Managed table:</strong> Unity Catalog owns both the table and its files, so there is no path to manage. The raw files stay in ADLS Gen2, so bronze can always be reloaded.</p>
{C.code(adls, "Point a volume at ADLS Gen2 (needs a storage credential first)")}
<p class="note">The practice run used CSV files in a managed volume, because the Free Edition workspace used here runs on AWS. The code uses a flatter folder per feed and a sample generator in place of the ingestors. The Postgres metadata tables, the ingestors, this folder structure, the ADLS Gen2 setup and the JSON, Excel, Parquet and PDF paths are design, not yet run.</p>

<h2>3. Validate</h2>
{checks()}
<p>Day 1 files contain deliberate mistakes: a wrong ISIN, a negative price, an unknown account, a row sent twice. Day 2 sends corrections.</p>

<h2>4. Model</h2>
{golden()}
{star()}
<p>Yield and duration use textbook shortcuts. Market values stay in their own currency.</p>

<h2>5. Code and run</h2>
{job()}
{C.code('''git clone %s
cd investment-lakehouse
databricks auth login --profile free
databricks bundle deploy -p free
databricks bundle run daily -p free                    # day 1
databricks bundle run daily -p free --params day=2     # corrections''' % REPO, "Run it on your own Free Edition workspace")}
<p>Then open <code>sql/analytics.sql</code> in the SQL warehouse, and look at the lineage tab of <code>invest.gold.fact_position</code> in Catalog Explorer.</p>

<h2>6. Make it yours</h2>
{changes}

<h2>7. Interview in two days</h2>
{plan()}
<h3>Tell it in one minute</h3>
<p>"Investment data came from several sources that did not always agree. I designed a medallion platform in Databricks with Unity Catalog. Ingestion is driven by metadata, so a new feed is a configuration entry. Bad records are set aside with a reason, two vendors are merged into one golden copy, and a star schema serves positions. Quality is scored on every run."</p>
<p class="note">Say it is a practice project. Interviewers ask follow-ups, and what you built and understand holds up.</p>
<h3>Questions to practise</h3>
{C.faq(qa)}
"""
    desc = "Design and build a metadata-driven medallion platform on Databricks Free Edition with Unity Catalog, in pictures, with interview practice."
    return wb.page("Databricks end to end: design it, then code it", desc, URL, body)


if __name__ == "__main__":
    out = ROOT / "learn" / "databricks-end-to-end"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page())
    print("guide ->", out)
