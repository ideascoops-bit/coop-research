# Assumptions Registry

This registry identifies modeled values that require review. A value is not
validated because it appears in code or a generated CSV.

| ID | Assumption | Value | Unit | Confidence | Owner | Evidence / review |
|---|---|---:|---|---|---|---|
| A-001 | Member families | 1,000 | families | modeled | membership model | launch-size scenario |
| A-002 | Monthly dues | $225 | per family/month | assumed | health operations | benchmark against published DPC operators |
| A-003 | Clinical and operations allocation | 62% | of revenue | modeled | finance | annual bottom-up operating budget required |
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
| A-014 | Bottom-up operating cost | $2,164,522 | year 1 | modeled | operations | assumptions include payroll tax, benefits, facility, EHR, lab, and legal |
| A-015 | Initial Health Corps intake cap | 4 | scholars/year | assumed/draft | education | $324k annual trust allocation; full five-year reserve not reached in modeled scenarios |
| A-016 | Full-commitment funding reserve | $1,300,000 | 4 scholars x 5 years x $65k | modeled/draft | education | policy defers intake; it is not a validated funding source |

Any change to this registry requires matching updates to YAML, Python, Elixir,
prose, and generated CSV or HTML outputs.
