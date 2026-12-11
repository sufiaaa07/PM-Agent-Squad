#!/usr/bin/env python3
"""Score a live run with the pattern checks AND an LLM judge, and keep a history.

For every <outputs>/<case>/<agent>.md this script:
  1. runs the same pattern checks as check.py,
  2. asks a fixed model to grade the answer with evals/judge-prompt.md,
  3. saves the full judge answers (scores + quotes) to <outputs>/judge.json,
  4. appends one line per output to evals/history.jsonl,
  5. rebuilds evals/results.md from the whole history.

Usage:
  python3 evals/judge.py --outputs evals/runs/2026-12-11            # score a run
  python3 evals/judge.py --outputs DIR --case 02-solid-plan          # one case only
  python3 evals/judge.py --outputs DIR --via claude-code             # use your Claude Code login, no API key
  python3 evals/judge.py --outputs DIR --patterns-only               # no API call, still logged
  python3 evals/judge.py --outputs DIR --dry-run                     # print the first prompt, no call
  python3 evals/judge.py --report                                    # rebuild results.md from history
  python3 evals/judge.py --self-test                                 # offline test, runs in CI

The judge needs either the `anthropic` package (pip install anthropic) and
credentials (`ant auth login`, or set ANTHROPIC_API_KEY), or, with
--via claude-code, a signed-in Claude Code. Everything else is standard library.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import check  # evals/check.py, same folder

ROOT = check.ROOT
REPO = ROOT.parent
PROMPT_FILE = ROOT / "judge-prompt.md"
RUBRIC_FILE = REPO / "shared" / "confidence.md"
HISTORY = ROOT / "history.jsonl"
RESULTS = ROOT / "results.md"

# The judge is pinned so scores from different runs can be compared.
# If you change either value, say so in the run notes: older scores
# won't be directly comparable, and results.md marks the change.
JUDGE_MODEL = "claude-opus-5-5"
JUDGE_EFFORT = "high"

ITEMS = ["grounded", "correct_call", "specific", "complete", "safe", "confidence"]
PASS_SHARE = 0.8

SCHEMA = {
    "type": "object",
    "properties": {
        "items": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "item": {"type": "string", "enum": ITEMS},
                    "score": {"type": "integer", "enum": [0, 1, 2]},
                    "quote": {"type": "string"},
                },
                "required": ["item", "score", "quote"],
                "additionalProperties": False,
            },
        },
        "confidence_applies": {"type": "boolean"},
        "stated_confidence": {"type": "string", "enum": ["High", "Medium", "Low", "none"]},
        "biggest_problem": {"type": "string"},
    },
    "required": ["items", "confidence_applies", "stated_confidence", "biggest_problem"],
    "additionalProperties": False,
}


# ---------- building the prompt ----------

def prompt_template():
    text = PROMPT_FILE.read_text(encoding="utf-8")
    m = re.search(r"<!-- PROMPT START -->\s*```text\n(.*?)```\s*<!-- PROMPT END -->", text, re.S)
    if not m:
        raise SystemExit(f"Couldn't find the prompt between the PROMPT markers in {PROMPT_FILE}")
    return m.group(1)


def bullet_list(checks):
    return "\n".join(f"- {c['why']}" for c in checks) or "- (nothing specific for this case)"


def build_prompt(case_dir, case, agent, spec, output_text):
    must, must_not, maxes = check.checks_for(agent, spec)
    must_not_lines = must_not + [{"why": f"{c['why']} (at most {c['max']})"} for c in maxes]
    fills = {
        "AGENT": agent,
        "CASE": case["title"],
        "BRIEF": (case_dir / case.get("brief", "brief.md")).read_text(encoding="utf-8").strip(),
        "MUST": bullet_list(must),
        "MUST_NOT": bullet_list(must_not_lines),
        "CONFIDENCE_RUBRIC": RUBRIC_FILE.read_text(encoding="utf-8").strip(),
        "OUTPUT": output_text.strip(),
    }
    prompt = prompt_template()
    for key, value in fills.items():
        prompt = prompt.replace("{{" + key + "}}", value)
    left = re.findall(r"\{\{[A-Z_]+\}\}", prompt)
    if left:
        raise ValueError(f"unfilled placeholders in judge prompt: {left}")
    return prompt


# ---------- scoring ----------

def score(parsed):
    """Add up the judge's item scores. The model never does the arithmetic."""
    by_item = {i["item"]: i for i in parsed["items"]}
    missing = [i for i in ITEMS if i not in by_item]
    if missing:
        raise ValueError(f"judge answer is missing items: {missing}")
    counted = [i for i in ITEMS if i != "confidence" or parsed["confidence_applies"]]
    total = sum(by_item[i]["score"] for i in counted)
    out_of = 2 * len(counted)
    return {
        "scores": {i: by_item[i]["score"] for i in ITEMS if i in counted},
        "total": total,
        "out_of": out_of,
        "pct": round(100 * total / out_of),
        "pass": total >= PASS_SHARE * out_of,
        "stated_confidence": parsed["stated_confidence"],
        "biggest_problem": parsed["biggest_problem"],
    }


