# Stride: Metrics Plan for New-User Retention

## Summary

The evidence available today supports testing a **reminder time picker** first. It does not support building social sharing now, and nothing in the brief bears on dark mode.

| Candidate | Supporting evidence | Verdict |
|---|---|---|
| Reminder time picker | 9/12 churn interviews tell a "bad first habit" or "wrong time" story [input]. 140 Q3 tickets are tagged "reminders" [input]. 58% of new users keep the 9:00 AM default [input]. | **Test first** with an A/B test (design below) |
| Social sharing | 2/12 interviews mention friends or sharing [input]. "Competitors have it" [input] tells us what they built, not why our users leave. | **Not now.** Run a cheap fake-door demand check if leadership wants a signal |
| Dark mode | None in the brief | **Backlog.** No link to the retention problem has been shown |

Some caveats about this evidence:
- 12 interviews are a small sample, and they cover only churned users. We don't know how often retained users tell the same stories.
- "Bad first habit" and "wrong time" are two different problems. A time picker only addresses the second. We need to split the 9 stories before sizing the expected effect.
- Keeping the 9:00 AM default could mean users are happy with it, or that they never noticed the setting. We can't tell which yet.

All of the above is correlation or qualitative signal. It is **not** causal evidence. The experiment below is how we get a causal answer.

---

## Metric Tree

```markdown
North star: Weekly Habit Achievers (WHA)
  = # users who completed ≥1 habit on ≥3 distinct local days in a calendar week (Mon–Sun, user local time)
  Segment: all active accounts. Reported weekly.
├── Input 1: Day-7 activation rate (new users)
│     = new users who completed a habit on ≥3 distinct local days in days 0–6 after signup
│       ÷ all new users who signed up in the cohort window          [definition from input; baseline 31% [input]]
│   ├── Feature metric: Reminder personalization rate
│   │     = new users whose first reminder time ≠ 9:00 AM default, set within day 0
│   │       ÷ new users who reached the reminder step in onboarding  [baseline ≈ 42% implied by 58% keeping default [input]]
│   └── Feature metric: Reminder-to-completion rate (days 0–6)
│         = reminders followed by a habit completion within 2h
│           ÷ reminders delivered, new users, days 0–6               [baseline unknown — instrument first]
├── Input 2: Day-30 retention (new users)
│     = new users with ≥1 habit completion on days 28–34 after signup
│       ÷ all new users in the cohort                                 [baseline 22% [input]; exact definition to confirm]
└── Input 3: Returning-user weekly retention (out of scope for this initiative)

Guardrails:
  - Push opt-out rate, days 0–6 = new users who revoke push permission or disable all reminders ÷ new users
  - Onboarding completion = new users who reach home screen with ≥1 habit created ÷ new users who started onboarding
  - Time to first habit created (median, minutes from signup)
  - Uninstall rate, days 0–6 (if the platforms report it)
  - "Reminders" support tickets per 1,000 new users (descriptive only. ~140/quarter ≈ 1.5/day [input] is too few to detect a change inside a test)
```

---

## Pre-work Before the Test (about 1 week, mostly analysis)

1. **Lock the baseline definitions.** Confirm that the 31% activation and 22% D30 figures [input] use the exact definitions above. Recompute them on the last 8 weeks of cohorts and check how much they vary from week to week.
2. **Pull a correlational cut:** D7 activation for users who kept 9:00 AM vs. users who changed it. *This is correlational only.* People who change the setting are probably more engaged to begin with. Use it to check plausibility, not to estimate the effect.
3. **Re-code the 12 interviews and a sample of the 140 tickets** into separate "wrong time," "bad first habit," and "other" categories. If "wrong time" is a small share, scale down the expected effect or add a first-habit intervention to the backlog.
4. **Check whether a time setting already exists** somewhere in Settings. If it does, the treatment is about *discoverability in onboarding*, not a new capability, and the hypothesis should say so.

---

