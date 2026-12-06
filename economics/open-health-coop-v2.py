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


def run_scenario(name, p, cost_inflation, dues_growth, claims=None, years=10, use_allocated_ops=False):
    claims = claims or {}
    escrows = [0.0] * p["physicians"]
    equities = [0.0] * p["physicians"]
    treasury = 0.0
    rows = []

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


if __name__ == "__main__":
    main()
