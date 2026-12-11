INSUFFICIENT INPUT: I can't build a metric tree, instrumentation plan or dashboard spec from this brief yet. A dashboard built without a decision behind it usually ends up full of vanity metrics.

**What I was given**
- "Build a dashboard for our users." [input]
- "Leadership wants it next month." [input]

**What's missing and why it matters**

| # | Missing | Why it blocks me |
|---|---|---|
| 1 | **What kind of dashboard this is.** It could be a product feature that customers see ("for our users") or an internal dashboard about users for leadership ("leadership wants it"). | These are two different deliverables. A customer-facing dashboard is a feature, and I'd measure its adoption and impact with an experiment. An internal dashboard is a reporting tool, and I'd design its metric tree and definitions. The wording supports either one. |
| 2 | **The outcome or decision it should drive.** For an internal dashboard: which decisions leadership will make from it. For a feature: which user behaviour or business result it should move, such as retention, activation or expansion. | I pick the north star, the input metrics and the guardrails from the outcome. Without one, any metric I choose is a guess. |
| 3 | **Baseline for the primary metric**, or access to the data source and event logs that could produce one. | Every metric needs a numerator, denominator, time window and segment. I also need a baseline to set a success threshold or size an experiment. |
| 4 | **Who the users are and how many there are.** Segments (plans, roles, regions) and rough weekly active volume. | Segments decide how metrics get cut. Volume decides whether an A/B test is feasible and how long it would run. |
| 5 | **What's already instrumented.** Existing events, analytics tool, data warehouse. | I can't write an instrumentation plan with owners until I know what exists and what engineering would need to add. |
| 6 | **What "next month" means.** A fixed date, and whether that's the launch date or the date leadership first reviews it. | If it's a feature launch, we need the success threshold locked before that date. A tight timeline may also mean a staged rollout instead of a full experiment. |

**What I need from you**

1. Is this a feature customers will see, or an internal view of user behaviour for leadership?
2. Finish this sentence: "If this dashboard works, we will see ___ change, and leadership will decide ___."
3. What's the current value of that metric, or where would I pull it from?
4. Roughly how many active users per week, and which segments matter?
5. Which analytics or event tooling do you already use?
6. What's the exact deadline, and what has to be ready by then?

Once I have answers to 1–3, I'll come back with a metric tree, guardrails and precise metric definitions. With 4–6, I'll add the instrumentation plan and, if this is a feature, an experiment design with sample size and a decision rule.

**Assumptions I made**
- None used to produce output. I stopped before making any calls, so this reply has no confidence line.
