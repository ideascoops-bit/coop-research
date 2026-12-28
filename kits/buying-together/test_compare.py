#!/usr/bin/env python3
"""Tests for the buying-together kit. Run directly: python3 kits/buying-together/test_compare.py"""
import copy
import re
import unittest
import zipfile

import compare as c


def cells(sheet):
    """Stored values in one worksheet, by cell name."""
    with zipfile.ZipFile(c.HERE / "worksheet.xlsx") as z:
        xml = z.read(f"xl/worksheets/sheet{sheet}.xml").decode()
    return {m[1]: float(m[2]) for m in re.finditer(r'<c r="([A-Z]+\d+)"[^>]*?(?:t="n")?[^>]*>(?:<f[^>]*>[^<]*</f>)?<v>(-?[\d.eE+-]+)</v>', xml)}


class CompareTest(unittest.TestCase):
    def setUp(self):
        self.d = c.load()

    def test_example_by_hand(self):
        r = c.compare(self.d)
        self.assertEqual((r["homes"], r["now"], r["joint"], r["group"], r["net"]), (124, 137_800, 131_300, 2_100, 4_400))
        self.assertAlmostEqual(sum(x["saving"] for x in r["rows"]), r["net"])

    def test_decisions(self):
        self.assertIn("Co-op C", c.decision(self.d, c.compare(self.d)))
        fair = copy.deepcopy(self.d)
        fair["coops"]["Co-op C"]["joint"] = 24_000
        self.assertTrue(c.decision(fair, c.compare(fair)).startswith("Worth signing"))
        busy = dict(self.d, hours=200)
        self.assertTrue(c.decision(busy, c.compare(busy)).startswith("Do not sign"))

    def test_spending_needed_just_covers_the_group(self):
        self.assertAlmostEqual(c.spending_needed(self.d) * c.STUDY, c.compare(self.d)["group"])

    def test_study_saving_matches_the_research_page(self):
        import sys
        sys.path.insert(0, str(c.HERE.parents[1] / "economics"))
        import buying
        self.assertEqual(c.STUDY, buying.load()["modern_saving"])

    def test_worksheet_agrees_with_the_calculator(self):
        r, x = c.compare(self.d), cells(3)
        for k, row in enumerate(r["rows"], 8):
            self.assertAlmostEqual(x[f"F{k}"], row["saving"], places=4)
        self.assertAlmostEqual(x["F13"], r["net"])
        self.assertAlmostEqual(x["B14"], r["share"])


if __name__ == "__main__":
    unittest.main()
