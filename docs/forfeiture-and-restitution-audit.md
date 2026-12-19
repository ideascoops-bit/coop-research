# Forfeiture & Restitution Audit

**Status:** Draft — pending governance and counsel review.
**Todo item:** F-005 (Forfeiture rules conflict across documents and code) — **Open**.

This document audits how forfeiture and restitution are described and
implemented across the cooperative's bylaws, agreements, papers, YAML
configuration, Elixir economic engine code, and the simulator export
(`coop_network/priv/static/co-op-explorer.html`). It identifies internal
inconsistencies and proposes a unified procedure for review.

**This document does not constitute legal approval.** All language and
procedures described here require review by governance counsel before
adoption.

---

## 1. Documents Reviewed

| Document | Location | Type |
|---|---|---|
| Articles & Bylaws | `docs/open-health-coop/legal/01-articles-and-bylaws.md` | Governing |
| Member Agreement | `docs/open-health-coop/legal/02-member-agreement.md` | Agreement |
| Practitioner PLLC-MSA | `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` | Agreement |
| Legal Architecture | `docs/02-legal-architecture.md` | Policy paper |
| Local AI & Data Sovereignty | `docs/04-local-ai-sovereignty.md` | Policy paper |
| Academic Research Papers | `docs/07-academic-research-papers.md` | Policy paper |
| Malpractice Risk Pool | `docs/open-health-coop/malpractice-risk-pool.md` | Policy paper |
| Master Config (YAML) | `economics/open-health-coop.yaml` | Configuration |
| Economic Engine (Elixir) | `coop_network/lib/coop/economic_engine.ex` | Code |
| Economic Engine Tests | `coop_network/test/coop/economic_engine_test.exs` | Code tests |
| Simulator Export | `coop_network/priv/static/co-op-explorer.html` | Simulator |

---

## 2. Trigger Events (When Forfeiture/Restitution Applies)

| Document | Triggering Events | Hearing Required? | Hearing Body |
|---|---|---|---|
| Bylaws (Art. V) | Criminal conduct, intentional fraud, billing/data falsification, gross willful malice | Yes | Adjudicator or arbitration panel |
| Member Agreement (§3) | Claims arising from clinical diagnosis/treatment/advice | Yes (via restitution-first distribution clause) | Arbitration panel (Standalone Binding Addendum) |
| PLLC-MSA (§3) | Criminal act, intentional sexual/physical misconduct, fraud, gross willful malice | Yes | Adjudicator or arbitration panel |
| Legal Architecture (§4) | Criminal act, fraud, bylaw breach | Yes | Adjudicator or arbitration panel; written finding required for revocation |
| AI Sovereignty (§6.2) | Intentional data falsification, gross malice | Yes | Adjudicator or arbitration panel |
| Academic Papers (§3) | Not explicitly specified | Implied (hearing referenced) | Adjudicator or arbitration panel |
| Malpractice Risk Pool | Felony, intentional fraud, gross malice | Yes | Adjudicator or arbitration panel |
| YAML Config (`malpractice_ring_fence.misconduct_trigger`) | N/A (config field) | Yes ("Written adjudicator or arbitration-panel finding after a hearing") | N/A |
| Elixir Engine (`enforce_fraud_trigger`) | Function call with `finding_status = :confirmed` | Yes (`:confirmed` flag required) | Caller-supplied; not verified by engine |

**Trigger Differences:** The trigger conditions differ across documents:

- **Bylaws (Art. V):** Criminal conduct, intentional fraud, billing/data falsification, gross willful malice
- **Member Agreement (§3):** Claims arising from clinical diagnosis/treatment/advice
- **PLLC-MSA (§3):** Criminal act, intentional sexual/physical misconduct, fraud, gross willful malice
- **Legal Architecture (§4):** Criminal act, fraud, bylaw breach
- **AI Sovereignty (§6.2):** Intentional data falsification, gross malice
- **Academic Papers (§3):** Not explicitly specified (implied hearing)
- **Malpractice Risk Pool:** Felony, intentional fraud, gross malice

The trigger scope varies across documents, and no single definition of "misconduct" applies across all documents.

---

## 3. Restitution-First Ordering

