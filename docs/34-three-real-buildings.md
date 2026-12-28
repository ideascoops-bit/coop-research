# 34. Three Real Buildings: Would They Work?

> **Status: A desk check of real asking prices, seen 27 December 2026.** Nobody has visited these buildings or spoken to their
> owners or agents. Repair costs, conversion costs and the loan are our guesses. This is not advice to buy or avoid any of them.

**The short answer: not at these prices with an ordinary loan.** We looked for older buildings in downtown Winston-Salem with a shop at
street level and room for homes above. At market rents, all three lose money each year.

One reason is size. A building with one to three homes has little rent to share its costs. Another is that buyers may be paying
for location and future growth, not for today's rent.

<!-- real:start -->
| | 409 N. Trade Street | 415 N. Trade Street | 705 N. Main Street |
|---|---:|---:|---:|
| Asking price | $725,000 | $699,999 | $550,000 |
| Homes upstairs | 1 | 2 (after conversion) | 3 (after conversion) |
| Repairs and conversion (our guess) | $86,400 | $410,400 | $536,180 |
| Total cost | $811,400 | $1,110,399 | $1,086,180 |
| Rent left each year after running costs and tax | $25,068 | $32,798 | $48,029 |
| Loan payments each year | $53,966 | $73,852 | $72,241 |
| **Yearly result** | **-$28,897** | **-$41,054** | **-$24,212** |
| Yearly result if historic tax credits paid 35% of the works | -$26,886 | -$31,501 | -$11,731 |
| Yearly result if the whole cost were lent at 0% | -$7,388 | -$11,618 | $4,582 |
| Price at which it breaks even | $327,000 | $135,000 | $217,000 |
| Shop rent needed to break even, per square foot a year | $29 | $36 | $23 |
| Yearly return if bought with no loan at all | 3.1% | 3.0% | 4.4% |

**High Point check:** $230,769 a home. At that cost, homes in the housing budget's older building would start 68% above market rent, or 55% with help.
<!-- real:end -->

The loan covers 75% of the cost at 7.5% over 25 years. Members and funders put in the rest and earn nothing on it.

## The three buildings

| | What it is | What we don't know |
|---|---|---|
| [409 N. Trade Street](https://www.downtownws.com/properties/409-nw-trade-street/) | Built 1882, renovated 1995. An open storefront, with a two-bedroom apartment above. A paying tenant is in place | What the tenant pays |
| [415 N. Trade Street](https://www.capcenter.com/homes/real-estate/415-n-trade-street-nw-winston-salem-nc-27101) | Built 1910, renovated 1996. Two floors that can be used separately. No elevator or sprinklers | Whether homes are allowed upstairs, and what fire safety would cost |
| [705 N. Main Street](https://www.downtownws.com/properties/705-n-main-street/) | Empty, two stories and a basement. Each floor has its own meter, and the listing suggests condos | Its condition, and the exact size of each floor |

## What this tells us

1. **The price has to match the rent.** The break-even prices above are far below the asking prices. A co-op should work out its
   highest price *before* falling in love with a building.
2. **More homes above each shop helps.** 705 N. Main Street comes closest because it could hold three homes and costs less per square foot.
3. **Even free loans don't rescue the Trade Street buildings.** On these figures, only 705 N. Main Street would work if funders lent the whole
   cost at 0%.
4. **Money without a loan earns a little.** Bought outright, the buildings return about 3% to 4% a year. That could suit a
   [patient funder](31-for-funders.md) who cares about the street, but it is less than an ordinary loan costs.

## This also weakens our housing budget

[The housing budget](32-co-op-housing-budget.md) assumed $150,000 a home for an older building. In High Point, an empty 1970s office building is becoming
[143 apartments and two commercial spaces](https://www.rhinotimes.com/news/historic-downtown-high-point-building-to-become-apartments/) in a project
[reported at $33 million](https://ground.news/article/historic-high-point-office-building-sells-for-300k-new-owners-plot-33m-apartment-overhaul). We found
the $33 million only in headlines.

At that cost, the "older building" also **fails** the main model's 40% test. So older buildings pass that test only if they
**already contain homes** and have a funder's help. Turning offices into homes can cost nearly as much as building new.

## Could tax credits help?

Possibly. For approved work on historic buildings that earn rent, there is a [federal credit of 20%](https://www.irs.gov/businesses/small-businesses-self-employed/rehabilitation-credit)
and a [North Carolina credit of at least 15%](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-129.105.html). The state credit
[covers work done before 2030](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-129.110.html). The table shows the best case, with the full 35%.

Ask a tax adviser first:

- Is the building officially historic, and is the planned work large enough to count?
- Can a co-op use the credits if its own members live there, or if it pays little tax?

**A better example:** [a building with 11 homes above shops](35-a-building-that-could-work.md) comes much closer to working.

## A quick test for any building

1. Add up a year's realistic rent, and take off 7% to 10% for empty space.
2. Take off running costs, repairs and property tax.
3. Compare what is left with a year's loan payments on the price **plus** repairs.

If step 3 comes up short, you need a lower price, more homes, cheaper money or a different building. To test your own, change the numbers in
[`real_building.yaml`](../economics/real_building.yaml) and run `python3 economics/real_building.py`.

## What would prove this wrong

- The real rent at 409 N. Trade Street is much higher than we assumed. We used the average shop rent for the whole area, and Trade Street may do better.
- A builder prices the work well below our guesses of $20 a square foot for repairs and $150 for conversion.
- A sale at a much lower price than the one advertised.

Property tax uses the county's [2026 rate for the Winston-Salem business improvement district](https://www.co.forsyth.nc.us/Tax/taxrates.aspx), 1.233%. We assumed all three
buildings are inside it.
