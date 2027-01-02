# Open Guild Framework: High-Tech Localism

> **An Open-Source Research Framework for Cooperative Infrastructure, Mutual Aid, and Local Economic Sovereignty**

---

## Overview

The **Open Guild Framework** is a modular, rule-based architecture designed to restore economic self-determination to local communities. By replacing extractive corporate middlemen and bureaucratic administrative drag with transparent, automated software engines and multi-stakeholder governance, the framework enables towns and regions to build self-sustaining commons across **Healthcare**, **Agriculture**, **Manufacturing**, and **Housing**.

This repository is a **research and design framework** drawing on **Elinor Ostrom’s commons governance** and exploring cooperative economics, legal structures, and software. It is not a complete or launch-ready legal, financial, or technical package. The models and templates require validation, and several core questions remain open in [the feedback tracker](../feedback/findings.md).

### Status legend

- **Spec** — proposed architecture or behavior.
- **Draft** — working documentation or legal template that needs review.
- **Modeled** — represented by assumptions and calculations that need validation.
- **Implemented** — present in the repository code; this label does not imply production readiness.

---

## The 4-Pillar Guild Matrix

The framework addresses the four foundational pillars required to sustain a modern Western community:

| Pillar | Focus Area | Retainer & Reserve Mechanics | Core Economic Outcome |
| :--- | :--- | :--- | :--- |
| **Health Co-op** | Direct Primary Care & Proactive Health | $225/mo per family retainer; 8% allocated to self-insured indemnity escrow. | Eliminates 30% insurance billing bloat; unspent risk capital converts to physician retirement equity. |
| **Agrarian Commons** | Organic Farming & Regional Food | $180/mo farm share retainer; 18% equipment/cold-storage reserve. | Insulates farmers from commodity market crashes; delivers affordable organic food directly to members. |
| **Industrial Guild** | Precision Machining & Skilled Trades | $15k/mo shop retainer across 150 worker-owners; 20% CNC tooling reserve. | Provides solo artisans and fabricators with corporate-scale purchasing power while preserving 100% worker autonomy. |
| **Housing Commons** | Community Land Trusts (CLT) & LEHCs | $650/mo occupancy dues; 30% green energy & structural maintenance reserve. | Permanently removes land from speculative real estate markets, locking in generational housing affordability. |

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

