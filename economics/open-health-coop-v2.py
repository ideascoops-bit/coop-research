#!/usr/bin/env python3
"""YAML-driven bottom-up 10-year model for the Open Health Co-op."""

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
        "stipend": data["health_corps_sponsorship"]["max_annual_tuition_and_stipend_usd"],
        "service_years": data["health_corps_sponsorship"]["service_commitment_years"],
        "award_duration_years": data["health_corps_sponsorship"].get("award_duration_years"),
        "scholar_intake_cap": data["health_corps_sponsorship"]["funded_intake_policy"]["annual_scholar_intake_cap"],
        "require_full_commitment_reserve": data["health_corps_sponsorship"]["funded_intake_policy"]["require_reserve_for_full_commitment"],
        "funding_reserve_months": data["health_corps_sponsorship"]["funded_intake_policy"]["funding_reserve_months"],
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


def run_scenario(name, p, cost_inflation, dues_growth, claims=None, years=10, use_allocated_ops=False):
    claims = claims or {}
    escrows = [0.0] * p["physicians"]
    equities = [0.0] * p["physicians"]
    treasury = 0.0
    rows = []
    scholar_cohorts = []

    for year in range(1, years + 1):
        revenue = p["families"] * p["dues"] * (1 + dues_growth) ** (year - 1) * 12
        ops = (
            revenue * p["ops_pct"]
            if use_allocated_ops
            else ops_cost_year1(p) * (1 + cost_inflation) ** (year - 1)
        )
        education = revenue * p["edu_pct"]
        indemnity = revenue * p["indemnity_pct"]
        excess = revenue * p["excess_pct"]

        treasury = treasury * (1 + p["yield"]) if treasury > 0 else treasury
        gap_paid = 0.0
        excess_paid = 0.0
        uncovered = 0.0

        for physician in range(p["physicians"]):
            claim = claims.get((year, physician), 0.0)
            if claim:
                from_escrow = min(escrows[physician], claim)
                escrows[physician] -= from_escrow
                remaining = claim - from_escrow

                retention_after_escrow = max(min(claim, p["retention"]) - from_escrow, 0.0)
                from_equity = min(equities[physician], retention_after_escrow)
                equities[physician] -= from_equity

                gap_paid += retention_after_escrow - from_equity
                above_retention = max(claim - p["retention"], 0.0)
                policy_remaining = max(p["policy_limit"] - p["retention"], 0.0)
                excess_paid += min(above_retention, policy_remaining)
                uncovered += max(above_retention - policy_remaining, 0.0)

            escrows[physician] = escrows[physician] * (1 + p["yield"]) + indemnity / p["physicians"]
            if escrows[physician] > p["escrow_cap"]:
                equities[physician] += escrows[physician] - p["escrow_cap"]
                escrows[physician] = p["escrow_cap"]

        remainder = revenue - ops - education - indemnity - excess
        treasury += remainder - gap_paid - uncovered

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
            "revenue": round(revenue),
            "ops_cost": round(ops),
            "ops_bucket": round(revenue * p["ops_pct"]),
            "ops_vs_bucket": round(revenue * p["ops_pct"] - ops),
            "remainder_to_treasury": round(remainder),
            "retention_gap_hit_treasury": round(gap_paid),
            "excess_policy_paid": round(excess_paid),
            "uncovered_over_limit": round(uncovered),
            "treasury_balance": round(treasury),
            "md1_escrow": round(escrows[0]),
            "md1_equity": round(equities[0]),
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
    scenarios = [
        ("Allocation-only scenario (3% dues growth)", p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, costs +3%, dues +3%, no claims", p["cost_inflation"], p["dues_growth"], {}),
        ("Bottom-up ops, costs +5%, dues flat, no claims", 0.05, 0.0, {}),
        ("Bottom-up ops + $150k claim in year 4", p["cost_inflation"], p["dues_growth"], {(4, 0): 150_000}),
        ("Bottom-up ops + $400k claim in year 2", p["cost_inflation"], p["dues_growth"], {(2, 0): 400_000}),
        ("Bottom-up ops + $1.5M claim in year 3", p["cost_inflation"], p["dues_growth"], {(3, 0): 1_500_000}),
        ("Bottom-up ops + $3M claim in year 6", p["cost_inflation"], p["dues_growth"], {(6, 0): 3_000_000}),
    ]

    all_rows = []
    for name, cost_inflation, dues_growth, claims in scenarios:
        if name == "Allocation-only scenario (3% dues growth)":
            all_rows.extend(run_scenario(name, p, cost_inflation, dues_growth, claims, use_allocated_ops=True))
        else:
            all_rows.extend(run_scenario(name, p, cost_inflation, dues_growth, claims))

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
