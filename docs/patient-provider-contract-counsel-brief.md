# Patient-Provider Contract & Fee Flow — Counsel Review Brief

**Status:** Draft — pending North Carolina health-law counsel review.
**F-002 checklist item:** Open until counsel review is obtained. This brief
presents drafting assumptions and open questions; it does not present legal
conclusions as settled.

**Source documents reviewed:**
- `docs/decisions/0001-who-contracts-with-patients.md` — decision record (Option A: patient-to-PLLC fees, PLLC-to-MSO flat fee)
- `docs/open-health-coop/legal/02-member-agreement.md` — Consumer Member Agreement & Recourse-Bounded Covenant
- `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` — Practitioner PLLC Management Services & Indemnity Agreement
- `docs/open-health-coop/jurisdictions/us-nc/nc-overlay.yaml` — North Carolina overlay (N.C.G.S. § 58-3-8 DPC requirements, N.C.G.S. Chapter 55B PLLC, Chapter 54 Subchapter IV cooperative statute)
- `docs/05-sector-legal-overlays.md` — sector legal overlays (discussion draft, not ready for execution)

---

## 1. Proposed Structure

### Contracting parties (Option A — current drafting target)

| Party | Role |
|---|---|
| Member / Patient | Contracts directly with the treating Practitioner PLLC for DPC, clinical nutrition, and longitudinal biomarker services |
| Practitioner PLLC | Independent professional LLC; provides clinical care; receives the periodic DPC fee from the patient; pays the MSO a flat fee |
| Cooperative / MSO | Provides turnkey clinic facilities, nursing/care-coordinator support, diagnostics, and research infrastructure; receives a fixed flat fee from each PLLC |

### Proposed fee flow

1. Patient signs a DPC agreement with the treating Practitioner PLLC.
2. PLLC receives the periodic DPC fee from the patient.
3. PLLC pays the Cooperative/MSO a fixed flat fee for facilities, non-clinical staffing, and administrative services.
4. The Cooperative/MSO does not employ or direct the practitioner or collect clinical fees on behalf of the PLLC, except where counsel confirms it is permissible.

### Revenue context

Baseline: 1,000 member families at $225/month ($2,700,000 annual gross revenue). Allocation vector: 62% clinical/research operations, 14% treasury, 12% Health Corps education trust, 8% physician indemnity accounts ($216,000/yr total, $54,000/MD/yr for 4 physicians), 4% proposed malpractice excess-liability (no policy bound). Bottom-up year-1 operating cost is $2,164,522 vs. the $1,674,000 operations allocation — a modeled $490,522 year-1 shortfall. This budget does not close; counsel should treat the fee-flow structure as independent of the model's solvency assumptions.

---

## 2. Drafting Assumptions (not validated)

| Assumption | Source | Counsel review needed |
|---|---|---|
| Patient contracts directly with PLLC (Option A) | Decision record 0001 | CPOM, fee-splitting, DPC compliance |
| PLLC pays MSO a fixed flat fee (not percentage of collections) | Member agreement §1, MSA §1 | Fee-splitting, CPOM |
| Cooperative/MSO does not employ or direct practitioners | Decision record 0001 | Agency, CPOM, credentialing |
| PLLC holds the periodic DPC fee; MSO receives flat fee only | Member agreement §1, MSA §1 | Dues collection, fee-splitting |
| $250,000 per-physician indemnity account cap; 8% of gross revenue deposited | MSA §2, NC overlay | State insurance/retention requirements |
| Claims paid through six-layer waterfall (escrow, equity, treasury advance, excess policy, treasury direct, uncovered) | MSA §3 | Legal enforceability of treasury advance recovery |
| Binding arbitration before a 3-person panel; standalone addendum; 30-day revocation; emergency carve-out | Member agreement §4 | Proposed safeguards — counsel to evaluate against N.C.G.S. §§ 90-21.60–.61 and King v. Bryant |
| Member waives vicarious/ostensible agency/enterprise liability against Cooperative | Member agreement §3 | Enforceability, credentialing |
| DPC agreement is not health insurance | Member agreement §1 | N.C.G.S. § 58-3-8 qualification |

---

## 3. Conflicts and Open Issues

### CPOM (Corporate Practice of Medicine)

The Cooperative/MSO provides facilities, staffing, and administrative services to independent PLLCs, while the PLLCs retain clinical decision-making. The flat fee paid by PLLCs to the MSO must be documented as fair market value for non-clinical services only. If the MSO exercises any clinical oversight, direction, or control, or if the fee is tied to clinical revenue or volume, the structure may implicate North Carolina's CPOM doctrine. Counsel must confirm whether the MSO can lawfully employ clinical staff (nurses, care coordinators) who support PLLC practitioners.

### Fee splitting

The PLLC-to-MSO flat fee could be characterized as a fee split if it is not objectively tied to the value of non-clinical services provided. Counsel must confirm that a flat, documented, non-volume-based fee complies with North Carolina's fee-splitting prohibitions and does not create an impermissible referral or compensation arrangement.

### DPC requirements under N.C.G.S. § 58-3-8

The NC overlay identifies statutory agreement requirements for qualifying DPC agreements: written, signed by provider/agent and patient/qualifying representative, termination by either party on written notice, specification of periodic fee, specification of included services, specification of duration and automatic renewal periods, and a statement that the state does not regulate the agreement as health insurance. The Member Agreement draft addresses several of these but has not been confirmed against all elements. Counsel must verify that the Member Agreement, read together with the PLLC-MSA, qualifies under § 58-3-8 and does not inadvertently create an insurer or health plan.

