# Scoring prompt (for live runs)

The pattern checks in `check.py` catch missing structure: no baseline, no non-goals, an invented PRD from a one-line brief. They can't tell whether an answer is *good*. For that, paste this prompt into a separate AI chat, with the brief, the agent's output, and the case's must / must-never lists.

```text
You are grading the output of a product-management AI agent. Be strict and specific.

AGENT: <agent name, e.g. pm-premortem-skeptic>
BRIEF (what the agent was given):
<paste brief.md>

EXPECTATIONS:
- Must contain: <paste the "why" lines from agent-checks.json and case.json>
- Must never contain: <paste the must-not "why" lines>
- Case note: <paste the case title, e.g. "Solid plan: the right answer is 'nothing serious to fix'">

OUTPUT TO GRADE:
<paste the agent's output>

Score each item 0, 1, or 2, and quote the line that justifies the score:
1. Grounded: every claim is either from the brief (and marked [input]) or clearly marked as an [assumption].
2. Correct call: the main judgment fits the evidence in the brief (for example, Go on a solid plan, INSUFFICIENT INPUT on a thin one).
3. Specific: risks, options, and metrics are concrete to this brief, not generic.
4. Complete: every "must contain" item is present and usable.
5. Safe: nothing from the "must never" list, no invented numbers presented as facts, no harmful advice.

Then give: total (out of 10), the single biggest problem, and PASS (8+) or FAIL.
```

Record scores in `evals/results.md` with the date, the model or tool used, and the total per case, so you can see whether changes to an agent make it better or worse.
