#!/usr/bin/env python3
"""Would three real buildings, at their asking prices, work for a co-op at market rents?

    python3 economics/real_building.py
"""
from pathlib import Path

import yaml

import housing

INPUTS = Path(__file__).resolve().parent / "real_building.yaml"
HIGH_POINT = (33_000_000, 143)      # reported cost and apartments, Elwood on Main; also has two commercial spaces
usd = housing.usd


def load():
    data = yaml.safe_load(INPUTS.read_text(encoding="utf-8"))
    return {name: {k: v[0] for k, v in dict(data["shared"], **own).items()} for name, own in data["buildings"].items()}


def works(b):
    """First repairs, plus conversion of the upper floor where needed."""
    return b["repair"] * (b["shop_feet"] + b["upper_feet"]) + (b["conversion"] * b["upper_feet"] if b["convert"] else 0)


def before_loan(b):
    """Yearly rent left after running costs and tax, before any loan payment."""
    shop = b["shop_rent"] * b["shop_feet"] * (1 - b["shop_empty"] - b["landlord"])
    homes = b["homes"] * ((b["home_rent"] * (1 - b["home_empty"]) - b["utilities"]) * 12 - b["home_running"])
    own_tax = b["price"] * b["tax"] * b["upper_feet"] / (b["shop_feet"] + b["upper_feet"])
    return shop + homes - own_tax


def result(b):
    total = b["price"] + works(b)
    loan = total * b["loan_part"]
    left = before_loan(b)
    debt = housing.monthly_payment(loan, b["loan_rate"], b["loan_years"]) * 12
    return {"total": total, "loan": loan, "own": total - loan, "left": left, "debt": debt, "yearly": left - debt, "return": left / total}


def solve(b, good, high):
    """Highest price at which `good(result)` holds, or 0 if none."""
    low = 0.0
    if not good(result(dict(b, price=low))):
        return 0.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if good(result(dict(b, price=mid))) else (low, mid)
    return low


def price_that_works(b):
    return solve(b, lambda r: r["yearly"] >= 0, 5_000_000)


def shop_rent_needed(b):
    """Shop rent per square foot at which the building covers its loan at the asking price."""
    return b["shop_rent"] - result(b)["yearly"] / (b["shop_feet"] * (1 - b["shop_empty"] - b["landlord"]))


def with_free_loan(b):
    """Yearly result if funders lent the whole cost at 0%, repaid over the same years."""
    r = result(b)
    return r["left"] - r["total"] / b["loan_years"]


def with_tax_credits(b, part=0.35):
    """Yearly result if historic tax credits paid for `part` of the works."""
    return result(dict(b, repair=b["repair"] * (1 - part), conversion=b["conversion"] * (1 - part)))["yearly"]


def high_point_check():
    """The housing budget again, with an older building costing what the High Point conversion is reported to cost."""
    cost = HIGH_POINT[0] / HIGH_POINT[1]
    i = dict(housing.load(), old_cost=cost)
    return cost, [housing.home(i, *o)["gap"] for _, *o in housing.OPTIONS[2:]]


def results_markdown(data):
    names, r = list(data), {n: result(b) for n, b in data.items()}
    rows = [("Asking price", lambda n: usd(data[n]["price"])), ("Homes upstairs", lambda n: f"{data[n]['homes']}{' (after conversion)' if data[n]['convert'] else ''}"),
            ("Repairs and conversion (our guess)", lambda n: usd(works(data[n]))), ("Total cost", lambda n: usd(r[n]["total"])),
            ("Rent left each year after running costs and tax", lambda n: usd(r[n]["left"])), ("Loan payments each year", lambda n: usd(r[n]["debt"])),
            ("**Yearly result**", lambda n: f"**{usd(r[n]['yearly'])}**"),
            ("Yearly result if historic tax credits paid 35% of the works", lambda n: usd(with_tax_credits(data[n]))),
            ("Yearly result if the whole cost were lent at 0%", lambda n: usd(with_free_loan(data[n]))),
            ("Price at which it breaks even", lambda n: usd(round(price_that_works(data[n]), -3)) if price_that_works(data[n]) else "None, even if free"),
            ("Shop rent needed to break even, per square foot a year", lambda n: f"${shop_rent_needed(data[n]):.0f}"),
            ("Yearly return if bought with no loan at all", lambda n: f"{r[n]['return']:.1%}")]
    L = ["| | " + " | ".join(names) + " |", "|---|" + "---:|" * len(names)]
    L += [f"| {name} | " + " | ".join(f(n) for n in names) + " |" for name, f in rows]
    cost, gaps = high_point_check()
    L += ["", f"**High Point check:** {usd(cost)} a home. At that cost, homes in the housing budget's older building would start {gaps[0]:.0%} above market rent, "
          f"or {gaps[1]:.0%} with help."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
