#!/usr/bin/env python3
"""Run every agent on every test case and save the answers for scoring.

Each run starts a fresh Claude Code session in headless mode (`claude -p`).
The agent file is the system prompt, the case's brief.md is the only message,
and all tools and MCP servers are off. The agent sees nothing else: no repo,
no reference answers, no other agents' outputs. Uses your Claude Code login.

Usage:
  python3 evals/run-agents.py --out evals/runs/2026-12-11
  python3 evals/run-agents.py --out DIR --case 02-solid-plan
  python3 evals/run-agents.py --out DIR --jobs 4        # run 4 at a time

Then score it:
  python3 evals/judge.py --outputs DIR --via claude-code
"""
import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import check

REPO = check.ROOT.parent
MODEL = "claude-opus-5-5"
TOOLS_OFF = "Bash,Edit,Write,Read,Glob,Grep,WebSearch,WebFetch,Task,NotebookEdit"
ASK = ("Here is the brief you've been given. Produce your deliverable for it, following your "
       "instructions exactly. Output only the deliverable in Markdown.\n\n")


def system_prompt(agent):
    text = (REPO / "agents" / f"{agent}.md").read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text.split("---", 2)[2]  # drop the YAML header
    return text.strip()


def run_one(job):
    case_dir, agent, out_file, raw_file, model = job
    prompt = ASK + (case_dir / "brief.md").read_text(encoding="utf-8")
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--no-session-persistence",
           "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
           "--system-prompt", system_prompt(agent), "--disallowedTools", TOOLS_OFF]
    with tempfile.TemporaryDirectory() as empty:
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=empty, timeout=900)
    raw_file.write_text(proc.stdout or proc.stderr, encoding="utf-8")
    try:
        d = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return f"  FAILED {case_dir.name} / {agent}: {(proc.stderr or proc.stdout)[:200]}"
    if d.get("is_error") or not d.get("result"):
        return f"  FAILED {case_dir.name} / {agent}: {str(d.get('result'))[:200]}"
    out_file.write_text(d["result"].strip() + "\n", encoding="utf-8")
    cost = d.get("total_cost_usd")
    return f"  done {case_dir.name} / {agent}" + (f" (${cost:.2f})" if cost else "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="folder to save answers in: <out>/<case>/<agent>.md")
    ap.add_argument("--case", help="only this case (folder name)")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--jobs", type=int, default=4, help="how many to run at once")
    args = ap.parse_args()

    if not check.lock_matches():
        print("Checks have changed since they were frozen. Run `python3 evals/check.py --freeze` and commit it first.")
        sys.exit(1)
    out = Path(args.out)
    raw = out / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    jobs = []
    for case_dir, case in check.load_cases(args.case):
        (out / case_dir.name).mkdir(exist_ok=True)
        for agent in case["agents"]:
            jobs.append((case_dir, agent, out / case_dir.name / f"{agent}.md",
                         raw / f"{case_dir.name}--{agent}.json", args.model))
    print(f"Running {len(jobs)} agent(s) with {args.model}, {args.jobs} at a time...")
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(run_one, jobs))
    for line in results:
        print(line)
    failed = sum(line.lstrip().startswith("FAILED") for line in results)
    print(f"\n{len(jobs) - failed} of {len(jobs)} saved under {out}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
