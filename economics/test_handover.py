#!/usr/bin/env python3
"""Tests for the owner handover model. Run directly: python3 economics/test_handover.py"""
import unittest

import handover as h


class HandoverTest(unittest.TestCase):
    def setUp(self):
        self.i = h.load()

    def test_payment_by_hand(self):
        self.assertAlmostEqual(h.payment(1000, 0.10, 2), 1210 / 2.1)
        self.assertEqual(h.payment(1000, 0, 4), 250)

    def test_loan_ends_at_zero(self):
        self.assertAlmostEqual(h.owed(1000, 0.05, 10, 10), 0, places=6)
        self.assertEqual(h.owed(1000, 0.05, 10, 0), 1000)

    def test_affordable_price_leaves_nothing_over(self):
        self.i["price"] = h.affordable_price(self.i)
        self.assertAlmostEqual(h.spare(self.i, True), 0, places=6)

    def test_bank_is_paid_before_the_owner(self):
        self.i["resale"] = 0
        _, early, never = h.owner_gets(self.i)
        pay = h.payment(h.seller(self.i), self.i["seller_rate"], self.i["seller_years"])
        self.assertAlmostEqual(early, h.bank(self.i) + pay * self.i["close_year"])
        self.assertEqual(never, 0)


if __name__ == "__main__":
    unittest.main()
