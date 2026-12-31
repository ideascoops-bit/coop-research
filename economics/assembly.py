#!/usr/bin/env python3
"""If weekly health assemblies keep members out of hospital, who gets the money?

The clinic does not pay hospital bills, so savings go to insurers and families unless a payer
agrees to share them. This asks how large that share must be.

    python3 economics/assembly.py
"""
from pathlib import Path

import yaml

import us_budget

INPUTS = Path(__file__).resolve().parent / "assembly.yaml"
REDUCTIONS = (0.10, 0.20, 0.40)
SHARES = (0.0, 0.25, 0.50)
REBATE = 0.50  # part of any surplus the draft returns to members
usd = us_budget.usd


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def cost(i):
    """Yearly cost of running the assemblies."""
    return i["meetings"] * (i["staff_hours"] * i["staff_hour"] + i["food"] * i["people"] + i["childcare"] + i["room"])


def saved(i, families, reduction):
    """Yearly hospital spending avoided, whoever pays the bills."""
    return i["hospital"] * families * reduction


def net(i, families, reduction, share):
    """What the assemblies add to, or take from, the clinic's year."""
    return saved(i, families, reduction) * share - cost(i)


def share_needed(i, families, reduction):
    return cost(i) / saved(i, families, reduction)


def before(clinic):
    """What the simpler clinic budget has left before any assemblies."""
    return us_budget.budget(clinic, *us_budget.OPTIONS[2][1:])["left"]


def results_markdown(i, clinic):
    n = clinic["families"]
    L = [f"**What assemblies cost:** about {usd(cost(i))} a year, for {i['meetings']} meetings of {i['people']} people. "
         f"That is ${cost(i) / n / 12:.2f} per family a month.", "",
         "**What they add to, or take from, the clinic's year:**", "",
         "| Hospital spending falls by | Saved in total | Payers share nothing | Payers share 25% | Payers share half | Share needed to cover the assemblies |",
         "|---:|---:|---:|---:|---:|---:|"]
    for r in REDUCTIONS:
        cells = " | ".join(usd(net(i, n, r, s)) for s in SHARES)
        L.append(f"| {r:.0%} | {usd(saved(i, n, r))} | {cells} | {share_needed(i, n, r):.0%} |")
    left, best = before(clinic), net(i, n, REDUCTIONS[-1], SHARES[-1])
    L += ["", f"The [simpler clinic budget](27-us-clinic-budget-options.md) has {usd(left)} left in a year. **With assemblies and no sharing, {usd(left - cost(i))} is left.**",
          "", f"Even in the best case above, returning half of the {usd(best)} to members would lower dues by about ${best * REBATE / n / 12:.2f} a month."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load(), us_budget.load()))
