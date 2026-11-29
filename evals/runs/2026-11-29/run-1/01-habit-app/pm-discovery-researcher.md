# Problem Brief and Discovery Plan: Stride new-user retention

## 0. Reframe: the CEO asked for a feature, not a problem

The request was "We need social sharing. Competitors have it and our retention is bad." [input] That names a fix. Under my rules I have to write down the problem first, so I've rewritten it:

> **Problem hypothesis:** Most new Stride users drop out in their first week. The likely cause is that their first habit and its reminder don't fit their real day: the habit is the wrong size or type, or the reminder fires at a time when they can't act. They never get a streak going, so they don't come back by day 30.

**This hypothesis is wrong if:**
- Users who keep the default 9:00 AM reminder activate at about the same rate as users who change it, after controlling for intent.
- Completion times cluster near 9:00 AM for default-keepers, meaning the default actually suits them.
- When we code the 140 "reminders" tickets, most turn out to be about bugs or delivery failures, not timing.
- The 9 "bad first habit / wrong time" interviews come mostly from the "bad first habit" side, which reminder timing wouldn't fix.

**The CEO's hypothesis is right if:**
- Week-one users tap a share or invite option at meaningful rates in a painted-door test (a fake button that measures interest).
- Users who join with a friend retain far better than solo users.

## 1. Evidence so far

| Signal | What it says | Strength |
|---|---|---|
| Day-7 activation is 31% [input] | About 690 of ~1,000 daily new users [input] never reach "completed a habit on ≥3 days in week one" | Strong: it's behavioral data |
| Day-30 retention is 22% [input] | About 780 users a day are gone by day 30. Most of the loss probably happens in week one [assumption]: activation (31%) is already close to day-30 retention (22%) | Strong for the size of the loss. The timing is inferred |
| 58% keep the default 9:00 AM reminder [input] | Most users never choose a time. It doesn't yet show that 9 AM is *wrong* for them | Medium: it could be passive acceptance or a real fit |
| 9 of 12 churned interviewees told a "bad first habit" or "wrong time" story [input] | 75% of churned interviewees name setup or timing | Medium: n=12, churned users only, and two problems are lumped together |
| 140 Q3 support tickets tagged "reminders" [input] | People complain about reminders enough to write in | Weak to medium: not yet coded, and we don't know total ticket volume or what share this is |
| 2 of 12 churned interviewees mentioned friends or sharing [input] | 17% raised it | Weak: small number and not their main story |
| "Competitors have it" [input] | Parity argument. It says nothing about why *our* users leave | Not evidence of user pain |
| Dark mode | No evidence of any kind was provided | None |

## 2. Ranked themes (frequency × severity)

| # | Theme | Frequency | Severity | Evidence | Status |
|---|---|---|---|---|---|
| 1 | **Reminder fires when I can't act on it** ("wrong time") | Part of 9/12 interviews, 140 tickets, 58% on the default | High: a missed day in week one breaks the streak before the habit forms [assumption] | Interviews, tickets, default-retention data | Supported. We still need the split between "wrong time" and "bad habit" |
| 2 | **First habit is too ambitious or doesn't fit** ("bad first habit") | Part of 9/12 interviews | High: users fail early and blame themselves [assumption] | Interviews only | Partly supported. Only one source so far |
| 3 | **Missing accountability or company** | 2/12 interviews | Unknown | Interviews only | `HYPOTHESIS` |
| 4 | **Wants dark mode** | No data | Probably low for retention [assumption] | None | `HYPOTHESIS`, with no evidence |

Quotes: the brief has summary counts but no verbatim quotes. Before this goes to the CEO, pull 2–3 verbatim quotes per theme from the interview notes. Until then, themes 1 and 2 rest on counts, not voices.

## 3. Problem Brief

