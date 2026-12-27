#!/usr/bin/env python3
"""How many scholars can one health co-op support, by money and by jobs?"""


def limits(p, award_years):
    """Steady yearly intake allowed by the education budget and by physician posts."""
    budget = p["families"] * p["dues"] * 12 * p["edu_pct"]
    return budget / (p["stipend"] * award_years), p["physicians"] / p["service_years"]


def results_markdown(p, awards=(1, 3, 4, 5)):
    budget = p["families"] * p["dues"] * 12 * p["edu_pct"]
    L = [f"Education budget: **${budget:,.0f} a year**. Cost: **${p['stipend']:,.0f}** per scholar per year. "
         f"Physician posts: **{p['physicians']}**. Service promised: **{p['service_years']} years**.", "",
         "| Years each scholar is funded | New scholars a year the money allows | New scholars a year the posts allow | Sustainable intake |",
         "|---:|---:|---:|---|"]
    for a in awards:
        money, posts = limits(p, a)
        rate = min(money, posts)
        L.append(f"| {a} | {money:.2f} | {posts:.2f} | {rate * 10:.0f} every 10 years |")
    return "\n".join(L) + "\n"
