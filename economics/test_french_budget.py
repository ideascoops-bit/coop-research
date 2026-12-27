#!/usr/bin/env python3
"""Tests for the French clinic budget. Run directly: python3 economics/test_french_budget.py"""
import unittest

import french_budget as f


class FrenchBudgetTest(unittest.TestCase):
    def setUp(self):
        self.i = f.load()

    def test_salary_tax_by_hand(self):
        # 9,229 at 4.25%; 9,194 at 8.5%; 21,577 at 13.6%
        self.assertAlmostEqual(f.salary_tax(self.i, 40_000), 392.2325 + 781.49 + 2_934.472, places=3)

    def test_employer_cost_below_the_ceiling_by_hand(self):
        pay = 40_000
        self.assertAlmostEqual(f.employer_cost(self.i, pay),
                               pay * (1 + 0.21906 + 0.01 + 0.0425 + 0.1466) + f.salary_tax(self.i, pay), places=6)

    def test_employer_cost_always_rises_with_pay(self):
        costs = [f.employer_cost(self.i, p) for p in range(20_000, 400_000, 5_000)]
        self.assertEqual(costs, sorted(costs))

    def test_budget_adds_up(self):
        for staff in ("as_written", "right_sized"):
            b = f.budget(self.i, staff)
            self.assertAlmostEqual(b["revenue"], b["staff"] + b["other"] + b["promises"] + b["left"])


if __name__ == "__main__":
    unittest.main()