```markdown
# Problem Brief: New users fail their first week because setup doesn't fit their day

**Who**: New Stride users in their first 7 days [input], especially the 58% who
keep the default 9:00 AM reminder [input]. Exact profile (age, habit type, device)
unknown [assumption: they skew toward people trying a first habit-tracking app].

**Struggle**: They're trying to make one new habit stick. The reminder arrives
at a time they can't act on it, and/or the first habit is too big or poorly
chosen. They miss days early, the streak breaks, and they stop opening the app.

**Frequency / severity**: ~690 of ~1,000 daily signups never activate [input,
derived]. 9 of 12 churned interviewees tell a setup or timing story [input].
140 reminder tickets in Q3 [input]. Severity: these users are lost [input: 22% D30].

**Current workaround**: Ignoring or dismissing the reminder, changing the time
by hand (42% change it [input, derived]; how many of them activate is unknown),
or deleting the app [assumption].

**Cost of inaction**: Users conclude "habit apps don't work for me." For the
business, ~780 of every 1,000 daily signups are gone by day 30 [input, derived],
which wastes acquisition spend [assumption: Stride pays to acquire users].
Each +1 pt of activation is ~10 more activated users a day (~3,650/yr) [derived].

**Evidence**: Interviews n=12 (churned). Retention + activation metrics. Default
reminder adoption (58%). 140 tagged tickets. These are 3 independent source
types, and they agree.

**Confidence**: Medium-Low. The sources agree, but: n=12 includes churned users
only, so we can't compare them with retained users. "Bad first habit" and "wrong
time" are merged. The tickets are uncoded. We have no evidence yet that the
9 AM default causes worse activation rather than just going along with it.
```

**One-sentence problem, with no feature in it:** *New users quit in week one because the first habit and its reminder don't fit their actual day, so they fail early and never build a streak.*

## 4. Smallest research plan to reach Medium-High confidence (about 1–2 weeks, 4-person squad [input])

| Step | Owner-days | What it answers |
|---|---|---|
| **A. Data pull:** day-7 activation for users who kept the 9 AM default vs users who changed it, plus the gap between reminder time and actual completion time | 1–2 days, 1 analyst or engineer | Does the default time cause the drop, or just correlate with it? Do people complete hours away from their reminder? |
| **B. Code the 140 reminder tickets** into wrong time / delivery bug / too many / other | 0.5 day | Is "reminders" a timing problem or a reliability problem? |
| **C. Re-code the 12 interviews**, splitting "bad first habit" from "wrong time", and pull quotes | 0.5 day | Which of the two problems is bigger? |
| **D. 6 new interviews:** 3 activated users and 3 churned users from the last 30 days, using the guide below | 3 days total, run in parallel | Gives a retained-user comparison and tests whether social matters to people who stayed |
| **E. Painted-door test** for "invite a friend" in week one, shown to ~10% of new users for 7 days | 1 day to build | Turns the CEO's hypothesis into a cheap, measurable test instead of a quarter of work |

**Only if A–C support it:** run an onboarding A/B test that asks "When do you usually do this?" and sets the reminder from the answer. Detecting 31% → 34% activation needs about 3,800 users per arm, so roughly 8 days at full traffic [derived, 80% power, α=0.05].

## 5. Interview Guide (30 minutes)

1. **Warm-up (3 min):** "What made you download Stride? What habit were you hoping to build? What did a normal weekday look like for you then?"
2. **Last-time story (15 min):** "Walk me through your first few days with Stride. What habit did you set up first, and how did you pick it?" "Tell me about the last time a Stride reminder came in. Where were you? What did you do with it?" "Tell me about the first day you *didn't* complete the habit. What happened that day?" Probe for: the trigger, the time of day, what they were doing, how they felt, and whether they changed any settings.
3. **Impact (5 min):** "What happened after that missed day? What did it mean to you when the streak broke?"
4. **Prior attempts (5 min):** "Have you tried other ways or apps to build this habit? What worked? Why did you stop?" "Did anyone else know you were doing this? Did that matter? Tell me about a specific moment." (This asks about the social angle through past behavior, not "would you share?")
5. **Wrap (2 min):** "What should I have asked that I didn't?"

