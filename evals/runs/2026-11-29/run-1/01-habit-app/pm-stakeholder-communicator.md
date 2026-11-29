# Decision: What should the activation squad build this quarter: social sharing, a reminder time picker, or dark mode?

**Recommendation: build the reminder time picker into onboarding first.** Our own evidence points to timing as the main reason new users churn, and very little of it points to sharing. Put social sharing back on the list next quarter, once we have results. Leave dark mode in the backlog.

**The ask:** Approve the time picker as the squad's Q-priority by **Fri Dec 4, 2026** `[assumption: date]`. *Owner: CEO.*

---

## Why

- **Activation is where we lose people.** Only 31% of new users complete a habit on 3 or more days in week one `[input]`. Day-30 retention is 22% `[input]`. At about 1,000 new users a day `[input]`, roughly 690 a day never get the habit going `[assumption: arithmetic]`.
- **Churned users point to timing, not friends.** 9 of 12 churned users (75%) told a "bad first habit" or "wrong time" story. 2 of 12 (17%) mentioned friends or sharing `[input]`.
- **Most users never change the default time.** 58% keep the 9:00 AM reminder `[input]`. We read that as "never chose a time," not "9 AM suits them" `[assumption]`.
- **Support tickets show the same thing.** Q3 had 140 tickets tagged "reminders" `[input]`. I don't know what share of all tickets that is (see Open questions).
- **Competitors having social sharing doesn't mean it would fix our problem.** Sharing mostly helps users who have already built a habit. Our drop-off happens before that `[assumption]`.

**What this won't fix:** A time picker deals with "wrong time." It only partly deals with "bad first habit." If the test works, the next step is better guidance on choosing a first habit `[assumption]`.

## Options considered

| Option | Pros | Cons | Cost (4-person squad) | Reversible? |
|---|---|---|---|---|
| **A. Reminder time picker in onboarding** (recommended) | Matches 75% of churn interviews and the 58% default rate `[input]`. Small, easy to A/B test, results show up in Day-7 activation within weeks. | Doesn't touch "bad first habit." The interview sample is small (n=12) `[input]`. | ~3–5 weeks, leaving room in the quarter for a follow-up `[assumption]` | Yes, behind a feature flag `[assumption]` |
| **B. Social sharing** | Matches competitors. Could bring in new users later. | Only 2 of 12 churned users mentioned it `[input]`. Needs privacy, notification and possibly moderation work. Unlikely to help users who quit in week one `[assumption]`. | Most or all of the quarter `[assumption]` | Partly. Once users share and connect, removing it costs trust `[assumption]` |
| **C. Dark mode** | Cheap. Users like it. | No evidence in the data that it affects activation or retention `[input: not cited by users]` | ~2–3 weeks `[assumption]` | Yes |

**What success looks like for A:** Day-7 activation rises from 31% to about 35% in the test group `[assumption: target]`. Each 1-point gain is roughly 10 more activated users a day, or about 300 a month `[assumption: arithmetic]`. I'm not projecting a Day-30 lift until we see how activation and Day-30 retention move together in the test.

## What we need

A decision from the **CEO** by **Fri Dec 4, 2026** `[assumption]` to point the activation squad at Option A, run it as an A/B test, and review results before committing to social sharing.

## If we don't decide

The squad's quarter (4 people `[input]`) either starts late or goes to social sharing. Our evidence suggests sharing won't fix week-one churn. In that case we lose about 690 users a day before activation for another quarter `[assumption: arithmetic]`, and we won't know whether timing is the real cause.

---

## Open questions

- What share of all Q3 support tickets are the 140 "reminders" tickets?
- Which competitors have social sharing, and do we have any data on whether it helps their retention?
- Is there a Day-30 retention target for this quarter?
- Do engineering estimates for the three options match my ranges above?
- Do we have any data on users who changed their reminder time versus those who kept 9 AM?

## Assumptions I made

- Keeping the 9 AM default mostly means users never chose a time, not that the time suits them.
- Effort estimates for each option (3–5 weeks, most or all of the quarter, 2–3 weeks).
- The time picker can ship behind a flag and be A/B tested.
- The 35% Day-7 activation target.
- Arithmetic based on 1,000 users a day (about 690 not activated each day, about 10 per point of activation).
- Social sharing mainly helps users who have already built a habit, so it does little for week-one churn.
- Decision deadline of Fri Dec 4, 2026.
- The audience is the CEO, as the person proposing social sharing and approving squad priorities.