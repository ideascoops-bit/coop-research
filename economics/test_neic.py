#!/usr/bin/env python3
"""Tests for the Minneapolis record. Run directly: python3 economics/test_neic.py"""
import unittest

import neic


class NeicTest(unittest.TestCase):
    def setUp(self):
        self.d = neic.load()
        self.f = neic.facts(self.d)

    def test_cost_matches_the_reports_own_total(self):
        self.assertEqual(self.f["cost"], 460_000)

    def test_owners_paid_over_55_percent_as_reported(self):
        self.assertGreater(self.f["own_share"], 0.55)

    def test_two_loss_years(self):
        self.assertEqual(self.f["losses"], [2019, 2025])

    def test_share_did_not_keep_up_with_prices(self):
        self.assertLess(self.f["share_value"], self.f["inflation"])


if __name__ == "__main__":
    unittest.main()
