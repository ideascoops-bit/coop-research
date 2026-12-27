#!/usr/bin/env python3
"""Does linking co-ops make them more robust, or spread failure?

Each co-op has a random yearly result, part shared (recession) and part its own.
Compared arrangements:
  alone      no links
  linked     co-ops trade with each other but share no reserves
  fund       linked, plus a common reserve with a limit on aid to any one co-op
  unlimited  linked, plus a common reserve and a call on every survivor's own reserve
Derivation and results: docs/17-blueprint-library.md.
"""
import math
import random
from concurrent.futures import ProcessPoolExecutor

MODES = ("alone", "linked", "fund", "unlimited")


def diversification_floor(n, correlation):
    """Volatility of the average co-op's result relative to one alone."""
    return math.sqrt(correlation + (1 - correlation) / n)


def run_once(c, n, mode, rng):
    """Return years-of-failure per co-op (None = survived)."""
    pooled = c["pooled_share"] if mode in ("fund", "unlimited") else 0.0
    own = [c["start_reserve"] * (1 - pooled)] * n
    fund = c["start_reserve"] * pooled * n
    failed = [None] * n
    links = 0 if mode == "alone" else min(c["partners"], n - 1)
    a, b = math.sqrt(c["common_shock"]), math.sqrt(1 - c["common_shock"])
    mean = c["mean_result"] - (c["guarantee_drag"] if mode == "unlimited" else 0.0)
    hit = [0] * n
    for year in range(1, c["years"] + 1):
        shared = rng.gauss(0, 1)
        shocks = [rng.gauss(0, 1) for _ in range(n)]
        limit = fund if mode == "unlimited" else c["aid_cap"] * fund
        down = []
        for i in range(n):
            if failed[i]:
                continue
            result = (mean + c["result_sd"] * (a * shared + b * shocks[i])
                      - c["partner_loss"] * hit[i])
            if result > 0:
                fund += pooled * result
                result *= 1 - pooled
            own[i] += result
        for i in range(n):
            if failed[i] or own[i] >= 0:
                continue
            need = -own[i]
            aid = min(need, limit, fund)
            if mode == "unlimited" and aid < need:
                others = [j for j in range(n) if j != i and not failed[j] and own[j] > 0]
                call = min(need - aid, sum(own[j] for j in others))
                total = sum(own[j] for j in others)
                for j in others:
                    own[j] -= call * own[j] / total
                aid_total = aid + call
            else:
                aid_total = aid
            if aid_total >= need - 1e-12:
                fund -= aid
                own[i] = 0.0
            else:                       # aid is spent before the rescue fails
                if mode == "unlimited":
                    fund -= aid
                failed[i] = year
                down.append(i)
        alive = n - sum(f is not None for f in failed)
        own = [min(x, c["reserve_cap"] * (1 - pooled)) for x in own]
        fund = min(fund, c["reserve_cap"] * pooled * alive) if alive else 0.0
        hit = [sum((i + k) % n in down for k in range(1, links + 1)) for i in range(n)]
    return failed


def measure(c, n, mode):
    """Failure rate per co-op, and chance that at least half the network fails."""
    rng = random.Random(c["seed"] + n)   # same shocks for every mode
    lost = collapses = early = 0
    for _ in range(c["draws"]):
        failed = run_once(c, n, mode, rng)
        count = sum(f is not None for f in failed)
        lost += count
        early += sum(f is not None and f <= 5 for f in failed)
        collapses += count >= n / 2
    total = c["draws"] * n
    return {"failure": lost / total, "failure5": early / total, "collapse": collapses / c["draws"]}


def variants(c):
    return [("Central case", c),
            ("Shocks mostly shared (correlation 0.8)", dict(c, common_shock=0.8)),
            ("Heavy dependence on partners (loss 0.10)", dict(c, partner_loss=0.10)),
            ("A guarantee weakens discipline (surplus 2% lower when unlimited)", dict(c, guarantee_drag=0.02))]


def results_markdown(c):
    names = {"alone": "Alone", "linked": "Linked, no shared fund", "fund": "Linked, capped shared fund",
             "unlimited": "Linked, unlimited mutual guarantee"}
    jobs = [(q, n, mode) for _, q in variants(c) for mode in MODES for n in c["sizes"]]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = iter(list(pool.map(measure, *zip(*jobs))))
    out = []
    for title, q in variants(c):
        out += [f"#### {title}", "", "Chance that a given co-op fails within "
                f"{c['years']} years (chance that half the network or more fails):", "",
                "| Arrangement | " + " | ".join(f"{n} co-op{'s' if n > 1 else ''}" for n in c["sizes"]) + " |",
                "|---|" + "---:|" * len(c["sizes"])]
        for mode in MODES:
            cells = [next(results) for _ in c["sizes"]]
            out.append(f"| {names[mode]} | " + " | ".join(
                f"{r['failure']:.0%} ({r['collapse']:.0%})" for r in cells) + " |")
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


if __name__ == "__main__":
    import model
    config = model.load()["network"]
    print("stand-alone five-year survival:", 1 - measure(config, 1, "alone")["failure5"])
    print(results_markdown(config))
