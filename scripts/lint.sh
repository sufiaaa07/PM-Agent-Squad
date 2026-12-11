#!/usr/bin/env bash
# Check every agent file has the required frontmatter and sections.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FIELDS=(name title description color emoji vibe tools squad_role)
SECTIONS=("Identity" "Core Mission" "Critical Rules" "Input Check" "Confidence" "Deliverables" "Workflow" "Success Metrics")
errors=0
for f in "$ROOT"/agents/*.md; do
  rel="${f#$ROOT/}"
  if [ "$(head -n1 "$f")" != "---" ]; then
    echo "ERROR $rel: missing frontmatter"; errors=$((errors + 1)); continue
  fi
  fm="$(awk 'NR==1{next} /^---$/{exit} {print}' "$f")"
  for k in "${FIELDS[@]}"; do
    grep -qE "^$k:[[:space:]]*[^[:space:]]" <<<"$fm" || { echo "ERROR $rel: missing '$k'"; errors=$((errors + 1)); }
  done
  name="$(sed -n 's/^name:[[:space:]]*//p' <<<"$fm" | head -n1)"
  slug="$(basename "$f" .md)"
  if ! [[ "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
    echo "ERROR $rel: name '$name' must be lowercase-hyphenated"; errors=$((errors + 1))
  elif [ "$name" != "$slug" ]; then
    echo "ERROR $rel: name '$name' should match file name '$slug'"; errors=$((errors + 1))
  fi
  for s in "${SECTIONS[@]}"; do
    grep -qE "^## .*$s" "$f" || { echo "ERROR $rel: missing section '$s'"; errors=$((errors + 1)); }
  done
done
python3 "$ROOT/scripts/sync-shared.py" --check || errors=$((errors + 1))
if [ "$errors" -gt 0 ]; then echo "❌ $errors problem(s) found"; exit 1; fi
echo "✅ All agents pass lint"
