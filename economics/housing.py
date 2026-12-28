#!/usr/bin/env python3
"""What would a co-op have to charge for a home in Winston-Salem, now and later?

    python3 economics/housing.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "housing.yaml"
# name, kind of building, share of cost lent by a funder at 0%, share of cost given (land or grants)
OPTIONS = [("New building, ordinary loan", "new", 0.0, 0.0),
           ("New building with help", "new", 0.35, 0.15),
           ("Older building, ordinary loan", "old", 0.0, 0.0),
           ("Older building with help", "old", 0.35, 0.0)]
STRESS = [("As above", {}), ("Loan rates 2 points lower", {"new_rate": 0.0485, "old_rate": 0.0435}),
          ("Loan rates 1 point higher", {"new_rate": 0.0785, "old_rate": 0.0735}),
          ("Running costs 22% lower, as old studies of co-ops found", {"running_new": 4_290, "running_old": 4_290}),
          ("Running costs of $7,400, if they rose as fast as reported", {"running_new": 7_400, "running_old": 7_400}),
          ("Building costs 20% more", {"new_cost": 312_000, "old_cost": 180_000}),
          ("Market rent is 15% higher", {"market_rent": 1_532})]


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def monthly_payment(amount, rate, years):
    r, n = rate / 12, years * 12
    return amount * r / (1 - (1 + r) ** -n) if r else amount / n


def home(i, kind, funder, given, year=1):
    """Monthly cost per home, utilities included, in a given year of the co-op's life."""
    cost, years = i[f"{kind}_cost"], i[f"{kind}_years"]
    share = i["member_share"] if funder or given else cost * (1 - i["loan_part"])
    soft = cost * funder                                # funder's 0% loan, repaid over the same years
    loan = cost * (1 - given) - soft - share
    paying = year <= years
    debt = (monthly_payment(loan, i[f"{kind}_rate"], years) + loan * i["insurance_fee"] / 12 + soft / years / 12) if paying else 0.0
    grow = (1 + i["cost_growth"]) ** (year - 1)
    bills = (i[f"running_{kind}"] + i[f"repairs_{kind}"] + cost * i["tax"]) / 12 * grow
    returns = share * i["share_return"] / 12
    charge = (debt + bills + returns) / (1 - i["empty"]) + i["utilities"] * grow
    market = i["market_rent"] * (1 + i["rent_growth"]) ** (year - 1)
    return {"charge": charge, "market": market, "debt": debt, "loan": loan, "share": share, "soft": soft, "given": cost * given,
            "cost": cost, "gap": charge / market - 1}


def cheaper_from(i, option):
    """First year in which the co-op is cheaper than the market, or None within 60 years."""
    return next((y for y in range(1, 61) if home(i, *option, year=y)["gap"] < 0), None)


def soft_share_needed(i, kind="old"):
    """Share of the cost a funder must lend at 0% to match market rent in year 1, or None if even the most is not enough."""
    most = 1 - i["member_share"] / i[f"{kind}_cost"]
    if home(i, kind, most, 0.0)["gap"] > 0:
        return None
    low, high = 0.0, most
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if home(i, kind, max(mid, 1e-12), 0.0)["gap"] > 0 else (low, mid)
    return high


def affordable_cost(i, kind="new"):
    """All-in cost per home at which an ordinary loan matches market rent in year 1."""
    low, high = 0.0, 1_000_000.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if home(dict(i, **{f"{kind}_cost": mid}), kind, 0.0, 0.0)["gap"] < 0 else (low, mid)
    return low


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def when(year):
    return "Not within 60 years" if year is None else f"Year {year}"


def results_markdown(i):
    L = [f"Market rent for two bedrooms, utilities included: **{usd(i['market_rent'])} a month.**", "",
         "| | " + " | ".join(n for n, *_ in OPTIONS) + " |", "|---|" + "---:|" * len(OPTIONS)]
    now = [home(i, *o) for _, *o in OPTIONS]
    rows = [("Cost per home", lambda k, o: usd(now[k]["cost"])), ("Each household's share", lambda k, o: usd(now[k]["share"])),
            ("Funder's 0% loan per home", lambda k, o: usd(now[k]["soft"])), ("Land or grants per home", lambda k, o: usd(now[k]["given"])),
            ("**Monthly cost in year 1**", lambda k, o: f"**{usd(now[k]['charge'])}**"),
            ("Compared with market rent, year 1", lambda k, o: f"{now[k]['gap']:+.0%}")]
    rows += [(f"Year {y}", lambda k, o, y=y: f"{home(i, *o, year=y)['gap']:+.0%}") for y in (10, 20, 41)]
    rows.append(("First cheaper than the market", lambda k, o: when(cheaper_from(i, o))))
    same = dict(i, cost_growth=i["rent_growth"])
    rows.append(("Year 41, if costs rise no faster than rents", lambda k, o: f"{home(same, *o, year=41)['gap']:+.0%}"))
    for name, f in rows:
        L.append(f"| {name} | " + " | ".join(f(k, o) for k, (_, *o) in enumerate(OPTIONS)) + " |")
    L += ["", f"With an ordinary loan, a new home would have to cost about **{usd(round(affordable_cost(i), -3))}** in all to match market rent from the first year. "
          f"For an older building, a funder would have to lend about **{soft_share_needed(i):.0%}** of the cost at 0%.", "",
          "Year 1 compared with market rent, if things change:", "", "| Change | " + " | ".join(n for n, *_ in OPTIONS) + " |", "|---|" + "---:|" * len(OPTIONS)]
    for name, change in STRESS:
        L.append(f"| {name} | " + " | ".join(f"{home(dict(i, **change), *o)['gap']:+.0%}" for _, *o in OPTIONS) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
