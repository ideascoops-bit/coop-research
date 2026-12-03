# Open Health Co-op (`open-health-coop`)

> **A forkable legal, actuarial, clinical, and historical blueprint for community-owned healthcare cooperatives.**

## Integration

This directory is an integrated copy of the blueprint in
`wiggy-ideas/open-health-coop`. It complements the BEAM runtime modules and
`/economics` view in `coop_network`. `repomix-output.md` is a packed reference
snapshot; the original files in this directory are the canonical editable copy
within this repository.

## The Problem
Modern healthcare is strained by three misaligned incentives:
1. **Insurance & Administrative Bloat:** Third-party payers extract massive overhead while incentivizing reactive sick-care over prevention.
2. **Defensive Medicine & Malpractice Overhead:** Fear of nuclear jury verdicts drives up malpractice premiums and forces physicians to order unnecessary tests.
3. **Medical Education Debt & Brain Drain:** $200k–$300k+ in student loans forces young doctors, nutritionists, and researchers out of their home communities and into corporate hospital conglomerates.

## The Architecture
`open-health-coop` replaces top-down insurance and corporate hospital ownership with a **Multi-Stakeholder Cooperative** uniting **Patients**, **Practitioners (MDs, DOs, RDNs)**, and **Clinical Researchers**:

- **Entity Partitioning & Recourse Ring-Fencing (`legal/`):** Physicians operate as independent Professional LLCs (PLLCs) bound to a Management Services Organization (MSO) cooperative. Patients retain malpractice recourse against individual physician indemnity accounts and vested shares, while co-op clinics, equipment, and pooled funds remain legally insulated. Criminal acts or gross malice trigger automatic expulsion and 100% equity forfeiture.
- **Self-Insured Indemnity + Binding Arbitration (`economics/`):** Replaces commercial malpractice carriers with individual Physician Capital Accounts (which convert to physician retirement wealth if unused) paired with a wholesale group excess layer and standalone binding medical-legal arbitration.
- **The Co-op Health Corps (`legal/04-health-corps-contract.md`):** A dedicated percentage of member dues funds medical, nutrition, and research scholarships for local students in exchange for a 5-year post-training service commitment—anchoring talent in the community debt-free.
- **Proactive Health & Open Research (`operations/`):** Integrates primary care physicians, clinical nutritionists, and outcomes researchers under one roof to reverse chronic disease and publish open-source preventative protocols.
- **Interdisciplinary Grounding (`research/`):** Connects the model to Elinor Ostrom's commons governance, medieval civic medicine, 19th-century mutual aid lodges, and federated regional scaling.

## Repository Structure
```text
open-health-coop/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── config/
│   └── coop-parameters.yaml           # Declarative single source of truth for dues, caps, vesting
├── legal/
│   ├── 01-articles-and-bylaws.md      # Multi-stakeholder governance (Consumer, Practitioner, Researcher)
│   ├── 02-member-agreement.md         # Patient DPC membership, arbitration, covenant not to sue entity
│   ├── 03-practitioner-pllc-msa.md    # Independent PLLC agreement, indemnity accounts, criminal forfeiture
│   └── 04-health-corps-contract.md    # Student tuition sponsorship, service commitment, clawback terms
├── economics/
│   ├── actuarial-model.py             # Executable 10-year financial & cohort simulation
│   ├── malpractice-risk-pool.md       # Mechanics of Physician Capital Accounts + Captive Excess Layer
│   └── unit-economics-1000-families.md# Cash flow breakdown at 1,000-family scale
├── operations/
│   ├── clinical-research-workflow.md  # Daily care loop integrating MDs, Nutritionists, and Researchers
│   ├── outcome-metrics.yaml           # Biomarker & preventative health KPIs
│   └── data-governance-consent.md     # Local-first, patient-owned anonymized research data protocol
├── research/
│   ├── historical-precedents.md       # City-state guilds, Lodge Practice, regulatory capture post-mortems
│   └── civic-scaling-layers.md        # Multi-tier federation model (Neighborhood -> Region -> Global)
└── jurisdictions/
    ├── us-nc/                         # North Carolina overlay (DPC safe harbor, PLLC, King v. Bryant)
    └── eu-fr/                         # European / French overlay (SCIC multi-stakeholder co-op + Mutuelle)
```

## Quickstart
1. **Configure Parameters:** Edit `config/coop-parameters.yaml` to match your community's target family count, monthly dues, and tuition caps.
2. **Run the Actuarial Model:**
   ```bash
   python3 economics/actuarial-model.py
   ```
3. **Select or Fork a Jurisdictional Overlay:** Review `jurisdictions/us-nc/` or `jurisdictions/eu-fr/`, or submit a Pull Request for your state/country.
4. **Local Legal Review:** Have local healthcare and cooperative counsel review `legal/` templates prior to entity formation.

## License
- **Documentation, Legal Templates, & Research (`legal/`, `research/`, `operations/`, `jurisdictions/`):** Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0).
- **Simulation Code & Configuration Schemas (`economics/*.py`, `config/*.yaml`):** MIT License.
