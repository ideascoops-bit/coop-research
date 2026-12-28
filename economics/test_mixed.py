#!/usr/bin/env python3
"""Tests for shops below, homes above. Run directly: python3 economics/test_mixed.py"""
import unittest

import housing
import mixed as m


class MixedTest(unittest.TestCase):
    def setUp(self):
        self.i = m.load()

    def test_shops_by_hand(self):
        s = m.shops(self.i, "old", 0.0, 0.0)
        cost, loan = 1_200_000, 1_020_000
        debt = housing.monthly_payment(loan, 0.06375, 35) * 12 + loan * 0.0025
        rent = 12.71 * 8000
        self.assertAlmostEqual(s["cost"], cost)
        self.assertAlmostEqual(s["result"], rent * 0.9 - debt - 180_000 * 0.02 - rent * 0.1 - 0.1 * 4 * 8000)

    def test_break_even_rent_leaves_only_the_fee_difference(self):
        # At the cost rent, with the landlord fee held at today's amount, the shops neither gain nor lose.
        for _, *o in housing.OPTIONS:
            s = m.shops(self.i, *o)
            self.assertAlmostEqual(s["result"] + (s["cost_rent"] - self.i["shop_rent"]) * 8000 * 0.9, 0, places=4)

    def test_homes_share_the_shops_result(self):
        for _, *o in housing.OPTIONS:
            b, h, s = m.building(self.i, *o), housing.home(self.i, *o), m.shops(self.i, *o)
            self.assertAlmostEqual((h["charge"] - b["charge"]) * 0.93 * 12 * 40, s["result"], places=4)

    def test_members_put_in_the_same_part_as_for_homes(self):
        for _, *o in housing.OPTIONS:
            h, s = housing.home(self.i, *o), m.shops(self.i, *o)
            self.assertAlmostEqual(s["share"] / s["cost"], h["share"] / h["cost"])

    def test_more_empty_space_always_hurts(self):
        for _, *o in housing.OPTIONS:
            costs = [m.building(dict(self.i, shop_empty=e), *o)["charge"] for e in (0, 0.1, 0.5, 1.0)]
            self.assertEqual(costs, sorted(costs))

    def test_example_is_within_federal_limits(self):
        for _, *o in housing.OPTIONS:
            self.assertTrue(m.building(self.i, *o)["allowed"])


if __name__ == "__main__":
    unittest.main()