**Never ask:** "Would you use social sharing / dark mode / a time picker?"

## 6. Assumption Map

| Assumption | Type | Evidence today | Risk if wrong | Cheapest test |
|---|---|---|---|---|
| The 9 AM default makes week-one completion worse | Desirability | 58% keep it [input], plus "wrong time" interview stories | **High.** A time-picker initiative would fix a non-problem | Data pull A, 1–2 days |
| Most week-one churn comes from reminder timing, not habit choice | Desirability | 9/12, merged [input] | **High.** We'd fix the smaller of two problems | Re-code interviews (C), 0.5 day |
| "Reminder" tickets are about timing, not delivery bugs | Desirability / feasibility | 140 tickets, uncoded [input] | Medium. It could be a reliability fix instead | Code tickets (B), 0.5 day |
| Users will answer a "when do you do this?" question during onboarding | Usability | None | Medium. Onboarding drop-off could rise | Prototype test with 5 users, 1 day |
| Better timing raises D30 retention, not just D7 activation | Viability | Activation and D30 correlate [assumption] | Medium. We'd see a short-term lift only | Track D30 for the A/B cohort |
| New users want to share or invite friends in week one | Desirability | 2/12 [input], competitor parity [input] | **High** if the squad builds it: a whole quarter spent on a weak signal | Painted-door test (E), 1 week |
| Dark mode affects retention | Desirability | None | Low to build, high in opportunity cost | Count dark-mode requests in tickets and reviews, 1 hour |
| 4 people can ship a time-of-day onboarding change this quarter | Feasibility | Squad size [input] | Low | Engineering spike, 1 day |

## 7. What this means for the three candidates (evidence only, not a spec)

| Candidate | Problem it would address | Evidence it matters | Recommendation |
|---|---|---|---|
| **Reminder time picker** | Theme 1: wrong time | Strongest of the three: 3 source types | **Validate first** with A–C this week. Also check whether a picker already exists: 42% change the time [derived], so the real gap may be *when and whether* we ask, not whether users can change it |
| **Social sharing** | Theme 3: accountability | 2/12, plus parity | **Don't build yet.** Run the painted-door test (E). Being honest with the CEO: today's evidence doesn't support it as the retention fix, though it might help later-stage retention, which we haven't studied |
| **Dark mode** | No identified problem | None | **Deprioritize** for the activation squad |

Neither theme 2 ("bad first habit") nor any candidate addresses first-habit choice. That may be the biggest gap. Step C will tell us.

## 8. Open questions

1. **Does the 9 AM default cause lower activation, or just go along with it?** Pull day-7 activation for default-keepers vs changers, plus the gap between reminder and completion times. If completion timestamps exist, a shift of a few hours away from 9 AM for default-keepers is a strong signal. About 1–2 days.
2. **Of the 9 setup stories, how many are "wrong time" and how many are "bad first habit"?** Re-read the 12 transcripts and split the codes. Half a day. If "bad first habit" wins, the time picker is the wrong bet.
3. **Is there real week-one demand for social features, or only competitor parity?** Run a painted-door "invite a friend" test for 7 days on 10% of new users, and ask the step-5 question in the 6 new interviews. About 1 week.

## Assumptions I made

- Most of the drop from activation to day-30 retention happens in week one. This is inferred from 31% vs 22%, not measured.
- Users can already change their reminder time, inferred because 42% don't keep the default. How easy that is isn't known.
- Stride pays to acquire users, so churn wastes acquisition spend.
- A missed day early on breaks momentum and leads to churn. This is common in habit apps but not verified for Stride.
- Completion timestamps are logged and available for analysis.
- The 140 tickets are a meaningful share of support volume. Total Q3 ticket volume wasn't provided.
- The 12 interviewees are roughly representative of churned new users. How they were recruited wasn't provided.
- The A/B sample size assumes a +3 pt activation lift target, 80% power, α=0.05, and all ~1,000 daily signups split 50/50.