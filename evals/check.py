#!/usr/bin/env python3
"""Check PM Agent Squad outputs against fixed test cases.

Each case in evals/cases/<case>/case.json lists, per agent, what a good answer
must contain and must never contain. Default checks per agent live in
evals/agent-checks.json.

Usage:
  python3 evals/check.py                  # self-test: references must pass, counterexamples must fail
  python3 evals/check.py --outputs DIR    # check real agent outputs saved as DIR/<case>/<agent>.md
  python3 evals/check.py --outputs DIR --case 02-solid-plan

Only the Python standard library is used.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "cases"
DEFAULTS = json.loads((ROOT / "agent-checks.json").read_text(encoding="utf-8"))


def compile_pattern(check):
    flags = re.MULTILINE
    if not check.get("case_sensitive"):
        flags |= re.IGNORECASE
    return re.compile(check["pattern"], flags)


def checks_for(agent, spec):
    """Combine default checks with case-specific ones."""
    must, must_not = [], []
    if spec.get("use_default_checks", True):
        for group in ("all", agent):
            d = DEFAULTS.get(group, {})
            must += d.get("must", [])
            must_not += d.get("must_not", [])
    must += spec.get("must", [])
    must_not += spec.get("must_not", [])
    return must, must_not, spec.get("max", [])


def evaluate(text, agent, spec):
    """Return a list of failure messages (empty list = pass)."""
    must, must_not, maxes = checks_for(agent, spec)
    failures = []
    for c in must:
        if not compile_pattern(c).search(text):
            failures.append(f"missing: {c['why']}")
    for c in must_not:
        m = compile_pattern(c).search(text)
        if m:
            failures.append(f"must not: {c['why']} (found {m.group(0).strip()[:40]!r})")
    for c in maxes:
        n = len(compile_pattern(c).findall(text))
        if n > c["max"]:
            failures.append(f"too many: {c['why']} ({n} > {c['max']})")
    return failures


def load_cases(only=None):
    for case_dir in sorted(p for p in CASES.iterdir() if p.is_dir()):
        if only and case_dir.name != only:
            continue
        spec = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
        yield case_dir, spec


def self_test(only=None):
    ok = True
    for case_dir, case in load_cases(only):
        print(f"\n{case_dir.name}: {case['title']}")
        for agent, spec in case["agents"].items():
            ref = spec.get("reference")
            if ref:
                fails = evaluate((case_dir / ref).read_text(encoding="utf-8"), agent, spec)
                status = "PASS" if not fails else "FAIL"
                ok &= not fails
                print(f"  [{status}] {agent} reference")
                for f in fails:
                    print(f"         - {f}")
            for bad in spec.get("counterexamples", []):
                fails = evaluate((case_dir / bad).read_text(encoding="utf-8"), agent, spec)
                caught = bool(fails)
                ok &= caught
                print(f"  [{'PASS' if caught else 'FAIL'}] {agent} counterexample is rejected"
                      f" ({len(fails)} problem(s) found)" if caught else
                      f"  [FAIL] {agent} counterexample was NOT caught: {bad}")
    return ok


def check_outputs(out_dir, only=None):
    out_dir = Path(out_dir)
    total = passed = missing = 0
    for case_dir, case in load_cases(only):
        print(f"\n{case_dir.name}: {case['title']}")
        for agent, spec in case["agents"].items():
            f = out_dir / case_dir.name / f"{agent}.md"
            total += 1
            if not f.exists():
                missing += 1
                print(f"  [SKIP] {agent} (no output at {f})")
                continue
            fails = evaluate(f.read_text(encoding="utf-8"), agent, spec)
            passed += not fails
            print(f"  [{'PASS' if not fails else 'FAIL'}] {agent}")
            for msg in fails:
                print(f"         - {msg}")
    ran = total - missing
    print(f"\nScore: {passed}/{ran} outputs passed ({missing} skipped)")
    return ran > 0 and passed == ran


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outputs", help="directory of real agent outputs: <dir>/<case>/<agent>.md")
    ap.add_argument("--case", help="only run this case (folder name)")
    args = ap.parse_args()
    ok = check_outputs(args.outputs, args.case) if args.outputs else self_test(args.case)
    print("\n✅ All checks passed" if ok else "\n❌ Some checks failed")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
