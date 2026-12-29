# AI Helpers for This Research

**You do not need to be an engineer.** Each helper is a plain text file that teaches an AI assistant how to do one job for this project,
in the same careful way each time. Read any of them before you use it.

| Helper | What it does | Say something like |
|---|---|---|
| [Check a claim](check-a-claim/SKILL.md) | Tests one of our claims and prepares a public review | "Help me check claim C-114" |
| [Find a real case](find-a-real-case/SKILL.md) | Researches a co-op or community-owned place, including failures | "Find a co-op in my region that closed" |
| [Test a local idea](test-a-local-idea/SKILL.md) | Asks questions, does the sums, and names the risks | "Our only grocery is closing. Could we buy it?" |
| [Make a video page](make-a-video-page/SKILL.md) | Turns a guide into a short, checked page for a video | "Make a video page from the bistro guide" |

## Use one

**In Claude, on the web or desktop.** This [works on free accounts too](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

1. Download a helper from [our website](https://ideascoops-bit.github.io/coop-research/skills.html).
2. In Settings, under Capabilities, turn on code execution and file creation.
3. Open [your skills](https://claude.ai/customize/skills/yours). Choose **Add**, then **Upload skill**, and pick the file. Menu names change from time to time.
4. Start a new chat and say what you want.
5. To share the result, open the link the helper gives you, paste it in, and send. **You need a free [GitHub](https://github.com/signup) account for this step only.**

**In another AI assistant.** Skills are an [open format](https://agentskills.io/) that many tools can read. If yours cannot, paste the text of the file
into a new chat and say "Follow these instructions".

**In Claude Code,** open this repository. The helpers are already there. Type `/check-a-claim`, for example.

## What they will not do

- They do not post or send anything. You read the result, then you submit it.
- They do not replace opening the source yourself. **AI can sound sure and be wrong.**
- They do not give legal, tax, medical or investment advice.
- Your conversation goes to the company that runs your AI assistant. Leave out private details.

## Do they work?

**One clearly does so far.** We [compared each job with plain AI](results/README.md). *Check a claim* was better every time. *Find a real case* made no clear difference.
*Test a local idea* lost to plain AI, which wrote a shorter, clearer page. *Make a video page* has not been tested. The judges were AI, so we still need people to try them.

**It has already caught a real mistake of ours.** We wrote that a Venezuelan network's four services reach more than 100,000 families. *Check a claim* noticed that the number is for its food markets.
We opened the sources, saw that it was right, and [corrected claim C-105](../docs/claims.md).

The idea comes partly from [gstack](https://github.com/garrytan/gstack), a set of skills for software work by Garry Tan, who runs Y Combinator. His project also publishes its tests, including the ones that show no benefit.
Try a job with a helper and without it, then [tell us which was better](https://github.com/ideascoops-bit/coop-research/issues/new?template=idea.md).

## Make a better one

Change a file, or add a folder with a `SKILL.md`. Keep the shared rules at the end. Then run `python3 verify.py --write`.
