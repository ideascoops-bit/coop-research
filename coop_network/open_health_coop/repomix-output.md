This file is a merged representation of the entire codebase, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
open-health-coop/
  config/
    coop-parameters.yaml
  economics/
    actuarial-model.py
    malpractice-risk-pool.md
    unit-economics-1000-families.md
  jurisdictions/
    eu-fr/
      README.md
    us-nc/
      nc-overlay.yaml
      README.md
  legal/
    01-articles-and-bylaws.md
    02-member-agreement.md
    03-practitioner-pllc-msa.md
    04-health-corps-contract.md
  operations/
    clinical-research-workflow.md
    data-governance-consent.md
    outcome-metrics.yaml
  research/
    civic-scaling-layers.md
    historical-precedents.md
  CONTRIBUTING.md
  LICENSE
  README.md
````

# Files

## File: open-health-coop/config/coop-parameters.yaml
````yaml
# Open Health Co-op - Master Declarative Configuration
coop_identity:
  name: "Community Health Cooperative"
  jurisdiction: "US-NC"
  entity_type: "Multi-Stakeholder Cooperative + MSO"

membership_economics:
  target_member_families: 1000
  monthly_dues_per_family_usd: 225        # Covers DPC, nutrition, labs, and pool contributions
  annual_gross_revenue_usd: 2700000

allocation_percentages:
  clinical_operations_and_salaries: 0.62 # MDs, nutritionists, nurses, researchers, clinic overhead
  physician_indemnity_accounts: 0.08     # Individual self-insured malpractice reserves
  captive_excess_insurance: 0.04         # Wholesale group catastrophic umbrella policy
  health_corps_education_trust: 0.12     # Tuition & stipends for local medical/nutrition/research students
  equipment_and_reserve_treasury: 0.14   # Diagnostics, facility upgrades, emergency buffer

staffing_baseline:
  physicians_count: 4
  physician_annual_comp_usd: 260000
  nutritionists_count: 2
  nutritionist_annual_comp_usd: 95000
  researchers_count: 1
  researcher_annual_comp_usd: 110000
  nurses_care_coordinators_count: 3
  nurse_annual_comp_usd: 75000
  clinic_facility_and_admin_usd: 109000

malpractice_ring_fence:
  individual_capital_account_cap_usd: 250000
  group_excess_coverage_per_claim_usd: 2000000
  arbitration_forum: "Private Medical-Legal Panel"
  criminal_forfeiture_trigger: "Immediate expulsion and 100% equity/account forfeiture upon felony or gross malice finding"

health_corps_sponsorship:
  max_annual_tuition_and_stipend_usd: 65000
  service_commitment_years: 5
  annual_vesting_forgiveness_rate: 0.20
  clawback_interest_rate: 0.06           # Converts to promissory note upon early exit
  clawback_amortization_years: 10
````

