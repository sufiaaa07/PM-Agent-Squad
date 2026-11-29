# PRD: Reminder Time Picker in Onboarding (v1)
Status: Draft   Owner: Maya (PM)   Updated: 2026-11-29
Problem Brief: TBD (PM Problem Framer, 2026-12-03). No brief was provided, so this PRD uses the evidence below directly.

## Problem
New users drop off early. Day-30 retention is 22% [input] and only 31% of new users activate in week one (complete a habit on ≥3 days) [input]. The evidence points to setup, not missing features. 9 of 12 churned-user interviews describe a "bad first habit" or "wrong time" story [input]. 58% of new users keep the default 9:00 AM reminder [input]. Q3 had 140 support tickets tagged "reminders" [input]. Only 2 of 12 interviews mentioned friends or sharing [input].

The CEO asked for social sharing [input]. This PRD proposes testing reminder timing first, because the evidence for it is stronger and v1 costs less. That trade-off needs CEO sign-off (see Open Questions).

## Outcome & Metrics
| Metric | Baseline | Target | Window |
|---|---|---|---|
| Day-7 activation (habit completed on ≥3 of first 7 days) | 31% [input] | 35% (+4 pp) [assumption] | First 7 days per user; read about 15 days after launch |
| Day-30 retention | 22% [input] | 24% (+2 pp) [assumption] | Read about 38 days after launch |
| Share of new users on a non-default reminder time | ≤42% [input: 58% keep default] | ≥70% [assumption] | First session |

**Experiment design:** 50/50 A/B test on new users only. Control is today's flow with the 9:00 AM default. To detect +3 pp on Day-7 activation (80% power, α = 0.05) we need about 3,800 users per arm. At about 1,000 new users a day [input], enrollment takes about 8 days [assumption].

**Guardrail metrics (must not get worse):**
- Onboarding completion rate. Baseline is TBD (Metrics Analyst). We stop the test if it drops more than 2 pp [assumption].
- Notification permission opt-in rate. Baseline TBD.
- Reminder-tagged support tickets per 1,000 new users. Q3 baseline is about 140 tickets / about 92k new users [input-derived].
- Day-1 uninstall rate.

## Non-Goals
- **No social sharing** in this initiative. This includes friends, feeds, and share cards.
- **No dark mode.**
- **No adaptive or "smart" reminder timing.** v1 uses the time the user picks, with no ML and no auto-shifting.
- **No changes to existing users' reminders.** v1 is for new users only.
- **No first-habit recommendation or habit library redesign.** That is a separate hypothesis (see Out of v1).
- **No multiple reminders per habit.**

## Users & Stories
**Story 1.** **As a** new user setting up my first habit, **I want** to choose when I'm reminded **so that** the reminder arrives when I can actually do the habit.
- Given I am on the habit setup screen in onboarding, when I reach the reminder step, then I see a time picker with no time preselected and the prompt "When do you usually do this?"
- Given I pick 7:30 PM, when I finish onboarding, then my first reminder is scheduled for 7:30 PM local time.
- Edge: given I pick a time that has already passed today, when I finish onboarding, then the first reminder is scheduled for tomorrow and I see "First reminder: tomorrow at 7:30 PM."
- Edge: given I tap "Skip," when I finish onboarding, then the reminder defaults to 9:00 AM, the same as control [assumption, see Open Questions], and the event `reminder_time_skipped` is logged.

**Story 2.** **As a** new user who denies notification permission, **I want** my chosen time to be saved anyway **so that** reminders work if I turn notifications on later.
- Given I picked a time and then denied permission, when onboarding ends, then the time is saved and the home screen shows a dismissible "Reminders are off" banner.
- Edge: given I enable notifications in OS settings later, when I next open the app, then reminders start at my saved time without asking me again.

**Story 3.** **As a** new user who travels, **I want** reminders to follow my local time **so that** they don't fire at 3 AM.
- Given I set 7:30 PM and my device time zone changes, when the next reminder is due, then it fires at 7:30 PM in the new local time.