### Dues collection

The draft contemplates the PLLC collecting the periodic DPC fee from the patient and remitting a flat fee to the MSO. The Cooperative/MSO does not collect clinical fees. Counsel must confirm that this collection flow is consistent with N.C. law, including any requirements about who may lawfully collect patient fees, how funds are segregated, and whether the MSO's receipt of PLLC funds creates agency, tax, or insurance issues.

### Required disclosures

The arbitration addendum proposes standalone execution, plain-language fiduciary disclosure, 30-day revocation, and an emergency care carve-out. These are proposed safeguards for counsel to evaluate; they are not stated as requirements in N.C.G.S. § 90-21.60. Section 90-21.60 addresses when health-care claims may be submitted to arbitration and how parties stipulate to it, including pre-dispute agreements that purport to require arbitration under that article. The Member Agreement draft includes a standalone arbitration addendum but has not been tested against any execution requirements. The non-insurance notice and termination policy (30 days' notice, pro-rata refund) are project policy choices, not terms established by statute. Counsel must identify all required disclosures, notices, and recordkeeping obligations.

### Enterprise liability waiver

The Member Agreement waives vicarious liability, ostensible agency, and enterprise liability against the Cooperative, its Board, and non-treating members. Counsel must assess enforceability under North Carolina law and any credentialing or payer-contract implications.

**Proposed alternative (2026-12-26):** replace this waiver and the arbitration addendum with
[early disclosure, quick help and optional mediation](open-health-coop/legal/05-when-care-goes-wrong.md).
Members would keep the right to go to court. Please review both versions.

---

## 4. Specific Questions for North Carolina Health Counsel

### CPOM and corporate practice

1. Does the proposed PLLC-to-MSO flat-fee arrangement, with the MSO providing facilities, nursing, and administrative services to independent PLLCs, comply with North Carolina's prohibition on the corporate practice of medicine?
2. Can the Cooperative/MSO employ nurses, care coordinators, and other clinical staff who support PLLC practitioners without creating an impermissible employment or agency relationship?
3. What controls on clinical practice (if any) can the Cooperative/MSO exercise through the MSO agreement without crossing into CPOM territory?
4. Does the "No RVU Quotas" provision adequately separate clinical compensation from fee volume, or does it create other regulatory concerns?

### Fee splitting

5. Is a fixed, documented flat fee from each PLLC to the MSO (not based on collections, RVUs, or patient volume) permissible under North Carolina's fee-splitting rules?
6. What documentation or valuation support should accompany the flat fee to demonstrate fair market value for non-clinical services?
7. Are there any circumstances under which the PLLC-to-MSO fee flow could be characterized as an impermissible referral or kickback arrangement?

### DPC requirements under N.C.G.S. § 58-3-8

8. Does the Member Agreement, read together with the PLLC-MSA, satisfy all statutory elements of a qualifying DPC agreement under § 58-3-8 (written, signed, termination on written notice, specified periodic fee, specified included services, specified duration and renewal, state not health insurance)?
9. Does the non-insurance notice in the Member Agreement adequately prevent the agreement from being regulated as health insurance?
10. Does the Cooperative/MSO's role in providing facilities and infrastructure create any risk that the DPC arrangement is characterized as an insurer or health plan?

### Dues collection and fee flow

11. May the Practitioner PLLC lawfully collect the periodic DPC fee from the patient and remit a flat fee to the Cooperative/MSO? Are there restrictions on who may collect patient fees or how those funds must be segregated?
12. Does the Cooperative/MSO's receipt of PLLC funds create agency, tax, or insurance licensing issues?
13. Should the Cooperative/MSO collect any patient fees directly, and if so, under what conditions?

### Required disclosures and agreement terms

14. What specific disclosures, notices, and acknowledgments must appear in the Member Agreement and arbitration addendum?
15. Is the draft's pre-dispute arbitration addendum (3-person panel, 30-day revocation, emergency carve-out, voluntary execution) enforceable under North Carolina law, and which legal framework would govern it — N.C.G.S. §§ 90-21.60–.61, the Federal Arbitration Act, or another framework?
16. Is the proposed termination policy (30 days' written notice, pro-rata refund) consistent with § 58-3-8's requirement that either party may terminate on written notice?
17. What records must be maintained and for how long?

### Enforceability and credentialing

18. Is the waiver of vicarious liability, ostensible agency, and enterprise liability against the Cooperative enforceable under North Carolina law?
19. Could this structure create credentialing, payer-contracting, or hospital-privileging problems for participating PLLCs?
20. Are there any North Carolina-specific requirements for cooperative associations (Chapter 54, Subchapter IV) interacting with PLLCs (Chapter 55B) in a health-care delivery context?

---

## 5. Related Documents

- `docs/decisions/0001-who-contracts-with-patients.md` — Option A vs. Option B decision record
- `docs/open-health-coop/legal/02-member-agreement.md` — Consumer Member Agreement draft
- `docs/open-health-coop/legal/03-practitioner-pllc-msa.md` — PLLC–MSO agreement draft
- `docs/open-health-coop/jurisdictions/us-nc/nc-overlay.yaml` — NC statutory overlay
- `docs/questions-for-counsel.md` — master review-questions document (this brief is linked there)

---

## 6. Review Tracking

F-002 checklist item (todo.md): **Open** — "Prepare North Carolina health-law questions and obtain counsel review of the contract/fee flow." This brief consolidates the questions; counsel review of the contracting structure, fee flow, CPOM, fee-splitting, and DPC compliance is still pending. No legal conclusion in this brief should be treated as settled.
