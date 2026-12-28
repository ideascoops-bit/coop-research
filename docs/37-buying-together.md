# 37. Can Co-ops Keep Costs Down by Buying Together?

> **Status: Real examples, plus a simple model.** Almost nobody publishes measured savings for housing. The best numbers we found come from US hospitals.

[Running costs](36-do-costs-outpace-rents.md) decide whether co-op homes end up cheaper than renting. A network of co-ops could buy insurance, repairs and
services as a group. Does that work?

**The short answer: it helps, but shared buying alone is a small help.** The bigger prize may be *running* many small buildings together, with shared staff, repairs and
office work. That is a promising idea, not a proven one.

## Who has tried it

| Example | What happened | How good is the evidence? |
|---|---|---|
| **[A shared insurer for US nonprofit housing](https://www.housingpartnership.net/newsroom/articles/owning-our-own-risks)**, since 2004 | 14 members grew to more than 20, now covering over 100,000 homes. They put in about $5 million and have had more than $15 million back | The group's own figures. [NYU researchers](https://www.furmancenter.org/wp-content/uploads/ee-legacy/NYUFumanCenter_PublicDevelopment_FinalDraft_8-22-24_(1).pdf) report $13 million, and say losses have been rising |
| **[A shared insurer in New York](https://www.insurancejournal.com/magazines/mag-features/2026/06/08/872560.htm)**, since 2024 | Covers about 3,000 affordable apartments. The state lent it $2 million to help members join | It says it lowered premiums, but gives no figures |
| **[Housing co-ops in British Columbia](https://www.chf.bc.ca/wp-content/uploads/2023/05/Group-Buying-Information-Kit-Interior-220524.pdf)** | Group deals on flooring, appliances, waste and more, with suppliers reviewed every three years | It promises savings, but we found no figures |
| **US hospitals, [2025 study](https://www.ualberta.ca/en/business/news/articles/2025/new-research-sheds-light-on-the-value-of-group-purchasing-organizations-in-the-healthcare-industry.html)** | Moving from a small buying group to a large one cut supply costs by 4.8% | Strong: published research |
| **US hospitals, [1984 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC1068789/)** | Six buying groups paid 12% to 26% less for routine supplies | Published research, but old |
| **[Ontario's compulsory housing buyer](https://erniehardemanmpp.com/open-letter-to-government-house-leader-re-housing-services-corporation-bill/)**, 2000s and 2010s | Housing providers had to buy gas and insurance through one body. An opposition politician said some paid far more than elsewhere, including Toronto's by $6.3 million | One side of a political dispute. We found no audit that settles it |

## What it could be worth

<!-- buying:start -->
Example: an older building with a funder's help. Rents rise 3.3% a year and running costs 4.3%.

| | Saving a home, each year | Year 1 compared with rent | First cheaper | How much faster than rents costs can rise | Years of faster-rising costs it makes up for |
|---|---:|---:|---:|---:|---:|
| Each building buys alone | $0 (0%) | +18% | Year 36 | 1.3 points | 0 |
| Bigger buying group, as in the 2025 hospital study | $189 (3%) | +16% | Year 36 | 1.4 points | 4 |
| Weakest group in the 1984 hospital study | $473 (9%) | +14% | Year 19 | 1.5 points | 9 |
| Running as cheaply as a building of 200 to 500 homes | $1,232 (22%) | +9% | Year 10 | 1.7 points | 26 |

**The shared insurer:** members have had back about $8 a home each year more than they put in, as a rough average.
<!-- buying:end -->

- **The hospital rows are a guess for housing.** We apply hospital savings to everything a building buys, and none to its own staff.
- **The last row is a target, not a result.** It is the gap between typical running costs in US affordable buildings of up to 50 homes and those of 200 to 500, leaving out utilities. We do not
  know whether a network of small buildings can match one large building.
- **"Year 19" is only just cheaper,** by less than 1%. Most of the gain still comes after the loan is repaid.
- **Savings happen once.** If costs keep rising faster than rents, the saving is slowly used up. The last column shows how long it lasts.

**The shared insurer returns little cash per home.** Its members say the real value is steadier prices, and cover that others refuse to sell. The figure does not count any
saving on the premiums themselves.

## What makes it work

1. **Commit to buy.** In the 1984 study, written contracts and members actually taking part explained the savings. The size of the group did not. The 2025 study did find
   that size matters.
2. **Let people leave.** Ontario shows the danger of a buyer that members cannot refuse. Join by choice, commit for a fixed time, then be free to go.
3. **Publish the price comparison.** Every year, show members what they paid and what they would have paid elsewhere.
4. **Keep it simple.** The same politician accused the Ontario body of losing money on side ventures, travel and a solar company.
5. **Start with contracts, not an insurance company.** The US shared insurer mostly suits [larger, experienced groups](https://shelterforce.org/2026/10/22/property-insurance-is-getting-less-expensive-affordable-housing-providers-still-have-few-options/).
   Members share each other's losses, must put in money, and must meet its standards. A few small co-ops could begin with shared repairs, a shared manager and one insurance broker.

## A first step for five small co-ops

**[Use the starter kit](../kits/buying-together/README.md)**: a worksheet, a quote request and a one-page draft agreement. In short:

1. List what each one paid last year for insurance, repairs, management, waste and accounting.
2. Find the biggest cost they all share.
3. Ask for one joint quote, and compare it with what they pay now.
4. If it is cheaper, sign for one or two years.
5. Publish the result, **even if it saved nothing**.

That last step would fill a real gap: we found no measured savings for a group of housing co-ops anywhere.

## What would prove this wrong

- Five or more small buildings that buy or manage together, with accounts showing no saving after three years.
- A measured study showing that small buildings cost more for reasons sharing cannot fix, such as having one elevator for few homes.

Change the numbers in [`buying.yaml`](../economics/buying.yaml) and run `python3 economics/buying.py`.
