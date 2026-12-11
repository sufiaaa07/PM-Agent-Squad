#!/usr/bin/env python3
"""Copy the shared rules in shared/*.md into every agent file.

Each agent marks where a shared rule goes:

    <!-- shared:input-rules -->
    ...written by this script...
    <!-- /shared:input-rules -->

Usage:
  python3 scripts/sync-shared.py           # rewrite the blocks from shared/
  python3 scripts/sync-shared.py --check   # fail if any block is out of date (CI)

Only the Python standard library is used.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared"
AGENTS = ROOT / "agents"
BLOCK = re.compile(r"(<!-- shared:([a-z0-9-]+) -->\n)(.*?)(<!-- /shared:\2 -->)", re.S)


def shared_text(name):
    f = SHARED / f"{name}.md"
    if not f.exists():
        raise SystemExit(f"Unknown shared block '{name}': no {f.relative_to(ROOT)}")
    return f.read_text(encoding="utf-8").strip() + "\n"


def synced(text):
    return BLOCK.sub(lambda m: m.group(1) + shared_text(m.group(2)) + m.group(4), text)


def main():
    check = "--check" in sys.argv[1:]
    stale = []
    for f in sorted(AGENTS.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        new = synced(text)
        if new != text:
            stale.append(f.relative_to(ROOT).as_posix())
            if not check:
                f.write_text(new, encoding="utf-8")
    if check:
        if stale:
            print("These agents don't match shared/. Run `python3 scripts/sync-shared.py`:")
            for s in stale:
                print(f"  {s}")
            sys.exit(1)
        print("✅ Shared rules are in sync")
    else:
        print(f"Updated {len(stale)} agent file(s)" if stale else "Already in sync")


if __name__ == "__main__":
    main()
