# Feedback Remediation Checklist

Tasks that need the project owner in person are in [`TASKS.md`](TASKS.md).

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
- [x] Add issue links to the findings tracker when corresponding issues exist.

## Phase 1 — Launch-critical design

- [ ] **F-001:** Resolve malpractice funding for early years, retention,
      policy attachment, tail coverage, and uncovered losses.
      Completed model work: six-layer claim waterfall implemented and
      tested (escrow, vested equity, recoverable treasury advance, excess
      policy, treasury direct, uncovered); negative-treasury handling fixed;
      unbound 4% excess allocation tracked in excess_reserve (drawdown by
      treasury-direct claims, capped at cash); cash-conservation identity
      independently verified by test for all scenarios including bound-policy
      and tail-funded paths; aggregate-limit exhaustion and per-claim-limit
      capping verified with scenario tests.
      Outstanding external reviews (F-001 remains open pending these):
      - Broker review: $108,000/yr excess premium allocation, 150% tail cost
        factor, claims-made vs occurrence tail terms
      - Actuarial review: $250,000 retention, $2,000,000 per-claim limit,
        $5,000,000 annual aggregate, aggregate exhaustion behavior
      - Legal review: treasury-advance recovery enforceability, Subchapter T
        treatment, misconduct hearing/restitution ordering
      No excess policy is bound (excess_policy_bound = false).
- [ ] **F-001:** Ask malpractice/captive specialist to review the proposed risk
      structure; record unresolved assumptions. (Assumptions A-017 through A-022
      added to the registry; all coverage values labeled as requiring broker,
      actuarial, or legal review.)
- [x] **F-002:** Map the patient-provider contract, MSO role, and dues collection
      flow; compare alternatives in a decision record. (The draft now identifies
      Option A as patient-to-PLLC fees with a fixed PLLC-to-MSO flat fee; counsel
      approval remains required.)
- [ ] **F-002:** Prepare North Carolina health-law questions and obtain counsel
      review of the contract/fee flow.
- [x] **F-003:** Build bottom-up operating costs and show deficits without
      clamping or labeling them as surplus. (V2 shows a modeled $490,522
      year-one shortfall against the 62% operations allocation.)
- [x] **F-003:** Reconcile allocations, operating costs, and cash balances to
      revenue in the scenario model. (Budget reconciled in V2 CSV; illustrative
      response scenarios in docs/operations-deficit-scenarios.md — none
      selected.)
- [ ] **F-003:** Validate operating-cost assumptions and decide how to fund the
      $490,522 year-one gap. (Dues increase, staffing reduction, and
      additional-funding scenarios modeled; funding decision open for
      operations, finance, and membership review.)
- [ ] **F-004:** Have cooperative-tax counsel verify patronage eligibility,
      written notices, cash payments, per-patron allocations, escrow and reserve
      deductions, and scholar-debt treatment.
- [x] **F-004:** Add a tax-qualified-review boundary and a draft per-patron
      ledger; clearly label 50/35/15 allocations as modeled rather than tax
      conclusions. (Core prose, NC overlay, and simulator labels updated; the
      ledger is a manually recorded prototype, not calculated patronage.)
- [ ] **F-004:** Audit `docs/11-hsa-hdhp-coop-framework.md` against current IRS
      HSA/DPC guidance, including qualifying DPCSA services and fee limits,
      tax-free reimbursements, and plan-specific deductible credit. Remove
      unsupported insurer-portal and guaranteed-credit claims. Also reconcile
      the definitive scholar-forgiveness terms in `legal/04-health-corps-contract.md`
      and remaining Subchapter T claims in `docs/04-local-ai-sovereignty.md`,
      `docs/10-culinary-and-artisan-guild-mso.md`, and the embedded simulator
      export with the counsel-review boundary. (IRS Notice 2026-5 and Rev. Proc.
      2025-19 sources added to HSA doc; DPCSA fee limits ($150 individual /
      $300 multi-individual), HSA reimbursement under § 223(d)(2)(C)(v), and
      plan-specific deductible treatment documented; unsupported insurer-portal
      and guaranteed-credit claims already removed. Scholar-forgiveness and
      Subchapter T sections labeled as proposed with source citations and
      review dates. Tax/plan counsel review still required before marking done.)

## Phase 1b — Prove or disprove the thesis (added 2026-12-26)

- [x] **F-010:** Model wealth, living costs, inflation and self-funded spread, with
      ranges, tests and a claims register. (`docs/16-mathematical-model.md`,
      `docs/claims.yaml`, `python3 verify.py`.)
- [ ] **F-010:** Replace the assumed inputs that decide the result, in this order:
      `worker_margin`, `worker_equity`, `worker_penalty`. Use accounts from real
      worker-owned firms.
