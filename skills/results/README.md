# Do the AI Helpers Help?

**One clearly does. The others have not shown it yet.** We ran the same jobs with plain AI and with a [helper](../../skills/README.md), on 2026-12-28.

<!-- results:start -->
| Job | Round 1: helper preferred | Round 2, after we improved two helpers | Time: plain, then helper |
|---|---:|---:|---:|
| Check a claim: a wrong number we planted | 12 of 12 | not run | 55s, 32s |
| Real case: one already in our casebook | 5 of 12 | 8 of 12 | 79s, 54s |
| Real case: Dorchester Food Co-op | 2 of 12 | 8 of 12 | 63s, 69s |
| Real case: Mandela Grocery *(new job)* | not run | 3 of 12 | 63s, 70s |
| Local idea: buy the grocery store | 0 of 12 | 2 of 12 | 26s, 61s |
| Local idea: buy the village pub *(new job)* | not run | 0 of 12 | 43s, 118s |
<!-- results:end -->

Each count is out of 12: three pairs of answers, two judges, and each pair shown in both orders. Half would mean no difference. Times are the middle of three runs.

## What we learned

- **Check a claim: use it.** Both versions caught the wrong number every time. The helper's review was easier to send, and judges preferred it every time.
- **Find a real case: no clear benefit.** Judges leaned to plain AI at first. After we shortened the helper, they leaned to it on the jobs we had tuned it on, but to plain AI on a new one.
- **Test a local idea: plain AI did better.** Judges found its page shorter and easier to share. The helper also took about twice as long. We rewrote it once, and it still lost.
- **The helper for ideas did do two things plain AI never did** in the grocery job: name a similar place that failed, and show what happens if sales fall. So ask for both, whichever you use.
- **Make a video page: not tested.**

## The mistake we nearly made

We first scored the answers with [our own questions](questions.yaml), and the helpers won easily. But we wrote both the helpers and the questions, so many questions only asked whether the helper had been obeyed.
When judges were asked simply which answer would serve the person better, much of that lead disappeared.

## Why you should not lean on this too hard

- It is small: six jobs, three runs each.
- **The judges were AI, not people,** and could not look anything up. They may favor a neat page over a careful one.
- One AI model wrote every answer (Claude Sonnet 5.6). Others may differ. The judges were Claude Opus and Claude Sonnet.
- Every job was a single message. The idea helper is meant to ask questions one at a time, and that was not tested.
- We opened the main sources for four of the cases. We did not check every fact in every answer.

## Check it yourself

Every answer, score and judge's reason is in [results.json](results.json). The project owner's account name is masked in one answer. To run it again, with Claude Code installed:

```bash
python3 tools/compare_helpers.py /tmp/answers --repeats 3
python3 tools/score_helpers.py /tmp/answers
python3 tools/prefer_helpers.py /tmp/answers
```

This uses your own Claude allowance. **What would settle it is people:** try a job both ways, then [tell us which you would use](https://github.com/ideascoops-bit/coop-research/issues/new?template=idea.md).
