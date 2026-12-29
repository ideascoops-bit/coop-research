#!/usr/bin/env python3
"""Checks the AI helpers in skills/ and copies them to the website for download.

    python3 tools/skills.py
"""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
SITE = ROOT / "site" / "skills"
RULES = "## Rules that always apply"


def load():
    """{name: full text} for each helper."""
    return {p.parent.name: p.read_text(encoding="utf-8") for p in sorted(SKILLS.glob("*/SKILL.md"))}


def problems(skills, root=ROOT):
    """What breaks the open format (https://agentskills.io/specification), our own rules, or a link into this repository."""
    bad = []
    shared = {text.split(RULES)[-1] for text in skills.values()}
    if len(shared) > 1:
        bad.append("the shared rules differ between helpers")
    for name, text in skills.items():
        parts = text.split("---\n", 2)
        head = yaml.safe_load(parts[1]) if len(parts) == 3 and not parts[0] else {}
        if head.get("name") != name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            bad.append(f"{name}: the name must match its folder and use lowercase letters, numbers and single hyphens")
        if not 1 <= len(head.get("description", "")) <= 1024:
            bad.append(f"{name}: needs a description of up to 1,024 characters")
        if RULES not in text:
            bad.append(f"{name}: needs the shared rules")
        for path in re.findall(r"coop-research/(?:blob/)?main/([^\s)>]+)", text):
            if not (root / path).exists():
                bad.append(f"{name}: {path} does not exist")
        for form in re.findall(r"template=([\w.-]+)", text):
            if not (root / ".github" / "ISSUE_TEMPLATE" / form).exists():
                bad.append(f"{name}: form {form} does not exist")
    return bad


def results_markdown():
    """How often judges preferred the answer made with a helper."""
    data = json.loads((ROOT / "skills" / "results" / "results.json").read_text(encoding="utf-8"))
    names = {"claim": "Check a claim: a wrong number we planted", "known": "Real case: one already in our casebook", "new": "Real case: Dorchester Food Co-op",
             "fresh": "Real case: Mandela Grocery *(new job)*", "idea": "Local idea: buy the grocery store", "pub": "Local idea: buy the village pub *(new job)*"}
    rows = ["| Job | Round 1: helper preferred | Round 2, after we improved two helpers | Time: plain, then helper |", "|---|---:|---:|---:|"]
    for job, name in names.items():
        cells = []
        for r in (1, 2):
            votes = [p["better"] for p in data["preferences"] if p["round"] == r and p["job"] == job]
            cells.append(f"{votes.count('helper')} of {len(votes)}" if votes else "not run")
        last = max(a["round"] for a in data["answers"] if a["job"] == job)
        times = [sorted(a["seconds"] for a in data["answers"] if a["round"] == last and a["job"] == job and bool(a["helper"]) == h)[1] for h in (False, True)]
        rows.append(f"| {name} | {cells[0]} | {cells[1]} | {times[0]}s, {times[1]}s |")
    return "\n".join(rows) + "\n"


def published():
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(SITE.glob("*.md"))}


def publish(skills):
    SITE.mkdir(exist_ok=True)
    for name, text in skills.items():
        (SITE / f"{name}.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    found = load()
    print("\n".join(problems(found)) or f"{len(found)} helpers follow the rules")
