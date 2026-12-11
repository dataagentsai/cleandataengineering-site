"""The training roadmap: the one page that shows the whole journey (/learn/modules/). Content only.

Each level says what you can do when you finish it, a quick "can I skip this?" check, and its modules in order.
A module is either live (its slug matches a module file in _modules/build.py MODULE_FILES) or planned (title + what).
"""

INTRO = ("One route from \"what is data engineering?\" to designing and costing a platform. Every module is free, "
         "has practicals you run yourself and checks that tell you when you've got it right. Start at your level, "
         "follow the arrows, and your progress is remembered in this browser.")

LEVELS = [
    {"name": "Newcomer", "wash": "var(--mint-wash)",
     "can_do": "You can explain what data engineers do, write everyday SQL, spot messy data and build a tiny pipeline from raw files to a correct report.",
     "skip_if": ["You can write a JOIN with a GROUP BY without looking it up",
                 "You can name five kinds of messy data and how to handle each",
                 "You can explain bronze, silver and gold to a friend"],
     "modules": [
         {"slug": "how-data-systems-evolved"},
         {"title": "The lakehouse end to end", "what": "Follow one coffee-shop order through sources, ingest and landing, bronze, silver, gold and serving, one step at a time."},
         {"slug": "from-zero"},
         {"slug": "python-for-data"},
         {"title": "PySpark first steps", "what": "The same coffee-shop pipeline as Spark DataFrames: read, select, filter, group, join and write. The bridge to the mid-level modules."},
     ]},
    {"name": "Mid-level", "wash": "var(--rose-wash)",
     "can_do": "You can build pipelines that survive retries, bad data and growth, and make slow Spark jobs fast, on a real platform.",
     "skip_if": ["You can explain why MERGE is safe to rerun and INSERT isn't",
                 "You can read a Spark plan and point at the shuffle",
                 "You can spot data skew and fix it two ways"],
     "modules": [
         {"slug": "sources-to-gold"},
         {"slug": "spark-performance"},
         {"title": "Streaming in practice", "what": "Events instead of files: late data, watermarks, exactly-once and what streaming really costs."},
         {"title": "Modelling for analytics", "what": "Grain, facts, dimensions, history (SCD2) and metric views, so every report gets the same answer."},
     ]},
    {"name": "Senior", "wash": "var(--peri-wash)",
     "can_do": "You can design a data platform end to end, estimate and control its cost, and lead a team and a project through it.",
     "skip_if": ["You've designed a platform others build on",
                 "You can estimate a platform's monthly bill before it exists",
                 "You've led a data project from discovery to sign-off"],
     "modules": [
         {"slug": "platform-design-cost"},
         {"title": "Quality and governance at scale", "what": "Data contracts, ownership, lineage, access and audits that hold up when there are hundreds of tables."},
         {"title": "Leading a data project", "what": "Discovery, estimates, reviews and sign-offs: the technical anchor's playbook, practised on scenarios."},
     ]},
]

ALONGSIDE = [
    ("Certifications", "/certifications/", "Exam prep for Databricks, Azure AI and Claude, with mocks."),
    ("Find your path", "/paths/", "Other disciplines: AI, LLM, ML and software engineering."),
    ("The whole data system", "/learn/data-systems/", "The big-picture reference behind every module."),
]
