#!/usr/bin/env python3
"""Tests for the long-run cost check. Run directly: python3 economics/test_longrun.py"""
import unittest

import housing
import longrun as l


class LongRunTest(unittest.TestCase):
    def setUp(self):
        self.i, self.data = housing.load(), l.load()

    def test_yearly_rate(self):
        self.assertAlmostEqual(l.yearly(100, 121, 2), 0.10)

    def test_new_york_costs_rose_more_slowly_than_rents(self):
        self.assertLess(l.gap(self.data["New York City, 1990-2024 (after inflation)"]), 0)

    def test_limit_is_where_the_gap_closes(self):
        for _, *o in housing.OPTIONS:
            extra = l.most_costs_can_outpace(self.i, o)
            j = l.with_growth(self.i, 0.033, 0.033 + extra)
            self.assertAlmostEqual(housing.home(j, *o, year=41)["gap"], 0, places=6)

    def test_growth_does_not_change_year_1(self):
        for _, *o in housing.OPTIONS:
            self.assertAlmostEqual(housing.home(l.with_growth(self.i, 0.05, 0.01), *o)["gap"], housing.home(self.i, *o)["gap"])

    def test_first_case_is_the_housing_budget(self):
        self.assertEqual(l.CASES[0][1:], (self.i["rent_growth"], self.i["cost_growth"]))


if __name__ == "__main__":
    unittest.main()
