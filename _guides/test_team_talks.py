"""Table-driven checks for team_talks.py.   python3 _guides/test_team_talks.py"""
import re
import unittest
import xml.dom.minidom
from pathlib import Path

import team_talks as T

PAGES = T.all_pages()
DRAWINGS = [T.d_two_paths, T.d_bridge, T.d_praise, T.d_pile, T.d_sunk, T.d_job, T.d_risks, T.d_ladder]
# Words that must never appear on a page. Private words live in a file outside this public repository.
PRIVATE = Path.home() / ".team-talks-private-names"
FORBIDDEN = ["Octave", "JKH", "DataAgents."] + (PRIVATE.read_text().split() if PRIVATE.exists() else [])


class TeamTalks(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for draw in DRAWINGS:
            with self.subTest(draw.__name__):
                root = xml.dom.minidom.parseString(draw()).documentElement
                self.assertTrue(root.getAttribute("aria-label"))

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

    def test_every_ready_talk_has_a_page_and_books_link_both_ways(self):
        ready = {slug for _, talks in T.TALKS for *_, slug in talks if slug}
        self.assertEqual(ready, set(T.PAGES))
        for slug in T.BOOKS:
            with self.subTest(slug):
                self.assertIn(T.book_url(slug), PAGES[f"{T.BASE}product-thinking/"])
                self.assertIn(f'href="{T.BASE}product-thinking/"', PAGES[T.book_url(slug)])


if __name__ == "__main__":
    unittest.main()
