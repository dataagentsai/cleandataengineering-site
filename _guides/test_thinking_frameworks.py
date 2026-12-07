"""Table-driven checks for thinking_frameworks.py.   python3 _guides/test_thinking_frameworks.py"""
import unittest
import xml.dom.minidom

import thinking_frameworks as T


class ThinkingFrameworks(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for draw in [T.d_all] + [p[3] for p in T.FRAMEWORKS]:
            with self.subTest(draw.__name__):
                root = xml.dom.minidom.parseString(draw()).documentElement
                self.assertTrue(root.getAttribute("aria-label"))

    def test_links_exist(self):
        for name, href in T.NEXT:
            with self.subTest(name):
                self.assertTrue((T.ROOT / href.strip("/") / "index.html").exists(), href)

    def test_every_framework_has_its_section(self):
        html = T.page()
        for p in T.FRAMEWORKS:
            with self.subTest(p[0]):
                self.assertIn(f'<section id="{p[0]}">', html)


if __name__ == "__main__":
    unittest.main()
