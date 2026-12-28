#!/usr/bin/env python3
"""How much could co-ops gain by buying insurance, repairs and services together?

    python3 economics/buying.py
"""
import math
from pathlib import Path

import yaml

import housing
import longrun

INPUTS = Path(__file__).resolve().parent / "buying.yaml"
OLD_WITH_HELP = housing.OPTIONS[3][1:]
RENT, COST = 0.033, 0.043           # long-run rents, with costs rising 1 point faster


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def savings(b):
    """Share of all running costs saved in each case."""
    bought = 1 - b["own_staff"] / b["running"]
    scale = 1 - (b["large_total"] - b["large_power"]) / (b["small_total"] - b["small_power"])
    return {"Each building buys alone": 0.0, "Bigger buying group, as in the 2025 hospital study": bought * b["modern_saving"],
            "Weakest group in the 1984 hospital study": bought * b["old_saving"], "Running as cheaply as a building of 200 to 500 homes": scale}


def with_saving(b, i, share):
    cost = b["running"] * (1 - share)
    return dict(i, running_new=cost, running_old=cost)


def years_bought(share):
    """Years of costs rising 1 point faster than rents that a one-off saving makes up for."""
    return math.log(1 / (1 - share)) / math.log((1 + COST) / (1 + RENT))


def insurer_gain(b):
    """Money returned beyond what members paid in, per home per year."""
    return (b["paid_back"] - b["paid_in"]) / b["insurer_homes"] / b["insurer_years"]


def results_markdown(b, i):
    L = ["Example: an older building with a funder's help. Rents rise 3.3% a year and running costs 4.3%.", "",
         "| | Saving a home, each year | Year 1 compared with rent | First cheaper | How much faster than rents costs can rise | Years of faster-rising costs it makes up for |",
         "|---|---:|---:|---:|---:|---:|"]
    for name, share in savings(b).items():
        j = with_saving(b, i, share)
        grown = longrun.with_growth(j, RENT, COST)
        L.append(f"| {name} | ${b['running'] * share:,.0f} ({share:.0%}) | {housing.home(j, *OLD_WITH_HELP)['gap']:+.0%} | {housing.when(housing.cheaper_from(grown, OLD_WITH_HELP))} | "
                 f"{longrun.most_costs_can_outpace(j, OLD_WITH_HELP) * 100:.1f} points | {years_bought(share):.0f} |")
    L += ["", f"**The shared insurer:** members have had back about ${insurer_gain(b):.0f} a home each year more than they put in, as a rough average."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load(), housing.load()))
