# Opportunity Framing: Stride New-User Retention

## 0. Reframing the ask

The CEO asked for **social sharing** [input]. That is a solution, not a problem. The problem underneath it is that **new users churn: Day-30 retention is 22%** [input]. This framing checks social sharing against the other ways of moving that number. If social sharing is the right answer, the evidence should show it. Right now it mostly doesn't.

**Segment:** New users in their first 30 days, about 1,000 a day [input].

**Evidence weight at a glance:**

| Signal | Points to | Strength |
|---|---|---|
| 9 of 12 churned users told a "bad first habit" or "wrong time" story [input] | First-habit setup / reminder timing | Strong, though small n and the two causes are lumped together |
| 140 Q3 support tickets tagged "reminders" [input] | Reminder timing | Moderate (we don't know what the tickets say) |
| 58% keep the default 9:00 AM reminder [input] | Possible passive acceptance of a bad time | Suggestive only. Some of them may genuinely want 9 AM |
| 2 of 12 churned users mentioned friends or sharing [input] | Social accountability | Weak |
| "Competitors have it" [input] | Social sharing | Not evidence about *our* churn |

---

## 1. Outcomes

**Business outcome:** New-user **Day-30 retention, 22% → 26%** for cohorts acquired this quarter [input baseline / assumption target].

**User outcome (leading indicator):** A new user **completes their chosen habit on at least 3 days in week one** (Day-7 activation), **31% → 37%** [input baseline / assumption target].

We track one initiative outcome. D7 activation is the lever the squad can move and read within the quarter. D30 retention is what the business is judged on. I'm assuming activation predicts D30 retention [assumption]. That needs checking against existing cohort data before the spec starts.

**Strategy fit:** The CEO named retention as the problem [input], so this initiative ties directly to that stated priority. I wasn't given the company's written goals or OKRs. If retention isn't a formal company goal this quarter, say so, because that changes how much squad time this deserves.

**Sizing:** Each +1 point of D30 retention ≈ 10 more retained users a day ≈ 300 a month [derived from input]. Hitting 26% means about 1,200 more retained users a month. That's a 4-point (≈18% relative) lift [assumption that it's achievable].

---

## 2. Opportunity Solution Tree

```markdown
Outcome: New-user D30 retention 22% → 26%  (leading: D7 activation 31% → 37%)
│
├── Opportunity A: "My reminder came at the wrong time, so I missed days and gave up"
│   Evidence: interviews (part of the 9/12), 140 reminder tickets, 58% keep 9 AM default [input]
│   ├── Option A1: Onboarding time picker. Ask "When will you do this habit?" with
│   │   morning / midday / evening presets plus a custom time. No silent 9 AM default.
│   │   — riskiest assumption: users who choose a time will actually be available then,
│   │     and choosing it (not just having it) lifts completion
│   │   └── Experiment: 50/50 A/B on new users. Primary metric: D7 activation.
│   │       Guardrail: onboarding completion
│   ├── Option A2: Adaptive reminders. Learn when each user actually checks in and
│   │   shift the reminder to that time automatically after a few days.
│   │   — riskiest assumption: there is enough check-in data in week one to learn from
│   │     before the user has already churned
│   │   └── Experiment: Wizard-of-Oz. Manually shift reminder times for a small cohort
│   │       based on their first 2 check-ins, and compare activation
│   └── Option A3 (do less): A day-2 "Is 9 AM working?" notification with one-tap
│       "Move to evening / midday / pick a time". No onboarding change.
│       — riskiest assumption: users still open notifications on day 2. The ones who
│         most need it may already have stopped
│       └── Experiment: Ship to 20% of new users. Metrics: tap-through and D7 activation
│
├── Opportunity B: "I picked a habit that was too big or not right for me"
│   Evidence: part of the 9/12 interview stories [input]. The split with A is unknown
│   ├── Option B1: Starter-size habits. Onboarding suggests a tiny version
│   │   ("2 minutes of reading") of whatever the user picks.
│   │   — riskiest assumption: smaller habits still feel worth doing, so users stay
│   │     past week one rather than getting bored
│   └── Option B2 (do less): After 2 missed days, offer a one-tap "make it smaller"
│       or "swap habit" without losing progress.
│       — riskiest assumption: users who miss two days are still reachable and willing
│         to adjust rather than leave
│
├── Opportunity C: "I had no one keeping me accountable"
│   Evidence: 2/12 interviews [input]. Competitor parity [input, not user evidence]
│   ├── Option C1: Social sharing. Post streaks and milestones to social and an in-app feed.
│   │   — riskiest assumption: sharing *causes* retention instead of just correlating
│   │     with users who were already going to stay. Week-one users have no streak
│   │     worth sharing yet
│   └── Option C2 (do less): Invite one accountability buddy by link, who gets a
│       weekly summary. No feed.
│       — riskiest assumption: new users have someone willing to be a buddy in week one
│       └── Experiment: Fake-door "Add a buddy" button. Measure click-through before
│           building anything
│
└── Not on the tree: Dark mode
    No evidence in the input links it to churn or activation. It may be a fine
    quality-of-life item, but it does not serve this outcome. Park it outside this initiative.
```

---

## 3. Option Comparison

