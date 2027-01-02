# European / French Expat & Retiree Health Cooperative Architecture (`EU-FR` Overlay)

> **Status: Draft, with known conflicts.** Some legal and financial claims below are
> contradicted by this repository or by outside sources. See entries C-20 to C-29 in
> [`claims.yaml`](claims.yaml) and the
> [2026-12-26 review](../feedback/2026-12-26-thesis-model-and-french-overlay-review.md).

The European and French Jurisdictional Overlay (`EU-FR`) defines the legal, actuarial, and operational specifications for establishing community-owned health cooperatives tailored for foreign retirees and long-term expatriates residing in France. Across regions such as Nouvelle-Aquitaine, Occitanie, Normandy, and Provence-Alpes-Côte d'Azur, an estimated 250,000 to 400,000 foreign retirees face systemic administrative friction, language barriers, and substantial out-of-pocket surcharges for specialized care.

By deploying a multi-stakeholder cooperative entity that operates as a self-owned private billing network and supplemental health mutual, this model achieves a dual economic purpose: it completely eliminates administrative strain on France's statutory public health insurance system (*Assurance Maladie*) while providing foreign retirees with predictable, low-friction, high-quality healthcare delivery.

---

> **New on 2027-01-01: wait before counting members.** By 1 July 2027, France will charge some residents who do not work a monthly amount
> for public health cover. Many of the retirees in this plan could owe it. The limit for 2027 is €611.25 a month each, or up to €14,670 a
> year for a couple, against €3,000 for this co-op. The real amount awaits a decree. Paying the co-op does not replace the charge.
> [Guide 47](47-working-through-a-french-co-op.md#the-new-monthly-health-charge) has the details.

## 1. The Dual-Benefit Macroeconomic Framework

Traditional approaches to expat healthcare rely on either expensive commercial international private medical insurance (IPMI) or direct navigation of the complex French public reimbursement system. The cooperative guild architecture replaces these friction points through a mutualized local care engine that benefits both the host country and the expat community.

```text
┌────────────────────────────────────────────────────────────────────────┐
│                   STATUTORY FRENCH PUBLIC SYSTEM                       │
│                     (Assurance Maladie / CPAM)                         │
│  - Catastrophic Hospitalization & Statutory Base Coverage (70%)        │
│  - Zero Financial Drain: Co-op Members Self-Fund Supplemental Costs    │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ Integrated Parallel Co-op Layer
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│         COOPERATIVE HEALTH ENGINE (SCIC / MSP + MUTUELLE)              │
│  - Class A: Expat Retirees (Dues Pool: €250/mo per Household)           │
│  - Class B: Bilingual French Practitioners (Salaried / Retained)       │
│  - Direct Billing: Reimburses Secteur 2/3 Surcharges & Preventative Care │
└────────────────────────────────────────────────────────────────────────┘
```

### Unburdening the Statutory Public System
Foreign retirees often utilize public emergency facilities or general practitioner clinics for routine primary care and administrative coordination, creating un-reimbursed bottlenecks in rural prefectures. The cooperative model absorbs 100% of routine primary care, preventative metabolic tracking, clinical nutrition, and care coordination within a privately funded cooperative membership pool. Statutory public insurance (*Caisse Primaire d'Assurance Maladie*, or CPAM) remains responsible only for baseline catastrophic inpatient care, preserving public tax revenues.

### Streamlining Care for Expat Members
For expat retirees, navigating French medical billing involves managing out-of-sector physician fee surcharges (*dépassements d'honoraires* under *Secteur 2* and *Secteur 3* designations), translating medical records, and processing complex paper claim reimbursements (*feuilles de soins*). The cooperative MSO provides turnkey bilingual administrative staff, automated direct practitioner reimbursement, and integrated preventative care covered entirely under a single monthly retainer.

---

## 2. Multi-Stakeholder Legal Structure (`SCIC` & `SCE`)

Under French law, the cooperative is incorporated as a **`SCIC` (*Société Coopérative d'Intérêt Collectif*, created by Law No. 2001-624 of 17 July 2001)**. At the pan-European level, cross-border chapters utilize the **`SCE` (*Societas Cooperativa Europaea*, Council Regulation EC No 1435/2003)**.

The `SCIC` model natively supports multi-stakeholder governance, legally binding three distinct member classes into a democratic, one-member, one-vote corporate entity:

```text
                               ┌──────────────────────────────────┐
                               │     SCIC BOARD OF DIRECTORS      │
                               │  (9 Seats / One-Member, One-Vote)│
                               └────────────────┬─────────────────┘
                                                │
         ┌──────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                      ▼                                      ▼
┌─────────────────────────┐            ┌─────────────────────────┐            ┌─────────────────────────┐
│   CLASS A: CONSUMERS    │            │   CLASS B: WORKERS      │            │   CLASS C: STEWARDS     │
│  4 Seats (44.4% Vote)   │            │  3 Seats (33.3% Vote)   │            │  2 Seats (22.2% Vote)   │
│ Expat Retirees & Families│            │ French GPs, Specialists,│            │ Local Municipalities,   │
│ Dues & Preventative Care│            │ Nurses & Care Staff     │            │ Health Corps Scholars   │
└─────────────────────────┘            └─────────────────────────┘            └─────────────────────────┘
```

### Governance Distribution
1. **Class A — Consumer Members (Expat Retirees & Households)**: Enrolled members who contribute monthly dues. Class A elects four (4) of the nine board seats, ensuring patient priorities shape operational policies without allowing consumer majorities to strip clinical capital reserves.
2. **Class B — Worker Members (French Physicians & Care Staff)**: Salaried primary care doctors (*médecins traitants*), bilingual nurses, nutritionists, and administrative coordinators. Class B elects three (3) board seats, guaranteeing clinical autonomy and fair working conditions.
3. **Class C — Research & Stewardship Members (Communes & Scholars)**: Representatives from local municipal councils (*mairies*), regional public health agencies, and sponsored medical students (*Boursiers de Santé*). Class C elects two (2) board seats, maintaining institutional alignment with regional health planning.

---

## 3. Dual-Payer Integration & Direct Billing Infrastructure

The cooperative entity operates physically as a **`Maison de Santé Pluriprofessionnelle` (MSP)** paired digitally and financially with a **cooperative *Mutuelle***.

```text
[ Expat Retiree Member Receives Specialist Care / Preventative Diagnostics ]
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│            DIRECT CO-OP BILLING & TÉLÉTRANSMISSION GATEWAY              │
│  - Statutory Portion (70% Tariff): Billed via Carte Vitale to CPAM     │
│  - Excess / Secteur 2 Surcharge: Billed Directly to Co-op MSO System   │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
[ French Practitioner Paid 100% Instantly at Point of Care (Zero Patient Co-pay) ]
```

### Direct Billing Operations
* **Carte Vitale & Télétransmission Alignment**: Participating French practitioners process the statutory 70% base tariff directly through the national electronic billing system (*Télétransmission*) using the patient's *Carte Vitale*.
* **Co-op Direct Surcharge Clearance**: For out-of-sector surcharges (*dépassements d'honoraires*) or non-reimbursed preventative services (such as advanced metabolic panels, clinical nutrition, and home monitoring equipment), the physician's billing terminal routes claims directly to the co-op's MSO API.
* **Instant Clinician Settlement**: The co-op settles practitioner claims within 48 hours, eliminating the 30-to-90-day commercial insurance reimbursement lag and incentivizing top French doctors to join the co-op network.

---

## 4. 10-Year Actuarial Financial Model

### Budget: two GPs

The first version of this plan had four GPs. Adding up the costs showed a yearly loss, so on
2026-12-26 the project chose two.

<!-- french:start -->
| A year | First version | Chosen plan |
|---|---:|---:|
| GPs | 4 | 2 |
| Members' dues | €3,000,000 | €3,000,000 |
| Salaries | -€1,085,000 | -€575,000 |
| Employer charges and salary tax | -€590,969 | -€312,889 |
| Rent, equipment and other running costs | -€718,272 | -€380,524 |
| Reserve, bursaries, escrow and insurance (38%) | -€1,140,000 | -€1,140,000 |
| **Left for specialist fees** | **-€534,240** | **€591,587** |
| Per household | -€534 | €592 |

- Employer charges and salary tax add **54%** to salaries.
- Members would need about **1.1 full-time GPs**, at the median of 1,481 patients each in French health centres.
- Consultation fees could add up to **€116,945** a year (3,898 visits at €30). They are not counted above.
<!-- french:end -->

**What it means:** two GPs cover the members, leave money for specialist fees, and let one be away.
Each would have about 850 patients, so there is room for longer appointments.

**What it leaves out:**
- Consultation fees. About 80% of French health centres' funding comes from fees, so an approved
  clinic could do better than this. The State normally pays 70%; patients or their top-up
  insurance pay the rest.
- Whether the co-op may pay members' specialist fees at all, which is a question for counsel (C-27).

**How sure we are:** payroll rates are for 2026, from published rate tables. Other running costs
use the national pattern, where staff are about 70% of costs
([government inspectors' report, 2024](https://www.vie-publique.fr/files/rapport/pdf/297303.pdf)).
Salaries are this document's own, and household size is assumed. The same report found that only a
third of health centres covered their costs in 2022. Change any figure in
`economics/french_budget.yaml`.

The financial model is driven by a deterministic allocation vector ($\vec{\alpha}$) applied to member dues. At a baseline scale of **1,000 expat retiree households** contributing **€250 per month** (€3,000/year per household = **€3,000,000 gross annual revenue**), funds are routed into five segregated functional accounts:

$$\text{Gross Annual Revenue } (R) = N_{\text{families}} \times D_{\text{monthly}} \times 12 = 1,000 \times €250 \times 12 = €3,000,000$$

$$\vec{\alpha} = \begin{bmatrix} \alpha_{\text{clinical\_ops}} \\ \alpha_{\text{treasury}} \\ \alpha_{\text{health\_corps}} \\ \alpha_{\text{indemnity}} \\ \alpha_{\text{excess}} \end{bmatrix} = \begin{bmatrix} 0.62 \\ 0.14 \\ 0.12 \\ 0.08 \\ 0.04 \end{bmatrix}$$

### Functional Allocations (€3,000,000 Annual Gross Revenue)
* **Clinical & Practitioner Operations ($C = 0.62 R = €1,860,000$)**: Funds 2 full-time bilingual French GPs (€180,000/yr base salary each), 1 clinical nutritionist (€85,000/yr), 2 care coordinators (€65,000/yr each), specialist fee reimbursement pools, and facility rent.
* **Equipment & Treasury Reserve ($T = 0.14 R = €420,000$)**: In-house point-of-care ultrasound, lab diagnostic gear, and liquidity buffer compounding at 4% annual interest.
* **Health Bursary Trust / *Bourses de Santé* ($H = 0.12 R = €360,000$)**: Fully sponsors 5 local French medical students per year (€65,000/yr tuition and living stipend) in exchange for a 5-year post-residency service commitment inside the co-op clinic.
* **Physician Risk Escrow Accounts ($I = 0.08 R = €240,000$)**: €60,000/yr for each of the 2 GPs, into segregated self-insured indemnity accounts capped at €250,000 per doctor. The other €120,000/yr is spare (see below).
* **Catastrophic Excess Insurance Umbrella ($E = 0.04 R = €120,000$)**: Group wholesale reinsurance policy covering catastrophic inpatient claims above primary retentions.

### 10-Year Financial Simulation (1,000 households, €250 a month, two GPs)

<!-- french10:start -->
| Year | Treasury reserve | Bursary money paid in, total | Malpractice fund, each GP | Retirement money, each GP | Spare escrow money, total | Left for specialist fees that year | Same, if costs rise 3% a year and dues do not |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | €420,000 | €360,000 | €60,000 | €0 | €120,000 | €591,587 | €591,587 |
| 2 | €856,800 | €720,000 | €122,400 | €0 | €240,000 | €591,587 | €553,535 |
| 3 | €1,311,072 | €1,080,000 | €187,296 | €0 | €360,000 | €591,587 | €514,341 |
| 4 | €1,783,515 | €1,440,000 | €250,000 | €4,788 | €480,000 | €591,587 | €473,971 |
| 5 | €2,274,855 | €1,800,000 | €250,000 | €74,979 | €600,000 | €591,587 | €432,390 |
| 6 | €2,785,850 | €2,160,000 | €250,000 | €147,979 | €720,000 | €591,587 | €389,562 |
| 7 | €3,317,284 | €2,520,000 | €250,000 | €223,898 | €840,000 | €591,587 | €345,449 |
| 8 | €3,869,975 | €2,880,000 | €250,000 | €302,854 | €960,000 | €591,587 | €300,012 |
| 9 | €4,444,774 | €3,240,000 | €250,000 | €384,968 | €1,080,000 | €591,587 | €253,213 |
| 10 | €5,042,565 | €3,600,000 | €250,000 | €470,366 | €1,200,000 | €591,587 | €205,009 |
<!-- french10:end -->

Savings earn an assumed 4% a year. Dues and costs stay level, except in the last column.

**Two decisions this opens:**

1. **The spare escrow money, €120,000 a year.** Two GPs need half the malpractice money that four
   did. Members could lower dues by €10 a month, pay more specialist fees or build reserves.
2. **The bursary fund looks too large.** If every GP job went to a returning scholar who served five
   years, two jobs would take only four scholars every ten years, not five new students a year.
   The fund could be smaller, or train nurses and doctors for other clinics too. See
   [the same problem in the US plan](24-scholar-capacity.md).

---

## 5. Mitigating Rural Care Deserts (*Déserts Médicaux*)

Many foreign retirees settle in picturesque rural departments (e.g., Dordogne, Gers, Var) that suffer from severe shortages of primary care doctors—known in France as *déserts médicaux*.

```text
[ Co-op Health Bursary Trust (€360,000/yr Allocation) ]
                           │
                           ▼
[ Sponsors 5 Local French Medical Students (€65,000/yr per Student) ]
                           │
                           ▼
[ Student Completes 5-Year Post-Residency Service Commitment in Co-op ]
                           │
        ┌──────────────────┴──────────────────┐
        ▼                                     ▼
[ 20%/yr Loan Principal Forgiveness ]   [ 20%/yr Co-op Equity Vesting ]
```

### The *Bourses de Santé Coopérative* Pipeline
* **Targeted Scholarships**: The co-op channels 12% of gross revenue (€360,000/year) into a dedicated Bursary Trust, sponsoring five local medical and nursing students per year with €65,000 annual stipends.
* **Service Commitment**: In exchange, scholars sign a 5-year service agreement to practice inside the regional co-op clinic upon graduation.
* **Dual Vesting & Community Retention**: For each completed service year, 20% of the scholar's educational funding is forgiven, while an equivalent amount vests as Class B co-ownership equity. Upon Year 5 completion, the doctor is 100% debt-free and holds full co-op equity, permanently anchoring healthcare talent in rural communities.

---

## 6. SCIC Surplus Distribution & Zero-Tolerance Recourse

Under French `SCIC` cooperative legislation, net operating surpluses are not distributed to outside investors. Instead, surpluses are allocated according to statutory multi-stakeholder formulas:

```text
                               ┌──────────────────────────────────┐
                               │    NET OPERATING SURPLUS (S_net) │
                               └────────────────┬─────────────────┘
                                                │
         ┌──────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                      ▼                                      ▼
┌─────────────────────────┐            ┌─────────────────────────┐            ┌─────────────────────────┐
│  50% MEMBER REBATES     │            │ 35% WORKER DIVIDENDS    │            │ 15% IMPARTIBLE RESERVE  │
│ Returned to Expat       │            │ Distributed to French   │            │ Retained Permanently in │
│ Members as Dues Credits │            │ Doctors & Care Staff    │            │ Co-op Capital Treasury  │
└─────────────────────────┘            └─────────────────────────┘            └─────────────────────────┘
```

### Criminal Carve-Out & Automatic Forfeiture
To protect the co-op's physical assets and clinical reputation:
1. **Self-Executing Termination**: Any member or practitioner convicted of gross medical negligence, intentional fraud, billing falsification, or criminal misconduct faces immediate, automated expulsion.
2. **Equity Sweep**: Upon termination for cause, 100% of the offending party's vested equity and escrow reserves are forfeited to the co-op treasury for zero consideration, creating a powerful self-policing mechanism.

---

## 7. GDPR Compliance & Data Sovereignty

Operating in France requires strict adherence to European Union General Data Protection Regulation (GDPR) rules regarding Sensitive Health Data (*Données de Santé*, Article 9 GDPR).

* **Local-First Architecture**: Member biometric records, diagnostic logs, and medical histories are stored on local, encrypted co-op server infrastructure hosted inside France on HDS-certified (*Hébergeur de Données de Santé*) servers.
* **Cryptographic Member Ownership**: Members hold individual encryption keys. No patient data can be sold, transferred, or monetized by third parties.
* **Revocable Research Opt-in**: Members may voluntarily opt-in to anonymized civic research initiatives (such as longitudinal metabolic studies), retaining the right to revoke data consent at any time with a single click.
