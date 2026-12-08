"""Table-driven checks for fde_t_shape.py.   python3 _guides/test_fde_t_shape.py"""
import re
import unittest
import xml.dom.minidom

import fde_t_shape as F

PAGE = F.page()
DRAWINGS = [("changed", F.d_changed()), ("formula", F.d_formula(list(F.SHORT))), ("thinking", F.d_thinking()), ("this", F.d_this_not()), ("lead", F.d_lead()), ("dots", F.d_dots()), ("silo", F.d_silo()), ("systems", F.d_systems()), ("lifecycle", F.d_dlc())] + [
    (slug, F.d_t(name, depth, breadth, up, down)) for slug, name, _, depth, breadth, up, down in F.ROLES]


class FdeTShape(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for name, drawing in DRAWINGS:
            with self.subTest(name):
                root = xml.dom.minidom.parseString(drawing).documentElement
                self.assertTrue(root.getAttribute("aria-label"))

    def test_every_role_has_a_full_t(self):
        for slug, _, _, depth, breadth, up, down in F.ROLES:
            with self.subTest(slug):
                self.assertEqual((len(depth), len(breadth)), (6, 6))
                self.assertTrue(up and down)
                self.assertIn(f'id="{slug}"', PAGE)

    def test_page_content(self):
        content = re.sub(r"<header>.*?</header>|<footer>.*?</footer>", "", PAGE, flags=re.S)
        for word, wanted in [("Octave", False), ("JKH", False), ("DataAgents.", False), ("Upstream", True), ("FinOps", True), ("runbook", True)]:
            with self.subTest(word):
                self.assertEqual(word in content, wanted)

    def test_internal_links_exist(self):
        for href in ["/forward-deployed/"]:
            with self.subTest(href):
                self.assertTrue((F.ROOT / href.strip("/") / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
