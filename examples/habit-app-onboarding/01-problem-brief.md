# 🔎 Problem Brief: New users quit before their first win

*Produced by the PM Discovery Researcher. Fictional data.*

**Input received:** "We need social sharing." Rewritten as a problem hypothesis: *new users don't stay long enough to build a habit.*

**Who**: New users on the free plan in their first 7 days, mostly people trying to build a single habit (sleep, exercise, reading).
**Struggle**: They create a vague habit ("work out more"), get a reminder at a bad time, miss it twice, and feel like they've already failed.
**Frequency / severity**: 69% of new users don't complete a habit on 3 separate days in week one (our activation definition). Of those, 80% never return after day 4.
**Current workaround**: Phone alarms, paper lists, or nothing.
**Cost of inaction**: Each 1-point gain in Day-7 activation is worth about 0.6 points of Day-30 retention, based on last year's cohorts.
**Evidence**:
- Analytics: 58% of new users keep the default 9:00 AM reminder.
- 12 interviews with churned users: 9 of 12 described a "bad first habit" or "wrong time" story.
- 140 support tickets in Q3 tagged "reminders."
- Only 2 of 12 interviewees mentioned friends or sharing, unprompted.

**Confidence**: Medium. Strong qualitative signal, consistent with behavioral data; not yet tested causally.

> "I picked 'exercise' and it pinged me at 9 when I'm on the train. By Wednesday I'd missed it three times and just deleted it." — churned user, interview 7

## Themes (ranked by frequency × severity)

| Theme | Mentions (of 12) | Severity | Evidence |
|---|---|---|---|
| Habit too vague or too big | 9 | High | Interviews, 41% of first habits have no number in them |
| Reminder at the wrong time | 8 | High | 58% keep default time, 140 tickets |
| Missed days feel like failure | 6 | Medium | Interviews |
| Want to share with friends | 2 | Low | Interviews |

## Assumption Map

| Assumption | Type | Evidence today | Risk if wrong | Cheapest test |
|---|---|---|---|---|
| A smaller, specific first habit increases week-one completions | Desirability | Interviews | High | A/B test a guided first-habit flow |
| Users will pick their own reminder time if asked | Usability | Tickets | Medium | Prototype test with 5 users |
| Social sharing would fix retention | Desirability | 2 of 12 mentions | High | Fake-door test on the share button |

## Open questions

1. Do paid users show the same pattern? → Pull the same funnel for paid trials (1 day).
2. Is the 9 AM default actively harmful or just neutral? → Compare completion rate by reminder hour (1 day).
3. How many users would tap "share" if it existed? → Fake-door test (1 week).

## Assumptions I made

- [assumption] Interview themes from 12 churned users generalize to the wider new-user base.
- [assumption] The 0.6-point retention-per-activation-point ratio from last year still holds.
