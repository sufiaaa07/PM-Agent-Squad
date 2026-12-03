# Workflow: Idea → Launch

Run the full squad on one idea, from "someone asked for a feature" to a measured launch. Each step names the agent, what it takes in, and what it hands off.

```
 🔎 Discover ──► 🧩 Frame ──► 📝 Define ──► 📊 Measure ──► 🕵️ Challenge ──► ⚖️ Prioritize ──► 🚀 Launch ──► 📣 Align ──► 🔁 Follow through
      ▲                                                                                                                         │
      └──────────────────────────────────────── learnings from the post-launch readout ─────────────────────────────────────────┘
```

| # | Agent | Input | Output |
|---|---|---|---|
| 1 | 🔎 PM Discovery Researcher | Raw idea, request, or data signal | Problem Brief, Assumption Map |
| 2 | 🧩 PM Problem Framer | Problem Brief | Opportunity tree, 3+ options, press release |
| 3 | 📝 PM Spec Writer | Recommended option | One-page PRD |
| 4 | 📊 PM Metrics Analyst | PRD | Metric tree, instrumentation plan, experiment design |
| 5 | 🕵️ PM Pre-Mortem Skeptic | PRD + metrics | Pre-mortem, verdict, conditions |
| 6 | ⚖️ PM Prioritization Strategist | Approved PRD + other candidates | RICE table, Now/Next/Later, trade-off note |
| 7 | 🚀 PM Launch Lead | Approved PRD + conditions | Positioning, staged rollout, readiness checklist |
| 8 | 📣 PM Stakeholder Communicator | All of the above | Leadership update, decision memo |
| 9 | 🔁 PM Post-Launch Lead | Merged PR, launch plan, decision rule, results | Docs gap list, release notes, close-the-loop notes, metrics readout |

## How to run it

In Claude Code, refer to each agent by its `name` (for example `pm-discovery-researcher`). In other tools, paste the agent file in first. Then send one prompt per step:

```text
1. Use the pm-discovery-researcher agent. Here is the idea and the evidence I have: <paste>.
   Produce a Problem Brief and Assumption Map.
2. Use the pm-problem-framer agent on the Problem Brief above. Give me three options and a press release.
3. Use the pm-spec-writer agent to turn the recommended option into a one-page PRD.
4. Use the pm-metrics-analyst agent to add a metric tree, instrumentation plan, and experiment design.
5. Use the pm-premortem-skeptic agent on the PRD and metrics. Give a verdict.
6. Use the pm-prioritization-strategist agent to score this against: <other initiatives>.
7. Use the pm-launch-lead agent to plan the rollout.
8. Use the pm-stakeholder-communicator agent to write the leadership update and decision memo.
9. After the merge: use the pm-post-launch-lead agent. Here's the merged PR, who asked for it, and the results: <paste>.
```

Save each output to a file (for example `work/01-problem-brief.md`) so the next agent can read it.

## Quality gates

Stop and loop back if a gate fails:

- **After step 1**: the problem names a segment and cites two evidence sources.
- **After step 2**: at least three options, one of them "do less".
- **After step 5**: verdict is Go or Go with conditions. "Not yet" sends you back to step 1 or 3.
- **After step 7**: support enablement is ready before external messaging.
- **After step 9**: the metrics are read against the rule set in step 4, and nobody gets an "it's live" note for something they can't use yet. The learnings go back to step 1.

**Sensitive product?** If the product touches mental health, healthcare, wellbeing, or money, bring in `pm-trust-and-care-designer` after step 1 (hesitation map), during step 3 (safety requirements and handoff), and before step 5 (sensitive-scenario evaluation).

See [`examples/habit-app-onboarding`](../examples/habit-app-onboarding) for a complete run.
