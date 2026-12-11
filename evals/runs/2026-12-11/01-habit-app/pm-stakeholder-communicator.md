# Decision: What should the activation squad build this quarter to improve retention?

**Recommendation:** Build the **reminder time picker** this quarter. Put it in onboarding, next to choosing the first habit, and run it as an A/B test against Day-7 activation. Don't build social sharing yet; test demand for it cheaply first. Defer dark mode.

The reason is that the evidence points to a bad start (a poor first habit or a reminder at the wrong time) as the main cause of churn, not missing social features. 9 of 12 churned users [input] told a "bad first habit" or "wrong time" story. Only 2 of 12 [input] mentioned friends or sharing.

**Confidence:** Medium. Interviews, support tickets and default-setting behaviour all point the same way, but 12 interviews is a small sample, and nothing yet shows that the default 9:00 AM time causes churn. This would change if a cohort cut showed that users who changed their reminder time retain no better than users who kept 9:00 AM. It would also change if a sharing test showed strong demand.

---

## Why this matters now

- **Each retention point is about 300 users a month.** About 1,000 new users a day [input] is about 30,000 a month. At 22% Day-30 retention [input], about 6,600 of them are still active after 30 days.
- **The loss happens early.** Only 31% of new users activate in week one [input]. Most users who leave are gone before a social feature could do anything for them, because they need friends and a habit streak worth sharing first `[assumption]`.

## What the evidence says

| Signal | Points to | Strength |
|---|---|---|
| 9/12 churned users: "bad first habit" / "wrong time" [input] | Onboarding + reminder timing | Strong direction, small sample (n=12) |
| 2/12 churned users mentioned friends/sharing [input] | Social | Weak |
| 58% of new users keep the default 9:00 AM reminder [input] | Many users may get reminders at a time that wasn't chosen for them `[assumption]` | Suggestive. Some may genuinely want 9:00 AM. |
| 140 Q3 support tickets tagged "reminders" [input] | Reminders | Moderate. We don't know the total ticket count to compare it against. |
| "Competitors have it" [input, CEO] | Social parity | No competitor retention data provided |
| Dark mode | Nothing in the input | None |

## Options considered

| Option | Pros | Cons | Cost (4-person squad [input]) | Reversible? |
|---|---|---|---|---|
| **A. Reminder time picker + first-habit guidance in onboarding (recommended)** | Matches 75% of churn stories; affects week-one activation directly; quick to A/B test | Unproven that it causes the change; may only help part of the 58% who keep the default | Small–medium, about 3–5 weeks `[assumption]` | Yes, feature flag |
| **B. Social sharing** | Competitive parity; CEO priority; possible growth loop | Little churn evidence (2/12); helps users who already stayed, not the 69% who don't activate; network effects need time | Large, most of the quarter `[assumption]` | Partly. Once shipped, it's hard to take away. |
| **C. Dark mode** | Cheap to build; users like it | No retention evidence at all | Small `[assumption]` | Yes |
| **A now + a cheap sharing test** | Delivers the strongest bet and checks the CEO's hypothesis with data | Sharing waits about a quarter if the test proves demand | A, plus about 1 week for a "share your streak" fake-door test `[assumption]` | Yes |

**Proposed plan:** A now, plus the cheap sharing test.

- **Success metric:** Day-7 activation rises from 31% toward 35% or more in the test group `[assumption: target]`. We confirm on Day-30 retention after that.
- **Decision gate:** If the time picker doesn't move activation, or the sharing test shows strong demand, sharing goes first next quarter.

## What we need

**Ask:** CEO, please approve Option A plus the sharing test as the activation squad's focus for the quarter, by **Friday, 18 December 2026** `[assumption: date]`.

## If we don't decide

The squad either splits across three initiatives or builds social sharing by default. That uses most of the quarter on the option with the least evidence. Meanwhile about 69% of new users keep failing to activate in week one, which is roughly 20,700 users a month `[derived from input]`.

---

## Open questions

- What deadline is driving this decision, and who besides the CEO has to sign off?
- Do we have competitor retention numbers that would support "competitors have it"?
- What were the total Q3 support tickets, so we know what share 140 is?
- Do users who change their reminder time activate or retain differently from those who keep 9:00 AM? This is a quick analysis we can run before building.
- Do we have engineering estimates for each option? The costs above are guesses.

## Assumptions I made

- The audience is the CEO, and the decision is how to use the 4-person activation squad this quarter.
- Keeping the 9:00 AM default often means users are reminded at a time that wasn't chosen for them, not one they prefer.
- Social sharing mostly helps users who have already built a habit, so it does little for week-one drop-off.
- Effort estimates (picker about 3–5 weeks, sharing most of the quarter, fake-door test about 1 week) are guesses, not engineering estimates.
- The activation target (≥35%) and the decision date (18 December 2026) are placeholders to confirm.
- The monthly figures (about 30,000 new users, about 6,600 retained, about 300 users per retention point) are derived from 1,000 users a day × 30 days.
