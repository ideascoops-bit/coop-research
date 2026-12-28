# 17. The Blueprint Library

**Status: Draft.** This is the map of the project. Each blueprint stands on its own,
names what it depends on, and shows how much of it has been tested.

## How the reference works

1. **Intuition.** Write the idea as a claim in [`claims.yaml`](claims.yaml).
2. **Precedent.** Look for where it worked and where it failed
   ([document 19](19-historical-evidence.md)).
3. **Model.** Work out what must be true for it to work
   ([document 16](16-mathematical-model.md)).
4. **Binding rule.** Turn the lesson into a clause a co-op can adopt
   ([document 18](18-protective-charter.md)).
5. **Pilot.** Try it, publish the accounts and update the claim.

A claim that fails stays in the register as `contradicted`. A reference people can
trust has to show what did not work.

## The blueprints

Generated from [`blueprints.yaml`](blueprints.yaml). "Build order" follows from the
dependencies: everything in step 1 comes before step 2.

<!-- blueprints:start -->
| Build order | Blueprint | Needs first | Design | Budget | Law | Data | Pilot | Next step |
|---:|---|---|---|---|---|---|---|---|
| 1 | Common charter and protective rules | – | partial | open | open | partial | open | Counsel review of the draft clauses in one jurisdiction |
| 2 | Open accounting and verification | Common charter and protective rules | done | open | open | partial | open | Publish a standard set of accounts any co-op can fill in |
| 3 | Member investment fund | Common charter and protective rules, Open accounting and verification | partial | partial | open | open | open | Securities counsel opinion and a host loan fund in North Carolina |
| 3 | Federation, shared reserve and audit | Common charter and protective rules, Open accounting and verification | partial | open | open | open | open | Decide the aid rules tested in document 17 |
| 3 | Health co-op | Common charter and protective rules, Open accounting and verification | done | open | open | partial | open | Close the budget (F-003) and the first-year insurance gap (F-001) |
| 3 | Agrarian commons | Common charter and protective rules, Open accounting and verification | partial | open | open | open | open | Farm budget with yields and crop-loss history |
| 3 | Culinary and artisan guild | Common charter and protective rules, Open accounting and verification | partial | open | open | open | open | Shared-kitchen budget from an existing operator |
| 3 | Parent and educator childcare | Common charter and protective rules, Open accounting and verification | partial | open | open | open | open | Show how it survives on margins under 1% without subsidy |
| 4 | Cost-rent and limited-equity housing | Common charter and protective rules, Open accounting and verification, Member investment fund | partial | partial | open | partial | open | Price and repair estimate for one older building, with a loan quote |
| 4 | Community-owned shops and restaurants | Common charter and protective rules, Open accounting and verification, Member investment fund | partial | partial | open | partial | open | Real rent, price and loan quotes for one street |
| 4 | Worker-owned firms and industrial guild | Common charter and protective rules, Open accounting and verification, Member investment fund | partial | partial | open | open | open | Accounts from 20 existing worker-owned firms |
| 4 | Education trust | Common charter and protective rules, Open accounting and verification, Health co-op | partial | open | open | open | open | Fund whole commitments, not single years (F-006) |
| 4 | French overlay | Common charter and protective rules, Open accounting and verification, Health co-op | partial | partial | open | open | open | Resolve the surplus rules with French counsel (F-011) |

| Blueprint | Strengthens |
|---|---|
| Common charter and protective rules | Member investment fund, Federation, shared reserve and audit, Cost-rent and limited-equity housing, Worker-owned firms and industrial guild, Health co-op, Agrarian commons, Culinary and artisan guild, Parent and educator childcare |
| Open accounting and verification | Member investment fund, Federation, shared reserve and audit |
| Member investment fund | Cost-rent and limited-equity housing, Worker-owned firms and industrial guild |
| Cost-rent and limited-equity housing | Parent and educator childcare, Education trust |
| Community-owned shops and restaurants | Culinary and artisan guild, Worker-owned firms and industrial guild, Cost-rent and limited-equity housing |
| Worker-owned firms and industrial guild | Cost-rent and limited-equity housing, Federation, shared reserve and audit |
| Federation, shared reserve and audit | Cost-rent and limited-equity housing, Worker-owned firms and industrial guild, Health co-op, Agrarian commons, Culinary and artisan guild, Parent and educator childcare |
| Health co-op | Parent and educator childcare, Education trust |
| Agrarian commons | Culinary and artisan guild, Health co-op |
| Culinary and artisan guild | Agrarian commons |
| Parent and educator childcare | Worker-owned firms and industrial guild |
| Education trust | Health co-op, Worker-owned firms and industrial guild |
<!-- blueprints:end -->

## Does adding blueprints make the system more robust?

**Partly. Adding co-ops is not enough; what matters is how they are connected.**