| Option | User value | Business value | Effort (S/M/L) | Riskiest assumption | Reversible? |
|---|---|---|---|---|---|
| **A1: Onboarding time picker** | High. Fixes the most-cited pain at the moment of setup | High. Reaches 100% of new users, including the 58% on the default | **S–M** [assumption] | Choosing a time leads to completing the habit | Yes. Feature flag |
| A2: Adaptive reminders | High if it works | High, but arrives late in week one | L [assumption] | Enough week-one data to adapt before churn | Yes, but costly to build |
| **A3: Day-2 "Is this time right?" nudge (do less)** | Medium. Fixes timing after one miss | Medium. Reaches only users who still open notifications | **S** [assumption] | Day-2 users are still engaged enough to tap | Yes, trivially |
| B1: Starter-size habits | Medium–High | Medium. Size of this cause is unknown | M [assumption] | Tiny habits stay motivating | Yes |
| B2: "Make it smaller" after misses | Medium | Medium | S–M [assumption] | Users who are slipping still respond | Yes |
| C1: Social sharing | Low for week-one users (2/12) | Low on retention. Possible acquisition upside [assumption] | **L** [assumption] | Sharing causes retention, not just correlation | Partly. Social features are hard to remove once users rely on them |
| C2: One accountability buddy | Low–Medium | Low–Medium | M [assumption] | New users have a buddy ready in week one | Yes |
| Dark mode | Unknown | None linked to this outcome | S–M | — | Yes |

---

## 4. Recommendation

```markdown
Recommendation: Option A1, the onboarding time picker (no silent 9 AM default), shipped as an
A/B test on D7 activation, because it targets the most-evidenced cause of churn (wrong reminder
time: interviews + 140 tickets + 58% on default), reaches every new user at the moment the
habit is set up, and fits a 4-person squad with room left over.
**Confidence:** Medium. Three independent signals point at reminder timing, but interviewees lumped "wrong time" together with "bad first habit," and the claim that choosing a time causes completion is an untested [assumption]. A day-0 data cut showing that users who changed their reminder time activate at about the same rate as default-keepers would lower this to Low and move B1 up.
```

**Why A1 beat the others:**
- **vs. A3 (do less):** A3 is cheaper, but it only reaches users who are still opening notifications on day 2. The users we lose fastest never see it. A1 fixes the problem before the first missed day. If A1's build estimate comes back L instead of S–M, ship A3 instead.
- **vs. A2:** It targets the same pain, but needs data the user hasn't generated yet in week one, and it's L effort. Revisit it once A1 proves that timing matters.
- **vs. C1 (social sharing, the CEO's ask):** 2 of 12 churned users mentioned it, against 9 of 12 for setup and timing. Week-one users have no streak worth sharing, and it's the largest build. If A1 works, social becomes a later bet on users who are *already* activated, possibly as an acquisition play. It isn't the fix for week-one churn.

**What we're giving up:**
- Social sharing this quarter, and the competitor-parity story that comes with it
- Dark mode
- Directly addressing "bad first habit" (B1/B2), which may account for a large share of the 9 interviews

**Before the spec starts, do these first (about one week, no build needed):**
1. **Data cut:** D7 activation for users who kept 9 AM vs. users who changed it. Watch for self-selection, since people who change the time may just be more motivated.
2. **Ticket read:** Code the 140 "reminders" tickets into wrong time / didn't arrive / too many / other.
3. **Interview re-code:** Split the 9 stories into "wrong time" vs. "bad first habit."
4. **Validate the leading indicator:** Confirm that D7 activation predicts D30 retention in existing cohorts.

**Test feasibility:** With about 500 new users per arm per day, detecting a 31% → 34% change in D7 activation (α=0.05, 80% power) needs about 3,800 users per arm. That's about 8 days of enrollment plus 7 days to observe [derived]. A D30 read follows about 30 days later. Both fit within the quarter.

---

## 5. Working-Backwards Press Release

```markdown
**Stride Now Reminds You When You'll Actually Do It**

[City, date]: Stride today announced a new way to set up habits: when you start a habit,
Stride asks when you'll do it (morning coffee, lunch break, before bed) and reminds you
then, so people building a new routine can keep it going in the first week without
getting nudged at a time that doesn't fit their day.

"I kept getting a 9 AM reminder to stretch while I was on the train, so I'd swipe it away
and forget. Now it pings me right after I get home, and I haven't missed a day in two weeks."
(Stride user)

To get started, create a new habit and pick the time that fits your day.
```

**Would anyone care?** The quote describes the same story 9 of 12 churned users told [input]. If people in the test don't react to "a reminder at your time" more strongly than to a share button, that's an early signal to revisit Opportunity B.

---

## Open questions
- What are the company's official goals or OKRs this quarter? Is retention formally one of them?
- Within the 9 interview stories, how many were about wrong time and how many about a bad first habit?
- What do the 140 reminder tickets actually say?
- How does activation differ between users who kept 9 AM and users who changed it?
- What engineering estimate does the squad give for A1 vs. A3?
- Which competitors have social sharing, and is there any evidence it improves *their* retention?
- What is the D30 retention target the CEO would consider a success?

## Assumptions I made
- [assumption] D7 activation is a valid leading indicator of D30 retention.
- [assumption] Targets: D30 22% → 26%, D7 activation 31% → 37%.
- [assumption] Some meaningful share of the 58% who keep 9 AM do so passively, not because it suits them.
- [assumption] Most "reminders" tickets relate to timing rather than delivery bugs.
- [assumption] Effort sizes (A1 S–M, A3 S, C1 L, etc.) are rough and need squad validation.
- [assumption] New users split evenly into A/B arms, and onboarding volume stays around 1,000/day.
- [assumption] Week-one users rarely have a streak worth sharing, which limits social sharing's effect on early retention.
- [assumption] Dark mode has no measurable link to activation or retention, since the input contains no evidence either way.
- [assumption] The press-release quote is an illustrative composite, not a real customer.
