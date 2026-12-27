#!/usr/bin/env python3
"""Check submitted evidence and decide which work units are settled.

    python3 tools/evidence.py            show the state of every work unit

Rules (docs/22-open-verification.md):
  - every submission names a source a person opened, with an exact quote
  - two submissions count as independent only if they come from different people AND
    they do not share both the same AI model and the same source
  - a unit is settled when two independent submissions agree
"""
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
UNITS = ROOT / "docs" / "work-units.yaml"
EVIDENCE = ROOT / "evidence"
REQUIRED = {"unit", "contributor", "date", "finding", "source_url", "quote", "opened_source", "ai_model"}
KINDS = {"number", "verdict"}
VERDICTS = {"supported", "contradicted", "unclear"}
TOLERANCE = 0.10        # relative
SMALL = 0.005           # absolute, so shares near zero can agree


def problems(entry, units):
    """Return a list of reasons this submission cannot be counted."""
    if not isinstance(entry, dict):
        return ["not a YAML mapping"]
    missing = sorted(REQUIRED - set(entry))
    if missing:
        return ["missing " + ", ".join(missing)]
    out = []
    unit = units.get(entry["unit"])
    if unit is None:
        return [f"unknown unit {entry['unit']}"]
    if entry["opened_source"] is not True:
        out.append("a person must open the source (opened_source: true)")
    if urlparse(str(entry["source_url"])).scheme not in ("http", "https"):
        out.append("source_url must be a web address")
    if len(str(entry["quote"]).split()) < 5:
        out.append("quote must be at least five words copied from the source")
    finding = entry["finding"]
    if unit["kind"] == "number" and (isinstance(finding, bool) or not isinstance(finding, (int, float))):
        out.append("finding must be a number")
    if unit["kind"] == "verdict" and finding not in VERDICTS:
        out.append("finding must be one of " + ", ".join(sorted(VERDICTS)))
    return out


def key(text):
    return str(text).strip().lower().rstrip("/")


def independent(a, b):
    if key(a["contributor"]) == key(b["contributor"]):
        return False
    same_ai = key(a["ai_model"]) == key(b["ai_model"]) != "none"
    return not (same_ai and key(a["source_url"]) == key(b["source_url"]))


def agree(a, b):
    x, y = a["finding"], b["finding"]
    if isinstance(x, str) or isinstance(y, str):
        return x == y and x != "unclear"
    return abs(x - y) <= max(TOLERANCE * max(abs(x), abs(y)), SMALL)


def status(entries):
    pairs = [(a, b) for i, a in enumerate(entries) for b in entries[i + 1:] if independent(a, b)]
    if any(not agree(a, b) for a, b in pairs):
        return "disputed"
    if pairs:
        return "settled"
    return "needs a second check" if entries else "open"


def load(units_path=UNITS, evidence_path=EVIDENCE):
    """Return (units by id, status by id, errors)."""
    listed = yaml.safe_load(Path(units_path).read_text(encoding="utf-8"))["units"]
    units = {u["id"]: u for u in listed}
    errors = [] if len(units) == len(listed) else ["work unit IDs are not unique"]
    errors += [f"{u['id']}: kind must be number or verdict" for u in listed if u["kind"] not in KINDS]
    found = {i: [] for i in units}
    for path in sorted(Path(evidence_path).glob("*/*.yaml")):
        try:
            entry = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError:
            errors.append(f"{path.name}: not valid YAML")
            continue
        issues = problems(entry, units)
        if not issues and path.parent.name != entry["unit"]:
            issues = ["file is in the wrong unit folder"]
        if issues:
            errors.append(f"{path.parent.name}/{path.name}: " + "; ".join(issues))
        else:
            found[entry["unit"]].append(entry)
    return units, {i: status(e) for i, e in found.items()}, errors


def table():
    units, state, _ = load()
    lines = ["| Unit | Question | Skill that helps | Decides | State |", "|---|---|---|---|---|"]
    link = "https://github.com/ideascoops-bit/coop-research/issues/{}"
    names = {i: f"[{i}]({link.format(u['issue'])})" if u.get("issue") else f"`{i}`" for i, u in units.items()}
    lines += [f"| {names[i]} | {u['question']} | {u['skill']} | {u['decides']} | {state[i]} |" for i, u in units.items()]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    _, _, found_errors = load()
    print(table())
    print("\n".join(found_errors) or "No errors in submitted evidence.")
    sys.exit(1 if found_errors else 0)
