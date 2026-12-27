# Evidence

One folder per work unit, one file per contributor: `evidence/W-01/your-name.yaml`.

```yaml
unit: W-01
contributor: your-github-name
date: 2027-01-15
finding: 0.00                 # a number, or: supported / contradicted / unclear
source_url: https://...
quote: "The exact words or figures, copied from the source"
opened_source: true           # you opened the source yourself and found the quote
ai_model: none                # or the name and version of the AI you used
notes: Optional. Say what the source does not cover.
```

Check your file with `python3 tools/evidence.py`. The rules are in
[docs/22](../docs/22-open-verification.md).

There is no evidence here yet. Please do not submit private financial or medical
records, or anything you do not have the right to share.
