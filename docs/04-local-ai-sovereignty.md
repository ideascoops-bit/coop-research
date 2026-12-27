# 04. Architectural Specification: Local AI & Data Sovereignty Layer

> **Status: Proposed design.** Most of what follows is not built, including encryption,
> zero-knowledge proofs, differential privacy, mutual TLS and local AI. See
> [what is built](25-what-is-built.md).

## 1. Strategic Imperative: High-Tech Localism vs. AI Centralization

The rapid acceleration of artificial intelligence presents a profound structural fork for local communities. Unchecked, centralized AI frameworks concentrate cognitive infrastructure, data ownership, and financial yield into institutional monopolies. This centralizing force drains financial capital and technical talent out of regional municipalities, compounding local brain drain while displacing skilled practitioners across clinical care, agriculture, and precision trades.

To prevent communities from becoming passive data sources for proprietary models, the Open Health Co-op framework proposes High-Tech Localism as a draft architecture. Under this paradigm, decentralized AI and machine learning tools may operate as community-owned public utilities.

By executing local-first inference engines directly on distributed Elixir and BEAM infrastructure, a cooperative might capture productivity gains. The resulting financial routing is a modeled proposal, not evidence that Subchapter T patronage rebates, dues reductions, or education-trust benefits have been established under tax or contract law.

```elixir
defmodule Coop.DataSovereignty.NodeConfig do
  @moduledoc """
  Declarative node configuration for local-first data sovereignty
  and edge AI inference runtime.
  """

  @type t :: %__MODULE__{
          node_id: String.t(),
          layer: :layer1_neighborhood | :layer2_regional,
          encryption_algorithm: String.t(),
          local_inference_enabled: boolean()
        }

  defstruct node_id: nil,
            layer: :layer1_neighborhood,
            encryption_algorithm: "AES-256-GCM-HKDF",
            local_inference_enabled: true
end
```

The data governance architecture ensures that biometric logs, clinical research records, and community health metrics remain strictly encrypted at rest and in transit. Members hold revocable cryptographic consent keys, enforcing absolute data sovereignty.

If aggregate, anonymized research data is licensed for clinical model training, the resulting financial yield is directed into the Health Corps Education Trust, ensuring that community intelligence directly funds local educational equity.

## 2. Architectural Overview: BEAM-Powered Federated Node Mesh

The system scales across three distinct enterprise tiers modeled on Elinor Ostrom's commons governance framework, ensuring high-trust local accountability alongside regional capital efficiency.

### 2.1 Ostrom Subsidiarity Layer Mapping

The structural partitioning between local neighborhood clinics, regional capital federations, and open-source global code repositories resolves the traditional tension between personal intimacy and institutional scale.

| Architecture Tier | Geographic & Demographic Scope | Node Deployment Model | Primary Operational Responsibilities |
| :--- | :--- | :--- | :--- |
| **Layer 1: Neighborhood Co-op** | ~1,000 member families | Primary local BEAM cluster | Direct primary care telemetry, local-first encrypted storage, real-time patient consent management, and low-latency edge AI inference |
| **Layer 2: Regional Federation** | 10-20 neighborhood co-ops (10,000-20,000 families) | Proposed federated regional node mesh | Potential co-owned heavy capital assets and regional trial synthesis; any shared risk pool remains conceptual and requires insurance, legal, and actuarial validation |
| **Layer 3: Global Open Commons** | Worldwide cooperative network | Public version-controlled repositories | Open-source distribution of legal bylaws, BEAM engine code, actuarial models, and validated preventative healthcare schemas |

### 2.2 BEAM Distributed Concurrency Mechanics

Elixir and the Erlang Virtual Machine (BEAM) provide the foundational substrate for this federated mesh. BEAM's actor model isolates each cooperative domain into lightweight, concurrent processes:

1. **Process Isolation & Fault Tolerance**: Every patient consent registry, local AI model execution process, and indemnity account runs within an isolated GenServer. Internal process crashes are localized and immediately restored by supervision trees without disrupting node cluster stability.
2. **Distributed Clustering**: Layer 1 nodes maintain encrypted Erlang distribution links to form Layer 2 regional clusters. Node-to-node communication uses TLS with mutual certificate authentication (mTLS), ensuring secure message passing across municipal boundaries.
3. **Low-Latency Edge Execution**: High-throughput message queues, Erlang port drivers, and Nx numerical Elixir bindings allow local AI models to run directly alongside core operational state ledgers.

## 3. Local-First Data Sovereignty & Cryptographic Consent Layer

