"""Drawings for 'Databricks vs Snowflake vs Fabric: an honest map, not a winner'. Globals kit, figure, E, ROOT are injected."""


def drawing_pv_map():
    b, t, p = kit.box, kit.text, kit.path
    d = b(30, 40, 300, 100, "Databricks", ["home ground: data engineering", "and ML, on Spark"], "bx")
    d += b(670, 40, 300, 100, "Snowflake", ["home ground: the SQL", "data warehouse"], "bx")
    d += b(350, 300, 300, 100, "Microsoft Fabric", ["home ground: Power BI", "and the Microsoft world"], "bx")
    d += b(370, 150, 260, 104, "The shared middle", ["open tables, SQL, governance,", "dashboards, AI features"], "solid")
    d += p("M332,110 Q360,130 368,170", "lnd") + p("M668,110 Q640,130 632,170", "lnd") + p("M500,298 L500,258", "lnd")
    # a small compass
    d += ('<circle class="hz" cx="880" cy="330" r="34"/><path class="hk" d="M880,300 L888,330 L880,360 L872,330 Z"/>'
          '<line class="ln" x1="846" y1="330" x2="914" y2="330"/>')
    d += t(880, 292, "N", "sm", "middle")
    d += t(170, 300, ["each started somewhere", "different, and all three", "keep moving to the middle"], "sm", "middle")
    return figure(1000, 420, d,
                  "A map with three home towns. Databricks started from data engineering and ML on Spark, Snowflake from the SQL data warehouse, and Microsoft Fabric from Power BI and the Microsoft world. Dashed roads lead from each to a shared middle: open tables, SQL, governance, dashboards and AI features.",
                  "An honest map. Where each one started still shapes what it does best, even though all three now overlap.")


def drawing_pv_jobs():
    b, t = kit.box, kit.text
    cols = [(200, "Databricks"), (470, "Snowflake"), (740, "Microsoft Fabric")]
    d = "".join(t(x + 127, 44, n, "bd", "middle") for x, n in cols)
    rows = [("Storage and tables", [("Delta, in your cloud", "Iceberg reads via UniForm"), ("Snowflake-managed storage", "Iceberg tables too"),
                                    ("OneLake, in Delta", "shortcuts to other storage")]),
            ("Engines", [("Spark, Photon, SQL", "classic or serverless"), ("Virtual warehouses (SQL)", "Snowpark for Python code"),
                         ("Spark, T-SQL warehouse", "real-time, pipelines")]),
            ("Governance", [("Unity Catalog", "access, lineage, tags"), ("Roles and policies", "built into the platform"),
                            ("Microsoft Purview", "with Entra ID identities")]),
            ("BI", [("AI/BI dashboards, Genie", "often with Power BI too"), ("Bring your own BI tool", "plus Streamlit apps"),
                    ("Power BI, built in", "one copy, read directly")]),
            ("AI", [("Mosaic AI, Model Serving", "Vector Search, AI functions"), ("Cortex AI functions", "Cortex Analyst for questions"),
                    ("Copilot across Fabric", "Azure AI Foundry to build")])]
    home = {(1, 0), (1, 1), (3, 2)}
    for r, (job, cells) in enumerate(rows):
        y = 64 + r * 72
        d += t(10, y + 36, job, "bd")
        for c, ((x, _), (ti, su)) in enumerate(zip(cols, cells)):
            d += b(x, y, 255, 58, ti, su, "bxs" if (r, c) in home else "bx")
    d += t(500, 436, "yellow: the home ground each one grew from. Product names change; check current docs.", "sm", "middle")
    return figure(1000, 450, d,
                  "A grid of five jobs (storage and tables, engines, governance, BI, AI) against three platforms, with the product that does each job. Databricks and Snowflake are highlighted on engines, Fabric on BI.",
                  "The same five jobs, three answers. The products differ more in where they are strongest than in what they cover.")


def drawing_pv_meters():
    b, t = kit.box, kit.text
    d = ""
    # Databricks: a taxi meter
    d += '<rect class="hz" x="115" y="50" width="110" height="74" rx="8"/><rect class="pf pf-bxs" x="130" y="64" width="80" height="30" rx="4"/>'
    d += t(170, 85, "DBUs", "bd", "middle") + '<line class="lnc" x1="140" y1="110" x2="200" y2="110"/><rect class="hz" x="150" y="34" width="40" height="16" rx="3"/>'
    # Snowflake: a tap that turns off
    d += '<rect class="hz" x="420" y="60" width="140" height="26" rx="6"/><rect class="hz" x="530" y="86" width="26" height="34" rx="4"/>'
    d += '<line class="lnc" x1="480" y1="60" x2="480" y2="40"/><line class="lnc" x1="462" y1="40" x2="498" y2="40"/>'
    d += '<path class="pf pf-bx" d="M538,128 q5,-10 10,0 a5,5 0 1,1 -10,0 Z"/>' + t(590, 110, "auto-stops", "sm")
    # Fabric: a flat you rent by size
    d += '<path class="hz" d="M780,80 L840,36 L900,80 Z"/><rect class="hz" x="790" y="80" width="100" height="56" rx="2"/>'
    d += '<rect class="pf pf-solid" x="830" y="104" width="22" height="32" rx="2"/>' + t(915, 100, "size M", "sm")
    cards = [(20, "Databricks", ["pay for compute as it runs,", "by compute type; classic", "compute adds a cloud bill"]),
             (350, "Snowflake", ["credits while a warehouse", "runs, per second; it can", "suspend; storage billed apart"]),
             (680, "Microsoft Fabric", ["a capacity bought by size,", "shared by every workload;", "pause it or reserve it"])]
    for x, n, s in cards:
        d += b(x, 160, 300, 120, n, s, "bx")
    d += t(500, 312, "the cheapest one is the meter that matches the shape of your work; check current price lists", "sm", "middle")
    return figure(1000, 325, d,
                  "Three ways to bill. Databricks: a taxi meter in DBUs, paying for compute as it runs, plus a cloud bill for classic compute. Snowflake: a tap that runs credits while a warehouse is on and can turn itself off. Fabric: a flat rented by size, a capacity shared by every workload.",
                  "Three meters. No list price here, on purpose: prices change, and the shape of your work decides the bill.")


def drawing_pv_mix():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 24, "you may not have to pick one for everything", "sm", "middle")
    d += b(350, 165, 300, 100, "One copy of the gold tables", ["an open format (Delta or Iceberg)", "in cloud storage"], "solid")
    d += b(20, 165, 240, 100, "Databricks", ["engineering writes", "the gold tables"], "bx")
    d += a(262, 215, 348, 215, "writes")
    d += b(740, 45, 240, 100, "Fabric and Power BI", ["read them through a", "shortcut or mirroring"], "bx")
    d += a(652, 190, 738, 110)
    d += b(740, 285, 240, 100, "Snowflake", ["reads them as", "Iceberg tables"], "bx")
    d += a(652, 240, 738, 320)
    d += t(500, 320, ["one copy, many engines; but decide", "who governs it in one place"], "sm", "middle")
    return figure(1000, 400, d,
                  "One copy of the gold tables in an open format sits in the middle. Databricks writes them. Fabric and Power BI read them through a shortcut or mirroring. Snowflake reads them as Iceberg tables.",
                  "Open table formats make a mix possible. Check current docs for which cross-platform reads your clouds support today.")


DRAWINGS = {"pv-map": drawing_pv_map, "pv-jobs": drawing_pv_jobs, "pv-meters": drawing_pv_meters, "pv-mix": drawing_pv_mix}
