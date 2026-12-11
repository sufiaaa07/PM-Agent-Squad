# Stride: Retention Metrics Plan and Initiative Prioritization

## 1. Summary

**Recommendation:** Over the quarter, the activation squad should build and test the **reminder time picker** first. Social sharing should not be prioritized on the current evidence. Dark mode has no evidence linking it to retention.

- The strongest signal in the input points at reminder timing. 9 of 12 churned users described a "bad first habit" or "wrong time" story [input]. 140 Q3 support tickets were tagged "reminders" [input]. 58% of new users keep the default 9:00 AM reminder [input].
- Only 2 of 12 churned users mentioned friends or sharing [input]. "Competitors have it" says nothing about whether sharing would change *our* retention.
- The time picker is probably a small build for a 4-person squad [assumption]. It can be tested cleanly with a standard A/B test at ~1,000 new users/day [input], with a primary read in about 3 weeks.

**Confidence:** Medium. The interviews and tickets both point at reminder timing, but 12 churned-user interviews are directional, and the idea that "wrong time" *causes* churn is an `[assumption]` this experiment is meant to test. A pre-launch baseline read (section 5) showing that default-time users activate no worse than users who changed the time would lower this confidence. A null result from the experiment would too.

---

## 2. Review of the Current Case

| # | Finding | Rating | Why it matters |
|---|---|---|---|
| R1 | "Competitors have it" is being used as evidence that social sharing will improve retention. | **Error** | Competitor feature parity is not causal evidence. It could send the squad's whole quarter to a feature that 2 of 12 churned users mentioned [input]. |
| R2 | "Our retention is bad" has no benchmark or target. | **Warning** | Without a target or a comparable benchmark, nobody can say what "fixed" looks like. That makes any later result easy to spin. |
| R3 | The definition of D30 retention (22%) [input] is not stated. Is it "active on exactly day 30", "active in days 28–34", or "active on any day ≥ 30"? | **Warning** | These definitions can give very different numbers. The experiment's secondary read must use the same definition as the 22% baseline. |
| R4 | The 12 interviews are with churned users only, and there is no retained-user comparison group. | **Warning** | We can't tell whether retained users also hit "wrong time" problems and stayed anyway. Treat the 9/12 as a hypothesis, not a measured effect. |
| R5 | The 140 "reminders" tickets [input] have no denominator. | **Warning** | Q3 had ~91,000 new users (1,000/day × ~91 days) [assumption], so this is about 1.5 tickets per 1,000 new users, and ticket volume understates the underlying problem. We need the share of *all* tickets and the trend over time. |
| R6 | The 58% who keep the 9:00 AM default [input] could be happy with it or just passive. | **Info** | Both readings fit the number. The pre-launch analysis (section 5) separates them, though only correlationally. |
| R7 | Dark mode has no stated link to retention or activation. | **Info** | It may be worth doing for other reasons, but it shouldn't compete for retention capacity without evidence. |

---

## 3. Metric Tree

```markdown
North star: Weekly Habit Completers. Users who complete ≥1 habit on ≥3 distinct days in a rolling 7-day window.
│
├── Outcome for this initiative: D30 retention of new users (baseline 22% [input])
│
├── Input: D7 activation (baseline 31% [input])
│   │   = new users who completed a habit on ≥3 distinct local days in days 0–6
│   │     ÷ new users who finished onboarding in the cohort window
│   ├── Feature metric: Reminder-time personalization rate
│   │     = new users who set a non-default reminder time by day 0
│   │       ÷ new users who reached the reminder step
│   └── Feature metric: Reminder-to-completion rate
│         = reminders followed by a completion of that habit within 2h
│           ÷ reminders delivered, days 0–6
│
├── Input: First-habit fit (the "bad first habit" theme from interviews [input])
│   └── Feature metric: Share of new users whose first habit has ≥3 completions in days 0–6
│       (not moved by this initiative; tracked as context and a candidate for next quarter)
│
└── Input: Social / referral loop (not targeted this quarter; no baseline exists)

Guardrails:
  G1 Onboarding completion rate. Must not drop by more than 2 pts (the picker adds a step).
  G2 Notification disable rate, days 0–6. Must not rise by more than 1 pt.
  G3 "Reminders"-tagged support tickets per 1,000 new users. Must not increase.
  G4 Crash-free sessions, days 0–6. Must not drop by more than 0.2 pts.
```

### Metric Definitions

| Metric | Numerator | Denominator | Time window | Segment |
|---|---|---|---|---|
| D7 activation | Users with `habit_completed` on ≥3 distinct local calendar days | Users with `onboarding_completed` | Days 0–6 from `onboarding_completed` | New users in the experiment, by variant |
| D30 retention | Users with ≥1 `habit_completed` **or** `session_start` in the day window that matches the existing 22% definition (see R3) | Users with `onboarding_completed` | Window to be confirmed against the current definition | Same as above |
| Personalization rate | Users with `reminder_time_set` where `is_default = false` and `source = onboarding` | Users with `reminder_time_prompt_shown` | Day 0 | Treatment only (control never sees the prompt) |
| Reminder-to-completion | `reminder_delivered` followed by a `habit_completed` for the same `habit_id` within 120 min | `reminder_delivered` | Days 0–6 | Both variants |
| G1 Onboarding completion | Users with `onboarding_completed` | Users with `onboarding_started` | Same session, or within 24h | Both variants |
| G2 Notification disable | Users with `notification_permission_changed` to `denied`/`off`, or reminders disabled | Users with `onboarding_completed` | Days 0–6 | Both variants |
| G3 Reminder tickets | Tickets tagged "reminders" from users in the variant | Users in the variant / 1,000 | Days 0–13 | Both variants (needs a user-ID join to support tooling) |

