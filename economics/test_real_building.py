#!/usr/bin/env python3
"""Tests for the real-building check. Run directly: python3 economics/test_real_building.py"""
import unittest

import housing
import real_building as r


class RealBuildingTest(unittest.TestCase):
    def setUp(self):
        self.data = r.load()

    def test_first_building_by_hand(self):
        b = self.data["409 N. Trade Street"]
        shop = 12.71 * 2160 * 0.8
        home = 1332 * 0.93 * 12 - 120 * 12 - 4750
        tax = 725_000 * 0.01233 / 2
        self.assertAlmostEqual(r.before_loan(b), shop + home - tax)
        total = 725_000 + 20 * 4320
        self.assertAlmostEqual(r.result(b)["yearly"], shop + home - tax - housing.monthly_payment(total * 0.75, 0.075, 25) * 12)

    def test_break_even_price_breaks_even(self):
        for b in self.data.values():
            self.assertAlmostEqual(r.result(dict(b, price=r.price_that_works(b)))["yearly"], 0, places=2)

    def test_break_even_shop_rent_breaks_even(self):
        for b in self.data.values():
            self.assertAlmostEqual(r.result(dict(b, shop_rent=r.shop_rent_needed(b)))["yearly"], 0, places=6)

    def test_no_price_works_if_the_rent_cannot_cover_costs(self):
        self.assertEqual(r.price_that_works(dict(self.data["409 N. Trade Street"], home_rent=0, shop_rent=0)), 0)

    def test_help_always_improves_the_result(self):
        for b in self.data.values():
            self.assertGreater(r.with_tax_credits(b), r.result(b)["yearly"])
            self.assertGreater(r.with_free_loan(b), r.result(b)["yearly"])

    def test_shared_figures_match_the_other_models(self):
        import mixed
        m = mixed.load()
        for b in self.data.values():
            self.assertEqual((b["home_rent"], b["utilities"], b["home_empty"], b["shop_rent"], b["shop_empty"], b["landlord"], b["home_running"]),
                             (m["market_rent"], m["utilities"], m["empty"], m["shop_rent"], m["shop_empty"], m["landlord"], m["running_old"] + m["repairs_old"]))


if __name__ == "__main__":
    unittest.main()
