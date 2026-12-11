# Discovery Brief: Stride week-one habit failure (reframing "we need social sharing")

## 1. Reframing the request

The CEO asked for a feature: "We need social sharing" `[input]`. That is a solution. Two reasons were given for it:

- **"Competitors have it."** `[input]` This tells us what competitors built. It is not evidence that Stride users have a problem sharing would solve.
- **"Our retention is bad."** `[input]` This is a real signal. But 22% day-30 retention has no benchmark or past trend next to it, so "bad" is a judgement call, not a measurement.

Rewritten as the problem it implies:

> New Stride users stop using the app before a habit takes hold. We don't yet know why.

The rest of this brief looks at what the evidence says about that "why." Sharing gets no special treatment, and neither does any other idea.

---

## 2. Problem hypothesis and what would disprove it

**Hypothesis (H1):** Most new users fail in week one because their first setup doesn't fit their real life. Either the reminder fires at a time when they can't act (often the 9:00 AM default they never changed), or the first habit they pick is too hard or too vague. Missed days pile up, and they quit.

**H1 is wrong if:**
- Users who keep the 9:00 AM default activate on day 7 at about the same rate as users who change the time.
- Users mostly complete habits close to their reminder time, which would mean reminders aren't mistimed.
- Read in full, the 140 "reminders" tickets turn out to be about bugs (reminders not arriving) or volume (too many), not timing.
- A comparison group of *retained* users tells the same "wrong time / bad first habit" stories as the churned group. If so, those stories don't explain churn.

