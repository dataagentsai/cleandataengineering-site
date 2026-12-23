"""Robotics foundations: /learn/robotics/ hub and one page per topic.

    python3 _robotics/build.py && python3 _site/nav.py && python3 _site/seo.py

Reuses the System design page helpers. Content lives in topics.py.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent


def _load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


sd = _load(ROOT / "_systemdesign" / "build.py", "sd_build")
TOPICS = _load(HERE / "topics.py", "rb_topics").TOPICS
BASE = "/learn/robotics/"
E, wb = sd.E, sd.wb


def url(t):
    return f"{BASE}{t['slug']}/"


def hub():
    items = [(t["title"], url(t), "", t["summary"]) for t in TOPICS]
    body = (sd.crumbs(("Home", "/"), ("Physical AI", "/learn/physical-ai/"), ("Robotics foundations", None))
            + '<div class="hero" style="padding-top:28px"><h1>Robotics foundations</h1>'
            '<p class="lede">The ideas under every robot: how it is built and controlled, how it sees, how you practise in simulation, how the software is organised, how it flies, how it handles objects, how it finds its way, and how it learns. Read in order; each page ends with questions to check yourself. They support the <a href="/learn/physical-ai/">Physical AI roadmap</a>.</p></div>'
            + sd.cards(items))
    sd.write(BASE, "Robotics foundations", "Robot basics, perception, simulation, ROS 2, drones, manipulation, navigation and reinforcement learning: the foundations of robotics and Physical AI, one page each.", body)


def pages():
    for i, t in enumerate(TOPICS):
        prev = (TOPICS[i - 1]["title"], url(TOPICS[i - 1])) if i else None
        nxt = (TOPICS[i + 1]["title"], url(TOPICS[i + 1])) if i + 1 < len(TOPICS) else None
        body = (sd.crumbs(("Home", "/"), ("Physical AI", "/learn/physical-ai/"), ("Robotics foundations", BASE))
                + f'<div class="hero" style="padding-top:28px"><h1>{E(t["title"])}</h1><p class="lede">{E(t["summary"])}</p></div>'
                + '<div class="page">' + wb.markdown(t["body"].strip(), {}) + "</div>" + sd.pager(prev, nxt))
        sd.write(url(t), t["title"], t["summary"], body)


if __name__ == "__main__":
    hub()
    pages()
    print(f"wrote hub and {len(TOPICS)} pages")