## File: open-health-coop/economics/actuarial-model.py
````python
#!/usr/bin/env python3
"""
Open Health Co-op - 10-Year Actuarial & Cohort Simulation Model
Reads config/coop-parameters.yaml (or uses built-in defaults if PyYAML is absent)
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
    yaml_path = os.path.join(os.path.dirname(__file__), "..", "config", "coop-parameters.yaml")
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
    print(f"  - Captive Excess Umbrella ({cfg['excess_insurance_pct']*100:.0f}%): ${annual_excess:,.2f}")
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
````

## File: open-health-coop/economics/malpractice-risk-pool.md
````markdown
# Malpractice Risk Pool & Recourse Ring-Fence Mechanics

## How Traditional Malpractice Fails Both Doctors and Patients
In traditional fee-for-service healthcare:
* Physicians pay `$30,000–$100,000+` annually in sunk commercial premiums that vanish regardless of clinical safety.
* Commercial insurers spend massive sums fighting claims in multi-year jury litigation, leaving injured patients waiting years while lawyers take 30–40% of recoveries.
* Clinics face existential enterprise liability if a single physician makes an error.

## The Three-Tier Cooperative Shield

### Tier 1: Individual Physician Indemnity Capital Account (`$0 – $250,000`)
* **Mechanism:** 8% of Cooperative gross revenue (`$54,000/yr` per physician at baseline) is deposited into a segregated escrow account owned by each Practitioner PLLC.
* **Incentive Alignment:** Because unspent funds belong to the physician once the `$250,000` cap is reached, physicians have a direct financial stake in practicing safe, attentive, evidence-based medicine—while patients have an immediate, liquid pot of money available if legitimate clinical negligence occurs.

### Tier 2: Vested Cooperative Patronage Equity
* If an arbitration award exceeds the physician's Indemnity Capital Account, the physician's vested Class B Cooperative equity share is automatically redeemed at book value to satisfy the patient's award.

### Tier 3: Cooperative Captive Excess Policy (`$250,000 – $2,000,000`)
* **Mechanism:** 4% of Cooperative gross revenue (`$108,000/yr`) purchases a wholesale group excess liability policy covering claims above the `$250,000` individual retention.
* **Why Premiums Drop Dramatically:** Because the excess carrier sits behind a `$250,000` first-loss deductible *and* claims are resolved via standalone binding medical-legal arbitration rather than unpredictable jury trials, excess premiums are a fraction of standard primary malpractice coverage.
* **Criminal Carve-Out:** Any felony, intentional fraud, or gross malice automatically voids Tier 3 coverage, leaving the bad actor personally liable and protecting the Cooperative's loss history.
````

## File: open-health-coop/economics/unit-economics-1000-families.md
````markdown
# Unit Economics at 1,000-Family Scale

At **1,000 member families** paying **$225/month** (`$2,700/year` per family = **`$2,700,000` annual revenue**), the cooperative eliminates insurance billing departments, claims adjusters, and commercial malpractice profit margins:

| Budget Bucket | % of Revenue | Annual Dollars | Operational Allocation |
| :--- | :---: | :---: | :--- |
| **Core Clinical & Research Team** | 62% | **$1,674,000** | 4 Primary Care Physicians (`$260k` each), 2 Clinical Nutritionists (`$95k` each), 1 Clinical Outcomes Researcher (`$110k`), 3 RNs/Care Coordinators (`$75k` each), plus `$109k` clinic facility & utilities. |
| **Equipment & Treasury Reserve** | 14% | **$378,000** | In-house blood/biomarker lab equipment, ultrasound, point-of-care diagnostics, and emergency liquidity buffer. |
| **Health Corps Education Trust** | 12% | **$324,000** | Funds **5 full-time local students simultaneously** (`$65k/yr` each) across medical school, nutrition, and clinical research—creating a permanent self-renewing talent pipeline. |
| **Physician Indemnity Accounts** | 8% | **$216,000** | `$54,000/yr` deposited into *each* physician’s personal escrow account. Within ~4.6 years, each doctor hits their `$250,000` self-insured cap; thereafter, this 8% flows straight into their retirement equity. |
| **Captive Excess Umbrella** | 4% | **$108,000** | Buys a wholesale group excess liability policy covering claims between `$250k` and `$2M+` (heavily discounted due to mandatory arbitration + `$250k` individual SIR). |
| **Total** | **100%** | **$2,700,000** | **Zero insurance middlemen. Zero medical school debt. 100% community owned.** |
````

## File: open-health-coop/jurisdictions/eu-fr/README.md
````markdown
# European / French Jurisdictional Overlay (`EU-FR`)

## 1. Multi-Stakeholder Cooperative Wrapper (`SCIC`)
* In France, the **SCIC (*Société Coopérative d'Intérêt Collectif*, Law of 17 July 2001)**—or at the European level, the **SCE (*Societas Cooperativa Europaea*)**—natively supports multi-stakeholder governance uniting **Users (Patients)**, **Workers (Physicians, Nutritionists, Researchers)**, and **Local Municipalities/Supporters**.

## 2. Integration with Universal Public Coverage (*Assurance Maladie* & *Mutuelle*)
* Rather than replacing baseline statutory health coverage, the Cooperative operates as a **preventative *Maison de Santé Pluriprofessionnelle* (MSP) paired with a cooperative *Mutuelle***.
* Members redirect supplemental insurance dues into the Cooperative to fund clinical nutritionists, longitudinal metabolic tracking, and preventative care not reimbursed by fee-for-service schedules.

## 3. Co-op Health Corps (*Bourses de Santé Coopérative*) & Rural Medical Deserts
* Directly addresses *déserts médicaux* by funding medical and nutrition students from underserved communes in exchange for a 5-year post-training practice commitment inside the local SCIC health center.

## 4. GDPR & Citizen-Science Data Sovereignty
* Under EU GDPR Articles 6 and 9, members exercise explicit, revocable cryptographic consent over their anonymized biomarker data inside the Cooperative's local-first database.
````

## File: open-health-coop/jurisdictions/us-nc/nc-overlay.yaml
````yaml
jurisdiction_code: "US-NC"
jurisdiction_name: "State of North Carolina"

entity_formation:
  coop_statute: "N.C. Gen. Stat. Chapter 54, Subchapter IV (Cooperative Associations)"
  practitioner_entity: "Professional LLC (PLLC) under N.C.G.S. Chapter 55B"
  licensing_board: "North Carolina Medical Board (NCMB)"
  tax_classification: "IRS Subchapter T Cooperative (Patronage Dividend Eligible)"

regulatory_safe_harbors:
  dpc_insurance_exemption:
    status: "Permitted as non-insurance retainer"
    mandatory_cancellation_notice_days: 30
    pro_rata_refund_required: true
    catastrophic_risk_handling: "Third-party stop-loss group purchasing or NCDOI-licensed Captive (N.C.G.S. Ch. 58, Art. 10)"

malpractice_and_arbitration:
  controlling_case_law: "King v. Bryant, 369 N.C. 451 (2017)"
  governing_statute: "N.C. Gen. Stat. § 90-21.60"
  execution_requirements:
    standalone_agreement: true
    plain_language_fiduciary_disclosure: true
    post_signing_revocation_window_days: 30
    emergency_care_carveout: true
  non_economic_damages_cap_reference: "N.C. Gen. Stat. § 90-21.19"
````

## File: open-health-coop/jurisdictions/us-nc/README.md
````markdown
# North Carolina Jurisdictional Overlay (`US-NC`)

## 1. Cooperative Entity Formation (`N.C. Gen. Stat. Chapter 54`)
* Form the Cooperative as a **non-clinical Management Services Organization (MSO)** under `N.C.G.S. § 54-111` et seq. (or a cooperative-governed LLC under Chapter 57D), taxed under **IRS Subchapter T** (`26 U.S.C. §§ 1381–1388`) so patronage dividends are deductible at the entity level.

## 2. Corporate Practice of Medicine (CPOM) Compliance (`N.C.G.S. § 55B` & `§ 90-18`)
* North Carolina prohibits lay corporations from employing physicians to practice medicine.
* Each physician forms an independent **Professional LLC (PLLC)** registered with the North Carolina Medical Board (`N.C.G.S. § 55B-14`) and contracts with the Co-op MSO for facilities and administrative support.

## 3. Direct Primary Care (DPC) Safe Harbor (`N.C.G.S. § 58-1-10`)
* Routine DPC membership retainers are exempt from NC Department of Insurance (NCDOI) insurance regulation provided they are in writing, allow 30-day termination with pro-rata refund, and do not underwrite catastrophic hospital risk on the Co-op's balance sheet.

## 4. Enforceable Medical Arbitration (`N.C.G.S. § 90-21.60` & *King v. Bryant*)
* Under *King v. Bryant*, 369 N.C. 451 (2017), medical arbitration agreements must be presented at initial membership enrollment as a **standalone, plain-language document**—never buried in intake fine print—with explicit notice of voluntary execution, right to counsel, emergency care carve-out, and a 30-day revocation window.
````

## File: open-health-coop/legal/01-articles-and-bylaws.md
````markdown
# Multi-Stakeholder Cooperative Articles & Bylaws (Template)

> **DISCLAIMER:** Open-source governance blueprint. Must be adapted to state/national cooperative statutes (e.g., IRS Subchapter T, NC Gen. Stat. Ch. 54, or French SCIC law) by qualified legal counsel.

## Article I — Purpose & Entity Partitioning
1. **Mission:** To operate a community-owned, preventative healthcare and clinical outcomes cooperative that aligns the financial and health incentives of patients, clinicians, and researchers.
2. **Non-Clinical Management Services Organization (MSO) Boundary:** Where required by state Corporate Practice of Medicine (CPOM) laws, the Cooperative acts strictly as a Management Services Organization providing facilities, diagnostics, administrative infrastructure, and research coordination to independent Professional Limited Liability Companies (PLLCs) owned by licensed clinicians. The Cooperative shall never interfere with independent clinical judgment.

## Article II — Multi-Stakeholder Membership Classes
Membership is divided into three distinct stakeholder classes, each bound by these Bylaws:
* **Class A — Consumer Members (Patients & Families):** Individuals or households enrolled in active preventative care plans who pay monthly membership dues.
* **Class B — Practitioner Members (Physicians & Allied Clinicians):** Independent clinician PLLCs, registered dietitians/nutritionists, and clinical care providers practicing within the Cooperative network.
* **Class C — Research & Stewardship Members:** Clinical outcomes researchers, public health analysts, and Health Corps Scholars training or conducting validated research within the Cooperative.

## Article III — Board Governance & Anti-Oligarchy Safeguards
1. **Balanced Representation:** The Board of Directors shall consist of nine (9) seats elected via one-member, one-vote within each class:
   * Four (4) seats elected by **Class A (Consumer Members)**
   * Three (3) seats elected by **Class B (Practitioner Members)**
   * Two (2) seats elected by **Class C (Research & Stewardship Members)**
2. **Term Limits & Transparency:** Directors serve staggered two-year terms with a maximum of three consecutive terms. All financial ledgers, indemnity pool balances, and Health Corps disbursements are published quarterly to all Members.

## Article IV — Patronage Dividends & Surplus Allocation
1. **Surplus Reinvestment:** Net annual operating surpluses (after funding the Physician Indemnity Accounts, Captive Excess Policy, Equipment Treasury, and Health Corps Education Trust) shall be allocated as **Patronage Dividends** in accordance with cooperative tax rules (e.g., 26 U.S.C. §§ 1381–1388):
   * **50%** returned or credited to Class A Members (via dues rebates or preventative health credits) proportional to annual dues paid.
   * **35%** distributed to Class B & C Members proportional to clinical/research service hours and verified community health outcome metrics.
   * **15%** retained in the Cooperative's unallocated capital reserve.

## Article V — Automatic Expulsion & Equity Forfeiture for Criminal Conduct
1. **Zero-Tolerance Trigger:** Any Member whose criminal act, intentional fraud, billing/data falsification, or gross willful misconduct harms the Cooperative, a patient, or public safety suffers **automatic, self-executing termination of Membership**.
2. **Forfeiture of Ownership:** Upon termination for cause under this Article, the offending Member immediately forfeits 100% of their voting rights, unvested and vested patronage equity accounts, and claims to Cooperative surpluses for zero consideration. Forfeited equity reverts to the Cooperative Treasury or, where applicable, to satisfy restitution owed to harmed Members.
````

## File: open-health-coop/legal/02-member-agreement.md
````markdown
# Consumer Member Agreement & Recourse-Bounded Covenant

## 1. Direct Preventative Care & Wellness Scope
Member enrolls in the Cooperative's Direct Primary Care (DPC), Clinical Nutrition, and Longitudinal Biomarker Program for a flat monthly fee defined in `config/coop-parameters.yaml`.
* **Non-Insurance Notice:** This Agreement is a direct retainer for routine primary care, nutritional counseling, and preventative diagnostics. It is **not** a contract of health insurance. For catastrophic hospitalization or specialist surgery, Member is advised to maintain high-deductible catastrophic coverage or participate in the Cooperative's group stop-loss purchasing pool.
* **Termination at Will:** Either party may terminate this Agreement upon thirty (30) days' written notice, with a pro-rata refund of any unearned monthly fees.

## 2. Independent Practitioner Status & Asset Partitioning
Member acknowledges and agrees that:
1. Each treating Physician operates through an independent **Professional Limited Liability Company (PLLC)** and is not an employee or agent of the Cooperative.
2. The Cooperative's physical clinics, diagnostic equipment, real estate, and pooled member funds are strictly partitioned from the individual professional liabilities of any Practitioner.

## 3. Covenant of Individual-Only Recourse
In consideration of mutual cooperative ownership and reduced membership fees, Member agrees that any legal or equitable claim arising out of clinical diagnosis, treatment, or medical advice shall be brought **solely and exclusively against**:
1. The individual treating Practitioner's PLLC;
2. The Practitioner's dedicated **Individual Indemnity Capital Account**; and
3. The Practitioner's vested Cooperative patronage equity share (subject to automatic forfeiture/redemption for the Member's benefit upon an adverse judgment).

Member expressly waives any claim of vicarious liability, ostensible agency, or enterprise liability against the Cooperative entity, its Board of Directors, or non-treating Members.

## 4. Standalone Binding Medical-Legal Arbitration Addendum
*(Note: Must be presented and signed as a separate standalone page during initial enrollment).*

> **NOTICE OF VOLUNTARY BINDING ARBITRATION:**
> By signing below, Member and Practitioner agree that any unresolved dispute regarding clinical care shall be submitted to final, binding arbitration before a three-person panel (one board-certified physician, one health law specialist, and one mutually agreed neutral chair) rather than a jury trial.
> - **Voluntary Execution & Emergency Carve-Out:** Signing this addendum is voluntary upon joining the Cooperative and is never a precondition to receiving emergency medical care.
> - **Right to Counsel & 30-Day Revocation:** Member acknowledges the right to consult independent legal counsel prior to signing and may unilaterally revoke this arbitration addendum in writing within thirty (30) days of initial execution.
````

## File: open-health-coop/legal/03-practitioner-pllc-msa.md
````markdown
# Practitioner PLLC Management Services & Indemnity Agreement

## 1. Independent Clinical Practice & MSO Services
Practitioner (operating as a duly licensed Professional LLC) contracts with the Cooperative (acting as Management Services Organization) for turnkey clinic facilities, nursing/care-coordinator support, point-of-care diagnostics, and research infrastructure.
* **No RVU Quotas:** Practitioner compensation is structured around base panel stewardship and longitudinal patient health outcomes—never fee-for-service procedure volume.

## 2. Individual Physician Indemnity Capital Account (Self-Insured Retention)
To eliminate commercial malpractice overhead while protecting patients and building practitioner wealth:
1. **Funding:** Eight percent (8%) of Cooperative gross revenue is allocated pro-rata into each Practitioner's segregated **Individual Indemnity Capital Account** held in trust until the account reaches the statutory cap of `$250,000`.
2. **Post-Cap Wealth Conversion:** Once a Practitioner's Indemnity Account reaches `$250,000`, ongoing monthly allocations flow directly into the Practitioner's vested retirement/patronage equity account, provided no claims are pending.
3. **Claim Satisfaction:** In the event of an arbitration award or settlement for clinical negligence, funds are drawn first from the Practitioner's Individual Indemnity Capital Account, second from the Practitioner's vested Cooperative equity share, and third from the Cooperative's **Captive Excess Liability Policy** (covering claims from `$250,000` up to `$2,000,000`).

## 3. Criminal Misconduct, Gross Malice & Indemnification
1. **Automatic Forfeiture & Voiding of Excess Layer:** If a Practitioner commits a criminal act, intentional sexual or physical misconduct, fraud, or gross willful malice, the Cooperative's Captive Excess Liability layer is **immediately voided** as to that Practitioner, their Membership is terminated automatically, and 100% of their Indemnity Account and Cooperative equity is forfeited to satisfy victim restitution and Cooperative legal costs.
2. **Hold-Harmless Covenant:** Practitioner agrees to personally indemnify and hold harmless the Cooperative entity and all fellow Members from any defense fees, regulatory fines, or damages arising out of Practitioner's criminal conduct or acts outside the scope of authorized clinical practice.
````

## File: open-health-coop/legal/04-health-corps-contract.md
````markdown
# Co-op Health Corps Student Sponsorship & Service Agreement

## 1. Purpose
To eliminate educational debt barriers and anchor homegrown clinical and research talent within the community, the Cooperative Health Corps Education Trust sponsors local scholars pursuing accredited degrees in:
* Medicine (`MD` or `DO`)
* Clinical Nutrition & Dietetics (`RDN` / `MS`)
* Clinical Outcomes & Preventative Health Research (`PhD` / `MS`)

## 2. Tuition & Living Stipend Disbursement
The Cooperative Education Trust agrees to disburse up to **`$65,000` per academic year** directly toward Scholar's accredited tuition, required fees, and living stipend, subject to maintaining good academic standing.

## 3. Post-Training Community Service Commitment
Upon completion of accredited residency or post-doctoral training, Scholar agrees to practice or conduct research full-time within the Cooperative's service area for a continuous period of **five (5) years**.

## 4. Debt Forgiveness & Founding Equity Vesting
* **20% Annual Forgiveness:** At the conclusion of each completed year of full-time Cooperative service, twenty percent (20%) of the total educational principal disbursed under this Agreement is permanently forgiven.
* **Equity Conversion:** Simultaneously upon each annual forgiveness milestone, an equivalent credit vests in Scholar's **Class B or Class C Cooperative Patronage Equity Account**, granting full co-ownership alongside senior practitioners. Upon completion of Year 5, 100% of the educational obligation is extinguished.

## 5. Early Departure & Revolving Trust Clawback
Should Scholar decline to join the Cooperative post-training or voluntarily depart prior to completing the five-year service commitment (absent death or permanent disability):
1. All unvested educational disbursements immediately convert into a standard promissory note amortized over **ten (10) years** at **6.0% simple interest**.
2. All principal and interest repayments flow directly back into the **Cooperative Health Corps Education Trust** to fund incoming local Scholars.
````

## File: open-health-coop/operations/clinical-research-workflow.md
````markdown
# Multidisciplinary Clinical & Research Workflow

To replace reactive sick-care with proactive health generation, every member family moves through a unified closed-loop workflow rather than isolated 10-minute doctor visits:

```text
[1. Baseline & Continuous Biomarkers]
   Member joins -> Comprehensive metabolic, inflammatory, cardiovascular, and body-comp baseline
        │
        ▼
[2. Tri-Role Care Plan (MD + Nutritionist + Researcher)]
   ├─ Physician (MD/DO): Medical diagnostics, deprescribing, acute care, complex pathology
   ├─ Nutritionist (RDN): Personalized metabolic & dietary protocols, lifestyle coaching
   └─ Researcher (PhD/MS): Designs N-of-1 and cohort interventions, tracks longitudinal outcomes
        │
        ▼
[3. Open Outcomes Ledger (Patient-Consented & Anonymized)]
   Tracks HbA1c, ApoB, blood pressure, visceral fat, and hospitalization rates across the co-op
        │
        ▼
[4. Dividend & Prevention Feedback Loop]
   Lower catastrophic hospital claims -> Higher co-op surplus -> Lower dues + more Health Corps scholarships
```

## Core Operating Principles
1. **No RVUs (Relative Value Units):** Practitioners are compensated via base panel salary plus patient-outcome and retention patronage dividends—never by procedure or prescription volume.
2. **Open-Source Protocol Publishing:** Any nutrition or preventative protocol validated by the internal Clinical Researcher (e.g., a 16-week insulin resistance reversal protocol) is published back to the repository so other health co-ops can replicate and audit it.
3. **Whole-Family Prevention:** Nutritionists and care coordinators work directly with households on food preparation, metabolic literacy, and sustainable habits, reducing downstream acute hospitalizations.
````

## File: open-health-coop/operations/data-governance-consent.md
````markdown
# Local-First Patient Data Sovereignty & Research Consent

## Architectural Rules
1. **Local-First Storage:** All clinical records, lab results, and biometric logs reside in an encrypted, local-first database controlled by the Cooperative—never sold to pharmaceutical data brokers or ad networks.
2. **Granular Cryptographic Opt-In:** Members explicitly opt in to anonymized cohort research via revocable consent keys. A member may participate fully in clinical care even if they opt out of research cohorts.
3. **Open Reproducibility:** Anonymized aggregate outcome datasets and intervention protocols are published under open licenses so independent researchers and sister cooperatives can verify results.
````

## File: open-health-coop/operations/outcome-metrics.yaml
````yaml
# Preventative & Longitudinal Outcome Metrics (Replacing Fee-for-Service Billing Codes)
biomarker_panels:
  metabolic:
    - fasting_insulin_uIU_mL
    - hba1c_pct
    - triglycerides_hdl_ratio
    - uric_acid_mg_dL
  cardiovascular:
    - apob_mg_dL
    - lpa_nmol_L
    - resting_blood_pressure_mmHg
  inflammatory:
    - hscrp_mg_L
    - homocysteine_umol_L
  body_composition:
    - visceral_adipose_tissue_index
    - appendicular_lean_mass_index

cooperative_kpis:
  preventable_er_visit_reduction_target_pct: 40
  prediabetes_to_normoglycemia_remission_target_pct: 65
  member_annual_retention_target_pct: 92
  practitioner_burnout_attrition_target_pct: 5
````

## File: open-health-coop/research/civic-scaling-layers.md
````markdown
# Federated City-State Scaling Architecture (Subsidiarity Model)

To preserve high-trust personal relationships while achieving hospital-scale capital efficiency, `open-health-coop` scales via **Elinor Ostrom's nested enterprise principle**:

## Layer 1: Neighborhood / Municipal Co-op (~1,000 Families)
* **Scope:** Primary care, clinical nutrition, metabolic lab diagnostics, preventative lifestyle research, and Health Corps mentorship.
* **Governance:** Face-to-face community assembly, multi-stakeholder board, direct doctor-patient accountability.

## Layer 2: Regional Federation ("City-State" Tier, 10–20 Co-ops / 10,000–20,000 Families)
* **Scope:** Multiple independent local co-ops form a secondary cooperative federation to co-own capital-intensive infrastructure that no single neighborhood clinic can afford:
  * Outpatient surgical suites and advanced imaging centers (MRI, CT, DEXA)
  * Compounding pharmacies and centralized reference laboratories
  * A shared **Captive Reinsurance Pool** for catastrophic hospital claims
  * Regional clinical trials across tens of thousands of consented members

## Layer 3: Global Open-Source Commons (GitHub)
* **Scope:** Non-proprietary exchange of legal templates, actuarial models, biomarker schemas, and validated nutrition/prevention protocols across borders without centralized corporate control.
````

## File: open-health-coop/research/historical-precedents.md
````markdown
# Historical Precedents & Institutional Reference Ledger

> **Purpose:** Compiles verifiable historical precedents, primary economic studies, and institutional post-mortems of community-owned healthcare and mutual aid systems.

## 1. Civic Medicine & Guild Commons (13th–17th Century Europe)
* **Salaried Municipal Physicians (*Medici Condotti*):** Italian communes (Venice, Florence, Bologna) and Hanseatic towns contracted salaried physicians directly out of civic treasuries to treat citizens free at the point of service.
* **Guild & Confraternity Hospitals:** Craft guilds and lay confraternities (*Scuole Grandi* in Venice; *Fraternita dei Laici* in Arezzo) pooled member dues to endow community hospitals and sponsor youth apprenticeships.
* **Citations:**
  * Park, Katharine. *Doctors and Medicine in Early Renaissance Florence.* Princeton University Press, 1985.
  * Palmer, Richard. "Physicians and the State in Post-Medieval Italy." In *The Town and State Physician in Europe from the Middle Ages to the Enlightenment*, ed. Andrew W. Russell, 1981.
  * Pullan, Brian. *Rich and Poor in Renaissance Venice: The Social Institutions of a Catholic State, to 1620.* Harvard University Press, 1971.
  * Black, Antony. *Guild and State: European Political Thought from the Twelfth Century to the Present.* Transaction Publishers, 2003.

## 2. Fraternal Mutual Aid & "Lodge Practice" (1880s–1920s, US & UK)
* **Capitated Group Retainers:** Fraternal lodges (Independent Order of Odd Fellows, Independent Order of Saint Luke, *El Porvenir* in Tampa, FL) contracted local doctors on a fixed annual per-member retainer (~$2.00/year, roughly one day's wage), covering one-third of adult US men and over 75% of British industrial workers by 1910.
* **Citations:**
  * Beito, David T. *From Mutual Aid to the Welfare State: Fraternal Societies and Social Services, 1890–1967.* University of North Carolina Press, 2000.
  * Green, David G. *Working-Class Patients and the Medical Establishment: Self-Help in Britain from the Mid-Nineteenth Century to 1948.* St. Martin's Press, 1985.
  * Cordery, Simon. *British Friendly Societies, 1750–1914.* Palgrave Macmillan, 2003.
  * Mormino, Gary R., and George E. Pozzetta. *The Immigrant World of Ybor City.* University of Illinois Press, 1987.

## 3. Institutional Failure Modes & Modern Safeguards

| Failure Mode | Historical Mechanism | How `open-health-coop` Mitigates It |
| :--- | :--- | :--- |
| **Licensing Cartels & Boycotts** | Medical societies expelled doctors who took salaried lodge contracts (Beito, 2000; Starr, 1982). | Independent **PLLCs** operating under modern **Direct Primary Care (DPC)** safe-harbor statutes. |
| **Statutory Reserve Barriers (*Mobile Law*)** | 1910s legislation forced small mutual aid lodges to hold massive commercial insurance cash reserves. | Strict separation between routine DPC retainers and third-party catastrophic stop-loss purchasing. |
| **Insular Exclusion** | Demographic restrictions created fragile risk pools. | Open community rating paired with federated regional risk pooling (`research/civic-scaling-layers.md`). |
| **Governance Oligarchy** | Member meeting fatigue allowed small cliques to capture boards (Michels, 1911). | Staggered multi-stakeholder seats, term limits, and automated patronage accounting. |

* **Additional Citations:**
  * Starr, Paul. *The Social Transformation of American Medicine.* Basic Books, 1982.
  * Michels, Robert. *Political Parties: A Sociological Study of the Oligarchical Tendencies of Modern Democracy.* 1911.
  * Ostrom, Elinor. *Governing the Commons: The Evolution of Institutions for Collective Action.* Cambridge University Press, 1990.
  * Crowley, Walt. *To Serve the Greatest Number: A History of Group Health Cooperative of Puget Sound.* University of Washington Press, 1996.
  * Whyte, William Foote, and Kathleen King Whyte. *Making Mondragon.* Cornell University Press, 1991.
  * Kurimoto, Akira. "The Role of Health Co-operatives in Japan." *Journal of Co-operative Studies*, Vol. 44, No. 3, 2011.
````

## File: open-health-coop/CONTRIBUTING.md
````markdown
# Contributing to Open Health Co-op

A health cooperative is a living socio-economic organism, not just a legal contract or a software script. We welcome Pull Requests and Issue discussions across disciplines:

## Who We Need
* **Healthcare & Cooperative Attorneys:** Add state-by-state or country-specific regulatory overlays in `jurisdictions/` (e.g., Direct Primary Care safe harbors, Corporate Practice of Medicine rules, cooperative tax statutes).
* **Historians & Political Economists:** Expand `research/historical-precedents.md` with primary citations on mutual aid lodges, medieval civic guilds, and regulatory capture case studies.
* **Anthropologists & Sociologists:** Design governance protocols that prevent oligarchy, meeting fatigue, and insular exclusion.
* **Behavioral Psychologists:** Refine onboarding, nutrition coaching, and Health Corps mentorship around intrinsic motivation and mutual reciprocity.
* **Clinicians, Registered Dietitians & Outcomes Researchers:** Contribute open-source preventative protocols and biomarker tracking schemas in `operations/`.
* **Actuaries & Systems Engineers:** Stress-test `economics/actuarial-model.py` against adverse selection, inflation, and catastrophic claim spikes.

## Pull Request Guidelines
1. **Declarative Parameters Over Hardcoded Numbers:** Reference `config/coop-parameters.yaml` whenever introducing financial or operational thresholds.
2. **Distinguish Primary vs. Secondary Sources:** In `research/`, cite original statutes, charters, or peer-reviewed studies alongside architectural takeaways.
3. **Jurisdictional Isolation:** Keep country- or state-specific statutory citations inside `jurisdictions/<country-state>/` so the core templates remain portable.
````

## File: open-health-coop/LICENSE
````
DUAL LICENSE NOTICE

1. CODE & CONFIGURATION SCHEMAS (MIT License)
Copyright (c) 2026 Open Health Co-op Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

--------------------------------------------------------------------------------

2. LEGAL TEMPLATES, CLINICAL PROTOCOLS, & RESEARCH (CC-BY-SA 4.0)
All Markdown documents, governance templates, clinical workflows, and historical
research files in this repository are licensed under the Creative Commons
Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0).
To view a copy of this license, visit https://creativecommons.org/licenses/by-sa/4.0/

DISCLAIMER: The legal templates in this repository are open-source architectural
models provided for educational and planning purposes only. They do not constitute
formal legal, medical, tax, or actuarial advice. Always engage qualified local
counsel before forming an entity or executing clinical agreements.
````

## File: open-health-coop/README.md
````markdown
# Open Health Co-op (`open-health-coop`)

> **A forkable legal, actuarial, clinical, and historical blueprint for community-owned healthcare cooperatives.**

## The Problem
Modern healthcare is strained by three misaligned incentives:
1. **Insurance & Administrative Bloat:** Third-party payers extract massive overhead while incentivizing reactive sick-care over prevention.
2. **Defensive Medicine & Malpractice Overhead:** Fear of nuclear jury verdicts drives up malpractice premiums and forces physicians to order unnecessary tests.
3. **Medical Education Debt & Brain Drain:** $200k–$300k+ in student loans forces young doctors, nutritionists, and researchers out of their home communities and into corporate hospital conglomerates.

## The Architecture
`open-health-coop` replaces top-down insurance and corporate hospital ownership with a **Multi-Stakeholder Cooperative** uniting **Patients**, **Practitioners (MDs, DOs, RDNs)**, and **Clinical Researchers**:

- **Entity Partitioning & Recourse Ring-Fencing (`legal/`):** Physicians operate as independent Professional LLCs (PLLCs) bound to a Management Services Organization (MSO) cooperative. Patients retain malpractice recourse against individual physician indemnity accounts and vested shares, while co-op clinics, equipment, and pooled funds remain legally insulated. Criminal acts or gross malice trigger automatic expulsion and 100% equity forfeiture.
- **Self-Insured Indemnity + Binding Arbitration (`economics/`):** Replaces commercial malpractice carriers with individual Physician Capital Accounts (which convert to physician retirement wealth if unused) paired with a wholesale group excess layer and standalone binding medical-legal arbitration.
- **The Co-op Health Corps (`legal/04-health-corps-contract.md`):** A dedicated percentage of member dues funds medical, nutrition, and research scholarships for local students in exchange for a 5-year post-training service commitment—anchoring talent in the community debt-free.
- **Proactive Health & Open Research (`operations/`):** Integrates primary care physicians, clinical nutritionists, and outcomes researchers under one roof to reverse chronic disease and publish open-source preventative protocols.
- **Interdisciplinary Grounding (`research/`):** Connects the model to Elinor Ostrom's commons governance, medieval civic medicine, 19th-century mutual aid lodges, and federated regional scaling.

## Repository Structure
```text
open-health-coop/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── config/
│   └── coop-parameters.yaml           # Declarative single source of truth for dues, caps, vesting
├── legal/
│   ├── 01-articles-and-bylaws.md      # Multi-stakeholder governance (Consumer, Practitioner, Researcher)
│   ├── 02-member-agreement.md         # Patient DPC membership, arbitration, covenant not to sue entity
│   ├── 03-practitioner-pllc-msa.md    # Independent PLLC agreement, indemnity accounts, criminal forfeiture
│   └── 04-health-corps-contract.md    # Student tuition sponsorship, service commitment, clawback terms
├── economics/
│   ├── actuarial-model.py             # Executable 10-year financial & cohort simulation
│   ├── malpractice-risk-pool.md       # Mechanics of Physician Capital Accounts + Captive Excess Layer
│   └── unit-economics-1000-families.md# Cash flow breakdown at 1,000-family scale
├── operations/
│   ├── clinical-research-workflow.md  # Daily care loop integrating MDs, Nutritionists, and Researchers
│   ├── outcome-metrics.yaml           # Biomarker & preventative health KPIs
│   └── data-governance-consent.md     # Local-first, patient-owned anonymized research data protocol
├── research/
│   ├── historical-precedents.md       # City-state guilds, Lodge Practice, regulatory capture post-mortems
│   └── civic-scaling-layers.md        # Multi-tier federation model (Neighborhood -> Region -> Global)
└── jurisdictions/
    ├── us-nc/                         # North Carolina overlay (DPC safe harbor, PLLC, King v. Bryant)
    └── eu-fr/                         # European / French overlay (SCIC multi-stakeholder co-op + Mutuelle)
```

## Quickstart
1. **Configure Parameters:** Edit `config/coop-parameters.yaml` to match your community's target family count, monthly dues, and tuition caps.
2. **Run the Actuarial Model:**
   ```bash
   python3 economics/actuarial-model.py
   ```
3. **Select or Fork a Jurisdictional Overlay:** Review `jurisdictions/us-nc/` or `jurisdictions/eu-fr/`, or submit a Pull Request for your state/country.
4. **Local Legal Review:** Have local healthcare and cooperative counsel review `legal/` templates prior to entity formation.

## License
- **Documentation, Legal Templates, & Research (`legal/`, `research/`, `operations/`, `jurisdictions/`):** Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0).
- **Simulation Code & Configuration Schemas (`economics/*.py`, `config/*.yaml`):** MIT License.
````
