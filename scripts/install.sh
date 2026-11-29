#!/usr/bin/env bash
# Install PM Agent Squad agents for Claude Code.
# Usage: ./scripts/install.sh [target_dir]   (default: ~/.claude/agents)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="${1:-$HOME/.claude/agents}"
mkdir -p "$TARGET"
count=0
for f in "$ROOT"/agents/pm-*.md; do
  cp "$f" "$TARGET/"
  echo "  installed $(basename "$f")"
  count=$((count + 1))
done
echo "✅ Installed $count PM agents to $TARGET"
