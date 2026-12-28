#!/usr/bin/env python3
"""Tests for the co-op housing model. Run directly: python3 economics/test_housing.py"""
import unittest

import housing as h


class HousingTest(unittest.TestCase):
    def setUp(self):
        self.i = h.load()

    def test_payment_matches_a_known_loan(self):
        self.assertAlmostEqual(h.monthly_payment(100_000, 0.06, 30), 599.55, places=2)

    def test_loan_is_repaid_in_the_stated_years(self):
        balance, pay = 100_000.0, h.monthly_payment(100_000, 0.06375, 35)
        for _ in range(35 * 12):
            balance = balance * (1 + 0.06375 / 12) - pay
        self.assertAlmostEqual(balance, 0, places=4)

    def test_money_in_equals_the_cost(self):
        for _, *option in h.OPTIONS:
            x = h.home(self.i, *option)
            self.assertAlmostEqual(x["loan"] + x["share"] + x["soft"] + x["given"], x["cost"])

    def test_first_year_by_hand(self):
        x = h.home(self.i, "old", 0.0, 0.0)
        bills = (5500 + 350 + 150_000 * 0.01143) / 12
        debt = h.monthly_payment(127_500, 0.06375, 35) + 127_500 * 0.0025 / 12
        self.assertAlmostEqual(x["charge"], (debt + bills + 22_500 * 0.02 / 12) / 0.93 + 120)

    def test_break_even_points(self):
        cost = h.affordable_cost(self.i)
        self.assertAlmostEqual(h.home(dict(self.i, new_cost=cost), "new", 0.0, 0.0)["gap"], 0, places=6)
        self.assertAlmostEqual(h.home(self.i, "old", h.soft_share_needed(self.i), 0.0)["gap"], 0, places=6)


if __name__ == "__main__":
    unittest.main()
