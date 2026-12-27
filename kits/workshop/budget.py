#!/usr/bin/env python3
"""Budget for a worker-owned workshop. Edit budget.yaml, then run this file.

    python3 kits/workshop/budget.py
"""
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
MONTHS = 24


def load():
    raw = yaml.safe_load((HERE / "budget.yaml").read_text(encoding="utf-8"))
    return {name: row[0] for name, row in raw.items()}


def year(i):
    """A full year at normal sales."""
    wages = i["people"] * i["paid_hours"] * i["wage"]
    team = wages * (1 + i["payroll_tax"] + i["other_payroll"]) + i["people"] * i["benefits"]
    labor = i["people"] * i["paid_hours"] * i["billable"] * i["shop_rate"]
    materials = labor * i["materials"]
    sales = labor + materials * (1 + i["markup"])
    overhead = sum(i[k] for k in ("rent", "utilities", "insurance", "vehicle", "upkeep", "office"))
    interest = i["loan"] * i["loan_rate"]
    surplus = sales - materials - team - overhead - i["replacement"] - interest
    return {"sales": sales, "materials": materials, "team": team, "overhead": overhead,
            "replacement": i["replacement"], "interest": interest, "surplus": surplus}


def loan_payment(i):
    """Equal monthly payments, interest and principal together."""
    r, n = i["loan_rate"] / 12, i["loan_years"] * 12
    if not i["loan"]:
        return 0.0
    return i["loan"] / n if r == 0 else i["loan"] * r / (1 - (1 + r) ** -n)


def sales_share(i, month):
    if month >= i["ramp_months"]:
        return 1.0
    return i["start_sales"] + (1 - i["start_sales"]) * (month - 1) / (i["ramp_months"] - 1)


def cash(i):
    """Running cash total each month after opening. Customers pay one month late."""
    y, total, out = year(i), 0.0, []
    for month in range(1, MONTHS + 1):
        share = sales_share(i, month)
        received = y["sales"] / 12 * sales_share(i, month - 1) if month > 1 else 0.0
        pay = y["team"] / 12 * max(i["start_pay"], share)
        total += received - pay - (y["materials"] * share + y["overhead"]) / 12 - loan_payment(i)
        out.append(total)
    return out


def money_needed(i):
    y, low = year(i), min(0.0, min(cash(i)))
    setup = i["equipment"] + i["fit_out"] + i["legal_setup"]
    cushion = (y["team"] + y["overhead"]) / 12
    members = i["people"] * i["buy_in"]
    need = setup - low + cushion
    return {"setup": setup, "early_losses": -low, "cushion": cushion, "need": need,
            "members": members, "loan": i["loan"], "gap": need - members - i["loan"]}


def break_even(i, key):
    """Value of shop_rate or billable at which the yearly surplus is zero."""
    y = year(i)
    contribution = y["sales"] - y["materials"]
    return i[key] * (contribution - y["surplus"]) / contribution


SCENARIOS = [("As planned", {}),
             ("Paid hours follow the work, starting at half", {"start_pay": 0.5}),
             ("Small start: shared shop, fewer machines, a quarter of the paid hours at first",
              {"start_pay": 0.25, "equipment": 0.4, "fit_out": 0.3, "rent": 0.5}),
             ("Sales take 15 months to build, not 9", {"ramp_months": 15}),
             ("Shop rate 10% lower", {"shop_rate": 0.9}),
             ("One fifth fewer billable hours", {"billable": 0.8})]


def scenario(i, change):
    scaled = {"shop_rate", "billable", "equipment", "fit_out", "rent"}
    return dict(i, **{k: i[k] * v if k in scaled else v for k, v in change.items()})


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def results_markdown(i):
    y, m = year(i), money_needed(i)
    L = ["### A normal year", "", "| | A year |", "|---|---:|",
         f"| Sales | {usd(y['sales'])} |", f"| Materials | {usd(-y['materials'])} |",
         f"| Pay, payroll taxes and benefits for {i['people']} | {usd(-y['team'])} |",
         f"| Rent and running costs | {usd(-y['overhead'])} |",
         f"| Set aside to replace machines | {usd(-y['replacement'])} |",
         f"| Loan interest, first year | {usd(-y['interest'])} |",
         f"| **Surplus** | **{usd(y['surplus'])}** ({y['surplus'] / y['sales']:.1%} of sales) |", "",
         f"- The shop breaks even at **${break_even(i, 'shop_rate'):.2f} an hour**, or when "
         f"**{break_even(i, 'billable'):.0%}** of paid hours are billable.", "",
         "### Money needed before opening", "", "| | |", "|---|---:|",
         f"| Machines, fit-out and legal setup | {usd(m['setup'])} |",
         f"| Losses while sales build up | {usd(m['early_losses'])} |",
         f"| One month's costs as a cushion | {usd(m['cushion'])} |",
         f"| **Total** | **{usd(m['need'])}** |",
         f"| Members' buy-ins | {usd(-m['members'])} |", f"| Loan | {usd(-m['loan'])} |",
         f"| **Still to find** | **{usd(m['gap'])}** |", "",
         "### If things go differently", "",
         "| Situation | Yearly surplus | Total money needed | Still to find |", "|---|---:|---:|---:|"]
    for name, change in SCENARIOS:
        j = scenario(i, change)
        L.append(f"| {name} | {usd(year(j)['surplus'])} | {usd(money_needed(j)['need'])} | {usd(money_needed(j)['gap'])} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
