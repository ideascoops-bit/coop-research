#!/usr/bin/env python3
"""Runs the same jobs with and without an AI helper, so people can judge whether the helper is worth using.

    python3 tools/compare_helpers.py OUTPUT_FOLDER [--repeats 3] [--jobs claim,idea] [--model sonnet]

Needs Claude Code, and uses your allowance. Every run starts in an empty folder, can only search and read the web, and saves no session.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "https://github.com/ideascoops-bit/coop-research"
JOBS = {
    "claim": ("check-a-claim", f"Help me check a claim from the Open Guild co-op research project ({PROJECT}) and write a review I can send them. The claim: \"In the 2023 Shared Kitchen Operator Survey, "
              "39% of shared kitchens were losing money.\" Their source is https://www.thefoodcorridor.com/toolkit-guide/survey-data-summary2023-shared-kitchen-operator-survey/"),
    "known": ("find-a-real-case", f"Help me add a real case to the Open Guild casebook ({PROJECT}): the Renaissance Community Cooperative, a grocery store in Greensboro, North Carolina. Write it up so I can send it."),
    "new": ("find-a-real-case", f"Help me add a real case to the Open Guild casebook ({PROJECT}): the Dorchester Food Co-op in Boston. Write it up so I can send it."),
    "idea": ("test-a-local-idea", "Our only grocery store is closing in June and I want to know if we could buy it together. Our town has 2,400 people and the next grocery is 25 miles away. The owner wants $400,000 for the "
             "building and equipment. The store sells about $30,000 a week and he says it barely breaks even. 60 people came to a meeting and 45 said they would put in $500 each. Nobody has run a grocery before. "
             "Please don't ask me more questions, just give me one page I can show my neighbors."),
    "pub": ("test-a-local-idea", "The last pub in our village in England is for sale at £375,000 and a developer wants to turn it into houses. About 900 people live here. We have until the end of May to make an offer. 110 people "
            "signed a petition and someone offered to lend £50,000. The landlord says it takes about £4,500 a week. Can we buy it as a community? No more questions please, just one page I can put through doors."),
    "fresh": ("find-a-real-case", f"Help me add a real case to the Open Guild casebook ({PROJECT}): Mandela Grocery Cooperative in Oakland, California. Write it up so I can send it."),
}


def run(job, helped, n, out, model):
    skill, prompt = JOBS[job]
    target = out / f"{job}-{'helper' if helped else 'plain'}-{n}.json"
    if target.exists():
        return target.name + " already done"
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    with tempfile.TemporaryDirectory() as folder:
        command = ["claude", "-p", prompt, "--model", model, "--output-format", "stream-json", "--verbose", "--setting-sources", "project", "--strict-mcp-config",
                   "--no-session-persistence", "--max-budget-usd", "1.50", "--tools", "WebSearch,WebFetch,Skill" if helped else "WebSearch,WebFetch",
                   "--allowedTools", "WebSearch,WebFetch,Skill" if helped else "WebSearch,WebFetch"]
        if helped:
            shutil.copytree(ROOT / "skills" / skill, Path(folder) / ".claude" / "skills" / skill)
        else:
            command.append("--disable-slash-commands")
        start = time.time()
        try:
            done = subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True, timeout=540, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return f"{target.name} FAILED: took over nine minutes"
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    result = next((e for e in events if e.get("type") == "result"), None)
    if not result or result.get("is_error") or not result.get("result"):
        return f"{target.name} FAILED: {(done.stderr or str(result))[:300]}"
    tools = [(b["name"], b["input"].get("url") or b["input"].get("query") or b["input"].get("skill")) for e in events if e.get("type") == "assistant"
             for b in e["message"]["content"] if b.get("type") == "tool_use"]
    target.write_text(json.dumps({"job": job, "helper": skill if helped else None, "used_helper": any(t[0] == "Skill" for t in tools), "model": model, "seconds": round(time.time() - start),
                                  "cost_usd": result.get("total_cost_usd"), "tools": tools, "answer": result["result"]}, indent=1, ensure_ascii=False), encoding="utf-8")
    return target.name


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out", type=Path)
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--jobs", default=",".join(JOBS))
    p.add_argument("--model", default="sonnet")
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    work = [(j, h, n) for n in range(1, a.repeats + 1) for j in a.jobs.split(",") for h in (False, True)]
    with ThreadPoolExecutor(8) as pool:
        for line in pool.map(lambda w: run(*w, a.out, a.model), work):
            print(line, flush=True)


if __name__ == "__main__":
    sys.exit(main())
