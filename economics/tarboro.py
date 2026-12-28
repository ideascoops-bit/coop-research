#!/usr/bin/env python3
"""Could a co-op buy a real building with 11 homes above shops?

    python3 economics/tarboro.py
"""
from pathlib import Path

import yaml

import housing

INPUTS = Path(__file__).resolve().parent / "tarboro.yaml"
usd = housing.usd
# name, share of price lent at 0%, share of the management bill saved by members doing the work
PLANS = [("Ordinary loan", False, 0.0), ("Members do half the managing", False, 0.5), ("Funder's 0% loan", True, 0.0), ("Both", True, 0.5)]


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def left(i, saved=0.0):
    """Rent left each year after empty space, running costs and a repair reserve."""
    rents = 12 * (i["home_rents"] * (1 - i["home_empty"]) + i["shop_rents"] * (1 - i["shop_empty"]))
    return rents - i["costs"] + saved * i["management"] - i["reserve"]


def result(i, soft=False, saved=0.0):
    zero = i["price"] * i["soft_part"] if soft else 0.0
    loan = i["price"] * i["loan_part"] - zero
    debt = housing.monthly_payment(loan, i["loan_rate"], i["loan_years"]) * 12 + zero / i["loan_years"]
    yearly = left(i, saved) - debt
    return {"left": left(i, saved), "debt": debt, "yearly": yearly, "own": i["price"] * (1 - i["loan_part"]), "zero": zero,
            "rise": max(0.0, -yearly) / i["homes"] / 12 / (1 - i["home_empty"])}


def price_that_works(i, soft=False, saved=0.0):
    r = result(i, soft, saved)
    return i["price"] * r["left"] / r["debt"]


def results_markdown(i):
    rent, r = i["home_rents"] / i["homes"], [result(i, s, m) for _, s, m in PLANS]
    seller = 12 * (i["home_rents"] + i["shop_rents"]) - i["costs"]
    now = seller - 12 * i["vacant_shop"]
    L = ["| Rent left each year before any loan | | Share of price |", "|---|---:|---:|"]
    for name, x in (("Seller's figures, every space rented", seller), ("Without the vacant shop's rent", now), ("Our cautious figure, with empty space and a repair fund", left(i))):
        L.append(f"| {name} | {usd(x)} | {x / i['price']:.1%} |")
    L += ["", "| | " + " | ".join(n for n, *_ in PLANS) + " |", "|---|" + "---:|" * len(PLANS)]
    rows = [("Money from members, neighbors and gifts", lambda k: usd(r[k]["own"])), ("Funder's 0% loan", lambda k: usd(r[k]["zero"])),
            ("Rent left each year", lambda k: usd(r[k]["left"])), ("Loan payments each year", lambda k: usd(r[k]["debt"])),
            ("**Yearly result at today's rents**", lambda k: f"**{usd(r[k]['yearly'])}**"),
            (f"Average home rent needed to break even (now {usd(rent)})", lambda k: usd(rent + r[k]["rise"])),
            ("Price at which it breaks even at today's rents", lambda k: usd(round(price_that_works(i, *PLANS[k][1:]), -3)))]
    L += [f"| {name} | " + " | ".join(f(k) for k in range(len(PLANS))) + " |" for name, f in rows]
    L += ["", f"Once the loans are repaid, the building would leave about **{usd(round(left(i), -3))} a year** in today's money. That is enough to cut every home's rent by about "
          f"**{usd(left(i) / i['homes'] / 12 / (1 - i['home_empty']))} a month**."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
