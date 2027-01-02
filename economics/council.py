#!/usr/bin/env python3
"""Three sums for a town council looking at a development offer.

    python3 economics/council.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "council.yaml"


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def usd(x):
    return f"${round(x):,}"


def payback_years(i, caused=1.0):
    """Years of new tax needed to repay the incentive, if only `caused` of the tax is really due to it."""
    return i["incentive"] / (i["new_tax"] * caused)


def same_value_acres(i):
    """Acres of downtown worth as much as one big store and its parking."""
    return i["store_acre"] * i["store_acres"] / i["downtown_acre"]


def buildings_bought(i):
    """(money set aside, value of buildings it could help buy)."""
    fund = i["public_money"] * i["set_aside"]
    return fund, fund / i["deposit"]


def team(i):
    """Yearly (pay of one member, pay of the learner, whole cost, cost for each town)."""
    member = i["member_hours"] * i["weeks"] * i["member_pay"]
    learner = i["learner_hours"] * i["weeks"] * i["learner_pay"]
    total = (member * i["members"] + learner) * (1 + i["payroll_tax"]) + i["team_costs"]
    return member, learner, total, total / i["towns"]


def team_markdown(i):
    member, learner, total, each = team(i)
    hours = (i["members"] * i["member_hours"] + i["learner_hours"]) * i["weeks"] / i["towns"]
    return "\n".join([
        f"**An example, where every figure is our guess:** {i['members']} people work {i['member_hours']} hours a week each, with one learner on {i['learner_hours']} hours. {i['towns']} towns share them.", "",
        "| Each year | |", "|---|---:|",
        f"| One semi-retired member earns, before tax | {usd(member)} |",
        f"| The learner earns, before tax | {usd(learner)} |",
        f"| The whole team costs, with taxes, insurance and travel | {usd(total)} |",
        f"| **Each town pays** | **{usd(each)}** |",
        f"| Each town gets | about {hours:.0f} hours of work |"])


def results_markdown(i):
    fund, value = buildings_bought(i)
    return "\n".join([
        f"**1. Would it have come anyway?** An invented example: a project promises {usd(i['new_tax'])} a year in new tax, and asks for {usd(i['incentive'])} in help.", "",
        "| How much of the new tax is really due to the help | Years to earn it back |", "|---|---:|",
        f"| All of it, as the offer assumes | {payback_years(i):.0f} |",
        f"| {i['tipped_high']:.0%} of it | {payback_years(i, i['tipped_high']):.0f} |",
        f"| {i['tipped_low']:.0%} of it | {payback_years(i, i['tipped_low']):.0f} |", "",
        f"**2. How much land does it use?** In western North Carolina, a big store worth {usd(i['store_acre'])} an acre can cover {i['store_acres']} acres. "
        f"At {usd(i['downtown_acre'])} an acre, about **{same_value_acres(i):.0f} acres of downtown** are worth the same.", "",
        f"**3. What if a little went to ownership?** Setting aside {i['set_aside']:.0%} of a {usd(i['public_money'])} plan makes {usd(fund)}. "
        f"As a {i['deposit']:.0%} deposit, that could help buy about **{usd(value)} of buildings**."])


if __name__ == "__main__":
    print(results_markdown(load()))
    print()
    print(team_markdown(load()))
