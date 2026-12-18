# 01. The Economic Engine: Transaction Mechanics & Subchapter T Math

## 1. Executive Summary
This document specifies the deterministic mathematical model governing the Open Guild Framework. By expressing financial transactions, risk reserves, equity conversions, and patronage dividends as closed-loop equations, the system eliminates administrative friction and aligns incentives across all stakeholder classes.

---

## 2. Revenue & Allocation Vector

Gross annual revenue \(R\) is calculated as:

$$
R = N_{\text{families}} \times D_{\text{monthly}} \times 12
$$

For a baseline node of \(N=1{,}000\) families with monthly dues of \(D_{\text{monthly}}=\$225\):

$$
R = 1{,}000 \times 225 \times 12 = \$2{,}700{,}000
$$

Gross revenue is distributed according to the fixed allocation vector:

$$
\vec{\alpha}
=
\begin{bmatrix}
\alpha_{\text{ops}}=0.62\\
\alpha_{\text{treasury}}=0.14\\
\alpha_{\text{education}}=0.12\\
\alpha_{\text{escrow}}=0.08\\
\alpha_{\text{excess}}=0.04
\end{bmatrix}
\implies
\begin{bmatrix}
\$1{,}674{,}000\\
\$378{,}000\\
\$324{,}000\\
\$216{,}000\\
\$108{,}000
\end{bmatrix}
$$

---

## 3. Practitioner Indemnity & Retirement Wealth Conversion

This model proposes that unspent physician-indemnity account balances convert
into practitioner retirement equity after the modeled cap is reached. The
separate excess-liability allocation is only a scenario assumption: no policy,
premium, or conversion arrangement is established.

For each practitioner \(k \in \{1,\ldots,M\}\), where \(M=4\):

$$
I_k
= \frac{\alpha_{\text{escrow}} \times R}{M}
= \frac{\$216{,}000}{4}
= \$54{,}000
\text{ per practitioner per year}
$$

Let \(E_k(t)\) be practitioner \(k\)'s escrow balance in year \(t\), compounding at yield \(r=4.0\%\):

$$
E_k(t)=E_k(t-1)\times(1+r)+I_k-\text{claims}_k(t)
$$

### The Escrow Cap & Overflow Rule
The escrow balance is capped at \(C_{\text{cap}}=\$250{,}000\). Any contribution or interest that pushes the balance above the cap automatically overflows into **Personal Retirement Equity (\(W_k\))**:

$$
E_k(t) =
\begin{cases}
C_{\text{cap}} & E_k(t)\ge C_{\text{cap}}\\
E_k(t) & E_k(t)<C_{\text{cap}}
\end{cases}
$$

$$
W_k(t)=W_k(t-1)\times(1+r)+\text{overflow}_k(t)
$$

### Claim Payment Order Within the Retention Layer

When a claim \(C_k(t)\) is asserted against practitioner \(k\) in year \(t\),
the escrow equation above is the first layer only. The full payment order is:

1. **Escrow** \(E_k(t)\): first-dollar, up to the \(\$250{,}000\) retention.
2. **Vested equity** \(W_k(t)\): retention shortfall when escrow is insufficient.
3. **Treasury advance**: recoverable advance for any remaining retention gap;
   repaid from future indemnity deposits before post-cap overflow.
4. **Excess policy** (if bound): amounts above the \(\$250{,}000\) retention,
   up to the \(\$2{,}000{,}000\) per-claim limit and \(\$5{,}000{,}000\)
   annual aggregate.
5. **Treasury direct**: unrecoverable hit to surplus for anything still
   unfunded.
6. **Uncovered**: any loss remaining after the treasury is exhausted.

No excess policy is bound; when no policy exists, all amounts above the
retention are either treasury-direct or uncovered. This early-year exposure
— escrow starts at \(\$0\) and reaches the \(\$250{,}000\) cap only by
approximately year 5 — is the primary unfunded risk in the model and requires
broker, actuarial, and legal review.

### 10-Year Compounding Timeline (Zero Claims Baseline)
- **Year 1**: Escrow E_k = $54,000.00 | Retirement W_k = $0.00
- **Year 3**: Escrow E_k = $168,566.40 | Retirement W_k = $0.00
- **Year 5**: Escrow E_k = $250,000.00 (Cap Reached) | Retirement W_k = $42,481.42
- **Year 10**: Escrow E_k = $250,000.00 | **Retirement W_k = $398,329.78** (doc formula: constant $54,000/year deposit, equity compounded at 4%) | **Python V2 output: $442,201.82** (3% dues growth on indemnity, equity NOT compounded) | **Elixir engine default: $398,329.78** (fixed $225/month dues, equity compounded at 4%) | **Elixir engine with hypothetical growing dues: $486,170.69** (3% dues growth on indemnity, equity compounded at 4%)

**Reconciliation note:** Three implementations produce different year-10 retirement equity figures depending on two independent modeling choices:

