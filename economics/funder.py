#!/usr/bin/env python3
"""What could a funder's money do, and does the idea hold up in good and bad economies?

    python3 economics/funder.py
"""
from pathlib import Path

import yaml

import premises

INPUTS = Path(__file__).resolve().parent / "funder.yaml"


def load():
    own = {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}
    return dict(premises.load(), **own)


def places(i, recycle=True, **change):
    """Premises bought with one gift. Repayments are lent again when recycle is True."""
    i = dict(i, **change)
    each = premises.owners(i)["price"] * i["funder_part"]
    cash, bought, loans, lost = i["gift"], 0.0, [], 0.0
    for year in range(i["horizon"]):
        repaid = 0.0
        for loan in loans:                          # [balance, years left]
            if loan[1]:
                gone = loan[0] * i["loss"]
                paid = (loan[0] - gone) / loan[1]
                loan[0] -= gone + paid
                loan[1] -= 1
                repaid += paid
                lost += gone
        cash += repaid
        if year == 0 or recycle:
            bought += cash / (each * (1 + i["price_growth"]) ** year)
            loans.append([cash, i["funder_years"]])
            cash = 0.0
    return {"places": bought, "lost": lost, "pot": cash + sum(b for b, _ in loans)}


def first_year_saving(i):
    """Rent saving in year 1 when the funder lends its part at 0%."""
    o = premises.owners(i)
    part, r, n = i["funder_part"], i["loan_rate"], i["loan_years"]
    bank = o["price"] * (1 - i["share_part"] - part)
    cost = bank * r / (1 - (1 + r) ** -n) + o["price"] * part / i["funder_years"] + o["price"] * i["share_part"] * i["share_return"] + i["upkeep"] * o["market"]
    return 1 - cost / o["market"], cost


def hard_times(i, customers, inflation):
    """Average yearly result, in year-1 euros, during the hard years: (private landlord, neighbors own)."""
    base = premises.restaurant(i)
    other = i["gross_margin"] - i["profit"] - base["market_rent"]
    upkeep = i["upkeep"] * base["market_rent"]
    fixed_part = first_year_saving(i)[1] - upkeep   # loans and shares do not rise with prices
    level = (1 + i["rent_growth"]) ** i["start_year"]
    private = own = 0.0
    prices = costs = level
    for _ in range(i["hard_years"]):
        costs *= 1 + inflation
        prices *= 1 + (inflation if inflation <= i["rent_growth"] else i["rent_growth"] + (inflation - i["rent_growth"]) * i["passed_on"])
        food = base["sales"] - i["gross_margin"]
        before_rent = customers * (base["sales"] * prices - food * costs) - other * costs
        private += (before_rent - base["market_rent"] * costs) / costs
        own += (before_rent - fixed_part - upkeep * costs) / costs
    return private / i["hard_years"], own / i["hard_years"]


def results_markdown(i):
    eur = premises.eur
    once, again, bad = places(i, False), places(i), places(i, loss=0.05)
    saving, _ = first_year_saving(i)
    L = [f"**One gift of {eur(i['gift'])}, followed for {i['horizon']} years:**", "",
         "| How the money is used | Premises bought | Jobs based there |", "|---|---:|---:|"]
    for name, x in (("Used once, repayments not lent again", once), ("Repaid and lent again", again), ("Same, but losses are five times higher", bad)):
        L.append(f"| {name} | {x['places']:.0f} | {x['places'] * i['jobs']:.0f} |")
    L += ["", f"With the funder's part at 0%, the rent is {saving:.0%} below market from the first year.", "",
          f"**An average restaurant in four kinds of economy,** lasting {i['hard_years']} years, starting after {i['start_year']} years of owning:", "",
          "| Economy | Yearly result with a private landlord | Yearly result when neighbors own | Difference |", "|---|---:|---:|---:|"]
    for name, (customers, inflation) in i["seasons"].items():
        a, b = hard_times(i, customers, inflation)
        L.append(f"| {name} | {eur(a)} | {eur(b)} | {eur(b - a)} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
