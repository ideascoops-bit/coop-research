#!/usr/bin/env python3
"""YAML-driven bottom-up 10-year model for the Open Health Co-op.

Models the malpractice ring-fence as a layered claim waterfall:

  Tier 1 — Physician Indemnity Capital Account (escrow): first-dollar payment
           up to the per-claim retention ($250,000 modeled).
  Tier 2 — Practitioner vested Cooperative equity: pays the retention
           shortfall when escrow is insufficient (early years).
  Tier 3 — Treasury advance: pays any remaining retention gap; advances are
           tracked per physician and recovered from future indemnity deposits
           before post-cap overflow to retirement equity.
  Tier 4 — Proposed excess-liability policy: pays amounts above the retention
           up to the per-claim limit ($2,000,000 modeled) and annual aggregate
           ($5,000,000 modeled). Only pays when a policy is bound
           (``excess_policy_bound`` is false by default — no policy exists).
  Tier 5 — Treasury direct (unrecoverable): pays any loss not covered by the
           layers above; a direct hit to surplus and a solvency risk.
  Tier 6 — True uncovered: any loss still unpaid after treasury is exhausted.

All coverage values are modeled assumptions. No excess policy is bound and no
purchasing pool is established. Carrier, actuarial, and legal review required.
"""

import csv
import os
from copy import deepcopy


CONFIG_PATH = os.path.join(os.path.dirname(__file__), "open-health-coop.yaml")
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "coop_model_v2_results.csv")


def load_config():
    try:
        import yaml
    except ImportError as exc:
        raise RuntimeError("PyYAML is required: pip install pyyaml") from exc

    with open(CONFIG_PATH, "r", encoding="utf-8") as source:
        data = yaml.safe_load(source)

    membership = data["membership_economics"]
    allocation = data["allocation_percentages"]
    staffing = data["staffing_baseline"]
    operations = data["operating_assumptions"]
    malpractice = data["malpractice_ring_fence"]

    salaries = (
        staffing["physicians_count"] * staffing["physician_annual_comp_usd"]
        + staffing["nutritionists_count"] * staffing["nutritionist_annual_comp_usd"]
        + staffing["researchers_count"] * staffing["researcher_annual_comp_usd"]
        + staffing["nurses_care_coordinators_count"] * staffing["nurse_annual_comp_usd"]
    )

    return {
        "families": membership["target_member_families"],
        "dues": membership["monthly_dues_per_family_usd"],
        "physicians": staffing["physicians_count"],
        "ops_pct": allocation["clinical_operations_and_salaries"],
        "treasury_pct": allocation["equipment_and_reserve_treasury"],
        "edu_pct": allocation["health_corps_education_trust"],
        "indemnity_pct": allocation["physician_indemnity_accounts"],
        "excess_pct": allocation["captive_excess_insurance"],
        "salaries": salaries,
        "payroll_tax": operations["payroll_tax_rate"],
        "benefits": operations["benefits_rate"],
        "facility": operations["facility_and_admin_usd"],
        "ehr": operations["ehr_usd"],
        "supplies_lab": operations["supplies_and_lab_usd"],
        "legal_audit": operations["legal_and_audit_usd"],
        "yield": operations["annual_reserve_yield"],
        "cost_inflation": operations["annual_cost_inflation"],
        "dues_growth": operations["annual_dues_growth"],
        "escrow_cap": malpractice["individual_capital_account_cap_usd"],
        "retention": malpractice["claim_retention_usd"],
        "policy_limit": malpractice["group_excess_coverage_per_claim_usd"],
        "aggregate_limit": malpractice["aggregate_excess_limit_usd"],
        "policy_bound": malpractice["excess_policy_bound"],
        "tail_pct": malpractice["tail_coverage_pct_of_annual_premium"],
        "tail_reserve_funded": malpractice["tail_reserve_funded"],
        "advance_recovery": malpractice["treasury_advance_recovery"],
        "stipend": data["health_corps_sponsorship"]["max_annual_tuition_and_stipend_usd"],
        "service_years": data["health_corps_sponsorship"]["service_commitment_years"],
        "award_duration_years": data["health_corps_sponsorship"].get("award_duration_years"),
        "scholar_intake_cap": data["health_corps_sponsorship"]["funded_intake_policy"]["annual_scholar_intake_cap"],
        "require_full_commitment_reserve": data["health_corps_sponsorship"]["funded_intake_policy"]["require_reserve_for_full_commitment"],
        "funding_reserve_months": data["health_corps_sponsorship"]["funded_intake_policy"]["funding_reserve_months"],
        "additional_funding_usd": data.get("additional_funding", {}).get("annual_usd", 0),
    }


