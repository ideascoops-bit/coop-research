#!/usr/bin/env python3
"""Tests for the seed rule. Run directly: python3 economics/test_seed.py"""
import unittest

import seed as s


class SeedTest(unittest.TestCase):
    def setUp(self):
        self.i = s.load()

    def test_rule_by_hand(self):
        self.assertAlmostEqual(s.rule(self.i, 0), 0.10)
        self.assertAlmostEqual(s.rule(self.i, 10), 0.10 + 10 * 0.025)
        self.assertAlmostEqual(s.rule(self.i, 500), 0.90)

    def test_model_reproduces_what_was_collected(self):
        self.assertAlmostEqual(s.on_paper(self.i) * s.kept(self.i), 450_000)
        self.assertLess(s.kept(self.i), 1)

    def test_houses_that_start_later_are_left_out(self):
        i = dict(self.i, houses=[(2012, 100), (2023, 9999)])
        self.assertAlmostEqual(s.on_paper(i), 100 * 12 * 0.35)

    def test_first_payment_by_hand(self):
        self.assertAlmostEqual(s.payment(self.i, 1, full=True), 1000 * 12 * 0.10 * 0.82)

    def test_needed_buildings_pay_exactly_for_the_goal(self):
        for _, cost in s.goals(self.i):
            self.assertAlmostEqual(s.needed(self.i, cost, 10) * s.payment(self.i, 10), cost)

    def test_town_total_adds_up(self):
        self.assertAlmostEqual(s.collected(self.i, 10, 2), 10 * (s.payment(self.i, 1) + s.payment(self.i, 2)))

    def test_rent_guess_hardly_matters_because_the_total_is_known(self):
        base = s.needed(self.i, self.i["stake"], 10)
        for rent in (4.0, 6.94):
            i = dict(self.i, rent=rent)
            self.assertLess(abs(s.needed(i, i["stake"], 10) / base - 1), 0.1)


if __name__ == "__main__":
    unittest.main()
