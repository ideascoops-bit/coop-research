# Malpractice Risk Pool & Recourse Ring-Fence Mechanics

## How Traditional Malpractice Fails Both Doctors and Patients
In traditional fee-for-service healthcare:
* Physicians pay `$30,000–$100,000+` annually in sunk commercial premiums that vanish regardless of clinical safety.
* Commercial insurers spend massive sums fighting claims in multi-year jury litigation, leaving injured patients waiting years while lawyers take 30–40% of recoveries.
* Clinics face existential enterprise liability if a single physician makes an error.

## Proposed Three-Tier Risk-Funding Model

This is a conceptual model, not an operating insurance or captive program.
No excess policy is bound and no purchasing pool is established. The allocations,
retentions, claim waterfall, and arbitration terms require insurance, actuarial,
and jurisdiction-specific legal review.

All dollar values below are modeled assumptions (A-009 through A-022 in the
assumptions registry) and require broker, actuarial, or legal review before
any reliance.

---

## The Claim Waterfall

Every malpractice claim is paid through the following layers, in order:

### Tier 1 — Physician Indemnity Capital Account (Escrow): First Dollar

**Scope:** `$0 – $250,000` per claim (the modeled retention).

* **Mechanism:** 8% of Cooperative gross revenue (`$54,000/yr` per physician at
  baseline) is deposited into each Practitioner's segregated escrow account.
  Claims are paid first from escrow, up to the `$250,000` per-claim retention.
* **Cap:** Each account is capped at `$250,000`. Deposits or interest that push
  the balance above the cap overflow into the physician's vested retirement
  equity (after any recoverable treasury advance is repaid — see below).
* **Early-year exposure:** In year 1 each physician's escrow starts at `$0`.
  A single `$250,000` claim in year 1 cannot be funded from escrow at all and
  flows to the next layer. Escrow reaches the `$250,000` cap by approximately
  year 5 at the modeled 4% yield and `$54,000/yr` deposit (see
  `docs/01-economic-engine.md`).

### Tier 2 — Practitioner Vested Cooperative Equity

**Scope:** Retention shortfall when escrow is insufficient.

* If an arbitration award exceeds the physician's escrow balance (within the
  `$250,000` retention), the physician's vested Class B Cooperative equity
  share is redeemed at book value to pay the retention shortfall.
* In early years equity is also `$0`, so this layer provides no protection
  until the physician has accumulated vested equity.

### Tier 3 — Treasury Advance: Recoverable Retention Gap

**Scope:** Retention amount not covered by escrow or equity.

* When escrow and equity together cannot fund the full `$250,000` retention,
  the Cooperative treasury advances the difference. This is a **recoverable
  advance**, tracked per physician.
* **Recovery:** Future indemnity deposits repay the advance before any
  post-cap overflow converts to retirement equity. A physician with a
  `$100,000` advance who receives a `$54,000` indemnity deposit repays the
  full `$54,000` to the treasury that year; nothing reaches escrow or equity
  until the advance is repaid.
* This design prevents early-year claims from permanently reducing physician
  retirement wealth, but it transfers the early-year funding risk to the
  treasury.

### Tier 4 — Proposed Excess Liability Policy: Above Retention

**Scope:** `$250,000 – $2,000,000` per claim (`$1,750,000` of excess
coverage above the `$250,000` retention), subject to an annual aggregate limit
of `$5,000,000`.

* **Attachment point:** `$250,000` — the same as the per-claim retention. The
  policy attaches above the full retention amount regardless of how the
  retention was funded (escrow, equity, or treasury advance).
* **Per-claim limit:** `$2,000,000`. Any award above this limit is uncovered.
* **Aggregate limit:** `$5,000,000` per policy year. Once the aggregate is
  exhausted, further claims in that year receive no excess-policy payment.
* **Policy status:** `excess_policy_bound = false`. No excess policy is bound.
  When no policy is bound, the excess layer pays `$0` and all amounts above
  the retention are either treasury-direct (unrecoverable) or truly
  uncovered.
