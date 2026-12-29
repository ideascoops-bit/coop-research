# Check Our Work

**This is a shared reference, not a finished answer.** Use it to look for solutions, rerun the numbers, and
tell us what holds up and what does not. Showing that we are wrong is as useful as showing that we are right.

## If you are looking for solutions

1. Browse the [blueprint library](docs/17-blueprint-library.md) to see what exists and what each one needs first.
2. Look at its columns for budget, law, data and pilot. **"Open" means nobody has settled it yet.**
3. Read [what happened to others](docs/19-historical-evidence.md) who tried something similar.
4. Change the numbers to fit your community, then rerun the model.
5. Take the result to local professionals before spending money or signing anything.

No blueprint here has been tried by real members yet.

## If you want to check a claim

Pick one from the [full list of claims](docs/claims.md). Each has a "Review it" link. You can say it:

- **Holds up:** you reran it, or read the source, and agree
- **Is wrong:** something is mistaken, and here is why
- **Depends:** it is true only in some places or with some numbers

You do not need to be an expert, only to show how you checked. Reviews of a claim are listed beside it, including
the ones that disagree with us.

## If you want to check the maths

Each model is a short Python file. Its inputs are in a separate file with their sources.

| Question | Run | Change the inputs | Explained in |
|---|---|---|---|
| How far could co-ops shift wealth and living costs? | `python3 economics/regional/model.py` | [`assumptions.yaml`](economics/regional/assumptions.yaml) | [16](docs/16-mathematical-model.md) |
| Does a US clinic's budget balance? | `python3 economics/us_budget.py` | [`us_budget.yaml`](economics/us_budget.yaml) | [27](docs/27-us-clinic-budget-options.md) |
| What does it cost to open one? | `python3 economics/us_opening.py` | [`us_opening.yaml`](economics/us_opening.yaml) | [29](docs/29-opening-the-clinic.md) |
| Does a French clinic's budget balance? | `python3 economics/french_budget.py` | [`french_budget.yaml`](economics/french_budget.yaml) | [13](docs/13-eu-fr-expat-health-coop-model.md) |
| Can neighbors save a restaurant by owning its premises? | `python3 economics/premises.py` | [`premises.yaml`](economics/premises.yaml) | [30](docs/30-keeping-the-neighborhood-bistro.md) |
| What could a funder's money do? | `python3 economics/funder.py` | [`funder.yaml`](economics/funder.yaml) | [31](docs/31-for-funders.md) |
| Are co-op homes cheaper than renting? | `python3 economics/housing.py` | [`housing.yaml`](economics/housing.yaml) | [32](docs/32-co-op-housing-budget.md) |
| Can shops make the homes above cheaper? | `python3 economics/mixed.py` | [`mixed.yaml`](economics/mixed.yaml) | [33](docs/33-shops-below-homes-above.md) |
| Would three real buildings work? | `python3 economics/real_building.py` | [`real_building.yaml`](economics/real_building.yaml) | [34](docs/34-three-real-buildings.md) |
| Could a co-op buy a real building with 11 homes? | `python3 economics/tarboro.py` | [`tarboro.yaml`](economics/tarboro.yaml) | [35](docs/35-a-building-that-could-work.md) |
| Do running costs outpace rents? | `python3 economics/longrun.py` | [`longrun.yaml`](economics/longrun.yaml) | [36](docs/36-do-costs-outpace-rents.md) |
| Is a shared kitchen cheaper, and can it pay its way? | `python3 economics/kitchen.py` | [`kitchen.yaml`](economics/kitchen.yaml) | [45](docs/45-what-a-shared-kitchen-costs.md) |
| Can one building help pay for the next? | `python3 economics/seed.py` | [`seed.yaml`](economics/seed.yaml) | [43](docs/43-how-one-building-helps-the-next.md) |
| Does buying together keep costs down? | `python3 economics/buying.py` | [`buying.yaml`](economics/buying.yaml) | [37](docs/37-buying-together.md) |
| What happened to neighbors who bought a building? | `python3 economics/neic.py` | [`neic.yaml`](economics/neic.yaml) | [38](docs/38-neighbors-who-did-it.md) |
| Can a worker-owned workshop pay its way? | `python3 kits/workshop/budget.py` | [`budget.yaml`](kits/workshop/budget.yaml) | [Kit](kits/workshop/budget.md) |

First run `pip install -r requirements.txt`. To check everything at once, run `python3 verify.py`.

**A passing check has limits.** It shows that the sums match what we wrote. It does not show that the inputs
are right, or that the model left nothing out. Those are the best places to look for mistakes:

1. **Inputs marked "assumed".** Do you have a real figure?
2. **What the model ignores.** What would go wrong in real life?
3. **The sources.** Do they say what we say they say? Many were read only as summaries.

## What happens to your review

We record it beside the claim. If you are right, the claim changes, and the old version stays in the project's
history. When reviewers disagree, we show the disagreement.

To answer one of our open research questions instead, see [open verification](docs/22-open-verification.md).