## Instrumentation Plan

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `experiment_exposure` | User is assigned to an arm at onboarding start | `experiment_id`, `arm`, `user_id`, `assigned_at`, `platform`, `app_version` | Activation squad eng [assumption] | All experiment metrics, SRM check |
| `onboarding_step_viewed` | Each onboarding screen is shown | `step_name`, `step_index`, `arm` | Activation squad eng | Onboarding completion (guardrail), time to first habit |
| `habit_created` | User saves a habit | `habit_id`, `habit_template_id` (null if custom), `created_at`, `is_first_habit` | Activation squad eng | Time to first habit, first-habit analysis |
| `reminder_time_set` | Reminder time is saved (onboarding or settings) | `habit_id`, `reminder_time_local`, `timezone`, `source` (`default` / `onboarding_picker` / `settings`), `is_default` | Activation squad eng | Reminder personalization rate |
| `reminder_delivered` | Push is delivered (server- or OS-confirmed) | `habit_id`, `scheduled_time_local`, `delivered_at`, `days_since_signup` | Platform/notifications eng [assumption] | Reminder-to-completion rate |
| `reminder_opened` | User taps the push | `habit_id`, `delivered_at`, `opened_at` | Platform/notifications eng | Reminder-to-completion rate (diagnostic) |
| `habit_completed` | User marks a habit done | `habit_id`, `completed_at`, `completed_local_date`, `minutes_since_last_reminder`, `days_since_signup` | Activation squad eng | D7 activation, D30 retention, WHA |
| `reminders_disabled` | User turns off reminders for a habit or all habits | `scope` (`habit` / `all`), `habit_id`, `days_since_signup` | Activation squad eng | Push opt-out (guardrail) |
| `push_permission_changed` | OS permission state changes (checked at app open) | `old_state`, `new_state`, `days_since_signup` | Platform eng | Push opt-out (guardrail) |
| `support_ticket_created` (from helpdesk) | Ticket is tagged "reminders" | `user_id` (if linked), `tag`, `created_at` | Support ops [assumption] | Reminder tickets per 1,000 new users (descriptive) |

**Data QA before launch:** run a 2–3 day A/A or dark launch. Check that event volumes match expected new-user counts within ±5%, that `completed_local_date` respects timezones, and that the A/A split shows no sample ratio mismatch (SRM).

---

## Experiment Design: Reminder Time Picker in Onboarding

```markdown
Hypothesis: If we ask new users to choose their reminder time during onboarding (instead of silently
defaulting to 9:00 AM), then Day-7 activation will increase, because reminders will arrive when
users can actually do the habit — the "wrong time" failure in 9/12 churn interviews [input; mixed with "bad first habit"].

Unit & assignment: new users, randomized 50/50 at onboarding start; intent-to-treat on all assigned users.
Control: current onboarding, 9:00 AM default (changeable later in settings).
Treatment: onboarding step with time picker (suggested presets: morning / lunch / evening / custom).

Primary metric: Day-7 activation (definition in metric tree)   Baseline: 31% [input]   MDE: +3.0 pts absolute (31% → 34%) [assumption: smallest lift worth a quarter of squad time]

Secondary metrics (no ship decision on these alone):
  - Day-30 retention (baseline 22% [input]); read at day 30 after the last cohort enrolls
  - Reminder-to-completion rate, days 0–6
  - Reminder personalization rate (manipulation check — must rise clearly in treatment)

Guardrails (non-inferiority, one-sided α = 0.05):
  - Onboarding completion: must not drop by more than 2 pts
  - Push opt-out rate, days 0–6: must not rise by more than 2 pts
  - Median time to first habit: must not rise by more than 60 seconds [assumption]
  - Reminder tickets per 1,000 new users: monitored descriptively, not a decision gate (too few tickets)

Sample size per arm: 16 × 0.31 × 0.69 ÷ 0.03² ≈ 3,800 (alpha 0.05 two-sided, power 0.8)
  Planned enrollment: 14 days × ~1,000 new users/day [input] ≈ 7,000 per arm
  (full weeks cover day-of-week effects; at 7,000/arm the detectable effect is ≈ 2.2 pts)

Duration: 14 days enrollment + 7 days for the last cohort to finish its first week = primary read on day 21.
  D30 secondary read on day 44.

Analysis: difference in proportions with 95% CI; SRM check (χ², p < 0.001 = invalid, investigate) before reading anything.
  No peeking: the primary metric is read once, on day 21. Guardrails get a daily safety check only for severe harm
  (e.g., onboarding completion down > 5 pts), and stopping for harm is the only allowed early action.

Decision rule (locked before launch):
  Ship if: activation lift is statistically significant (95% CI lower bound > 0) AND point estimate ≥ +2.0 pts
           AND no guardrail breaches its non-inferiority margin.
  Iterate if: point estimate is positive but CI includes 0, OR lift < +2.0 pts, OR personalization rate barely moved
           (treatment didn't change behavior → redesign the picker, not the idea).
  Kill if: CI upper bound < +1.0 pt, OR any guardrail breached.
```

