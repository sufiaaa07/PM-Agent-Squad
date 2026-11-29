# Stride: Activation & Retention Prioritization (Q-next, Activation Squad)

**Goal these initiatives are ranked against:** raise new-user Day-30 retention, currently 22% [input]. Day-30 retention takes 30+ days to read out, so the in-quarter leading metric is **Day-7 activation** (completed a habit on ≥3 days in week one), currently 31% [input].

**Bottom line:** Ship the **reminder time picker** now. Treat **social sharing** as a cheap test first and decide on a full build only after that. **Dark mode** stays below the cut line. Churned users mostly describe a "wrong time" or "bad first habit" problem (9 of 12) [input], not a "no friends" problem (2 of 12) [input].

---

## 1. RICE Scoring Table

**Reach base:** ~1,000 new users/day × ~91 days ≈ **91,000 new users per quarter** [input, quarter length is an assumption].

| Initiative | Reach (users/qtr) | Impact (0.25–3) | Confidence (%) | Effort (person-weeks) | RICE | Source of inputs |
|---|---|---|---|---|---|---|
| **Reminder time picker** (onboarding step plus easy edit in settings) | 91,000 | 2 (high) | 60% | 3 | **36,400** | Reach: every new user goes through onboarding [assumption]. Impact: 9/12 churned interviews cite "wrong time" or "bad first habit" [input], 58% keep the default 9:00 AM [input], 140 Q3 tickets tagged "reminders" [input]. Confidence capped at 60% because n=12 and the 9 stories mix "wrong time" with "bad first habit", and a picker fixes only the first [assumption]. Effort [assumption]: the reminder system already exists. |
| **Dark mode** | 91,000 | 0.25 (minimal) | 20% | 4 | **1,138** | Reach: available to all users [assumption]. Impact and confidence: nothing in the brief links it to retention [assumption]. Effort: app-wide theming [assumption]. |
| **Social sharing** (basic share-out: progress cards, invite link) | 36,000 | 1 (medium) | 30% | 12 | **900** | Reach: only users with progress worth sharing, roughly the 31% who activate plus some near-activators, ~40% [assumption]. Impact: accountability is a plausible mechanism, but only 2/12 interviews mention friends or sharing [input]. "Competitors have it" [input] is a parity argument, not evidence about retention. Confidence ≤50% per the evidence rule, set at 30% [assumption]. Effort: share cards, deep links, privacy controls, attribution [assumption]. |

### Sensitivity: does the ranking survive bad estimates?

- **The picker stays on top across a very wide range of effort.** Its RICE would only drop to social's 900 if it took about **121 person-weeks**, which is 40× my estimate and more than twice the squad's whole quarter.
- **What you'd have to believe for social sharing to win:** reach covers *all* new users (91k), impact is top-tier (3), confidence is 50%, *and* it costs no more than the picker (~3 pw). That gives 45,500. Each of those beliefs contradicts something in the brief: 2/12 interviews, sharing needing activated users, and the realistic build size.
- **Dark mode outscores social sharing**, but only because it's cheap. Neither has evidence tying it to retention. See the override below.

### Override

- **Dark mode goes below the cut line even though it scores above social.** Its RICE is driven by low effort, not by any link to the goal. A cheap item that moves nothing is still a distraction for a 4-person squad.
- **Social sharing becomes a time-boxed test (Next), not a full build.** That respects the CEO's hypothesis and the competitive pressure without spending most of the quarter on a 30%-confidence bet.

---

## 2. Capacity Check

- Squad: 4 people for the quarter [input], about 52 person-weeks gross, **~40 usable** after on-call, meetings and QA [assumption].
- Committed (Now): picker (3 pw) plus instrumentation and an A/B test (~2 pw) [assumption]. That leaves about 35 pw for the Next items once their size is confirmed.

---

## 3. Now / Next / Later Roadmap

