# How to Compare a Joint Quote

1. Open the [worksheet](worksheet.xlsx) and go to the **Compare** sheet.
2. For each co-op, fill in what it pays now and its share of the joint quote. Use the same service for both.
3. Fill in the hours your group will spend. **Count them even if nobody is paid.**
4. Say whether the cover and service are the same or better. A cheaper, worse deal is not a saving.
5. Read the result.

## The made-up example

<!-- buying-kit:start -->
| | Homes | Pays now | Joint quote | Share of group costs | Saving each year |
|---|---:|---:|---:|---:|---:|
| Co-op A | 12 | $15,600 | $13,900 | $203 | $1,497 |
| Co-op B | 18 | $20,700 | $19,400 | $305 | $995 |
| Co-op C | 24 | $25,200 | $25,900 | $406 | -$1,106 |
| Co-op D | 30 | $34,500 | $31,800 | $508 | $2,192 |
| Co-op E | 40 | $41,800 | $40,300 | $677 | $823 |
| **Together** | **124** | **$137,800** | **$131,300** | **$2,100** | **$4,400 (3.2%)** |

**Result:** Fix this first: Co-op C would pay more. Share the saving, or let them stay out.

**Is the group big enough?** If a joint deal saved 4.8%, these five would need to spend about **$44,000** a year together just to cover the cost of running the group.
<!-- buying-kit:end -->

## What the example shows

- **The headline saving is not the real one.** The quote looks $6,500 cheaper. Running the group costs $2,100, so $4,400 is left.
- **A good deal for the group can be a bad deal for one member.** Here Co-op C would pay more. The group could:
  - ask the firm to match Co-op C's present price,
  - share the total saving by number of homes, or
  - go ahead without Co-op C, after checking that the price still holds.
- **Small groups have little to spare.** A few extra meetings could use up the saving.

## Is the group big enough?

Running a group takes time however much you buy. The more you spend together, the more that time is worth.

The figure above uses a 4.8% saving, from [a study of US hospitals](../../docs/37-buying-together.md). Housing may be different. If your shared cost is smaller, spend less time on the
group, bundle several services, or invite more co-ops.

## Check your own figures without a spreadsheet

Copy [`example.yaml`](example.yaml), change the numbers, and run:

```bash
python3 kits/buying-together/compare.py my-figures.yaml
```
