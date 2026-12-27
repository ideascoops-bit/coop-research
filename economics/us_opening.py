#!/usr/bin/env python3
"""What it costs to open the US clinic and grow to full size, month by month.

    python3 economics/us_opening.py

Savings and scholarships wait until the clinic is full. Dues, pay and prices stay flat.
"""
from pathlib import Path

import yaml

import us_budget

INPUTS = Path(__file__).resolve().parent / "us_opening.yaml"
MONTHS = 360
PLANS = [("Hire everyone at the start", {"staged": False}),
         ("Add doctors as families join", {"staged": True}),
         ("Same, with {founding} founding families", {"staged": True, "start": "founding"})]
STRESS = [("As above", {}),
          ("Filling takes twice as long", {"fill_months": 42}),
          ("Only 700 families ever join", {"demand": 700}),
          ("Doctors paid $330,000", {"doctor_pay": 330_000}),
          ("Setting up costs twice as much", {"setup_first": 200_000, "setup_next": 100_000})]


def load():
    own = {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}
    return dict(us_budget.load(), **own)


def run(i, staged, start=0, demand=None, most=None, **change):
    """Return the monthly history. Month 0 is opening day; earlier months are preparation.

    start: families who join on opening day; demand: most families who would ever join; most: most doctors hired.
    """
    i = dict(i, **change)
    each, size = i["families_each"], len(i["teams"])
    demand = min(demand or size * each, size * each)
    start = i[start] if isinstance(start, str) else start
    pay = lambda p: i["doctor_pay"] if p == 260_000 and "doctor_pay" in i else p
    team = [sum(n * us_budget.pay_cost(i, pay(p), i["benefits_real"]) for n, p in t) / 12 for t in i["teams"]]
    lead = i["lead_months"]
    hired = [-lead] if staged else [-lead] * size       # month each team starts being paid
    panel = [0.0] * size
    waiting, cash, low, history = min(start, demand), 0.0, 0.0, []
    for month in range(-lead, MONTHS):
        open_doctors = [d for d, h in enumerate(hired) if month >= h + lead]
        for d in open_doctors:                          # founding families first, then steady growth
            room = min(each - panel[d], demand - sum(panel))
            joining = min(waiting, room)
            waiting -= joining
            panel[d] += joining if joining else min(each / i["fill_months"], room)
        families = sum(panel)
        setup = sum(i["setup_first"] if d == 0 else i["setup_next"] for d, h in enumerate(hired) if h == month)
        n = len(hired)
        costs = (sum(team[:n]) + n * i["insurance"] / 12 + i["legal"] / 12 + i["records"] / 12 * n / size
                 + i["space"] / 12 * (1 if n > 2 else i["space_small"]) + i["supplies"] / 12 * families / (size * each))
        left = families * i["dues"] - costs
        cash += left - setup
        low = min(low, cash)
        history.append({"month": month, "families": families, "doctors": n, "left": left, "setup": setup, "cash": cash})
        newest_open = len(open_doctors) == n
        if staged and newest_open and n < (most or size) and panel[n - 1] >= i["hire_at"] * each and families < demand:
            hired.append(month + 1)
    return history


def summary(history):
    opened = [h for h in history if h["month"] >= 0]
    need = -min(h["cash"] for h in history)
    lasting = next((h["month"] for k, h in enumerate(opened) if all(x["left"] >= 0 for x in opened[k:])), None)
    repaid = next((h["month"] for k, h in enumerate(opened) if all(x["cash"] >= 0 for x in opened[k:])), None)
    end = opened[-1]
    full = next(h["month"] for h in opened if h["families"] >= end["families"] - 1e-6)
    return {"need": need, "full": full, "pays_its_way": lasting, "repaid": repaid, "families": end["families"],
            "doctors": end["doctors"], "yearly": end["left"] * 12}


def by_size(i, start=0):
    """A clinic that stops growing at one, two, three or four doctors."""
    return [summary(run(i, True, start, n * i["families_each"], n)) for n in range(1, len(i["teams"]) + 1)]


def usd(x):
    return us_budget.usd(round(x, -3))


def when(month):
    return "Never" if month is None else f"Month {month + 1}"


def results_markdown(i):
    s = [summary(run(i, **o)) for _, o in PLANS]
    names = [n.format(**i) for n, _ in PLANS]
    L = ["| | " + " | ".join(names) + " |", "|---|" + "---:|" * len(PLANS)]
    for label, f in (("**Money needed to open and grow**", lambda x: f"**{usd(x['need'])}**"), ("Clinic is full", lambda x: when(x["full"])),
                     ("Dues cover the bills for good", lambda x: when(x["pays_its_way"])), ("Opening money earned back", lambda x: when(x["repaid"]))):
        L.append(f"| {label} | " + " | ".join(f(x) for x in s) + " |")
    L += ["", "Money needed if things go worse:", "", "| Change | " + " | ".join(names) + " |", "|---|" + "---:|" * len(PLANS)]
    for label, change in STRESS:
        cells = []
        for _, o in PLANS:
            x = summary(run(i, **o, **change))
            cells.append(usd(x["need"]) if x["pays_its_way"] is not None else "Loses money every year")
        L.append(f"| {label} | " + " | ".join(cells) + " |")
    L += ["", "What if the clinic stops growing at a smaller size?", "",
          f"| Doctors | Families | Money needed | With {i['founding']} founding families | Left over a year, once full |", "|---:|---:|---:|---:|---:|"]
    L += [f"| {a['doctors']} | {a['families']:,.0f} | {usd(a['need'])} | {usd(b['need'])} | {usd(a['yearly'])} |"
          for a, b in zip(by_size(i), by_size(i, "founding"))]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
