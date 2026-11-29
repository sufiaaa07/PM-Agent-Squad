# 📊 Metrics Check: AI Check-in Chat

*Produced by the PM Metrics Analyst. Fictional.*

## Problems with the current metric
"Bookings started from the chat" can go up while things get worse: it counts abandoned bookings, it ignores users who would have booked anyway, and it rewards pressure.

## Revised metrics

| Type | Metric | Definition | Baseline | Target |
|---|---|---|---|---|
| Primary | 30-day booking rate | New users who complete a paid booking within 30 days ÷ new users in the cohort | 6% | 8% |
| Guardrail | 7-day return rate | Users who open the app again 2–7 days after first check-in ÷ users who checked in | 38% | No drop > 2 pts |
| Guardrail | Second-session rate | Users who book a 2nd session within 45 days ÷ users with a 1st session | 55% | No drop > 3 pts |
| Guardrail | Crisis escalation time | Median minutes from crisis signal to clinical-lead acknowledgment | n/a | ≤ 15 min |
| Health | Handoff acceptance | Users offered a coach who choose "Meet a coach" ÷ users offered | n/a | Track, no target in v1 |

Target lowered from 10% to 8%: a 4-point jump with no evidence is unlikely, and a +2 pt lift would already mean about 200 extra paying users a month (at ~10,500 new users a month).

## Experiment
- 50/50 split of new users, holdout keeps the current home screen.
- MDE: +2 pts on a 6% baseline → n per arm ≈ 16 × 0.06 × 0.94 ÷ 0.02² ≈ **2,260**.
- At ~350 new users a day, that's about 13 days to enroll plus 30 days to observe bookings. Read the 7-day guardrail early, at day 20.
- **Decision rule:** ship if booking rate rises ≥ 1.5 pts with CI excluding zero and all guardrails hold. Stop immediately if any crisis-escalation guardrail is breached.

## Assumptions I made

- [assumption] New-user traffic stays near 350/day.
- [assumption] Bookings within 30 days is the right window for this audience.