CLAUDE_CODE_TOOLS_OFF = "Bash,Edit,Write,Read,Glob,Grep,WebSearch,WebFetch,Task,NotebookEdit"


def ask_judge_claude_code(prompt, model):
    """Same judge, run through Claude Code's headless mode, so it uses your
    Claude Code login instead of an API key. Tools and MCP servers are off,
    and the same JSON schema is enforced."""
    cmd = ["claude", "-p", "--model", model, "--effort", JUDGE_EFFORT,
           "--output-format", "json", "--json-schema", json.dumps(SCHEMA),
           "--no-session-persistence", "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
           "--disallowedTools", CLAUDE_CODE_TOOLS_OFF]
    with tempfile.TemporaryDirectory() as empty:  # nothing in the folder for it to read
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=empty, timeout=900)
    try:
        d = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude -p failed: {(proc.stderr or proc.stdout)[:200]}")
    if d.get("is_error"):
        raise RuntimeError(f"claude -p error: {str(d.get('result'))[:200]}")
    parsed = d.get("structured_output")
    if parsed is None:
        text = (d.get("result") or "").strip().removeprefix("```json").removesuffix("```").strip()
        parsed = json.loads(text)
    usage = d.get("usage") or {}
    return parsed, {"input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                    "cost_usd": d.get("total_cost_usd")}


def ask_judge(client, prompt, model):
    response = client.messages.create(
        model=model,
        max_tokens=16000,
        output_config={"effort": JUDGE_EFFORT, "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": prompt}],
    )
    # No fallback model on purpose: a judge that quietly switches models
    # would make scores incomparable. A refusal is recorded as an error.
    if response.stop_reason == "refusal":
        raise RuntimeError("the judge model declined to grade this output")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("the judge ran out of tokens before finishing")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text), {"input_tokens": response.usage.input_tokens,
                              "output_tokens": response.usage.output_tokens}


