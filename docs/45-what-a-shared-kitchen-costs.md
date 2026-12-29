# 45. What a Shared Kitchen Really Costs

> **Status: A first model with real prices and real cases.** Several inputs are guesses, and prices differ by town. Nobody has used this plan to open a kitchen.

**Prefer to watch?** [They Couldn't Cook at Home, So They Bought a Kitchen](https://www.youtube.com/watch?v=tNJ3x97wmJo) (4 min 34 s). It was made with AI, and its description has two corrections.

**The question:** a baker, a caterer, or a tamale seller often needs a licensed kitchen. Is it cheaper to share one? And can the shared kitchen pay its own way?

**The short answer:** sharing is much cheaper for a business that uses a kitchen part-time. **But the kitchen itself is easy to get wrong.** It needs enough members, a modest building, and very little debt.

## The numbers

<!-- kitchen:start -->
**One small food business, using a kitchen 10 hours a week:**

| Choice | Money needed first | Cost a year | Sharing is cheaper below |
|---|---:|---:|---:|
| Rent time in a shared kitchen at $25 an hour | Small | $13,000 | – |
| Refit a kitchen that already exists | $30,000 | $25,968 | 20 hours a week |
| Build your own, low estimate | $80,000 | $33,247 | 26 hours a week |
| Build your own, middle estimate | $160,000 | $44,895 | 35 hours a week |
| Build your own, high estimate | $240,000 | $56,542 | 43 hours a week |

**The shared kitchen itself:** 3,000 square feet, costing $600,000 to fit out and $100,000 a year to run:

| Members | Hourly price needed, if the work is paid with a loan | If grants pay for the work |
|---:|---:|---:|
| 5 | $72 | $38 |
| 10 | $36 | $19 |
| 15 | $24 | $13 |
| 20 | $18 | $10 |
| 30 | $12 | $6 |

At $25 an hour, it needs about 15 members with a loan, or 8 with grants.
<!-- kitchen:end -->

**What this tells us:**

- **Our old guess was too high for a small kitchen.** [Guide 44](44-open-educational-engine-and-ethical-coop-framework.md) said \$250,000 to over \$500,000. For a small food kitchen, we now find about \$30,000 to \$240,000. A restaurant with seating would cost more.
- **Sharing has a limit.** A business that needs a kitchen most of the week may do better with its own.
- **The building work decides everything.** Paid for with a loan, it nearly doubles the number of members needed.

## Do shared kitchens cover their costs?

A trade company that sells software to these kitchens [surveyed them in 2023](https://www.thefoodcorridor.com/toolkit-guide/survey-data-summary2023-shared-kitchen-operator-survey/). Of 165 that answered:

- 39% were making money
- 39% were breaking even
- 21% were losing money

**The real picture may be worse,** because kitchens that had already closed could not answer. About half of those asked had received a grant or other public help.

## Four kitchens to learn from

**Street vendors in Chicago bought theirs.** Vendors rented a kitchen for several years, then their co-op [bought the building for \$150,000 in 2021](https://nextcity.org/urbanist-news/these-street-vendors-needed-a-kitchen-so-they-bought-one). It had been a barbecue restaurant, which made licensing easier. About seven banks were no help.
A nonprofit lender looked at their record of paying rent on time and lent the full price. A city grant of about \$114,000 went toward repairs. **In late 2024, a group that supports them said the co-op [still needed training](https://ccwbe.org/p1-reporting/november-2024-24/) and was close to signing contracts for its kitchen.** We found nothing newer.

**Fork Food Lab in Maine grew too big, too fast.** It had [60 members, a waiting list, and 5,200 square feet](https://www.pressherald.com/?p=7061366). In 2023 it bought a 42,000-square-foot building for \$5.9 million, with \$4.5 million of work to do. Some of the money still had to be raised.
By 2025 it had 85 members. In early 2026 local investors bought the building just before a forced sale, and that April [it filed for bankruptcy](https://mainebiz.biz/article/fork-food-lab-files-for-chapter-11-protection-gets-courts-green-light-to-meet-payroll/) to reduce its debts. It said it would stay open. **It grew eight times bigger in space, but not in members.**

**Pilotworks closed overnight.** In 2018 it [emailed 175 food businesses](https://thecounter.org/major-food-incubator-closes-suddenly-leaves-175-companies-kitchenless/) only hours before shutting its doors. It had raised \$13 million less than a year earlier. The businesses had no say.

**A kitchen in San Leandro, California, ran out of money.** More than 100 small businesses used it. Its director said it had [lost \$20,000 a month for three years](https://www.cbsnews.com/sanfrancisco/news/san-leandro-dsal-community-kitchen-closure-food-entrepreneurs-impacted), after successful businesses outgrew it and left. It closed in July 2025.

## If you want to start one

1. **Find a kitchen that already exists.** Try a closed restaurant, a church, or a school.
2. **Rent before you buy.** It proves people will come, and it builds a payment record.
3. **Get 15 members to commit first.** Ask for a deposit, not just interest.
4. **Expect your best members to leave.** Keep a waiting list, and offer a few larger spaces.
5. **Do not buy a building with money you have not raised.**
6. **Give members votes and open accounts.** This will not prevent losses, but it makes a nasty surprise less likely.
7. **Ask the health department first.** Some places still want each business to hold its own permit.

## What we have not checked

- Fitting-out costs come from a [2018 toolkit](https://projects.sare.org/media/pdf/M/A/Y/MAY18-Shared-Kitchen-Toolkit.pdf). It warns that real costs often run higher, and prices have risen since.
- The rent is from one listing in a small city in Maine. A big city could cost far more.
- The size of a small kitchen, its bills, and the loan rate are our guesses. They are marked in [`kitchen.yaml`](../economics/kitchen.yaml).
- We leave out storage fees, deposits, insurance for each business, and empty hours.
- **We found only one kitchen owned by its users with a public record.** That is not enough to say that co-op kitchens do better. If you know another, [please send it](https://github.com/ideascoops-bit/coop-research/issues/new?template=case.md).

Rerun the model with `python3 economics/kitchen.py`.