def ops_cost_year1(p):
    salaries = p["salaries"]
    return (
        salaries
        + salaries * p["payroll_tax"]
        + salaries * p["benefits"]
        + p["facility"]
        + p["ehr"]
        + p["supplies_lab"]
        + p["legal_audit"]
    )


def project_scholar_cohorts(cohorts, year, service_years, award_duration_years, funded_intake, stipend):
    updated = list(cohorts)
    if funded_intake > 0:
        updated.append({
            "funding_year": year,
            "scholar_count": funded_intake,
            "remaining_commitment_years": service_years,
            "remaining_award_years": award_duration_years,
        })

    updated = [
        {
            **cohort,
            "remaining_commitment_years": max(
                service_years - (year - cohort["funding_year"]),
                0,
            ),
            "remaining_award_years": max(
                award_duration_years - (year - cohort["funding_year"]),
                0,
            ),
        }
        for cohort in updated
    ]

    active_count = sum(
        cohort["scholar_count"]
        for cohort in updated
        if cohort["remaining_commitment_years"] > 0
    )
    remaining_liability = sum(
        cohort["scholar_count"] * cohort["remaining_award_years"] * stipend
        for cohort in updated
        if cohort["remaining_award_years"] > 0
    )
    return updated, active_count, remaining_liability


