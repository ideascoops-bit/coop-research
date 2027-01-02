#!/usr/bin/env python3
"""Tests for the council sums. Run directly: python3 economics/test_council.py"""
import unittest

import council as c


class CouncilTest(unittest.TestCase):
    def setUp(self):
        self.i = c.load()

    def test_payback_by_hand(self):
        i = {"incentive": 1000, "new_tax": 100}
        self.assertEqual(c.payback_years(i), 10)
        self.assertEqual(c.payback_years(i, 0.25), 40)

    def test_same_value(self):
        i = {"store_acre": 10, "store_acres": 20, "downtown_acre": 100}
        self.assertEqual(c.same_value_acres(i), 2)

    def test_fund_is_the_deposit(self):
        fund, value = c.buildings_bought(self.i)
        self.assertAlmostEqual(value * self.i["deposit"], fund)
        self.assertLess(fund, self.i["public_money"])


    def test_team_by_hand(self):
        i = {"members": 2, "member_hours": 5, "learner_hours": 10, "weeks": 10, "member_pay": 20, "learner_pay": 10,
             "payroll_tax": 0.1, "team_costs": 700, "towns": 4}
        self.assertEqual([round(x, 6) for x in c.team(i)], [1000, 1000, 4000, 1000])


if __name__ == "__main__":
    unittest.main()
