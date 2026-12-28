#!/usr/bin/env python3
"""Compare one joint quote with what each co-op pays now.

    python3 kits/buying-together/compare.py [my-figures.yaml]
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
STUDY = 0.048       # saving found in the 2025 hospital study, see docs/37


def load(path=HERE / "example.yaml"):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def compare(d):
    rows, coops = [], d["coops"]
    total = {k: sum(c[k] for c in coops.values()) for k in ("homes", "now", "joint")}
    group = d["hours"] * d["hourly_cost"] + d["other_costs"]
    for name, c in coops.items():
        fee = group * c["homes"] / total["homes"]           # group costs shared by number of homes
        rows.append({"name": name, **c, "fee": fee, "saving": c["now"] - c["joint"] - fee})
    net = total["now"] - total["joint"] - group
    return {"rows": rows, **total, "group": group, "net": net, "share": net / total["now"], "losers": [r["name"] for r in rows if r["saving"] < 0]}


def decision(d, r):
    if r["share"] < d["minimum"]:
        return "Do not sign. The saving is too small for the work."
    if r["losers"]:
        return f"Fix this first: {', '.join(r['losers'])} would pay more. Share the saving, or let them stay out."
    return "Worth signing, if the cover and service are the same or better."


def spending_needed(d, saving=STUDY):
    """Joint spending at which a saving of this size just pays for running the group."""
    return (d["hours"] * d["hourly_cost"] + d["other_costs"]) / saving


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def results_markdown(d):
    r = compare(d)
    L = ["| | Homes | Pays now | Joint quote | Share of group costs | Saving each year |", "|---|---:|---:|---:|---:|---:|"]
    L += [f"| {x['name']} | {x['homes']} | {usd(x['now'])} | {usd(x['joint'])} | {usd(x['fee'])} | {usd(x['saving'])} |" for x in r["rows"]]
    L.append(f"| **Together** | **{r['homes']}** | **{usd(r['now'])}** | **{usd(r['joint'])}** | **{usd(r['group'])}** | **{usd(r['net'])} ({r['share']:.1%})** |")
    L += ["", f"**Result:** {decision(d, r)}", "",
          f"**Is the group big enough?** If a joint deal saved 4.8%, these five would need to spend about **{usd(round(spending_needed(d), -3))}** a year together just to cover the cost of running the group."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load(*sys.argv[1:2])))
