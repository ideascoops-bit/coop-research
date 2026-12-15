# Draft HSA & High-Deductible Health Plan Model for Cooperative Care

> **Status: Draft / unverified.** HSA eligibility, qualified medical expenses,
> DPC/DPCSA fee limits, HDHP network terms, and insurer deductible credit vary
> by plan and change over time. Do not rely on this draft until a tax professional
> and the member's plan/insurer confirm the applicable terms.

This draft explores a possible pairing of a qualifying HDHP with a community-owned Direct Primary Care cooperative and Management Services Organization (MSO). It does not establish that a specific plan is catastrophic-only coverage or that co-op services lower costs.

**Sources reviewed (current as of review date below):**
- IRS Notice 2026-5, "Expanded Availability of Health Savings Accounts under the One, Big, Beautiful Bill Act (OBBBA)" (https://www.irs.gov/pub/irs-drop/n-26-05.pdf) — DPCSA rules under IRC § 223(c)(1)(E), monthly fee limits ($150 individual / $300 multi-individual), HSA reimbursement of DPCSA fees under § 223(d)(2)(C)(v)
- IRS Rev. Proc. 2025-19, 2025-18 IRB 1430 — 2026 HSA contribution limits ($4,400 self-only / $8,750 family), HDHP minimum deductible ($1,700 self-only / $3,400 family), maximum out-of-pocket ($8,500 self-only / $17,000 family)
- IRS Rev. Proc. 2026-24 — 2027 HSA contribution limits ($4,500 self-only / $9,000 family), HDHP minimum deductible ($1,750 self-only / $3,500 family), maximum out-of-pocket ($8,700 self-only / $17,400 family), DPCSA monthly fee limit ($150 individual / $300 multi-individual, unchanged from 2026)
- IRC § 223 (Health Savings Accounts)
- IRC § 213(d) (medical care definition)

**Review date: 2026-12-10. This draft is not tax advice; HSA/DPCSA eligibility, qualified medical expense treatment, and deductible credit require confirmation by a qualified tax professional and the member's HSA trustee/plan.**

---

## 1. The Strategic Realignment: Turning HDHP Precarity into Family Capital

The proposal separates some direct-care payments from insurance claims. Whether
that lowers costs or preserves HSA contribution eligibility depends on the
specific services, arrangement, plan, and member circumstances.

```text
[ High-Deductible Health Plan (HDHP) ] ──> Catastrophic Hospitalization & Major Trauma Umbrella
                 │
                 ▼
[ Eligible HSA Contributions ] ───────────> Potential tax-advantaged account growth
                 │
                 ▼
[ Proposed Co-op Retainer ($225/mo) ] ────> Proposed services; coverage and costs unverified
                 │
                 ▼
[ Open-Source Superbill Platform ] ───────> Optional, Plan-Dependent Claim Submission
```

### Potential Federal HSA Tax Treatment
Under Internal Revenue Code § 223, eligible individuals enrolled in a qualifying HDHP may contribute to an HSA subject to current contribution limits and eligibility rules.

* **Pre-Tax Contributions**: Eligible HSA contributions generally receive the
  federal tax treatment described by IRC § 223, subject to eligibility limits,
  employer rules, and state tax treatment. For calendar year 2026, the annual
  contribution limit is $4,400 (self-only) or $8,750 (family); for calendar
  year 2027, the limits are $4,500 (self-only) or $9,000 (family), per IRS
  Rev. Proc. 2026-24. HDHP minimum deductibles for 2027 are $1,750
  (self-only) / $3,500 (family); maximum out-of-pocket limits are $8,700
  (self-only) / $17,400 (family).
* **Growth**: HSA investment earnings and gains may receive tax treatment
  different from the HSA's cash balance; consult current IRS guidance.
* **Withdrawals**: Withdrawals for qualified medical expenses may be tax-free,
  subject to current eligibility rules. DPC and DPCSA fee treatment must be
  verified rather than assumed for every retainer. Under § 223(d)(2)(C)(v) as
  amended by OBBBA § 71308, DPCSA fees are treated as amounts paid for
  qualified medical expenses that may be reimbursed by an HSA, but there is no
  monthly dollar limit for reimbursement purposes (unlike the $150/$300 limit
  for HSA eligibility).

HSA balances generally remain in the account from year to year. Account fees,
investment choices, eligibility, and distribution rules still apply.

Sources: IRC § 223; IRS Rev. Proc. 2025-19; IRS Rev. Proc. 2026-24; IRS Notice
2026-5.

**Tax source review date: 2026-12-10 (2026 figures) and 2027 figures from
IRS Rev. Proc. 2026-24. Not tax advice.**

---

## 2. Illustrative Care and Equipment Cost Assumptions

The model assumes direct purchasing may reduce some costs. The price comparisons
below are illustrative placeholders and require dated, like-for-like sources;
they are not verified market prices or promised member savings.

### Direct Primary Care Retainers at Cost
The model uses a **\$225 per-family monthly retainer** as an assumption. Actual
covered services, provider contracts, and out-of-pocket costs would depend on
final agreements and the operating model.

Member ownership or proposed Subchapter T treatment does not by itself establish
nonprofit status, eliminate operating costs, or determine tax treatment. The
cost model must account for billing, administration, and procurement expenses.

### Bypassing Commercial DME Markup Traps
Durable Medical Equipment (DME) may have substantial price variation across
manufacturers, insurance networks, and benefits. No market-price or member-savings
comparison is established until dated, like-for-like sources are available.

---

## 3. Open-Source Claims Engine & Direct-to-Insurer Superbill Protocol

Members should check whether any co-op expense qualifies for submission under
their plan before relying on it for deductible credit.

Insurer support for electronic or paper submission of out-of-network claims
is plan-specific. Federal and state rules do not establish a universal guarantee
that every HDHP will accept or credit a co-op superbill.

### Proposed Superbill Support
A future administrative platform could help prepare itemized receipts or
superbills. This does not establish that claims are compliant, accepted, or
reimbursed; qualified billing review and plan-specific workflows would be needed:

1. **Transaction Capture**: When a member purchases wholesale DME or receives specialized diagnostic services, the co-op system generates an itemized receipt.
2. **Medical Code Mapping**: Local open-source software automatically maps the service or equipment to standardized clinical code sets:
   * **CPT (Current Procedural Terminology)** for clinical evaluation and management.
   * **HCPCS (Healthcare Common Procedure Coding System)** Level II codes for DME and medical supplies (e.g., `A4253` for glucose test strips, `E0601` for CPAP devices).
   * **ICD-10-CM** diagnosis codes assigned by the treating physician.
3. **Claim Export (Proposed)**: Any EDI 837P or PDF export would need validation
   against payer submission rules and rendering-provider credentials.

### Plan-Dependent Deductible Treatment
The member uploads the generated superbill directly to their insurer's online portal. The insurer processes the claim:

```text
[ Co-op Member Pays $150 Wholesale for DME ] ──> Insurer Processes Out-of-Network Superbill
                                                               │
                                                               ▼
[ Plan Applies Credit Only if the Plan and Claim Qualify ] ──> Plan-Dependent Deductible Treatment
```

Whether an expense counts toward a deductible depends on the plan terms,
network status, covered-benefit rules, and claim adjudication. Insurer payment
of \$0 before a deductible is met does not guarantee that the purchase will
receive deductible credit. Members and claims processors must verify plan
treatment before relying on the claimed credit.

---

## 4. Catastrophic Protection & Long-Term Wealth Accumulation Mechanics

The following is a scenario illustration, not a demonstrated financial outcome.

### The Household Financial Flywheel

1. **Premiums**: HDHP pricing and premium savings vary by plan, employer, market,
   family size, and subsidy; do not assume the premium difference will fund a retainer.
2. **Care Costs**: Retainer coverage and member costs depend on final service
   terms; the model does not establish that all routine care is covered.
3. **Illustrative Account Projection**: A contribution and return projection
   requires stated timing, fees, tax assumptions, and market risk. It is not a
   guaranteed balance or tax-free outcome.
4. **Proposed Surplus Allocation**: Any member allocation is a draft accounting
   scenario. Subchapter T eligibility and tax treatment remain unresolved.

---

## 5. Legal & Regulatory Safe-Harbor Architecture

To execute this model safely, the cooperative architecture must adhere strictly to federal tax law, state Direct Primary Care safe harbors, and Corporate Practice of Medicine (CPOM) regulations.

### IRS Code § 223 & DPC Compatibility
For tax years beginning in 2026, IRS guidance allows certain direct primary care
service arrangements (DPCSAs) without disqualifying HSA contribution eligibility,
subject to service-definition and monthly fee limits (currently $150 per
individual, or $300 for an arrangement covering more than one individual). These
limits are adjusted annually for inflation for months beginning after December 31, 2026. For calendar year 2027, the monthly fee limits remain $150 per individual or $300 for an arrangement covering more than one individual (per IRS Rev. Proc. 2026-24).

A DPCSA, for HSA purposes, is an arrangement under which an individual is
provided medical care (as defined in IRC § 213(d)) consisting **solely** of
primary care services provided by primary care practitioners (as defined in
§ 1833(x)(2)(A) of the Social Security Act, determined without regard to clause
(ii) thereof), if the **sole compensation** for such care is a fixed periodic
fee. Primary care services do **not** include: (1) procedures that require the
use of general anesthesia, (2) prescription drugs other than vaccines, or (3)
laboratory services not typically administered in an ambulatory primary care
setting.

For HSA **eligibility** (whether the DPCSA disqualifies the individual from
contributing): aggregate monthly fees exceeding $150/$300 disqualify the
individual from HSA contributions while enrolled.

For HSA **reimbursement** (whether the fee can be paid from HSA funds): there
is **no monthly dollar limit** under § 223(d)(2)(C)(v); fees exceeding the
eligibility limit may still be reimbursed tax-free from an HSA as qualified
medical expenses, but the individual remains ineligible to make new HSA
contributions while enrolled.

DPCSA fees do **not** count toward the HDHP annual deductible or out-of-pocket
maximum (IRS Notice 2026-5, Q-16).

Sources: IRS Notice 2026-5; IRS Rev. Proc. 2025-19; IRC § 223(c)(1)(E),
§ 223(d)(2)(C)(v).

* **DPCSA Review**: Confirm that covered services, practitioners, periodic fee,
  and aggregate monthly fees satisfy the applicable DPCSA definition and limits.
* **Separate Transactions**: Non-preventive procedures or specialized DME may
  require separate transactions and plan/IRS verification before HSA use.

**Tax source review date: 2026-12-10. Not tax advice.**

### Corporate Practice of Medicine (CPOM) Legal Partitioning
Where state law prohibits non-physician-owned corporations from practicing medicine, the cooperative operates as a non-clinical **Management Services Organization (MSO)**:

```text
┌─────────────────────────────────────────────────────────────────┐
│              CONSUMER HEALTH CO-OP MSO (NON-CLINICAL)           │
│  - Owns Facilities, Software, Equipment Treasury & Billing App  │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                   (Management Services Agreement)
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│               PRACTITIONER PLLCs (CLINICAL ENTITY)               │
│  - 100% Owned by Licensed Physicians; Manages All Patient Care  │
└─────────────────────────────────────────────────────────────────┘
```

### Standalone Member Reimbursement Covenant Template

Below is a draft addendum for review. It is not a standardized or approved
agreement and requires legal, tax, billing, and plan review before use:

```markdown
# Member Claims Submission & HSA Optimization Covenant Addendum

## 1. Direct Primary Care & Preventative Retainer Status
Member acknowledges that the monthly Cooperative retainer covers routine primary care, preventative diagnostic screening, and nutritional counseling provided by independent Practitioner PLLCs. The Cooperative is a non-clinical Management Services Organization (MSO) and is not an insurance company.

## 2. Health Savings Account (HSA) & Superbill Authorization
1. Member may authorize a future MSO system to prepare itemized claim
   documentation. Codes, provider identifiers, and claim content require
   validation by qualified billing personnel before submission.
2. Member remains solely responsible for submitting generated superbills to their respective High-Deductible Health Plan (HDHP) or commercial insurer for out-of-network deductible credit or indemnity reimbursement.
3. The Cooperative MSO may state direct procurement or benchmark information,
   but makes no guarantee that every fee is equal to procurement cost or that
   the member's plan will recognize the charge for deductible, HSA, or benefit
   purposes.

## 3. IRS Code § 223 Compliance & Tax Responsibility
Member acknowledges that HSA contribution eligibility and qualified medical
expenses are governed by applicable law and individual circumstances. No
representation is made that the retainer, labs, DME, or any other charge is
HSA-qualified; the member should confirm treatment with a qualified tax
professional and the HSA trustee.
```

---

This draft does not establish that the proposed model will reduce insurance
costs, eliminate medical debt, or produce a particular health or financial
outcome.
