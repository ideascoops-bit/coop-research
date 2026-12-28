#!/usr/bin/env python3
"""Tests for the community premises model. Run directly: python3 economics/test_premises.py"""
import unittest

import premises as p


class PremisesTest(unittest.TestCase):
    def setUp(self):
        self.i = p.load()

    def test_normal_year_matches_the_published_accounts(self):
        self.assertAlmostEqual(p.restaurant(self.i)["result"], self.i["profit"])
        self.assertAlmostEqual(p.restaurant(self.i)["sales"], 547_250, delta=100)

    def test_result_is_zero_at_the_break_even_point(self):
        for _, rent in p.options(self.i):
            x = p.restaurant(self.i, rent)
            self.assertAlmostEqual(p.restaurant(self.i, rent, 1 - x["fall_survived"])["result"], 0, places=6)
            self.assertAlmostEqual(x["customers_needed"], x["customers_now"] * (1 - x["fall_survived"]))

    def test_loan_is_fully_repaid(self):
        o, balance = p.owners(self.i), p.owners(self.i)["price"] * (1 - self.i["share_part"])
        for _ in range(self.i["loan_years"]):
            balance = balance * (1 + self.i["loan_rate"]) - o["payment"]
        self.assertAlmostEqual(balance, 0, places=4)
        self.assertEqual(p.owners(self.i, self.i["loan_years"] + 1)["payment"], 0)

    def test_every_euro_of_rent_saved_goes_to_the_result(self):
        full, none = p.restaurant(self.i), p.restaurant(self.i, 0)
        self.assertAlmostEqual(none["result"] - full["result"], full["market_rent"])

    def test_regulars_and_low_rent_together_break_even(self):
        extra = self.i["households"] * 12 * self.i["meal"] / p.restaurant(self.i)["sales"]
        rent = p.options(self.i)[2][1]
        self.assertAlmostEqual(p.restaurant(self.i, rent, 1 - p.tourists_gone(self.i) + extra)["result"], 0, places=6)


if __name__ == "__main__":
    unittest.main()
