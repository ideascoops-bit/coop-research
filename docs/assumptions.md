# Assumptions Registry

This registry identifies modeled values that require review. A value is not
validated because it appears in code or a generated CSV.

| ID | Assumption | Value | Unit | Confidence | Owner | Evidence / review |
|---|---|---:|---|---|---|---|
| A-001 | Member families | 1,000 | families | modeled | membership model | launch-size scenario |
| A-002 | Monthly dues | $225 | per family/month | assumed | health operations | benchmark against published DPC operators |
| A-003 | Clinical and operations allocation | 62% | of revenue | modeled | finance | annual bottom-up operating budget required; deficit response scenarios in docs/operations-deficit-scenarios.md |
| A-004 | Treasury allocation | 14% | of revenue | modeled | finance | operating and reserve reconciliation required |
| A-005 | Health Corps allocation | 12% | of revenue | modeled | education | cohort funding and tax treatment unresolved |
| A-006 | Physician indemnity allocation | 8% | of revenue | modeled | risk | early-year claim funding unresolved |
| A-007 | Excess coverage allocation | 4% | of revenue | modeled | risk | carrier or captive specialist review required |
| A-008 | Physician count | 4 | physicians | modeled | operations | staffing and panel-size benchmark required |
| A-009 | Per-physician indemnity cap | $250,000 | USD | assumed | risk | not validated against insurance or state law |
| A-010 | Excess-policy limit | $2,000,000 | per claim | assumed | risk | confirm total limit and attachment point |
| A-011 | Annual reserve yield | 4% | annual | assumed | finance | stress and net-of-fee yield needed |
| A-012 | Annual Health Corps stipend | $65,000 | per scholar | modeled | education | tax and disbursement structure unresolved |
| A-013 | Health Corps service commitment | 5 | years | modeled | governance | vesting and clawback counsel review required |
| A-014 | Bottom-up operating cost | $2,164,522 | year 1 | modeled | operations | assumptions include payroll tax, benefits, facility, EHR, lab, and legal; deficit response scenarios in docs/operations-deficit-scenarios.md |
| A-015 | Initial Health Corps intake cap | 4 | scholars/year | assumed/draft | education | $324k annual trust allocation; intake remains deferred while award duration is unresolved |
| A-016 | Illustrative full-commitment reserve benchmark | $1,300,000 | 4 scholars x 5 assumed years x $65k | modeled/draft | education | illustrative arithmetic only; award duration is unresolved, so this is not a validated scholarship liability or funding source |
| A-017 | Per-claim retention | $250,000 | USD per claim | assumed | risk | not validated against insurance market or state law; broker, actuarial, legal review required |
| A-018 | Excess per-claim limit | $2,000,000 | USD per claim | assumed | risk | confirm total limit and attachment point with carrier; broker, actuarial review required |
| A-019 | Annual aggregate excess limit | $5,000,000 | USD per policy year | assumed | risk | requires actuarial validation; actuarial review required |
| A-020 | Excess policy bound | false | boolean | established | risk | no policy is bound; excess-layer losses are uncovered unless a policy is obtained; broker, legal review required |
| A-021 | Tail coverage cost | 150% | of modeled excess allocation (illustrative; not a quoted premium) | assumed | risk | requires broker quote; broker review required |
| A-022 | Treasury advance recovery | true | boolean | modeled | risk | treasury advances for retention gaps repaid from future indemnity deposits before post-cap overflow; legal review required |
| A-023 | Physician annual compensation | $260,000 | USD per physician | assumed | operations | MGMA 2025 median primary care: $329,543 (source: MGMA 2026 Provider Compensation & Productivity Data Report, no direct link available — mark for follow-up); AMGA 2025 median primary care: $329,780 (https://amga.org/about-amga/newsroom/press-releases/2025/june/new-amga-survey-notes-significant-gains-in-physician-compensation); family medicine median ~$244,000 (source: PSD Connect, no direct link available — mark for follow-up). Model value below MGMA/AMGA primary care medians (~21% below); ~6.6% ABOVE family medicine median ($244,000); requires staffing benchmark |
| A-024 | Nutritionist annual compensation | $95,000 | USD per nutritionist | assumed | operations | BLS OEWS May 2025 median dietitians/nutritionists: $76,400; ambulatory healthcare services: $78,230 (https://www.bls.gov/ooh/healthcare/dietitians-and-nutritionists.htm). Model value ~24% above BLS median; plausible for clinical nutritionist role but requires benchmark |
| A-025 | Researcher annual compensation | $110,000 | USD per researcher | assumed | operations | BLS OEWS May 2025 median social science research assistants: $61,990 (https://data.bls.gov/oesprofile/?areas=INDUSTRY%2CSTATE%2CMSA&major_group=190000&measure=01&occupation=194061&year=2025). Model value ~78% above research assistant median; clinical outcomes researcher is a senior role requiring separate benchmark |
| A-026 | RN/care coordinator annual compensation | $75,000 | USD per nurse | assumed | operations | BLS OEWS May 2025 median RN: $97,550; ambulatory healthcare services: $91,230 (https://www.bls.gov/ooh/healthcare/registered-nurses.htm; https://data.bls.gov/oesprofile/?areas=INDUSTRY%2CSTATE%2CMSA&major_group=290000&measure=13&occupation=291141&year=2025). Model value ~23% below BLS RN median; likely understated for RN roles |
| A-027 | Employer payroll tax rate | 7.65% nominal | percent of wages | assumed | operations | Model year 2025. Nominal employer FICA: 6.2% Social Security + 1.45% Medicare. BUT Social Security applies only up to 2025 wage base of $176,100 (https://www.ssa.gov/oact/COLA/cbb.html); Medicare applies to all wages (https://www.irs.gov/publications/p15). For a $260,000 physician salary, effective rate is ~5.65% ($10,918.20 SS + $3,770.00 Medicare = $14,688.20), not 7.65%. Requires wage-base-adjusted calculation |
| A-028 | Benefits rate | 12% of wages | percent of wages | assumed | operations | BLS Employer Costs for Employee Compensation (ECEC) reports benefits as ~25-40% of TOTAL compensation (https://www.bls.gov/ecec/), which includes legally required benefits (FICA, workers' comp, unemployment) that the model counts separately in payroll tax. Model's 12% is of wages only and excludes health insurance, retirement match, and PTO value. Different denominators — not directly comparable without reconciliation |
| A-029 | Facility & admin cost | $109,000 | USD per year | assumed | operations | CBRE 2026 medical office asking rent: $25.40/SF nationally; 2,000 SF clinic ≈ $50,800/yr rent before CAM, utilities, insurance (no direct link available — mark for follow-up). Model value may be low for facility + admin combined; requires local market quote |
| A-030 | EHR cost | $48,000 | USD per year | assumed | operations | EHR subscription $100-600/provider/month; 4 providers + staff ≈ $4,800-28,800/yr before admin users (https://emrfinder.com/blog/emr-software-prices-in-2025/; https://riveraxe.com/ehr-software-cost-for-small-healthcare/; https://www.hipaajournal.com/how-much-does-emr-small-practice-cost/). Model value plausible but requires vendor quote |
| A-031 | Supplies & lab cost | $90,000 | USD per year | assumed | operations | MGMA: clinical supplies $3-8/patient visit; XS Supply 2026: primary care $6,625/month ($79,500/yr) (no direct link available — mark for follow-up). Model value plausible but requires volume-based validation |
| A-032 | Legal & audit cost | $45,000 | USD per year | assumed | operations | Healthcare attorney $375-450/hour; CPA $500-3,000/yr tax return; HIPAA audit $5,000-25,000 (no direct link available — mark for follow-up). Model value plausible but may be low for cooperative governance complexity |

Any change to this registry requires matching updates to YAML, Python, Elixir,
prose, and generated CSV or HTML outputs.
