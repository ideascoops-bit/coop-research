#!/usr/bin/env python3
"""A retiring owner sells to the workers: can the business pay, and what does the owner get?

    python3 economics/handover.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "handover.yaml"


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def payment(loan, rate, years):
    """Level yearly payment."""
    return loan / years if rate == 0 else loan * rate / (1 - (1 + rate) ** -years)


def owed(loan, rate, years, after):
    """Still owed after `after` yearly payments."""
    left, pay = loan, payment(loan, rate, years)
    for _ in range(after):
        left = left * (1 + rate) - pay
    return left


def bank(i):
    return i["price"] * i["bank_share"]


def seller(i):
    return i["price"] - bank(i)


def payments(i):
    return payment(bank(i), i["bank_rate"], i["bank_years"]) + payment(seller(i), i["seller_rate"], i["seller_years"])


def owner_work(i):
    """Yearly cost of paying someone for the hours the owner gave free."""
    return i["owner_hours"] * i["hour_cost"] * 52


def spare(i, paid_work=False, drop=0.0):
    """Cash left after loan payments."""
    return i["profit"] * (1 - drop) - (owner_work(i) if paid_work else 0) - payments(i)


def affordable_price(i):
    """Highest price the business can pay off once the owner's work is paid for, with nothing to spare."""
    return i["price"] * (i["profit"] - owner_work(i)) / payments(i)


def owner_gets(i):
    """What the owner has received, before tax: (all goes well, closes early, never sold)."""
    pay = payment(seller(i), i["seller_rate"], i["seller_years"])
    n, sale = i["close_year"], i["price"] * i["resale"]
    bank_left = owed(bank(i), i["bank_rate"], i["bank_years"], n)
    seller_left = owed(seller(i), i["seller_rate"], i["seller_years"], n)
    rest = min(max(sale - bank_left, 0), seller_left)
    return bank(i) + pay * i["seller_years"], bank(i) + pay * n + rest, sale


def results_markdown(i):
    well, early, never = owner_gets(i)
    fall = spare(i) / i["profit"]
    low = {**i, "price": i["story_price"]}
    low_well, low_early, low_never = owner_gets(low)
    return "\n".join([
        f"**Example:** a shop sells for {usd(i['price'])}. Lenders pay the owner {usd(bank(i))} on the first day. The owner lends the workers the other "
        f"{usd(seller(i))} and is repaid over {i['seller_years']} years.", "",
        "| Each year | If the owner did little unpaid work | If someone must be paid to do the owner's work |",
        "|---|---:|---:|",
        f"| Profit before loan payments | {usd(i['profit'])} | {usd(i['profit'])} |",
        f"| Pay for the owner's old work, {i['owner_hours']} hours a week | $0 | {usd(-owner_work(i))} |",
        f"| Loan payments | {usd(-payments(i))} | {usd(-payments(i))} |",
        f"| **Left over** | **{usd(spare(i))}** | **{usd(spare(i, True))}** |", "",
        f"In the first case, profit could fall by about {fall:.0%} before the shop missed a payment. In the second, it cannot pay from the first year. "
        f"The price would have to drop to about {usd(affordable_price(i))} just to break even.", "",
        "| What the owner receives, before tax | |",
        "|---|---:|",
        f"| The shop does well and repays everything | {usd(well)} over {i['seller_years']} years, with interest |",
        f"| The shop closes after {i['close_year']} years | {usd(early)} |",
        f"| No buyer is found and the owner closes | {usd(never)} |", "",
        f"**At a lower price of {usd(low['price'])},** the shop can pay for the owner's old work and still have about {usd(spare(low, True))} a year left. "
        f"The owner would then receive {usd(low_well)}, {usd(low_early)} or {usd(low_never)} in the same three cases."])


if __name__ == "__main__":
    print(results_markdown(load()))
