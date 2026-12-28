#!/usr/bin/env python3
"""If every building pays a little into a shared fund, how much can it help the next one?

    python3 economics/seed.py

All results are in today's money. The rule is Germany's Mietshaeuser Syndikat's; the model is checked against what it really collected.
"""
import csv
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
AGES = (1, 10, 20, 30)
TOWNS = (10, 25, 50, 100, 200)


def load():
    i = {k: v[0] for k, v in yaml.safe_load((HERE / "seed.yaml").read_text(encoding="utf-8")).items()}
    with open(HERE / "seed_houses.csv", encoding="utf-8") as f:
        i["houses"] = [(int(r["year"]), int(r["square_meters"])) for r in csv.DictReader(f)]
    return i


def rule(i, years):
    """Euros per square meter a month after this many full years, if the rule is followed to the letter."""
    return i["start"] + min(i["most"], i["step"] * i["rent"] * years)


def on_paper(i):
    """What the real houses would have paid in the check year under the full rule."""
    y = i["check_year"]
    return sum(m2 * 12 * rule(i, y - year) for year, m2 in i["houses"] if year <= y)


def kept(i):
    """Share of the full rule that was really collected."""
    return i["collected"] / on_paper(i)


def payment(i, age, full=False):
    """Euros one building of the example size adds in its year number `age`, after the fund's running costs."""
    return i["area"] * 12 * rule(i, age - 1) * (1 if full else kept(i)) * (1 - i["running"] / i["paid_in"])


def goals(i):
    return (("The network's usual stake", i["stake"]), ("A whole deposit", i["house"] * i["deposit"]), ("A whole house", i["house"]))


def needed(i, goal, age, full=False):
    """Buildings of this age needed to pay for the goal once a year."""
    return goal / payment(i, age, full)


def collected(i, buildings, years=30, full=False):
    """Total from buildings that all start now. New buildings are not counted."""
    return buildings * sum(payment(i, age, full) for age in range(1, years + 1))


def rent_rise(i):
    """Yearly rent rise the example house needs to cover the rule and rising costs while its loan payments stay level."""
    return (i["step"] * i["house_rent"] + i["prices"] * i["house_costs"]) / i["house_rent"]


def eur(x):
    return f"€{round(x, -2):,.0f}"


def results_markdown(i):
    low, high = kept(dict(i, rent=6.94)), kept(dict(i, rent=4.0))
    L = [f"**First, a check against real houses.** Followed to the letter, the rule would have raised about €{on_paper(i) / 1e6:.1f} million in {i['check_year']}. "
         f"The network collected {eur(i['collected'])}, or **{kept(i):.0%}** of that. The model uses the lower, real figure. "
         f"Average rent is our guess; other guesses give {low:.0%} to {high:.0%}.", "",
         "**How many buildings does it take to pay for one of these every year?**", "",
         "| What the fund pays for | Cost | " + " | ".join(f"Buildings in year {a}" for a in AGES) + " | Year 10, if all pay in full |",
         "|---|---:|" + "---:|" * (len(AGES) + 1)]
    for name, cost in goals(i):
        L.append(f"| {name} | {eur(cost)} | " + " | ".join(f"{needed(i, cost, a):,.0f}" for a in AGES) + f" | {needed(i, cost, 10, True):,.0f} |")
    L += ["", "**What a town could collect over 30 years,** if all its buildings started today:", "",
          "| Buildings | Collected | Usual stakes | Or whole deposits | Or whole houses |", "|---:|---:|---:|---:|---:|"]
    for n in TOWNS:
        c = collected(i, n)
        L.append(f"| {n} | {eur(c)} | {c / i['stake']:,.0f} | {c / goals(i)[1][1]:,.1f} | {c / i['house']:,.1f} |")
    L += ["", f"**What it asks of a building.** The full rule takes {rule(i, 0) / i['rent']:.0%} of the rent in year 1, {rule(i, 9) / i['rent']:.0%} in year 10 "
          f"and {rule(i, 29) / i['rent']:.0%} in year 30. In the teaching example, rents would need to rise about {rent_rise(i):.1%} a year to cover it, "
          f"if running costs rise {i['prices']:.0%} and loan payments stay level."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
