"""Table-driven checks for team_talks.py.   python3 _guides/test_team_talks.py [talk numbers]"""
import re
import unittest
import xml.dom.minidom

import team_talks as T

PAGES = T.all_pages()
# Words that must never appear on a page. Speaker names are not stored anywhere.
FORBIDDEN = ["Octave", "JKH", "DataAgents."]


def drawings():
    for n, t in T.CONTENT.items():
        for s in t["sections"]:
            if s.get("draw"):
                yield n, s["draw"]
        if t.get("steps_draw"):
            yield n, t["steps_draw"][0]
        for trap in t["traps"]:
            yield n, trap[1]


class TeamTalks(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for n, draw in drawings():
            with self.subTest(talk=n, draw=draw.__name__):
                root = xml.dom.minidom.parseString(draw()).documentElement
                self.assertTrue(root.getAttribute("aria-label"))

    def test_each_talk_has_pictured_traps_and_a_plan(self):
        for n, t in T.CONTENT.items():
            with self.subTest(talk=n):
                self.assertGreaterEqual(len(t["traps"]), 3)
                self.assertTrue(t["action"] and t["plan"] and t["steps"] and t["free"])

    def test_no_private_names_in_page_content(self):
        for path, html in PAGES.items():
            content = re.sub(r"<header>.*?</header>|<footer>.*?</footer>", "", html, flags=re.S)
            for word in FORBIDDEN:
                with self.subTest(path=path, word=word):
                    self.assertNotIn(word, content)

    def test_internal_links_resolve(self):
        for path, html in PAGES.items():
            for href in re.findall(rf'href="({T.BASE}[^"#]*)"', html):
                with self.subTest(path=path, href=href):
                    self.assertIn(href, PAGES)

    def test_books_link_both_ways(self):
        for slug, b in T.BOOKS.items():
            talk_path = f"{T.BASE}{T.CONTENT[b['talk']]['slug']}/"
            with self.subTest(slug):
                self.assertIn(T.book_url(slug), PAGES[talk_path])
                self.assertIn(f'href="{talk_path}"', PAGES[T.book_url(slug)])


if __name__ == "__main__":
    unittest.main()
