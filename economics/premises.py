#!/usr/bin/env python3
"""Can neighbors keep a restaurant open by owning its premises?

    python3 economics/premises.py

Staff and other bills are treated as fixed. Only food and drink fall with fewer customers.
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "premises.yaml"
STRESS = [("As above", {}), ("Rent is 6% of sales", {"rent_share": 0.06}), ("Rent is 15% of sales", {"rent_share": 0.15}),
          ("Premises cost more (4% yield)", {"rent_yield": 0.04}), ("Premises cost less (7% yield)", {"rent_yield": 0.07}),
          ("Loan at 0%, as a city might offer", {"loan_rate": 0.0})]


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def restaurant(i, rent=None, customers=1.0):
    """Yearly result with a given rent and share of the usual customers."""
    sales = i["gross_margin"] / i["margin_share"]
    market = sales * i["rent_share"]
    rent = market if rent is None else rent
    other = i["gross_margin"] - i["profit"] - market    # staff and every bill except rent
    fixed = other + rent
    return {"sales": sales, "market_rent": market, "result": i["gross_margin"] * customers - fixed,
            "fall_survived": 1 - fixed / i["gross_margin"],
            "customers_needed": fixed / i["margin_share"] / i["meal"] / i["days"],
            "customers_now": sales / i["meal"] / i["days"]}


def owners(i, year=1):
    """What the co-op must charge to cover its own costs in a given year of owning."""
    market_now = restaurant(i)["market_rent"]
    price = market_now / i["rent_yield"]
    loan, r, n = price * (1 - i["share_part"]), i["loan_rate"], i["loan_years"]
    payment = (loan * r / (1 - (1 + r) ** -n) if r else loan / n) if year <= n else 0.0
    market = market_now * (1 + i["rent_growth"]) ** (year - 1)
    shares = price * i["share_part"] * i["share_return"]
    cost = payment + shares + i["upkeep"] * market
    return {"price": price, "shares": price * i["share_part"], "payment": payment, "cost": cost, "market": market,
            "saving": 1 - cost / market}


def options(i):
    """Rent in each case, in today's money for the restaurant."""
    market = restaurant(i)["market_rent"]
    paid_off = market * (1 - owners(i, i["loan_years"] + 1)["saving"])
    return [("Private landlord", market), ("Neighbors just bought it", owners(i)["cost"]),
            ("Neighbors own it, loan repaid", paid_off), ("Rent paused in a crisis", 0.0)]


def tourists_gone(i):
    """Fall in usual customers survived when the loan is repaid and each household adds a meal a month."""
    extra = i["households"] * 12 * i["meal"] / restaurant(i)["sales"]
    return restaurant(i, options(i)[2][1])["fall_survived"] + extra


def eur(x):
    x = round(x, -3)
    return f"{'-' if x < 0 else ''}€{abs(x):,.0f}"


def results_markdown(i):
    L = ["| Who owns the premises | Rent a year | Customers needed each day | Fall in customers it can survive | Result if customers fall "
         f"{i['shock']:.0%} |", "|---|---:|---:|---:|---:|"]
    for name, rent in options(i):
        x = restaurant(i, rent)
        L.append(f"| {name} | {eur(rent)} | {x['customers_needed']:.0f} | {x['fall_survived']:.0%} | {eur(restaurant(i, rent, 1 - i['shock'])['result'])} |")
    o = owners(i)
    extra = i["households"] * 12 * i["meal"]
    L += ["", f"The restaurant serves about {restaurant(i)['customers_now']:.0f} customers a day in a normal year.", "",
          f"**What the neighbors pay:** the premises cost about {eur(o['price'])}. Shares cover {eur(o['shares'])}, "
          f"or about €{o['shares'] / i['households']:,.0f} for each of {i['households']} households. A loan covers the rest.", "",
          f"**What regulars add:** if those {i['households']} households each buy one more meal a month there, sales rise by {eur(extra)}, "
          f"or {extra / restaurant(i)['sales']:.0%}. With the loan repaid as well, the restaurant could lose {tourists_gone(i):.0%} of its "
          "usual customers, such as tourists, and still pay its bills.", "",
          "How the answer changes:", "", "| Change | Rent saving in year 1 | Rent saving once the loan is repaid | Fall survived with rent paused |", "|---|---:|---:|---:|"]
    for name, change in STRESS:
        j = dict(i, **change)
        L.append(f"| {name} | {owners(j)['saving']:.0%} | {owners(j, j['loan_years'] + 1)['saving']:.0%} | {restaurant(j, 0)['fall_survived']:.0%} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
