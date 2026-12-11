INSUFFICIENT INPUT:

I can't write positioning or a launch plan yet, because nobody has decided what is launching. Positioning comes before copy, and I can't position a feature that hasn't been chosen. Here is what's missing and why each item matters.

## What's missing

| # | Missing | Why it matters for the launch |
|---|---|---|
| 1 | **A decision on what is launching, with an approved PRD.** There are three candidates (dark mode, reminder time picker, social sharing) `[input]`. The CEO is asking for social sharing `[input]`, but nothing has been approved. | Positioning, launch tier, target segment, rollout audience and enablement all depend on this. A social feature and a reminder setting would get completely different launches. |
| 2 | **A target for the success metric.** We have baselines: Day-30 retention is 22% and Day-7 activation is 31% `[input]`. We don't have a goal, such as "Day-7 activation from 31% to X% by date Y." | Every rollout stage needs a go / no-go metric. Without a target I can't set the thresholds or say whether the launch worked. |
| 3 | **Guardrail metrics** from the PM Metrics Analyst. | Each stage needs a kill-switch condition. For anything touching reminders, likely guardrails are notification opt-out rate, uninstalls in the first 7 days, and the volume of tickets tagged "reminders" `[assumption]`. These still need to be confirmed. |
| 4 | **Pre-mortem conditions** for the chosen initiative. | My workflow starts from the approved PRD plus the pre-mortem. The risks it surfaces become rollout gates. |

## What the evidence shows so far (for whoever makes the call in #1)

These are observations from the brief, not a prioritization decision. That decision belongs to the PM and the CEO.

- **Timing and first-habit problems come up far more than sharing.** 9 of 12 churned users (75%) told a "bad first habit" or "wrong time" story. Only 2 of 12 (17%) mentioned friends or sharing `[input]`.
- **The default reminder time affects most new users.** 58% keep the 9:00 AM default `[input]`, which is about 580 new users a day.
- **Reminders already cause support load.** There were 140 tickets tagged "reminders" in Q3 `[input]`, about 1.5 a day if Q3 is roughly 92 days `[assumption]`.
- **Dark mode has no supporting evidence in the brief.**
- **"Competitors have it" is not proof that it will help retention.** Social sharing has the least direct evidence of the two features users actually mentioned.
- **"Bad first habit" and "wrong time" are two separate problems that have been counted together.** A time picker only addresses "wrong time." Before anyone frames the time picker as the retention fix, we need to know how those 9 interviews split.
- **Capacity is tight.** The activation squad has 4 people for the quarter `[input]`, so this probably means one initiative, not three.

## Smaller gaps (needed later, not blocking)

- Does users' ability to change their reminder time exist today, and if so, where is it? If 58% keep the default because the setting is hard to find, the right launch changes.
- How do the 140 "reminders" tickets break down: wrong time, too many reminders, or not received?
- Feature-flag and rollback capability on iOS and Android, and whether a staged rollout by percentage is possible.
- Support team size and channels, so I can scope enablement (macros, escalation path).
- Target launch window and who owns each rollout stage.

## What you'll get once #1–#4 are in

A positioning statement with proof points, a launch tier with the reasoning behind it, a staged rollout (dogfood → beta → GA) with a go / no-go metric and kill switch at each stage, a readiness checklist with support enablement before any external messaging, and 2-week and 6-week post-launch reviews booked and handed to the PM Post-Launch Lead.

## Assumptions I made

- That Q3 is about 92 days, used to estimate the daily ticket rate.
- That the likely guardrails are notification opt-out rate, uninstalls in the first 7 days, and volume of tickets tagged "reminders." I still need the Metrics Analyst to confirm them.
- That the activation squad would carry this launch's engineering work, which limits the quarter to roughly one initiative.