| Document | Restitution Paid From | Restitution First? | Remainder Disposition |
|---|---|---|---|
| Bylaws (Art. V) | Escrow, equity, responsible-party funds | Yes | Only remainder to Cooperative Treasury |
| Member Agreement (§3) | Individual PLLC account, vested Class B/C equity | Yes (per arbitration judgment) | Not specified in member agreement |
| PLLC-MSA (§3) | Applicable account, equity, responsible-party funds | Yes | Only remainder retained by Cooperative |
| Legal Architecture (§4) | Affected account and escrow balances | Yes | Only remainder to general treasury reserve |
| AI Sovereignty (§6.2) | Applicable account, equity, responsible-party funds | Yes | Only residual account balances to treasury |
| Academic Papers (§3) | Applicable escrow, equity, responsible-party funds | Yes | Only balances remaining to Co-op Capital Treasury |
| Malpractice Risk Pool | Applicable account, equity, responsible-party funds | Yes | Only remainder to Cooperative |
| YAML Config | N/A (config field) | Yes ("restitution first") | "remaining balance may go to treasury" |
| Elixir Engine | Escrow balance + retirement equity | Yes | Remaining balance transferred to treasury |

**Consistency:** All documents generally agree that verified victim restitution is paid first from applicable accounts and equity before any remainder *may* be retained by the cooperative/treasury. Documents use "may" language rather than "shall", so the remainder disposition is permissive rather than mandatory; one document (Member Agreement) references "per arbitration judgment" as an additional qualifier.
---

## 4. Forfeiture of Account Balances

| Document | What Happens to Remaining Account Balance After Restitution? |
|---|---|
| Bylaws (Art. V) | "Unvested and vested accounts are not forfeited outside this distribution process." Remaining balance retained by treasury per item 4, but accounts not otherwise forfeited. |
| Member Agreement | Not specified beyond restitution-first distribution. |
| PLLC-MSA (§3) | "Only the remainder may be retained by the Cooperative." |
| Legal Architecture (§4) | "Only amounts remaining after restitution may be retained in the general treasury reserve." |
| AI Sovereignty (§6.2) | "Only residual account balances may be retained by the treasury." |
| Academic Papers (§3) | "Only balances remaining after restitution may be retained in the Co-op Capital Treasury." |
| Malpractice Risk Pool | "Only the remainder may be retained by the Cooperative." |
| YAML Config | "restitution first, then remaining balance may go to treasury" |
| Elixir Engine | Transfers residual account balance to treasury after paying restitution; zeroes both escrow and equity accounts |
| Simulator (`coop-explorer.html`) | Transfers residual account balance to treasury after paying restitution; zeroes both escrow and equity accounts |

**Policy Design Decision:** The Elixir engine's `enforce_fraud_trigger/4` function zeroes out both `escrow_balance` and `retirement_equity` after paying restitution, and transfers the entire remaining balance to the treasury. This matches the embedded simulator (`coop-explorer.html`), which implements the same behavior.

The bylaws (Article V) state that "Only the amount remaining after restitution may be retained in the Cooperative Treasury" — using "may" rather than "shall", which permits but does not require transferring residual balances to treasury. Alternative designs would retain remaining balances with the physician rather than transferring them to treasury.

This is a governance design decision that requires counsel review: whether residual account balances after restitution should (a) transfer to the Cooperative Treasury (current Elixir engine and simulator implementation), or (b) remain with the physician.

---

## 5. Elixir Engine Implementation Details

### Current Behavior (`enforce_fraud_trigger/4`)

| Aspect | Current Implementation |
|---|---|
| Hearing check | Requires `finding_status == :confirmed`; otherwise returns `:hearing_required` |
| Restitution calculation | `min(max(restitution_amount, 0.0), available_amount)` where `available_amount = escrow + equity` |
| Shortfall tracking | `max(restitution_amount - restitution_paid, 0.0)` tracked cumulatively |
| Escrow deduction | Set to 0 (account replaced with new empty `PhysicianAccount`) |
| Equity deduction | Set to 0 (account replaced with new `PhysicianAccount`) |
| Treasury transfer | Transfers residual account balance to treasury after paying restitution; zeroes both escrow and equity accounts |
| Misconduct status | Set to `:confirmed` when `finding_status == :confirmed` |

### Elixir Engine Behavior

