#!/usr/bin/env python3
"""Tests for the funder model. Run directly: python3 economics/test_funder.py"""
import unittest

import funder as f
import premises


class FunderTest(unittest.TestCase):
    def setUp(self):
        self.i = f.load()

    def test_money_is_conserved(self):
        """With no price growth, everything spent equals the gift plus repayments: gift = pot + losses."""
        for recycle in (True, False):
            x = f.places(self.i, recycle, loss=0.03)
            self.assertAlmostEqual(x["pot"] + x["lost"], self.i["gift"], places=2)

    def test_first_purchases_by_hand(self):
        each = premises.owners(self.i)["price"] * 0.35
        self.assertAlmostEqual(f.places(self.i, False)["places"], 5_000_000 / each)

    def test_ordinary_years_match_the_restaurant_accounts(self):
        """Usual customers and expected inflation leave the private tenant exactly as it is today."""
        self.assertAlmostEqual(f.hard_times(self.i, 1.0, self.i["rent_growth"])[0], self.i["profit"], places=4)

    def test_saving_matches_the_first_year_rent(self):
        j = dict(self.i, start_year=0, hard_years=1)
        private, own = f.hard_times(j, 1.0, 0.0)
        saving, cost = f.first_year_saving(j)
        self.assertAlmostEqual(own - private, premises.restaurant(j)["market_rent"] - cost, places=4)


if __name__ == "__main__":
    unittest.main()
