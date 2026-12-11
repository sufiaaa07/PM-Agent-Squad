# Stride: Activation & Retention Prioritization (Q-next)

**Prepared by:** Sam, PM Prioritization Strategist
**Goal:** Raise new-user Day-30 retention, currently 22% [input]. The lever we'll use is Day-7 activation (a habit completed on 3 or more days in week one), currently 31% [input]. I treat activation as the leading indicator for D30 [assumption].

---

## 1. Input check

| Required | Status |
|---|---|
| ≥2 initiatives | ✅ Three: dark mode, reminder time picker, social sharing [input] |
| Basis for reach | ✅ ~1,000 new users/day [input] gives ~91,000 per quarter |
| Basis for impact | ✅ 12 churn interviews, 140 reminder tickets, 58% keep the default reminder [input] |
| Basis for effort | ⚠️ **No per-initiative estimates were given.** Squad capacity is known (4 people [input]). I estimated effort myself and tested whether the ranking holds if I'm wrong (§3). It holds. |
| Goal | ✅ Retention [input], implied by the CEO's statement |

The effort gap is real, but it doesn't change the result: in the worst-case check, the top-ranked item still scores 2.5× the best-case alternative. So I'm going ahead and listing effort under Open questions.

---

## 2. RICE Scoring Table

RICE = Reach × Impact × Confidence ÷ Effort. Reach counts new users per quarter, because activation is the problem.

| Initiative | Reach (users/qtr) | Impact (0.25–3) | Confidence (%) | Effort (person-weeks) | RICE | Source of inputs |
|---|---|---|---|---|---|---|
| **Reminder time picker** (in onboarding) | 91,000 | 2 | 70% | 4 | **31,850** | Reach: every new user goes through onboarding [input × assumption]. Impact: 9 of 12 churned users told a "wrong time" or "bad first habit" story; 58% never change the 9:00 AM default; 140 Q3 tickets tagged "reminders" [input]. Confidence is capped at 70% because the 9 of 12 mixes two problems and the picker only fixes one, and n=12 is small [assumption]. Effort [assumption]. |
| **Social sharing** | 28,000 | 1 | 30% | 12 | **700** | Reach: only activated users (31% of 91k [input]) have a streak worth sharing [assumption]. Impact: 2 of 12 interviews mentioned friends or sharing [input]. "Competitors have it" [input] is a parity argument, not retention evidence. That leaves no direct evidence, so confidence stays well under 50%. Effort: share flows, privacy, possibly a friend graph [assumption]. |
| **Dark mode** | 91,000 | 0.25 | 20% | 6 | **758** | Reach: visible to everyone [assumption]. Impact: nothing in the input links it to churn (0 of 12 interviews, no tickets cited) [input]. Effort: theming across the whole app [assumption]. |

**Flagged guesses:** every effort figure; social's reach; all three confidence values; impact scores are my reading of the interviews.

---

## 3. Sensitivity: what you'd have to believe for social sharing to win

- **Give social its best case:** reach every new user (91,000), impact 1, confidence 30%, effort cut to 4 pw. It scores **6,825**.
- **Give the picker its worst case:** effort 4× my estimate (16 pw), confidence 50%. It scores **11,375**.
- The picker still wins. For social to overtake my base-case picker score (31,850), you'd need to believe all of these:
  1. it reaches every new user, **and**
  2. it costs ≤4 person-weeks, **and**
  3. Impact × Confidence ≥ 1.4 (for example, impact 2 at 70% confidence). That would take evidence as strong as the 9-of-12 reminder signal. Today it's 2 of 12.

There's also a sequencing argument: 69% of new users never activate [input]. Sharing amplifies habits that already work, and most new users don't have one yet. Fix activation first, then sharing has something to amplify.

---

## 4. Now / Next / Later Roadmap

Squad capacity: 4 people × ~12 weeks = 48 pw raw, roughly 36 pw usable after support, rituals and slippage [assumption].

```markdown
## Now (committed, in progress)
- Reminder time picker in onboarding (replace the silent 9:00 AM default with an explicit choice; A/B tested)
  — outcome: D7 activation 31% → 34%+ in the test cohort; share of users on the default time drops below 20%
  — owner: Activation squad PM [assumption: name TBD]
- Reminder ticket triage (classify the 140 Q3 "reminders" tickets: wrong time vs. not firing vs. other)
  — outcome: a ranked list of reminder failure modes within 2 weeks; confirms or redirects the picker's scope
  — owner: Activation squad engineer + Support lead [assumption: names TBD]
- Split the "bad first habit" vs. "wrong time" signal (re-code the 9 interviews; run 6–8 more with churned users)
  — outcome: know which share of early churn each problem drives, before shaping Next
  — owner: Activation squad designer/researcher [assumption: name TBD]

## Next (shaped, not started)
- First-habit setup guidance (help new users pick a small, achievable first habit), shaped from the Now research
  — outcome: D7 activation +3 pts on top of the picker's gain
  — owner: Activation squad PM [assumption]
- Share-a-streak smoke test (one share card or fake-door button for activated users, ≤1 pw)
  — outcome: evidence on whether sharing correlates with D30 retention among users who share; decides whether social earns a real slot
  — owner: Activation squad PM, reviewed with the CEO [assumption]

## Later (problems we believe matter, not yet shaped)
- Social / accountability features (full build), only if the smoke test shows a retention link
  — outcome: D30 retention among sharers vs. matched non-sharers
  — owner: Growth / product lead [assumption]

## Not doing (and why)
- Social sharing, full build, this quarter: RICE 700 vs. 31,850. 2 of 12 churn interviews; no retention evidence; amplifies a habit loop most new users never reach.
- Dark mode: RICE 758. No link to churn in any input. Good hygiene, wrong quarter for an activation squad.
```

