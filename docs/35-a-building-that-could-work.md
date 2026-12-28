# 35. A Real Building That Could Work, With Help

> **Status: A desk check of papers the seller has published, seen 27 December 2026.** Nobody has visited the building or spoken to the
> seller. This is not advice to buy it, and nothing here suggests the seller would accept these terms.

The [Bridgers Building](https://bridgersbuilding.com/) in Tarboro, North Carolina, has **11 homes above six shop spaces**, including a coffee house and
a deli. It was restored after Hurricane Floyd's floods, and is
[for sale at $1.3 million](https://www.presnc.org/properties/bridgers-building-church-street-apartments/).

**The short answer: an ordinary loan does not work, but a co-op could just about manage with two kinds of help:** a funder's 0% loan for part of the
price, and members doing half of the managing. Even then, someone has to put in $325,000 first.

This is the first real building we have checked where the numbers can work. [Three smaller ones](34-three-real-buildings.md) could not cover an ordinary loan
at their asking prices.

<!-- tarboro:start -->
| Rent left each year before any loan | | Share of price |
|---|---:|---:|
| Seller's figures, every space rented | $75,855 | 5.8% |
| Without the vacant shop's rent | $63,855 | 4.9% |
| Our cautious figure, with empty space and a repair fund | $56,214 | 4.3% |

| | Ordinary loan | Members do half the managing | Funder's 0% loan | Both |
|---|---:|---:|---:|---:|
| Money from members, neighbors and gifts | $325,000 | $325,000 | $325,000 | $325,000 |
| Funder's 0% loan | $0 | $0 | $455,000 | $455,000 |
| Rent left each year | $56,214 | $71,814 | $56,214 | $71,814 |
| Loan payments each year | $86,462 | $86,462 | $64,313 | $64,313 |
| **Yearly result at today's rents** | **-$30,248** | **-$14,648** | **-$8,099** | **$7,501** |
| Average home rent needed to break even (now $957) | $1,203 | $1,076 | $1,023 | $957 |
| Price at which it breaks even at today's rents | $845,000 | $1,080,000 | $1,136,000 | $1,452,000 |

Once the loans are repaid, the building would leave about **$56,000 a year** in today's money. That is enough to cut every home's rent by about **$458 a month**.
<!-- tarboro:end -->

The loans run for 25 years. The ordinary part costs 7.5%, which is our guess. The $325,000 earns nothing in this table.

## Why this one does better

- **It already contains homes.** The price is about $118,000 for each home, with the shops included. Turning offices into homes can cost
  [twice that](34-three-real-buildings.md).
- **Eleven homes share the costs,** not one to three.
- **The seller reports a waiting list** for the homes.
- **It is in a small town,** where prices are lower. So are rents: a home here averages $957 a month.

## What a careful buyer would notice

1. **The advertised income includes an empty shop.** The [rent list](https://bridgersbuilding.com/financial-information) adds up to $171,300 a year, but one shop
   at $1,000 a month is marked vacant.
2. **There is no money set aside for big repairs.** The building was last restored in the early 2000s, so roofs, heating and cooling may
   be due. We added $6,300 a year. A survey could show that this is far too little.
3. **No flood insurance is listed.** The building was restored after the 1999 flood, and has space in the basement. A 2024
   valuation puts it outside the high-risk flood zone. Get a quote anyway.
4. **Managing takes about 18% of the rent.** That is the easiest cost for members to cut, but it is real work.
5. **The sizes don't match.** The advert says 25,876 square feet can be let. The rent list adds up to about 18,500.
6. **The valuation is limited.** It says $1.33 million, but it is from April 2024, nobody went inside, and it did not test the price against the rent.
7. **The county has been shrinking.** The same valuation says it lost about 6,600 people between 2011 and 2021.

## How thin is it?

Very. The best plan has about $7,500 a year to spare. **One more empty shop at $1,000 a month would wipe that out.** At a price of
$1.1 million, the funder's loan alone would be just enough.

Raising rents is the other way to balance it. With an ordinary loan, homes would need to average about $1,200, slightly more than the
[official two-bedroom rent](https://www.huduser.gov/portal/datasets/fmr/fmr2027/FY27_FMRs.xlsx) for the area, $1,167 with utilities. That would defeat the purpose for the people
living there now.

## Who could put in the first $325,000?

- **Everyone who uses the building.** Eleven households and a few shops would need about $20,000 each. That is too much for most.
- **The town.** With 325 people, it would be $1,000 each. [The bistro page](30-keeping-the-neighborhood-bistro.md) explains how neighbors can own premises.
- **A [patient funder](31-for-funders.md),** on top of the 0% loan. Total help would then be up to $780,000, most of it repaid over time.

**The people who live and work there should come first.** Any plan should start by asking them, and should not push anyone out.

## What this changes in our other pages

- [The housing budget](32-co-op-housing-budget.md) assumed older apartment buildings cost $150,000 a home. This one supports that, or a little less.
- **Its running costs look normal.** The full bill is about $8,700 a home, but that includes the shops and property tax. The homes' share by floor area, without tax, is
  about $4,900. We [now use $5,500](32-co-op-housing-budget.md#what-running-costs-really-are).
- [The shops page](33-shops-below-homes-above.md) assumed shop rents of $12.71 a square foot. Here they are about $7. Small towns are cheaper to buy into, but
  shops help less.
- Shops fill about 38% of the let space here. Federal building loans [allow 25%](33-shops-below-homes-above.md#limits-from-lenders), so they probably would not fit.

## Questions to ask before anything else

- What do tenants pay for themselves, such as electricity and heating?
- When were the roof, elevator, heating and wiring last replaced?
- What would flood insurance cost?
- Would the seller lend part of the price, or accept less?

Change the numbers in [`tarboro.yaml`](../economics/tarboro.yaml) and run `python3 economics/tarboro.py`.
