#!/usr/bin/env python3
"""Verify everything in this repository that a computer can verify.

    python3 verify.py            run every check; exit code 1 if anything fails
    python3 verify.py --write    regenerate model outputs, then run every check
    python3 verify.py --elixir   also run the Elixir test suite (needs mix)

It cannot verify law, tax, insurance, or the realism of assumptions. Those are
listed by status in docs/claims.yaml.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "economics" / "regional"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "economics"))
sys.path.insert(0, str(ROOT / "kits" / "workshop"))
sys.path.insert(0, str(ROOT / "kits" / "buying-together"))
import model as m  # noqa: E402
import network as net  # noqa: E402
import fund  # noqa: E402
import tools_company  # noqa: E402
import french_budget  # noqa: E402
import us_budget  # noqa: E402
import us_opening  # noqa: E402
import premises  # noqa: E402
import buying  # noqa: E402
import compare  # noqa: E402
import neic  # noqa: E402
import funder  # noqa: E402
import seed  # noqa: E402
import kitchen  # noqa: E402
import work_coop  # noqa: E402
import handover  # noqa: E402
import council  # noqa: E402
import member_share  # noqa: E402
import assembly  # noqa: E402
import housing  # noqa: E402
import longrun  # noqa: E402
import mixed  # noqa: E402
import real_building  # noqa: E402
import tarboro  # noqa: E402
import scholar_capacity  # noqa: E402
import budget as workshop  # noqa: E402
import evidence  # noqa: E402
import cases  # noqa: E402
import ecosystem  # noqa: E402
import checklist  # noqa: E402
import site_data  # noqa: E402
import skills  # noqa: E402

TRAJECTORIES = ROOT / "economics" / "regional" / "trajectories.csv"
MODEL_DOC = ROOT / "docs" / "16-mathematical-model.md"
TOWN_DATA = ROOT / "site" / "town-data.js"
TOWN_DOC = ROOT / "docs" / "42-a-town-like-a-food-forest.md"
STORY_DATA = ROOT / "site" / "story-data.js"
SITE_DATA = ROOT / "site" / "model-data.js"
CLAIMS = ROOT / "docs" / "claims.yaml"
LIBRARY_DOC = ROOT / "docs" / "17-blueprint-library.md"
PITCH_DOC = ROOT / "docs" / "12-coop-accelerator-pitch-thesis.md"
FUND_DOC = ROOT / "docs" / "20-member-investment-fund.md"
SCHOLAR_DOC = ROOT / "docs" / "24-scholar-capacity.md"
NEIC_DOC = ROOT / "docs" / "38-neighbors-who-did-it.md"
CHECKLIST_DOC = ROOT / "docs" / "41-what-usually-goes-wrong.md"
CHECKLIST_PAGE = ROOT / "site" / "checklist.html"
CASES_DOC = ROOT / "docs" / "39-casebook.md"
BUYING_KIT_DOC = ROOT / "kits" / "buying-together" / "comparing.md"
KIT_DOC = ROOT / "kits" / "workshop" / "budget.md"
FRENCH_DOC = ROOT / "docs" / "13-eu-fr-expat-health-coop-model.md"
IMPACT_DOC = ROOT / "docs" / "15-scic-regional-economic-impact.md"
US_DOC = ROOT / "docs" / "27-us-clinic-budget-options.md"
OPENING_DOC = ROOT / "docs" / "29-opening-the-clinic.md"
PREMISES_DOC = ROOT / "docs" / "30-keeping-the-neighborhood-bistro.md"
FUNDER_DOC = ROOT / "docs" / "31-for-funders.md"
HOUSING_DOC = ROOT / "docs" / "32-co-op-housing-budget.md"
MIXED_DOC = ROOT / "docs" / "33-shops-below-homes-above.md"
REAL_DOC = ROOT / "docs" / "34-three-real-buildings.md"
TARBORO_DOC = ROOT / "docs" / "35-a-building-that-could-work.md"
LONGRUN_DOC = ROOT / "docs" / "36-do-costs-outpace-rents.md"
WORK_DOC = ROOT / "docs" / "47-working-through-a-french-co-op.md"
RETIRE_DOC = ROOT / "docs" / "48-retiring-into-something.md"
COUNCIL_DOC = ROOT / "docs" / "49-main-street-tools.md"
SHARE_DOC = ROOT / "docs" / "50-owning-a-share-and-passing-it-on.md"
ASSEMBLY_DOC = ROOT / "docs" / "46-convivial-health-assembly.md"
KITCHEN_DOC = ROOT / "docs" / "45-what-a-shared-kitchen-costs.md"
SEED_DOC = ROOT / "docs" / "43-how-one-building-helps-the-next.md"
BUYING_DOC = ROOT / "docs" / "37-buying-together.md"
CLAIMS_DOC = ROOT / "docs" / "claims.md"
REVIEWS = {"holds up", "is wrong", "depends"}
UNITS_DOC = ROOT / "docs" / "22-open-verification.md"
BLUEPRINTS = ROOT / "docs" / "blueprints.yaml"
GATES = ("design", "budget", "law", "data", "pilot")
VERDICTS = {"proven", "conditional", "sourced", "untested", "contradicted"}
failures = []


def check(name, ok, detail=""):
    print(f"  {'ok  ' if ok else 'FAIL'} {name}" + (f" - {detail}" if detail and not ok else ""))
    if not ok:
        failures.append(name)


def run_tests(suites):
    """Run independent test suites at the same time; report them in order."""
    def run(suite):
        _, command, cwd = suite
        return subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for (name, _, _), done in zip(suites, pool.map(run, suites)):
            check(name, done.returncode == 0, "\n" + (done.stdout + done.stderr)[-2000:])


def generated(path, marker, text, write):
    """Check (or rewrite) the generated block between two markers in a document."""
    start, end = f"<!-- {marker}:start -->", f"<!-- {marker}:end -->"
    head, rest = path.read_text(encoding="utf-8").split(start)
    old, tail = rest.split(end)
    if write:
        path.write_text(f"{head}{start}\n{text}{end}{tail}", encoding="utf-8")
        old = f"\n{text}"
    check(f"{marker} tables in {path.name} match code", old == f"\n{text}", "run --write")


def claims_table():
    """List every claim for readers, grouped by verdict, with a link to review each one."""
    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))["claims"]
    cell = lambda text: str(text).replace("|", "\\|")
    lines = []
    for verdict in ("proven", "conditional", "sourced", "untested", "contradicted"):
        group = [c for c in claims if c["verdict"] == verdict]
        lines += [f"## {verdict.capitalize()} ({len(group)})", "", "| Claim | What it says | Basis | Read more | Reviews |", "|---|---|---|---|---|"]
        for c in group:
            basis = "Rerun by `verify.py`" if c.get("check") else cell(c.get("source", "None yet"))
            where = "<br>".join(f"[{Path(w).stem}]({'../' + w if not w.startswith('docs/') else w[5:]})" for w in c["where"])
            reviews = [f"[{r['says']}]({r['link']}) ({r['by']})" for r in c.get("reviews", [])]
            reviews.append(f"[Review it](https://github.com/ideascoops-bit/coop-research/issues/new?template=review-claim.md&title=Review:+{c['id']})")
            lines.append(f"| {c['id']} | {cell(c['claim'])} | {basis} | {where} | {'<br>'.join(reviews)} |")
        lines.append("")
    return "\n".join(lines)


def blueprint_tables():
    items = yaml.safe_load(BLUEPRINTS.read_text(encoding="utf-8"))["blueprints"]
    by_id = {b["id"]: b for b in items}
    check("blueprint IDs are unique", len(by_id) == len(items))
    check("blueprint documents exist", all((ROOT / d).exists() for b in items for d in b["docs"]))
    known = all(x in by_id for b in items for x in b["needs"] + b["helps"])
    check("blueprint links point to real blueprints", known)
    check("blueprint gates are valid", all(
        tuple(b["gates"]) == GATES and set(b["gates"].values()) <= {"done", "partial", "open"} for b in items))
    if not known:
        return ""
    step, level = {}, 1
    while len(step) < len(items):
        ready = [b["id"] for b in items if b["id"] not in step and all(n in step for n in b["needs"])]
        if not ready:
            check("blueprint dependencies are not circular", False)
            return ""
        step.update(dict.fromkeys(ready, level))
        level += 1
    check("blueprint dependencies are not circular", True)
    lines = ["| Build order | Blueprint | Needs first | " + " | ".join(g.capitalize() for g in GATES) + " | Next step |",
             "|---:|---|---|" + "---|" * len(GATES) + "---|"]
    for b in sorted(items, key=lambda b: step[b["id"]]):
        needs = ", ".join(by_id[n]["name"] for n in b["needs"]) or "–"
        lines.append(f"| {step[b['id']]} | {b['name']} | {needs} | "
                     + " | ".join(b["gates"][g] for g in GATES) + f" | {b['next']} |")
    lines += ["", "| Blueprint | Strengthens |", "|---|---|"]
    lines += [f"| {b['name']} | {', '.join(by_id[h]['name'] for h in b['helps'])} |" for b in items if b["helps"]]
    return "\n".join(lines) + "\n"


def node_csv():
    v2 = m.load_node_model()
    with tempfile.TemporaryDirectory() as folder:
        v2.OUTPUT_PATH = str(Path(folder) / "out.csv")
        v2.main()
        return Path(v2.OUTPUT_PATH).read_bytes()


# --------------------------------------------------------------- claim checks
# Each returns True when the verdict recorded in docs/claims.yaml still holds.
def claim_checks(data):
    p = m.central(data)
    node = m.node_viability()["as documented"]
    central = m.simulate(data, p)[-1]
    invested = m.simulate(data, p, 0.0025)[-1]
    france = french_budget.load()
    rule = seed.load()
    cook = kitchen.load()
    meet = assembly.load()
    work = work_coop.load()
    hand = handover.load()
    offer = council.load()
    stake = member_share.load()
    us = us_budget.load()
    opening = us_opening.load()
    bistro = premises.load()
    gift = funder.load()
    homes = housing.load()
    both = mixed.load()
    real = real_building.load().values()
    town = tarboro.load()
    pooled = list(buying.savings(buying.load()).values())
    history = [longrun.gap(row) for row in longrun.load().values()]
    premium = [housing.home(homes, *o)["gap"] / (1 - p["housing_opex"]) for _, *o in housing.OPTIONS]
    seasons = [funder.hard_times(gift, *s) for s in gift["seasons"].values()]
    rents = [premises.restaurant(bistro, rent) for _, rent in premises.options(bistro)]
    opened = [us_opening.summary(us_opening.run(opening, **o)) for _, o in us_opening.PLANS]
    sizes = us_opening.by_size(opening)
    q = data["network"]
    linked = {(mode, n): net.measure(q, n, mode)["failure"]
              for mode, n in (("alone", 4), ("alone", 16), ("linked", 16), ("fund", 4), ("fund", 16))}
    drag = net.measure(dict(q, guarantee_drag=0.02), 16, "unlimited")["failure"]
    bylaws = (ROOT / "docs/open-health-coop/legal/01-articles-and-bylaws.md").read_text(encoding="utf-8").lower()
    fc = data["fund"]
    fund_plan = {key: fund.plan(fc, p, key, 5000) for key in ("own", "hosted")}
    own_members = fund.member_outcomes(fc, p, "own", 5000, False)
    v2 = m.load_node_model()
    cfg = v2.load_config()
    equity = {g: v2.run_scenario("claim check", cfg, cfg["cost_inflation"], g)[-1]["md1_equity"] for g in (0, 0.03)}
    shop = workshop.load()
    kit = workshop.money_needed(shop)
    small = workshop.money_needed(workshop.scenario(shop, dict(workshop.SCENARIOS)["Small start: shared shop, fewer machines, a quarter of the paid hours at first"]))
    escrow = 0.0
    for _ in range(4):                              # years to reach the $250k cap
        escrow = escrow * 1.04 + 54_000
    return {
        "transfer_identity": lambda: abs(central["ledger_residual"]) < 0.01,
        "price_level_only": lambda: -central["price_level_all"] <= sum(m.ceiling(p).values()),
        "ceiling_below_10_percent": lambda: sum(m.ceiling(p).values()) < 0.10,
        "node_has_no_surplus": lambda: node["surplus_share"] < 0,
        "vector_needs_higher_dues": lambda: node["vector_dues"] > 225,
        "self_funding_is_slow": lambda: central["coverage_worker"] < 0.05 and central["coverage_housing"] < 0.05,
        "investment_changes_scale": lambda: invested["bottom50_gain_usd"] > 10 * central["bottom50_gain_usd"],
        "wealth_shift_is_small": lambda: abs(invested["top1_wealth_share"] - 0.290) < 0.005,
        "housing_is_dearer_at_first": lambda: m.rent_discount(0, p["housing_opex"], p["housing_premium"], p["rent_growth"]) < 0,
        "thin_margin_sectors": lambda: m.growth_rate(p, "grocery") < 0.01 and m.growth_rate(p, "childcare") < 0,
        "scic_reserve_conflict": lambda: 0.15 < 0.15 + 0.85 * 0.50 and abs(0.15 + 0.85 * 0.50 - 0.575) < 1e-12,
        "french_stipend_multiple": lambda: 65_000 / (1_200 * 12) > 4,
        "us_simpler_plan_balances": lambda: us_budget.budget(us, *us_budget.OPTIONS[2][1:])["left"] > 0,
        "us_simpler_plan_needs_members": lambda: us_budget.stressed(us, {"families": 850})["left"] < 0,
        "us_opening_needs_over_a_million": lambda: all(x["need"] > 1_000_000 for x in opened),
        "us_gradual_opening_needs_less": lambda: opened[2]["need"] < opened[1]["need"] < opened[0]["need"],
        "us_small_clinic_covers_bills": lambda: sizes[0]["yearly"] > 0 and sizes[0]["need"] < 0.5 * opened[1]["need"],
        "premises_no_saving_at_first": lambda: premises.owners(bistro)["saving"] < 0.05,
        "premises_paid_off_doubles_safety": lambda: rents[2]["fall_survived"] > 2 * rents[0]["fall_survived"],
        "premises_not_enough_alone": lambda: rents[3]["fall_survived"] < bistro["shock"],
        "recycled_gift_goes_further": lambda: funder.places(gift)["places"] > 2 * funder.places(gift, False)["places"],
        "ownership_helps_in_every_season": lambda: all(own > private for private, own in seasons),
        "coop_homes_dearer_at_first": lambda: all(housing.home(homes, *o)["gap"] > 0 for _, *o in housing.OPTIONS),
        "new_homes_fail_the_40_percent_test": lambda: min(premium[:3]) > 0.40 > premium[3],
        "paid_off_homes_are_cheaper": lambda: (all(housing.home(homes, *o, year=41)["gap"] < -0.05 for _, *o in housing.OPTIONS[2:])
                                               and all(housing.home(homes, *o, year=41)["gap"] >= 0 for _, *o in housing.OPTIONS[:2])),
        "shops_do_not_pay_for_homes_at_first": lambda: all(mixed.building(both, *o)["help"] < 0.02 * both["market_rent"] for _, *o in housing.OPTIONS),
        "empty_shops_hurt_homes": lambda: all(mixed.building(dict(both, shop_empty=1.0), *o)["help"] < -240 for _, *o in housing.OPTIONS),
        "paid_off_shops_can_charge_far_less": lambda: all(mixed.shops(both, *o, year=41)["cost_rent"] < 0.3 * both["shop_rent"] * (1 + both["rent_growth"]) ** 40 for _, *o in housing.OPTIONS),
        "real_buildings_lose_money_at_asking_price": lambda: all(real_building.result(b)["yearly"] < 0 for b in real),
        "conversions_fail_the_40_percent_test": lambda: min(real_building.high_point_check()[1]) / (1 - p["housing_opex"]) > 0.40,
        "tarboro_fails_with_an_ordinary_loan": lambda: tarboro.result(town)["yearly"] < 0,
        "tarboro_works_with_both_kinds_of_help": lambda: 0 < tarboro.result(town, True, 0.5)["yearly"] < 10_000,
        "costs_do_not_always_outpace_rents": lambda: min(history) < 0 and max(history) > 0.01,
        "older_homes_need_costs_kept_in_check": lambda: 0.010 < longrun.most_costs_can_outpace(homes, housing.OPTIONS[3][1:]) < 0.015,
        "buying_together_alone_is_a_small_help": lambda: 0.02 < pooled[1] < pooled[2] < 0.10,
        "small_buildings_cost_more_to_run": lambda: pooled[3] > 0.20,
        "seed_rule_starts_but_does_not_buy": lambda: seed.needed(rule, rule["stake"], 10) < 10 and seed.needed(rule, rule["house"], 10) > 700,
        "sharing_beats_building_part_time": lambda: all(kitchen.even_hours(cook, cost) > 19 for _, cost in kitchen.options(cook)),
        "solo_keeps_more_than_work_coop": lambda: all(work_coop.keeps(work, france, s, 0, True) < work_coop.solo(work, s) for s in work_coop.SALES),
        "members_leaving_together_strain_co_op": lambda: member_share.all_at_once(stake)[0] < 0.6 * member_share.all_at_once(stake)[1],
        "incentive_payback_depends_on_cause": lambda: council.payback_years(offer) < 7 and council.payback_years(offer, offer["tipped_high"]) > 25,
        "downtown_needs_less_land": lambda: council.same_value_acres(offer) < 6,
        "owner_handover_pays": lambda: handover.spare(hand) > 0.25 * hand["profit"] and handover.owner_gets(hand)[1] > handover.owner_gets(hand)[2],
        "unpaid_owner_work_breaks_handover": lambda: handover.spare(hand, True) < 0,
        "small_work_coop_needs_more_people": lambda: 15 < work_coop.people_needed(work, france, work["draft_dues"]) < 17 and 25 < work_coop.people_needed(work, france) < 26,
        "assembly_savings_go_to_payers": lambda: assembly.net(meet, 1000, 0.40, 0) < 0 and 0.08 < assembly.share_needed(meet, 1000, 0.40) < 0.10 and 0.34 < assembly.share_needed(meet, 1000, 0.10) < 0.36,
        "shared_kitchen_needs_members": lambda: 13 < kitchen.members_needed(cook) < 16 and kitchen.members_needed(cook, 1.0) < 9,
        "seed_rule_collects_about_half": lambda: all(0.35 < seed.kept(dict(rule, rent=r)) < 0.55 for r in (4.0, rule["rent"], 7.0)),
        "french_plan_loses_money": lambda: french_budget.budget(france, "as_written")["left"] < 0,
        "french_survives_rising_costs": lambda: all(r["left_rising"] > 0 for r in french_budget.ten_years(france)),
        "french_right_sized_balances": lambda: french_budget.budget(france, "right_sized")["left"] > 0,
        "tools_fee_is_small": lambda: data["tools_company"]["fee"] < 0.01 * 2_700_000,
        "tools_company_breaks_even_under_100": lambda: 0 < tools_company.break_even(data["tools_company"]) < 100,
        "swiss_gap_conversion": lambda: abs(1 - 1 / 1.165 - 0.142) < 0.001 and abs(1 - 1 / 1.26 - 0.206) < 0.001,
        "links_alone_weaken": lambda: linked["linked", 16] > linked["alone", 16],
        "shared_fund_needs_scale": lambda: linked["fund", 16] < linked["alone", 16] and linked["fund", 4] > linked["alone", 4],
        "guarantee_needs_discipline": lambda: drag > linked["fund", 16],
        "bylaws_lack_protections": lambda: not any(w in bylaws for w in ("dissolution", "independent audit", "conflict of interest", "quorum")),
        "own_fund_loses_money": lambda: own_members[len(own_members) // 2] < 1,
        "hosting_cuts_startup_cost": lambda: fund_plan["hosted"]["grant"] < 0.25 * fund_plan["own"]["grant"] < 500_000,
        "workshop_pay_exceeds_machines": lambda: kit["early_losses"] > shop["equipment"],
        "workshop_small_start_halves_need": lambda: small["need"] < 0.5 * kit["need"],
        "posts_limit_scholars": lambda: all(posts < min(money, 1) for money, posts in (scholar_capacity.limits(cfg, a) for a in (1, 3, 4, 5))),
        "retirement_equity_agrees": lambda: equity == {0: 398_330, 0.03: 486_171},
        "escrow_unfunded_early": lambda: escrow < 250_000,
    }


def verify_claims(data):
    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))["claims"]
    checks = claim_checks(data)
    ids = [c["id"] for c in claims]
    check("claim IDs are unique", len(ids) == len(set(ids)))
    used = set()
    for c in claims:
        ok = c["verdict"] in VERDICTS
        ok &= all((ROOT / path).exists() for path in c["where"])
        ok &= bool(c.get("check") or c.get("source") or c["verdict"] == "untested")
        ok &= all(set(r) == {"by", "says", "link"} and r["says"] in REVIEWS for r in c.get("reviews", []))
        if c.get("check"):
            used.add(c["check"])
            ok &= c["check"] in checks and bool(checks[c["check"]]())
        check(f"{c['id']} [{c['verdict']}] {c['claim'][:70]}", ok)
    check("every claim check is used", used == set(checks), str(set(checks) - used))
    print("  tally:", ", ".join(f"{n} {v}" for v, n in sorted(Counter(c["verdict"] for c in claims).items())))


def verify_links():
    broken = []
    for path in [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / "feedback").glob("*.md"), *(ROOT / "kits").rglob("*.md"), *(ROOT / "skills").rglob("*.md")]:
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
            if not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
                broken.append(f"{path.relative_to(ROOT)} -> {target}")
    check("relative links resolve", not broken, "; ".join(broken))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--elixir", action="store_true")
    args = parser.parse_args()
    data = m.load()

    casebook, record, town = cases.load(), neic.load(), ecosystem.load()
    story = cases.script(casebook, record, neic.facts(record))
    print("Generated outputs")
    trajectories, node = m.trajectories_csv(data).encode(), node_csv()
    node_path = ROOT / "economics" / "coop_model_v2_results.csv"
    if args.write:
        TRAJECTORIES.write_bytes(trajectories)
        node_path.write_bytes(node)
        SITE_DATA.write_text(site_data.script(data, m), encoding="utf-8")
        STORY_DATA.write_text(story, encoding="utf-8")
        TOWN_DATA.write_text(ecosystem.script(town), encoding="utf-8")
    check("node model CSV matches code", node_path.read_bytes() == node, "run --write")
    check("regional CSV matches code", TRAJECTORIES.exists() and TRAJECTORIES.read_bytes() == trajectories, "run --write")
    check("website figures match code", SITE_DATA.read_text(encoding="utf-8") == site_data.script(data, m), "run --write")
    check("website story and cases match their data", STORY_DATA.exists() and STORY_DATA.read_text(encoding="utf-8") == story, "run --write")
    check("casebook entries are complete", not cases.problems(casebook), "; ".join(cases.problems(casebook)))
    generated(NEIC_DOC, "neic", neic.results_markdown(record), args.write)
    generated(CASES_DOC, "cases", cases.table(casebook), args.write)
    check("links in the living town are complete", not ecosystem.problems(town), "; ".join(ecosystem.problems(town)))
    check("website town matches its data", TOWN_DATA.exists() and TOWN_DATA.read_text(encoding="utf-8") == ecosystem.script(town), "run --write")
    generated(TOWN_DOC, "ecosystem", ecosystem.table(town), args.write)
    helpers = skills.load()
    if args.write:
        skills.publish(helpers)
    check("AI helpers follow the format and their links work", not skills.problems(helpers), "; ".join(skills.problems(helpers)))
    generated(ROOT / "skills" / "results" / "README.md", "results", skills.results_markdown(), args.write)
    check("downloadable AI helpers match", skills.published() == helpers, "run --write")
    checks = checklist.load()
    generated(CHECKLIST_DOC, "checklist", checklist.markdown(checks), args.write)
    generated(CHECKLIST_PAGE, "checklist", checklist.page(checks), args.write)
    generated(MODEL_DOC, "results", m.results_markdown(data), args.write)
    generated(LIBRARY_DOC, "network", net.results_markdown(data["network"]), args.write)
    generated(FUND_DOC, "fund", fund.results_markdown(data["fund"], m.central(data)), args.write)
    generated(PITCH_DOC, "tools", tools_company.results_markdown(data["tools_company"]), args.write)
    generated(SCHOLAR_DOC, "scholars", scholar_capacity.results_markdown(m.load_node_model().load_config()), args.write)
    generated(KIT_DOC, "workshop", workshop.results_markdown(workshop.load()), args.write)
    generated(FRENCH_DOC, "french", french_budget.results_markdown(french_budget.load()), args.write)
    for doc in (FRENCH_DOC, IMPACT_DOC):
        generated(doc, "french10", french_budget.ten_years_markdown(french_budget.load()), args.write)
    generated(US_DOC, "usbudget", us_budget.results_markdown(us_budget.load()), args.write)
    generated(OPENING_DOC, "opening", us_opening.results_markdown(us_opening.load()), args.write)
    generated(PREMISES_DOC, "premises", premises.results_markdown(premises.load()), args.write)
    generated(FUNDER_DOC, "funder", funder.results_markdown(funder.load()), args.write)
    generated(HOUSING_DOC, "housing", housing.results_markdown(housing.load()), args.write)
    generated(MIXED_DOC, "mixed", mixed.results_markdown(mixed.load()), args.write)
    generated(REAL_DOC, "real", real_building.results_markdown(real_building.load()), args.write)
    generated(TARBORO_DOC, "tarboro", tarboro.results_markdown(tarboro.load()), args.write)
    generated(LONGRUN_DOC, "longrun", longrun.results_markdown(longrun.load(), housing.load()), args.write)
    generated(KITCHEN_DOC, "kitchen", kitchen.results_markdown(kitchen.load()), args.write)
    generated(SHARE_DOC, "share", member_share.results_markdown(member_share.load()), args.write)
    generated(COUNCIL_DOC, "council", council.results_markdown(council.load()), args.write)
    generated(COUNCIL_DOC, "team", council.team_markdown(council.load()), args.write)
    generated(RETIRE_DOC, "handover", handover.results_markdown(handover.load()), args.write)
    generated(WORK_DOC, "workcoop", work_coop.results_markdown(work_coop.load(), french_budget.load()), args.write)
    generated(ASSEMBLY_DOC, "assembly", assembly.results_markdown(assembly.load(), us_budget.load()), args.write)
    generated(SEED_DOC, "seed", seed.results_markdown(seed.load()), args.write)
    generated(BUYING_DOC, "buying", buying.results_markdown(buying.load(), housing.load()), args.write)
    generated(BUYING_KIT_DOC, "buying-kit", compare.results_markdown(compare.load()), args.write)
    generated(CLAIMS_DOC, "claims", claims_table(), args.write)
    generated(UNITS_DOC, "units", evidence.table(), args.write)
    generated(LIBRARY_DOC, "blueprints", blueprint_tables(), args.write)

    print("Tests")
    suites = [("node model tests", [sys.executable, "economics/test_open-health-coop-v2.py"], ROOT),
              ("regional model tests", [sys.executable, "economics/regional/test_model.py"], ROOT),
              ("network model tests", [sys.executable, "economics/regional/test_network.py"], ROOT),
              ("fund model tests", [sys.executable, "economics/regional/test_fund.py"], ROOT),
              ("US budget tests", [sys.executable, "economics/test_us_budget.py"], ROOT),
              ("US opening tests", [sys.executable, "economics/test_us_opening.py"], ROOT),
              ("premises tests", [sys.executable, "economics/test_premises.py"], ROOT),
              ("funder tests", [sys.executable, "economics/test_funder.py"], ROOT),
              ("shops and homes tests", [sys.executable, "economics/test_mixed.py"], ROOT),
              ("real building tests", [sys.executable, "economics/test_real_building.py"], ROOT),
              ("Tarboro tests", [sys.executable, "economics/test_tarboro.py"], ROOT),
              ("long-run cost tests", [sys.executable, "economics/test_longrun.py"], ROOT),
              ("shared kitchen tests", [sys.executable, "economics/test_kitchen.py"], ROOT),
              ("French work co-op tests", [sys.executable, "economics/test_work_coop.py"], ROOT),
              ("Owner handover tests", [sys.executable, "economics/test_handover.py"], ROOT),
              ("Council sums tests", [sys.executable, "economics/test_council.py"], ROOT),
              ("Member share tests", [sys.executable, "economics/test_member_share.py"], ROOT),
              ("health assembly tests", [sys.executable, "economics/test_assembly.py"], ROOT),
              ("seed rule tests", [sys.executable, "economics/test_seed.py"], ROOT),
              ("buying together tests", [sys.executable, "economics/test_buying.py"], ROOT),
              ("Minneapolis tests", [sys.executable, "economics/test_neic.py"], ROOT),
              ("website tests", [sys.executable, "tools/test_site.py"], ROOT),
              ("housing tests", [sys.executable, "economics/test_housing.py"], ROOT),
              ("French budget tests", [sys.executable, "economics/test_french_budget.py"], ROOT),
              ("buying kit tests", [sys.executable, "kits/buying-together/test_compare.py"], ROOT),
              ("workshop budget tests", [sys.executable, "kits/workshop/test_budget.py"], ROOT),
              ("AI helper tests", [sys.executable, "tools/test_skills.py"], ROOT),
              ("evidence rule tests", [sys.executable, "tools/test_evidence.py"], ROOT)]
    if args.elixir:
        suites.append(("Elixir tests", ["mix", "test"], ROOT / "coop_network"))
    run_tests(suites)

    _, _, errors = evidence.load()
    check("submitted evidence follows the rules", not errors, "; ".join(errors))

    print("Claims (docs/claims.yaml)")
    verify_claims(data)
    print("Documents")
    verify_links()
    print(f"\n{len(failures)} failure(s)" if failures else "\nAll checks passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
