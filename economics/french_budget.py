#!/usr/bin/env python3
"""Bottom-up budget for the French clinic in docs/13 (finding F-012).

    python3 economics/french_budget.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "french_budget.yaml"


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def salary_tax(i, pay):
    (a, b), (r1, r2, r3) = i["salary_tax_steps"], i["salary_tax_rates"]
    return min(pay, a) * r1 + max(0, min(pay, b) - a) * r2 + max(0, pay - b) * r3


def employer_cost(i, pay):
    """Gross salary plus employer contributions and salary tax."""
    c = i["social_ceiling"]
    extra = pay * (i["all_pay"] + i["accident"]) + min(pay, 4 * c) * i["under_4_ceilings"]
    extra += min(pay, c) * i["under_ceiling"]
    if pay > c:
        extra += (min(pay, 8 * c) - c) * i["over_ceiling"] + min(pay, 8 * c) * i["balance_rate"]
    return pay + extra + salary_tax(i, pay)


def budget(i, staff):
    revenue = i["households"] * i["dues"] * 12
    gross = sum(n * pay for n, pay in i[staff])
    cost = sum(n * employer_cost(i, pay) for n, pay in i[staff])
    other = cost * i["other_costs"]
    promises = revenue * i["other_promises"]
    left = revenue - promises - cost - other
    return {"revenue": revenue, "gross": gross, "staff": cost, "charge": cost / gross - 1, "other": other,
            "promises": promises, "left": left, "gps": i[staff][0][0]}


def gps_needed(i):
    return i["households"] * i["people"] / i["patients_per_gp"]


def visits(i, staff="right_sized"):
    """Yearly GP visits: what members would use, up to what the GPs can offer."""
    per_patient = i["visits_per_gp"] / i["patients_per_gp"]
    return min(i["households"] * i["people"] * per_patient, i[staff][0][0] * i["visits_per_gp"])


def spare_escrow(i):
    """Escrow money the smaller team no longer needs."""
    b = budget(i, "right_sized")
    return b["revenue"] * i["escrow_share"] - b["gps"] * i["escrow_per_gp"]


def ten_years(i):
    b, rows = budget(i, "right_sized"), []
    treasury = escrow = overflow = 0.0
    for year in range(1, 11):
        treasury = treasury * (1 + i["yield"]) + b["revenue"] * i["treasury_share"]
        escrow = escrow * (1 + i["yield"]) + i["escrow_per_gp"]
        # Above the cap, money moves to the GP's own retirement account, as in docs/13.
        overflow = overflow * (1 + i["yield"]) + max(0.0, escrow - i["escrow_cap"])
        escrow = min(escrow, i["escrow_cap"])
        costs = (b["staff"] + b["other"]) * (1 + i["cost_growth"]) ** (year - 1)
        rows.append({"year": year, "treasury": treasury, "bursary": b["revenue"] * i["bursary_share"] * year,
                     "escrow": escrow, "overflow": overflow, "spare": spare_escrow(i) * year, "left": b["left"],
                     "left_rising": b["revenue"] - b["promises"] - costs})
    return rows


def ten_years_markdown(i):
    L = ["| Year | Treasury reserve | Bursary money paid in, total | Malpractice fund, each GP | Retirement money, each GP "
         "| Spare escrow money, total | Left for specialist fees that year | Same, if costs rise "
         f"{i['cost_growth']:.0%} a year and dues do not |", "|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in ten_years(i):
        L.append(f"| {r['year']} | " + " | ".join(eur(r[k]) for k in (
            "treasury", "bursary", "escrow", "overflow", "spare", "left", "left_rising")) + " |")
    return "\n".join(L) + "\n"


def eur(x):
    return f"{'-' if round(x) < 0 else ''}€{abs(round(x)):,}"


def results_markdown(i):
    a, b = budget(i, "as_written"), budget(i, "right_sized")
    rows = [("GPs", lambda x: str(x["gps"])), ("Members' dues", lambda x: eur(x["revenue"])),
            ("Salaries", lambda x: eur(-x["gross"])),
            ("Employer charges and salary tax", lambda x: eur(x["gross"] - x["staff"])),
            ("Rent, equipment and other running costs", lambda x: eur(-x["other"])),
            ("Reserve, bursaries, escrow and insurance (38%)", lambda x: eur(-x["promises"])),
            ("**Left for specialist fees**", lambda x: f"**{eur(x['left'])}**"),
            ("Per household", lambda x: eur(x["left"] / i["households"]))]
    L = ["| A year | First version | Chosen plan |", "|---|---:|---:|"]
    L += [f"| {name} | {f(a)} | {f(b)} |" for name, f in rows]
    L += ["", f"- Employer charges and salary tax add **{a['charge']:.0%}** to salaries.",
          f"- Members would need about **{gps_needed(i):.1f} full-time GPs**, at the median of "
          f"{i['patients_per_gp']:,} patients each in French health centres."]
    v = visits(i)
    L.append(f"- Consultation fees could add up to **{eur(v * i['consultation_fee'])}** a year "
             f"({v:,.0f} visits at €{i['consultation_fee']}). They are not counted above.")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()) + "\n" + ten_years_markdown(load()))
