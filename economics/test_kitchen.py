#!/usr/bin/env python3
"""Tests for the shared kitchen model. Run directly: python3 economics/test_kitchen.py"""
import unittest

import housing
import kitchen as k


class KitchenTest(unittest.TestCase):
    def setUp(self):
        self.i = k.load()

    def test_costs_by_hand(self):
        self.assertAlmostEqual(k.shared(self.i), 25 * 10 * 52)
        self.assertAlmostEqual(k.alone(self.i, 160_000), housing.monthly_payment(160_000, 0.08, 10) * 12 + 18 * 800 + 7200)

    def test_even_hours_cost_the_same(self):
        for _, cost in k.options(self.i):
            self.assertAlmostEqual(k.shared(self.i, k.even_hours(self.i, cost)), k.alone(self.i, cost))

    def test_needed_members_cover_the_kitchen(self):
        for grant in (0.0, 0.5, 1.0):
            self.assertAlmostEqual(k.members_needed(self.i, grant) * k.shared(self.i), k.kitchen_cost(self.i, grant))
            self.assertAlmostEqual(k.price_needed(self.i, k.members_needed(self.i, grant), grant), self.i["hour"])

    def test_grant_removes_the_loan(self):
        self.assertAlmostEqual(k.kitchen_cost(self.i, 1.0), self.i["running"])


if __name__ == "__main__":
    unittest.main()
