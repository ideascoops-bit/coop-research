# Repository Additions and Updates

**Date:** 2026-12-04
**Scope:** Follow-up review of commit `d4b5ec6`
**Reviewer/provenance:** External feedback reviewed by GitHub Copilot CLI; no
new repository execution was performed for this document.
**Disclaimer:** Not legal, actuarial, tax, or financial advice.

Only `README.md`, `docs/09-academic-citation-index.md`, a new `.m4a`, and
`feedback/` changed in the latest commit. None of the substantive issues from
the cross-model review have been fixed yet.

## Corrections to the prior review

The statement that the standalone Elixir file compiles and that 70 repository
tests pass did not come from the original Elixir review. Such claims must be
attributed to the exact tool session or command that produced them.

## Quick fixes

1. Replace the NC § 58-1-10 citations in `jurisdictions/us-nc/README.md` and
   `nc-overlay.yaml` with § 58-3-8. Drop the pro-rata refund and no-catastrophic-risk
   conditions unless they are identified as project policy rather than statute.
2. Change 5 scholars to 4 in `01`, `04`, and unit-economics. Change $394,800 to
   $398,330 in `01`. Reconcile 7-of-9 with 6-of-9 supermajority language.
   Soften unsupported claims about mathematical proof, all-50-state CPOM
   compliance, and elimination of double taxation.
3. Establish one forfeiture rule across bylaws, PLLC agreements, `02`, Paper 2,
   YAML, and `enforce_fraud_trigger`: require an adjudicator or arbitration-panel
   finding after a hearing. Apply victim restitution first, then return only the
   remainder to treasury. Pass the restitution amount into the engine function.
4. Replace the README's "complete... required to launch" promise with a
   Spec / Draft / Modeled / Implemented status legend and mark features
   consistently. Link to `feedback/` and correct the `LICENSE` / `LICENSE.md`
   reference.
5. Fix or remove the 4.3% to 2.5% statistic. Remove the repository's self-citation
   from the sources list. Add NC § 58-3-8, *King v. Bryant*, 26 U.S.C. §§
   1381-1388, and *AMA v. United States*, 317 U.S. 519 (1943). Add a source-quality
   column.

## Additions worth making

- Add `docs/assumptions.md` as a registry of dues, salaries, yield, claim rates,
  and all other modeled constants. Record a source, confidence level, and owner;
  mirror source metadata in the YAML.
- Move the v2 Python model into `economics/`, make it read the YAML, include
  bottom-up operating costs, and regenerate the CSV. Retire or clearly label the
  old CSV as a repo-as-written baseline.
- Add `.github/workflows/ci.yml` to run Elixir tests and the Python model and to
  fail when documented numbers drift from model output.
- Update the engine and tests: use integer cents or `Decimal`, add a claim
  waterfall, correct scholar vesting to 20% of principal, and cover claims,
  deficits, clawback, fraud-trigger restitution, and conservation properties.
- Add `docs/decisions/0001-who-contracts-with-patients.md` to compare patient
  contracting directly with the PLLC against a counsel-proposed alternative.
- Add `docs/questions-for-counsel.md` for NC health law, co-op tax, and
  malpractice/captive specialists.
- Add `docs/risk-register.md` with risk, likelihood, impact, mitigation, status,
  and the five highest-priority findings.
- Add `SECURITY.md` stating that the app is not intended for real patient data
  and documenting unauthenticated POST routes and plaintext snapshot exposure.

## Design changes to consider

- Decouple the pillars at launch. A phased DPC member-co-op launch can purchase
  commercial malpractice coverage first; the escrow-to-retirement mechanism can
  remain a supplemental pool until it is validated.
- Phase the 12% education trust, for example at 3-4% initially, instead of taking
  it off the top while the year-one budget does not close.
- Rebuild or explicitly label Industrial and Housing unit economics as
  illustrative until debt service, property tax, and worker-level cost assumptions
  are addressed.
- Benchmark dues and staffing against published DPC operators. Verify whether
  recent federal HSA rules affect DPC fees.

## Housekeeping

- Add `feedback/findings.md` with IDs, status, and GitHub Issue links.
- Add reviewer provenance and executed checks to every review.
- Review the PDF, PPTX, and `.m4a` sizes; use Git LFS or release assets if they
  materially increase clone size.
- Replace the `coop_network/README.md` boilerplate with setup steps and the Elixir
  version required by `mix.exs`.

## Suggested next step

Apply the quick fixes for NC citations, modeled numbers, forfeiture language,
and README status disclosure. Then draft `docs/assumptions.md` and
`docs/questions-for-counsel.md`.
