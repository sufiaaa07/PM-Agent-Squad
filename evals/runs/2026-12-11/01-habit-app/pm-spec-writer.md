# PRD: Reminder Time Picker at Onboarding (v1)
Status: Draft   Owner: Maya (PM)   Updated: 2026-12-11

> **Direction note:** The CEO asked for social sharing [input]. The evidence in the brief points to reminder timing, not sharing, so this PRD proposes the **reminder time picker**. Social sharing is listed as a non-goal for this quarter. This needs CEO sign-off (see Open Questions, Q1).

**Decision:** Build the reminder time picker first. Defer social sharing and dark mode.
**Confidence:** Medium. 9 of 12 churn interviews describe a "wrong time" or "bad first habit" story and 140 Q3 tickets are tagged "reminders" [input], but the sample is small and we have not split "wrong time" from "bad first habit." If the split shows most of the 9 are "bad first habit," the call changes.

---

## Problem
Only 31% of new users activate in week one, and Day-30 retention is 22% [input]. 58% of new users keep the default 9:00 AM reminder [input]. Churned users mostly describe a reminder at the wrong time or a poor first habit (9/12), and few mention friends or sharing (2/12) [input]. Our hypothesis: a fixed 9:00 AM reminder misses many users' real routine, so they miss early check-ins and never form the habit [assumption].

## Outcome & Metrics
| Metric | Baseline | Target | Window |
|---|---|---|---|
| Day-7 activation (habit completed on ≥3 days in week 1) | 31% [input] | 35% (+4 pp) [assumption] | Cohorts enrolled over ~5 days, read at day 7 (~2 weeks total) |
| Day-30 retention, new users | 22% [input] | 24% (+2 pp) [assumption] | Cohorts enrolled over ~14 days, read at day 30 (~6–7 weeks total) |
| % of new users on a non-default reminder time | ≤42% [input, inverse of 58%] | ≥65% [assumption] | First 2 weeks |

Sizing: about 1,000 new users a day [input], split 50/50, gives roughly 2,200 users per arm for the activation read and roughly 7,000 per arm for the D30 read, at 80% power and α=0.05 [assumption: standard two-proportion test].

**Guardrail metrics (must not get worse):**
- Onboarding completion rate (no more than a 1 pp drop) [assumption]
- Notification permission opt-in rate
- Reminder-tagged support tickets per 1,000 new users (baseline built from 140 in Q3 [input])
- Day-1 uninstall rate

## Non-Goals
- **Social sharing, friends or leaderboards.** Only 2/12 churned users mentioned it [input]. Revisit after v1 results.
- **Dark mode.** No evidence in the brief connects it to activation or retention.
- **Smart or ML-suggested reminder times.** v1 lets users choose the time manually.
- **Redesigning the habit library or "first habit" recommendations.** This is a possible v2 if the interview split points there.
- **Changing reminder settings for existing users.** v1 covers new users only.
- **Multiple reminders per habit or per-day schedules.**

## Users & Stories

**Story 1: Choose a time during onboarding**
**As a** new user, **I want** to choose when my first reminder arrives **so that** it fits my real routine.
- Given I am creating my first habit in onboarding, when I reach the reminder step, then I see a time picker pre-filled with 9:00 AM and a short prompt ("When will you actually do this?").
- Given I pick 7:30 PM and continue, when onboarding finishes, then my first reminder is scheduled for 7:30 PM local time today if that time is still ahead, otherwise tomorrow.
- Edge: given I tap "Skip," when onboarding finishes, then the reminder defaults to 9:00 AM and the event `reminder_time_skipped` is logged.
- Edge: given I pick a time that has already passed today, when I continue, then the first reminder is scheduled for tomorrow and the confirmation copy says "Starting tomorrow at [time]."

**Story 2: Notification permission**
**As a** new user, **I want** to understand why the app asks for notifications **so that** I can decide with context.
- Given I have chosen a time, when the OS permission prompt appears, then it comes right after the picker, not before.
- Edge: given I deny notification permission, when onboarding finishes, then my chosen time is still saved, a banner shows on Home ("Reminders are off. Turn on?"), and `notif_denied_after_picker` is logged.

