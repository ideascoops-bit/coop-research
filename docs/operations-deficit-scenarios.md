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

## 5. Assumptions and Limitations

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

## 6. What This Doc Does Not Establish

* No scenario is selected, recommended, or funded.
* No dues change, staffing change, or funding source has been approved.
* The $490,522 gap is a modeled output of unverified assumptions, not a
  confirmed financial shortfall.
* All cost, revenue, and staffing inputs require market benchmarking and
  budget validation before reliance.

---

## 7. Review Tracking

F-003 checklist items (todo.md): **Open** — "validate assumptions and decide
how to fund the gap." This doc presents illustrative scenarios only; no
funding decision has been made. External operations, finance, and membership
review is required before any scenario can be advanced.
