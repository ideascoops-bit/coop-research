# Forfeiture and Restitution Decision Brief — F-005

**Status:** Draft — pending governance and counsel review.
**Todo item:** F-005 (Forfeiture rules conflict across documents and code) — **Open**.
**Source:** `docs/forfeiture-and-restitution-audit.md`

This brief summarizes the modeled forfeiture and restitution design, identifies every location where
trigger terms and residual-balance treatment conflict, and lists specific decisions for
governance and counsel.

**This document does not constitute legal approval.** All language and procedures described
here require review by governance counsel before adoption.

---

## 1. Current Trigger Definitions Across Documents

| Document | Triggering Events | Hearing Required? | Hearing Body |
|---|---|---|---|
| Bylaws (Art. V) | Criminal conduct, intentional fraud, billing/data falsification, gross willful malice | Yes | Adjudicator or arbitration panel |
| Member Agreement (§3) | Claims arising from clinical diagnosis/treatment/advice | Yes (via restitution-first distribution clause) | Arbitration panel |
| PLLC-MSA (§3) | Criminal act, intentional sexual/physical misconduct, fraud, gross willful malice | Yes | Adjudicator or arbitration panel |
| Legal Architecture (§4) | Criminal act, fraud, bylaw breach | Yes | Adjudicator or arbitration panel |
| AI Sovereignty (§6.2) | Intentional data falsification, gross malice | Yes | Adjudicator or arbitration panel |
| Academic Papers (§3) | Not explicitly specified | Implied (hearing referenced) | Adjudicator or arbitration panel |
| Malpractice Risk Pool | Felony, intentional fraud, gross malice | Yes | Adjudicator or arbitration panel |
| YAML Config (`malpractice_ring_fence.misconduct_trigger`) | N/A (config field) | Yes ("Written adjudicator or arbitration-panel finding after a hearing") | N/A |
| Elixir Engine (`enforce_fraud_trigger`) | Function call with `finding_status = :confirmed` | Yes (`:confirmed` flag required) | Caller-supplied; not verified by engine |

**Finding:** The trigger conditions vary across documents. There is no single definition of
"malpractice misconduct" that applies consistently across all documents.

---

## 2. Current Residual-Balance Treatment

| Implementation | Behavior After Claim Payment |
|---|---|
| Elixir Engine (`enforce_fraud_trigger/4`) | Zeroes both escrow and equity accounts after paying restitution; transfers remaining balance to treasury |
| Simulator (`coop-explorer.html`) | Same as Elixir engine — transfers residual balance to treasury; zeroes both accounts |
| Bylaws (Art. V) | "Only the amount remaining after restitution may be retained in the Cooperative Treasury" — uses "may" (permissive, not mandatory) |

**Current Practice:** Both the Elixir engine and the simulator transfer the entire remaining
balance (escrow + equity − restitution paid) to the Cooperative Treasury after paying
restitution. Both accounts are zeroed out regardless of how much restitution was actually
paid.

**Alternative Design:** Retain remaining escrow and equity balances with the physician
rather than transferring them to treasury.

---

## 3. Affected Documents and Code

| File/Location | What It Says About Forfeiture/Residual Balance |
|---|---|
| `docs/open-health-coop/legal/01-articles-and-bylaws.md` (Article V) | "Only the amount remaining after restitution may be retained in the Cooperative Treasury. Unvested and vested accounts are not forfeited outside this distribution process." |
| `docs/open-health-coop/legal/02-member-agreement.md` (§3) | Not specified beyond restitution-first distribution |
| `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` (§3) | "Only the remainder may be retained by the Cooperative." |
| `docs/02-legal-architecture.md` (§4) | "Only amounts remaining after restitution may be retained in the general treasury reserve." |
| `docs/04-local-ai-sovereignty.md` (§6.2) | "Only residual account balances may be retained by the treasury." |
| `docs/07-academic-research-papers.md` (§3) | "Only balances remaining after restitution may be retained in the Co-op Capital Treasury." |
| `docs/open-health-coop/malpractice-risk-pool.md` | "Only the remainder may be retained by the Cooperative." |
| `economics/open-health-coop.yaml` (`malpractice_ring_fence.misconduct_trigger`) | "restitution first, then remaining balance may go to treasury" |
| `coop_network/lib/coop/economic_engine.ex` (`enforce_fraud_trigger/4`) | Zeroes both escrow and equity; transfers residual balance to treasury |
| `coop_network/priv/static/co-op-explorer.html` | Transfers residual account balance to treasury after paying restitution; zeroes both accounts |

**Design Decision:** The bylaws use permissive language ("may be retained"), meaning the
Cooperative *may* retain remaining balances after restitution but is not required to do so.
The Elixir engine chooses to transfer residual balances to treasury and zero both accounts. There is no single governing rule for what happens to residual account
balances after restitution is paid — this is a governance decision that requires counsel review.

---

## 4. Decisions Required

### 4.1 Residual Balance Disposition
**Decision:** After paying restitution from escrow and equity, should the remaining balance:
- **(a)** Transfer to the Cooperative Treasury (current Elixir engine and simulator behavior), or
- **(b)** Remain with the physician (alternative design consistent with permissive "may" language in bylaws)?

### 4.2 Trigger Conditions
**Decision:** Should a single definition of "misconduct" be established across all documents,
or should each document maintain its own trigger conditions?

