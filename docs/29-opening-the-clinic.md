# 29. Opening the Clinic: What It Costs to Get to Full Size

> **Status: Model, not a quote.** It uses the simpler plan in [document 27](27-us-clinic-budget-options.md),
> with a North Carolina example. Several setup figures are assumptions, listed below. Put in your own.

**The short answer:** a clinic for 1,000 families that balances once full still needs
**$1.2 to $2.2 million** to get there. A much safer first step is **one doctor and 200 families
signed up before opening**. That needs about $219,000.

<!-- opening:start -->
| | Hire everyone at the start | Add doctors as families join | Same, with 200 founding families |
|---|---:|---:|---:|
| **Money needed to open and grow** | **$2,165,000** | **$1,695,000** | **$1,225,000** |
| Clinic is full | Month 21 | Month 84 | Month 69 |
| Dues cover the bills for good | Month 18 | Month 72 | Month 57 |
| Opening money earned back | Month 84 | Month 128 | Month 99 |

Money needed if things go worse:

| Change | Hire everyone at the start | Add doctors as families join | Same, with 200 founding families |
|---|---:|---:|---:|
| As above | $2,165,000 | $1,695,000 | $1,225,000 |
| Filling takes twice as long | $3,803,000 | $2,923,000 | $1,957,000 |
| Only 700 families ever join | Loses money every year | $1,539,000 | $1,070,000 |
| Doctors paid $330,000 | $2,751,000 | $3,016,000 | $2,440,000 |
| Setting up costs twice as much | $2,415,000 | $1,945,000 | $1,475,000 |

What if the clinic stops growing at a smaller size?

| Doctors | Families | Money needed | With 200 founding families | Left over a year, once full |
|---:|---:|---:|---:|---:|
| 1 | 250 | $686,000 | $219,000 | $36,000 |
| 2 | 500 | $1,109,000 | $639,000 | $172,000 |
| 3 | 750 | $1,539,000 | $1,070,000 | $151,000 |
| 4 | 1,000 | $1,695,000 | $1,225,000 | $400,000 |
<!-- opening:end -->

"Money needed" is the lowest point the bank balance reaches, including setup. It has **no safety
margin**, so a real clinic should raise more. Savings and scholarships wait until the clinic is
full.

## What we learned

1. **Empty places are the biggest cost.** Staff must be paid while families are still joining.
   Setting up rooms and equipment matters much less.
2. **Families who sign up early are worth more than almost anything else.** For a one-doctor clinic, 200
   founding families cut the money needed by about two-thirds.
3. **Hiring slowly is cheaper but takes far longer:** about seven years to fill instead of two.
   It also limits the risk: if only 700 families ever join, the clinic can stop at three doctors.
   With only 700 families, hiring all four at once would lose money every year.
4. **Higher doctor pay is the greatest danger.** At $330,000, the one-doctor clinic never covers its bills.

## A safer way to start

| Step | Go ahead only if |
|---|---|
| 1. Collect pledges from families, taking no money | 200 or more families pledge at the real price |
| 2. Find a doctor, a site and an insurance quote | The real costs still balance with 250 families |
| 3. Raise the opening money, plus a safety margin | It is all in place before anyone is hired |
| 4. Open with one doctor, a nurse and a medical assistant | |
| 5. Add the second doctor | The first is nearly full, and the money for the next step is raised |

**The one-doctor clinic is thin.** Once full, it has about $36,000 a year left, before any savings or
scholarships. If it stays at 200 families it loses about $94,000 a year. It would also need cover
when its only doctor is ill or away, which is not in this budget. It is a way to learn, not the
final design.

Not everyone who pledges will join. Asking for 300 pledges would be wiser than counting on 200.

## Where the figures come from

- **How fast clinics fill:** in a [2020 Society of Actuaries survey](https://www.soa.org/globalassets/assets/files/resources/research-report/2020/direct-primary-care-eval-model.pdf),
  practices with full lists took 21 months on average, and the middle half took 10 to 24. **This is
  optimistic:** practices that never filled are not counted. On average, practices were 30% short
  of their target.
- **Setup for the first doctor, $100,000:** the initial funding [one real practice](https://www.aafp.org/pubs/fpm/issues/2020/0700/p29.html)
  needed.
- **Our assumptions:** $50,000 to set up each further doctor, two months' pay before each one starts, half the space
  until the third doctor, and hiring when the last doctor is 90% full.
- **Left out:** price rises, loan interest, advertising, families leaving faster than expected, and cover
  for absent staff.

Every input is in [`us_opening.yaml`](../economics/us_opening.yaml). Change one and run
`python3 economics/us_opening.py` to see the effect.
