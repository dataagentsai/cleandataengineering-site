"""Table-driven checks for fde_industry.py.   python3 _guides/test_fde_industry.py"""
import unittest
import xml.dom.minidom

import fde_industry as I


class FdeIndustry(unittest.TestCase):
    def test_drawings_are_well_formed_and_described(self):
        for draw in I.DRAWINGS:
            with self.subTest(draw.__name__):
                self.assertTrue(xml.dom.minidom.parseString(draw()).documentElement.getAttribute("aria-label"))

    def test_claims_on_the_page(self):
        html = I.page()
        for words, wanted in [("search excerpts", True), ("his own account", True), ("70%", False), ("Octave", False)]:
            with self.subTest(words):
                self.assertEqual(words in html, wanted)

    def test_every_critic_has_a_link(self):
        for claim, _, url in I.CRITICS:
            with self.subTest(claim):
                self.assertTrue(url.startswith("https://") and url in I.page())


if __name__ == "__main__":
    unittest.main()
