#!/usr/bin/env python3
"""Tests for the buying-together check. Run directly: python3 economics/test_buying.py"""
import unittest

import buying
import housing


class BuyingTest(unittest.TestCase):
    def setUp(self):
        self.b, self.i = buying.load(), housing.load()
        self.shares = list(buying.savings(self.b).values())

    def test_running_cost_matches_the_housing_budget(self):
        self.assertEqual(self.b["running"], self.i["running_old"])

    def test_savings_by_hand(self):
        self.assertAlmostEqual(self.shares[1], (5500 - 1559) * 0.048 / 5500)
        self.assertAlmostEqual(self.shares[3], 1 - 4280 / 5515)

    def test_no_saving_changes_nothing(self):
        self.assertEqual(buying.with_saving(self.b, self.i, 0.0), self.i)
        self.assertEqual(buying.years_bought(0.0), 0)

    def test_years_bought_closes_the_gap(self):
        for s in self.shares[1:]:
            n = buying.years_bought(s)
            self.assertAlmostEqual((1 - s) * ((1 + buying.COST) / (1 + buying.RENT)) ** n, 1)

    def test_insurer_gain_by_hand(self):
        self.assertAlmostEqual(buying.insurer_gain(self.b), 10_000_000 / 66_500 / 20)


if __name__ == "__main__":
    unittest.main()
