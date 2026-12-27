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

    def test_ten_years_by_hand(self):
        rows = f.ten_years(self.i)
        self.assertAlmostEqual(rows[1]["treasury"], 420_000 * 1.04 + 420_000)
        self.assertAlmostEqual(rows[3]["overflow"], 187_296 * 1.04 + 60_000 - 250_000)
        self.assertEqual(rows[9]["escrow"], 250_000)
        self.assertAlmostEqual(rows[0]["left"], rows[0]["left_rising"])

    def test_visits_are_limited_by_the_smaller_of_need_and_capacity(self):
        self.assertAlmostEqual(f.visits(self.i), 1_700 / 1_481 * 3_396)
        self.assertEqual(f.visits(dict(self.i, households=9_000)), 2 * 3_396)


if __name__ == "__main__":
    unittest.main()