- **Trading links alone make things worse.** Each failure hurts its partners, and
  nothing absorbs the loss.
- **A shared reserve makes the network stronger, once it is big enough.** With aid
  capped at 25% of the fund, the benefit appears at about 8 co-ops. Below that,
  members lock up reserves they cannot draw on.
- **An unlimited guarantee looks strongest, until it weakens discipline.** If
  certain rescue costs each co-op 2% of sales in weaker management, even 16 co-ops do
  no better than standing alone.
- **Shared shocks set a floor.** A recession that hits everyone cannot be pooled
  away. Variety between blueprints matters more than their number.

The last point has a simple proof. If each co-op's result has volatility
\(s\) and correlation \(\kappa\) with the others, the average of \(n\) co-ops has:

$$
s_n = s\sqrt{\kappa+\frac{1-\kappa}{n}}\;\longrightarrow\;s\sqrt{\kappa}
$$

More co-ops shrink only the second term.

### Results

Volatility is set so that about 62% of stand-alone co-ops survive five years, matching
Quebec's record. The other inputs are assumptions. The code is
[`network.py`](../economics/regional/network.py).

<!-- network:start -->
#### Central case

Chance that a given co-op fails within 10 years (chance that half the network or more fails):

| Arrangement | 1 co-op | 2 co-ops | 4 co-ops | 8 co-ops | 16 co-ops |
|---|---:|---:|---:|---:|---:|
| Alone | 54% (54%) | 55% (76%) | 55% (71%) | 55% (68%) | 55% (64%) |
| Linked, no shared fund | 54% (54%) | 57% (76%) | 61% (75%) | 61% (73%) | 61% (71%) |
| Linked, capped shared fund | 67% (67%) | 67% (82%) | 64% (76%) | 46% (49%) | 28% (26%) |
| Linked, unlimited mutual guarantee | 55% (55%) | 40% (44%) | 29% (31%) | 20% (20%) | 16% (16%) |

#### Shocks mostly shared (correlation 0.8)

Chance that a given co-op fails within 10 years (chance that half the network or more fails):

| Arrangement | 1 co-op | 2 co-ops | 4 co-ops | 8 co-ops | 16 co-ops |
|---|---:|---:|---:|---:|---:|
| Alone | 55% (55%) | 56% (68%) | 55% (63%) | 56% (61%) | 55% (57%) |
| Linked, no shared fund | 55% (55%) | 57% (68%) | 59% (65%) | 61% (64%) | 59% (60%) |
| Linked, capped shared fund | 68% (68%) | 66% (75%) | 60% (64%) | 48% (50%) | 41% (43%) |
| Linked, unlimited mutual guarantee | 56% (56%) | 50% (53%) | 45% (47%) | 43% (45%) | 39% (41%) |

#### Heavy dependence on partners (loss 0.10)

Chance that a given co-op fails within 10 years (chance that half the network or more fails):

| Arrangement | 1 co-op | 2 co-ops | 4 co-ops | 8 co-ops | 16 co-ops |
|---|---:|---:|---:|---:|---:|
| Alone | 54% (54%) | 55% (76%) | 55% (71%) | 55% (68%) | 55% (64%) |
| Linked, no shared fund | 54% (54%) | 64% (76%) | 76% (83%) | 79% (87%) | 79% (88%) |
| Linked, capped shared fund | 67% (67%) | 73% (82%) | 78% (82%) | 64% (67%) | 40% (40%) |
| Linked, unlimited mutual guarantee | 55% (55%) | 43% (44%) | 34% (34%) | 24% (24%) | 19% (19%) |

#### A guarantee weakens discipline (surplus 2% lower when unlimited)

Chance that a given co-op fails within 10 years (chance that half the network or more fails):

| Arrangement | 1 co-op | 2 co-ops | 4 co-ops | 8 co-ops | 16 co-ops |
|---|---:|---:|---:|---:|---:|
| Alone | 54% (54%) | 55% (76%) | 55% (71%) | 55% (68%) | 55% (64%) |
| Linked, no shared fund | 54% (54%) | 57% (76%) | 61% (75%) | 61% (73%) | 61% (71%) |
| Linked, capped shared fund | 67% (67%) | 67% (82%) | 64% (76%) | 46% (49%) | 28% (26%) |
| Linked, unlimited mutual guarantee | 78% (78%) | 71% (75%) | 66% (69%) | 61% (64%) | 55% (56%) |
<!-- network:end -->

### What this suggests for the design

- Build the federation's shared reserve **before** co-ops rely on each other.
- Launch it with at least eight co-ops, or set a higher aid limit while it is small.
- Attach conditions to aid: open books, an independent audit and a recovery plan.
- Mix sectors and regions so that one shock does not reach everyone.

**Limits:** all co-ops here are the same size and equally well run, partner links form
a simple ring, and members cannot leave the fund. Real strong co-ops may leave.