---

## 4. Instrumentation Plan

Owners are named by role because team names weren't given [assumption].

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `experiment_exposure` | User is assigned to a variant at the start of onboarding | `experiment_id`, `variant`, `assigned_at`, `user_id`, `platform` | Backend eng | All (analysis population) |
| `onboarding_started` | First onboarding screen is shown | `platform`, `app_version`, `variant` | Mobile eng | G1 |
| `onboarding_completed` | User reaches home after onboarding | `duration_sec`, `steps_seen`, `variant` | Mobile eng | D7 activation, D30, G1, G2 |
| `reminder_time_prompt_shown` | Picker step is displayed (treatment only) | `habit_id`, `default_time`, `timezone` | Mobile eng | Personalization rate |
| `reminder_time_set` | User confirms a reminder time, or the default is applied | `habit_id`, `time_local`, `is_default`, `source` (onboarding / settings / default_applied), `timezone` | Mobile eng | Personalization rate, pre-launch analysis |
| `reminder_scheduled` | Backend schedules a push | `habit_id`, `scheduled_time_local`, `timezone` | Backend eng | Reminder-to-completion (QA) |
| `reminder_delivered` | Push delivery is confirmed | `habit_id`, `scheduled_time_local`, `delivered_at` | Backend eng | Reminder-to-completion |
| `reminder_opened` | User taps the push | `habit_id`, `minutes_since_delivered` | Mobile eng | Diagnostic |
| `habit_completed` | User marks a habit done | `habit_id`, `completed_at_local`, `entry_point` (reminder / organic / widget), `minutes_since_last_reminder` | Mobile eng | D7 activation, D30, reminder-to-completion |
| `notification_permission_changed` | OS permission or in-app reminder toggle changes | `new_state`, `scope` (os / habit), `habit_id` | Mobile eng | G2 |
| `session_start` | App opened to foreground | `platform`, `app_version` | Mobile eng | D30 (if the definition includes opens) |
| Support ticket `user_id` join | Ticket created with the "reminders" tag | `ticket_id`, `user_id`, `tag`, `created_at` | Support ops + Data | G3 |

**Data QA before launch (owner: Data/analytics).** The checks are:
- A/A check on assignment: there should be no sample ratio mismatch (expect 50/50, chi-square p > 0.01).
- `habit_completed` deduplication on (`user_id`, `habit_id`, local date).
- Timezone correctness on `completed_at_local`.

---

## 5. Pre-Launch Baseline Reads

Run these in week 1, before launch. They come from existing data only and **are correlational**.

1. **D7 activation, default keepers vs. changers.** Compare D7 activation for the 58% who keep 9:00 AM against the 42% who changed it. Self-selection is a confound here: people who change settings are probably more engaged. *Labeled correlational.* This sharpens the hypothesis but can't confirm it.
2. **When default keepers actually complete habits.** Plot the distribution of `completed_at_local` for users who kept 9:00 AM. If most completions cluster far from 9:00 AM, the "wrong time" story gains support.
3. **Guardrail baselines.** Get current baselines for G1–G4 over the last 4 complete weeks. These are required to finalize the non-inferiority checks.
4. **Confirm the D30 definition** behind the 22% figure (R3).

If read 1 shows default keepers activating at or above changers, *and* read 2 shows completions clustering near 9:00 AM, pause and re-examine before building.

---

## 6. Experiment Design: Reminder Time Picker

