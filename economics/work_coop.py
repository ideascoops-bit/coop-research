#!/usr/bin/env python3
"""Working through a French business co-op (CAE): what a person keeps, and how many people it needs.

    python3 economics/work_coop.py
"""
import math
from pathlib import Path

import yaml

import french_budget as fb

INPUTS = Path(__file__).resolve().parent / "work_coop.yaml"
SALES = (10_000, 20_000, 40_000)


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def eur(x):
    return f"{'-' if round(x) < 0 else ''}€{abs(round(x)):,}"


def employer_cost(f, pay):
    """Gross pay plus employer charges, without salary tax."""
    return fb.employer_cost(f, pay) - fb.salary_tax(f, pay)


def gross_from(cost, total):
    """Gross pay that uses up `total`, by halving the range."""
    low, high = 0.0, max(total, 0.0)
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if cost(mid) < total else (low, mid)
    return low


def keeps(i, f, sales, dues=0, relief=False):
    """Yearly pay after social charges, before income tax and other business costs."""
    left = sales * (1 - i["fee"]) - dues * 12
    cut = i["relief"] if relief else 0
    return gross_from(lambda g: employer_cost(f, g) - g * cut, left) * (1 - i["worker_rate"])


def solo(i, sales):
    return sales * (1 - i["solo_rate"])


def average_sales(i):
    return i["sales"] / i["people"]


def people_needed(i, f, dues=0):
    """People selling the average amount needed to pay one manager and an office, without grants."""
    return (employer_cost(f, i["manager"]) + i["office"]) / (average_sales(i) * i["fee"] + dues * 12)


def results_markdown(i, f):
    L = ["**What one person keeps in a year,** after social charges, before income tax and costs such as travel or tools:", "",
         "| Sales in a year | On your own (micro-entreprise) | In a co-op, 10% fee | In a co-op, with the draft's extra monthly dues |", "|---:|---:|---:|---:|"]
    for s in SALES:
        def span(dues):
            return f"{eur(keeps(i, f, s, dues))} to {eur(keeps(i, f, s, dues, True))}"
        L.append(f"| {eur(s)} | {eur(solo(i, s))} | {span(0)} | {span(i['draft_dues'])} |")
    L += ["", "The lower co-op figure has no cut in employer charges for low pay. The higher one has the largest cut. The truth is probably between them.", "",
          f"**What a co-op needs:** one manager and a small office cost about {eur(employer_cost(f, i['manager']) + i['office'])} a year. If everyone sells the national average of about "
          f"{eur(average_sales(i))}, that takes about **{math.ceil(people_needed(i, f))} people** at a 10% fee, or {math.ceil(people_needed(i, f, i['draft_dues']))} with the draft's dues as well.", "",
          f"**What real ones have:** about {i['people'] / i['coops']:.0f} people each on average, and grants make up {i['grants']:.0%} of the support teams' income."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load(), fb.load()))
