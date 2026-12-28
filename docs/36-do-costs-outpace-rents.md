# 36. Do Running Costs Outpace Rents?

> **Status: Real data from five sources, 1990 to 2025, put into our housing model.** The past does not promise the future.

[The housing budget](32-co-op-housing-budget.md) showed that the long-run saving from co-op homes depends on one question: do running costs rise faster
than rents?

**The short answer: not always, but often, and clearly in recent years.** Over 34 years in New York City, costs rose slightly *slower* than rents. Among
large US landlords, costs have risen more than 1 point a year faster since 2001.

**The good news:** rents have risen by about 3.3% a year since 1990, faster than the 2% we assumed. That helps a co-op, because its loan payment stays the same.

**So the target for a co-op is simple: keep running costs from rising more than about 1 point a year faster than local rents.** If it does, an older building ends up
cheaper than renting. If costs rise as much as 2 points faster for decades, it never does.

<!-- longrun:start -->
| Where and when | Rents or income, a year | Running costs, a year | Costs minus rents |
|---|---:|---:|---:|
| New York City, 1990-2024 (after inflation) | 1.0% | 0.8% | -0.2 points |
| US affordable buildings, 2010-2021 | 3.2% | 3.2% | -0.1 points |
| US investor-owned apartments, 2001-2019 | 3.1% | 4.3% | +1.2 points |
| US investor-owned apartments, 2019-2023 | 3.8% | 5.2% | +1.4 points |
| US apartments, 2024-2025 | 2.7% | 4.6% | +1.9 points |

**What each case does to co-op homes, compared with market rent:**

| Case (rents / costs, a year) | Older, with help: year 20 | Older, with help: first cheaper | Older, with help: year 41 | New, with help: first cheaper | New, with help: year 41 |
|---|---:|---:|---:|---:|---:|
| State's cautious figures (2.0% / 3.0%) | +12% | Year 36 | -11% | Not within 60 years | +0% |
| Both rise slowly (2.0% / 2.0%) | -0% | Year 20 | -40% | Year 41 | -32% |
| Both rise at the long-run rate (3.3% / 3.3%) | -9% | Year 13 | -40% | Year 30 | -32% |
| Long-run rents, costs 1 point faster (3.3% / 4.3%) | +3% | Year 36 | -12% | Year 41 | -0% |
| Long-run rents, costs 2 points faster (3.3% / 5.3%) | +17% | Not within 60 years | +29% | Not within 60 years | +46% |

With rents rising 3.3% a year, costs could rise up to **1.3 points** faster than rents every year before an older building stopped being cheaper in year 41. For a new building, the limit is **1.0 points**.
<!-- longrun:end -->

"With help" means a funder's 0% loan for 35% of the cost. New buildings also get land or grants worth 15%. A building is "first cheaper" in the first year its
monthly cost drops below market rent.

## What this tells us

1. **Our earlier result was cautious, not wrong.** The state's figures have costs rising 1 point faster than rents. Long-run history falls on both sides of that.
2. **If costs and rents rise together, an older building with help becomes cheaper in about year 13,** not year 36.
3. **New buildings stay a very long bet:** about 30 years even in the best case here.
4. **Nothing here fixes year 1.** Co-op homes still start dearer than renting.

## What a co-op can do about costs

- **Insurance** was the fastest-rising cost for large US landlords, up 156% in the four years to 2023. [Buying together with other co-ops](37-buying-together.md) may help a little.
- **Maintenance** done on time costs less than emergencies. A repair fund belongs in the budget from the first day.
- **Management** can be shared among members, as in [the Tarboro example](35-a-building-that-could-work.md).
- **Property tax** is mostly outside a co-op's control. Some places tax permanently affordable homes at a lower value; ask locally.

[The next page](37-buying-together.md) tests buying together. The others are untested.

## Limits of the evidence

- **The sources measure different things.** Some include property tax. Some use all income instead of rent alone. The US rent index follows ordinary tenants, not the exact
  buildings whose costs we compare it with, so differences of a few tenths of a point mean little.
- **New York is unusual.** Its figures cover buildings with rent-regulated homes, and the mix of buildings changes over time.
- **None of these are co-ops.** We found no long-run cost records for US housing co-ops. That is the most useful gap to fill.
- **Rents and loan rates are linked.** If rents rise only 2% a year, inflation is probably low too, and a co-op might refinance at a lower rate. We do not model that.

## Where the figures come from

- **New York City:** [Rent Guidelines Board, 2026 Income and Expense Study](https://rentguidelinesboard.cityofnewyork.us/wp-content/uploads/2026/03/2026-IE-Study-Final.pdf), page 12
- **US affordable buildings:** [Novogradac, 2022 report](https://calmatters.org/wp-content/uploads/2023/12/2022_novogradacopexreport_ebook.pdf), page 34
- **US investor-owned apartments:** [AFIRE Summit, winter 2024](https://www.afire.org/wp-content/uploads/2024/03/Summit_14_Winter2024_New-York-Life.pdf), using national property index data
- **US apartments, 2025:** [National Apartment Association](https://naahq.org/news/where-dollar-rent-went-2025)
- **US rents:** [the official rent index](https://fred.stlouisfed.org/series/CUUR0000SEHA), which rose from 141.1 in December 1990 to 428.2 in December 2024

Change the numbers in [`longrun.yaml`](../economics/longrun.yaml) and run `python3 economics/longrun.py`.
