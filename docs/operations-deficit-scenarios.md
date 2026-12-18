# Operations Deficit Scenarios — Modeled Review Draft

**Status:** Draft — for review only. No scenario is selected or funded.
**F-003 checklist item:** Open pending validation of assumptions and a funding decision.
**Source:** `economics/open-health-coop-v2.py`, `economics/open-health-coop.yaml`,
`economics/coop_model_v2_results.csv`, `docs/assumptions.md` (A-003, A-004, A-008, A-014).

---

## 1. The Modeled Deficit

### Year-1 gap: $490,522

The bottom-up year-1 operating cost is $2,164,522, while the operations
allocation bucket (62% of $2,700,000 gross revenue) is $1,674,000. The
difference — $490,522 — is the year-1 operations gap. It is absorbed by the
treasury, which goes negative in year 1 (balance: −$4,522 after all
allocations) and remains negative through year 10 (balance: −$51,845) in the
baseline scenario.

### Assumptions driving the gap

| Component | Year-1 value | Source / status |
|---|---|---|
| Gross revenue (1,000 families × $225/mo × 12) | $2,700,000 | Modeled (A-001, A-002) |
| Operations allocation bucket (62% of revenue) | $1,674,000 | Modeled allocation (A-003) |
| Bottom-up operating cost | $2,164,522 | Modeled from staffing + overhead (A-008, A-014) |
| **Gap: bottom-up cost minus bucket** | **$490,522** | Derived |

Bottom-up cost build-up (year 1):

| Line item | Amount | Basis |
|---|---|---|
| Physician compensation (4 × $260,000) | $1,040,000 | Staffing baseline |
| Nutritionists (2 × $95,000) | $190,000 | Staffing baseline |
| Researcher (1 × $110,000) | $110,000 | Staffing baseline |
| Nurses/care coordinators (3 × $75,000) | $225,000 | Staffing baseline |
| Payroll tax (7.65% of salaries) | $119,723 | Operating assumptions |
| Benefits (12% of salaries) | $187,800 | Operating assumptions |
| Facility & admin | $109,000 | Operating assumptions |
| EHR | $48,000 | Operating assumptions |
| Supplies & lab | $90,000 | Operating assumptions |
| Legal & audit | $45,000 | Operating assumptions |
| **Total bottom-up ops cost** | **$2,164,522** | Sum of above |

None of these inputs has been benchmarked against market data or validated
against a negotiated budget. A-008 (staffing scenario) and A-014 (bottom-up
operating cost) are both marked "modeled" and require operations review.

---

## 2. Illustrative Response Scenarios

Each scenario below is a single-parameter change to the baseline model. None
represents a selected or funded approach. All are illustrative for review.

### Scenario A — Baseline (no change)

| Metric | Year 1 | Year 5 | Year 10 |
|---|---|---|---|
| Revenue | $2,700,000 | $3,038,874 | $3,522,888 |
| Bottom-up ops cost | $2,164,522 | $2,436,189 | $2,824,211 |
| Gap vs. 62% bucket | −$490,522 | −$552,087 | −$640,021 |
| Treasury balance | −$4,522 | −$24,011 | −$51,845 |

Result: Treasury runs negative every year. The budget does not close.

### Scenario B — Dues increased to $275/month (+22%)

| Metric | Year 1 | Year 5 | Year 10 |
|---|---|---|---|
| Revenue | $3,300,000 | $3,714,179 | $4,305,752 |
| Bottom-up ops cost | $2,164,522 | $2,436,189 | $2,824,211 |
| Gap vs. 62% bucket | −$118,522 | −$133,398 | −$154,645 |
| Treasury balance | $475,478 | $2,728,234 | $6,482,085 |

Result: Treasury turns positive in year 1 and grows. Member burden increases
from $225 to $275/month ($2,700 → $3,300/year per family), which may affect
affordability, access, and member retention.

### Scenario C — Dues increased to $250/month (+11%)