**What this test will not tell us:** whether the "bad first habit" story is the bigger lever. If interview re-coding shows most of the 9 stories are about the first habit, queue a second activation experiment (for example, suggested starter habits) for the remaining part of the quarter. A 4-person squad [input] can likely run both one after the other: this test needs about 3 weeks of data plus build time.

---

## Optional: Social Sharing Demand Check (Low Cost)

This is a way to answer the CEO's question without committing the squad to building the feature.

- **Fake door:** add a "Share your streak" entry point for a random 10% of active users. Tapping it shows "Coming soon — want early access?"
- **Metric:** tap-through rate = users who tap ÷ users shown the entry point, over 14 days. Plus the opt-in rate among those who tap.
- **Pre-declared bar:** pursue a real build next quarter only if tap-through is ≥ 5% [assumption, to be agreed with the CEO before launch].
- **Caveat:** this measures interest, not retention impact. A causal retention claim for sharing would still need its own A/B test.
- **Guardrail:** "feature not available" frustration, tracked through support tickets and app rating trends.

---

## Results Readout (Template, Complete on Day 21)

```markdown
Result: Day-7 activation moved from [a]% (control) to [b]% (treatment) ([+/- x] pts, 95% CI [l, u]).
SRM check: [passed / failed].
Manipulation check: reminder personalization [a]% → [b]%.
Guardrails: onboarding completion [held / breached], push opt-out [held / breached], time to first habit [held / breached].
Decision: [ship / iterate / kill], because [...per locked rule].
D30 retention (secondary, day 44): [a]% → [b]% ([+/- x], 95% CI [l, u]).
What we learned: [...] → feed to PM Discovery Researcher (esp. "bad first habit" vs. "wrong time" split).
```

---

## Open Questions

1. How exactly is D30 retention defined today? Is it "any activity on day 30," "a completion in days 28–34," or "app opened"? The 22% baseline [input] only works as a baseline if the definition is fixed.
2. Can users already change the reminder time somewhere in the app? The answer changes the hypothesis from a new capability to discoverability.
3. Do we have a benchmark for "bad" retention? Without a peer or category comparison, 22% D30 [input] can't yet be called good or bad.
4. Who owns notification delivery data? Is `reminder_delivered` confirmed by the server or by the device?
5. Will the CEO agree in advance to the social sharing fake-door bar (≥ 5% tap-through), so the result is binding?
6. Is all ~1,000/day new-user traffic [input] eligible, or are some users excluded by other running tests or platform constraints?

---

## Assumptions I Made

- [assumption] An MDE of +3 pts on D7 activation is the smallest lift worth the squad's time. The CEO and PM should confirm this.
- [assumption] Weekly Habit Achievers is the right north star. It matches the ≥3-days-a-week activation definition [input].
- [assumption] D30 retention means a habit completion in days 28–34 after signup. This has to be confirmed against the 22% figure.
- [assumption] All ~1,000 daily new users [input] can be randomized, with a stable daily volume over the 14-day enrollment.
- [assumption] Event owners are the activation squad, platform/notification engineers, and support ops. The real org chart may differ.
- [assumption] The guardrail margins (2 pts on onboarding completion and opt-out, 60 seconds on time to first habit) and the 5% fake-door bar are starting proposals, not established standards.
- [assumption] The 9 interview stories that combine "bad first habit" and "wrong time" contain enough "wrong time" cases for a time picker to matter. The re-coding pre-work tests this.
- [assumption] Keeping the 9:00 AM default partly reflects users never noticing the setting, not only being happy with it. The correlational cut and the manipulation check will show which.
- [assumption] Dark mode has no link to new-user retention. This is based only on the brief, which contains no evidence for it.