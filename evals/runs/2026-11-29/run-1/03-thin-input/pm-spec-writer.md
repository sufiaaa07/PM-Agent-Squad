INSUFFICIENT INPUT:

I can't write a PRD from this yet. The brief names an output ("a dashboard") and a deadline ("next month"), but none of the three things a spec needs. If I wrote one now, I'd be inventing the problem, the users and the success metric, and engineers would build what I guessed.

## What I was told

- Build a dashboard for "our users". `[input]`
- Leadership wants it next month, which I read as December 2026. `[input]` The month is from the brief; the date is from today's date.

## What's missing and why it matters

| # | Missing | Why it blocks the PRD | What I need from you |
|---|---|---|---|
| 1 | **The problem, and who has it** | "Our users" could mean end customers, admins, internal ops or execs. Each needs a different dashboard. Without a problem statement I can't write user stories or acceptance criteria, and I can't tell a must-have from a nice-to-have. | Which user segment? What decision or task are they struggling with today? What do they do instead now (spreadsheets, support tickets, asking an account manager)? Any evidence, such as tickets, interviews or churn reasons? A link to a Problem Brief is ideal. |
| 2 | **The outcome metric** | A dashboard is a means, not an outcome. Without a metric I can't set goals or guardrails, and I can't define the riskiest assumption that v1 should test. | What should change if this works? For example: fewer "where's my data?" support tickets, more weekly active users, faster time to a decision, or retention in a segment. What's the current baseline, if known? |
| 3 | **The solution direction** | "Dashboard" doesn't define scope. I need to know what goes on it. | Which 3–5 questions should the dashboard answer for the user? Which data sources feed it? Is it inside the product or a separate tool? Was another option already considered, and rejected? |
| 4 | **Why next month** (important, not blocking) | The deadline shapes v1 scope. I need to know whether it's tied to an event (board meeting, renewal, launch) or is just a target. | What happens on that date? Is the date fixed or flexible? |

## How to unblock this

Pick whichever is easiest:

- **Fastest:** reply with one sentence each for rows 1–3, even rough ones.
- **Better:** send the Problem Brief or recommended option from the PM Problem Framer.
- **If nobody knows the answers yet:** that's useful to know in itself. Run the brief through the PM Problem Framer before speccing. A month is enough to ship a thin v1, but not if we guess at what it's for.

Once I have rows 1–3, I'll turn around a one-page draft PRD. It will include goals with metrics, at least three non-goals, Given/When/Then criteria and a December-sized v1.

## Assumptions I made

- "Next month" means December 2026, based on today being 2026-11-29. `[assumption]`
- No Problem Brief or Framer output exists for this request, because none came with the brief. `[assumption]`
- "Leadership" is the requester, not the dashboard's primary user. `[assumption]` If leadership *is* the intended user, the brief changes significantly.