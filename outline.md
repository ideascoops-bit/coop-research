# Open Guild Framework: Main Repository Specification

This document provides the foundational manifesto, architectural overview, directory layout, and deployment quickstart for the open-source repository.

## 1. Executive Manifesto: High-Tech Localism

The modern economy experiences structural friction across four essential human needs:

- Healthcare Access and Administrative Overhead: Third-party insurance billing and administrative friction consume 20% to 30% of revenue while driving practitioner burnout.
- Agricultural Stability and Food Security: Commodity market volatility and high debt load drain farm margins, driving soil depletion and rural decline.
- Housing Affordability and Land Stewardship: Institutional investment funds convert residential land into speculative assets, pricing out local workers.
- Talent Retention and Small Business Creation: Educational debt forces young talent out of small communities, while corporate benefits packages lock workers into corporate employment.

The Open Guild Framework resolves these failure modes through High-Tech Localism: combining closed-loop transaction economics with multi-stakeholder governance, open-source software, and local data sovereignty.

## 2. Core Architecture: The 4 Guild Pillars

The framework reorganizes regional economies into four self-reinforcing, community-owned pillars:

| Pillar | Retainer & Revenue Model | Primary Operations | Risk & Capital Reserve | Talent & Education Trust |
| :--- | :--- | :--- | :--- | :--- |
| **Healthcare Co-op** | $225/mo per family ($2.70M/yr per 1,000 families) | 62% ($1.67M) — PCPs, Nutritionists, Researchers | 14% Treasury + 8% Indemnity Escrow ($250k cap) | 12% ($324k) — 5 debt-free medical scholars/yr |
| **Agrarian Commons** | $180/mo organic farm share ($2.59M/yr per 1,200 households) | 58% ($1.50M) — Farmer salaries, agronomists | 18% Cold Storage + 8% Crop Loss Reserve Pool | 10% ($259k) — 4 agronomy scholars/yr |
| **Industrial Guild** | $15,000/mo shop retainer ($2.70M/yr across 150 workers) | 55% ($1.49M) — Machinists, engineers, toolmakers | 20% Tooling + 8% Warranty Reserve Pool | 12% ($324k) — 5 precision trade apprentices/yr |
| **Housing Commons** | $650/mo occupancy dues ($3.12M/yr per 400 housing units) | 45% ($1.40M) — Maintenance, green energy ops | 30% Solar/Roof + 12% Emergency Reserve Pool | 8% ($250k) — 3 green building scholars/yr |

## 3. Economic Allocation Mechanics

The cooperative operates as a rule-based transaction engine governed by a declarative allocation model:

- Clinical & Operational Care: 62%
- Equipment & Treasury Reserve: 14%
- Health Corps Education Trust: 12%
- Physician Indemnity Escrow: 8%
- Captive Excess Coverage: 4%

### Risk-to-Equity Overflow Rule

Unspent risk capital (8%) accumulates in individual practitioner escrow accounts capped at $250,000. Upon reaching the cap, annual contributions overflow directly into personal retirement equity.

### Subchapter T Patronage Split

Net annual operating surpluses are distributed according to cooperative patronage rules:

- 50% Consumer Rebates: Returned to members as cash credits or lower future dues.
- 35% Worker Dividends: Distributed to practitioners based on service hours and health outcome KPIs.
- 15% Unallocated Reserve: Retained in general treasury liquidity.

## 4. Legal Partitioning & Governance Shield

To comply with Corporate Practice rules and protect cooperative assets:

1. Asset Ring-Fencing: The cooperative acts strictly as a Management Services Organization (MSO). Physical clinic assets, real estate, and equipment remain legally insulated from individual clinical claims.
2. Tricameral Governance: Board representation is balanced across Class A (Consumers, 4 seats), Class B (Workers, 3 seats), and Class C (Researchers, 2 seats).

## 5. Repository Layout

- `config/coop-parameters.yaml`: Master configuration schema
- `legal/`: Articles, bylaws, member agreements, and MSO contracts
- `economics/`: Actuarial simulation scripts and unit economic matrices
- `engine/`: Distributed Elixir state machine and data sovereignty specifications
  - `engine/lib/coop/data_sovereignty/node_config.ex`: Layer 1 and Layer 2 node configuration
  - `engine/lib/coop/crypto/consent_manager.ex`: Member consent signature verification
  - `engine/lib/coop/accounting/patronage_engine.ex`: Revenue allocation calculations
  - `engine/lib/coop/economic_engine.ex`: Full economic state machine
- `coop_network/`: Runnable Elixir/OTP application
  - `mix.exs` and `mix.lock`: Phoenix application dependencies
  - `lib/`: Domain, server, persistence, economic, consent, and web modules
  - `test/`: ExUnit domain and economic-engine tests
  - `open_health_coop/`: Legal, economic, clinical, jurisdiction, and research blueprint
- `research/`: Historical precedents, scaling layers, and academic outlines
- `jurisdictions/`: State and national regulatory overlays
- `documents/`: PDF and presentation blueprint deliverables
- `economics/coop_simulation_results.csv`: Ten-year economic simulation scenarios
- `economics/sector_coop_economic_matrix.xlsx`: Editable sector and economic calculator workbook
- `web/co-op-explorer.html`: Interactive economic and guild explorer
- `docs/05-sector-legal-overlays.md`: Draft legal structures for agrarian, industrial, and housing cooperatives
- `docs/06-federation-protocol-schema.md`: Federation architecture and schema documentation
- `docs/07-academic-research-papers.md`: Working papers marked for peer review
- `schemas/coop_federation.proto`: Protocol Buffers v3 federation service schema
- `schemas/coop_federation.yaml`: OpenAPI 3.0.3 REST schema
- `LICENSE`: Dual licensing terms
- `CONTRIBUTING.md`: Contributor workflow and review guidance

## 6. Deployment Workflow

1. Configure parameters in config/coop-parameters.yaml.
2. Run python3 economics/actuarial-model.py to test the 10-year projection.
3. Review legal/01-articles-and-bylaws.md for governance terms.

## 7. Licensing

- Software Code & Schemas: MIT License.
- Legal Templates & Research: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