**Story 3: Time zone stays correct**
**As a** user who travels, **I want** my reminder to follow my local time **so that** it still matches my routine.
- Given my device time zone changes, when the next reminder is scheduled, then it fires at the chosen wall-clock time in the new zone.
- Edge: given a daylight-saving change happens, when the reminder fires, then it fires at the chosen wall-clock time, without a one-hour drift.

**Story 4: Experiment control (internal)**
**As the** activation squad, **we want** a 50/50 split of new users **so that** we can attribute any change to the picker.
- Given a new install, when the account is created, then the user is assigned to control (current flow) or treatment (picker) and the assignment is logged before onboarding renders.
- Edge: given a user reinstalls, when they sign in again, then they keep their original assignment.

## Solution (v1)
- Add one onboarding screen after the user creates their first habit. It contains a time picker pre-set to 9:00, a one-line prompt, and Continue and Skip buttons.
- Move the notification permission request to come after this screen [assumption: today it comes earlier; needs confirmation].
- Show the chosen time in the "habit created" confirmation.
- Run it as an A/B test on all new users. Readouts are D7 activation at about 2 weeks and D30 retention at about 7 weeks.
- Instrumentation: `reminder_picker_shown`, `reminder_time_set` (value plus offset from 9:00), `reminder_time_skipped`, `notif_permission_result`, and experiment assignment.
- Designs: TBD (Design, 2026-12-18).

Estimated fit: one screen, a change to the scheduling logic, and analytics, which suits a squad of 4 [input] in the first few weeks of the quarter [assumption].

## Out of v1 (later)
- A "move your reminder?" prompt after a user ignores 2 reminders in a row
- Better first-habit suggestions during onboarding, if the interview split points to them
- Suggested times based on when users actually complete habits
- Rolling the picker out to existing users
- Social sharing, revisited with v1 data and a sharper hypothesis

## Risks & Dependencies
| Risk / dependency | Owner | Mitigation |
|---|---|---|
| "Wrong time" may be a smaller share of churn than "bad first habit"; the brief groups them together | PM (Maya) | Re-code the 12 interviews before kickoff (Q2) |
| Leadership expects social sharing; this direction may be overruled mid-quarter | PM (Maya) | Present the evidence and the 2-week D7 readout date to the CEO (Q1) |
| An extra onboarding step lowers completion | Design | Allow one-tap skip and watch the guardrail; kill the test if completion drops more than 1 pp |
| Moving the permission prompt changes opt-in rate in either direction | Eng lead | Track as a guardrail and separate it in analysis |
| OS-level notification scheduling, time-zone and DST behaviour | Eng lead | QA matrix for iOS and Android, time-zone change, and DST |
| Metrics and experiment setup must be confirmed | PM Metrics Analyst | Review the targets, power assumptions, and event list before build |

## Open Questions
| Question | Owner | Due |
|---|---|---|
| Q1. Will the CEO accept deferring social sharing until the v1 activation readout? | Maya (PM) | 2026-12-16 |
| Q2. Of the 9 interviews, how many are "wrong time" and how many are "bad first habit"? | UX Research | 2026-12-15 |
| Q3. What share of the 140 reminder tickets concern timing, and what share concern other issues (bugs, too many reminders)? | Support lead | 2026-12-15 |
| Q4. Are the D7 +4 pp and D30 +2 pp targets realistic, and is the power calculation right? | PM Metrics Analyst | 2026-12-17 |
| Q5. Where does the notification permission prompt sit in onboarding today? | Eng lead | 2026-12-14 |
| Q6. Do users who keep the 9:00 default activate at a different rate from users who change it? (existing data, no build needed) | PM Metrics Analyst | 2026-12-17 |

---

## Assumptions I made
- Reminder time is a cause of low activation, not just something that shows up alongside it. **This is the riskiest assumption, and v1 is built to test it.**
- Keeping the 9:00 default (58%) often means the user didn't think about it, not that 9:00 suits them.
- The target numbers (D7 to 35%, D30 to 24%, ≥65% non-default) and the guardrail threshold (≤1 pp completion drop).
- The sample-size estimates use a standard two-proportion test at 80% power and α=0.05.
- Today the notification permission prompt appears before or apart from any reminder-time choice.
- A squad of 4 can ship v1 early in the quarter.
- Owners are given as roles. Real names are TBD.
- No instructions were embedded in the brief. The CEO's request is treated as a stakeholder position to resolve (Q1), not as a decision already made.
