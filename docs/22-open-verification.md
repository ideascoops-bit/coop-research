# 22. Open Verification: Many People, Many AIs, One Record

**Status: Implemented as a file format and checker. No outside contributions yet.**

SETI@home split a huge search into small units and sent them to volunteers. This project
can do the same with questions: give each to people who know the subject, let AI speed up
the search, and accept an answer only after independent checks.

## What to copy from SETI@home, and what to change

- **Copy: check everything twice.** SETI@home processed each unit
  [more than once](https://setiathome.berkeley.edu/sah_papers/cacm.php) and compared the
  results before accepting one.
- **Change: agreement is not enough.** As one volunteer on a sister project
  [pointed out](https://einsteinathome.org/goto/comment/89987), two computers with the
  same flaw agree perfectly on a wrong answer. Two people asking the same AI have the same
  problem.

## The rules

1. **A person opens the source.** AI can find, translate and summarise. It cannot be the
   evidence, because it can invent sources that look real.
2. **Quote the exact words or figures**, with a link.
3. **Two independent people must agree.** They do not count as independent if they used
   the same AI model on the same source.
4. **Numbers agree within 10%**, or within half a percentage point for small values.
   Verdicts must match.
5. **Disagreement is shown as "disputed".** It is never averaged away.
6. **Settled means checked, not certain.** New evidence can reopen any unit.

[`tools/evidence.py`](../tools/evidence.py) enforces these rules as far as a program can.
It cannot tell whether someone really opened a source, so reviewers should spot-check.

## Who does what

| Task | AI | Person |
|---|---|---|
| Find candidate sources | Leads | Picks the credible ones |
| Read and quote | Drafts | Opens the source and confirms |
| Judge if it applies here | Suggests objections | Decides |
| Legal, tax and medical questions | Prepares questions | A licensed professional answers |
| Update the model | Drafts the change | Reviews it; `verify.py` must pass |

## Open work units

From [`work-units.yaml`](work-units.yaml), with the most important first:

<!-- units:start -->
| Unit | Question | Skill that helps | Decides | State |
|---|---|---|---|---|
| [W-01](https://github.com/ideascoops-bit/coop-research/issues/1) | What share of sales do small manufacturing or service firms pay out as owner profit? | Accounting | `worker_margin` | open |
| [W-02](https://github.com/ideascoops-bit/coop-research/issues/2) | How many dollars of own capital does a worker-owned firm hold per $1 of yearly sales? | Accounting or co-op finance | `worker_equity` | open |
| [W-03](https://github.com/ideascoops-bit/coop-research/issues/3) | How much higher (or lower, if negative) are a worker co-op's costs than a similar firm's, as a share of sales? | Economics | `worker_penalty` | open |
| [W-04](https://github.com/ideascoops-bit/coop-research/issues/4) | Would typical households invest about $200 a year in local co-op shares? | Survey research | C-09 | open |
| [W-05](https://github.com/ideascoops-bit/coop-research/issues/5) | How far above market rent would a newly bought cost-rent building start? (0.10 = 10%) | Property finance | `housing_premium` | open |
| [W-06](https://github.com/ideascoops-bit/coop-research/issues/6) | What share of its loan book does an established co-op loan fund lose each year? | Community lending | Fund loss rate | open |
| [W-07](https://github.com/ideascoops-bit/coop-research/issues/7) | Can a single North Carolina housing or worker co-op raise money from residents under G.S. 78A-17.1, which appears closed to investment funds? | Securities law | Fund launch | open |
| [W-08](https://github.com/ideascoops-bit/coop-research/issues/8) | Can members of a North Carolina co-op be stopped from repealing an asset lock? | Co-op law | Charter clause 1 | open |
| [W-09](https://github.com/ideascoops-bit/coop-research/issues/9) | Does loi 47-1775 art. 19 nonies bar a SCIC from paying ristournes? | French co-op law | C-21 | open |
| [W-10](https://github.com/ideascoops-bit/coop-research/issues/10) | May a SCIC reimburse members' medical surcharges without insurer authorisation? | French insurance law | C-27 | open |
| [W-11](https://github.com/ideascoops-bit/coop-research/issues/11) | What share of Italian worker buyouts under the Marcora law survived five years? | Economic history | Document 19, gap 2 | open |
| [W-12](https://github.com/ideascoops-bit/coop-research/issues/12) | Is income inequality lower in regions with many co-ops, after allowing for other causes? | Economics | C-43 | open |
| [W-13](https://github.com/ideascoops-bit/coop-research/issues/13) | What share of Precious Plastic workspaces were still running three years after opening? | Community workshops | C-59 | open |
| [W-14](https://github.com/ideascoops-bit/coop-research/issues/14) | Do small farms using Khok Nong Na earn more, or owe less, than similar farms nearby? | Farm economics | C-60 | open |
| [W-15](https://github.com/ideascoops-bit/coop-research/issues/15) | What does a finished Cuby home cost per square foot in the US, from a source other than the company? | Construction costs | C-61 | open |
<!-- units:end -->

## Take part

1. Pick a unit and comment on its issue. If it has no link yet, open a "Claim a work unit"
   issue.
2. Research it, with AI if you like.
3. Add one file under [`evidence/`](../evidence/README.md).
4. Run `python3 verify.py` and open a pull request.

**Prefer a guided start?** Use one of the [AI helpers](../skills/README.md). Or use this prompt:

> Help me answer this question: [paste the question]. List up to five primary sources with
> links. For each one, give the exact sentence or table that answers it, and say what it
> does not cover. If you are not sure a source exists, say so. Then give the strongest
> argument that the answer is the opposite.

## Using videos, podcasts and books

People join because something moved them. Videos and stories do that better than tables, so
they have a home of their own in [WHY.md](../WHY.md). They are not proof, so each one also
leads somewhere we can check. For each one:

1. Save the link, title, speaker and the minute that matters.
2. Say in one sentence why it moved you, and add it to WHY.md. Then write the claim behind
   it, as a sentence that could be false.
3. Match it to a blueprint, or note that none fits. A gap may mean a new blueprint.
4. Find the study, law or accounts behind the claim.
5. Add the claim to [`claims.yaml`](claims.yaml) as `untested`. Create a work unit if
   the answer would change a decision.

Quote briefly and link to the original. Do not copy whole transcripts into this repository.

## After a unit is settled

A maintainer updates the matching input in
[`assumptions.yaml`](../economics/regional/assumptions.yaml) or the claim in
[`claims.yaml`](claims.yaml), links the evidence and runs `python3 verify.py --write`.
Every affected table then changes with it, including results we would rather not see.