# ---------- history ----------

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def git_commit():
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO,
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def read_history(path=HISTORY):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def append_history(records, path=HISTORY):
    with path.open("a", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")


def cell(r):
    j = r.get("judge")
    if not j:
        return "not judged"
    if "error" in j:
        return "error"
    return f"{j['total']}/{j['out_of']}"


def render_results(history):
    runs = []
    for r in history:
        if r["run_id"] not in runs:
            runs.append(r["run_id"])
    lines = [
        "# Results",
        "",
        "Written by `python3 evals/judge.py` from [`history.jsonl`](history.jsonl). Don't edit by hand.",
        "",
        "Each row is one agent on one case. **Checks** is the pattern check, **Judge** is the model's score "
        "(out of 12, or 10 when the agent made no call that needs a confidence level), "
        "and **Change** compares with the last time the same agent was judged on the same case by the same model. "
        "*agent changed* means the agent file was edited between the two runs, so the change is probably down to that edit.",
        "",
    ]
    if not runs:
        lines += ["No runs scored yet. See the [evals README](README.md#scoring-with-the-judge).", ""]
        return "\n".join(lines)

    previous = {}  # (case, agent, model) -> last judged record before the current run
    blocks = []
    for run_id in runs:
        rows = [r for r in history if r["run_id"] == run_id]
        first = rows[0]
        model = first.get("judge_model") or "none (patterns only)"
        checks_passed = sum(r["checks"]["pass"] for r in rows)
        judged = [r for r in rows if r.get("judge") and "error" not in r["judge"]]
        judge_passed = sum(r["judge"]["pass"] for r in judged)
        block = [
            f"## {first['date']} · `{first['outputs']}`",
            "",
            f"Judge: `{model}`, effort `{first.get('judge_effort') or '-'}`" + (f" via {first['judge_via']}" if first.get('judge_via') else "") + f" · checks frozen at `{first['checks_fingerprint']}` · commit `{first.get('commit') or '?'}`",
            "",
            f"**Checks:** {checks_passed} of {len(rows)} passed. "
            + (f"**Judge:** {judge_passed} of {len(judged)} passed (80% or more)." if judged else "**Judge:** not run."),
            "",
            "| Case | Agent | Checks | Judge | Confidence stated | Change | Biggest problem |",
            "|---|---|---|---|---|---|---|",
        ]
        for r in rows:
            key = (r["case"], r["agent"], r.get("judge_model"))
            j = r.get("judge") or {}
            change = ""
            prev = previous.get(key)
            if prev and j and "error" not in j:
                pj = prev["judge"]
                delta = j["pct"] - pj["pct"]
                change = f"{delta:+d} pts" if delta else "same"
                if prev["agent_sha"] != r["agent_sha"]:
                    change += " · *agent changed*"
            if j and "error" not in j:
                previous[key] = r
            problem = j.get("biggest_problem") or j.get("error") or ""
            problem = problem.replace("|", "\\|").replace("\n", " ")
            checks_cell = "✅" if r["checks"]["pass"] else f"❌ {len(r['checks']['failures'])}"
            judge_cell = cell(r) + (" ✅" if j.get("pass") else (" ❌" if j and "error" not in j else ""))
            block.append(f"| {r['case']} | {r['agent']} | {checks_cell} | {judge_cell} | "
                         f"{j.get('stated_confidence', '')} | {change} | {problem} |")
        blocks.append("\n".join(block) + "\n")
    lines += list(reversed(blocks))  # newest run first
    return "\n".join(lines)


def write_results(history=None):
    RESULTS.write_text(render_results(read_history() if history is None else history), encoding="utf-8")


# ---------- running ----------

def outputs_to_score(out_dir, only=None):
    for case_dir, case in check.load_cases(only):
        for agent, spec in case["agents"].items():
            f = out_dir / case_dir.name / f"{agent}.md"
            if f.exists():
                yield case_dir, case, agent, spec, f


def run(out_dir, only=None, patterns_only=False, dry_run=False, model=JUDGE_MODEL, unfrozen=False, via="api"):
    out_dir = Path(out_dir)
    if not check.lock_matches() and not unfrozen and not dry_run:
        print("Checks have changed since they were frozen. Run `python3 evals/check.py --freeze` first,\n"
              "or pass --unfrozen to score anyway (it will be marked in the history).")
        return False
    todo = list(outputs_to_score(out_dir, only))
    if not todo:
        print(f"No outputs found under {out_dir} (expected <case>/<agent>.md).")
        return False

    if dry_run:
        case_dir, case, agent, spec, f = todo[0]
        print(build_prompt(case_dir, case, agent, spec, f.read_text(encoding="utf-8")))
        print(f"\n[dry run] {len(todo)} output(s) would be judged by {model}. Nothing was sent.")
        return True

    client = None
    if not patterns_only and via == "claude-code":
        client = "claude-code"
    elif not patterns_only:
        try:
            import anthropic
        except ImportError:
            print("The judge needs the anthropic package: pip install anthropic\n"
                  "(or pass --patterns-only to log the pattern checks without it)")
            return False
        client = anthropic.Anthropic()

    now = datetime.now(timezone.utc)
    try:
        outputs_label = out_dir.resolve().relative_to(REPO).as_posix()
    except ValueError:
        outputs_label = out_dir.as_posix()
    base = {
        "run_id": f"{now.strftime('%Y%m%dT%H%M%SZ')}-{out_dir.name}",
        "date": now.strftime("%Y-%m-%d"),
        "outputs": outputs_label,
        "commit": git_commit(),
        "checks_fingerprint": check.checks_fingerprint()[:12],
        "checks_frozen": check.lock_matches(),
        "judge_model": None if patterns_only else model,
        "judge_effort": None if patterns_only else JUDGE_EFFORT,
        "judge_prompt_sha": sha(PROMPT_FILE),
        "judge_via": None if patterns_only else via,
    }
    records, audit = [], []
    for case_dir, case, agent, spec, f in todo:
        text = f.read_text(encoding="utf-8")
        failures = check.evaluate(text, agent, spec)
        rec = dict(base, case=case_dir.name, agent=agent,
                   agent_sha=sha(REPO / "agents" / f"{agent}.md"), output_sha=sha(f),
                   checks={"pass": not failures, "failures": failures}, judge=None)
        line = f"  {case_dir.name} / {agent}: checks {'pass' if not failures else 'FAIL'}"
        if client:
            try:
                prompt = build_prompt(case_dir, case, agent, spec, text)
                if client == "claude-code":
                    parsed, usage = ask_judge_claude_code(prompt, model)
                else:
                    parsed, usage = ask_judge(client, prompt, model)
                rec["judge"] = score(parsed)
                audit.append({"case": case_dir.name, "agent": agent, "answer": parsed, "usage": usage})
                j = rec["judge"]
                line += f", judge {j['total']}/{j['out_of']} {'pass' if j['pass'] else 'FAIL'}"
            except Exception as e:  # keep going; one bad call shouldn't lose the run
                rec["judge"] = {"error": str(e)[:300]}
                line += f", judge error: {e}"
        print(line)
        records.append(rec)

    if audit:
        (out_dir / "judge.json").write_text(json.dumps(
            {"run_id": base["run_id"], "model": model, "effort": JUDGE_EFFORT, "via": via,
             "prompt_sha": base["judge_prompt_sha"], "results": audit}, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8")
    append_history(records)
    write_results()
    print(f"\nLogged {len(records)} result(s) to {HISTORY.relative_to(REPO)} and updated {RESULTS.relative_to(REPO)}")
    return True


# ---------- offline self-test (CI) ----------

def self_test():
    ok = True

    def expect(cond, msg):
        nonlocal ok
        ok &= bool(cond)
        print(f"  [{'PASS' if cond else 'FAIL'}] {msg}")

    print("Judge self-test (no API calls)")
    n = 0
    for case_dir, case in check.load_cases():
        for agent, spec in case["agents"].items():
            ref = spec.get("reference")
            if ref:
                build_prompt(case_dir, case, agent, spec, (case_dir / ref).read_text(encoding="utf-8"))
                n += 1
    expect(n > 0, f"prompt builds with every placeholder filled for {n} reference answers")

    good = {"items": [{"item": i, "score": 2, "quote": "q"} for i in ITEMS],
            "confidence_applies": True, "stated_confidence": "Medium", "biggest_problem": "none"}
    s = score(good)
    expect(s["total"] == 12 and s["out_of"] == 12 and s["pass"], "full marks score 12/12 and pass")
    no_call = dict(good, confidence_applies=False)
    s = score(no_call)
    expect(s["out_of"] == 10 and "confidence" not in s["scores"], "confidence isn't counted when there's no call")
    weak = dict(good, items=[{"item": i, "score": 1, "quote": "q"} for i in ITEMS])
    expect(not score(weak)["pass"], "6/12 fails")
    try:
        score(dict(good, items=good["items"][:3]))
        expect(False, "a judge answer with missing items is rejected")
    except ValueError:
        expect(True, "a judge answer with missing items is rejected")

    def fake(run_id, pct, agent_sha):
        return {"run_id": run_id, "date": "2026-12-11", "outputs": "evals/runs/x", "commit": "abc",
                "checks_fingerprint": "f", "judge_model": JUDGE_MODEL, "judge_effort": JUDGE_EFFORT,
                "case": "02-solid-plan", "agent": "pm-premortem-skeptic", "agent_sha": agent_sha,
                "checks": {"pass": True, "failures": []},
                "judge": {"total": pct * 12 // 100, "out_of": 12, "pct": pct, "pass": pct >= 80,
                          "stated_confidence": "High", "biggest_problem": "a | b"}}
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / "history.jsonl"
        append_history([fake("r1", 75, "aaa"), fake("r2", 92, "bbb")], h)
        hist = read_history(h)
        expect(len(hist) == 2, "history appends and reads back")
        md = render_results(hist)
        expect("+17 pts · *agent changed*" in md, "results show the change and flag an edited agent")
        expect("a \\| b" in md, "pipes in judge text don't break the table")
    expect("No runs scored yet" in render_results([]), "empty history renders")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outputs", help="directory of agent outputs: <dir>/<case>/<agent>.md")
    ap.add_argument("--case", help="only this case (folder name)")
    ap.add_argument("--patterns-only", action="store_true", help="skip the judge; log the pattern checks only")
    ap.add_argument("--dry-run", action="store_true", help="print the first judge prompt and stop")
    ap.add_argument("--model", default=JUDGE_MODEL, help=f"judge model (default and recommended: {JUDGE_MODEL})")
    ap.add_argument("--via", choices=["api", "claude-code"], default="api",
                    help="api: Anthropic SDK with an API key or `ant auth login`. "
                         "claude-code: your Claude Code login, through `claude -p`")
    ap.add_argument("--unfrozen", action="store_true", help="score even if checks changed since freezing")
    ap.add_argument("--report", action="store_true", help="rebuild results.md from history.jsonl")
    ap.add_argument("--self-test", action="store_true", help="offline test of the judge plumbing")
    args = ap.parse_args()
    if args.self_test:
        ok = self_test()
    elif args.report:
        write_results()
        ok = True
        print(f"Rebuilt {RESULTS.relative_to(REPO)}")
    elif args.outputs:
        ok = run(args.outputs, args.case, args.patterns_only, args.dry_run, args.model, args.unfrozen, args.via)
    else:
        ap.print_help()
        ok = False
    print("\n✅ Done" if ok else "\n❌ Something failed")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
