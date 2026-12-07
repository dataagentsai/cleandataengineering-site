"""Table-driven checks for learn_to_learn.py.   python3 _guides/test_learn_to_learn.py"""
import unittest
import xml.dom.minidom

import learn_to_learn as L


class LearnToLearn(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        cases = [L.d_loop] + [p[2] for p in L.PRINCIPLES]
        for draw in cases:
            with self.subTest(draw.__name__):
                root = xml.dom.minidom.parseString(draw()).documentElement
                self.assertTrue(root.getAttribute("aria-label"))

    def test_links_exist(self):
        for name, href in L.NEXT:
            with self.subTest(name):
                self.assertTrue((L.ROOT / href.strip("/") / "index.html").exists(), href)

    def test_every_anchor_is_on_the_page(self):
        html = L.page()
        cases = [p[0] for p in L.PRINCIPLES] + [s[4] for s in L.STEPS]
        for anchor in cases:
            with self.subTest(anchor):
                self.assertIn(f'id="{anchor}"', html)


if __name__ == "__main__":
    unittest.main()