| Implementation | Indemnity Deposit Growth | Equity Compounding | Year-10 Equity |
|---|---|---|---|
| Doc formula (`01-economic-engine.md`) | Constant $54,000/year | Yes (4%) | $398,329.78 |
| Elixir engine default (fixed $225/mo dues) | Constant $54,000/year | Yes (4%) | $398,329.78 |
| Python V2 model (`open-health-coop-v2.py`) | 3% dues growth | No | $442,201.82 |
| Elixir engine with hypothetical growing dues | 3% dues growth | Yes (4%) | $486,170.69 |

**Two sources of difference:**

1. **Indemnity deposit growth**: The doc timeline and Elixir default assume a constant $54,000/year indemnity deposit per physician (no dues growth). The Python V2 model applies 3% annual dues growth, raising deposits from $54,000 (year 1) to $70,458 (year 10). Under dues growth with equity compounding (Elixir hypothetical), this adds $87,840.91 over the doc formula; under dues growth without equity compounding (Python V2), the net effect is +$43,872.04 after accounting for the equity-compounding difference.

2. **Equity compounding**: The doc formula and Elixir engine compound retirement equity at 4% per year (`W_k(t) = W_k(t-1) × (1+r) + overflow_k(t)`). The Python V2 model does not compound equity (`equities[physician] += overflow`). Under dues growth, removing equity compounding decreases year-10 equity by $43,968.87 (Python V2 vs Elixir with growing dues).

**Net effect comparison:**

| Comparison | Difference | Explanation |
|---|---|---|
| Python V2 vs Doc | +$43,872.04 | Dues growth (+$87,840.91) outweighs loss from no equity compounding (-$43,968.87) |
| Elixir growing dues vs Doc | +$87,840.91 | Both dues growth and equity compounding increase equity |
| Elixir growing dues vs Python V2 | +$43,968.87 | Equity compounding increases equity under dues growth |

**Sources and checks performed:**
- `economics/open-health-coop-v2.py`: escrow compounds at yield + adds indemnity; equity adds overflow without compounding; CSV output column `md1_equity` = 442,202 at year 10
- `coop_network/lib/coop/economic_engine.ex`: `monthly_dues: 225.0` default (no automatic dues growth); escrow compounds at yield + adds allocation; equity compounds at yield + adds overflow
- `docs/01-economic-engine.md`: doc formula E_k(t) = E_k(t-1)×(1+r)+I_k-claims and W_k(t) = W_k(t-1)×(1+r)+overflow
- Verified by manual recalculation: doc formula with constant $54K/year and equity compounding produces $398,329.78; Elixir default with fixed $225/month dues and equity compounding produces $398,329.78

**F-003 status: OPEN** — Discrepancy documented; methodology decision pending. Reconciliation requires choosing whether (a) all implementations should match the doc/Elixir-default formula (constant deposits + compound equity → $398,329.78), (b) all should match the Python V2 model (dues growth + no equity compounding → $442,201.82), (c) all should match Elixir with growing dues (dues growth + equity compounding → $486,170.69), or (d) a fourth agreed methodology should be adopted across all three implementations.

## 4. Subchapter T Patronage Dividend Formula

**Draft tax model:** Whether an amount qualifies as patronage surplus under
IRS Subchapter T must be confirmed by cooperative-tax counsel. The equation
below is an accounting allocation example, not a tax conclusion.

Under the proposed accounting convention, net operational surplus \(S_{\text{net}}\) is calculated as:

$$
S_{\text{net}}=R-\text{Total Operational Expenses}
$$

- **Class A (Consumer/Patient Rebate)**: Proposed 50% allocation to dues credits or other distributions. Patronage eligibility, cash payment, written notices, and per-patron records require tax review.
- **Class B/C (Worker Performance Dividend)**: Proposed 35% allocation. Service hours or outcome KPIs do not by themselves establish patronage status.
- **Retained Co-op Treasury**: Proposed 15% reserve. It is not automatically deductible and is not a completed tax conclusion.

---

## 5. Health Corps Debt-Free Talent Vesting

The Education Trust \(\alpha_{\text{education}}\times R=\$324{,}000/\text{year}\) funds student scholarships of \(T_{\text{stipend}}=\$65{,}000/\text{year}\):

$$
S=\left\lfloor\frac{\$324{,}000}{\$65{,}000}\right\rfloor
=4\text{ scholar-years funded per year}
$$

This annual allocation does not by itself establish how many overlapping
five-year commitments the Trust can sustain. Cohort size and the funding source
for continuing commitments remain to be modeled.

For each year of completed service \(y\in\{1,2,3,4,5\}\) post-graduation:

$$
\Delta P_{\text{forgiven}}(y)=0.20\times P
\quad\text{and}\quad
\Delta E_{\text{equity}}(y)=\Delta P_{\text{forgiven}}(y)
$$

If a scholar completes five years under the final validated contract and all
debt-forgiveness terms are enforceable, the modeled education principal and
equity vesting are complete. This document does not establish tax-free debt
forgiveness or loan extinguishment until professional and contract review.
