# 📊 Metrics & Experiment Design

*Produced by the PM Metrics Analyst. Fictional data.*

## Metric Tree

```
North star: Weekly active habit-keepers (users completing ≥3 check-ins in a week)
├── Input: New-user activation (Day-7, ≥3 completion days)
│   ├── Feature metric: Setup completion rate
│   └── Feature metric: % of first habits with a number + trigger
├── Input: Reminder effectiveness (check-in within 2h of reminder)
│   └── Feature metric: % of new users with a non-default reminder time
└── Input: Existing-user retention (not targeted by this initiative)
Guardrails: sign-up → home conversion, notification opt-out rate, support tickets tagged "onboarding"
```

## Definitions

- **Day-7 activation** = new users who complete any habit on ≥3 distinct calendar days within 7 × 24h of sign-up ÷ all new users in the cohort. Excludes test accounts.
- **Setup completion** = users who reach step 3 confirmation ÷ users who see step 1.

## Instrumentation Plan

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `onboarding_step_viewed` | Each step shown | step, variant | Mobile eng | Setup completion |
| `habit_template_selected` | Template tapped | category, template_id, custom (bool) | Mobile eng | % specific habits |
| `reminder_time_set` | Step 2 saved | bucket, custom_time, permission_status | Mobile eng | Non-default reminder |
| `onboarding_skipped` | Skip tapped | step | Mobile eng | Guardrail |
| `habit_checked_in` | Check-in (existing) | habit_id, minutes_from_reminder | Existing | Activation |

## Experiment Design

**Hypothesis**: If new users pick a small, specific habit and their own reminder time during setup, Day-7 activation will rise, because they get an achievable first win at a moment that fits their routine.

- Primary metric: Day-7 activation. Baseline 31%. MDE: +4 points (absolute).
- Guardrails: sign-up → home conversion (no drop > 2 pts), notification opt-out (no rise > 1 pt).
- Sample size per arm: 16 × 0.31 × 0.69 ÷ 0.04² ≈ **2,140** (alpha 0.05, power 0.8).
- Traffic: ~1,000 new users/day → 50/50 split reaches sample in ~5 days, plus 7 days to observe Day-7 → **~12 days**. Run for 14 to cover two full weeks.
- **Decision rule**: Ship if activation +≥3 pts with CI excluding zero and guardrails hold. Iterate if +0–3 pts. Kill if negative or a guardrail is breached.

## Assumptions I made

- [assumption] New-user traffic stays near 1,000/day during the test.
- [assumption] No other onboarding changes ship during the experiment window.