**Story 4 (instrumentation).** **As the** PM, **I want** each user tagged with their arm and chosen time **so that** I can measure the result.
- Given a new user is enrolled, when onboarding starts, then `experiment_arm`, `reminder_time_selected`, `reminder_time_skipped`, and `notification_permission_result` are logged.
- Edge: given a user reinstalls, when they onboard again, then they keep their original arm and are not re-randomized.

## Solution (v1)
We add one new step to onboarding, right after the user picks their first habit: a reminder time picker with no default selected. "Skip" is available but less prominent. Everything after that step stays the same. The flow is: pick habit → **pick time (new)** → notification permission prompt → home. The test runs behind a feature flag at 50/50 for new users. Designs: TBD (Designer, 2026-12-05).

v1 tests the riskiest assumption: **that a wrong reminder time is a main cause of failed activation.** If Day-7 activation doesn't move, the "wrong time" story is not the lever, and we look at "bad first habit" next.

## Out of v1 (later)
- A post-miss nudge: "Missed it? Change your reminder time" after 2 missed reminders. This is v2 if v1 wins.
- First-habit guidance or suggestions to fix the "bad first habit" story. Needs its own hypothesis.
- Rolling the picker out to existing users.
- Adaptive reminder timing based on completion history.
- Social sharing, to revisit with fresh evidence after this test reads out.
- Dark mode.

## Risks & Dependencies
| Risk / dependency | Owner | Mitigation |
|---|---|---|
| An extra onboarding step lowers onboarding completion | Eng lead, activation squad | Guardrail with a stop rule (−2 pp); keep the step to one screen |
| Interviews (n=12) mix "bad first habit" and "wrong time," so the effect may be smaller than hoped | UX Researcher | Re-code the 9 interviews into separate buckets before launch |
| CEO expects social sharing this quarter | Maya (PM) | Share this PRD and evidence; agree on a decision rule for social sharing after the readout |
| A/B assignment and event logging are not in place | Metrics Analyst | Confirm instrumentation before launch |
| Squad capacity: 4 people for the quarter [input]; v1 assumed to take about 2–3 weeks [assumption] | Eng lead | Engineering to estimate from this PRD; cut Story 3 to v2 if it doesn't fit |

## Open Questions
| Question | Owner | Due |
|---|---|---|
| Does the CEO agree to test reminder timing before social sharing, and what result would reopen social sharing? | CEO + Maya (PM) | 2026-12-04 |
| On skip, should we default to 9:00 AM (same as control) or set no reminder? | Maya (PM) + Designer | 2026-12-05 |
| What do the 140 "reminders" tickets actually say (wrong time, not firing, can't change)? | Support Lead | 2026-12-04 |
| Can users already change reminder time in settings, and how many do? | Metrics Analyst | 2026-12-04 |
| Baselines for onboarding completion, notification opt-in, and Day-1 uninstall? | Metrics Analyst | 2026-12-04 |
| Of the 9 interviews, how many were "wrong time" vs. "bad first habit"? | UX Researcher | 2026-12-03 |
| Do the 35% / 24% targets match what leadership will accept as success? | Maya (PM) + CEO | 2026-12-04 |

## Assumptions I made
- I chose the **reminder time picker** as the solution direction. The brief listed three options but didn't pick one. The interview and ticket evidence supports reminder timing most.
- People who keep the 9:00 AM default (58%) are mostly passive, not people who actually want 9 AM.
- "Wrong time" is a big enough share of the 9 interview stories to move activation on its own.
- The targets (+4 pp Day-7 activation, +2 pp Day-30 retention, ≥70% non-default time) are my estimates, not agreed goals.
- The sample size (about 3,800 per arm, about 8 days of enrollment) assumes a +3 pp minimum detectable effect, 80% power, and α = 0.05.
- The ticket rate baseline (about 140 per 92k new users) assumes about 1,000 new users a day across Q3.
- v1 fits in about 2–3 weeks for the 4-person squad. Engineering hasn't confirmed this.
- Skipping the picker falls back to 9:00 AM so the test only measures the effect of asking.
- Day-7 activation is a good leading indicator for Day-30 retention.
- Dark mode is out because none of the evidence links it to activation or retention.