```markdown
## Now (committed, in progress)
- Reminder time picker in onboarding (ask "when do you want to do this?" instead of silently
  defaulting to 9:00 AM; one-tap edit from the reminder notification), shipped as an A/B test
  — outcome: Day-7 activation 31% → 35% for the treatment cohort [target is an assumption];
    "reminders" support tickets down from the Q3 baseline of 140 [input baseline]
  — owner: Activation squad PM [name needed]
- Data pull: Day-7 activation and Day-30 retention for users who kept the 9:00 AM default vs.
  users who changed it (correlational, read with care)
  — outcome: raise or lower picker confidence before launch; size the effect
  — owner: Activation squad analyst / eng lead [name needed]

## Next (shaped, not started)
- First-habit guidance (suggest a small, specific starter habit; warn against overly ambitious
  first habits)
  — outcome: Day-7 activation lift on top of the picker; addresses the "bad first habit"
    half of the 9/12 interview stories
  — owner: Activation squad designer [name needed]
- Social sharing test: fake-door "invite an accountability buddy" entry point, or a minimal
  share card for activated users, 2–3 pw time-box [assumption]
  — outcome: share/invite tap rate among activated users; Day-30 retention of users who
    invite someone vs. matched users who don't
  — owner: Activation squad PM [name needed], CEO as sponsor

## Later (problems we believe matter, not yet shaped)
- Social accountability features (buddies, shared streaks). Only if the Next test clears a
  pre-agreed bar.
  — outcome: Day-30 retention among socially connected users
  — owner: to be assigned if promoted
- Smarter reminder timing (reschedule based on when users actually complete habits)
  — outcome: habit completion rate in weeks 2–4
  — owner: to be assigned if promoted

## Not doing (and why)
- Dark mode: no evidence linking it to activation or retention. Revisit if it shows up in
  churn interviews or as a top support request.
- Full social sharing build this quarter: 30% confidence and ~12 pw [assumption] against
  a 2/12 interview signal. We test it first instead of betting most of the quarter on it.
```

**Cut line:** everything in "Later" and "Not doing" is below it this quarter. That covers dark mode, a full social build and smarter reminder timing.

---

## 4. Trade-off Notes

### Reminder time picker over social sharing

```markdown
We are prioritizing the reminder time picker over social sharing because the strongest churn
signal we have (9 of 12 churned-user interviews, 140 "reminders" tickets, 58% of users stuck
on the 9:00 AM default) points to reminders firing at the wrong time in week one. Week one is
where activation (31%) and Day-30 retention (22%) are lost.

What we give up: about one quarter's delay on a full social feature. If sharing turns out to
be a real retention driver, we lose its effect for that quarter. Competitors keep a visible
feature we lack, which may matter in app-store positioning and press.

What would change our mind:
- The default-vs-changed data pull shows no activation gap between 9:00 AM keepers and
  changers (that would cut picker confidence sharply).
- The picker A/B test shows <1 pt activation lift after two weekly cohorts.
- The social test shows high invite rates among activated users and a clear Day-30 gap for
  users who invite someone.
- A larger churn interview round (n≥30) where friends or sharing comes up in more than ~25%
  of stories.
```

### Social test before dark mode, even though dark mode scores higher

```markdown
We are prioritizing a time-boxed social sharing test over dark mode because the test can
produce evidence about the retention goal and dark mode cannot, even though dark mode's RICE
score is slightly higher (1,138 vs. 900).

What we give up: a quality-of-life feature some users may want.

What would change our mind: dark mode showing up in churn interviews, app-store reviews, or
as a top support ticket category.
```

---

## 5. Open Questions

1. **Effort estimates are all mine** [assumption]. Engineering needs to size all three. The picker's lead is robust to estimation error, but the size of the social test is not.
2. **How do the 9 interview stories split between "wrong time" and "bad first habit"?** The answer decides how much of the problem the picker fixes on its own versus first-habit guidance.
3. **What share of all Q3 support tickets are the 140 "reminders" tickets, and what do they say?** Is it wrong time, too many reminders, or reminders not firing at all? A delivery bug would call for a different fix.
4. **Who are the named owners?** Every roadmap item has a role placeholder that needs a person.
5. **Which competitors, and what does their sharing actually do?** A competitive brief would show whether this is about parity or about retention.
6. **Is the goal only new-user retention, or existing users too?** Reach above counts new users only.

---

## Assumptions I Made

- A quarter is ~91 days, so reach is ~91,000 new users.
- The squad has ~40 usable person-weeks out of 52 gross.
- Effort estimates: picker 3 pw, dark mode 4 pw, basic social sharing 12 pw, social test 2–3 pw, instrumentation ~2 pw.
- Every new user passes through onboarding, so the picker reaches all of them.
- About 40% of new users would get far enough to have something worth sharing.
- Impact scores (picker 2, social 1, dark mode 0.25) and confidence levels (60% / 30% / 20%) are my judgment from the evidence in the brief.
- The picker fixes the "wrong time" part of the interview stories but not the "bad first habit" part.
- The 35% Day-7 activation target is illustrative. It needs agreement with the CEO and the squad.
- Day-7 activation is a valid leading indicator for Day-30 retention at Stride. This has not been verified from the data.
- The "reminders" tickets reflect timing problems rather than delivery bugs.

*Next step: hand off to the PM Stakeholder Communicator to prepare the CEO conversation, opening with the "what you'd have to believe for social sharing to win" framing.*