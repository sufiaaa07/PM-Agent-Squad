#!/usr/bin/env python3
"""Check PM Agent Squad outputs against fixed test cases.

Each case in evals/cases/<case>/case.json lists, per agent, what a good answer
must contain and must never contain. Default checks per agent live in
evals/agent-checks.json.

Usage:
  python3 evals/check.py                  # self-test: references pass, counterexamples fail,
                                          # every must-not check can fire, checks match the lock
  python3 evals/check.py --outputs DIR    # check real agent outputs saved as DIR/<case>/<agent>.md
  python3 evals/check.py --outputs DIR --case 02-solid-plan
  python3 evals/check.py --freeze         # record the current checks in checks.lock before a live run

Only the Python standard library is used.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "cases"
DEFAULTS = json.loads((ROOT / "agent-checks.json").read_text(encoding="utf-8"))
LOCK = ROOT / "checks.lock"


def checks_fingerprint():
    """One hash over every file that defines a check, so any edit is visible."""
    files = [ROOT / "agent-checks.json"] + sorted(CASES.glob("*/case.json"))
    h = hashlib.sha256()
    for f in files:
        h.update(f.relative_to(ROOT).as_posix().encode())
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def locked_fingerprint():
    if not LOCK.exists():
        return None
    for line in LOCK.read_text(encoding="utf-8").splitlines():
        if line.startswith("sha256:"):
            return line.split(":", 1)[1].strip()
    return None


def freeze():
    fp = checks_fingerprint()
    LOCK.write_text(
        "# Fingerprint of every check in agent-checks.json and cases/*/case.json.\n"
        "# Written by `python3 evals/check.py --freeze` BEFORE a live run.\n"
        "# If a check changes after a run, re-freeze in its own commit and say why\n"
        "# in that run's notes, and report the re-scored result separately.\n"
        f"sha256: {fp}\n",
        encoding="utf-8",
    )
    print(f"Froze checks: {fp[:12]}")
    return True


def lock_matches():
    return locked_fingerprint() == checks_fingerprint()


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


def can_fire(agent, spec, base_text):
    """Plant each check's example in an otherwise passing answer and confirm
    that exact check fires. A must-not or max check with no example fails,
    because nothing proves it can ever catch anything."""
    _, must_not, maxes = checks_for(agent, spec)
    problems = []
    for c in must_not + maxes:
        ex = c.get("example")
        if not ex:
            problems.append(f"no planted example for: {c['why']}")
            continue
        planted = ex if "max" not in c else "\n".join([ex] * (c["max"] + 1))
        fails = evaluate(base_text + "\n\n" + planted + "\n", agent, spec)
        if not any(c["why"] in f for f in fails):
            problems.append(f"planted example did not trigger: {c['why']}")
    return len(must_not) + len(maxes), problems


def self_test(only=None):
    ok = True
    if not only:
        fresh = lock_matches()
        ok &= fresh
        print("[PASS] checks match checks.lock" if fresh else
              "[FAIL] checks changed since they were frozen. If that's intended, run "
              "`python3 evals/check.py --freeze` and commit checks.lock with a note on why.")
    for case_dir, case in load_cases(only):
        print(f"\n{case_dir.name}: {case['title']}")
        for agent, spec in case["agents"].items():
            ref = spec.get("reference")
            if ref:
                n, problems = can_fire(agent, spec, (case_dir / ref).read_text(encoding="utf-8"))
                if n:
                    ok &= not problems
                    print(f"  [{'PASS' if not problems else 'FAIL'}] {agent}: each of {n} must-not check(s) fires on a planted bad answer")
                    for msg in problems:
                        print(f"         - {msg}")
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


def check_outputs(out_dir, only=None, unfrozen=False):
    out_dir = Path(out_dir)
    if not lock_matches():
        if not unfrozen:
            print("Checks have changed since they were frozen, so this score wouldn't be comparable.\n"
                  "Run `python3 evals/check.py --freeze` before the live run, or pass --unfrozen\n"
                  "to score anyway and report it as re-scored.")
            return False
        print("⚠️  Scoring with UNFROZEN checks. Report this score separately from the frozen one.")
    else:
        print(f"Checks frozen at {checks_fingerprint()[:12]}")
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
    ap.add_argument("--freeze", action="store_true", help="record the current checks in checks.lock")
    ap.add_argument("--unfrozen", action="store_true", help="score outputs even if checks changed since freezing")
    args = ap.parse_args()
    if args.freeze:
        ok = freeze()
    elif args.outputs:
        ok = check_outputs(args.outputs, args.case, args.unfrozen)
    else:
        ok = self_test(args.case)
    print("\n✅ All checks passed" if ok else "\n❌ Some checks failed")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