1. **`README.md`**: Executive manifesto, matrix summary, and documentation index.
2. **`01-economic-engine.md`**: Dalio transaction equations, indemnity escrow cap, and Subchapter T dividend formulas.
3. **`02-legal-architecture.md`**: MSO legal ring-fencing, CPOM compliance, DPC safe harbor, and 9-seat tricameral bylaws.
4. **`03-historical-postmortem.md`**: Analysis of 19th-century mutual aid lodge failures and Ostrom's 3-tier nested subsidiarity.
5. **`04-local-ai-sovereignty.md`**: Proposed design for local data control and AI. Mostly not built; see document 25.
6. **`coop_network/`**: Runnable Elixir/OTP application with Phoenix views, the economic engine, data-sovereignty modules, and the integrated Open Health Co-op blueprint.
7. **`docs/05-sector-legal-overlays.md`**: Draft Agrarian Commons, Industrial Guild, and Housing Commons legal structures.
8. **`docs/06-federation-protocol-schema.md`**: Layer 2 federation design and schema references.
9. **`docs/07-academic-research-papers.md`**: Three working papers for academic review.
10. **`docs/10-culinary-and-artisan-guild-mso.md`**: Draft culinary and artisan guild MSO architecture covering shared kitchen operations, local supply chains, financial flows, and a sample service agreement.
11. **`docs/11-hsa-hdhp-coop-framework.md`**: Draft HSA/HDHP framework; eligibility, eligible expenses, and deductible credit require current tax and plan review.
12. **`docs/decisions/0002-subchapter-t-and-patronage.md`**: Draft decision record on cooperative patronage accounting and tax questions.
13. **`docs/13` to `docs/15`**: Draft French overlay covering expat health, professional and investor members, and regional impact; contains known legal and financial conflicts.
14. **[`docs/16-mathematical-model.md`](16-mathematical-model.md)**: Model of whether co-ops can spread, lower living costs and shift wealth.
15. **[`docs/17-blueprint-library.md`](17-blueprint-library.md)**: The map: every blueprint, its dependencies, build order and test status.
16. **[`docs/18-protective-charter.md`](18-protective-charter.md)**: Draft clauses that turn past failures into binding rules.
17. **[`docs/19-historical-evidence.md`](19-historical-evidence.md)**: What worked, what failed and what transfers, from Athens to Mondragon.
18. **[`docs/20-member-investment-fund.md`](20-member-investment-fund.md)**: Draft fund that lets members finance housing and worker-owned firms, North Carolina first.
19. **[`docs/21-startup-funding.md`](21-startup-funding.md)**: Who could provide startup money, including accelerators, and terms that protect the mission.
20. **[`docs/22-open-verification.md`](22-open-verification.md)**: How people with specialist knowledge, helped by AI, can answer and check open questions.
21. **[`docs/23-securities-counsel-brief.md`](23-securities-counsel-brief.md)**: Briefing pack for a North Carolina securities lawyer on member investment.
22. **[`docs/24-scholar-capacity.md`](24-scholar-capacity.md)**: How many scholars one health co-op can pay for and employ.
23. **[`docs/25-what-is-built.md`](25-what-is-built.md)**: What the software does today and what is only proposed.
24. **[`docs/26-media-checklist.md`](26-media-checklist.md)**: What to check before publishing the project's video and audio.
25. **[`docs/27-us-clinic-budget-options.md`](27-us-clinic-budget-options.md)**: Three budgets for the US clinic, and what it would take to balance.
26. **[`docs/28-healthy-places-informed-members.md`](28-healthy-places-informed-members.md)**: How surroundings shape health, and how members can help run a clinic.
27. **[`docs/29-opening-the-clinic.md`](29-opening-the-clinic.md)**: What it costs to open the US clinic, and a smaller, safer start.
28. **[`docs/30-keeping-the-neighborhood-bistro.md`](30-keeping-the-neighborhood-bistro.md)**: How neighbors could own the premises of local restaurants and shops, and when it helps.
29. **[`docs/31-for-funders.md`](31-for-funders.md)**: What a funder's money could do, tested in good and bad economies.
30. **[`docs/32-co-op-housing-budget.md`](32-co-op-housing-budget.md)**: Why co-op homes cost more at first, and what would change that.
31. **[`docs/33-shops-below-homes-above.md`](33-shops-below-homes-above.md)**: Whether shop rent can make the homes above cheaper.
32. **[`docs/34-three-real-buildings.md`](34-three-real-buildings.md)**: Real asking prices, and a quick test for any building.
33. **[`docs/35-a-building-that-could-work.md`](35-a-building-that-could-work.md)**: Eleven homes above shops, for sale, and what it would take.
34. **[`docs/36-do-costs-outpace-rents.md`](36-do-costs-outpace-rents.md)**: The question that decides whether co-op homes end up cheaper.
35. **[`docs/37-buying-together.md`](37-buying-together.md)**: Who has tried it, what it saved, and how to start.
36. **[`docs/38-neighbors-who-did-it.md`](38-neighbors-who-did-it.md)**: Neighbors who bought a building, and 14 years of results.
37. **[`docs/39-casebook.md`](39-casebook.md)**: Real cases from around the world, including failures.
38. **[`docs/40-how-to-pitch-it.md`](40-how-to-pitch-it.md)**: A two-minute pitch, hard questions and honest answers.
39. **[`docs/41-what-usually-goes-wrong.md`](41-what-usually-goes-wrong.md)**: Ten checks before buying, each from a real failure or close call.
40. **[`docs/42-a-town-like-a-food-forest.md`](42-a-town-like-a-food-forest.md)**: The whole idea: how co-ops could feed each other like plants in a forest.
41. **[`docs/43-how-one-building-helps-the-next.md`](43-how-one-building-helps-the-next.md)**: How rent from older buildings helps new ones start, and how far it really goes.
42. **[`docs/44-open-educational-engine-and-ethical-coop-framework.md`](44-open-educational-engine-and-ethical-coop-framework.md)**: How open plans, videos and fair contribution records could help people start small businesses together.
43. **[`docs/45-what-a-shared-kitchen-costs.md`](45-what-a-shared-kitchen-costs.md)**: What a shared kitchen costs, what it saves, and why some fail.
44. **[`docs/46-convivial-health-assembly.md`](46-convivial-health-assembly.md)**: Neighbors who meet each week to look after health together, what the evidence says, and who gets the savings.
45. **[`docs/47-working-through-a-french-co-op.md`](47-working-through-a-french-co-op.md)**: How to work for yourself inside a co-op in France, what you keep, and what newcomers must check first.
46. **[`docs/48-retiring-into-something.md`](48-retiring-into-something.md)**: How towns can make room for older people's skills, what the health evidence says, and how an owner can sell to the workers.
47. **[`docs/49-main-street-tools.md`](49-main-street-tools.md)**: What Main Street groups could try beyond festivals and signs, and how to question a development offer.
48. **[`docs/50-owning-a-share-and-passing-it-on.md`](50-owning-a-share-and-passing-it-on.md)**: What a co-op share is worth when you retire or die, and how states could plan for local ownership.
25. **[`docs/claims.yaml`](claims.yaml)**: Each major claim and how well it is established.

## Federation Schemas and Contribution

- **`schemas/coop_federation.proto`** and **`schemas/coop_federation.yaml`** describe the proposed gRPC and REST interfaces.
- **`LICENSE.md`** describes the MIT and CC BY-SA 4.0 licensing split.
- **`CONTRIBUTING.md`** documents contribution paths and review expectations.

## Integrated Downloaded Assets

- **`assets/Open_Health_Co-op_Blueprint.pdf`**: 15-page visual blueprint.
- **`assets/Open_Health_Co-op_Blueprint.pptx`**: Presentation edition of the blueprint.
- **`assets/When_Neighbors_Become_the_Medicine.pdf`**: Five-page comic about the health assembly, with a page of corrections.
- **`economics/coop_model_v2_results.csv`**: YAML-driven ten-year bottom-up, claim, and deficit scenarios.
- **`economics/coop_simulation_results_repo_as_written.csv`**: Retained repo-as-written historical baseline.
- **`economics/sector_coop_economic_matrix.xlsx`**: Sector Guild Matrix and editable economic calculator.
- **`../coop_network/lib/coop/economic_engine.ex`**: Elixir economic state machine implementing allocations, escrow, scholar vesting, patronage, and forfeiture.
- **`/co-op-explorer.html`**: Interactive economic simulator and regional guild explorer, served by the Phoenix app.
