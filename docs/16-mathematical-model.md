# 16. Can Co-ops Shift Prosperity Without Politics? A Model You Can Check

**Status: Modeled.** The algebra is proven. The size of every effect depends on
inputs, many of which are still assumptions.

## The short answer

- **The mechanism is real.** A co-op that matches a competitor's costs moves the
  owner's margin to its members and workers. That needs no legislation.
- **Self-funding alone is far too slow.** Starting at 1% coverage, co-ops reach
  about 2% after 30 years in the central case.
- **Member investment changes the scale.** If households move 0.25% of spending
  (about $196 a year) from other savings into co-op shares, housing coverage
  reaches about 30% and worker-owned firms about 50%. A bottom-half household
  gains roughly $490 a year, against $29 without that investment.
- **Co-ops do not control inflation.** They lower the *level* of members' costs
  once. The lasting *rate* of inflation is unchanged.
- **The wealth gap barely narrows.** At that same investment level the top 1%
  share falls by about 0.1 percentage point, from 29.0%.
- **Housing and worker ownership carry almost all the effect.** Groceries,
  childcare and primary care have little margin to redistribute.

A model cannot prove this will work in the world. It can show what must be true
for it to work, so that each condition can be tested. Those conditions are listed
under [What would prove this wrong](#what-would-prove-this-wrong).

## Check it yourself

```bash
pip install -r requirements.txt
python3 verify.py            # run every check
python3 verify.py --write    # after changing an input in assumptions.yaml
```

| File | Purpose |
|---|---|
| [`assumptions.yaml`](../economics/regional/assumptions.yaml) | Every input, with range, source and confidence |
| [`model.py`](../economics/regional/model.py) | The model |
| [`test_model.py`](../economics/regional/test_model.py) | Conservation, limits and hand-worked cases |
| [`trajectories.csv`](../economics/regional/trajectories.csv) | Year-by-year results |
| [`claims.yaml`](claims.yaml) | Every major project claim and how well it is established |

## How the model works

It compares an economy with co-ops to the same economy without them. Households
fall into four wealth groups: bottom 50%, next 40%, next 9% and top 1%. Five
sectors can host co-ops. Coverage \(c\) is the share of a sector's household
spending that co-ops serve.

Nothing spreads by assumption. A sector grows only when its co-ops earn a surplus
and keep some of it, or when members invest.

| Symbol | Meaning |
|---|---|
| \(\mu\) | Margin that conventional owners earn, as a share of sales |
| \(\varepsilon\) | Extra cost of running the co-op, as a share of sales |
| \(\rho\) | Share of surplus kept for expansion |
| \(e\) | Own capital needed per $1 of yearly sales |
| \(f\) | Share of co-ops failing each year |
| \(\sigma\) | Share of a failed co-op's capital that is recovered |

## Five results

### 1. Co-ops redistribute; they do not create money

On sales \(S\), owners lose \(\mu S\). Members, workers and reserves receive
\((\mu-\varepsilon)S\), and \(\varepsilon S\) is lost to higher costs:

$$
\underbrace{(\mu-\varepsilon)S}_{\text{members + workers + reserves}}
\;-\;\underbrace{\mu S}_{\text{owners}}
\;+\;\underbrace{\varepsilon S}_{\text{extra cost}} = 0
$$

So a co-op helps its members only if \(\varepsilon<\mu\). Good management matters
as much as good governance. The tests check this identity every year across 100
random parameter sets.

### 2. Co-ops spread only above a threshold

Kept surplus \(\rho(\mu-\varepsilon)\) buys new capacity at \(e\) per $1 of
sales, while failures remove capacity:

$$
g=\frac{\rho(\mu-\varepsilon)}{e}-f(1-\sigma),
\qquad
\mathcal{R}=\frac{\rho(\mu-\varepsilon)}{e\,f(1-\sigma)}
$$

Growth is positive exactly when \(\mathcal{R}>1\). Below that, co-ops need outside
money for ever. This is the condition for spreading *without politics*.

### 3. Co-ops change the price level, not the inflation rate

Let \(d\) be the average saving on covered spending. Members' cost of living is
\(P(1-cd)\), so their inflation differs from everyone else's by the yearly change
in \(cd\). Once coverage and savings settle, that change is zero. The total
reduction over all time cannot exceed the largest possible \(cd\).

Inflation set by money, energy or trade is outside a co-op's reach. What members
get is a lower and steadier bill for whatever the co-op supplies.

### 4. Cost-rent housing starts dearer and becomes cheaper

Let \(o\) be the running-cost share of market rent, \(\gamma\) yearly rent growth
and \(p\) the extra cost of capital at entry. The co-op's capital charge is fixed
on day one, so the saving after \(a\) years is:

$$
d(a)=1-o-(1-o)\frac{1+p}{(1+\gamma)^{a}}
$$

This starts at \(-(1-o)p\), a loss, and rises towards \(1-o\). In the central case
members pay more than market rent for the first three years or so. Cheap housing
comes from *old* co-op housing, which is why Zurich's century-old sector looks so
good and why a new one will not at first.

### 5. There is a ceiling

Sectors differ in how much spending they cover, \(w_i\), and what margin they
hold. The most that can move is \(\sum_i w_i\mu_i\). With these inputs that is
about 7% of household spending at 100% coverage with no inefficiency.

## Results

These tables are generated from the code. `verify.py` fails if they drift.

<!-- results:start -->
### A. Does the documented health node earn a surplus?

| Node costs | Operating cost | Surplus after education + indemnity | Break-even dues | Dues needed for the published 62/14/12/8/4 split |
|---|---:|---:|---:|---:|
| as documented | $2,164,522 | -0.2% of dues | $225/month | $291/month |
| at the repo's own pay benchmarks | $2,826,705 | -24.7% of dues | $294/month | $380/month |

### B. Can each sector spread from its own surplus? (R above 1 = yes)

| Sector | R, unfavourable | R, central | R, favourable | Random draws with R > 1 | Central growth | Years to double |
|---|---:|---:|---:|---:|---:|---:|
| Rental housing (20-year-old buildings) | -0.37 | 14.48 | 390.02 | 99% | 4.9%/yr | 15 |
| Groceries | -0.21 | 1.00 | 16.00 | 34% | 0.0%/yr | never |
| Primary care | -1.10 | -0.09 | 33.33 | 30% | -6.0%/yr | never |
| Childcare | -0.16 | 0.83 | 16.00 | 32% | -1.0%/yr | never |
| Worker-owned firms | 0.00 | 1.46 | 18.67 | 75% | 2.8%/yr | 26 |

### C. How much money is there to redistribute? (share of all household spending)

| Sector | Absolute ceiling: 100% coverage, no inefficiency | 25% coverage, central costs, 25-year-old housing |
|---|---:|---:|
| Rental housing | 4.32% | 0.51% |
| Groceries | 0.13% | 0.02% |
| Primary care | 0.00% | 0.00% |
| Childcare | 0.01% | 0.00% |
| Worker-owned firms | 2.40% | 0.53% |
| **Total** | **6.86%** | **1.06%** |

### D. After 30 years, self-funded growth from a 1% start (central)

| Outcome | Unfavourable | Central | Favourable |
|---|---:|---:|---:|
| Coverage: rental housing | 0.2% | 1.8% | 80.0% |
| Coverage: worker-owned firms | 0.0% | 2.3% | 80.0% |
| Yearly gain per bottom-50% household | -$1 | $29 | $1,300 |
| … as share of their spending | 0.00% | 0.06% | 2.74% |
| Bottom-50% cost-of-living level | 0.00% | -0.03% | -1.30% |
| Largest one-year cut to bottom-50% inflation | 0.00 pp | 0.00 pp | -0.10 pp |
| Bottom-50% wealth share, private | 0.00 pp | 0.00 pp | +0.37 pp |
| Bottom-50% wealth share, counting co-op assets as theirs | 0.00 pp | +0.01 pp | +3.75 pp |
| Top-1% wealth share | 0.00 pp | -0.01 pp | -1.79 pp |

### E. 2,000 random draws across every range

| Outcome at year 30 | 5th percentile | Median | 95th percentile |
|---|---:|---:|---:|
| Yearly gain per bottom-50% household | $9 | $37 | $255 |
| Bottom-50% cost-of-living level | -0.08% | -0.03% | -0.01% |
| Bottom-50% wealth share, inclusive | 0.00 pp | +0.02 pp | +0.12 pp |
| Top-1% wealth share | -0.06 pp | -0.01 pp | 0.00 pp |

The bottom half gains in 100.0% of draws; the worst draw is $1 per household per year.

### F. Which assumptions decide the answer?

Rank correlation with the yearly gain of a bottom-50% household (±1 = decides it, 0 = irrelevant):

| Assumption | Correlation | Evidence today |
|---|---:|---|
| `worker_margin` | +0.49 | assumed |
| `seed_coverage` | +0.49 | assumed |
| `worker_equity` | -0.41 | assumed |
| `worker_penalty` | -0.28 | assumed |
| `failure` | -0.21 | derived |
| `rent_growth` | +0.16 | assumed |
| `worker_share` | +0.15 | assumed |
| `housing_premium` | -0.14 | assumed |

### G. What if members also invest their own savings in co-op shares? (central case)

| Share of spending invested each year | Per household per year | Housing coverage, year 30 | Worker-firm coverage, year 30 | Yearly gain per bottom-50% household | Their cost-of-living level | Largest one-year inflation cut | Bottom-50% share, inclusive | Top-1% share |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00% | $0 | 1.8% | 2.3% | $29 | -0.03% | 0.00 pp | +0.01 pp | -0.01 pp |
| 0.25% | $196 | 29.5% | 49.9% | $486 | -0.29% | -0.02 pp | +0.13 pp | -0.12 pp |
| 0.50% | $393 | 50.0% | 50.0% | $639 | -0.58% | -0.05 pp | +0.21 pp | -0.19 pp |
| 1.00% | $785 | 50.0% | 50.0% | $798 | -0.92% | -0.06 pp | +0.31 pp | -0.26 pp |
| 2.00% | $1,571 | 50.0% | 50.0% | $866 | -1.06% | -0.07 pp | +0.40 pp | -0.30 pp |

Across the same random draws, investing 0.25% a year gives a yearly gain per bottom-50% household of $132 (5th percentile), $331 (median) and $709 (95th).
<!-- results:end -->

Table C's 0% for primary care reflects the documented node, which earns no surplus
at $225 a month. A better-run node would show a positive figure.

## What would prove this wrong

Each row is a condition the central result depends on. Failing one is a reason to
change the plan.

| Condition | How to test it | It fails if |
|---|---|---|
| Worker-owned firms earn more than they lose to extra costs | Accounts from 20 or more existing firms | \(\mathcal{R}<1\) using measured values |
| Members will invest about $200 a year | Signed pledges in one town | Average pledges fall well short |
| Cost-rent homes can be bought or built near market rent. [A first example](32-co-op-housing-budget.md) suggests about 30% to 45% for older apartment buildings and 80% to 140% for new ones; [office conversions](34-three-real-buildings.md) may be near 100% | Three real project budgets | Entry premium is above 40% |
| Members stay through the dearer first years | Tenancy records from young co-ops | Members leave before about year 4 |
| The health node can earn a surplus | 12 months of real accounts | Costs exceed dues less commitments |
| Failure rates match Quebec's | Local co-op registry | Failure is above 9% a year |

## Limits

- **Spreading is limited only by money here.** Recruiting members, finding managers
  and incumbents fighting back are not modelled. Results with member investment
  are therefore closer to an upper bound.
- **Investment is assumed to earn its usual return.** If co-op shares pay less,
  members bear that cost.
- **Share prices are not modelled.** Lower profits would also cut the value of
  incumbents' shares, which would increase the wealth effect.
- **Prices for non-members do not change.** Competition could lower them.
- **Income groups stand in for wealth groups** in spending data, because the BLS
  publishes spending by income.
- **Figures are for the United States.** A French version needs French data.
- **Some sectors are missing.** Banking, insurance, energy and medicines may hold
  more margin than groceries or childcare.

## Sources

- Wealth and business-ownership shares: Federal Reserve Distributional Financial
  Accounts, 2026 Q3, via FRED ([top 1%](https://fred.stlouisfed.org/series/WFRBST01134),
  [bottom 50%](https://fred.stlouisfed.org/series/WFRBSB50215)). The Fed revises
  these. A CBS report gave 31.7% for 2025 Q3 where FRED now shows 28.3%.
- Household spending: [BLS Consumer Expenditures 2024](https://www.bls.gov/news.release/archives/cesan_12192025.htm).
- Grocery margins: [FMI food industry facts](https://fmi.org/our-research/food-industry-facts).
- Childcare margins: [White House CEA, 2022](https://bidenwhitehouse.archives.gov/cea/written-materials/2022/04/08/care-businesses-a-model-that-doesnt-work-for-providers-workers-or-families).
- Co-op survival: [Quebec survival report, 2008](https://resources.uwcc.wisc.edu//community%20development/2008_Quebec_Survival_Report.pdf).

FRED and BLS pages were read directly. The other three were read through search
summaries and should be confirmed against the originals.
