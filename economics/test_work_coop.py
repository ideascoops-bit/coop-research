#!/usr/bin/env python3
"""Tests for the French work co-op model. Run directly: python3 economics/test_work_coop.py"""
import unittest

import french_budget as fb
import work_coop as w


class WorkCoopTest(unittest.TestCase):
    def setUp(self):
        self.i, self.f = w.load(), fb.load()

    def test_every_euro_is_used(self):
        for sales in w.SALES:
            net = w.keeps(self.i, self.f, sales)
            gross = net / (1 - self.i["worker_rate"])
            self.assertAlmostEqual(w.employer_cost(self.f, gross), sales * 0.9, places=4)

    def test_by_hand_below_the_ceiling(self):
        rate = 1 + 0.21906 + 0.01 + 0.0425 + 0.1466
        self.assertAlmostEqual(w.keeps(self.i, self.f, 20_000), 18_000 / rate * (1 - 0.2084), places=4)

    def test_dues_and_relief_move_the_right_way(self):
        plain = w.keeps(self.i, self.f, 20_000)
        self.assertLess(w.keeps(self.i, self.f, 20_000, 125), plain)
        self.assertGreater(w.keeps(self.i, self.f, 20_000, 0, True), plain)

    def test_people_needed_cover_the_cost(self):
        n = w.people_needed(self.i, self.f, 125)
        self.assertAlmostEqual(n * (w.average_sales(self.i) * 0.10 + 1500), w.employer_cost(self.f, 36_000) + 20_000)


if __name__ == "__main__":
    unittest.main()
