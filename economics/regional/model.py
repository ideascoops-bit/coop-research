#!/usr/bin/env python3
"""Regional co-op model: can co-ops spread, lower living costs and shift wealth?

It is a *difference* model: every output is the change relative to the same
economy without co-ops. Nothing is assumed to spread; coverage grows only when
co-ops earn a surplus and retain it. Derivations: docs/16-mathematical-model.md.

Only the standard library and PyYAML are needed.
"""
import csv
import importlib.util
import io
import math
import random
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SECTORS = ("housing", "grocery", "health", "childcare", "worker")
SALVAGE = {"housing": 0.7}  # share of equity recovered when a co-op fails; 0 elsewhere


# ---------------------------------------------------------------- inputs
def load_node_model():
    spec = importlib.util.spec_from_file_location(
        "open_health_coop_v2", HERE.parent / "open-health-coop-v2.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def node_viability():
    """What the documented 1,000-family health node earns, from the V2 model."""
    v2 = load_node_model()
    base = v2.load_config()

    def result(cfg):
        households = cfg["families"] * 12
        revenue = households * cfg["dues"]
        ops = v2.ops_cost_year1(cfg)
        promised = cfg["edu_pct"] + cfg["indemnity_pct"]
        return {
            "ops": ops,
            "surplus_share": (revenue * (1 - promised) - ops) / revenue,
            # dues that pay costs + education + indemnity and nothing else
            "breakeven_dues": ops / (1 - promised) / households,
            # dues at which operations really do fit in the published 62%
            "vector_dues": ops / cfg["ops_pct"] / households,
        }

    # Benchmarks already recorded in docs/assumptions.md A-023, A-026, A-028.
    bench = dict(base, benefits=0.25,
                 salaries=4 * 329_543 + 2 * 95_000 + 110_000 + 3 * 97_550)
    return {"as documented": result(base), "at the repo's own pay benchmarks": result(bench)}


def load():
    with open(HERE / "assumptions.yaml", encoding="utf-8") as source:
        data = yaml.safe_load(source)
    node = node_viability()["as documented"]["surplus_share"]
    data["parameters"]["health_surplus"]["value"] = node
    return data


def central(data):
    return {k: float(v["value"]) for k, v in data["parameters"].items()}


def extreme(data, favourable):
    """All ranges at the end that helps (or hurts) the thesis."""
    out = {}
    for key, v in data["parameters"].items():
        other = "low" if v["good"] == "high" else "high"
        out[key] = float(v[v["good"]] if favourable else v[other])
    return out


# ---------------------------------------------------------------- closed forms
def rent_discount(age, opex, premium, growth):
    """Cost-rent saving versus market rent after `age` years.

    Market rent grows at `growth`. The co-op's operating cost does too, but its
    capital charge is fixed in nominal terms at entry.
    """
    return 1 - opex - (1 - opex) * (1 + premium) / (1 + growth) ** age


def margin(p, sector):
    """(incumbent margin, co-op cost penalty), as shares of sales."""
    if sector == "health":
        s = p["health_surplus"]
        return (s, 0.0) if s >= 0 else (0.0, -s)
    return p[f"{sector}_margin"], p[f"{sector}_penalty"]


def reproduction_number(p, sector, age=20):
    """New coverage financed over a co-op's expected life, per unit of coverage.

    Above 1 co-ops spread from their own surplus; below 1 they die out unless
    outsiders keep paying. Housing uses the discount at a given building age.
    """
    if sector == "housing":
        surplus = rent_discount(age, p["housing_opex"], p["housing_premium"], p["rent_growth"])
        equity = p["price_to_rent"] * (1 - p["housing_ltv"])
        fail = p["housing_failure"] * (1 - SALVAGE["housing"])
    else:
        gross, penalty = margin(p, sector)
        surplus, equity, fail = gross - penalty, p[f"{sector}_equity"], p["failure"]
    return p["retention"] * surplus / (equity * fail)


def growth_rate(p, sector, age=20):
    """Self-financed yearly growth of coverage, after failures."""
    if sector == "housing":
        surplus = rent_discount(age, p["housing_opex"], p["housing_premium"], p["rent_growth"])
        equity = p["price_to_rent"] * (1 - p["housing_ltv"])
        fail = p["housing_failure"] * (1 - SALVAGE["housing"])
    else:
        gross, penalty = margin(p, sector)
        surplus, equity, fail = gross - penalty, p[f"{sector}_equity"], p["failure"]
    return p["retention"] * max(surplus, 0.0) / equity - fail


def ceiling(p, coverage=1.0, age=None):
    """Most that can move to members and workers per $1 of all household spending."""
    x = 0.0 if age is None else (1 + p["housing_premium"]) / (1 + p["rent_growth"]) ** age
    out = {"housing": p["housing_share"] * (1 - p["housing_opex"]) * (1 - x)}
    for sector in SECTORS[1:]:
        gross, penalty = margin(p, sector)
        out[sector] = p[f"{sector}_share"] * (gross if age is None else gross - penalty)
    return {k: v * coverage for k, v in out.items()}


# ---------------------------------------------------------------- simulation
def simulate(data, p, invest=0.0):
    """Return one row per year. All money is real USD per year for the economy,
    detrended: spending and wealth are held at today's scale, so accumulated
    differences grow at the return minus economy-wide growth.

    `invest` is the share of all household spending that members voluntarily move
    each year from other savings into co-op shares, half to housing and half to
    worker-owned firms. It is their own money, so it is never counted as a gain.
    """
    fx, groups = data["fixed"], data["groups"]
    n = range(4)
    spending = fx["households"] * fx["mean_household_spending_usd"]
    wealth0 = fx["households"] * fx["mean_household_net_worth_usd"]
    psi, keep = p["owner_loss_share"], p["retention"]

    size = {s: p[f"{s}_share"] * spending for s in SECTORS}
    equity = {s: p.get(f"{s}_equity", 0.0) for s in SECTORS}
    equity["housing"] = p["price_to_rent"] * (1 - p["housing_ltv"])
    failure = {s: p["failure"] for s in SECTORS}
    failure["housing"] = p["housing_failure"]
    seed = min(p["seed_coverage"], p["max_coverage"])
    cover = {s: seed for s in SECTORS}
    fund = {s: 0.0 for s in SECTORS}
    contributed = sum(seed * size[s] * equity[s] for s in SECTORS)  # not a gain
    vintages = {0: seed}                        # housing coverage by building age
    dw = [0.0] * 4                              # private wealth difference by group
    commons_by_group = [0.0] * 4
    previous_level, rows = [0.0, 0.0], []

    for year in range(1, fx["horizon_years"] + 1):
        gain = [0.0] * 4
        price_cut = [0.0] * 4
        led = dict.fromkeys(("members", "workers", "retained", "owners", "waste", "redeployed"), 0.0)
        opening_commons = sum(fund.values()) + sum(cover[s] * size[s] * equity[s] for s in SECTORS)
        written_off = invested = 0.0

        for s in SECTORS:
            sales = cover[s] * size[s]
            if s == "housing":
                gross = size[s] * sum(
                    c * rent_discount(a, p["housing_opex"], p["housing_premium"], p["rent_growth"])
                    for a, c in vintages.items())
                penalty = 0.0
            else:
                g, e = margin(p, s)
                gross, penalty = g * sales, e * sales
            surplus = gross - penalty
            retained = keep * max(surplus, 0.0)
            paid = surplus - retained           # negative: members cover the loss
            to_workers = {"worker": 1.0, "health": 0.35 / 0.85}.get(s, 0.0) if paid > 0 else 0.0
            members, workers = paid * (1 - to_workers), paid * to_workers
            payer = groups["rent_paid"] if s == "housing" else groups["spending"]
            for i in n:
                gain[i] += members * payer[i] + workers * groups["worker_owner"][i]
                gain[i] -= psi * gross * groups["business_ownership"][i]
                price_cut[i] += members * payer[i]
            for key, amount in (("members", members), ("workers", workers), ("retained", retained),
                                ("owners", -gross), ("waste", penalty), ("redeployed", (1 - psi) * gross)):
                led[key] += amount

            # Failure, then replication out of retained surplus only.
            lost = failure[s] * cover[s]
            recovered = SALVAGE.get(s, 0.0) * lost * size[s] * equity[s]
            written_off += lost * size[s] * equity[s] - recovered
            fund[s] += retained + recovered
            room = max(p["max_coverage"] - (cover[s] - lost), 0.0)
            per_unit = size[s] * equity[s]      # equity needed for 100% coverage
            if s in ("housing", "worker"):
                amount = min(invest * spending / 2, max(room * per_unit - fund[s], 0.0))
                fund[s] += amount
                invested += amount
            new = min(fund[s] / per_unit, room)
            fund[s] -= new * per_unit
            cover[s] += new - lost
            if s == "housing":
                vintages = {a + 1: c * (1 - failure[s]) for a, c in vintages.items()}
                vintages[0] = new
            owners = [(1 - to_workers) * payer[i] + to_workers * groups["worker_owner"][i] for i in n]
            for i in n:
                commons_by_group[i] += retained * owners[i]

        commons = sum(fund.values()) + sum(cover[s] * size[s] * equity[s] for s in SECTORS)
        contributed += invested
        net_commons = commons - contributed     # negative while seed money is being lost
        for i in n:
            dw[i] = dw[i] * (1 + p["real_return"]) / (1 + p["baseline_growth"]) + groups["saving_rate"][i] * gain[i]
        base = wealth0                          # wealth and spending are both detrended
        total = base + sum(dw)
        shares = [(groups["net_worth"][i] * base + dw[i]) / total for i in n]
        # Inclusive measure: count surviving co-op assets as belonging to users.
        mix = sum(commons_by_group) or 1.0
        incl = [(groups["net_worth"][i] * base + dw[i] + net_commons * commons_by_group[i] / mix)
                / (total + net_commons) for i in n]
        level = [-sum(price_cut) / spending, -price_cut[0] / (groups["spending"][0] * spending)]
        per_b50 = fx["households"] * groups["population"][0]
        row = {"year": year}
        row.update({f"coverage_{s}": cover[s] for s in SECTORS})
        row.update({
            "price_level_all": level[0], "price_level_bottom50": level[1],
            "inflation_change_all": level[0] - previous_level[0],
            "inflation_change_bottom50": level[1] - previous_level[1],
            "bottom50_gain_usd": gain[0] / per_b50,
            "top1_gain_usd": gain[3] / (fx["households"] * groups["population"][3]),
            "commons_usd_per_household": commons / fx["households"],
            "commons_net_of_contributions_usd": net_commons / fx["households"],
            "invested_usd_per_household": invested / fx["households"],
            "bottom50_wealth_share": shares[0], "top1_wealth_share": shares[3],
            "bottom50_share_inclusive": incl[0], "top1_share_inclusive": incl[3],
        })
        row.update({f"ledger_{k}": v for k, v in led.items()})
        row["ledger_residual"] = (led["members"] + led["workers"] + led["retained"] + led["owners"]
                                  + led["waste"])
        row["gain_residual"] = sum(gain) - (led["members"] + led["workers"] + led["owners"] + led["redeployed"])
        row["commons_residual"] = commons - opening_commons - led["retained"] - invested + written_off
        rows.append(row)
        previous_level = level
    return rows


# ---------------------------------------------------------------- uncertainty
INVEST_CASES = (0.0, 0.0025, 0.005, 0.01, 0.02)
OUTPUTS = ("bottom50_gain_usd", "price_level_bottom50", "bottom50_share_change", "top1_share_change",
           "bottom50_inclusive_change", "coverage_housing", "coverage_worker")


def summary(data, p):
    last = simulate(data, p)[-1]
    out = {k: last[k] for k in OUTPUTS if k in last}
    out["bottom50_share_change"] = last["bottom50_wealth_share"] - data["groups"]["net_worth"][0]
    out["top1_share_change"] = last["top1_wealth_share"] - data["groups"]["net_worth"][3]
    out["bottom50_inclusive_change"] = last["bottom50_share_inclusive"] - data["groups"]["net_worth"][0]
    return out


def monte_carlo(data):
    rng = random.Random(data["fixed"]["monte_carlo_seed"])
    draws = []
    for _ in range(data["fixed"]["monte_carlo_draws"]):
        p = {k: rng.triangular(v["low"], v["high"], v["value"]) for k, v in data["parameters"].items()}
        r0 = {f"r0_{s}": reproduction_number(p, s) for s in SECTORS}
        draws.append((p, {**summary(data, p), **r0}))
    return draws


def quantile(values, q):
    values = sorted(values)
    pos = q * (len(values) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(values) - 1)
    return values[lo] + (values[hi] - values[lo]) * (pos - lo)


def rank_correlation(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=v.__getitem__)
        out = [0] * len(v)
        for rank, i in enumerate(order):
            out[i] = rank
        return out
    a, b = ranks(xs), ranks(ys)
    mean = (len(xs) - 1) / 2
    cov = sum((x - mean) * (y - mean) for x, y in zip(a, b))
    return cov / sum((x - mean) ** 2 for x in a)


# ---------------------------------------------------------------- outputs
def trajectories_csv(data):
    cases = {"central": central(data), "all assumptions favourable": extreme(data, True),
             "all assumptions unfavourable": extreme(data, False)}
    buffer, writer = io.StringIO(), None
    for name, p in cases.items():
        for row in simulate(data, p):
            row = {"case": name, **{k: (v if k == "year" else f"{v:.6g}")
                                    for k, v in row.items() if not k.endswith("residual")}}
            if writer is None:
                writer = csv.DictWriter(buffer, fieldnames=list(row), lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)
    return buffer.getvalue()


def usd(x):
    return f"{'-' if round(x) < 0 else ''}${abs(round(x)):,}"


def pct(x, d=1):
    return f"{round(100 * x, d) + 0.0:.{d}f}%"


def pp(x):
    x = round(100 * x, 2)
    return f"{x:+.2f} pp" if x else "0.00 pp"


def results_markdown(data):
    p = central(data)
    cases = [("Unfavourable", extreme(data, False)), ("Central", p), ("Favourable", extreme(data, True))]
    sims = [(n, q, simulate(data, q)) for n, q in cases]
    spend50 = (data["groups"]["spending"][0] / data["groups"]["population"][0]
               * data["fixed"]["mean_household_spending_usd"])
    L = ["### A. Does the documented health node earn a surplus?", "",
         "| Node costs | Operating cost | Surplus after education + indemnity | Break-even dues | Dues needed for the published 62/14/12/8/4 split |",
         "|---|---:|---:|---:|---:|"]
    for name, r in node_viability().items():
        L.append(f"| {name} | {usd(r['ops'])} | {pct(r['surplus_share'])} of dues | ${r['breakeven_dues']:.0f}/month | ${r['vector_dues']:.0f}/month |")
    L += ["", "### B. Can each sector spread from its own surplus? (R above 1 = yes)", "",
          "| Sector | R, unfavourable | R, central | R, favourable | Random draws with R > 1 | Central growth | Years to double |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    draws = monte_carlo(data)
    labels = {"housing": "Rental housing (20-year-old buildings)", "grocery": "Groceries", "health": "Primary care",
              "childcare": "Childcare", "worker": "Worker-owned firms"}
    for s in SECTORS:
        r = [reproduction_number(q, s) for _, q in cases]
        g = growth_rate(p, s)
        doubling = f"{math.log(2) / math.log(1 + g):.0f}" if g > 0.001 else "never"
        share = sum(o[f"r0_{s}"] > 1 for _, o in draws) / len(draws)
        L.append(f"| {labels[s]} | {r[0]:.2f} | {r[1]:.2f} | {r[2]:.2f} | {share:.0%} | {pct(growth_rate(p, s))}/yr | {doubling} |")
    L += ["", "### C. How much money is there to redistribute? (share of all household spending)", "",
          "| Sector | Absolute ceiling: 100% coverage, no inefficiency | 25% coverage, central costs, 25-year-old housing |", "|---|---:|---:|"]
    top, real = ceiling(p), ceiling(p, 0.25, 25)
    for s in SECTORS:
        L.append(f"| {labels[s].split(' (')[0]} | {pct(top[s], 2)} | {pct(real[s], 2)} |")
    L.append(f"| **Total** | **{pct(sum(top.values()), 2)}** | **{pct(sum(real.values()), 2)}** |")
    L += ["", f"### D. After {data['fixed']['horizon_years']} years, self-funded growth from a 1% start (central)", "",
          "| Outcome | Unfavourable | Central | Favourable |", "|---|---:|---:|---:|"]
    lasts = [sim[-1] for _, _, sim in sims]
    nw = data["groups"]["net_worth"]

    def line(label, f):
        L.append(f"| {label} | " + " | ".join(f(r) for r in lasts) + " |")
    line("Coverage: rental housing", lambda r: pct(r["coverage_housing"]))
    line("Coverage: worker-owned firms", lambda r: pct(r["coverage_worker"]))
    line("Yearly gain per bottom-50% household", lambda r: usd(r["bottom50_gain_usd"]))
    line("… as share of their spending", lambda r: pct(r["bottom50_gain_usd"] / spend50, 2))
    line("Bottom-50% cost-of-living level", lambda r: pct(r["price_level_bottom50"], 2))
    L.append("| Largest one-year cut to bottom-50% inflation | " + " | ".join(
        pp(min(r["inflation_change_bottom50"] for r in sim)) for _, _, sim in sims) + " |")
    line("Bottom-50% wealth share, private", lambda r: pp(r["bottom50_wealth_share"] - nw[0]))
    line("Bottom-50% wealth share, counting co-op assets as theirs", lambda r: pp(r["bottom50_share_inclusive"] - nw[0]))
    line("Top-1% wealth share", lambda r: pp(r["top1_wealth_share"] - nw[3]))
    L += ["", f"### E. {len(draws):,} random draws across every range", "",
          "| Outcome at year 30 | 5th percentile | Median | 95th percentile |", "|---|---:|---:|---:|"]
    for key, label, f in (("bottom50_gain_usd", "Yearly gain per bottom-50% household", usd),
                          ("price_level_bottom50", "Bottom-50% cost-of-living level", lambda x: pct(x, 2)),
                          ("bottom50_inclusive_change", "Bottom-50% wealth share, inclusive", pp),
                          ("top1_share_change", "Top-1% wealth share", pp)):
        v = [o[key] for _, o in draws]
        L.append(f"| {label} | {f(quantile(v, .05))} | {f(quantile(v, .5))} | {f(quantile(v, .95))} |")
    positive = sum(o["bottom50_gain_usd"] > 0 for _, o in draws) / len(draws)
    L += ["", f"The bottom half gains in {positive:.1%} of draws; the worst draw is {usd(min(o["bottom50_gain_usd"] for _, o in draws))} per household per year.", "",
          "### F. Which assumptions decide the answer?", "",
          "Rank correlation with the yearly gain of a bottom-50% household (±1 = decides it, 0 = irrelevant):", "",
          "| Assumption | Correlation | Evidence today |", "|---|---:|---|"]
    ys = [o["bottom50_gain_usd"] for _, o in draws]
    corr = [(rank_correlation([q[k] for q, _ in draws], ys), k) for k in data["parameters"]]
    for c, k in sorted(corr, key=lambda t: -abs(t[0]))[:8]:
        L.append(f"| `{k}` | {c:+.2f} | {data['parameters'][k]['confidence']} |")
    L += ["", "### G. What if members also invest their own savings in co-op shares? (central case)", "",
          "| Share of spending invested each year | Per household per year | Housing coverage, year 30 | Worker-firm coverage, year 30 | Yearly gain per bottom-50% household | Their cost-of-living level | Largest one-year inflation cut | Bottom-50% share, inclusive | Top-1% share |",
          "|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for x in INVEST_CASES:
        sim = simulate(data, p, x)
        r = sim[-1]
        calm = min(y["inflation_change_bottom50"] for y in sim)
        L.append(f"| {pct(x, 2)} | {usd(x * data['fixed']['mean_household_spending_usd'])} | {pct(r['coverage_housing'])} | "
                 f"{pct(r['coverage_worker'])} | {usd(r['bottom50_gain_usd'])} | "
                 f"{pct(r['price_level_bottom50'], 2)} | {pp(calm)} | "
                 f"{pp(r['bottom50_share_inclusive'] - nw[0])} | {pp(r['top1_wealth_share'] - nw[3])} |")
    v = [simulate(data, q, INVEST_CASES[1])[-1]["bottom50_gain_usd"] for q, _ in draws]
    L += ["", f"Across the same random draws, investing {pct(INVEST_CASES[1], 2)} a year gives a yearly gain per bottom-50% household of "
          f"{usd(quantile(v, .05))} (5th percentile), {usd(quantile(v, .5))} (median) and {usd(quantile(v, .95))} (95th)."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    print(results_markdown(load()))
