#!/usr/bin/env python3
"""Is it cheaper to share a commercial kitchen, and can the shared kitchen pay its own way?

    python3 economics/kitchen.py
"""
import math
from pathlib import Path

import yaml

import housing

INPUTS = Path(__file__).resolve().parent / "kitchen.yaml"
WEEKS = 52
usd = housing.usd


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def loan(i, amount):
    """Yearly loan payments."""
    return housing.monthly_payment(amount, i["loan_rate"], i["loan_years"]) * 12


def alone(i, fit_out):
    """Yearly cost of a kitchen of your own, whatever hours it is used."""
    return loan(i, fit_out) + i["rent"] * i["own_area"] + i["bills"] * 12


def shared(i, hours=None):
    """Yearly cost of renting time in a shared kitchen."""
    return i["hour"] * (i["hours"] if hours is None else hours) * WEEKS


def even_hours(i, fit_out):
    """Hours a week at which sharing costs the same as going alone."""
    return alone(i, fit_out) / (i["hour"] * WEEKS)


def options(i):
    a = i["own_area"]
    return (("Refit a kitchen that already exists", i["retrofit"]), ("Build your own, low estimate", a * i["build_low"]),
            ("Build your own, middle estimate", a * i["build"]), ("Build your own, high estimate", a * i["build_high"]))


def kitchen_cost(i, grant=0.0):
    """Yearly cost of running a shared kitchen when `grant` of the building work is given, not borrowed."""
    return i["running"] + loan(i, i["shared_area"] * i["build"] * (1 - grant))


def members_needed(i, grant=0.0):
    return kitchen_cost(i, grant) / shared(i)


def price_needed(i, members, grant=0.0):
    return kitchen_cost(i, grant) / (members * i["hours"] * WEEKS)


def results_markdown(i):
    L = [f"**One small food business, using a kitchen {i['hours']} hours a week:**", "",
         "| Choice | Money needed first | Cost a year | Sharing is cheaper below |", "|---|---:|---:|---:|",
         f"| Rent time in a shared kitchen at {usd(i['hour'])} an hour | Small | {usd(shared(i))} | – |"]
    for name, cost in options(i):
        L.append(f"| {name} | {usd(cost)} | {usd(alone(i, cost))} | {even_hours(i, cost):.0f} hours a week |")
    L += ["", f"**The shared kitchen itself:** {i['shared_area']:,} square feet, costing {usd(i['shared_area'] * i['build'])} to fit out and {usd(i['running'])} a year to run:", "",
          "| Members | Hourly price needed, if the work is paid with a loan | If grants pay for the work |", "|---:|---:|---:|"]
    for n in (5, 10, 15, 20, 30):
        L.append(f"| {n} | {usd(price_needed(i, n))} | {usd(price_needed(i, n, 1.0))} |")
    L += ["", f"At {usd(i['hour'])} an hour, it needs about {math.ceil(members_needed(i))} members with a loan, or {math.ceil(members_needed(i, 1.0))} with grants."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
