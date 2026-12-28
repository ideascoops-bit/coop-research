#!/usr/bin/env python3
"""What happened to neighbors who bought a building together in Minneapolis.

    python3 economics/neic.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "neic.yaml"


def load():
    return yaml.safe_load(INPUTS.read_text(encoding="utf-8"))


def facts(d):
    cost = d["building"] + d["works"] + d["startup"]
    loans = d["city_loan"] + d["neighborhood_loan"] + d["bank_loan"]
    return {"cost": cost, "loans": loans, "own": cost - loans, "own_share": (cost - loans) / cost,
            "total": sum(d["income"].values()), "losses": [y for y, x in d["income"].items() if x < 0],
            "share_value": 1000 + d["a_credits_2025"] / d["a_shares_2025"], "inflation": 1000 * d["cpi"][2025] / d["cpi"][2014]}


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def results_markdown(d):
    f = facts(d)
    L = ["| Where the money for the first building came from | |", "|---|---:|", f"| Neighbors' shares and other co-op funds | {usd(f['own'])} |", f"| Local bank | {usd(d['bank_loan'])} |",
         f"| City loan at 2% | {usd(d['city_loan'])} |", f"| Neighborhood group's loan | {usd(d['neighborhood_loan'])} |", f"| **Total** | **{usd(f['cost'])}** |", "",
         "| Year | Members | Profit or loss after tax | Dividend on extra shares |", "|---|---:|---:|---|"]
    for y in range(2011, 2026):
        i = d["income"].get(y)
        div = "" if y < 2014 or i is None else "No" if y in d["no_dividend"] else "Yes"
        L.append(f"| {y} | {d['members'].get(y, '')} | {usd(i) if i is not None else 'No report found' if y == 2024 else ''} | {div} |")
    L += ["", f"Across the {len(d['income'])} years with figures, the profits and losses add up to **{usd(f['total'])}**. The co-op lost money in {len(f['losses'])} of them.", "",
          f"A $1,000 membership share stood at about **{usd(round(f['share_value'], -1))}** on paper at the end of 2025, on average. Just keeping up with prices since 2014 would have taken about {usd(round(f['inflation'], -1))}."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
