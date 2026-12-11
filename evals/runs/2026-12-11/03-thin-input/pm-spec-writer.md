INSUFFICIENT INPUT: I can't write a PRD for this yet. The brief says what to build (a dashboard) and when (next month). It doesn't say what problem the dashboard solves, for whom, or how we'd know it worked. A spec written now would be a list of guesses, and engineers would build the wrong thing quickly.

## What I have

| Item | Source |
|---|---|
| Deliverable is "a dashboard" | [input] |
| Audience is "our users" | [input] |
| Leadership wants it next month (about January 2027) | [input] |

## What's missing and why it matters

| # | Missing | Why it blocks the PRD |
|---|---|---|
| 1 | **The problem.** What can users not do, or not see, today? What evidence do we have (tickets, interviews, churn reasons, sales requests)? | The Problem section can't be written. Without it, every chart idea looks equally valid and scope can't be cut. |
| 2 | **Which users.** "Our users" could mean admins, end users, buyers or internal teams. Which segment comes first? | Stories, permissions and data scope all depend on who is looking and what decision they're making. |
| 3 | **The outcome metric.** What should change if this works (retention, support tickets, expansion revenue, time-to-insight)? What is today's baseline? | Without this there are no Goals, no Target and no guardrails, and nobody can tell whether v1 succeeded. |
| 4 | **Solution direction.** Has a Problem Brief or chosen option come from the PM Problem Framer? Do we know which 2–3 questions the dashboard must answer? | v1 has to be "the smallest thing that tests the riskiest assumption." I can't find that assumption without a direction. |
| 5 | **What "next month" means.** Is it a hard external commitment (a customer, a contract, a launch) or a target? Is it a full release, a beta or a demo? | This sets the cut line between v1 and later versions. A demo and a GA release are different specs. |
| 6 | **Data availability.** Does the data the dashboard would show already exist and get tracked? Who owns it? | A dashboard is only as good as its data. If instrumentation is missing, that becomes the real v1, not the UI. |

## What I need from you

Short answers are fine:

1. **Problem:** "Today, [segment] can't [do X], which causes [Y]." Add any evidence you have.
2. **First user segment:** one segment.
3. **Metric:** the one number this should move, its current value if known, and the target.
4. **The top 3 questions** the dashboard must answer for that user.
5. **Deadline type:** hard or soft, and beta or GA.
6. **Data:** which data sources exist and who owns them.

If there's a Problem Brief or a recommended option from the Problem Framer, send it. That answers most of the above.

## Suggested next step

If leadership's request is the only input so far, I'd send this to the **PM Problem Framer** first. A 30-minute session with the requesting leader to answer questions 1–4 would let me turn around a one-page PRD in a day. That would still leave time to ship a thin v1 next month.

## Assumptions I made

- [assumption] "Our users" means external customers, not internal staff. This needs confirming.
- [assumption] No Problem Brief exists yet, since none was attached.
- [assumption] "Next month" means January 2027, based on today's date (11 Dec 2026).
