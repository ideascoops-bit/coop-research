#!/usr/bin/env python3
"""Rebuilds kits/workshop/budget.xlsx from budget.yaml. Needs openpyxl:

    uv run --with openpyxl --with pyyaml tools/make_workbook.py
"""
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

KIT = Path(__file__).resolve().parent.parent / "kits" / "workshop"
raw = yaml.safe_load((KIT / "budget.yaml").read_text(encoding="utf-8"))
bold, head = Font(bold=True), PatternFill("solid", fgColor="DCE6F2")
yours = PatternFill("solid", fgColor="FFF2CC")
book = Workbook()

s = book.active
s.title = "Inputs"
s.append(["Change the yellow cells. The other sheets update.", None, None, None])
s.append(["Input", "Value", "Unit", "Where it comes from"])
cell = {}
for name, (value, unit, source) in raw.items():
    s.append([name.replace("_", " ").capitalize(), value, unit, source])
    b = s.cell(s.max_row, 2)
    b.fill = yours
    b.number_format = "0.0%" if "share" in str(unit) or unit == "a year" else "#,##0"
    cell[name] = f"Inputs!$B${s.max_row}"
cell_other = "0.00%"
s[f"B{cell['payroll_tax'].split('$')[-1]}"].number_format = cell_other

I = cell
y = book.create_sheet("Year")
wages = f"{I['people']}*{I['paid_hours']}*{I['wage']}"
labor = f"{I['people']}*{I['paid_hours']}*{I['billable']}*{I['shop_rate']}"
rows = [("A normal year", "USD"),
        ("Labor sales", f"={labor}"),
        ("Materials", f"=B2*{I['materials']}"),
        ("Total sales", f"=B2+B3*(1+{I['markup']})"),
        ("Pay, payroll taxes and benefits", f"={wages}*(1+{I['payroll_tax']}+{I['other_payroll']})+{I['people']}*{I['benefits']}"),
        ("Rent and running costs", "=" + "+".join(I[k] for k in ("rent", "utilities", "insurance", "vehicle", "upkeep", "office"))),
        ("Set aside to replace machines", f"={I['replacement']}"),
        ("Loan interest, first year", f"={I['loan']}*{I['loan_rate']}"),
        ("Surplus", "=B4-B3-B5-B6-B7-B8"),
        ("Break-even shop rate", f"={I['shop_rate']}*(B4-B3-B9)/(B4-B3)"),
        ("", None), ("Money needed before opening", "USD"),
        ("Machines, fit-out and legal setup", f"={I['equipment']}+{I['fit_out']}+{I['legal_setup']}"),
        ("Losses while sales build up", "=-MIN(0,MIN(Cash!G2:G25))"),
        ("One month's costs as a cushion", "=(B5+B6)/12"),
        ("Total", "=B13+B14+B15"),
        ("Members' buy-ins", f"={I['people']}*{I['buy_in']}"),
        ("Loan", f"={I['loan']}"),
        ("Still to find", "=B16-B17-B18")]
for row in rows:
    y.append(list(row))
for r in range(1, len(rows) + 1):
    y.cell(r, 2).number_format = "#,##0.00" if r == 10 else "#,##0"
for r in (1, 9, 12, 16, 19):
    y.cell(r, 1).font = y.cell(r, 2).font = bold

c = book.create_sheet("Cash")
c.append(["Month", "Share of full sales", "Received (a month late)", "Pay", "Materials and running costs", "Loan payment", "Running total"])
for k in range(1, 25):
    r = k + 1
    share = f"=IF(A{r}>={I['ramp_months']},1,{I['start_sales']}+(1-{I['start_sales']})*(A{r}-1)/({I['ramp_months']}-1))"
    pay = f"=IF({I['loan']}=0,0,IF({I['loan_rate']}=0,{I['loan']}/({I['loan_years']}*12),{I['loan']}*({I['loan_rate']}/12)/(1-(1+{I['loan_rate']}/12)^(-{I['loan_years']}*12))))"
    c.append([k, share, 0 if k == 1 else f"=Year!$B$4/12*B{r - 1}", f"=Year!$B$5/12*MAX({I['start_pay']},B{r})",
              f"=(Year!$B$3*B{r}+Year!$B$6)/12", pay, (f"=C{r}-D{r}-E{r}-F{r}" if k == 1 else f"=G{r - 1}+C{r}-D{r}-E{r}-F{r}")])
    c.cell(r, 2).number_format = "0%"
    for col in range(3, 8):
        c.cell(r, col).number_format = "#,##0"
for sheet, widths in ((s, (30, 12, 26, 70)), (y, (40, 16)), (c, (9, 14, 16, 12, 18, 14, 15))):
    for n, w in enumerate(widths):
        sheet.column_dimensions["ABCDEFG"[n]].width = w
for sheet, r in ((s, 2), (c, 1)):
    for x in sheet[r]:
        x.font, x.fill, x.alignment = bold, head, Alignment(wrap_text=True, vertical="top")
s["A1"].font = bold
s.freeze_panes, c.freeze_panes = "A3", "A2"
book.save(KIT / "budget.xlsx")
