# Cross-Model Review

**Date:** 2026-12-04
**Scope:** Repository documentation, legal templates, Elixir code, economic
simulation, CSV outputs, and the North Carolina overlay
**Reviewer/provenance:** GitHub Copilot CLI. Repository files were read directly;
the standalone Elixir file and original repository test suite were checked in the
work session.

GitHub blocked direct page fetching, so the repository was cloned and the
documentation, legal templates, Elixir code, simulation scripts and CSVs, and
NC overlay were reviewed directly. The Elixir application and test suite were
not run during the original review.

This is not legal, actuarial, tax, or financial advice.

## Overall assessment

This is an unusually thorough, well-organized concept repository. Its status
disclaimers are honest. Using one YAML file to drive the Python model, Elixir
engine, and CSV is a good design. The escrow recurrence matches across the
engine, CSV, and a separate reproduction.

The main problem is that the README promises more than the evidence supports:
"complete legal, financial, and technical codebase required to launch." Several
load-bearing claims need work before they survive a skeptical reader, especially
given the review bar established in `CONTRIBUTING.md`.

## Highest-priority issues

### 1. The malpractice structure has a funding gap

A $250,000 per-claim retention applies above a physician's escrow. A new
physician's escrow holds $54,000 after year 1 and reaches $250,000 only in year
5. A $200,000 claim in years 1 to 4 has no funded source: escrow is short,
equity is near zero, and the excess layer has not attached.

- Hospital credentialing and payers usually require insurance meeting set
  limits, and a self-funded escrow may not qualify.
- Tail coverage for departing physicians is not addressed.
- A captive or risk pool may itself constitute regulated insurance activity.
- "Premiums drop dramatically" under arbitration is asserted, not sourced.
- Pre-injury limits of liability may not be enforceable, particularly where
  enterprise liability is waived.
- The claim-shock scenario is a single $150,000 claim, which is below the
  retention and does not stress the model.

### 2. Cash flow and contracts do not match the cited NC statutes

- The NC direct primary care statute is [NC § 58-3-8, enacted as S.L.
  2020-85](https://ncleg.gov/EnactedLegislation/SessionLaws/HTML/2019-2020/SL2020-85.html).
  The overlay cites § 58-1-10 instead.
- The statute defines the agreement as a contract between a primary care
  provider and the patient or family, signed by the provider or provider's agent
  and the patient.
- The draft Member Agreement is with the Cooperative, while dues flow to the
  MSO. This raises DPC, corporate practice of medicine, and fee-splitting
  questions.
- "Satisfies CPOM across all 50 states" is not defensible because CPOM varies
  materially by state.
- Under *King v. Bryant*, the North Carolina Supreme Court held the arbitration
  agreement unenforceable on fiduciary-duty grounds rather than unconscionability.
  A standalone, plain-language agreement and 30-day revocation period are sensible
  drafting guidance, but they do not establish enforceability.

### 3. The operating budget does not close

- Salaries total $1.565 million of the $1.674 million operations bucket,
  leaving $109,000 for facilities, EHR, supplies, lab consumables and CLIA,
  payroll taxes and benefits, legal, audit, and billing.
- The CSV shows $405,000 of "surplus" even though the five allocations already
  sum to 100%.
- `max(..., 0.0)` and the CSV inflation scenario set surplus to zero in years
  6 to 10 when the model should show a deficit.

### 4. Subchapter T claims are overstated

"Double taxation eliminated entirely" is too strong. Dividends tied to outcome
KPIs or service hours are not necessarily patronage dividends. Patronage
distribution generally requires compliant written notices and cash payments,
plus a per-patron ledger. The escrow and reserve deductibility, and the tax
treatment of forgiven scholar debt, need explicit analysis.

### 5. Forfeiture rules conflict

`docs/02-legal-architecture.md` requires a felony conviction. Bylaws Article V
triggers on "criminal act" without conviction. `02` also triggers on fraud or
any bylaw breach. The Elixir fraud trigger sweeps escrow and equity into the
treasury, while the PLLC agreement says victim restitution comes first.

## Smaller inconsistencies

| Issue | Location |
|---|---|
| `floor(324k/65k)` is 4, not 5 | `01`, `04`, unit economics |
| Year-10 retirement equity is $394,800 in `01`, but the recurrence, engine, and CSV give $398,330 | `01`, engine, CSV |
| Supermajority is 7 of 9 plus A and B majorities in `02`, but 6 of 9 in Paper 2 | `02`, Paper 2 |
| Contract forgives 20% of principal per year, but code vests 20% of one year's stipend | `04`, economic engine |
| Trust funds 4 scholar-years per year, while each commitment lasts 5 years | `01`, `04` |
| $15k/month across 150 workers is about $55 per worker per month | `05` Industrial |
| Housing vector lacks debt service or property tax | `05` Housing |
| "Stop-loss" is used for both malpractice excess and catastrophic health coverage | README, Member Agreement |
| Per-1,000-women rates are called a total fertility rate | `08` |

## Code

- Store money as integer cents or `Decimal`, not floats.
- Add a conservation test requiring all outflows to reconcile with revenue.
- The engine has 3 tests. Claims, fraud forfeiture, clawback, deficits, and
  cap-pending-claims behavior are untested.
- `health_corps_balance` accumulates but never funds or retires scholars.
- POST routes for state changes lack auth or a CSRF pipeline.
- AES-256-GCM, ZK proofs, differential privacy, and mTLS are roadmap concepts,
  not implemented features in the current code.
- `believability_score` is used for operational weighting and should be
  reconciled with the "Iron Law of Oligarchy" framing.

## Evidence

The bibliography supports some "why" claims, but it does not substantiate the
model's "will it work" claims. Several sources are weak or misattributed. The
repository cites itself as a source, and the README's no-government-grants claim
is inconsistent with roadmaps that depend on land banks, loan guarantees, and
new legislation.

## Cross-model follow-up

The later standalone Python v2 model is more useful than the original repo
baseline:

- It exposes a $490,522 year-one operating gap.
- It shows negative treasury balances in bottom-up scenarios.
- It correctly exposes unfunded claim-retention amounts and policy-limit gaps.
- It needs explicit sources for its newly added operating-cost assumptions.

The standalone Elixir file compiles, but it does not implement a claim waterfall:
it deducts the full claim only from escrow and ignores equity, policy limits, and
uncovered losses. It also leaves the practitioner dividend unused. The existing
repo test suite passes 70 tests, but the follow-up files add no claim or deficit
coverage.

### Follow-up update (2026-12-07)

The repository Elixir engine now has a modeled claim waterfall covering escrow,
retention equity, excess coverage, and uncovered loss. The implementation adds
explicit cumulative counters and exposes operating deficits. These changes
remain modeling improvements, not evidence of insurance viability or legal
fitness, and specialist review is still required.

## Recommended next steps

1. Generate every modeled number from source parameters or fail CI on drift.
2. Redesign the indemnity layer with counsel or a malpractice insurance specialist.
3. Have NC health-law and co-op counsel clarify contracting and dues collection.
4. Rebuild the operating budget bottom-up and show deficits rather than clamping
   them.
5. Tag claims as sourced, modeled, or assumed, and features as spec, draft, or
   implemented.
6. Add authentication and CSRF protection to state-changing endpoints.
