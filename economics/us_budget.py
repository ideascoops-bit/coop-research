#!/usr/bin/env python3
"""Options for closing the US clinic's budget (finding F-003).

    python3 economics/us_budget.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "us_budget.yaml"
OPTIONS = [("Plan as written", "team_now", "promises_now", "benefits_now"),
           ("Realistic team, same promises", "team_real", "promises_now", "benefits_real"),
           ("Realistic team, simpler promises", "team_real", "promises_simple", "benefits_real")]
STRESS = [("As above", {}),
          ("Doctors paid $330,000, the wider primary care median", {"doctor_pay": 330_000}),
          ("Insurance costs three times as much", {"insurance": 36_000}),
          ("Benefits cost 30% of pay", {"benefits_real": 0.30}),
          ("Only 850 families join", {"families": 850})]


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def pay_cost(i, pay, benefits):
    """Pay plus the employer's Social Security, Medicare and benefits."""
    return pay * (1 + 0.0145 + benefits) + min(pay, i["wage_base"]) * 0.062


def budget(i, team, promises, benefits):
    revenue = i["families"] * i["dues"] * 12
    staff = sum(n * pay_cost(i, pay, i[benefits]) for n, pay, _ in i[team])
    doctors = sum(n for n, _, role in i[team] if role == "doctor")
    fund, excess, education, reserve = i[promises]
    insurance = 0 if fund else doctors * i["insurance"]
    malpractice = revenue * (fund + excess) + insurance
    fixed = staff + i["running_costs"] + insurance
    share = fund + excess + education + reserve
    return {"revenue": revenue, "staff": staff, "running": i["running_costs"], "malpractice": malpractice,
            "education": revenue * education, "reserve": revenue * reserve,
            "left": revenue * (1 - share) - fixed, "break_even": fixed / (1 - share) / i["families"] / 12,
            "patients": i["families"] * i["people"] / doctors}


def stressed(i, change):
    j = dict(i, **{k: v for k, v in change.items() if k != "doctor_pay"})
    if "doctor_pay" in change:
        j["team_real"] = [[n, change["doctor_pay"] if role == "doctor" else pay, role] for n, pay, role in i["team_real"]]
    return budget(j, *OPTIONS[2][1:])


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def results_markdown(i):
    b = [budget(i, *option) for _, *option in OPTIONS]
    L = ["| A year | " + " | ".join(name for name, *_ in OPTIONS) + " |", "|---|" + "---:|" * len(OPTIONS)]
    for name, key, sign in (("Dues at ${:,} a month".format(i["dues"]), "revenue", 1), ("Staff, with taxes and benefits", "staff", -1),
                            ("Space, records, supplies, legal", "running", -1), ("Malpractice protection", "malpractice", -1),
                            ("Student doctors and nurses", "education", -1), ("Reserve", "reserve", -1), ("**Left over**", "left", 1)):
        cells = [usd(sign * x[key]) for x in b]
        L.append(f"| {name} | " + " | ".join(f"**{c}**" if key == "left" else c for c in cells) + " |")
    L.append("| Monthly dues needed to break even | " + " | ".join(f"${x['break_even']:,.0f}" for x in b) + " |")
    L += ["", f"Each doctor would have about **{b[0]['patients']:.0f} patients** in every option.", "",
          "How the simpler plan copes if things go worse:", "", "| Change | Left over | Monthly dues needed |", "|---|---:|---:|"]
    for name, change in STRESS:
        x = stressed(i, change)
        L.append(f"| {name} | {usd(x['left'])} | ${x['break_even']:,.0f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
