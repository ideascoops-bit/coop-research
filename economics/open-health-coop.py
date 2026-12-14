#!/usr/bin/env python3
"""
LEGACY allocation-only console projection. Use open-health-coop-v2.py for the
YAML-driven bottom-up model and generated CSV scenarios.
Reads open-health-coop.yaml (or uses built-in defaults if PyYAML is absent)
and projects cash flows, Physician Indemnity Capital Accounts, and Health Corps cohorts.
"""

import os
import json

def load_config():
    defaults = {
        "target_member_families": 1000,
        "monthly_dues_per_family_usd": 225,
        "clinical_ops_pct": 0.62,
        "indemnity_pct": 0.08,
        "excess_insurance_pct": 0.04,
        "health_corps_pct": 0.12,
        "treasury_pct": 0.14,
        "physicians_count": 4,
        "indemnity_cap_usd": 250000,
        "tuition_stipend_usd": 65000,
        "service_years": 5,
    }
    yaml_path = os.path.join(os.path.dirname(__file__), "open-health-coop.yaml")
    try:
        import yaml
        if os.path.exists(yaml_path):
            with open(yaml_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            me = data.get("membership_economics", {})
            ap = data.get("allocation_percentages", {})
            sb = data.get("staffing_baseline", {})
            mr = data.get("malpractice_ring_fence", {})
            hc = data.get("health_corps_sponsorship", {})
            defaults.update({
                "target_member_families": me.get("target_member_families", defaults["target_member_families"]),
                "monthly_dues_per_family_usd": me.get("monthly_dues_per_family_usd", defaults["monthly_dues_per_family_usd"]),
                "clinical_ops_pct": ap.get("clinical_operations_and_salaries", defaults["clinical_ops_pct"]),
                "indemnity_pct": ap.get("physician_indemnity_accounts", defaults["indemnity_pct"]),
                "excess_insurance_pct": ap.get("captive_excess_insurance", defaults["excess_insurance_pct"]),
                "health_corps_pct": ap.get("health_corps_education_trust", defaults["health_corps_pct"]),
                "treasury_pct": ap.get("equipment_and_reserve_treasury", defaults["treasury_pct"]),
                "physicians_count": sb.get("physicians_count", defaults["physicians_count"]),
                "indemnity_cap_usd": mr.get("individual_capital_account_cap_usd", defaults["indemnity_cap_usd"]),
                "tuition_stipend_usd": hc.get("max_annual_tuition_and_stipend_usd", defaults["tuition_stipend_usd"]),
                "service_years": hc.get("service_commitment_years", defaults["service_years"]),
            })
    except ImportError:
        pass
    return defaults


def run_simulation(years=10):
    cfg = load_config()
    annual_rev = cfg["target_member_families"] * cfg["monthly_dues_per_family_usd"] * 12
    annual_clinical = annual_rev * cfg["clinical_ops_pct"]
    annual_indemnity_total = annual_rev * cfg["indemnity_pct"]
    annual_indemnity_per_md = annual_indemnity_total / cfg["physicians_count"]
    annual_excess = annual_rev * cfg["excess_insurance_pct"]
    annual_health_corps = annual_rev * cfg["health_corps_pct"]
    annual_treasury = annual_rev * cfg["treasury_pct"]

    active_scholars = int(annual_health_corps // cfg["tuition_stipend_usd"])

    print("=" * 78)
    print(f"OPEN HEALTH CO-OP — {years}-YEAR ACTUARIAL & COHORT PROJECTION")
    print("=" * 78)
    print(f"Member Families: {cfg['target_member_families']:,} | Monthly Dues: ${cfg['monthly_dues_per_family_usd']}/mo")
    print(f"Annual Gross Revenue: ${annual_rev:,.2f}")
    print(f"  - Clinical & Research Ops ({cfg['clinical_ops_pct']*100:.0f}%): ${annual_clinical:,.2f}")
    print(f"  - Equipment & Treasury    ({cfg['treasury_pct']*100:.0f}%): ${annual_treasury:,.2f}")
    print(f"  - Health Corps Trust      ({cfg['health_corps_pct']*100:.0f}%): ${annual_health_corps:,.2f} ({active_scholars} full-time scholars/yr)")
    print(f"  - MD Indemnity Accounts   ({cfg['indemnity_pct']*100:.0f}%): ${annual_indemnity_total:,.2f} (${annual_indemnity_per_md:,.2f}/MD/yr)")
    print(f"  - Proposed malpractice excess-liability allocation ({cfg['excess_insurance_pct']*100:.0f}%): ${annual_excess:,.2f} (no policy established)")
    print("-" * 78)
    print(f"{'Year':<5} | {'MD Indemnity Escrow':<20} | {'MD Post-Cap Wealth':<20} | {'Co-op Treasury':<16} | {'Active Scholars'}")
    print("-" * 78)

    md_escrow = 0.0
    md_post_cap_wealth = 0.0
    treasury_balance = 0.0

    for yr in range(1, years + 1):
        # Assume 4% annual yield on escrowed reserves and treasury
        md_escrow = md_escrow * 1.04 + annual_indemnity_per_md
        if md_escrow > cfg["indemnity_cap_usd"]:
            overflow = md_escrow - cfg["indemnity_cap_usd"]
            md_escrow = cfg["indemnity_cap_usd"]
            md_post_cap_wealth = md_post_cap_wealth * 1.04 + overflow
        else:
            md_post_cap_wealth *= 1.04

        treasury_balance = treasury_balance * 1.04 + annual_treasury

        print(
            f"Yr {yr:<2} | ${md_escrow:>18,.2f} | ${md_post_cap_wealth:>18,.2f} | "
            f"${treasury_balance:>14,.2f} | {active_scholars} scholars"
        )

    print("=" * 78)
    print("KEY TAKEAWAYS:")
    print(f"1. Each physician hits the ${cfg['indemnity_cap_usd']:,.0f} self-insured cap by Year 5;")
    print("   thereafter, unspent malpractice reserves compound directly into MD retirement equity.")
    print(f"2. The Health Corps Trust continuously sponsors {active_scholars} local students per year")
    print("   without taking on debt or raising patient dues.")


if __name__ == "__main__":
    run_simulation(10)
