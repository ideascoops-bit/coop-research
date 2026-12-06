# Feedback Remediation Plan

This plan tracks the work raised in `feedback/`. Findings remain open until the
underlying change is complete and its evidence is recorded in
`feedback/findings.md`. Legal, actuarial, tax, and financial questions are
research and drafting tasks; they are not resolved by editing language alone.

## Work sequence

### Phase 0 — Establish tracking and claims discipline

- Maintain this plan and the actionable checklist in `todo.md`.
- Use the feedback finding IDs to connect changes to the reviews.
- Label material as **Spec**, **Draft**, **Modeled**, or **Implemented** and
  distinguish sourced facts from assumptions.
- Record decisions and source provenance; do not mark findings fixed solely
  because wording changed.

### Phase 1 — Resolve launch-critical design questions

- **F-001 Malpractice funding:** model claim timing, retention, policy attachment,
  tail coverage, and uncovered losses; develop a counsel/actuary-reviewed risk
  structure before presenting the pool as launch-ready.
- **F-002 North Carolina contracting:** correct statutory descriptions and map
  who contracts with patients, provides care, and collects fees; prepare the
  alternatives and questions for North Carolina health-law counsel.
- **F-003 Operating budget:** build bottom-up recurring costs, reconcile every
  allocation to revenue, and show negative balances as deficits.
- Keep these three findings open pending specialist review of the resulting
  designs.

### Phase 2 — Reconcile the governing model

- Establish one assumptions source for dues, staffing, yields, claims, and
  scholar funding, with source, confidence, and owner.
- Reconcile baseline values and derived figures across prose, YAML, Python,
  Elixir, CSV, and the simulator.
- Decide and consistently document governance thresholds, scholar capacity and
  vesting, and a due-process-based forfeiture and restitution rule.
- Revisit sector unit economics and fertility/debt claims; label unsupported
  scenarios illustrative until sourced and complete.

### Phase 3 — Make implementation and evidence dependable

- Make the model consume the assumptions source, use precise money arithmetic,
  and emit transparent deficits and claim waterfalls.
- Add coverage for claims, deficits, restitution, clawback, scholar vesting, and
  conservation; add CI checks for documented/model drift.
- Document the app's non-production status, patient-data limitations, and
  endpoint/security posture; address authentication and CSRF before any
  production claim.
- Improve citations and source-quality metadata; remove self-citations and
  unsupported statements.

### Phase 4 — Close remaining operational and repository gaps

- Add counsel questions, a risk register, and a patient-contracting decision
  record.
- Replace boilerplate setup documentation with reproducible project setup and
  the required Elixir version.
- Review large binary assets and decide whether Git LFS or release assets are
  appropriate.
- Keep review provenance and checks accurate; add issue links to the findings
  tracker when issues exist.

## Completion standard

A finding can be marked **fixed** only when the change is applied throughout all
affected artifacts and its stated evidence/check is recorded. Findings that
need professional judgment remain open until that review occurs. This plan does
not itself establish legal, actuarial, tax, or financial fitness for launch.
