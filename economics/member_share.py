#!/usr/bin/env python3
"""What a small co-op owes its members when they retire or die, and whether it has the cash.

    python3 economics/member_share.py
"""
from pathlib import Path

import yaml

INPUTS = Path(__file__).resolve().parent / "member_share.yaml"


def load():
    return {k: v[0] for k, v in yaml.safe_load(INPUTS.read_text(encoding="utf-8")).items()}


def usd(x):
    return f"${round(x):,}"


def account(i):
    """What one member, or their family, is owed after their years in."""
    return i["share"] + i["kept"] * i["years_in"]


def spread_out(i):
    """Steady state, members leaving evenly: (cash in, cash out) a year."""
    leave = i["members"] / i["years_in"]
    return i["members"] * i["kept"] + leave * i["share"], leave * account(i)


def all_at_once(i, replaced=True):
    """Everyone leaves together: (cash in, cash owed) over the payout years."""
    cash = i["members"] * (i["share"] + i["kept"] * i["pay_over"]) if replaced else 0
    return cash, i["members"] * account(i)


def extra_per_town(i):
    """What each town must pay on top, each year, for the accounts to grow."""
    return i["members"] * i["kept"] / i["towns"]


def results_markdown(i):
    sin, sout = spread_out(i)
    ain, aout = all_at_once(i)
    return "\n".join([
        f"**Example:** each of {i['members']} members buys a {usd(i['share'])} share. Each year the co-op keeps {usd(i['kept'])} of earnings in each member's account. "
        f"After {i['years_in']} years, one member is owed **{usd(account(i))}**.", "",
        "| Who leaves | Cash coming in | Cash owed |", "|---|---:|---:|",
        f"| One member every {i['years_in'] / i['members']:.0f} years | {usd(sin)} a year | {usd(sout)} a year |",
        f"| All {i['members']} together, and new people replace them | {usd(ain)} over {i['pay_over']} years | {usd(aout)} |",
        f"| All {i['members']} together, and nobody replaces them | $0 | {usd(aout)} |", "",
        f"**This only works if the co-op earns more than it costs.** For our shared team, each town would pay about {usd(extra_per_town(i))} a year more."])


if __name__ == "__main__":
    print(results_markdown(load()))
