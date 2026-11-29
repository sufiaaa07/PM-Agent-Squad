# Stride: framing the new-user retention problem

**Framer:** Theo (PM Problem Framer) · **Hand-off to:** PM Spec Writer · **Status:** Draft for review

---

## 0. Input check

| Required | Status | Source |
|---|---|---|
| Problem statement with a named segment | ✅ New users in their first 30 days | [input] |
| Outcome to move | ✅ Retention (CEO's framing). Day-7 activation and Day-30 retention baselines are given | [input] |
| Evidence | ✅ Usage data, 12 churn interviews, reminder support tickets | [input] |

All the essentials are here, so I'm going ahead. The missing details are listed under **Open questions**.

**About the ask as it came in:** "We need social sharing" is a solution, not a problem [input]. The problem underneath it is that new users don't stick: Day-30 retention is 22% [input]. If social sharing really is the answer, the other options below will be easy to rule out. The evidence we have doesn't point to it yet. 2 of 12 churned users mentioned friends or sharing, and 9 of 12 described a "bad first habit" or "wrong time" story [input].

---

## 1. Outcomes

**One initiative, one outcome.** The activation squad (4 people, one quarter [input]) owns the first week. So the initiative outcome is the **user outcome**, and it is meant to drive the **business outcome**.

| | Metric | Baseline | Target (this quarter) | Source |
|---|---|---|---|---|
| **Initiative outcome (user outcome)** | Day-7 activation: new users who complete a habit on ≥3 days in week one | **31%** [input] | **37%** (+6 pts) [assumption] | Activation squad owns it |
| **Business outcome (lagging)** | Day-30 retention of new users | **22%** [input] | **25%** (+3 pts) [assumption] | Company retention goal |

**What it's worth:** at ~1,000 new users a day [input], each extra point of Day-30 retention is ~10 more retained users a day, or roughly 900 a quarter [assumption: simple arithmetic on the input volume].

**Weak link to flag:** I'm assuming that more activated users means more retained users at Day 30 [assumption]. We have no data yet showing that activated users actually retain better. The first experiment below checks this before we build anything.

**Strategy fit:** Nothing in the brief tells me the company's goals for the quarter beyond "our retention is bad" [input]. I'm assuming new-user retention is the top company goal [assumption]. If the real goal is growth or virality, social sharing gets stronger and this framing needs another look. **This needs a decision from the CEO.**

---

## 2. Opportunity solution tree

```markdown
Outcome: Day-7 activation 31% → 37% this quarter (ladders to Day-30 retention 22% → 25%)
│
├── Opportunity A: "The reminder comes at the wrong time, so I miss it and fall off."
│   Evidence: 9/12 churn interviews cite "bad first habit" or "wrong time" [input; the split between the two isn't given];
│             140 Q3 support tickets tagged "reminders" [input];
│             58% keep the default 9:00 AM reminder [input]. That could mean "9 AM is fine" or "never noticed it can change."
│   ├── Option A1: Ask "When do you want to do this?" during first-habit setup, defaulting to a time
│   │              tied to the habit (e.g. "after dinner") instead of a fixed 9:00 AM
│   │              — riskiest assumption: users who pick their own time actually show up then
│   ├── Option A2: Adaptive reminders that learn when the user really completes the habit and move the reminder there
│   │              — riskiest assumption: we get enough check-ins in week one to learn from before the user churns
│   └── Option A3 (do less): Add a "Change time" action to the first two reminder notifications
│                  (no new onboarding screen)
│                  — riskiest assumption: users who get a badly timed reminder open it instead of ignoring it
│
├── Opportunity B: "I picked a habit that was too big, failed on day 2, and felt like a failure."
│   Evidence: "bad first habit" stories within the 9/12 [input]
│   ├── Option B1: Starter habit templates sized small ("2-minute" versions of popular habits)
│   │              — riskiest assumption: small habits still feel worth doing and don't read as patronizing
│   ├── Option B2: Recovery flow: after 2 misses, offer to shrink the habit or change the time instead of showing a broken streak
│   │              — riskiest assumption: users still open the app after two misses
│   └── Option B3 (do less): Default the first habit to 3x/week instead of daily, plus a one-line "start smaller than you think" hint
│                  — riskiest assumption: a lower bar raises real engagement and doesn't just make the activation metric easier to hit
│
└── Opportunity C: "I'd stick with it if someone else knew I was doing it."
    Evidence: 2/12 churn interviews [input]; competitors have social features [input]
    ├── Option C1: Social sharing feed / friend activity (the CEO's ask)
    │              — riskiest assumption: new users have friends on Stride, or will invite them, in week one
    ├── Option C2: Accountability buddy: invite one person who gets a nudge when you miss
    │              — riskiest assumption: users will ask a real person to watch them fail
    └── Option C3 (do less): "Share my streak" image to the phone's share sheet, no in-app social graph
                   — riskiest assumption: sharing is a cause of sticking, not just something already-sticky users do
```

**Parked: dark mode.** None of the evidence links it to new-user drop-off [input: no interview or ticket mentions it in the brief]. It may be worth doing for other reasons, but it doesn't serve this outcome.

---

## 3. Option comparison

| Option | User value | Business value | Effort (S/M/L) | Riskiest assumption | Reversible? |
|---|---|---|---|---|---|
| **A1. Ask for a time at setup** | High: fixes the most common churn story [input] | High: touches 100% of new users | **S–M** [assumption] | People who pick a time show up at it | Yes (flag off) |
| A2. Adaptive reminders | High, when it works | Medium: comes too late for users who churn in days 1–3 | **L** [assumption] | Enough week-one data to adapt | Yes, but costly |
| **A3. "Change time" on the notification (do less)** | Medium | Medium: only reaches users who open the notification | **S** [assumption] | Users open a badly timed reminder | Yes |
| B1. Small starter templates | Medium–High | Medium | **M** [assumption] | Small habits still feel worthwhile | Yes |
| B2. Recovery after misses | High for people who lapse | Medium | **M–L** [assumption] | Users still open the app after 2 misses | Yes |
| **B3. Default 3x/week + hint (do less)** | Medium | Medium; the metric may be easier to game | **S** [assumption] | A lower bar means real engagement | Yes |
| C1. Social feed | Low for most new users (2/12 [input]) | Uncertain. "Competitors have it" [input] doesn't show it retains users | **L**: likely the whole quarter for 4 people [assumption] | New users have friends on Stride | Hard: privacy, moderation, data to support |
| C2. Accountability buddy | Medium for a minority | Low–Medium | **M–L** [assumption] | People will invite someone | Medium |
| **C3. Share-streak image (do less)** | Low–Medium | Some word-of-mouth upside | **S** [assumption] | Sharing causes retention | Yes |

---

## 4. Recommendation

**Lead with A1: ask "When do you want to do this?" during first-habit setup.** Run C3 as a fake-door demand test alongside it.

**Why A1 beats the other two leading options:**

- **Over C1 (social feed):** A1 goes after the problem 9 of 12 churned users described. C1 goes after the one 2 of 12 described [input]. C1 would likely use the squad's whole quarter [assumption] and is hard to reverse. A1 is a small-to-medium build behind a flag.
- **Over A2 (adaptive reminders):** A2 might be the better end state, but it needs completion data that most churning users never produce [assumption]. A1 gets the time right on day 1 instead of learning it by day 10. Once A1 data shows which times work, A2 becomes a good follow-up.
- **Over A3 (do less):** A3 only reaches users who open a reminder that is already badly timed. We should still build it if A1 slips, because it is the cheapest fallback.

**What we give up:** a social feature this quarter (risk: competitive pressure and an unhappy CEO), adaptive reminders, and any work on Opportunity B. B3 is cheap enough to try next quarter, or in parallel if capacity allows.

**How we answer the CEO:** we don't say no to social. We run C3 as a fake door: a "Share my streak" button that logs taps. Within weeks it tells us whether new users actually want to share, and it costs very little.

---

## 5. Experiments (in order)

| # | Experiment | What it tests | Cost | Decision rule |
|---|---|---|---|---|
| 0 | **Data check:** compare Day-30 retention for activated vs. non-activated users, and for users who changed the reminder time vs. kept 9:00 AM | Whether activation leads to retention; whether reminder time matters at all | ~2–3 days of analyst time [assumption] | If activated users don't retain clearly better, pause and reframe the outcome |
| 1 | **Ticket read:** sort the 140 "reminders" tickets [input] into wrong time / can't find setting / bug / other | Whether the pain is timing or something else | ~1 day [assumption] | If most are bugs, fix the bugs first |
| 2 | **A/B test A1:** 50/50 split of new users | Day-7 activation (primary); Day-30 retention (follow-up readout) | ~2,200 users per arm to detect 31% → 35% at 80% power [assumption: standard two-proportion estimate]. That's ~5 days of traffic [input: 1,000/day] plus 7 days to measure | Ship if activation rises ≥4 pts with no drop in setup completion |
| 3 | **C3 fake door:** "Share my streak" button on day-3 streak | Demand for sharing among new users | S | If fewer than ~5% of exposed users tap [assumption], drop social from the activation roadmap |

---

## 6. Working-backwards press release (Option A1)

```markdown
**Stride now reminds you when you'll actually do it**

[City], February 2027 — Stride today announced that new habits now start with a simple question: "When do you want to do this?" Instead of a one-size-fits-all morning reminder, Stride nudges you at the moment that fits your day, like after your evening walk or before bed, so people starting a new habit can get through their first week without missing reminders that arrive at the wrong time.

"I kept getting a 9 AM reminder to read, but I only ever read at night. I'd swipe it away and forget. Now it pings me at 10 PM and I've read every night this week." — Stride user

To get started, open Stride, add a habit, and pick the time that works for you.
```

*Test: would someone who has never heard of Stride understand this and care? I think so, because "my reminder came at the wrong time" is a pain people already know.*

---

## 7. Hand-off to PM Spec Writer

- **Recommended option:** A1, a time question during first-habit setup, behind a feature flag.
- **Outcome:** Day-7 activation 31% → 37%, which should drive Day-30 retention 22% → 25%.
- **Must-haves for the spec:** default suggestions tied to the habit (not 9:00 AM); a one-tap skip; logging of the chosen time vs. actual completion time (this feeds A2 later); the A/B setup above.
- **Gates before the spec starts:** Experiments 0 and 1 confirm that activation leads to retention and that timing is the real pain.

---

## Open questions

1. **What are the company's goals this quarter?** Is retention the top goal, or is growth or virality? This decides whether social sharing should rank higher.
2. **Can users already change the reminder time?** If so, where? The 140 tickets could mean the setting is missing or that it's hard to find.
3. **How do the 9 interview stories split between "bad first habit" and "wrong time"?** This decides whether A or B goes first.
4. **How were the 12 churned users chosen?** And do we have any interviews with users who stayed, to compare against?
5. **Which competitors have social features, and is there any evidence it helps their retention?**
6. **How does Day-30 retention break down for activated vs. non-activated users?**

## Assumptions I made

- Activation (≥3 habit days in week one) leads to Day-30 retention. This is not yet shown; Experiment 0 tests it.
- New-user retention is the company's top goal this quarter.
- The targets: +6 pts activation (31% → 37%) and +3 pts Day-30 retention (22% → 25%).
- One point of Day-30 retention is about 900 retained users a quarter (simple arithmetic on 1,000 new users a day).
- The effort sizes (S/M/L) for a 4-person squad, including that C1 would take most of the quarter.
- The sample size (~2,200 per arm) to detect a 4-point lift, using a standard two-proportion power estimate.
- A fake-door tap rate below ~5% means low demand for sharing.
- Some of the 58% who keep the 9:00 AM default do so because they never noticed it can change, not because it suits them.
- Dark mode has no link to new-user drop-off, because no evidence in the brief mentions it.
- The press release city, date and customer quote are placeholders.