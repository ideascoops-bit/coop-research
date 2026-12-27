#!/usr/bin/env python3
"""Can a company selling software to co-ops pay its way at a fee they can afford?"""


def break_even(c):
    return c["fixed"] / (c["fee"] - c["cost_to_serve"])


def result(c, customers):
    return customers * (c["fee"] - c["cost_to_serve"]) - c["fixed"]


def results_markdown(c, dues=2_700_000):
    L = ["| Co-ops paying | Yearly revenue | Yearly profit or loss |", "|---:|---:|---:|"]
    for n in c["customers"]:
        r = result(c, n)
        L.append(f"| {n:,} | ${n * c['fee']:,} | {'-' if r < 0 else ''}${abs(r):,} |")
    L += ["", f"- **Break-even: {break_even(c):.0f} co-ops** paying ${c['fee']:,} a year.",
          f"- With no customers, ${c['investment']:,} lasts about **{12 * c['investment'] / c['fixed']:.0f} months**.",
          f"- The fee is **{c['fee'] / dues:.1%}** of the modelled health co-op's dues."]
    return "\n".join(L) + "\n"
