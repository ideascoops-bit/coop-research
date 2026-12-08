# Feedback Findings

Status values: `open`, `accepted`, `fixed`, `won't fix`.

| ID | Finding | Priority | Status | Evidence / review |
|---|---|---|---|---|
| F-001 | Malpractice escrow does not fund early-year claims or the full retention layer | Critical | open | [Cross-model review](2026-12-04-cross-model-review.md#1-the-malpractice-structure-has-a-funding-gap); Elixir now models escrow, equity, retention, excess, uncovered, and deficit balances, but the early-year funding gap remains and actuarial/coverage review is outstanding |
| F-002 | NC statute citations and DPC contracting/fee collection need counsel review | Critical | open | [Cross-model review](2026-12-04-cross-model-review.md#2-cash-flow-and-contracts-do-not-match-the-cited-nc-statutes) |
| F-003 | Operating budget does not close; deficits are hidden or misreported | Critical | open | [Cross-model review](2026-12-04-cross-model-review.md#3-the-operating-budget-does-not-close); V2 exposes a modeled $490,522 year-one operations-bucket shortfall and negative treasury balances, but the budget remains unclosed and assumptions need validation |
| F-004 | Subchapter T, escrow, reserve, and scholar-debt tax claims need analysis | High | open | [Cross-model review](2026-12-04-cross-model-review.md#4-subchapter-t-claims-are-overstated) |
| F-005 | Forfeiture rules conflict across documents and code | High | open | [Cross-model review](2026-12-04-cross-model-review.md#5-forfeiture-rules-conflict); documents and generated copy now use hearing/finding and restitution-first language, but the Elixir function does not verify a finding or report restitution shortfalls |
| F-006 | Funded scholar count and five-year commitments exceed physician capacity | High | open | [Cross-model review](2026-12-04-cross-model-review.md#smaller-inconsistencies) |
| F-007 | Sector overlays contain unsupported unit economics | High | open | [Repository additions](2026-12-04-repo-additions-and-updates.md#design-changes-to-consider) |
| F-008 | App routes, snapshots, and real-patient-data posture are not safe for production | Critical | open | [Repository additions](2026-12-04-repo-additions-and-updates.md#additions-worth-making) |
| F-009 | Claims, deficits, restitution, conservation, and scholar vesting need test coverage | High | open | [Repository additions](2026-12-04-repo-additions-and-updates.md#additions-worth-making) |
