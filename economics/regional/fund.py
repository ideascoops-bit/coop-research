#!/usr/bin/env python3
"""Can a member investment fund pay its way, and how much startup money does it need?

Derivation and results: docs/20-member-investment-fund.md.
"""
import random

HOUSING_SALVAGE = 0.7


def expected_losses(p):
    """Yearly loss on (housing, worker-firm) money, from the regional model's inputs."""
    return p["housing_failure"] * (1 - HOUSING_SALVAGE), p["failure"]


def gross_return(c, p, stress=1.0):
    """Yearly return on the whole fund after losses, before running costs."""
    house_loss, worker_loss = expected_losses(p)
    h = c["housing_part"]
    invested = (h * (c["housing_yield"] - stress * house_loss)
                + (1 - h) * (c["worker_yield"] - stress * worker_loss))
    return (1 - c["liquid_part"]) * invested + c["liquid_part"] * c["liquid_yield"]


def break_even_size(c, p, arrangement, target=None):
    """Fund size at which returns cover costs and the target return. None = never."""
    a = c["arrangements"][arrangement]
    spread = gross_return(c, p) - a["percent"] - (c["target_return"] if target is None else target)
    return a["fixed"] / spread if spread > 0 else None


def members_in(c, year, final):
    grown = min(year / c["years_to_full_membership"], 1.0)
    return c["members_start"] + (final - c["members_start"]) * grown


def plan(c, p, arrangement, final):
    """Expected path. The startup grant tops members up to the target return each year."""
    a, size, grant, reached = c["arrangements"][arrangement], 0.0, 0.0, None
    path = []
    for year in range(1, c["years"] + 1):
        size += members_in(c, year, final) * c["member_investment"]
        earned = size * (gross_return(c, p) - a["percent"]) - a["fixed"]
        gap = max(size * c["target_return"] - earned, 0.0)
        grant += gap
        if gap == 0 and reached is None:
            reached = year
        size += earned + gap - c["normal_redemptions"] * size
        path.append(size)
    return {"grant": grant, "break_even_year": reached, "size10": path[9], "path": path}


def member_outcomes(c, p, arrangement, final, grant_covers_costs, years=10):
    """Value after `years` of $1 invested each year, relative to money put in."""
    rng = random.Random(c["seed"])
    a = c["arrangements"][arrangement]
    normal = 1 / (1 - c["bad_year_chance"] + c["bad_year_chance"] * c["bad_year_factor"])
    out = []
    for _ in range(c["draws"]):
        size = value = 0.0
        for year in range(1, years + 1):
            size += members_in(c, year, final) * c["member_investment"]
            value += 1.0
            stress = normal * (c["bad_year_factor"] if rng.random() < c["bad_year_chance"] else 1.0)
            costs = 0.0 if grant_covers_costs else a["percent"] + a["fixed"] / size
            growth = max(1 + gross_return(c, p, stress) - costs, 0.0)
            value *= growth
            size = max(size * (growth - c["normal_redemptions"]), 1.0)
        out.append(value / years)
    return sorted(out)


def redemption_capacity(c, inflow_share=0.0):
    """Largest share of the fund that can be repaid in one year without selling assets."""
    return c["liquid_part"] + (1 - c["liquid_part"]) * c["loan_repayments"] + inflow_share


def homes_funded(c, p, members, annual_rent=15_000, homes=20):
    """Years for `members` to raise the deposit on a building, all money going to it."""
    deposit = homes * annual_rent * p["price_to_rent"] * (1 - p["housing_ltv"])
    return deposit, deposit / (members * c["member_investment"])


def results_markdown(c, p):
    money = lambda x: f"${x:,.0f}"  # noqa: E731
    million = lambda x: "never" if x is None else f"${x / 1e6:.1f}M"  # noqa: E731
    net = gross_return(c, p)
    L = ["#### Size and startup money", "",
         f"Expected return after losses and before running costs: **{net:.1%} a year**. "
         f"The target for members is {c['target_return']:.0%}.", "",
         "| Arrangement | Members | Fund after 10 years | Size needed to pay its way | Reached in year | Startup grant needed |",
         "|---|---:|---:|---:|---:|---:|"]
    for key, a in c["arrangements"].items():
        for n in c["sizes"]:
            r = plan(c, p, key, n)
            year = r["break_even_year"] or f"not within {c['years']}"
            L.append(f"| {a['name']} | {n:,} | {million(r['size10'])} | {million(break_even_size(c, p, key))} | {year} | {money(round(r['grant'], -3))} |")
    L += ["", "#### What members get back after 10 years, per $1 invested", "",
          "| Arrangement, 5,000 members | Bad luck (5th percentile) | Median | Chance of losing money |", "|---|---:|---:|---:|"]
    for key, a in c["arrangements"].items():
        for covered, label in ((False, "members pay the costs"), (True, "grant pays the costs")):
            v = member_outcomes(c, p, key, 5000, covered)
            L.append(f"| {a['name']}, {label} | ${v[len(v) // 20]:.2f} | ${v[len(v) // 2]:.2f} | {sum(x < 1 for x in v) / len(v):.0%} |")
    deposit, _ = homes_funded(c, p, 1)
    L += ["", "#### Withdrawals and a first building", "",
          f"- Without new money, the fund can repay at most **{redemption_capacity(c):.0%}** of its value in one year.",
          f"- A 20-home building renting at $15,000 a year per home needs about **{money(deposit)}** of own capital.",
          f"- 1,000 members raise that in **{homes_funded(c, p, 1000)[1]:.1f} years**; 5,000 members in **{homes_funded(c, p, 5000)[1]:.1f}**."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    import model
    data = model.load()
    print(results_markdown(data["fund"], model.central(data)))
