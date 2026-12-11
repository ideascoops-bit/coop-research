# Draft HSA & High-Deductible Health Plan Model for Cooperative Care

> **Status: Draft / unverified.** HSA eligibility, qualified medical expenses,
> DPC/DPCSA fee limits, HDHP network terms, and insurer deductible credit vary
> by plan and change over time. Do not rely on this draft until a tax professional
> and the member's plan/insurer confirm the applicable terms.

This draft explores a possible pairing of a qualifying HDHP with a community-owned Direct Primary Care cooperative and Management Services Organization (MSO). It does not establish that a specific plan is catastrophic-only coverage or that co-op services lower costs.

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
  employer rules, and state tax treatment.
* **Growth**: HSA investment earnings and gains may receive tax treatment
  different from the HSA's cash balance; consult current IRS guidance.
* **Withdrawals**: Withdrawals for qualified medical expenses may be tax-free,
  subject to current eligibility rules. DPC and DPCSA fee treatment must be
  verified rather than assumed for every retainer.

HSA balances generally remain in the account from year to year. Account fees,
investment choices, eligibility, and distribution rules still apply.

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
For tax years beginning in 2026, IRS guidance allows certain DPC service
arrangements without disqualifying HSA contribution eligibility, subject to
service-definition and monthly fee limits (currently $150 per individual, or
$300 for an arrangement covering more than one individual). Exceeding the limit
may still allow HSA reimbursement of the fee while disqualifying HSA
contributions during enrollment. These rules do not make every co-op retainer
qualifying: the arrangement must meet the applicable primary-care definition,
and the services and fees must be reviewed. See [IRS Notice 2026-5](https://www.irs.gov/pub/irs-drop/n-26-05.pdf)
and the [IRS summary of 2026 HSA changes](https://www.irs.gov/newsroom/treasury-irs-provide-guidance-on-new-tax-benefits-for-health-savings-account-participants-under-the-one-big-beautiful-bill).

* **DPCSA Review**: Confirm that covered services, practitioners, periodic fee,
  and aggregate monthly fees satisfy the applicable DPCSA definition and limits.
* **Separate Transactions**: Non-preventive procedures or specialized DME may
  require separate transactions and plan/IRS verification before HSA use.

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
