# Feedback Remediation Checklist

Use this list as the working queue. Update it as changes land; use
`feedback/findings.md` for finding status. `Phase 1` items are the current
priority because they affect whether the concept is viable.

## Phase 0 — Tracking and claims

- [x] Create a remediation plan and actionable checklist.
- [x] Replace launch-ready claims with explicit Spec / Draft / Modeled /
      Implemented status definitions in top-level documentation and qualify the
      launch-readiness claim in both READMEs.
- [x] Add source-quality metadata consistently to bibliography entries and
      remove the repository self-citation. (All 23 citation-index entries now
      have a quality label; the labels themselves may still need source review.)
- [ ] Add issue links to the findings tracker when corresponding issues exist.

## Phase 1 — Launch-critical design

- [ ] **F-001:** Resolve malpractice funding for early years, retention,
      policy attachment, tail coverage, and uncovered losses. (Elixir now models
      a claim waterfall and exposes the funding gaps; the design itself remains
      unresolved.)
- [ ] **F-001:** Ask malpractice/captive specialist to review the proposed risk
      structure; record unresolved assumptions.
- [ ] **F-002:** Map the patient-provider contract, MSO role, and dues collection
      flow; compare alternatives in a decision record.
- [ ] **F-002:** Prepare North Carolina health-law questions and obtain counsel
      review of the contract/fee flow.
- [x] **F-003:** Build bottom-up operating costs and show deficits without
      clamping or labeling them as surplus. (V2 shows a modeled $490,522
      year-one shortfall against the 62% operations allocation.)
- [x] **F-003:** Reconcile allocations, operating costs, and cash balances to
      revenue in the scenario model. (The budget still does not close; validate
      assumptions and decide how to fund the gap.)

## Phase 2 — Model and document consistency

- [x] Create `docs/assumptions.md` with value, units, source, confidence, owner,
      and affected model outputs.
- [x] Make the V2 model read its numeric assumptions from YAML.
- [ ] Mirror source, confidence, and owner metadata for assumptions in YAML.
- [x] Label the original allocation-only Python script as legacy and preserve
      its historical CSV under an explicit repo-as-written name.
- [x] Correct the $324k / $65k annual capacity from five to four scholar-years
      in the core documents and simulator copy.
- [ ] Model how many overlapping five-year commitments the annual funding can
      sustain and identify the continuing funding source.
- [ ] Reconcile year-10 retirement equity to the model output ($398,330 per the
      review) or regenerate the model and correct all dependent figures. (The
      economic-engine prose now matches the review; model consistency remains.)
- [x] Choose one supermajority rule and reconcile governance documents.
- [ ] Define one forfeiture procedure requiring a finding after a hearing;
      specify restitution-first handling and apply it consistently in bylaws,
      agreements, papers, YAML, and code. (Language is aligned; implementation
      still needs to verify the finding and expose any restitution shortfall.)
- [ ] Correct scholar vesting to 20% of principal per completed service year;
      align clawback and code behavior.
- [ ] Audit sector unit economics and label incomplete cases illustrative.
- [x] Remove the unsupported 4.3% to 2.5% student-debt claim pending a verified
      primary source.
- [ ] Correct the fertility-rate terminology in `docs/08-cooperative-family-infrastructure.md`.
- [ ] Clarify the difference between malpractice excess coverage and health
      catastrophic coverage wherever “stop-loss” is used.

## Phase 3 — Implementation and evidence

- [ ] Use integer cents or decimal arithmetic for money in the economic engine.
- [x] Implement modeled claim waterfall accounting for escrow, retention,
      excess coverage, and uncovered amounts in the Elixir engine. (Coverage and
      funding assumptions remain unvalidated.)
- [ ] Add tests for claims, deficits, restitution, clawback, scholar vesting, and
      conservation; cover cap-pending-claims behavior. (Claims, deficit, and
      restitution examples are present; clawback, conservation, and pending
      claim coverage remain.)
- [ ] Add CI for Elixir checks, model generation, and documented-number drift.
- [x] Add `SECURITY.md` describing non-production status, patient-data limits,
      unauthenticated state-changing endpoints, and snapshot exposure.
- [ ] Add authentication and CSRF protections before describing state-changing
      routes as production-safe.
- [ ] Separate implemented capabilities from architecture proposals, including
      encryption, ZK proofs, differential privacy, and mTLS.

## Phase 4 — Counsel, risks, and housekeeping

- [x] Add the culinary and artisan MSO draft to both README indexes and qualify
      its cross-jurisdiction food-safety and Subchapter T claims.
- [ ] Validate culinary MSO food licensing, seller-of-record, tax treatment,
      cost assumptions, and member contract with jurisdiction-specific counsel
      and regulators.

- [x] Add `docs/questions-for-counsel.md` for health-law, cooperative-tax, and
      malpractice/captive specialists.
- [x] Add `docs/risk-register.md` with likelihood, impact, mitigation, owner,
      and status; include the highest-priority findings.
- [x] Add `docs/decisions/0001-who-contracts-with-patients.md` comparing patient
      contracting options.
- [ ] Replace `coop_network/README.md` boilerplate with setup instructions and
      the Elixir version required by `mix.exs`.
- [ ] Review PDF, PPTX, and audio asset sizes; decide on Git LFS or release
      assets if they materially affect clone size.
- [ ] Record provenance and executed checks for each future review.
