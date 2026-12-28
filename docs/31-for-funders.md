# 31. For Funders: What Your Money Could Do

> **Status: Draft case with a first model. This is not an offer to invest.** No fund exists yet, and no
> one can put money in. Most property figures are assumptions.

**The problem.** Good local places close even when people love them, because nobody nearby owns the walls or
has patient money.

**The idea.** A funder lends part of the price at 0%. Neighbors buy shares, and an ordinary lender provides the
rest. The bistro or shop pays a fair rent. As the money is repaid, it buys the next place.

**What makes it different:** a donation is spent once. This money can be used again and again, and
the community ends up owning something.

<!-- funder:start -->
**One gift of €5,000,000, followed for 30 years:**

| How the money is used | Premises bought | Jobs based there |
|---|---:|---:|
| Used once, repayments not lent again | 14 | 85 |
| Repaid and lent again | 32 | 187 |
| Same, but losses are five times higher | 24 | 143 |

With the funder's part at 0%, the rent is 13% below market from the first year.

**An average restaurant in four kinds of economy,** lasting 3 years, starting after 10 years of owning:

| Economy | Yearly result with a private landlord | Yearly result when neighbors own | Difference |
|---|---:|---:|---:|
| Boom with rising prices | €22,000 | €41,000 | €18,000 |
| Boom with steady prices | €44,000 | €60,000 | €16,000 |
| Slump with rising prices | -€32,000 | -€13,000 | €18,000 |
| Slump with falling prices | -€13,000 | €1,000 | €14,000 |
<!-- funder:end -->

"Jobs based there" counts the people working in those places. It does not mean every one of those jobs would
otherwise have been lost.

## Does it work in bad times?

We borrowed a test from the investor Ray Dalio. His firm, Bridgewater, describes the economy as
[four boxes](https://www.bridgewater.com/resources/all-weather-story.pdf): growth up or down, and prices up or down.
A sound plan should cope with all four, not only the one we expect.

**After ten years, neighbor ownership helps in all four.** The loan payments stay the same while other prices rise. It does not
make every restaurant profitable: in a slump with rising prices, the average one still loses money, but less.

**The weak point is the early years.** The saving starts small, so a slump just after buying is the most
dangerous time. A cash reserve matters most then.

## Is this what philanthropy is for?

Ray Dalio has argued for partnerships of
[governments, philanthropists and companies](https://economicprinciples.org/Why-and-How-Capitalism-Needs-To-Be-Reformed/)
that invest in "double bottom line" projects, judged on both social and financial results against clear
measures. This idea fits that description. **He has not seen or endorsed it.**

There are existing routes:

- **US foundations** can make low-interest loans that count as charitable, called
  [program-related investments](https://www.irs.gov/node/1061). The main purpose must be charitable, and making money cannot be a
  significant one. A pleasant bistro in a wealthy street would probably not qualify.
- **Matching what neighbors raise** has been tried. A British funder reported that
  [each £1 it gave drew in £3.83 more](https://www.powertochange.org.uk/research/community-business-crowdmatch-evaluation/)
  across about 100 projects. That is the funder's own summary.
- **Paris** used city money that was meant to be repaid, and [most of it was](30-keeping-the-neighborhood-bistro.md#it-has-been-done).

## What we would ask a first funder for

**Not €5 million. A small test first.**

| Step | What it pays for | Stop if |
|---|---|---|
| 1. Check | Real rents, prices and loan quotes for one street, and a lawyer's opinion | The numbers do not work with real figures |
| 2. Pledge | Asking 300 households if they would buy shares and eat there | Too few say yes |
| 3. Try one | One place, with every account published | Neighbors or the tenant are worse off after three years |
| 4. Repeat | Several places sharing one reserve | |

**A funder should gain no extra votes.** The community makes the decisions, and the funder gets full accounts.

## How we could be wrong

- Losses could be higher. The table above shows the effect of five times more.
- Private landlords sometimes lower the rent in a slump. The model assumes they do not.
- Cheap rent could keep a poorly run place going, or simply raise the owner's income.
- Buying premises could push up prices for others.
- One gift helps a few dozen places. **It does not change a national economy by itself.**

Every figure is in [`funder.yaml`](../economics/funder.yaml) and [`premises.yaml`](../economics/premises.yaml).
Rerun it with `python3 economics/funder.py`, or [tell us what is wrong](../REVIEW.md).
