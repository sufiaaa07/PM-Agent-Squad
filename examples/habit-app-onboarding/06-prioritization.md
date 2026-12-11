# ⚖️ Prioritization: Activation squad, Q1

*Produced by the PM Prioritization Strategist. Fictional data.*

## RICE Scoring

| Initiative | Reach (users/qtr) | Impact | Confidence | Effort (person-weeks) | RICE | Source of inputs |
|---|---|---|---|---|---|---|
| Reminder time picker (B1) | 12,000 | 1 | 60% | 1 | **7,200** | New-user forecast; tickets; reminder-hour analysis |
| Guided first habit (A1) | 12,000 | 2 | 70% | 4 | **4,200** | Forecast; 9/12 interviews; funnel data |
| Copy + default changes (A3 + B2) | 12,000 | 0.5 | 50% | 0.5 | **6,000** | Forecast; guess on impact |
| Dark mode | 20,000 | 0.25 | 80% | 2 | **2,000** | All MAU; app store reviews |
| Social sharing | 3,000 | 1 | 40% | 6 | **200** | Users with ≥1 contact on app; 2/12 interviews |

RICE = Reach × Impact × Confidence ÷ Effort

**Override, stated openly:** The time picker scores highest alone, but it only works if the user has a habit worth reminding about. We bundle it into Guided First Habit as one experiment (combined RICE ≈ 4,800 at 5 person-weeks) and ship copy + defaults first as a one-week quick win.

## Now / Next / Later

**Now**
- Copy + default reminder change — outcome: baseline lift in Day-7 activation — owner: PM
- Guided First Habit with time picker — outcome: Day-7 activation 31% → 35% — owner: PM + mobile lead

**Next**
- Streak freeze and kinder miss copy — outcome: week-2 retention — owner: Design
- Social sharing fake-door test — outcome: measure real demand — owner: PM

**Later**
- AI habit coach
- Personalized templates

**Not doing this quarter**
- Dark mode: real but low-impact on our outcome; revisit in Q2.
- Full social sharing build: weak evidence; waiting for fake-door data.

## Trade-off Note

We are prioritizing Guided First Habit over social sharing because activation is our biggest retention lever and only 2 of 12 churned users mentioned sharing. What we give up: a feature competitors have, for one more quarter. What would change our mind: more than 8% of new users tapping a fake-door share button in week one.

**Confidence:** Medium. The ranking rests on interviews and funnel data, but the impact scores are estimates and demand for sharing is a guess until the fake-door test runs. More than 8% tapping the fake-door button would change the call.

## Assumptions I made

- [assumption] Impact scores (0.25–3) are team judgment, calibrated against past launches.
- [assumption] Reach for social sharing is limited to users with at least one contact on the app.
