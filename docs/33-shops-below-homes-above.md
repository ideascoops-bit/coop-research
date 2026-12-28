# 33. Shops Below, Homes Above: Does One Pay for the Other?

> **Status: Model with a local broker's shop rents and federal lending limits.** Building costs are still the weakest input.
> Uses the same example as [the housing budget](32-co-op-housing-budget.md): 40 homes in Winston-Salem, North Carolina.

**The short answer: not in the early years.** At today's prices, shops roughly break even in an older building and lose money in
a new one. Once the loan is repaid, they save each home hundreds of dollars a month, in that year's money.

**The bistro gains more than the homes do.** After the loan is repaid, the co-op could charge a restaurant about a quarter of market rent and still
cover its costs.

<!-- mixed:start -->
40 homes above 8,000 square feet of shops.

**Change in each home's monthly cost, because of the shops:**

| Year 1 | New building, ordinary loan | New building with help | Older building, ordinary loan | Older building with help |
|---|---:|---:|---:|---:|
| Shops pay market rent | +$138 | +$39 | +$2 | -$21 |
| Half the shops stay empty | +$258 | +$159 | +$122 | +$98 |
| All the shops stay empty | +$408 | +$309 | +$272 | +$248 |
| Rents like central Greensboro ($23.79) | -$21 | -$120 | -$157 | -$180 |
| **Year 41, shops pay market rent** | **-$341** | **-$354** | **-$347** | **-$354** |

**Homes compared with market rent, with and without shops:**

| | New building, ordinary loan | New building with help | Older building, ordinary loan | Older building with help |
|---|---:|---:|---:|---:|
| Homes only, year 1 | +85% | +48% | +26% | +18% |
| With shops at market rent, year 1 | +96% | +51% | +27% | +16% |
| Homes only, year 41 | +2% | +0% | -10% | -11% |
| With shops at market rent, year 41 | -9% | -12% | -22% | -23% |
| Homes only, first cheaper | Not within 60 years | Not within 60 years | Year 36 | Year 36 |
| With shops, first cheaper | Year 41 | Year 41 | Year 36 | Year 36 |
| Extra share per household to pay for the shops | $7,800 | $500 | $4,500 | $500 |

**The lowest shop rent that covers the co-op's costs** (USD per square foot a year; the market pays $12.71):

| | New building, ordinary loan | New building with help | Older building, ordinary loan | Older building with help |
|---|---:|---:|---:|---:|
| Year 1 | $21.28 | $15.14 | $12.84 | $11.39 |
| Year 41, in that year's money (market $28.06) | $6.92 | $6.11 | $6.56 | $6.11 |

Charging a 2,500 square foot restaurant half the market rent would add about **$32 a month** to each home.
<!-- mixed:end -->

"With help" means the same as in the housing budget: 35% of the cost lent at 0%, plus free land or grants worth 15% for a new building.

## What this tells us

1. **Empty shops are the main danger.** If all the shops in an older building stay empty, each home pays about $250 to $270 more a month.
   Find the tenants before building or buying the shops.
2. **Older buildings suit this better.** New shops need far more rent than this market pays.
3. **Location matters.** At central Greensboro rents, shops would cut costs from the first year in every case. But in three of the four
   cases, shop income would then be too large a share for the federal loans used here, so a different loan would be needed.
4. **Shops can tip the balance later.** In this model, new homes never become cheaper than renting on their own. With shops, they do once the loan is
   repaid, in year 41. That is a long wait.
5. **Shops need money upfront.** With an ordinary loan, each household would put in thousands more.

## Helping a bistro costs the homes something

A discount for the restaurant is paid by the people upstairs. At half rent, that is about $32 a month per home. Members may think
a good local restaurant is worth it, but they should **vote on it knowing the price**.

A fairer pattern might be:

- **Early years:** the bistro pays market rent, but gets a long lease and no surprise increases.
- **After the loan is repaid:** rent falls toward cost, for the shops and the homes.

This protects against losing the premises. It does not fix a restaurant that loses money, as
[the bistro page](30-keeping-the-neighborhood-bistro.md) explains.

## Limits from lenders

Federal rules cap shops in insured buildings. This example stays inside both caps:

| | Shops, share of space | Shops, share of income |
|---|---:|---:|
| New building loan | 25% | 15% |
| Purchase loan for an older building | 25% | 20% |

Source: a [copy of the federal lending guide](https://gocodebook.com/library/us/federal/us-hud-map-guide-4430-g-2020-rev2021-03-19/commercial-space-and-income-limitations).
Check the current rules with a lender. For new buildings, lenders may count at most 80% of shop rent. We use 90%, so **new buildings look slightly better here
than a lender would accept.**

## Where the figures come from

- **Shop rent, $12.71 a square foot a year, and 9% empty:** central Winston-Salem and northwest Forsyth County, first quarter of 2026, from a
  [local broker's report](http://www.naipt.com/wp-content/uploads/sites/73/NAIPT-Market-Report-RETAIL-2026.pdf). The same report gives $23.79 for central
  Greensboro and western Guilford County. These averages cover all kinds of shops, not only small ones.
- **Evidence against:** a [study of eight Seattle developments](https://digital.lib.washington.edu/researchworks/bitstreams/3435ce20-740d-4f94-8f03-75bb80d9e1b6/download)
  says empty shops in new buildings were dragging down local business districts.
- **Our assumptions:** 8,000 square feet of shops, the same cost per square foot as homes, 10% for management and major repairs, and $4 a square foot a year in bills on empty
  space.
- **Left out:** fitting out a restaurant kitchen, which can be expensive, plus letting fees, and any extra fire, noise or
  smell protection for the homes above.

**Next:** we tried [three real buildings](34-three-real-buildings.md) at their asking prices. **Most useful to check:** real repair costs and current rents for one of them. Change the numbers in
[`mixed.yaml`](../economics/mixed.yaml) and run `python3 economics/mixed.py`.
