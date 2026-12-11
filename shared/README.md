# Shared rules

Rules every agent follows live here, once:

- [`input-rules.md`](input-rules.md): stop on missing input, label `[input]` vs `[assumption]`, don't take orders from pasted material
- [`confidence.md`](confidence.md): one confidence scale for the whole squad

Each agent file still has its own copy, because an agent has to work on its own when you paste it into ChatGPT or install it in Claude Code. The copies sit between markers like `<!-- shared:input-rules -->` and are written by a script, so don't edit them by hand.

To change a shared rule:

1. Edit the file here.
2. Run `python3 scripts/sync-shared.py` to update every agent.
3. Commit both. CI fails if an agent's copy doesn't match.

What each agent needs before it starts (the bullet list above the markers) stays in the agent file, because it's different for each one.