- [ ] **F-010:** Test whether households would invest about $200 a year in co-op
      shares. The result depends on this more than on any co-op rule.
- [x] **F-010:** Map every blueprint with dependencies, build order and test status.
      (`docs/blueprints.yaml`, `docs/17-blueprint-library.md`.)
- [x] Write the member investment fund blueprint for North Carolina, with a tested model.
      (`docs/20-member-investment-fund.md`, `economics/regional/fund.py`.)
- [ ] Get a North Carolina securities lawyer's opinion on the fund (W-07). Take no money
      before this. (Briefing pack ready: `docs/23-securities-counsel-brief.md`.)
- [ ] Approach an existing co-op loan fund about hosting the pilot, and get real cost quotes.
      (Start with Shared Capital Cooperative; see the list in document 20.)
- [ ] Test demand with 200 non-binding pledges (W-04).
- [x] Set up SETI-style open verification: work units, evidence format and checker.
      (`docs/22-open-verification.md`, `docs/work-units.yaml`, `tools/evidence.py`.)
- [ ] Recruit the first two independent contributors for W-01.
- [x] Rewrite document 12 to match the mission terms in `docs/21-startup-funding.md`
      and remove its duplicate (F-014).
- [ ] Interview five co-ops and count reachable customers before any pitch (C-55).
- [x] Write a welcoming front door for new contributors. (`WHY.md`, README opening.)
- [x] Add the videos to `WHY.md`, each with the claim it leads to. (C-59 to C-61.)
- [ ] Add the founder's own story, and a personal line for each video, to `WHY.md`.
- [ ] Have counsel review the draft clauses in `docs/18-protective-charter.md`, then
      merge the approved ones into the bylaws.
- [ ] Decide the federation's aid rules: limit, conditions and minimum network size.
- [x] Check the sources in `docs/19-historical-evidence.md`. (Mostly abstracts; three
      points are still listed there as not confirmed.)
- [ ] Read the full papers behind `docs/19`, replace its Wikipedia links, and fill its gaps.
- [ ] **F-003:** Choose dues that give the health node a surplus. Break-even is
      $225/month as documented and $294/month at the repository's pay benchmarks.
      `docs/27` compares three plans; one balances at $225. Needs outside review.
- [x] **F-003:** Cost the build-up period (`docs/29`).
- [ ] **F-003:** Find someone who runs a direct primary care clinic to check `docs/29`,
      especially how fast it fills and the cost of cover for an absent doctor.
- [ ] Get the first outside review of any claim (`REVIEW.md`).
- [x] Write the source page for the kitchen video. (`docs/videos/kitchen.md`)
- [ ] Make the videos in the order set out in `TASKS.md`.
- [x] Write the source page for the food forest video. (`docs/videos/food-forest.md`)
- [ ] Write the source page for the Minneapolis video, once the co-op replies.
- [ ] Get real rent, price and loan figures for one restaurant (`docs/30`), and look for a city
      neighborhood where residents already own a restaurant's premises.
- [x] Build the first housing budget (`docs/32`). Result: dearer than renting at first.
- [ ] Get a price, repair estimate and loan quote for one older building, then two more real
      budgets, to settle the 40% test in `docs/16`.
- [x] Model a building with shops below and homes above (`docs/33`). Result: little help at first,
      a lot once the loan is repaid.
- [x] Test real older buildings with street-level shops (`docs/34`). Result: three lose money at asking price.
- [x] Find a building that already has five or more homes above its shops (`docs/35`, Tarboro). It narrowly
      works with a 0% loan and members sharing the managing.
