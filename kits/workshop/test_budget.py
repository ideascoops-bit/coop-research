#!/usr/bin/env python3
"""Tests for the workshop budget. Run directly: python3 kits/workshop/test_budget.py"""
import re
import unittest
import zipfile

import budget as b


class BudgetTest(unittest.TestCase):
    def setUp(self):
        self.i = b.load()

    def test_year_by_hand(self):
        i = dict(self.i, people=2, paid_hours=1000, wage=10, payroll_tax=0.1, other_payroll=0, benefits=0,
                 billable=0.5, shop_rate=50, materials=0.2, markup=0.5, rent=1000, utilities=0, insurance=0,
                 vehicle=0, upkeep=0, office=0, replacement=500, loan=0)
        # labor 50,000; materials 10,000 sold for 15,000; pay 22,000
        self.assertAlmostEqual(b.year(i)["surplus"], 65_000 - 10_000 - 22_000 - 1_000 - 500)

    def test_surplus_is_zero_at_each_break_even(self):
        for key in ("shop_rate", "billable"):
            j = dict(self.i, **{key: b.break_even(self.i, key)})
            self.assertAlmostEqual(b.year(j)["surplus"], 0, places=6)

    def test_loan_is_fully_repaid(self):
        left = self.i["loan"]
        for _ in range(self.i["loan_years"] * 12):
            left = left * (1 + self.i["loan_rate"] / 12) - b.loan_payment(self.i)
        self.assertAlmostEqual(left, 0, places=4)

    def test_slower_sales_never_reduce_the_money_needed(self):
        needs = [b.money_needed(dict(self.i, ramp_months=n))["need"] for n in range(3, 20)]
        self.assertEqual(needs, sorted(needs))

    def test_spreadsheet_inputs_match_the_yaml(self):
        with zipfile.ZipFile(b.HERE / "budget.xlsx") as z:
            sheet = z.read("xl/worksheets/sheet1.xml").decode()
        cells = {int(r): float(v) for r, v in re.findall(r'<c r="B(\d+)"[^>]*><v>([^<]+)</v>', sheet)}
        cells.pop(2, None)                      # heading row holds text
        self.assertEqual([cells[k] for k in sorted(cells)], [float(v) for v in self.i.values()])


if __name__ == "__main__":
    unittest.main()
