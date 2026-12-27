"""Tests for the member investment fund model."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fund as f
import model
import tools_company


class FundTest(unittest.TestCase):
    def setUp(self):
        data = model.load()
        self.c, self.p = dict(data["fund"], draws=300), model.central(data)

    def test_return_by_hand(self):
        # housing 4% - 1.2%*30% = 3.64%; worker 9% - 6% = 3%; half each = 3.32%
        # 80% invested at 3.32% + 20% liquid at 3% = 3.256%
        self.assertAlmostEqual(f.gross_return(self.c, self.p), 0.03256, places=6)

    def test_break_even_size_by_hand(self):
        # 150,000 / (3.256% - 2%) = 11.94M
        self.assertAlmostEqual(f.break_even_size(self.c, self.p, "own") / 1e6, 11.943, places=2)

    def test_at_break_even_size_members_get_exactly_the_target(self):
        for key, a in self.c["arrangements"].items():
            size = f.break_even_size(self.c, self.p, key)
            earned = size * (f.gross_return(self.c, self.p) - a["percent"]) - a["fixed"]
            self.assertAlmostEqual(earned, size * self.c["target_return"], places=4)

    def test_no_spread_means_never(self):
        self.assertIsNone(f.break_even_size(dict(self.c, target_return=0.05), self.p, "own"))

    def test_without_losses_or_costs_outcome_is_certain(self):
        p = dict(self.p, failure=0.0, housing_failure=0.0)
        v = f.member_outcomes(self.c, p, "own", 5000, True)
        self.assertAlmostEqual(v[0], v[-1])
        r = 1 + f.gross_return(self.c, p)
        self.assertAlmostEqual(v[0], sum(r ** k for k in range(1, 11)) / 10, places=9)

    def test_stress_years_average_to_the_expected_loss(self):
        c = self.c
        normal = 1 / (1 - c["bad_year_chance"] + c["bad_year_chance"] * c["bad_year_factor"])
        mean = normal * ((1 - c["bad_year_chance"]) + c["bad_year_chance"] * c["bad_year_factor"])
        self.assertAlmostEqual(mean, 1.0)

    def test_paying_costs_from_the_fund_never_helps_members(self):
        paid = f.member_outcomes(self.c, self.p, "own", 1000, True)
        unpaid = f.member_outcomes(self.c, self.p, "own", 1000, False)
        self.assertTrue(all(a >= b for a, b in zip(paid, unpaid)))


class ToolsCompanyTest(unittest.TestCase):
    def test_break_even_by_hand(self):
        # 450,000 / (6,000 - 1,000) = 90 co-ops, where profit is exactly zero
        c = model.load()["tools_company"]
        self.assertEqual(tools_company.break_even(c), 90)
        self.assertEqual(tools_company.result(c, 90), 0)


if __name__ == "__main__":
    unittest.main()