| Metric | Year 1 | Year 5 | Year 10 |
|---|---|---|---|
| Revenue | $3,000,000 | $3,376,526 | $3,914,320 |
| Bottom-up ops cost | $2,164,522 | $2,436,189 | $2,824,211 |
| Gap vs. 62% bucket | −$304,522 | −$342,743 | −$397,333 |
| Treasury balance | $235,478 | $1,351,142 | $3,210,215 |

Result: Treasury turns positive in year 1. Member burden increases from $225
to $250/month ($2,700 → $3,000/year per family).

### Scenario D — Staffing reduced to 3 physicians (−25%)

| Metric | Year 1 | Year 5 | Year 10 |
|---|---|---|---|
| Revenue | $2,700,000 | $3,038,874 | $3,522,888 |
| Bottom-up ops cost | $1,853,432 | $2,086,055 | $2,418,309 |
| Gap vs. 62% bucket | −$179,432 | −$201,953 | −$234,119 |
| Treasury balance | $306,568 | $1,759,048 | $4,179,371 |

Result: Treasury turns positive in year 1. However, reducing physicians from 4
to 3 cuts primary care capacity by 25%, which may lengthen patient panels,
increase wait times, and reduce revenue-generating visits — a feedback effect
not captured in this static model.

### Scenario E — Additional funding source: $150,000/year

| Metric | Year 1 | Year 5 | Year 10 |
|---|---|---|---|
| Revenue | $2,700,000 | $3,038,874 | $3,522,888 |
| Additional funding | $150,000 | $150,000 | $150,000 |
| Bottom-up ops cost | $2,164,522 | $2,436,189 | $2,824,211 |
| Gap vs. 62% bucket | −$490,522 | −$552,087 | −$640,021 |
| Treasury balance | $145,478 | $786,499 | $1,739,262 |

Result: Treasury turns positive in year 1. However, the funding source is
unidentified and uncertain. Grants, philanthropy, or other external funding
may come with restrictions, reporting requirements, or time limits not modeled
here.

---

## 3. Cross-Scenario Comparison (Year 1)

| Scenario | Revenue | Ops cost | Remainder to treasury | Year-1 treasury | Primary tradeoff |
|---|---|---|---|---|---|
| Baseline ($225, 4 MDs) | $2,700,000 | $2,164,522 | −$4,522 | −$4,522 | Budget does not close |
| Dues $275/mo | $3,300,000 | $2,164,522 | $475,478 | $475,478 | Higher member burden |
| Dues $250/mo | $3,000,000 | $2,164,522 | $235,478 | $235,478 | Moderate member burden |
| 3 physicians | $2,700,000 | $1,853,432 | $306,568 | $306,568 | 25% fewer providers |
| $150k/yr funding | $2,700,000 | $2,164,522 | $145,478 | $145,478 | Unidentified source |

---

## 4. Effect on Other Allocations

All scenarios hold the allocation percentages fixed (62% ops, 14% treasury,
12% education, 8% indemnity, 4% excess). Because bottom-up ops cost does not
scale with revenue, scenarios with higher revenue (dues increase, additional
funding) produce a larger absolute surplus after all allocations, which flows
to treasury. Scenarios with lower cost (3 physicians) produce a smaller ops
draw, also increasing treasury surplus.

In all scenarios, education funding (12% of revenue) and indemnity deposits
(8% of revenue) scale with revenue. The scholar intake remains deferred in all
scenarios because `award_duration_years` is unresolved (A-016). No scenario
changes this.

---

## 5. Cost Assumption Benchmark Review

Each line item in the year-one bottom-up operating budget was compared against
credible, current public sources. No model values were changed as a result of
this review; the comparison is for validation only.

