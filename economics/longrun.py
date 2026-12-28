#!/usr/bin/env python3
"""Do running costs outpace rents over the long run, and what does that do to co-op homes?

    python3 economics/longrun.py
"""
from pathlib import Path

import yaml

import housing

INPUTS = Path(__file__).resolve().parent / "longrun.yaml"
# name, yearly rise in rents, yearly rise in running costs
CASES = [("State's cautious figures", 0.02, 0.03), ("Both rise slowly", 0.02, 0.02), ("Both rise at the long-run rate", 0.033, 0.033),
         ("Long-run rents, costs 1 point faster", 0.033, 0.043), ("Long-run rents, costs 2 points faster", 0.033, 0.053)]


def load():
    data = yaml.safe_load(INPUTS.read_text(encoding="utf-8"))
    return {name: {k: v[0] for k, v in row.items()} for name, row in data.items()}


def yearly(start, end, years):
    return (end / start) ** (1 / years) - 1


def gap(row):
    """How much faster running costs rose than rents, in points a year."""
    if "costs_rate" in row:
        return row["costs_rate"] - rents(row)
    return yearly(row["costs_start"], row["costs_end"], row["years"]) - rents(row)


def rents(row):
    return row["rents_rate"] if "rents_rate" in row else yearly(row["rents_start"], row["rents_end"], row["years"])


def with_growth(i, rent, cost):
    return dict(i, rent_growth=rent, cost_growth=cost)


def most_costs_can_outpace(i, option, rent=0.033, year=41):
    """Extra yearly rise in costs, above rents, at which the co-op just matches market rent in `year`."""
    low, high = -0.05, 0.10
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if housing.home(with_growth(i, rent, rent + mid), *option, year=year)["gap"] < 0 else (low, mid)
    return low


def results_markdown(data, i):
    L = ["| Where and when | Rents or income, a year | Running costs, a year | Costs minus rents |", "|---|---:|---:|---:|"]
    for name, row in data.items():
        L.append(f"| {name} | {rents(row):.1%} | {rents(row) + gap(row):.1%} | {gap(row) * 100:+.1f} points |")
    L += ["", "**What each case does to co-op homes, compared with market rent:**", "",
          "| Case (rents / costs, a year) | Older, with help: year 20 | Older, with help: first cheaper | Older, with help: year 41 | New, with help: first cheaper | New, with help: year 41 |",
          "|---|---:|---:|---:|---:|---:|"]
    new, old = housing.OPTIONS[1][1:], housing.OPTIONS[3][1:]
    for name, r, c in CASES:
        j = with_growth(i, r, c)
        g = lambda o, y: f"{housing.home(j, *o, year=y)['gap']:+.0%}"
        L.append(f"| {name} ({r:.1%} / {c:.1%}) | {g(old, 20)} | {housing.when(housing.cheaper_from(j, old))} | {g(old, 41)} | {housing.when(housing.cheaper_from(j, new))} | {g(new, 41)} |")
    L += ["", f"With rents rising 3.3% a year, costs could rise up to **{most_costs_can_outpace(i, old) * 100:.1f} points** faster than rents every year before an older building stopped being cheaper in year 41. "
          f"For a new building, the limit is **{most_costs_can_outpace(i, new) * 100:.1f} points**."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load(), housing.load()))