- [ ] Get a survey, flood insurance quote and loan quote for a building like the one in `docs/35`.
- [x] Recheck running costs in `docs/32`. Raised from $4,400 to $5,500 a home; every result got worse.
- [ ] Find current running costs for small North Carolina buildings, and for co-ops since 2015.
- [x] Check whether running costs outpace rents over the long run (`docs/36`). Sometimes; the limit is about 1 point a year.
- [ ] Find long-run cost records for real US housing co-ops.
- [x] Look for co-ops and nonprofits that buy together (`docs/37`). Real examples exist; measured savings for housing do not.
- [x] Draft a starter kit for five small co-ops buying together (`kits/buying-together/`).
- [ ] Have a lawyer check the kit's agreement and competition law notes, and one group try it.
- [x] Find a real community that bought a building. (`docs/38-neighbors-who-did-it.md`)
- [ ] Keep growing the casebook (`docs/cases.yaml`): more countries, and more failures. Leads are listed in `docs/39-casebook.md`.
- [x] Redesign the website around a true story, with a building calculator, the casebook and a pitch page. (`site/`)
- [x] Turn the failures into a checklist to use before buying. (`docs/41`, `site/checklist.html`)
- [x] Show the whole system, not one building: co-ops that feed each other. (`docs/42`, `site/index.html`)
- [x] Find real examples for the links in `docs/ecosystem.yaml`. 15 of 17 found.
- [x] Find out whether rents from one building help the next. Yes for homes, slowly. (`docs/43`)
- [x] Model the "every building pays a little" rule and check it against real houses. (`economics/seed.py`)
- [x] Proofread and bring in the educational engine and ethical framework. (`docs/44`)
- [x] Find what a shared kitchen really costs, and what it saves a small food business. (`docs/45`)
- [ ] Find more kitchens owned by their users, and learn how the Chicago vendors are doing now.
- [ ] Check how Fork Food Lab comes out of bankruptcy.
- [x] Make AI helpers that people who are not engineers can use. (`skills/`, `site/skills.html`)
- [ ] Find a way for people without a GitHub account to send us their findings.
- [x] Test the AI helpers against plain AI and publish the results, including losses. (`skills/results/`)
- [ ] Ask people, not AI, to compare the helpers. Then remove or rework *Test a local idea* if it still loses.
- [ ] Find what a farm restaurant really costs to open.
- [ ] Ask the Mietshäuser Syndikat why it collects about half of what its rule could raise.
- [ ] Find a street of shops whose rents helped buy the next one. Check Watlington, England, again in late 2027.
- [ ] Find a co-op landlord that works with a clinic or hospital.
- [ ] Have a real group try the checklist and tell us what is missing.
- [ ] Ask the Minneapolis co-op to check our page about it.
- [ ] Recheck early and struggling cases each year.
- [ ] Ask a housing co-op federation or shared insurer for measured savings, even a private figure.
- [ ] Get a malpractice insurance quote for four family doctors in North Carolina. This could
      also settle most of F-001.
- [ ] **F-011:** Have French cooperative counsel confirm whether a SCIC may pay
      ristournes, then rewrite the 50/35/15 split in documents 13 to 15.
- [x] **F-012:** Build a French bottom-up budget with employer charges, rent and
      specialist fees. (`economics/french_budget.py`)
- [x] Choose two GPs, estimate consultation income and rebuild the ten-year tables in
      documents 13 and 15.
- [ ] **F-012, rest:** Get real French salaries and a rent quote.
- [ ] Decide what to do with the French plan's spare escrow money (€120,000 a year) and its
      oversized bursary fund.
- [x] **F-013:** Reset the aggregate insurance limit each policy year, then update
      the tests, CSV and malpractice brief before specialist review.
- [x] **F-014:** Reconcile document 12 with the budget and member control, and delete
      its duplicate in `docs/schemas/`.

## Phase 1c — Reaching people (added 2026-12-26)