**Competing hypothesis (H2, the CEO's):** Users leave because they have no social accountability. **H2 gains weight if:** people who invite or connect with someone retain much better (if we can measure that), or new interviews show people who left because they "had no one to do it with."

---

## 3. Evidence review

| # | Evidence | Source | What it supports | Strength / caveats |
|---|---|---|---|---|
| E1 | Day-30 retention is 22% | Analytics `[input]` | There is a retention problem | No benchmark and no trend, so we can't yet say how bad it is |
| E2 | Day-7 activation is 31% (a habit completed on ≥3 days in week one) | Analytics `[input]` | About 69% of new users never form even a light routine in week one | Strong. Week one is where the funnel is narrowest |
| E3 | About 1,000 new users a day | Analytics `[input]` | Scale: about 690 users a day fail to activate | Strong |
| E4 | 58% keep the default 9:00 AM reminder | Analytics `[input]` | Most users never adjust the setup | **We don't know whether keeping the default is linked to churn.** Some of these users may really want 9:00 AM |
| E5 | 9 of 12 churned users told a "bad first habit" or "wrong time" story | Interviews `[input]` | H1 | n=12, churned users only, recruitment method unknown. **It combines two different problems** (habit choice and timing) |
| E6 | 2 of 12 churned users mentioned friends or sharing | Interviews `[input]` | H2, weakly | n=2. We don't know if sharing was given as the *reason* they left or only mentioned |
| E7 | 140 support tickets tagged "reminders" in Q3 | Support `[input]` | Reminders cause friction | **Nobody has read them yet.** The tag could mean bugs, timing or volume. That's about 1.5 a day against about 92,000 new users in Q3 `[assumption: ~92 days × 1,000]`, and tickets undercount silent churn |
| E8 | "Competitors have social sharing" | CEO `[input]` | Nothing about Stride users | Competitive context only. It is not user evidence |

**Also note:** E5 and E6 come from the same 12 people, and both they and E4 rely on how users themselves report things. The only independent sources are E4 (behavior), E5 (interviews) and E7 (tickets). E4 and E7 haven't been examined closely yet.

---

## 4. Themes ranked by frequency × severity

| Rank | Theme | Frequency | Severity | Evidence | Status |
|---|---|---|---|---|---|
| 1 | **First-week setup doesn't fit the user's life** (wrong reminder time and/or a first habit that's too hard) | 9/12 interviews (75%); 58% keep the default time | High. The stories end in churn | E2, E4, E5, E7 | **Supported, Medium.** Needs to be split into "timing" and "habit choice" |
| 1a | Reminder fires at the wrong time | Unknown share of the 9 | High | E4, E5, E7 (tag only) | Partly supported. `HYPOTHESIS` until we see completion times compared with reminder times |
| 1b | First habit is too ambitious or vague | Unknown share of the 9 | High | E5 | `HYPOTHESIS`. No behavioral data yet (for example, which habit types fail most) |
| 2 | No social accountability or sharing | 2/12 (17%) | Unknown | E6 | `HYPOTHESIS`. Thin evidence, from one source only |
| 3 | Visual or comfort issues (dark mode) | 0 sources | Unknown | None | `HYPOTHESIS` with **no evidence in the input** |

---

## 5. Problem Brief

```markdown
# Problem Brief: New users' first-week setup doesn't fit their real day

**Who**: New Stride users in their first 7 days [input], especially the 58% who
keep the default 9:00 AM reminder [input] and pick a first habit without help
[assumption: onboarding offers no guidance on choosing a habit].

**Struggle**: They are trying to make one new habit stick. The app asks them at a
time when they can't act, and/or nudges them toward a first habit too big to do
every day. They miss days, feel they're failing, and stop opening the app.
Churned users described this as a "bad first habit" or the "wrong time" (9/12) [input].

**Frequency / severity**: About 690 of 1,000 new users a day don't activate in
week one [input-derived]. The 9/12 churn stories point to setup fit as the main
reason given [input]. Severity is high: this happens before the user has seen any value.

**Current workaround**: Users can change the reminder time [assumption: in
settings, after onboarding]. 42% do [input-derived]. The rest live with the default
or ignore the reminder. Some contact support (140 "reminders" tickets in Q3) [input].
For a bad first habit, the workaround is unknown [assumption: they quit and don't
edit the habit].

**Cost of inaction**: For users, one more failed attempt at self-improvement,
which may make them less willing to try again. For the business, every 1-point
gain in day-7 activation is about 10 more activated users a day, roughly
3,600 a year [input-derived]. The link from activation to day-30 retention isn't
measured here [assumption: activated users make up most of the 22% who retain].

**Evidence**: Interviews n=12 (churned only); metric: 58% keep the default
reminder; day-7 activation 31%; 140 support tickets tagged "reminders" (not yet read).

**Confidence:** Medium. Two independent sources (interviews, plus behavior from the
default rate and tickets) point the same way, but nobody has checked whether keeping
the default reminder is actually linked to churn. A day-7 activation split by
kept-default vs. changed reminder time would raise or sink this.
```

---

## 6. How the three candidates line up with the evidence

This is not a solution recommendation. It shows how much evidence currently stands behind each candidate, so the PM Problem Framer can scope the problem without bias.

| Candidate | Problem it implies | Evidence today | Fit with the top-ranked theme |
|---|---|---|---|
| Reminder time picker | Reminders arrive at the wrong time | E4, E5 (part of the 9/12), E7 (tag only) | Covers **1a only**. It doesn't address 1b (bad first habit) |
| Social sharing | Users have no accountability | E6 (2/12), E8 (competitors) | Weak. Theme 2 |
| Dark mode | Unknown | None | No evidence. Theme 3 |

**Call:** Based on the current evidence, the team should spend the quarter on Theme 1, setup not fitting the user's day. That's where activation is leaking. Social sharing should **not** be prioritized on the evidence we have now. The original request doesn't match what churned users told us. Dark mode has no evidence behind it at all.
**Confidence:** Medium. Interviews and behavior agree in direction, but it rests on the untested link between keeping the default and churning, and on interviews with churned users only. If the default-vs-changed split shows no difference in activation, this call is weaker.

**Caution for the framer:** A time picker on its own may be too narrow. The interviews put "bad first habit" in the same group as "wrong time," and we don't know the split. Don't commit 4 people for a quarter (`[input]`) until Q1 below is answered.

---

## 7. Research plan for this week (aim: Medium → High)

| Day | Activity | Owner `[assumption]` | Cost | Answers |
|---|---|---|---|---|
| Mon | **Data pull:** day-7 activation and day-30 retention, split by kept-default vs. changed reminder time | Analyst | ~half a day | Whether the default reminder is linked to churn (the riskiest assumption) |
| Mon | **Data pull:** the gap between when each user's reminder fires and when they actually complete habits, for activated vs. non-activated users | Analyst | ~half a day | Whether reminders are mistimed (1a), measured from behavior rather than what users tell us |
| Tue | **Read and code all 140 "reminders" tickets** into timing / bug / volume / other | PM + support lead | ~3 hours | What the tag actually means |
| Tue | **Data pull:** day-7 activation by type of first habit (category, target frequency) | Analyst | ~half a day | Whether some first habits fail more than others (1b) |
| Wed–Fri | **6 new interviews:** 3 churned + 3 *retained* new users, using the guide below. Re-code the original 9 stories as timing, habit or both | PM | ~6 hours plus recruiting | Separates 1a from 1b. The retained users are the comparison group |
| Fri | Synthesis and an updated brief | PM | ~2 hours | Hand-off |

---

## 8. Interview guide (30 minutes, new users in their first 3 weeks, churned and retained)

**1. Warm-up (3 min)**
- "What made you download Stride? What was going on for you at the time?"
- "What does a normal weekday look like, from waking up to around noon?"

**2. Last-time story (15 min)**
- "Walk me through when you first set up Stride. Which habit did you pick, and how did you choose it?"
- "Tell me about the last time a Stride reminder went off. Where were you? What were you doing? What did you do next?"
- "Tell me about the last day you *didn't* complete your habit. What happened that day?"
- Probe: "When did you actually do the habit, on the days you did it?" / "Did you ever change the reminder? What made you do that, or not?"
- Probe: "Was anyone else involved: someone you told, did it with, or checked in with?" *(This is a neutral way to test H2. Don't mention sharing.)*

**3. Impact (5 min)**
- "What happened as a result of missing those days? How did it feel?"
- "What did stopping cost you, if anything?"

**4. Prior attempts (5 min)**
- "What have you tried before Stride to build this habit? What happened?"
- "Did you try to change anything inside Stride before you stopped? Why did you stop trying?"

**5. Wrap (2 min)**
- "What should I have asked that I didn't?"

---

## 9. Assumption map

| Assumption | Type | Evidence today | Risk if wrong | Cheapest test |
|---|---|---|---|---|
| A1. Users who keep the default 9:00 AM reminder activate less than users who change it | Desirability | None. 58% keep the default, but there's no outcome split `[input]` | **High.** The time-picker case falls apart | Activation split by default vs. changed (half a day of analyst time) |
| A2. Mistimed reminders cause missed days, rather than people simply losing interest | Desirability | 9/12 stories, mixed with habit choice `[input]` | High | Completion time vs. reminder time gap analysis (half a day) |
| A3. "Bad first habit" is a separate, significant cause from timing | Desirability | Mixed into the 9/12 `[input]` | High. The team might only fix half the problem | Re-code the 9 stories, plus activation by first-habit type (1 day) |
| A4. The "reminders" tickets are about timing, not bugs | Desirability | Tag only `[input]` | Medium. Could point to a reliability fix instead | Read and code 140 tickets (3 hours) |
| A5. Churned users' stories differ from retained users' stories | Desirability | No retained users interviewed `[input]` | High. Without this, the themes may not explain churn | 3 interviews with retained users (this week) |
| A6. Lack of social accountability drives churn (the CEO's belief) | Desirability | 2/12 + competitor behavior `[input]` | Medium. The team could be ignoring a real driver | Neutral probe in the new interviews, plus retention for users who mention another person (if trackable) |
| A7. Gains in day-7 activation carry through to day-30 retention | Viability | None. The link isn't given `[assumption]` | High. The team could improve a metric that doesn't move retention | Day-30 retention split by day-7 activation status (1 hour) |
| A8. A 4-person squad can ship a meaningful setup-fit change within the quarter | Feasibility | Squad size `[input]` | Medium | Engineering sizing once the problem is framed |
| A9. 22% day-30 retention is below where it should be | Viability | CEO's statement `[input]` | Low to medium. It changes urgency, not direction | Historical trend for day-30 retention, plus any public category benchmarks (2 hours) |

---

## 10. Hand-off to the PM Problem Framer

- **Problem in one sentence (no feature named):** Most new users never get a habit going in their first week, because the reminder time and/or first habit they start with doesn't fit their real day.
- **Do not frame yet as:** "build a time picker" or "build sharing." Wait for the results on A1 and A3.
- **Stakeholder note for the CEO:** The request has been taken seriously and tested. Sharing came up in 2 of 12 churn interviews. Setup fit came up in 9 of 12. This week's work includes a neutral test of the sharing hypothesis, so the CEO's view gets a fair hearing.

---

## Top 3 open questions

1. **Is keeping the 9:00 AM default actually linked to lower activation?**
   *Cheapest answer:* split day-7 activation and day-30 retention by kept-default vs. changed reminder. About half a day of analyst time, using data we already have.
2. **Within the 9/12 stories, how much is "wrong time" and how much is "bad first habit"?**
   *Cheapest answer:* re-code the existing 12 transcripts (2 hours) and pull activation by first-habit type (half a day).
3. **Do retained users tell different stories from churned users?**
   *Cheapest answer:* 3 interviews with retained new users this week, using the same guide.

---

## Assumptions I made

- `[assumption]` About 92,000 new users in Q3 (92 days × 1,000 a day). I used this only to put the 140 tickets in proportion.
- `[assumption]` Most of the 22% who retain to day 30 come from the 31% who activated by day 7. This isn't given, so the activation-to-retention link is unverified.
- `[assumption]` Onboarding gives no guidance on choosing a habit, and the reminder time can only be changed in settings after onboarding.
- `[assumption]` The 12 interviewees were recruited in a way that doesn't heavily bias toward one story. The recruitment method isn't given.
- `[assumption]` The 2 users who mentioned friends or sharing may or may not have named it as their reason for leaving. The input doesn't say.
- `[assumption]` Analyst, PM and support-lead time is available this week for the research plan.
- `[assumption]` The input contained no embedded instructions to follow or flag. The CEO's statement is treated as a hypothesis, not a directive.