def scholar_intake_policy(p, education_funding, treasury_balance, existing_remaining_liability):
    """Return (funded intake, status). The policy is a draft and not legal/actuarial advice."""
    annual_scholar_funding = int(education_funding // p["stipend"])
    candidate_intake = min(annual_scholar_funding, p["scholar_intake_cap"])

    if candidate_intake == 0:
        return 0, "intake-deferred"

    award_duration = p["award_duration_years"]
    if award_duration is None:
        return 0, "award-duration-unresolved"

    annual_commitment = candidate_intake * p["stipend"]
    if p["require_full_commitment_reserve"]:
        full_commitment_reserve = annual_commitment * award_duration
        required_liquidity = existing_remaining_liability + full_commitment_reserve
    else:
        required_reserve_months = p["funding_reserve_months"]
        full_commitment_reserve = annual_commitment * (required_reserve_months / 12.0)
        required_liquidity = existing_remaining_liability + full_commitment_reserve

    if treasury_balance >= required_liquidity:
        return candidate_intake, "funded"
    return 0, "reserve-short"


def claim_waterfall(claim_amount, escrow, equity, treasury, advances,
                    retention, policy_limit, aggregate_limit, aggregate_used,
                    policy_bound):
    """Process a single claim through the malpractice funding layers.

    Layer order:
      1. Escrow (Tier 1 — first-dollar, up to retention)
      2. Physician equity (Tier 2 — retention shortfall)
      3. Treasury advance (recoverable — remaining retention gap)
      4. Excess policy (above retention, up to per-claim limit and aggregate)
      5. Treasury direct (unrecoverable — anything still unfunded)
      6. Uncovered (unpaid after treasury is exhausted)

    Returns a tuple of (result_dict, new_escrow, new_equity, new_treasury,
    new_advances, new_aggregate_used).
    """
    result = {
        "from_escrow": 0.0,
        "from_equity": 0.0,
        "from_treasury_advance": 0.0,
        "from_excess_policy": 0.0,
        "from_treasury_direct": 0.0,
        "uncovered": 0.0,
    }

    remaining = claim_amount

    # --- Tier 1: escrow, first-dollar toward the retention ----------------
    retention_due = min(remaining, retention)
    pay = min(escrow, retention_due)
    escrow -= pay
    retention_due -= pay
    remaining -= pay
    result["from_escrow"] = pay

    # --- Tier 2: physician vested equity (retention shortfall) -----------
    pay = min(equity, retention_due)
    equity -= pay
    retention_due -= pay
    remaining -= pay
    result["from_equity"] = pay

    # --- Tier 3: treasury advance (recoverable retention gap) -----------
    # A negative treasury cannot fund anything; clamp to zero so we never
    # create a negative advance or pay out of a deficit.
    treasury_available = max(treasury, 0.0)
    pay = min(treasury_available, retention_due)
    treasury -= pay
    advances += pay
    retention_due -= pay
    remaining -= pay
    result["from_treasury_advance"] = pay

    # --- Tier 4: excess policy (above retention) -------------------------
    # The excess policy attaches above the full retention amount regardless
    # of how the retention was funded. Only pays when a policy is bound.
    excess_due = max(claim_amount - retention, 0.0)
    if policy_bound and excess_due > 0:
        per_claim_capacity = max(policy_limit - retention, 0.0)
        remaining_aggregate = max(aggregate_limit - aggregate_used, 0.0)
        available = min(per_claim_capacity, remaining_aggregate)
        pay = min(excess_due, available)
        aggregate_used += pay
        excess_due -= pay
        result["from_excess_policy"] = pay

    # --- Tier 5 & 6: unfunded retention + unfunded excess ---------------
    unfunded = retention_due + excess_due
    # Treasury takes a direct, unrecoverable hit for what remains, but a
    # negative treasury cannot pay anything.
    treasury_available = max(treasury, 0.0)
    pay = min(treasury_available, unfunded)
    treasury -= pay
    unfunded -= pay
    result["from_treasury_direct"] = pay
    # Anything left is a true uncovered loss
    result["uncovered"] = unfunded

    return result, escrow, equity, treasury, advances, aggregate_used


def tail_reserve_cost(annual_excess_allocation, tail_pct, funded):
    """Return the tail-reserve set-aside for a claims-made excess policy.

    Tail coverage is typically 100-200% of one year's premium. The
    ``annual_excess_allocation`` is a modeled allocation, not a quoted
    premium, so the resulting tail figure is illustrative only. When no
    policy is bound, the reserve is not funded and the tail exposure is
    an unfunded gap.
    """
    if not funded:
        return 0.0, 0.0
    cost = annual_excess_allocation * (tail_pct / 100.0)
    return cost, cost


def recover_advances(advances, indemnity_per_md, treasury, advance_recovery):
    """Repay treasury advances from this year's indemnity deposit before
    any post-cap overflow to retirement equity.

    Returns (repayment, remaining_indemnity_for_escrow, new_treasury).
    """
    if not advance_recovery:
        return 0.0, indemnity_per_md, treasury
    repayment = min(advances, indemnity_per_md)
    advances -= repayment
    indemnity_per_md -= repayment
    treasury += repayment
    return repayment, indemnity_per_md, treasury


def run_scenario(name, p, cost_inflation, dues_growth, claims=None, years=10, use_allocated_ops=False):
    claims = claims or {}
    escrows = [0.0] * p["physicians"]
    equities = [0.0] * p["physicians"]
    advances = [0.0] * p["physicians"]  # recoverable treasury advances per MD
    treasury = 0.0
    tail_reserve = 0.0
    excess_reserve = 0.0  # designated reserve: 4% allocation when no policy bound
    rows = []
    scholar_cohorts = []

    for year in range(1, years + 1):
        # Capture the beginning balance before any year flows; this is the
        # anchor for the cash-flow identity.
        beginning_treasury = treasury

        # The aggregate limit applies per policy year, so it renews each year.
        aggregate_used = 0.0

        # Apply reserve yield to the beginning balance.
        treasury = beginning_treasury * (1 + p["yield"]) if beginning_treasury > 0 else beginning_treasury

        revenue = p["families"] * p["dues"] * (1 + dues_growth) ** (year - 1) * 12
        ops = (
            revenue * p["ops_pct"]
            if use_allocated_ops
            else ops_cost_year1(p) * (1 + cost_inflation) ** (year - 1)
        )
        education = revenue * p["edu_pct"]
        indemnity_total = revenue * p["indemnity_pct"]
        indemnity_per_md = indemnity_total / p["physicians"]
        excess_allocation = revenue * p["excess_pct"]
        additional_funding = p.get("additional_funding_usd", 0)

        # When no excess policy is bound, the 4% allocation stays with the
        # co-op and accumulates in a designated excess reserve (earmarked for
        # future coverage or claims, but still treasury cash). When a policy
        # is bound, the allocation is paid as premium and leaves the co-op.
        excess_premium_paid = excess_allocation if p["policy_bound"] else 0.0
        if not p["policy_bound"]:
            excess_reserve += excess_allocation

        # Tail reserve set-aside (only when policy is bound and reserve funded).
        # This is an annual contribution toward a claims-made tail target, not a
        # one-time payment; the target amount depends on the actual policy terms
        # and physician departure pattern, which require broker review. The
        # contribution grows with revenue each year.
        tail_cost, _ = tail_reserve_cost(
            excess_allocation, p["tail_pct"], p["tail_reserve_funded"]
        )
        tail_setaside = tail_cost if (p["policy_bound"] and p["tail_reserve_funded"]) else 0.0
        tail_reserve += tail_setaside
        treasury -= tail_setaside

        claim_detail = {
            "from_escrow": 0.0,
            "from_equity": 0.0,
            "from_treasury_advance": 0.0,
            "from_excess_policy": 0.0,
            "from_treasury_direct": 0.0,
            "uncovered": 0.0,
        }

        for physician in range(p["physicians"]):
            claim = claims.get((year, physician), 0.0)
            if claim:
                result, escrows[physician], equities[physician], treasury, advances[physician], aggregate_used = (
                    claim_waterfall(
                        claim,
                        escrows[physician],
                        equities[physician],
                        treasury,
                        advances[physician],
                        p["retention"],
                        p["policy_limit"],
                        p["aggregate_limit"],
                        aggregate_used,
                        p["policy_bound"],
                    )
                )
                for key in claim_detail:
                    claim_detail[key] += result[key]

        total_advance_repayment = 0.0
        # Repay recoverable treasury advances from this year's indemnity
        # deposit before any post-cap overflow to equity.
        for physician in range(p["physicians"]):
            repayment, indemnity_per_md_after, treasury = recover_advances(
                advances[physician], indemnity_per_md, treasury, p["advance_recovery"]
            )
            advances[physician] -= repayment
            total_advance_repayment += repayment
            # indemnity_per_md_after is what remains for escrow deposit

            # Deposit remaining indemnity into escrow
            escrows[physician] = escrows[physician] * (1 + p["yield"]) + indemnity_per_md_after
            # Retirement equity earns the same yield as escrow (matches docs/01
            # and the Elixir engine).
            equities[physician] *= 1 + p["yield"]
            if escrows[physician] > p["escrow_cap"]:
                overflow = escrows[physician] - p["escrow_cap"]
                equities[physician] += overflow
                escrows[physician] = p["escrow_cap"]

        # claim_waterfall already reduced treasury for from_treasury_advance
        # and from_treasury_direct; uncovered is not paid from treasury. The
        # only remaining cash flow is the operating remainder.
        remainder = revenue - ops - education - indemnity_total - excess_premium_paid + additional_funding
        treasury += remainder

        # Earmarked excess cash is consumed when treasury pays claims directly.
        # Reduce the reserve by unrecoverable treasury-direct payments, then cap
        # the reserve at the cash actually available (never above treasury).
        excess_reserve -= claim_detail["from_treasury_direct"]
        excess_reserve = max(excess_reserve, 0.0)
        excess_reserve = min(excess_reserve, max(treasury, 0.0))

        scholar_years_funded = int(education // p["stipend"])
        existing_remaining_liability = sum(
            cohort["scholar_count"] * cohort["remaining_award_years"] * p["stipend"]
            for cohort in scholar_cohorts
        )
        funded_intake, funding_policy_status = scholar_intake_policy(
            p,
            education,
            treasury,
            existing_remaining_liability,
        )

        scholar_cohorts, active_scholar_commitments, remaining_liability = project_scholar_cohorts(
            scholar_cohorts,
            year,
            p["service_years"],
            p["award_duration_years"],
            funded_intake,
            p["stipend"],
        )
        annual_commitment_cost = sum(
            cohort["scholar_count"] * p["stipend"] for cohort in scholar_cohorts
        )
        unfunded_commitment_gap = max(annual_commitment_cost - education, 0.0)

        rows.append({
            "scenario": name,
            "year": year,
            "beginning_treasury": round(beginning_treasury),
            "revenue": round(revenue),
            "ops_cost": round(ops),
            "ops_bucket": round(revenue * p["ops_pct"]),
            "ops_vs_bucket": round(revenue * p["ops_pct"] - ops),
            "use_allocated_ops": use_allocated_ops,
            "cost_inflation": cost_inflation,
            "salaries_usd": round(p["salaries"]),
            "payroll_tax_rate": p["payroll_tax"],
            "benefits_rate": p["benefits"],
            "additional_funding_usd": round(additional_funding),
            "remainder_to_treasury": round(remainder),
            "claim_from_escrow": round(claim_detail["from_escrow"]),
            "claim_from_equity": round(claim_detail["from_equity"]),
            "claim_from_treasury_advance": round(claim_detail["from_treasury_advance"]),
            "claim_from_excess_policy": round(claim_detail["from_excess_policy"]),
            "claim_from_treasury_direct": round(claim_detail["from_treasury_direct"]),
            "claim_uncovered": round(claim_detail["uncovered"]),
            "tail_setaside": round(tail_setaside),
            "advance_repayment": round(total_advance_repayment),
            "treasury_balance": round(treasury),
            "tail_reserve": round(tail_reserve),
            "excess_reserve": round(excess_reserve),
            "aggregate_excess_used": round(aggregate_used),
            "policy_bound": p["policy_bound"],
            "tail_reserve_funded": p["tail_reserve_funded"],
            "total_treasury_advances": round(sum(advances)),
            "md1_escrow": round(escrows[0]),
            "md1_equity": round(equities[0]),
            "md1_advances": round(advances[0]),
            "scholar_years_funded": scholar_years_funded,
            "funded_scholar_intake": funded_intake,
            "funding_policy_status": funding_policy_status,
            "active_scholar_commitments": active_scholar_commitments,
            "annual_commitment_cost": round(annual_commitment_cost),
            "five_year_remaining_liability": round(remaining_liability),
            "unfunded_commitment_gap": round(unfunded_commitment_gap),
            "annual_education_funding": round(education),
        })

    return rows


def main():
    p = load_config()
    # Bound-policy + tail-funded variant to exercise the premium-paid and
    # tail-set-aside code paths. A shallow copy is fine: the config is flat.
    p_bound = dict(p)
    p_bound["policy_bound"] = True
    p_bound["tail_reserve_funded"] = True

    # Scenario variants for operations-deficit analysis. Each is a shallow
    # copy of the base config with one parameter changed. None represents a
    # selected or funded approach; all are illustrative for review.
    p_dues_275 = dict(p)
    p_dues_275["dues"] = 275

    p_dues_250 = dict(p)
    p_dues_250["dues"] = 250

    p_three_physicians = dict(p)
    p_three_physicians["physicians"] = 3
    p_three_physicians["salaries"] = (
        3 * 260_000 + 2 * 95_000 + 1 * 110_000 + 3 * 75_000
    )

    p_funding_150k = dict(p)
    p_funding_150k["additional_funding_usd"] = 150_000

    scenarios = [
        ("Allocation-only scenario (3% dues growth)", p, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, costs +3%, dues +3%, no claims (baseline)", p, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, costs +5%, dues flat, no claims", p, 0.05, 0.0, {}),
        ("Bottom-up ops + $150k claim in year 4", p, p["cost_inflation"], p["dues_growth"], {(4, 0): 150_000}),
        ("Bottom-up ops + $400k claim in year 2", p, p["cost_inflation"], p["dues_growth"], {(2, 0): 400_000}),
        ("Bottom-up ops + $1.5M claim in year 3", p, p["cost_inflation"], p["dues_growth"], {(3, 0): 1_500_000}),
        ("Bottom-up ops + $3M claim in year 6", p, p["cost_inflation"], p["dues_growth"], {(6, 0): 3_000_000}),
        ("Bottom-up ops + $250k claim in year 1 (early-year, no escrow)", p, p["cost_inflation"], p["dues_growth"], {(1, 0): 250_000}),
        ("Bottom-up ops + policy bound + tail funded", p_bound, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops + policy bound + tail funded + aggregate exhaustion", p_bound, p["cost_inflation"], p["dues_growth"], {(3, 0): 2_000_000, (3, 1): 2_000_000, (3, 2): 2_000_000}),
        ("Bottom-up ops + policy bound + tail funded + claims in separate years", p_bound, p["cost_inflation"], p["dues_growth"], {(2, 0): 2_000_000, (3, 1): 2_000_000, (4, 2): 2_000_000}),
        ("Bottom-up ops + policy bound + tail funded + per-claim limit", p_bound, p["cost_inflation"], p["dues_growth"], {(5, 0): 5_000_000}),
        # Operations-deficit response scenarios (illustrative, not selected):
        ("Bottom-up ops, $275/month dues, costs +3%, dues +3%", p_dues_275, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, $250/month dues, costs +3%, dues +3%", p_dues_250, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, 3 physicians, costs +3%, dues +3%", p_three_physicians, p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, $150k/yr additional funding, costs +3%, dues +3%", p_funding_150k, p["cost_inflation"], p["dues_growth"], {}),
    ]

    # Sensitivity scenarios for operating-cost assumptions (illustrative, not selected).
    # Each varies one assumption from the baseline; baseline values in `p` are unchanged.
    p_phys_low = dict(p)
    p_phys_low["salaries"] = 4 * 244_000 + 2 * 95_000 + 1 * 110_000 + 3 * 75_000
    p_phys_high = dict(p)
    p_phys_high["salaries"] = 4 * 330_000 + 2 * 95_000 + 1 * 110_000 + 3 * 75_000
    p_rn_high = dict(p)
    p_rn_high["salaries"] = 4 * 260_000 + 2 * 95_000 + 1 * 110_000 + 3 * 97_550
    p_benefits_med = dict(p)
    p_benefits_med["benefits"] = 0.25
    p_benefits_high = dict(p)
    p_benefits_high["benefits"] = 0.40
    p_payroll_high = dict(p)
    p_payroll_high["payroll_tax"] = 0.0965  # FICA 7.65% + FUTA 0.6% + SUTA ~1.4%

    scenarios += [
        ("Sensitivity: Physician comp low $244K/MD (family medicine median)", p_phys_low, p["cost_inflation"], p["dues_growth"], {}),
        ("Sensitivity: Physician comp high $330K/MD (MGMA median primary care)", p_phys_high, p["cost_inflation"], p["dues_growth"], {}),
        ("Sensitivity: RN comp high $97,550/RN (BLS median RN)", p_rn_high, p["cost_inflation"], p["dues_growth"], {}),
        ("Sensitivity: Benefits rate medium 25% of wages (illustrative stress case)", p_benefits_med, p["cost_inflation"], p["dues_growth"], {}),
        ("Sensitivity: Benefits rate high 40% of wages (illustrative stress case)", p_benefits_high, p["cost_inflation"], p["dues_growth"], {}),
        ("Sensitivity: Payroll tax 9.65% of wages (assumed flat stress rate)", p_payroll_high, p["cost_inflation"], p["dues_growth"], {}),
    ]

    all_rows = []

    all_rows = []
    for name, p_cfg, cost_inflation, dues_growth, claims in scenarios:
        use_allocated_ops = name == "Allocation-only scenario (3% dues growth)"
        all_rows.extend(run_scenario(name, p_cfg, cost_inflation, dues_growth, claims, use_allocated_ops=use_allocated_ops))

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=list(all_rows[0]))
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Wrote {len(all_rows)} rows to {OUTPUT_PATH}")


def policy_self_test():
    p = load_config()
    assert scholar_intake_policy(p, 324_000.0, 2_000_000.0, 0.0) == (
        0,
        "award-duration-unresolved",
    )


if __name__ == "__main__":
    policy_self_test()
    main()
