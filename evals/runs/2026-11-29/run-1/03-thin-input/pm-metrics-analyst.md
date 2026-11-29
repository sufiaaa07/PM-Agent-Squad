INSUFFICIENT INPUT:

I can't build a sound metric tree, instrumentation plan, or dashboard spec from this brief. If I did, I would be inventing the metrics, and a dashboard built on invented metrics is the kind that ends up being used to justify almost anything. Here is what's missing and why it matters.

## What I have

- A dashboard is wanted. [input]
- It is "for our users." [input] This could mean a dashboard *about* our users (internal analytics) or one *shown to* our users (a product feature). These two are very different projects.
- Leadership wants it "next month." [input] I read that as December 2026. [assumption]

## What's missing

| # | Missing input | Why it matters |
|---|---|---|
| 1 | **Who the dashboard is for and who looks at it.** Internal (leadership, PMs, CS) or customer-facing? | It decides the whole scope. An internal dashboard needs a metric tree and guardrails. A customer-facing one is a product feature, so it needs its own success metric (e.g., dashboard adoption, effect on retention) and probably an experiment. |
| 2 | **The decision it should inform or the outcome it should move.** For example: "decide where to invest next quarter," "reduce churn," "prove value to customers at renewal." | Without a decision, I can't pick a north star or tell input metrics from vanity metrics. Every metric on the dashboard should connect to an action someone will take. |
| 3 | **The product and what "delivered user value" means.** What do users do, and what counts as success for them? | The north star has to capture the value users get. I can't define it, with numerator, denominator, time window, and segment, without knowing the product. |
| 4 | **Baselines and data that exist today.** Current values for any candidate primary metric, plus what's already instrumented: event tracking, warehouse tables, existing dashboards. | Rule 7: no baseline, no test design. Also, if the events don't exist yet, "next month" may only be enough time for instrumentation and not for trustworthy trends. |
| 5 | **User and traffic volume**, roughly weekly active users and accounts, by segment if known. | This tells me which metrics can be cut by segment without turning into noise. It also tells me whether an experiment is possible if this is a customer-facing feature. |
| 6 | **Owners.** Who owns the data pipeline and the events, and who owns acting on each metric? | The instrumentation plan needs an owner for every event. A metric nobody owns gets read and never acted on. |
| 7 | **What "done next month" means.** A first version with 3–5 core metrics, or the full suite? | It sets the scope, and it tells me whether we lock definitions now and add more metrics later. |

## What I need from you to proceed

Please reply with:

1. Internal or customer-facing, and the main audience.
2. The top 1–2 decisions or outcomes this dashboard should support.
3. A one-paragraph product description, including what a "successful" user does.
4. Any current numbers you have (active users, retention, conversion, etc.) and where the data lives today.
5. Rough weekly active users and accounts.
6. Names or roles for the data/engineering owner and the business owner.

Once I have these, I'll send the metric tree, the guardrails, the instrumentation plan with event owners, and exact metric definitions. If the dashboard is customer-facing, I'll also send an experiment design for measuring whether it works.

## Open questions

- Does leadership have particular metrics in mind already? If so, I'll check each one and rate it Error, Warning, or Info rather than start from scratch.
- Is there a PRD or OKR this dashboard belongs to?

## Assumptions I made

- "Next month" means December 2026, based on today's date of 2026-11-29. [assumption]
- No metric definitions, baselines, or instrumentation spec exist yet for this work. [assumption]
- "Dashboard for our users" is ambiguous, and I haven't guessed which meaning you intended. [assumption]