# Open Guild Framework: High-Tech Localism

> **Open blueprints for communities that want to own more of what they depend on.**

Homes, clinics, workplaces and food can belong to the people who use them. Communities have
done it before. We are collecting what worked, what failed and what it takes, so the next
group can start further ahead. Every idea here is open to use, question and test.

**This is a research reference, not a company or a plan for one town.** Take what fits your community,
and tell us what holds up and what does not.

**[See what your town could own →](https://ideascoops-bit.github.io/coop-research/)** · **[Why we are building this →](WHY.md)**

| I want to… | Go to |
|---|---|
| Feel what this is about | [Why we are building this](WHY.md) |
| See the whole map | [Blueprint library](docs/17-blueprint-library.md) |
| Know if it could work | [The mathematical model](docs/16-mathematical-model.md) |
| Learn from history | [Historical evidence](docs/19-historical-evidence.md) |
| Share an idea | [Ideas we are exploring, and what we learned](IDEAS.md) |
| See the whole idea | [A town like a food forest](docs/42-a-town-like-a-food-forest.md) |
| Meet people who have done it | [Neighbors in Minneapolis](docs/38-neighbors-who-did-it.md), and [the casebook](docs/39-casebook.md) |
| Check a plan before you buy | [What usually goes wrong](docs/41-what-usually-goes-wrong.md) |
| Pitch it to a funder | [How to pitch it](docs/40-how-to-pitch-it.md) |
| Save a local restaurant or shop | [Neighbors own the walls](docs/30-keeping-the-neighborhood-bistro.md) |
| Start something | [Kit: a worker-owned workshop](kits/workshop/README.md) (first draft) |
| Cut costs with other co-ops | [Kit: five small co-ops buying together](kits/buying-together/README.md) (first draft) |
| Help your main street | [Kit: a street that owns some of itself](kits/main-street/README.md) (first draft) |
| Fund something that lasts | [What your money could do](docs/31-for-funders.md) |
| Do research with an AI assistant, no coding needed | [Four AI helpers](skills/README.md) |
| Watch our first video | [They Couldn't Cook at Home, So They Bought a Kitchen](https://www.youtube.com/watch?v=tNJ3x97wmJo) |
| Make a video from one of our scripts | [Make a video with us](docs/videos/join.md) |
| Check our work, or prove us wrong | [How to review a claim or a model](REVIEW.md) |
| Help | [Pick an open question](docs/22-open-verification.md) |

---

## Overview

This repository is a **research and design framework** drawing on **Elinor Ostrom’s commons governance** and exploring cooperative economics, legal structures, and software. It is not a complete or launch-ready legal, financial, or technical package. The models and templates require validation, and several core questions remain open in [the feedback tracker](feedback/findings.md).

### Verify it yourself

```bash
pip install -r requirements.txt
python3 verify.py
```

This re-runs the models and tests, checks that published tables match the code, and
re-tests each checkable claim in [`docs/claims.yaml`](docs/claims.yaml).

### Status legend

- **Spec** — proposed architecture or behavior.
- **Draft** — working documentation or legal template that needs review.
- **Modeled** — represented by assumptions and calculations that need validation.
- **Implemented** — present in the repository code; this label does not imply production readiness.

---

## The 4-Pillar Guild Matrix

Four of the blueprints, with early design figures. **The outcomes are goals, not results.**
For example, the health co-op does not yet earn a surplus at $225 a month. See the
[claims register](docs/claims.yaml) for what has been tested.

| Pillar | Focus Area | Retainer & Reserve Mechanics | Intended Outcome |
| :--- | :--- | :--- | :--- |
| **Health Co-op** | Direct Primary Care & Proactive Health | $225/mo per family retainer; 8% allocated to self-insured indemnity escrow. | Eliminates 30% insurance billing bloat; unspent risk capital converts to physician retirement equity. |
| **Agrarian Commons** | Organic Farming & Regional Food | $180/mo farm share retainer; 18% equipment/cold-storage reserve. | Insulates farmers from commodity market crashes; delivers affordable organic food directly to members. |
| **Industrial Guild** | Precision Machining & Skilled Trades | $15k/mo shop retainer across 150 worker-owners; 20% CNC tooling reserve. | Provides solo artisans and fabricators with corporate-scale purchasing power while preserving 100% worker autonomy. |
| **Housing Commons** | Community Land Trusts (CLT) & LEHCs | $650/mo occupancy dues (an early figure; [our first budget](docs/32-co-op-housing-budget.md) finds about $1,550 or more in North Carolina); 30% green energy & structural maintenance reserve. | Permanently removes land from speculative real estate markets, locking in generational housing affordability. |

---

## Mathematical Allocation Vector

Gross annual revenue \(R\) generated from monthly retainers is automatically routed according to a fixed allocation vector \(\vec{\alpha}\), where the vector components sum to 1.00:

| Allocation component | Share |
| :--- | ---: |
| Clinical and operational salaries | 62% |
| Treasury and capital equipment reserve | 14% |
| Health and trade education trust | 12% |
| Self-insured indemnity escrow | 8% |
| Proposed malpractice excess liability | 4% |
| **Total** | **100%** |

- **62% Clinical & Operational Salaries**: Direct floor salaries for practitioners and core staff.
- **14% Treasury & Capital Equipment Reserve**: Diagnostics, tooling, and liquidity buffers.
- **12% Health & Trade Education Trust**: Models up to four $65,000 scholar-years annually; the five-year service commitments and their funding need reconciliation.
- **8% Self-Insured Indemnity Escrow**: Individual risk accounts capped at $250,000; overflow converts directly into personal retirement equity.
- **4% Proposed Malpractice Excess Liability**: Modeled excess coverage for
  professional-liability claims; it is not member health insurance or a
  health-plan stop-loss arrangement. No policy or purchasing pool is established.

---

## Repository Documentation Index

1. **`docs/README.md`**: Executive manifesto, matrix summary, and documentation index.
2. **`01-economic-engine.md`**: Dalio transaction equations, indemnity escrow cap, and Subchapter T dividend formulas.
3. **`02-legal-architecture.md`**: MSO legal ring-fencing, CPOM compliance, DPC safe harbor, and 9-seat tricameral bylaws.
4. **`03-historical-postmortem.md`**: Analysis of 19th-century mutual aid lodge failures and Ostrom's 3-tier nested subsidiarity.
5. **`04-local-ai-sovereignty.md`**: Proposed design for local data control and AI. Mostly not built; see document 25.
6. **`coop_network/`**: Runnable Elixir/OTP application with Phoenix views, the economic engine, data-sovereignty modules, and the integrated Open Health Co-op blueprint.
7. **`docs/05-sector-legal-overlays.md`**: Draft Agrarian Commons, Industrial Guild, and Housing Commons legal structures.
8. **`docs/06-federation-protocol-schema.md`**: Layer 2 federation design and schema references.
9. **`docs/07-academic-research-papers.md`**: Three working papers for academic review.
10. **`docs/10-culinary-and-artisan-guild-mso.md`**: Draft culinary and artisan guild MSO architecture covering shared kitchen operations, local supply chains, financial flows, and a sample service agreement.
11. **`docs/11-hsa-hdhp-coop-framework.md`**: Draft framework for pairing HSA-qualified HDHPs with cooperative DPC operations, HSA spending, and insurer superbill submissions; eligibility and deductible treatment require tax and payer validation.
12. **`docs/decisions/0002-subchapter-t-and-patronage.md`**: Draft cooperative-tax accounting decision record for patronage eligibility, per-patron records, notices, and scholar-debt treatment.
13. **`docs/13` to `docs/15`**: Draft French overlay covering expat health, professional and investor members, and regional impact; contains known legal and financial conflicts.
14. **[`docs/16-mathematical-model.md`](docs/16-mathematical-model.md)**: Model of whether co-ops can spread, lower living costs and shift wealth.
15. **[`docs/17-blueprint-library.md`](docs/17-blueprint-library.md)**: The map: every blueprint, its dependencies, build order and test status.
16. **[`docs/18-protective-charter.md`](docs/18-protective-charter.md)**: Draft clauses that turn past failures into binding rules.
17. **[`docs/19-historical-evidence.md`](docs/19-historical-evidence.md)**: What worked, what failed and what transfers, from Athens to Mondragon.
18. **[`docs/20-member-investment-fund.md`](docs/20-member-investment-fund.md)**: Draft fund that lets members finance housing and worker-owned firms, North Carolina first.
19. **[`docs/21-startup-funding.md`](docs/21-startup-funding.md)**: Who could provide startup money, including accelerators, and terms that protect the mission.
20. **[`docs/22-open-verification.md`](docs/22-open-verification.md)**: How people with specialist knowledge, helped by AI, can answer and check open questions.
21. **[`docs/23-securities-counsel-brief.md`](docs/23-securities-counsel-brief.md)**: Briefing pack for a North Carolina securities lawyer on member investment.
22. **[`docs/24-scholar-capacity.md`](docs/24-scholar-capacity.md)**: How many scholars one health co-op can pay for and employ.
23. **[`docs/25-what-is-built.md`](docs/25-what-is-built.md)**: What the software does today and what is only proposed.
24. **[`docs/26-media-checklist.md`](docs/26-media-checklist.md)**: What to check before publishing the project's video and audio.
25. **[`docs/27-us-clinic-budget-options.md`](docs/27-us-clinic-budget-options.md)**: Three budgets for the US clinic, and what it would take to balance.
26. **[`docs/28-healthy-places-informed-members.md`](docs/28-healthy-places-informed-members.md)**: How surroundings shape health, and how members can help run a clinic.
27. **[`docs/29-opening-the-clinic.md`](docs/29-opening-the-clinic.md)**: What it costs to open the US clinic, and a smaller, safer start.
28. **[`docs/30-keeping-the-neighborhood-bistro.md`](docs/30-keeping-the-neighborhood-bistro.md)**: How neighbors could own the premises of local restaurants and shops, and when it helps.
29. **[`docs/31-for-funders.md`](docs/31-for-funders.md)**: What a funder's money could do, tested in good and bad economies.
30. **[`docs/32-co-op-housing-budget.md`](docs/32-co-op-housing-budget.md)**: Why co-op homes cost more at first, and what would change that.
31. **[`docs/33-shops-below-homes-above.md`](docs/33-shops-below-homes-above.md)**: Whether shop rent can make the homes above cheaper.
32. **[`docs/34-three-real-buildings.md`](docs/34-three-real-buildings.md)**: Real asking prices, and a quick test for any building.
33. **[`docs/35-a-building-that-could-work.md`](docs/35-a-building-that-could-work.md)**: Eleven homes above shops, for sale, and what it would take.
34. **[`docs/36-do-costs-outpace-rents.md`](docs/36-do-costs-outpace-rents.md)**: The question that decides whether co-op homes end up cheaper.
35. **[`docs/37-buying-together.md`](docs/37-buying-together.md)**: Who has tried it, what it saved, and how to start.
25. **[`docs/claims.yaml`](docs/claims.yaml)**: Each major claim and how well it is established.
26. **`feedback/`**: Shareable external reviews, findings, and follow-up records.

## Federation Schemas and Contribution

- **`docs/schemas/coop_federation.proto`** and **`docs/schemas/coop_federation.yaml`** describe the proposed gRPC and REST interfaces.
- **`LICENSE.md`** describes the MIT and CC BY-SA 4.0 licensing split.
- **`CONTRIBUTING.md`** documents contribution paths and review expectations.

## Integrated Downloaded Assets

- **`docs/assets/Open_Health_Co-op_Blueprint.pdf`**: 15-page visual blueprint.
- **`docs/assets/Open_Health_Co-op_Blueprint.pptx`**: Presentation edition of the blueprint.
- **[`docs/assets/When_Neighbors_Become_the_Medicine.pdf`](docs/assets/When_Neighbors_Become_the_Medicine.pdf)**: Five-page comic about the [health assembly](docs/46-convivial-health-assembly.md), with a page of corrections.
- **`economics/coop_model_v2_results.csv`**: YAML-driven ten-year bottom-up, claim, and deficit scenarios.
- **`economics/coop_simulation_results_repo_as_written.csv`**: Retained repo-as-written historical baseline.
- **`economics/sector_coop_economic_matrix.xlsx`**: Sector Guild Matrix and editable economic calculator.
- **`coop_network/lib/coop/economic_engine.ex`**: Elixir economic state machine implementing allocations, escrow, scholar vesting, patronage, and forfeiture.
- **`/co-op-explorer.html`**: Interactive economic simulator and regional guild explorer, served by the Phoenix app.
