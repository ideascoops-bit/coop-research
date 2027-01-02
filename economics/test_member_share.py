#!/usr/bin/env python3
"""Tests for the member share model. Run directly: python3 economics/test_member_share.py"""
import unittest

import council
import member_share as m


class MemberShareTest(unittest.TestCase):
    def setUp(self):
        self.i = m.load()

    def test_account_by_hand(self):
        self.assertEqual(m.account({"share": 100, "kept": 10, "years_in": 5}), 150)

    def test_steady_leaving_balances(self):
        cash_in, cash_out = m.spread_out(self.i)
        self.assertAlmostEqual(cash_in, cash_out)

    def test_leaving_together_falls_short(self):
        cash_in, owed = m.all_at_once(self.i)
        self.assertLess(cash_in, owed)
        self.assertEqual(m.all_at_once(self.i, False)[0], 0)

    def test_same_team_as_the_main_street_guide(self):
        c = council.load()
        self.assertEqual((self.i["members"], self.i["towns"]), (c["members"], c["towns"]))


if __name__ == "__main__":
    unittest.main()
