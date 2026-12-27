#!/usr/bin/env python3
"""Tests for the opening-cost model. Run directly: python3 economics/test_us_opening.py"""
import unittest

import us_budget
import us_opening as o


class UsOpeningTest(unittest.TestCase):
    def setUp(self):
        self.i = o.load()

    def test_full_clinic_matches_the_yearly_budget(self):
        b = us_budget.budget(self.i, *us_budget.OPTIONS[2][1:])
        for _, plan in o.PLANS:
            self.assertAlmostEqual(o.run(self.i, **plan)[-1]["left"] * 12, b["left"] + b["education"] + b["reserve"], places=4)

    def test_teams_add_up_to_the_full_team(self):
        count = lambda rows: {pay: sum(n for n, p in rows if p == pay) for pay in {p for _, p in rows}}
        self.assertEqual(count([tuple(x) for t in self.i["teams"] for x in t]), count([(n, p) for n, p, _ in self.i["team_real"]]))

    def test_cash_is_the_sum_of_every_month(self):
        for _, plan in o.PLANS:
            h = o.run(self.i, **plan)
            self.assertAlmostEqual(h[-1]["cash"], sum(x["left"] - x["setup"] for x in h), places=4)
            self.assertAlmostEqual(o.summary(h)["need"], -min(x["cash"] for x in h))

    def test_setup_is_paid_once_per_doctor(self):
        for _, plan in o.PLANS:
            self.assertEqual(sum(x["setup"] for x in o.run(self.i, **plan)), self.i["setup_first"] + 3 * self.i["setup_next"])

    def test_first_month_by_hand(self):
        first = o.run(self.i, True)[0]                  # one team, half the space, no families
        team = sum(us_budget.pay_cost(self.i, p, 0.20) for p in (260_000, 88_000, 42_000))
        self.assertAlmostEqual(first["left"], -(team + 12_000 + 45_000 + 48_000 / 4 + 109_000 / 2) / 12)

    def test_a_doctor_fills_in_the_stated_time(self):
        h = o.run(self.i, True, most=1, demand=250)
        self.assertEqual(o.summary(h)["full"] + 1, self.i["fill_months"])

    def test_no_one_is_over_capacity(self):
        for _, plan in o.PLANS:
            for x in o.run(self.i, **plan):
                self.assertLessEqual(x["families"], 250 * x["doctors"] + 1e-6)


if __name__ == "__main__":
    unittest.main()