The cooperative enforces a strict local-first data architecture. Patient records, biomarker logs, and clinical trial results reside in local encrypted databases, such as SQLite with SQLCipher or encrypted RocksDB, rather than third-party cloud servers.

### 3.1 Cryptographic Key Hierarchy and Consent Flow

Data access is governed by a multi-tier cryptographic key structure. All member telemetry is encrypted at rest using AES-256-GCM with keys derived via HKDF (HMAC-based Extract-and-Expand Key Derivation Function).

```elixir
defmodule Coop.Crypto.ConsentManager do
  @moduledoc """
  Manages member-controlled cryptographic consent keys and granular authorization.
  """

  @doc """
  Verifies member cryptographic signature for research cohort opt-in.
  """
  @spec verify_consent(binary(), binary(), binary()) ::
          {:ok, boolean()} | {:error, term()}
  def verify_consent(public_key, consent_payload, signature) do
    case :crypto.verify(
           :eddsa,
           :none,
           consent_payload,
           signature,
           [public_key, :ed25519]
         ) do
      true -> {:ok, true}
      false -> {:ok, false}
    end
  end
end
```

The consent management protocol enforces three operational directives:

- **Granular Opt-In Protocol**: Members exercise explicit, revocable consent over their anonymized data. Opting out of research cohorts does not restrict access to core Direct Primary Care (DPC) or clinical nutrition services.
- **Zero-Knowledge Aggregation**: When Layer 2 regional nodes aggregate telemetry for population health studies, queries are processed using cryptographic zero-knowledge proofs (ZKPs) and differential privacy noise parameters epsilon and delta, preventing individual patient re-identification.
- **Monetization Reciprocity**: If external entities license validated, anonymized datasets or open preventative protocols, 100% of licensing revenues are deposited directly into the Health Corps Education Trust.

## 4. Private Local AI Model Execution & Utility Infrastructure

To maintain complete technological independence, the cooperative runs private, open-weights AI models directly within Layer 1 and Layer 2 nodes. These local models assist clinicians with diagnostic screening, administrative automated coding, and personalized nutrition protocol design.

### 4.1 Local AI Execution Stack Architecture

The technical execution stack bridges high-level user interfaces down to raw host hardware acceleration without transmitting data across external cloud networks.

| Software Layer | Technical Implementation | Functional Role in Cooperative Engine |
| :--- | :--- | :--- |
| Application & Interface | Phoenix Framework & LiveView | Real-time web dashboards, member consent interfaces, and clinician workspace |
| Numerical Processing | Nx (Numerical Elixir) | High-performance tensor operations and mathematical transformation pipelines |
| Compiler & Binding | EXLA (XLA Compiler Binding) | Compiles numerical Elixir functions down to optimized host machine code |
| Hardware Acceleration | Local GPU / NPU / Apple Metal | On-premise hardware execution of local machine learning model weights |
| Encrypted Storage | Open-weights binary storage | Local encrypted disk storage housing open-weights LLMs and vision models |

### 4.2 Operational Workflow for Local Inference

1. **Telemetry Ingestion**: Patient biomarker logs and clinical notes enter the Layer 1 node via local encrypted channels.
2. **Context Assembly**: The local BEAM process retrieves member-approved context from the local encrypted database.
3. **Inference Execution**: Nx and EXLA execute tensor operations on local hardware accelerators without transmitting data over external networks.
4. **Clinical Verification**: Generated insights, such as longitudinal insulin resistance reversal tracking, are presented to the treating physician as decision-support recommendations. Independent clinical judgment remains with the practitioner PLLC.

## 5. Economic Value Capture & Patronage Dividend Routing

The integration of local AI infrastructure directly reinforces the cooperative's master financial engine. By eliminating corporate software licensing fees and administrative overhead, productivity gains enhance net operational surpluses.

### 5.1 Master Revenue Allocation Vector

Gross annual revenue \(R\) from 1,000 member families with monthly dues of \(\$225\) is \(\$2{,}700{,}000\) per year. Revenue is routed across five declarative buckets:

$$
\vec{\alpha}
=
\begin{bmatrix}
\alpha_{\text{clinical}}\\
\alpha_{\text{treasury}}\\
\alpha_{\text{health corps}}\\
\alpha_{\text{indemnity}}\\
\alpha_{\text{excess}}
\end{bmatrix}
=
\begin{bmatrix}
0.62\\
0.14\\
0.12\\
0.08\\
0.04
\end{bmatrix}
$$

