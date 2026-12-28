#!/usr/bin/env python3
"""Shops below, homes above: can shop rent make the homes cheaper?

    python3 economics/mixed.py

Shop space is assumed to cost the same per square foot as the homes, and to be paid for in the same way.
"""
from pathlib import Path

import yaml

import housing

INPUTS = Path(__file__).resolve().parent / "mixed.yaml"
# Federal limits on shops in insured buildings: [share of space, share of income]
# https://gocodebook.com/library/us/federal/us-hud-map-guide-4430-g-2020-rev2021-03-19/commercial-space-and-income-limitations
LIMITS = {"new": (0.25, 0.15), "old": (0.25, 0.20)}
CASES = [("Shops pay market rent", {}), ("Half the shops stay empty", {"shop_empty": 0.5}), ("All the shops stay empty", {"shop_empty": 1.0}),
         ("Rents like central Greensboro ($23.79)", {"shop_rent": 23.79})]


def load():
    own = {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}
    return dict(housing.load(), **own)


def shops(i, kind, funder, given, year=1):
    """Yearly shop result for the co-op, and the rent that would just cover its costs."""
    per_foot = i[f"{kind}_cost"] / i["home_size"]
    cost, years = per_foot * i["shop_space"], i[f"{kind}_years"]
    share = cost * (1 - i["loan_part"]) if not (funder or given) else cost * i["member_share"] / i[f"{kind}_cost"]
    loan = cost * (1 - given - funder) - share
    debt = (housing.monthly_payment(loan, i[f"{kind}_rate"], years) * 12 + loan * i["insurance_fee"] + cost * funder / years) if year <= years else 0.0
    rents, costs = (1 + i["rent_growth"]) ** (year - 1), (1 + i["cost_growth"]) ** (year - 1)
    full = i["shop_rent"] * i["shop_space"] * rents
    fixed = debt + share * i["share_return"] + i["landlord"] * i["shop_rent"] * i["shop_space"] * costs
    empty = i["shop_empty"] * i["empty_bills"] * i["shop_space"] * costs
    return {"cost": cost, "share": share, "rent": full * (1 - i["shop_empty"]), "result": full * (1 - i["shop_empty"]) - fixed - empty,
            "cost_rent": (fixed + empty) / (1 - i["shop_empty"]) / i["shop_space"] if i["shop_empty"] < 1 else None}


def building(i, kind, funder, given, year=1):
    """Monthly cost of a home after the shops' profit or loss is shared among all homes."""
    h, s = housing.home(i, kind, funder, given, year), shops(i, kind, funder, given, year)
    help_ = s["result"] / i["homes"] / 12 / (1 - i["empty"])
    space = i["shop_space"] / (i["shop_space"] + i["homes"] * i["home_size"])
    homes_income = (h["charge"] - help_ - i["utilities"]) * (1 - i["empty"]) * 12 * i["homes"]
    income = s["rent"] / (s["rent"] + homes_income)
    return {"charge": h["charge"] - help_, "help": help_, "market": h["market"], "gap": (h["charge"] - help_) / h["market"] - 1,
            "space": space, "income": income, "allowed": space <= LIMITS[kind][0] and income <= LIMITS[kind][1]}


def first_cheaper(i, option):
    return next((y for y in range(1, 61) if building(i, *option, year=y)["gap"] < 0), None)


def bistro_discount(i, part=0.5):
    """Monthly cost to each home, in year 1, of charging the restaurant only `part` of market rent."""
    return i["shop_rent"] * i["bistro"] * (1 - part) * (1 - i["shop_empty"]) / i["homes"] / 12 / (1 - i["empty"])


def signed(x):
    return "no change" if abs(x) < 0.5 else f"{'-' if x > 0 else '+'}${abs(x):,.0f}"


def results_markdown(i):
    options = housing.OPTIONS
    names = [n for n, *_ in options]
    L = [f"{i['homes']} homes above {i['shop_space']:,} square feet of shops.", "",
         "**Change in each home's monthly cost, because of the shops:**", "", "| Year 1 | " + " | ".join(names) + " |", "|---|" + "---:|" * len(names)]
    for name, change in CASES:
        L.append(f"| {name} | " + " | ".join(signed(building(dict(i, **change), *o)["help"]) for _, *o in options) + " |")
    L.append("| **Year 41, shops pay market rent** | " + " | ".join(f"**{signed(building(i, *o, year=41)['help'])}**" for _, *o in options) + " |")
    L += ["", "**Homes compared with market rent, with and without shops:**", "", "| | " + " | ".join(names) + " |", "|---|" + "---:|" * len(names),
          "| Homes only, year 1 | " + " | ".join(f"{housing.home(i, *o)['gap']:+.0%}" for _, *o in options) + " |",
          "| With shops at market rent, year 1 | " + " | ".join(f"{building(i, *o)['gap']:+.0%}" for _, *o in options) + " |",
          "| Homes only, year 41 | " + " | ".join(f"{housing.home(i, *o, year=41)['gap']:+.0%}" for _, *o in options) + " |",
          "| With shops at market rent, year 41 | " + " | ".join(f"{building(i, *o, year=41)['gap']:+.0%}" for _, *o in options) + " |",
          "| Homes only, first cheaper | " + " | ".join(housing.when(housing.cheaper_from(i, o)) for _, *o in options) + " |",
          "| With shops, first cheaper | " + " | ".join(housing.when(first_cheaper(i, o)) for _, *o in options) + " |",
          "| Extra share per household to pay for the shops | " + " | ".join(housing.usd(shops(i, *o)["share"] / i["homes"]) for _, *o in options) + " |",
          "", "**The lowest shop rent that covers the co-op's costs** (USD per square foot a year; the market pays "
          f"${i['shop_rent']:.2f}):", "", "| | " + " | ".join(names) + " |", "|---|" + "---:|" * len(names)]
    for y in (1, 41):
        L.append(f"| Year {y}{', in that year' + chr(39) + 's money (market $' + format(i['shop_rent'] * (1 + i['rent_growth']) ** (y - 1), '.2f') + ')' if y > 1 else ''} | "
                 + " | ".join(f"${shops(i, *o, year=y)['cost_rent']:.2f}" for _, *o in options) + " |")
    L += ["", f"Charging a {i['bistro']:,} square foot restaurant half the market rent would add about **{housing.usd(bistro_discount(i))} a month** to each home."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
