"""Table-driven checks for fde_training.py.   python3 _guides/test_fde_training.py"""
import re
import unittest
import xml.dom.minidom

import fde_t_shape as F
import fde_training as T

PAGES = {F.URL_PATH: F.page(), **T.all_pages()}
DRAWINGS = [("weeks", T.d_weeks()), ("map", T.d_map())] + [(r[0], T.d_stream(r[1], T.STREAMS[r[0]][0])) for r in F.ROLES]


class FdeTraining(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for name, drawing in DRAWINGS:
            with self.subTest(name):
                self.assertTrue(xml.dom.minidom.parseString(drawing).documentElement.getAttribute("aria-label"))

    def test_every_role_has_a_stream_of_four_weeks(self):
        for slug, *_ in F.ROLES:
            with self.subTest(slug):
                self.assertEqual(len(T.STREAMS[slug][0]), 4)
                self.assertIn(T.stream_url(slug), PAGES)

    def test_core_weeks_cover_every_core_point_once(self):
        self.assertEqual([p for _, _, points in T.CORE_WEEKS for p in points], F.CORE)

    def test_links_resolve_and_no_forbidden_words(self):
        for path, html in PAGES.items():
            content = re.sub(r"<header>.*?</header>|<footer>.*?</footer>", "", html, flags=re.S)
            for word in ["Octave", "JKH", "DataAgents."]:
                with self.subTest(path=path, word=word):
                    self.assertNotIn(word, content)
            for href in re.findall(r'href="(/[^"#]*)"', content):
                with self.subTest(path=path, href=href):
                    self.assertTrue(href in PAGES or (F.ROOT / href.strip("/") / "index.html").exists() or (F.ROOT / href.strip("/")).is_file())


if __name__ == "__main__":
    unittest.main()
