# 🔁 Post-Launch: Guided First Habit

*Produced by the PM Post-Launch Lead. Fictional data.*

**Where we are:** the 14-day experiment has ended and the flow is going out to all new users, with a 10% holdout for 30 days `[input]`. This covers the 2-week checkpoint.

## Metrics Readout

**Checkpoint:** 2 weeks (end of experiment)
**Decision rule (set before launch, in the [metrics plan](04-metrics-and-experiment.md)):** "Ship if activation +≥3 pts with CI excluding zero and guardrails hold. Iterate if +0–3 pts. Kill if negative or a guardrail is breached."

**Guardrails**

| Guardrail | Limit | Actual | Status |
|---|---|---|---|
| Sign-up → home conversion | No drop > 2 pts | −0.8 pts `[input]` | Held |
| Notification opt-out | No rise > 1 pt | +0.4 pts `[input]` | Held |
| Support tickets tagged "onboarding" | No limit set | 12 → 19 a week `[input]` | Watch (see below) |

**Primary metric:** Day-7 activation went from 31.2% (control, n = 2,150) to 34.6% (guided, n = 2,160) `[input]`. That's **+3.4 pts, 95% CI +0.6 to +6.2**.

**Verdict: double down (ship to all new users).** The rule says ship: +3.4 is above +3, the interval excludes zero, and both guardrails held.

**Confidence:** High. It's a measured result against a rule set before launch, and the 10% holdout is still running. The rise in onboarding tickets is the one thing that could change it: if they show people are confused, we iterate on the flow before going further.

Said plainly: we **missed the PRD target** of 35% by 0.4 pts. The decision rule is met, the target isn't. Both are true, and the leadership update should say both.

Setup completion was 88% against a target of ≥ 85% `[input]`.

**Next checkpoint:** 6 weeks. Day-30 retention, guided users vs the 10% holdout. That's the number the CEO actually cares about.

## Docs Gap List

| Doc | What's wrong now | Fix | Owner | Done? |
|---|---|---|---|---|
| Help article "Getting started" | Screenshot shows the old blank habit list | Replace with the 3-step flow | Support lead | [ ] |
| Help article "Changing your reminder time" | Was on the launch checklist, still not published | Publish, link from the reminder macro | Support lead | [ ] |
| Support macro "I skipped setup, where are my reminders?" | Drafted, not live. Most of the new tickets are this question `[input]` | Make it live today | Support lead | [ ] |
| In-app FAQ | Still says "Reminders default to 9:00 AM" | New users now choose. Remove the line | PM | [ ] |
| App Store screenshots | Show the old onboarding | Update with the next release | Design | [ ] |
| Analytics dictionary | Missing `onboarding_step_viewed`, `reminder_time_set`, `onboarding_skipped` | Add definitions from the metrics plan | Analyst | [ ] |
| [Launch plan](07-launch-plan.md) proof point | Placeholder says "1.4× more often". Real result is 34.6% vs 31.2%, about 1.1× | Replace before the blog post goes out | PM | [ ] |

## Release Notes

**Changelog and App Store "What's new"**

```markdown
**A better start for new habits**
What's new: When you create a Stride account, we now help you pick one small,
specific habit and a reminder time that fits your day.
Why: A lot of you told us your first habit was too big, or your reminder
arrived at the worst moment. That's a hard way to start.
Who gets it: New accounts. Rolling out over the next few weeks.
Where to find it: Right after sign-up. Already on Stride? You can change your
reminder time any time in Settings → Reminders.
```

## Close-the-Loop Notes

| Group | What they asked for | What they got | How many | Channel | Send when |
|---|---|---|---|---|---|
| Reminder ticket raisers (existing users) | "Stop pinging me at 9" | Partly. The new flow is for new accounts only; they can change their time in Settings | 140 tickets `[input]` | Reply on the ticket | Now (Settings already works for them) |
| Churned users we interviewed | Nothing directly. Their stories shaped the change | A thank-you and what changed | 12 `[input]` | Email | Now |
| Social sharing requesters | Share habits with friends | **Something different.** No sharing this quarter | 37 votes on the request board `[input]` | Email | Now |

**Reminder ticket raisers**

```markdown
Hi [first name],
A while back you told us Stride was reminding you at a time that didn't work
for you. You weren't the only one, and it changed what we built: new accounts
now pick their own reminder time during setup.
That new setup is only for new accounts, so here's the quick fix for yours:
Settings → Reminders → pick a time. It takes ten seconds.
Did that sort it? Just reply to this message.
```

**Social sharing requesters**

```markdown
Hi [first name],
You asked us for a way to share your habits with friends. I want to be straight
with you: we haven't built it, and it isn't coming this quarter.
Here's why. When we looked at why people stop using Stride, almost all of them
quit in week one because their first habit didn't fit their day. So we fixed
that first. We also tested how many new users would tap a "share" button,
and it was fewer than we needed to justify building it now.
Your vote is still counted and we'll look again in Q2. If sharing matters to you
for a specific reason, reply and tell me. That's the evidence that changes our mind.
```

**Not sent:** no note to the 10% holdout or anyone who hasn't got the flow yet. Nobody gets an "it's live" message for something they can't use.

## What We Learned

- **Surprised us:** 46% of new users picked "evening" `[input]`. The old 9 AM default was wrong for almost half of them.
- **Was wrong about:** we expected +4 pts (the MDE). We got +3.4. The effect is real but smaller than we planned for, which is why the PRD target was missed.
- **Was wrong about:** we assumed skipping setup was harmless. Most of the new onboarding tickets come from people who skipped and then got no reminder at all `[input]`.
- **Fake door:** 3.1% of new users tapped "share" in week one `[input]`. The bar was 8%. Social sharing stays in Later.
- **New questions for discovery:**
  1. Should people who skip setup get an evening reminder by default?
  2. Do existing users with the 9 AM default need a one-time "pick a better time" prompt?

Hand-offs: this readout goes to the **PM Stakeholder Communicator** for the CEO update. The two discovery questions go to the **PM Discovery Researcher**.

## Open questions

| Question | Owner | Due |
|---|---|---|
| Who can send the ticket replies in bulk without losing the personal tone? | Support lead | This week |
| Do we want the 6-week readout before or after the Q2 planning meeting? | PM | Before planning |

## Assumptions I made

- [assumption] The 37 votes on the request board are all from different people. We should de-duplicate before sending.
- [assumption] The rise in onboarding tickets is from the new flow and not from a seasonal spike. Compare with the same weeks last year.
- [assumption] Replying on the original ticket reaches people better than a fresh email.
