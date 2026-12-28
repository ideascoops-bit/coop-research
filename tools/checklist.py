"""The buying checklist: writes docs/checklist.yaml into the guide and the website, so the two always match."""
import html
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def load():
    return yaml.safe_load((ROOT / "docs" / "checklist.yaml").read_text(encoding="utf-8"))["checks"]


def markdown(checks):
    L = []
    for n, c in enumerate(checks, 1):
        L += [f"### {n}. {c['ask']}", "", f"- **What went wrong:** {c['story']} [Source]({c['url']})", f"- **Do this:** {c['do']}", f"- **Stop if:** {c['stop']}", ""]
    return "\n".join(L).rstrip()


def page(checks):
    e = html.escape
    return "\n".join(f'<li><label><input type="checkbox"> <b>{e(c["ask"])}</b></label><p class="story">{e(c["story"])} <a href="{e(c["url"])}">Source</a></p>'
                     f'<p>{e(c["do"])}</p><p><b>Stop if</b> {e(c["stop"])}</p></li>' for c in checks)