| Line item | Model value | External benchmark | Source | Confidence | Comparability limits |
|---|---|---|---|---|---|
| Physician compensation | $260,000/MD | MGMA 2025 median primary care: $329,543 (no direct link available — mark for follow-up); AMGA 2025 median primary care: $329,780 (https://amga.org/about-amga/newsroom/press-releases/2025/june/new-amga-survey-notes-significant-gains-in-physician-compensation); family medicine median ~$244,000 (no direct link available — mark for follow-up) | MGMA 2026 Provider Compensation & Productivity Data Report; AMGA 2025 Survey | Low | MGMA/AMGA medians span all primary care specialties and practice types; model value is ~21% below MGMA/AMGA primary care medians but ~6.6% ABOVE family medicine median ($244,000) |
| Nutritionist compensation | $95,000/nutritionist | BLS OEWS May 2025 median dietitians/nutritionists: $76,400; ambulatory healthcare services: $78,230 (https://www.bls.gov/ooh/healthcare/dietitians-and-nutritionists.htm) | BLS OEWS, May 2025 | Medium | BLS combines dietitians and nutritionists; clinical nutritionist role in a DPC setting may command a premium over the blended median |
| Researcher compensation | $110,000/researcher | BLS OEWS May 2025 median social science research assistants: $61,990 (https://data.bls.gov/oesprofile/?areas=INDUSTRY%2CSTATE%2CMSA&major_group=190000&measure=01&occupation=194061&year=2025) | BLS OEWS, May 2025 | Low | BLS figure is for research assistants, not clinical outcomes researchers; model role is senior and requires separate benchmark |
| RN/care coordinator compensation | $75,000/nurse | BLS OEWS May 2025 median RN: $97,550; ambulatory healthcare services: $91,230 (https://www.bls.gov/ooh/healthcare/registered-nurses.htm; https://data.bls.gov/oesprofile/?areas=INDUSTRY%2CSTATE%2CMSA&major_group=290000&measure=13&occupation=291141&year=2025) | BLS OEWS, May 2025 | Low | Model value ~23% below BLS RN median; likely understated for RN roles |
| Employer payroll tax rate | 7.65% nominal | Employer FICA: 6.2% Social Security + 1.45% Medicare | IRS Publication 15 (https://www.irs.gov/publications/p15); SSA wage base (https://www.ssa.gov/oact/COLA/cbb.html) | assumed | Model year 2025. Social Security applies only up to 2025 wage base of $176,100; Medicare applies to all wages. For a $260,000 physician salary, effective rate is ~5.65% ($10,918.20 SS + $3,770.00 Medicare = $14,688.20), not 7.65%. Flat 7.65% overstates payroll tax by ~$5,201.80 per physician per year |
| Benefits rate | 12% of wages | BLS Employer Costs for Employee Compensation (ECEC) reports benefits as ~25-40% of TOTAL compensation (https://www.bls.gov/ecec/), which includes legally required benefits (FICA, workers' comp, unemployment) that the model counts separately in payroll tax | BLS ECEC; Justworks, Valor Payroll | Low | Model's 12% is of wages only; BLS figure is of total compensation and includes legally required benefits counted separately in the model. Different denominators — not directly comparable without reconciliation |
| Facility & admin cost | $109,000/yr | CBRE 2026 medical office asking rent: $25.40/SF nationally; 2,000 SF clinic ≈ $50,800/yr rent before CAM, utilities, insurance (no direct link available — mark for follow-up) | CBRE via KeyBank/Lorel Road, 2026 | Low | Model combines facility + admin; rent-only benchmark excludes CAM, utilities, janitorial, insurance |
| EHR cost | $48,000/yr | EHR subscription $100-600/provider/month; 4 providers ≈ $4,800-28,800/yr (https://emrfinder.com/blog/emr-software-prices-in-2025/; https://riveraxe.com/ehr-software-cost-for-small-healthcare/; https://www.hipaajournal.com/how-much-does-emr-small-practice-cost/) | EMRFinder, RiverAxe, HIPAA Journal, EMR Guides, 2025-2026 | Medium | Model value plausible but excludes per-admin-user fees, implementation, training, data migration |
| Supplies & lab cost | $90,000/yr | MGMA: clinical supplies $3-8/patient visit; XS Supply 2026 primary care: $6,625/month ($79,500/yr) (no direct link available — mark for follow-up) | Numetix/MGMA benchmarks; XS Supply clinic study, 2026 | Low | Model value plausible but requires patient-visit volume validation |
| Legal & audit cost | $45,000/yr | Healthcare attorney $375-450/hour; CPA $500-3,000/yr tax return; HIPAA compliance audit $5,000-25,000 (no direct link available — mark for follow-up) | Colorado healthcare attorney survey (2025); ComplyAssistant HIPAA cost guide (2025); DPC Startup Kit | Low | Model value may be low for cooperative governance complexity; excludes HIPAA audit remediation |

### Assumptions needing revision or more data

**High priority (confidence: low):**
- **A-026 RN/care coordinator compensation ($75,000):** Below BLS RN median ($97,550) by ~23%. Requires benchmark for care coordinator role in DPC/ambulatory setting.
- **A-025 Researcher compensation ($110,000):** ~78% above BLS social science research assistant median ($61,990). Clinical outcomes researcher is a senior role; requires separate benchmark.
- **A-028 Benefits rate (12%):** Below BLS ECEC range (25-40% of TOTAL compensation). BLS includes legally required benefits that the model counts separately in payroll tax; model's 12% is of wages only. Different denominators — not directly comparable without reconciliation. Requires benefits benchmark.
- **A-023 Physician compensation ($260,000):** Below MGMA/AMGA primary care medians (~$329,500) by ~21%. ~6.6% ABOVE family medicine median (~$244,000). Requires staffing benchmark for DPC-specific physician compensation.

**Medium priority (confidence: medium):**
- **A-029 Facility & admin cost ($109,000):** Rent-only benchmark for 2,000 SF clinic is ~$50,800/yr; model combines facility + admin. Requires local market quote for CAM, utilities, janitorial, insurance, and admin overhead.

**Low priority (confidence: high or medium):**
- **A-027 Payroll tax rate (7.65%):** Model year 2025. Nominal rate but Social Security applies only up to 2025 wage base of $176,100; Medicare applies to all wages. For a $260,000 physician salary, effective rate is ~5.65%, not 7.65%. Source lacks direct citation — mark for follow-up. Excludes FUTA, SUTA, workers' comp.
- **A-024 Nutritionist compensation ($95,000):** ~24% above BLS median but plausible for clinical nutritionist role.
- **A-030 EHR cost ($48,000):** Plausible for 4 providers but requires vendor quote including admin-user fees.

**Additional items flagged for follow-up (no direct source citation available):**
- **A-031 Supplies & lab cost ($90,000):** Source lacks direct citation — mark for follow-up. Requires patient-visit volume validation against MGMA $3-8/patient visit benchmark.
- **A-032 Legal & audit cost ($45,000):** Source lacks direct citation — mark for follow-up. May be low for cooperative governance complexity; requires CPA/attorney quote.

### What this review does not establish

* No model value has been changed as a result of this benchmark review.
* All benchmark figures are national medians and may not reflect local (North Carolina) market conditions.
* Benefits data excludes health insurance, retirement match, and PTO value, which would push the effective rate above 12%.
* No funding scenario is selected or recommended.

---

## 6. Sensitivity Analysis: Operating-Cost Assumptions

The table below shows sensitivity scenarios for four assumption categories with the widest uncertainty ranges. Each scenario varies one assumption from the baseline while holding all others constant. Baseline model values are **unchanged**; sensitivity values are illustrative only and require field validation before reliance.

**Baseline (for reference):** Year-1 ops gap = -$490,522; Year-10 treasury balance = -$51,845.

| Scenario | Year-1 Ops Gap | Year-10 Treasury Balance | Primary Driver | Source / Confidence |
|---|---|---|---|---|
| Baseline: Physician $260K/MD | -$490,522 | -$51,845 | — | Modeled |
| Physician comp low: $244K/MD (family medicine median) | -$413,946 | $982,290 | -$16K/MD | MGMA/AMGA; PSD (family medicine) |
| Physician comp high: $330K/MD (MGMA primary care median) | -$825,542 | -$3,892,474 | +$70K/MD | MGMA 2026 Provider Comp Report |
| RN comp high: $97,550/RN (BLS median RN) | -$571,466 | -$979,769 | +$22,550/RN × 3 | BLS OEWS May 2025 |
| Benefits rate medium: 25% of wages | -$693,972 | -$2,384,172 | +13 pts of wages | Illustrative stress case |
| Benefits rate high: 40% of wages | -$928,722 | -$5,075,317 | +28 pts of wages | Illustrative stress case |
| Payroll tax 9.65% of wages (flat stress case) | -$521,822 | -$410,665 | +~2 pts of wages | Assumed flat rate; actual payroll taxes vary with wage base and state SUTA |

**Key observations:**

* **Physician compensation is the most sensitive driver.** Moving from $260K to $330K/MD (+$280K total) deepens the year-1 gap by $335K and swings year-10 treasury from -$52K to -$3.9M.
* **Benefits rate has the largest absolute impact.** Moving from 12% to 40% of wages adds $282K to year-1 costs and swings year-10 treasury from -$52K to -$5.1M. These are illustrative stress cases: BLS reports benefits as a share of *total compensation* (including legally required items counted separately in payroll tax), while the model's rate is applied to *wages only*. The two bases are not directly comparable without reconciliation.
* **RN compensation** has a smaller absolute impact because there are only 3 RNs, but moving to BLS median still deepens the year-1 gap by $81K.
* **Payroll tax** (9.65% as an assumed stress rate) adds ~$31K/year relative to the baseline 7.65% FICA rate. This rate is illustrative only: it applies a flat 9.65% to all wages, whereas actual FICA Social Security (6.2%) applies only up to the 2025 wage base of $176,100 per employee, Medicare applies to all wages at 1.45%, and state unemployment (SUTA) rates vary by state. Actual payroll tax calculations would compute FICA, FUTA, and SUTA separately per employee.

**Weak or missing data:**

* Physician compensation: MGMA/AMGA medians span all primary care specialties; DPC-specific compensation may differ. Family medicine median ($244K) is the closest specialty match but still requires DPC-specific validation.
* RN compensation: BLS median ($97,550) is for all RNs, not specifically care coordinators in DPC settings. Actual DPC care coordinator pay may be lower.
* Benefits rate: BLS ECEC reports benefits as a share of *total compensation* (which includes legally required benefits counted separately in the model's payroll tax line). The model applies 12% of *wages only*. These are different bases and cannot be compared directly without reconciling benefit structure details. The 25% and 40% sensitivity cases are illustrative stress values, not BLS-derived bounds.
* Payroll tax: The 7.65% FICA rate is statutory, but the effective rate for a $260K physician is ~5.65% due to the Social Security wage base cap. A 9.65% rate is used as an illustrative stress case only — actual payroll taxes vary with employee wage bases and state SUTA rates.

**All sensitivity cases are illustrative.** No scenario is selected, recommended, or funded.

---

## 7. Assumptions and Limitations

- All scenarios use bottom-up ops cost (not the 62% allocation bucket) for
  year-1 cost, with 3% annual cost inflation thereafter.
- All scenarios use 3% annual dues growth except where noted.
- No malpractice claims are modeled in these deficit scenarios.
- No excess policy is bound (`excess_policy_bound = false`); the 4% excess
  allocation accumulates in a designated excess reserve rather than being paid
  as premium.
- Tail reserve is not funded (`tail_reserve_funded = false`).
- The model does not capture feedback effects: higher dues may reduce member
  retention; fewer physicians may reduce visit volume and revenue; external
  funding may not recur annually.
- A-003 (62% ops allocation) and A-014 (bottom-up operating cost) are both
  marked "modeled" and require operations and finance review.

---

## 8. What This Doc Does Not Establish

* No scenario is selected, recommended, or funded.
* No dues change, staffing change, or funding source has been approved.
* The $490,522 gap is a modeled output of unverified assumptions, not a
  confirmed financial shortfall.
* All cost, revenue, and staffing inputs require market benchmarking and
  budget validation before reliance.

---

## 9. Review Tracking

F-003 checklist items (todo.md): **Open** — "validate assumptions and decide
how to fund the gap." This doc presents illustrative scenarios only; no
funding decision has been made. External operations, finance, and membership
review is required before any scenario can be advanced.