### 4.3 Hearing and Written-Finding Safeguards
**Decision:** Should every forfeiture or restitution action require:
- **(a)** A hearing before an adjudicator or arbitration panel before any escrow or equity is debited?
- **(b)** A written finding of misconduct before any residual balance is transferred to the Cooperative Treasury?

**4.3.1 Separate review item — Excess liability layer (not an F-005 matter)**

Whether an excess-liability policy pays any amount above the retention, and whether a hearing is required before such payment, is governed by the policy coverage terms and requires broker/carrier review. Whether an internal malpractice hearing affects excess-liability coverage is **not** an F-005 forfeiture decision — this question belongs with the broker/carrier specialist, not with F-005 forfeiture governance.

### 4.4 Decision Record Table

| Decision Item | Current State | Decision | Rationale | Approver | Date |
|---|---|---|---|---|---|
| Residual Balance Disposition | Elixir engine and simulator transfer residual balance to treasury; bylaws use permissive "may" language | | | | |
| Trigger Conditions | Same as Elixir engine — transfers residual balance to treasury; zeroes both accounts | | | | |
| Hearing Before Forfeiture/Restitution | Elixir engine requires `:confirmed` flag before debiting escrow/equity, but does not verify that a hearing actually occurred | | | | |
| Written Finding Before Residual Transfer | Elixir engine transfers residual balance to treasury without requiring a written finding of misconduct | | | | |

### 4.5 Documents and Code to Update After Approval

Once governance and counsel make decisions on Sections 4.1–4.3, the following files and code need updating:

| File/Location | Current State | Change Required After Approval |
|---|---|---|
| `docs/open-health-coop/legal/01-articles-and-bylaws.md` (Art. V) | "Only the amount remaining after restitution may be retained..." | Update if residual-balance disposition changes |
| `docs/open-health-coop/legal/02-member-agreement.md` (§3) | Not specified beyond restitution-first distribution | May need hearing/safeguards language |
| `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` (§3) | "Only the remainder may be retained by the Cooperative." | May need alignment |
| `docs/02-legal-architecture.md` (§4) | "Only amounts remaining after restitution may be retained..." | May need alignment |
| `docs/04-local-ai-sovereignty.md` (§6.2) | "Only residual account balances may be retained by the treasury." | May need alignment |
| `docs/07-academic-research-papers.md` (§3) | "Only balances remaining after restitution may be retained..." | May need alignment |
| `docs/open-health-coop/malpractice-risk-pool.md` | "Only the remainder may be retained by the Cooperative." | May need alignment |
| `economics/open-health-coop.yaml` (`malpractice_ring_fence.misconduct_trigger`) | "restitution first, then remaining balance may go to treasury" | May need alignment |
| `coop_network/lib/coop/economic_engine.ex` (`enforce_fraud_trigger/4`) | Zeroes both escrow and equity; transfers residual balance to treasury | Code change required if residual disposition changes |
| `coop_network/priv/static/co-op-explorer.html` | Transfers residual account balance to treasury after paying restitution; zeroes both accounts | Code change required if residual disposition changes |

### 4.6 Decision Implementation Checklist

Once governance and counsel make decisions on Sections 4.1–4.3, the following items need to be implemented:

| Item | What to Change | Files/Code to Update | Decision Dependency |
|---|---|---|---|
| Residual Balance Disposition | Elixir engine (`coop_network/lib/coop/economic_engine.ex`); Simulator (`coop-explorer.html`); All 10 documents listed in Section 3 | If residual balance transfers to treasury: no change needed. If remaining balance stays with physician: modify `coop_network/lib/coop/economic_engine.ex` `enforce_fraud_trigger/4` to stop zeroing escrow/equity after paying restitution; update simulator accordingly; update `coop_network/test/coop/economic_engine_test.exs` if test coverage needs adjustment | Decision 4.1 |
| Trigger Conditions | Elixir engine (`open-health-coop-v2.py`); YAML config (`open-health-coop.yaml`); All 10 documents listed in Section 3 | If a single definition is chosen: update `economics/open-health-coop.yaml` `malpractice_ring_fence.misconduct_trigger` field; update `economics/open-health-coop-v2.py` `claim_waterfall` function to use new definition; update all 10 documents | Decision 4.2 |
| Hearing Before Forfeiture/Restitution | Elixir engine (`open-health-coop-v2.py`); Simulator (`coop-explorer.html`); All 10 documents listed in Section 3 | If hearing is required before forfeiture/restitution: modify `economics/open-health-coop-v2.py` `enforce_fraud_trigger` to check for hearing flag before processing; update simulator similarly | Decision 4.3(a) |
| Written Finding Before Residual Transfer | Elixir engine (`open-health-coop-v2.py`); Simulator (`coop-explorer.html`); All 10 documents listed in Section 3 | If written finding is required before residual transfer: modify `economics/open-health-coop-v2.py` `enforce_fraud_trigger` to require written finding flag in addition to `confirmed` flag; update simulator similarly | Decision 4.3(b) |


### 5. Constraints

- **No document-level changes** may be made until governance and counsel review.
- **No code changes** may be made to the Elixir engine or simulator until governance and counsel decide.

**F-005 checklist item (todo.md): OPEN** — "Define one forfeiture procedure requiring a
finding after a hearing; specify restitution-first handling and apply it consistently in
bylaws, agreements, papers, YAML, and code."

**This document does not constitute legal approval.** All language and procedures described
here require review by governance counsel before adoption.
