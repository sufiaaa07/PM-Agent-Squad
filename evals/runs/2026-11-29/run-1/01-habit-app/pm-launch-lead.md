INSUFFICIENT INPUT: I can't build a launch plan yet. The brief gives three candidate initiatives and a retention problem. It doesn't say which one we're launching, what number counts as success, or what we must not break.

## What's missing and why it matters

| # | Missing | Why it blocks me |
|---|---|---|
| 1 | **Which initiative is launching.** The CEO wants social sharing [input], but dark mode and a reminder time picker are also candidates [input]. | Positioning, tier and rollout depend on this choice. Social sharing would probably be a Tier 1–2 public launch with a privacy review. A time picker is probably Tier 2–3 [assumption]. If I picked one myself, the positioning would just be my guess. |
| 2 | **The primary success metric and its target.** "Our retention is bad" [input] doesn't set a target. | I need to know which number we're moving, from what to what, and by when. For example: Day-7 activation from 31% [input] to X%, or Day-30 retention from 22% [input] to Y%. Without that, no rollout stage can have a real go / no-go metric. |
| 3 | **Guardrails**, from the PM Metrics Analyst. | Every stage needs a metric that triggers the kill switch. For reminder work, likely guardrails are notification opt-out rate, uninstalls in week one, and "reminders" ticket volume (140 in Q3 [input]) [assumption]. For sharing, add privacy complaints and invite spam reports [assumption]. |
| 4 | **The approved PRD and pre-mortem conditions.** | My workflow starts from these. Neither is in the brief. |
| 5 | **Rollout infrastructure.** Do we have feature flags and an A/B framework? | Rule 3 says every stage needs a kill switch. I can't promise one if I don't know it exists. |

## The brief already points to an answer

This won't replace the decision, but it should make it quick:

- **Interviews with churned users:** 9 of 12 told a "bad first habit" or "wrong time" story. Only 2 of 12 mentioned friends or sharing [input].
- **Default reminder:** 58% of new users keep the default 9:00 AM reminder [input]. Some of them probably just never changed it, not because 9 AM suits them [assumption].
- **Support tickets:** 140 Q3 tickets were tagged "reminders" [input]. None were cited for sharing or dark mode [input].
- **Dark mode:** the brief has no evidence linking it to churn [input].
- **Caveats:** 12 interviews is a small sample, and churned users only tell us why people leave, not what makes people stay [assumption]. So this is a strong signal, not proof.
- **Parity isn't positioning:** "Competitors have it" [input] is an argument for matching them. If we ship sharing, I'll still need a problem it solves that users actually told us about.

**Recommendation to bring to the CEO:** make the reminder time picker (plus better guidance on choosing a first habit) the primary activation bet for the 4-person squad [input]. Treat social sharing as a later test that has to be justified by its own evidence [assumption]. This is a product decision, so the PM and CEO need to confirm it before I write positioning.

## A sizing problem the rollout plan will hit

At about 1,000 new users a day [input], a ~5% beta is only about 50 users a day. Suppose we want to detect a 3-point lift in Day-7 activation from the 31% baseline. At 95% confidence and 80% power, that takes about 3,700 users per arm [assumption: standard two-proportion test].

| Beta split | Users per arm per day | Time to reach ~3,700 per arm |
|---|---|---|
| 5% | ~50 | ~75 days, too slow for one quarter |
| 50/50 | ~500 | ~8 days, plus the 7-day activation window ≈ 2–3 weeks |

So the beta should probably be a 50/50 experiment on new users, not a 5% opt-in. Whoever owns rollout risk needs to agree to that.

## What I need from you

1. Which initiative are we launching, and who approved it?
2. What's the primary metric, baseline, target and deadline? (Suggested: Day-7 activation from 31% to 34%+.)
3. Which guardrails, and what threshold for each triggers a rollback?
4. Can we use a feature flag and run a 50/50 experiment on new users?
5. Is there a support team, and does a sales or customer success team exist for a consumer app like this? That decides which enablement assets I prepare.

Once I have these, you'll get the full positioning statement, tier choice, staged launch plan, readiness checklist, and 2-week and 6-week review template.

## Open questions
- Do the 140 "reminders" tickets break down into themes (wrong time, too many, too few, not firing)? A bug that stops reminders firing would need a different fix than a time picker.
- Do users who change the 9:00 AM default activate at a different rate than users who keep it? That's a cheap analysis that could confirm the bet before we build anything.
- Is the CEO open to a short readout showing the interview and ticket evidence before we commit the quarter?

## Assumptions I made
- Social sharing would be a Tier 1–2 launch and a time picker would be Tier 2–3.
- Some of the 58% who keep the 9:00 AM default never chose it on purpose.
- The sample-size estimate uses a standard two-proportion test (95% confidence, 80% power, 3-point lift, 31% baseline) and treats all ~1,000 daily new users as eligible.
- Reminder guardrails would include opt-outs, week-one uninstalls and reminder ticket volume. Sharing guardrails would add privacy and spam reports.
- Churn interviews show reasons for leaving, not what drives retention, so they're a signal rather than proof.