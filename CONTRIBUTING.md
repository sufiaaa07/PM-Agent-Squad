# Contributing to PM Agent Squad

Thanks for helping make this squad better. Contributions from working PMs, designers, engineers, and researchers are all welcome.

## Ways to contribute

- **New agent**: a PM specialty that's missing (pricing, user interviews, competitive analysis, PM interview coaching, B2B sales discovery).
- **New workflow**: a repeatable sequence of agents for a common PM situation.
- **New worked example**: run a workflow on a fictional scenario and commit the outputs.
- **Improvements**: sharper rules, better templates, fixes.

## Agent file format

Put agents in `agents/` with a file name starting with `pm-`. Each file needs:

```yaml
---
name: pm-your-agent        # lowercase-hyphenated, same as the file name
title: PM Your Agent       # human-readable name
description: One sentence on what it does and produces.
color: "#HEX"
emoji: 🧪
vibe: One memorable line.
tools: Read, Grep, Glob, Write, Edit   # only what the agent needs
squad_role: discover | frame | define | measure | challenge | prioritize | launch | align | follow-through | other
---
```

And these sections: `## 🧠 Identity`, `## 🎯 Core Mission`, `## 🚨 Critical Rules`, `## 🧭 Input Check`, `## 🎚️ Confidence`, `## 🛠️ Deliverables`, `## 🔄 Workflow`, `## 📏 Success Metrics`.

Rules every agent shares (stopping on thin input, labelling assumptions, the confidence scale) live in [`shared/`](shared). In a new agent, put empty `<!-- shared:input-rules -->` and `<!-- shared:confidence -->` blocks where they go (copy them from any existing agent) and run `python3 scripts/sync-shared.py` to fill them in. Don't edit those blocks by hand; edit the file in `shared/` and re-run the script.

Run `./scripts/lint.sh` and `python3 evals/check.py` before opening a pull request. CI runs both.

If you add or change an agent, add or update a test case in [`evals/`](evals) so we can tell whether it still works.

## Guidelines

- Keep agents practical: every agent should produce something a PM would actually paste into a doc.
- Use fictional data in examples, and label it as fictional.
- Don't copy text from other prompt libraries or books; write it in your own words and credit frameworks you rely on.