- [x] Build a website with an interactive model. (`site/`, checked by `verify.py`.)
- [x] Turn on GitHub Pages, then link the site from the README and the repository page.
- [ ] Check the project's video and audio against `docs/26-media-checklist.md`.
- [x] Post the open questions as public issues. (#1 to #15.)
- [x] Draft the first **starter kit** before widening the library. (`kits/workshop/`)
- [ ] Have a co-op lawyer, an accountant and a working shop owner each review the workshop kit.
- [ ] Replace the kit's example figures with quotes from one real shop.
- [ ] Find one group willing to try the kit's first two stages (C-64).
- [ ] Decide who maintains the blueprints and how that is paid for (document 21).
- [ ] Upload them to YouTube, then link them from `WHY.md` and the website.
- [ ] After the upload, remove the large media files from the main download, keeping
      copies on a GitHub release page.

## Phase 2 — Model and document consistency

- [x] Create `docs/assumptions.md` with value, units, source, confidence, owner,
      and affected model outputs.
- [x] Make the V2 model read its numeric assumptions from YAML.
- [x] Mirror source, confidence, and owner metadata for assumptions in YAML.
      (A-001–A-016 now have explicit metadata; the scholar reserve is labeled
      illustrative because award duration remains unresolved.)
- [x] Label the original allocation-only Python script as legacy and preserve
      its historical CSV under an explicit repo-as-written name.
- [x] Correct the $324k / $65k annual capacity from five to four scholar-years
      in the core documents and simulator copy.
- [ ] **Members to decide:** adopt the intake rule in `docs/24-scholar-capacity.md`, which
      shows posts allow about 8 new scholars every 10 years. Define award length.
- [x] Model how many overlapping five-year commitments the annual funding can
      sustain and identify the continuing funding source. (The V2 CSV adds
      explicit funding cohorts with remaining commitment years, annual commitment
      cost, remaining liability, and unfunded gap. Flat-funding scenarios reach
      20 active commitments and a $976,000 annual gap by year 5, but there is
      still no funding source or forward-solvency policy. The scenario treats
      each year's annual scholar-year capacity as new five-year entrants, so it
      demonstrates the gap rather than a sustainable intake limit. A draft YAML
      policy now uses `funding_reserve_months`, `require_reserve_for_full_commitment`,
      separate award and service durations, and existing remaining liability to
      gate annual intake. Python helper/cohort tests cover reserve branches and
      cohort expiry. The contract starts service after training and does not yet
      define award duration. No external funding source or approved sustainable
      policy has been established;
      keep open.)
- [x] Reconcile year-10 retirement equity to the model output ($398,330 per the
      review) or regenerate the model and correct all dependent figures. (V2 paid no yield
      on equity; fixed, and all three now agree. Checked by claim C-56.)
- [x] Choose one supermajority rule and reconcile governance documents.
- [ ] **F-005:** Define one forfeiture procedure requiring a finding after a hearing;
      specify restitution-first handling and apply it consistently in bylaws,
      agreements, papers, YAML, and code. (Trigger scope varies across documents;
      see the forfeiture audit. The code requires a caller-supplied `:confirmed`
      flag but does not verify a hearing record. Further due-process review remains
      open.)
- [x] Correct scholar vesting to 20% of principal per completed service year;
      align clawback and code behavior. (The engine now uses explicit contract
      principal when provided, otherwise assumes five annual stipends; actual
      approved principal and legal forgiveness terms still need validation.)
- [x] Audit sector unit economics and label incomplete cases illustrative.
      (Agrarian, Industrial, and Housing overlays and explorer cards are marked
      illustrative; bottom-up sector budgets remain unresolved.)
- [x] Remove the unsupported 4.3% to 2.5% student-debt claim pending a verified
      primary source.
- [x] Correct the fertility-rate terminology in `docs/08-cooperative-family-infrastructure.md`. (The 2020 U.S. GFR and TFR are separately named and sourced to CDC/NCHS.)
- [x] Clarify the difference between malpractice excess coverage and health
      catastrophic coverage wherever “stop-loss” is used. Repository review
      confirms the unit economics, malpractice model, MSA, sovereignty paper,
      simulator export, and regional-pool references label this as proposed or
      modeled; they state no policy or purchasing pool is established and
      distinguish professional-liability coverage from member health coverage.

## Phase 3 — Implementation and evidence

- [x] Use integer cents or decimal arithmetic for money in the economic engine.
- [x] Implement modeled claim waterfall accounting for escrow, retention,
      excess coverage, and uncovered amounts in the Elixir engine. (Coverage and
      funding assumptions remain unvalidated.)
- [x] Add tests for claims, deficits, restitution, clawback, scholar vesting, and
      conservation; cover cap-pending-claims behavior. (Clawback, cap and
      cent-by-cent conservation tests added 2026-12-26. "Pending" claims are not modeled:
      the engine pays claims in the year they arise.)
- [x] Add CI for Elixir checks, model generation, and documented-number drift.
      (`.github/workflows/verify.yml`; first run on GitHub passed 2026-12-26.)
- [x] Add `SECURITY.md` describing non-production status, patient-data limits,
      unauthenticated state-changing endpoints, and snapshot exposure.
- [ ] Add authentication and CSRF protections before describing state-changing
      routes as production-safe.
      (Browser POSTs now use CSRF protection and a demo-admin session gate;
      mutation routes require both DEMO_ADMIN_PASSWORD and SECRET_KEY_BASE.
      User, role, audit, and production identity management remain unresolved.)
- [x] Add initial security coverage for missing/mismatched session secrets,
      member-page access, CSRF rejection, and login success/failure. (The current
      suite mixes direct controller/helper tests with endpoint requests.)
- [x] Add route-level coverage for a valid-CSRF unauthenticated mutation,
      login, and logout behavior. (The route-level test now replays the login
      response cookie on the member request and logout request, then replays
      logout's cleared-session cookie and confirms member access returns 401.)
- [x] Verify the login response cookie authorizes the next request and that the
      logout response cookie no longer authorizes it. (Covered by the security
      test `login cookie authorizes member pages and logout clears the browser
      session`.)
- [x] Separate implemented capabilities from architecture proposals, including
      encryption, ZK proofs, differential privacy, and mTLS. (`docs/25-what-is-built.md`.)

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
- [x] Replace `coop_network/README.md` boilerplate with setup instructions and
      the Elixir version required by `mix.exs`.
- [ ] Review PDF, PPTX, and audio asset sizes; decide on Git LFS or release
      assets if they materially affect clone size. (Measured 2026-12-26: six files
      make up about 152 MB, nearly the whole download. Moving them needs the owner's approval.)
- [x] Record provenance and executed checks for each future review.
- [ ] **Watch for the French decree** on the monthly health charge (due by 1 July 2027). Then update guides 13 and 47 and claims C-125 and C-126.