* **Premium:** 4% of Cooperative gross revenue (`$108,000/yr` at baseline) is
  modeled as the allocation toward possible excess coverage. This does not
  establish that the amount can purchase coverage or that a carrier would
  offer these terms. No broker quote, carrier commitment, or actuarial
  analysis supports any premium assumption.
* **Excess reserve tracking:** When no policy is bound, the 4% allocation
  accumulates in a designated excess reserve. The reserve is reduced by any
  unrecoverable treasury-direct claim payments and is capped at the cash
  actually available (it cannot exceed a positive treasury balance). If the
  co-op runs a deficit, the reserve is drawn down to zero — earmarking does
  not create cash where none exists.

### Tier 5 — Treasury Direct: Unrecoverable Loss

* Any claim amount not funded by Tiers 1–4 is paid from the Cooperative
  treasury as a direct, unrecoverable hit to surplus. This includes:
  * Unfunded retention gaps (when escrow, equity, and treasury advance are
    exhausted),
  * Excess above the per-claim limit,
  * Excess above the annual aggregate limit,
  * All excess-layer losses when no policy is bound.
* Treasury-direct losses reduce the reserve available for operations,
  scholar funding, and other purposes, and can drive the treasury negative
  (a solvency breach).

### Tier 6 — Truly Uncovered

* Any loss that remains after the treasury is exhausted is uncovered — the
  Cooperative has no funds to pay it. This is the residual risk of the
  modeled design and is the primary reason specialist review is required
  before launch.

---

## Tail Coverage

* **Assumption:** The excess policy (if ever bound) would be claims-made, not
  occurrence. A claims-made policy only covers claims reported during the
  policy period. When a physician leaves the Cooperative, the policy is
  cancelled, or coverage is not renewed, claims arising from that physician's
  tenure but reported later require tail coverage.
* **Modeled cost:** Tail coverage is modeled at 150% of the modeled excess
  allocation (`$162,000` against the modeled `$108,000/yr` 4% allocation).
  The `$108,000` is a modeled allocation, not a quoted premium, so the tail
  figure is illustrative only and requires a broker quote.
* **Funding status:** `tail_reserve_funded = false`. No tail reserve is
  funded while no policy is bound. The tail exposure is an unfunded gap.

---

## Misconduct Procedure

A felony, intentional fraud, or gross malice matter requires a hearing and
written adjudicator or arbitration-panel finding. Verified victim restitution
is paid first from applicable account, equity, and responsible-party funds.
Only the remainder may be retained by the Cooperative. Coverage treatment
remains subject to policy terms and specialist review.

---

## What This Model Does Not Establish

* No excess malpractice policy is bound or in force.
* No purchasing pool, captive, or risk retention group is established.
* No carrier has quoted or committed to any premium, limit, or term.
* The `$250,000` retention, `$2,000,000` per-claim limit, `$5,000,000`
  aggregate limit, 150% tail factor, and 4% reserve yield are modeled
  assumptions only.
* Treasury advances are an internal accounting mechanism, not a guarantee of
  payment; legal review is required to confirm enforceability and
  Subchapter T treatment.

---

## Review Required

The following require broker, actuarial, or legal review before the model can
be relied upon:

| Item | Modeled Value | Review Needed |
|---|---|---|
| Per-claim retention | `$250,000` | Insurance, legal |
| Per-claim excess limit | `$2,000,000` | Broker, actuarial |
| Annual aggregate limit | `$5,000,000` | Actuarial |
| Policy attachment point | `$250,000` | Broker |
| Excess premium allocation | `$108,000/yr` (4% of revenue) | Broker |
| Tail coverage cost | 150% of modeled excess allocation (illustrative) | Broker |
| Retention funding source in early years | Treasury advance (recoverable) | Legal |
| Claims-made vs occurrence | Claims-made (assumed) | Broker, legal |