```markdown
Hypothesis: If we ask new users to pick a reminder time for their first habit during onboarding
(instead of silently applying 9:00 AM), then D7 activation will increase, because reminders will
arrive when users can actually do the habit (the "wrong time" churn story, 9/12 interviews [input]).

Unit & assignment: New user, randomized 50/50 at onboarding start. Users stay in their variant.
Control: Current flow (9:00 AM default applied silently; changeable in settings).
Treatment: Onboarding step with a time picker. The default is pre-filled but must be confirmed.

Primary metric: D7 activation (definition in section 3)
  Baseline: 31% [input]   MDE: +2.5 pts absolute (31% → 33.5%, ~8% relative) [assumption: the smallest lift worth shipping]

Secondary (pre-registered, not used for the ship decision): D30 retention
  Baseline: 22% [input]. With the planned sample, the detectable effect is about ±2.0 pts.

Guardrails (one-sided non-inferiority, alpha 0.05):
  G1 Onboarding completion. Must not drop by more than 2 pts.
  G2 Notification disable rate, days 0–6. Must not rise by more than 1 pt.
  G3 Reminder tickets per 1,000 new users. Must not increase (directional; low volume, so not powered).
  G4 Crash-free sessions. Must not drop by more than 0.2 pts.

Sample size per arm: 5,476 required (alpha 0.05 two-sided, power 0.8)
  n ≈ 16 × 0.31 × 0.69 ÷ 0.025² = 16 × 0.2139 ÷ 0.000625 ≈ 5,476
  Planned: ~7,000 per arm (14 days × ~500/arm/day [input: ~1,000/day]).
  Achieved MDE at 7,000/arm: about 2.2 pts on activation and about 2.0 pts on D30.

Duration:
  Enrollment: 14 days. That is 11 days minimum for sample size, rounded up to two full weeks for day-of-week effects.
  Primary readout: day 21 (last cohort's 7-day activation window has closed).
  Secondary D30 readout: day 44.
  No interim looks at the primary metric. Guardrails G1/G4 are checked daily for **harm only**
  (a pre-declared kill switch at a 5-pt drop in onboarding completion or any crash spike); this is not a read on success.

Decision rule (locked before launch):
  Ship if the D7 activation lift is > 0 with the 95% CI excluding 0, the point estimate is ≥ +2.0 pts,
    and G1, G2 and G4 pass non-inferiority.
  Iterate if the point estimate is positive but the CI includes 0, OR the primary wins but one guardrail fails
    (e.g. onboarding drop-off: try the picker after the first completion instead of during onboarding).
  Kill if the upper bound of the 95% CI is < +1.0 pt (a meaningful effect is ruled out) or the effect is significantly negative.

D30 secondary: reported at day 44. It does not reverse a ship decision unless D30 is
  significantly negative, in which case it is escalated for review.
```

**Confidence:** Medium. The sample size and duration math rests on input numbers (baseline and traffic), but the MDE of 2.5 pts is a business-value `[assumption]`, and the guardrail margins can't be finalized until the baselines in section 5 exist. Confirming the guardrail baselines and agreeing the MDE with the CEO would raise this to High.

### Validity Notes
- **Single change.** If the squad also wants to test first-habit suggestions (the "bad first habit" half of the interview theme), run that as a separate experiment or a 2×2 factorial. Don't bundle it into this treatment, or the result can't be attributed.
- **Novelty.** The effect is on new users only, so there's no novelty effect on existing users to worry about.
- **Social sharing, if tested later.** Sharing creates interference between users: treated users expose control users. It would need cluster or geo randomization and much larger samples. That's another reason not to rush it this quarter.

---

## 7. Readout Template

Fill this in at day 21 and update it at day 44.

```markdown
Result: D7 activation moved from [a]% (control) to [b]% (treatment) ([+/- x] pts, 95% CI [l, u]).
Sample: [n_control] / [n_treatment]. SRM check: [pass/fail].
Guardrails: G1 [held/breached], G2 [held/breached], G3 [direction], G4 [held/breached].
Decision: [ship / iterate / kill], because [rule in section 6 that applied].
**Confidence:** High | Medium | Low. [why] [what would change it]
D30 retention (day 44): [a]% → [b]% ([+/- x], 95% CI [l, u]). Secondary; not used for the decision.
What we learned: [...] → feed to the PM Discovery Researcher (especially whether "bad first habit" is the next lever).
```

---

## 8. Open Questions

1. What exactly is the D30 retention definition behind the 22%? (R3)
2. What are the current baselines for onboarding completion, notification disable rate and crash-free sessions? (Needed to finalize the guardrails.)
3. What is the "reminders" ticket share of total tickets, and is it trending up or down? Can tickets be joined to `user_id`?
4. Does the CEO agree that +2.5 pts D7 activation is the smallest lift worth shipping? If the bar is higher, the test gets faster. If it's lower, it gets longer: 2.0 pts needs about 8,556 per arm, or ~18 days of enrollment.
5. Is the "~1,000 new users a day" figure counted at install, sign-up or onboarding completion? The planned sample depends on the onboarding-start count.
6. What is the engineering estimate for the time picker vs. social sharing vs. dark mode?

## Assumptions I Made

- `[assumption]` The time picker is small enough for the 4-person squad to build, instrument and run within the quarter, with capacity left over.
- `[assumption]` +2.5 pts absolute on D7 activation is the minimum lift worth shipping.
- `[assumption]` D7 activation is a valid leading indicator of D30 retention for Stride. This hasn't been verified, which is why D30 is pre-registered as a secondary read.
- `[assumption]` Q3 had about 91,000 new users, used to normalize the ticket count.
- `[assumption]` Guardrail margins are 2 pts on onboarding completion, 1 pt on notification disables and 0.2 pts on crash-free sessions, pending real baselines.
- `[assumption]` Owners are given as roles (Mobile eng, Backend eng, Data/analytics, Support ops) because team names weren't provided.
- `[assumption]` All ~1,000 daily new users go through onboarding and can be randomized there.
- `[assumption]` A 120-minute window is a reasonable definition of a "reminder-driven" completion.