```elixir
defmodule Coop.Accounting.PatronageEngine do
  @moduledoc """
  Calculates modeled allocation vectors; it does not determine tax-qualified patronage.
  """

  @allocation_vector %{
    clinical_ops: 0.62,
    treasury_reserve: 0.14,
    health_corps: 0.12,
    indemnity_escrow: 0.08,
    excess_insurance: 0.04
  }

  @spec calculate_allocations(number()) :: map()
  def calculate_allocations(gross_revenue) do
    Map.new(@allocation_vector, fn {key, percentage} ->
      {key, gross_revenue * percentage}
    end)
  end
end
```

### 5.2 Financial Allocation Breakdown at Baseline Scale

- **Clinical & Research Operations (62%)**: Compensates 4 primary care physicians at $260,000 each, 2 clinical nutritionists at $95,000 each, 1 clinical outcomes researcher at $110,000, 3 care coordinators at $75,000 each, and $109,000 in clinic overhead.
- **Equipment & Treasury Reserve (14%)**: Funds point-of-care diagnostic equipment, local server node hardware, and liquidity reserves.
- **Health Corps Education Trust (12%)**: The modeled $324,000 annual allocation covers four $65,000 scholar-years per year. The number of overlapping five-year commitments and their continuing funding remain to be modeled.
- **Physician Indemnity Escrow (8%)**: Deposits $54,000 per year into each physician's escrow account. Accounts cap at $250,000; overflow compounds into physician retirement equity.
- **Proposed Malpractice Excess Liability (4%)**: An illustrative allocation toward possible professional-liability excess coverage. No policy or purchasing pool is established; coverage, limits, and premiums require broker, actuarial, and legal review.

### 5.3 Proposed Surplus Allocation (Tax Review Required)

Net operating surpluses are allocated in this scenario using the proposed
accounting split below. Eligibility, patronage basis, notice and payment
requirements, and tax treatment remain subject to cooperative-tax review:

- **Proposed 50% Class A allocation**: Possible dues rebate or care credit; not an established distribution.
- **Proposed 35% Class B/C allocation**: Possible allocation by patronage basis; outcome metrics alone do not establish patronage.
- **Proposed 15% treasury allocation**: Modeled reserve; deductibility is not established.

**Source: 26 U.S.C. §§ 1381–1388 (Subchapter T); IRS Instructions for Form 1120-C. Review date: 2026-12-10. Not tax advice — patronage eligibility, written notices, cash-payment, per-patron-ledger, and deduction requirements require cooperative-tax counsel.**

## 6. Multidisciplinary Governance & Anti-Oligarchy Safeguards

To prevent technological or governance capture, the cooperative enforces a balanced, multi-stakeholder governance structure across three distinct membership classes.

### 6.1 Board Governance Representation Matrix

Voting power is distributed proportionally among consumers, clinical practitioners, and researchers to preserve institutional checks and balances.

| Membership Class | Stakeholder Description | Board Seats Held | Governance Voting Share | Electorate & Representation Scope |
| :--- | :--- | ---: | ---: | :--- |
| **Class A** | Consumer Members (Patients & Families) | 4 | 44.4% | Direct one-member, one-vote election by enrolled patient households |
| **Class B** | Practitioner Members (MDs, DOs, RDNs) | 3 | 33.3% | Direct election by practicing clinician Professional LLCs |
| **Class C** | Research & Stewardship Members | 2 | 22.2% | Direct election by clinical researchers and Health Corps Scholars |

### 6.2 Automated Governance Rules

1. **One-Member, One-Vote**: Governance power is decoupled from financial capital contributions. Every member within a class holds exactly one vote.
2. **Staggered Term Limits**: Directors serve staggered two-year terms, capped at a maximum of three consecutive terms (6 years total).
3. **Misconduct Findings**: Alleged intentional data falsification or gross malice is heard before the applicable adjudicator or arbitration panel. A written finding may lead to termination. Verified victim restitution is paid first, and only residual account balances may be retained by the treasury.

## 7. Technical Implementation Roadmap

Deploying the Local AI & Data Sovereignty Layer follows a four-phase rollout sequence:

1. **Phase 1: Node Infrastructure Provisioning**: Deploy Layer 1 BEAM nodes configured with local encrypted databases and mTLS mesh connectivity.
2. **Phase 2: Consent & Telemetry Pipeline Setup**: Initialize the cryptographic key hierarchy and implement member-controlled consent management interfaces.
3. **Phase 3: Local AI Model Integration**: Mount open-weights model binaries into the Nx/EXLA execution engine and run local diagnostic benchmarking.
4. **Phase 4: Federated Regional Integration**: Connect Layer 1 nodes to Layer 2 regional federations for anonymized cohort studies and collective capital management.