### Cut line

**Above the line:** reminder time picker, reminder ticket triage, first-habit research. That's about 10–14 pw of the ~36 usable [assumption], which leaves slack for iterating on the picker test and for first-habit guidance if the research finishes early.
**Below the line:** social sharing (full build), dark mode.

**Confidence:** Medium. The ranking rests on real evidence (9 of 12 interviews, 58% on the default, 140 tickets) and holds under a 4× effort error. But the 9 of 12 mixes two problems, n=12 is small, and every effort figure is an `[assumption]`. It would move to High if the ticket triage shows most reminder complaints are about timing, and to Low if they turn out to be delivery bugs (reminders not firing).

---

## 5. Trade-off Notes

### A. Reminder time picker over social sharing

```markdown
We are prioritizing the reminder time picker over social sharing because our own churned users point at
"wrong time / bad first habit" 9 to 2 over friends and sharing, 58% of new users never leave the 9:00 AM default,
and activation (31%) is the bottleneck sharing can't fix.
What we give up: parity with competitors on sharing for at least a quarter; any viral or referral upside
from activated users in that window (unquantified: we have no data on it).
What would change our mind: the share-a-streak smoke test shows sharers retain materially better than
matched non-sharers, or the picker A/B moves D7 activation by less than 1 pt.
**Confidence:** Medium. Direct user evidence supports it, but the interview sample is small and effort is estimated. A flat picker test result would reopen the call.
```

### B. Dark mode below the cut line

```markdown
We are prioritizing activation work over dark mode because nothing in our churn data mentions it, and
the squad's only goal is activation and retention.
What we give up: a commonly requested polish feature; possible app-store or review sentiment gains.
What would change our mind: tickets or interviews tying dark mode to churn or abandonment, or it turning out
to be under 1 pw because of an existing theming system.
**Confidence:** Medium. The absence of evidence is clear in the input, but we haven't checked feature-request volume outside these sources.
```

### C. Responding to the CEO's ask

```markdown
We are not ignoring "we need social sharing." We are turning it into a ≤1 pw test in Next instead of a
~12 pw build in Now, because "competitors have it" tells us about their roadmap, not about why our users leave.
What we give up: speed to market if sharing turns out to matter.
What would change our mind: the smoke test result, or competitor retention data showing sharing users retain better.
**Confidence:** Medium. The case against building it now is strong, but we have no direct data on sharing in our product, so the test matters.
```

---

## 6. Open questions

1. **Effort estimates:** can engineering size the picker, social sharing and dark mode? This would firm up §2, though §3 shows the ranking holds.
2. **What do the 140 reminder tickets actually say?** If they're mostly delivery bugs (reminders not firing), Now should be a reliability fix, not a picker.
3. **How do the 9 interview stories split** between "wrong time" and "bad first habit"? This decides how much the picker alone can deliver.
4. **Do the 58% who keep 9:00 AM activate at a lower rate** than users who change it? This can be pulled from existing data now, at almost no cost, and is the cheapest way to raise confidence.
5. **How strongly does D7 activation predict D30 retention** in Stride's data? The whole plan depends on that link.
6. **Owner names** for each roadmap item.
7. **Is there a D30 benchmark** behind "our retention is bad"? A target would make the outcome metrics firmer.

---

## Assumptions I made

- D7 activation is the leading indicator of D30 retention. Not verified in the input.
- A quarter is ~91 days, so reach is ~91,000 new users per quarter.
- The time picker lives in onboarding and reaches every new user.
- Social sharing's realistic reach is limited to activated users (~31% of new users).
- All effort figures: picker 4 pw, social 12 pw, dark mode 6 pw.
- Usable squad capacity is ~36 of 48 raw person-weeks.
- All three confidence percentages and impact scores are my judgment calls on the evidence given.
- Outcome targets (31% → 34%+ D7; default-time share below 20%; +3 pts from first-habit guidance) are proposed hypotheses, not commitments.
- Owners are listed as roles because no names were provided.
- The CEO's statement is treated as a stakeholder input to weigh, not a decision already made.