The Elixir engine's `enforce_fraud_trigger/4` function zeroes out both `escrow_balance` and `retirement_equity` after paying restitution, and transfers the entire remaining balance to the treasury. This matches the embedded simulator (`coop-explorer.html`), which implements the same behavior.

| Scenario | Escrow Before | Equity Before | Restitution | Escrow After | Equity After | Treasury Receives |
|---|---|---|---|---|---|---|
| Small claim | $100,000 | $50,000 | $40,000 | $0 | $0 | $110,000 |
| Large claim | $100,000 | $50,000 | $150,000 | $0 | $0 | $0 |
| Exact match | $50,000 | $0 | $50,000 | $0 | $0 | $0 |

Both escrow and equity are always zeroed out after the claim is processed, regardless of how much restitution was actually paid. The entire remaining account balance (escrow + equity − restitution paid) is transferred to the treasury. This is consistent with the simulator implementation but represents a policy choice that governance should confirm.

---

## 6. Tests

### Existing Tests (`coop_network/test/coop/economic_engine_test.exs`)

| Test | What It Verifies |
|---|---|
| `pays restitution before retaining misconduct-account residual in treasury` | Restitution paid from combined escrow+equity pool; remaining balance transferred to treasury; both accounts zeroed after claim processing. Matches current code behavior. |
| `does not enforce misconduct until a written finding is confirmed` | `:confirmed` flag required; `:pending` returns `:hearing_required` |
| `reports restitution shortfall when accounts do not cover the award` | Shortfall tracked when claims exceed available funds |

### New Tests Added

| Test | What It Verifies |
|---|---|
| `reports restitution shortfall when accounts do not cover the award` (updated) | Asserts both escrow and equity are fully depleted when claims exceed funds |

---

## 7. Inconsistencies Requiring Resolution

| # | Issue | Documents Involved | Recommended Resolution |
|---|---|---|---|
| 1 | Elixir engine zeroes both escrow and equity accounts after claim payment; transfers residual to treasury | `economic_engine.ex` vs. `legal/01-articles-and-bylaws.md` | Governance decision: decide whether residual balance should transfer to treasury (current implementation) or remain with physician |
| 2 | Trigger scope varies across documents: Legal Architecture covers criminal act/fraud/bylaw breach; Malpractice Risk Pool covers felony/intentional fraud/gross malice | `02-legal-architecture.md` vs `docs/open-health-coop/malpractice-risk-pool.md` | Document trigger scope consistently; align definition after review |
| 3 | Different terminology across documents ("restitution-first", "restitution-first distribution", "restitution paid first") | All documents | Standardize on "restitution-first" |
| 4 | No document specifies state-specific SUTA/payroll tax interaction with malpractice retentions | `economics/open-health-coop.yaml` vs. `assumptions.md` | Document as assumption requiring specialist review |

---

## 8. Sources and Checks Performed

- `docs/open-health-coop/legal/01-articles-and-bylaws.md` — Bylaws Article V
- `docs/open-health-coop/legal/02-member-agreement.md` — Member Agreement §3
- `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` — PLLC-MSA §3
- `docs/02-legal-architecture.md` — Legal Architecture §4
- `docs/04-local-ai-sovereignty.md` — §6.2
- `docs/07-academic-research-papers.md` — §3
- `docs/open-health-coop/malpractice-risk-pool.md` — Misconduct Procedure
- `economics/open-health-coop.yaml` — `malpractice_ring_fence.misconduct_trigger`
- `coop_network/lib/coop/economic_engine.ex` — `enforce_fraud_trigger/4`
- `coop_network/test/coop/economic_engine_test.exs` — Existing tests
- `coop_network/priv/static/co-op-explorer.html` — Simulator export
- `feedback/2026-12-04-cross-model-review.md` — Finding F-005 context
- `todo.md` — F-005 checklist item

**Checks performed:** Cross-document comparison of trigger events, restitution ordering, remainder disposition, and code behavior vs. document language. Manual recalculation of restitution scenarios: escrow+equity combined pool pays restitution; both accounts zeroed after claim processing; remaining balance transferred to treasury.

---

## 9. Review Tracking

**F-005 checklist item (todo.md): OPEN** — "Define one forfeiture procedure requiring a finding after a hearing; specify restitution-first handling and apply it consistently in bylaws, agreements, papers, YAML, and code."

**This document does not constitute legal approval.** All language and procedures described here require review by governance counsel before adoption.
