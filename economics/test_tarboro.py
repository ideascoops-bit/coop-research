#!/usr/bin/env python3
"""Tests for the Tarboro building check. Run directly: python3 economics/test_tarboro.py"""
import unittest

import housing
import mixed
import tarboro as t


class TarboroTest(unittest.TestCase):
    def setUp(self):
        self.i = t.load()

    def test_seller_totals_match_the_published_ones(self):
        self.assertEqual(12 * (self.i["home_rents"] + self.i["shop_rents"]), 171_300)
        self.assertLess(self.i["management"], self.i["costs"])

    def test_rent_left_by_hand(self):
        self.assertAlmostEqual(t.left(self.i), 12 * (10_525 * 0.93 + 3_750 * 0.9) - 95_445 - 6_300)

    def test_loan_payments_by_hand(self):
        self.assertAlmostEqual(t.result(self.i)["debt"], housing.monthly_payment(975_000, 0.075, 25) * 12)
        self.assertAlmostEqual(t.result(self.i, True)["debt"], housing.monthly_payment(520_000, 0.075, 25) * 12 + 455_000 / 25)

    def test_break_even_price_and_rent(self):
        for _, soft, saved in t.PLANS:
            p = t.price_that_works(self.i, soft, saved)
            self.assertAlmostEqual(t.result(dict(self.i, price=p), soft, saved)["yearly"], 0, places=4)
            r = t.result(self.i, soft, saved)
            if r["yearly"] < 0:
                raised = dict(self.i, home_rents=self.i["home_rents"] + r["rise"] * self.i["homes"])
                self.assertAlmostEqual(t.result(raised, soft, saved)["yearly"], 0, places=4)

    def test_shared_figures_match_the_other_models(self):
        m = mixed.load()
        self.assertEqual((self.i["home_empty"], self.i["shop_empty"]), (m["empty"], m["shop_empty"]))
        self.assertEqual(self.i["soft_part"], housing.OPTIONS[3][2])


if __name__ == "__main__":
    unittest.main()
