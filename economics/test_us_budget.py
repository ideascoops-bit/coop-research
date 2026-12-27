#!/usr/bin/env python3
"""Tests for the US clinic options. Run directly: python3 economics/test_us_budget.py"""
import unittest

import us_budget as u


class UsBudgetTest(unittest.TestCase):
    def setUp(self):
        self.i = u.load()

    def test_social_security_stops_at_the_wage_base(self):
        self.assertAlmostEqual(u.pay_cost(self.i, 260_000, 0), 260_000 + 3_770 + 10_918.20)

    def test_every_dollar_is_used(self):
        for _, *option in u.OPTIONS:
            b = u.budget(self.i, *option)
            self.assertAlmostEqual(b["revenue"], sum(b[k] for k in ("staff", "running", "malpractice", "education", "reserve", "left")))

    def test_nothing_is_left_at_break_even_dues(self):
        for _, *option in u.OPTIONS:
            dues = u.budget(self.i, *option)["break_even"]
            self.assertAlmostEqual(u.budget(dict(self.i, dues=dues), *option)["left"], 0, places=4)

    def test_current_plan_matches_the_node_model(self):
        import sys
        sys.path.insert(0, str(u.INPUTS.parent / "regional"))
        import model
        cfg = model.load_node_model().load_config()
        self.assertEqual(sum(n * pay for n, pay, _ in self.i["team_now"]), cfg["salaries"])
        self.assertEqual(self.i["running_costs"], sum(cfg[k] for k in ("facility", "ehr", "supplies_lab", "legal_audit")))
        self.assertEqual(self.i["promises_now"], [cfg[k] for k in ("indemnity_pct", "excess_pct", "edu_pct", "treasury_pct")])


if __name__ == "__main__":
    unittest.main()
