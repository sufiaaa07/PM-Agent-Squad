# Stride: Guided First Habit, post-launch pack (2 weeks after merge)

**Summary.** The pre-agreed rule says **ship**, and both guardrails held. The result is weaker than it looks, though. The confidence interval runs from +0.6 to +6.2 pts, so the true lift could be below 3 pts. Guided also landed at 34.6%, just under the PRD's 35% target. Onboarding tickets rose from 12 to 19 a week, and the cause is a gap in the flow: users who skip setup get no reminders. Three things come before any customer note: put the support macro live, fix the help content, and remove the "1.4×" claim. Most of the people who asked for this don't get it, so most of the close-the-loop notes are on hold.

---

## 1. Metrics Readout

```markdown
Checkpoint: 2 weeks (end of 14-day 50/50 experiment) [input]
Decision rule (set before launch): "Ship if Day-7 activation +≥3 pts with CI excluding zero
and guardrails hold. Iterate if +0–3 pts. Kill if negative or a guardrail is breached." [input]

Guardrails
- Sign-up → home conversion: limit no drop > 2 pts → actual −0.8 pts → HELD [input]
- Notification opt-out: limit no rise > 1 pt → actual +0.4 pts → HELD [input]
  (No CIs were supplied for either guardrail, so "held" is on point estimates only.)

Primary metric: Day-7 activation
- Control 31.2% (n = 2,150) → Guided 34.6% (n = 2,160) [input]
- Change: +3.4 pts absolute (+10.9% relative, 1.11×)
- 95% CI on the difference: +0.6 to +6.2 pts (normal approximation, my calculation) [assumption: unclustered, one row per user]
- Rule test: point estimate ≥ +3 pts ✅ · CI excludes zero ✅ · guardrails held ✅

Secondary / context
- Setup completion: 88% vs target ≥ 85% → met [input]
- PRD target 35% Day-7 activation → guided reached 34.6%, missed by 0.4 pts [input].
  The decision rule doesn't use the PRD target, so this doesn't change the verdict. I'm reporting it so the miss isn't hidden.
- Onboarding-tagged tickets: 12 → 19 / week (+58%), mostly "I skipped setup and get no reminders" [input].
  This isn't a formal guardrail, but it is a real cost.

Verdict: SHIP. Continue the rollout to all new accounts and keep the 10% holdout for 30 days.
The pre-agreed rule's three conditions are all met.
Ship with two conditions attached (these are product fixes, not changes to the rule):
  1. Support macro live this week.
  2. Skipped-setup users get a default reminder or a one-time prompt to set one (iterate item, see §5).
```

**Confidence:** Medium. The rule is met on the agreed terms, but the CI's lower bound (+0.6) sits in the "iterate" band, and the guardrails have no intervals. The 30-day holdout would change this call if it shows a lift under 3 pts or a guardrail moving toward its limit.

```markdown
Next checkpoint: Day 30 of rollout, the holdout readout [date TBD, see Open questions]
What we'll look at:
- Day-7 and Day-30 activation, rollout vs 10% holdout (does +3.4 hold at scale and does it persist?)
- Both guardrails, with CIs this time
- Day-7 activation split by completed setup vs skipped setup
- Onboarding ticket volume after the macro is live (target: back toward 12 / week)
- Reminder opt-out by chosen time slot (does evening hold up?)
```

---

## 2. Docs Gap List

Ordered by urgency. Items 1 and 2 are causing tickets right now.

| # | Doc | What's wrong now | Fix | Owner | Done? |
|---|---|---|---|---|---|
| 1 | **Support macro: "skipped setup, no reminders"** | Drafted but not live [input], while tickets run at 19 a week [input] | Publish today. It should tell the user exactly where to turn reminders on and set a time. | Support lead | [ ] |
| 2 | **Help: "Changing your reminder time"** | Was on the launch checklist [input], but nothing confirms it was updated [assumption]. It probably doesn't cover new users who picked a time in setup or who skipped setup. | Add three paths: (a) you chose a time in setup and want to change it, (b) you skipped setup and get no reminders, (c) existing accounts (unchanged). | Docs / PM | [ ] |
| 3 | **In-app FAQ** | No entry for "I skipped setup and don't get reminders" [assumption, based on the ticket theme] | Add the Q&A and link to article #2 | PM + content design | [ ] |
| 4 | **Help: "Getting started"** | Probably still describes the pre-launch first run with no guided setup [assumption] | Describe the 3 steps (pick a small habit → pick a reminder time → done), say that setup is skippable, and explain how to come back to it. Add a line saying some new accounts may see a different first screen for now, because of the 10% holdout. | Docs | [ ] |
| 5 | **Launch plan: proof point "1.4× more often"** | It was a placeholder [input], and the measured result is 1.11× (34.6 vs 31.2) on a different claim. We measured Day-7 activation, not "how often". | Remove it everywhere. Don't use any public number until the 30-day holdout confirms one. If an internal line is needed: "+3.4 pts Day-7 activation in a 14-day test (95% CI +0.6 to +6.2)." | PM | [ ] |
| 6 | **App Store screenshots** | Don't show the new setup flow [assumption] | Wait for the Day-30 readout. 10% of new installs won't see the flow until the holdout ends, and the verdict could still change. Prepare the assets now. | Marketing | [ ] (Day 30) |
| 7 | **Internal runbook / support onboarding notes** | Support needs to know that existing users don't get this, and which new accounts are in the holdout [assumption: there's no runbook entry yet] | Add a short internal note covering who sees the flow, how to check holdout status, and the macro link | Support ops | [ ] |

Targets: items 1 to 5 done by the end of week 1 and confirmed by week 2. Item 6 waits for the Day-30 readout.

---

## 3. Release Notes

Public note. It names no customers and uses no numbers.

```markdown
**A quicker way to start your first habit**
What's new: When you create a new account, Stride now walks you through three short steps:
pick one small habit and choose when you'd like a reminder.
Why: Starting is the hardest part, and it's easier when the first habit is small and the
reminder comes at a time that suits you, not ours.
Who gets it: New accounts, rolling out now. Existing accounts aren't changing.
Where to find it: It appears right after sign-up. If you skipped it, go to
[Settings → Reminders] to turn reminders on and pick a time.
```

Notes for whoever publishes this:
- Don't write "everyone who signs up" until the holdout ends. 10% of new accounts won't see the flow for 30 days [input].
- "[Settings → Reminders]" is a placeholder. Confirm the real path first [assumption].

---

## 4. Close-the-Loop Notes

| Group | What they asked for | What they got | How many | Channel | Send when |
|---|---|---|---|---|---|
| **A. Reminder-ticket users (existing accounts)** | "Stop pinging me at 9" [input], meaning control over reminder timing | **Nothing from this launch.** The new flow is for new accounts only [input]. | 140 tickets [input]. Unique people unknown. | Ticket reply | **HOLD.** Send only if existing users can already change their reminder time (see note). Otherwise, not now. |
| **B. Churned users we interviewed** | **Unknown.** The brief doesn't say what they asked for. | Unknown. If they come back on an existing account they won't see the flow, and on a new account there's a 10% chance they're in the holdout. | 12 [input] | Personal email from the interviewer | **HOLD** until their asks are mapped, and only to people who will actually see the flow |
| **C. Social sharing voters** | Social sharing [input] | **Not built.** A fake-door test got 3.1% taps against an 8% bar [input]. | 37 votes [input] | Feature-request board reply plus email to voters | **Now.** No feature access is involved, so nothing to wait for. |

### Note A: reminder-ticket users

Two versions. Use only the one that's true, and only after checking.

**A1: existing users can already change their reminder time in Settings** [assumption to verify]

```markdown
Hi [first name],
A while back you told us the 9 o'clock reminder wasn't working for you. We should have
said this sooner: you can change it in [Settings → Reminders] to whatever time suits you.
We also learned a lot from notes like yours. New Stride accounts now choose their own
reminder time during setup, and almost half pick the evening.
Did changing the time fix it, or is something else about reminders still getting in the way?
```

**A2: existing users can't change it.** Don't send yet. There's no honest "it's live" message available, and we can't promise one (Rule 5). If a reply is needed at all:

```markdown
Hi [first name],
You told us the 9 o'clock reminder wasn't working for you. We haven't fixed that for
existing accounts yet, and I don't want to give you a date we can't keep. Your note
did change how new accounts set up reminders, and it's on our list for existing ones.
What time would actually work for you?
```

The A2 wording "on our list" is only accurate if the work is in the backlog. Confirm that before sending, or cut the phrase.

### Note B: churned interviewees

There's no draft yet. I don't know what these 12 people asked for, and Rule 4 means I can't write "you asked for X, we built Y" without it. Next step: the interviewer pulls each person's stated ask from the interview notes, and we only write to the ones this launch actually helps.

### Note C: social sharing voters

```markdown
Hi [first name],
You voted for being able to share your habits with friends. Thank you, and here's an
honest update. We tried a simple version of a "share" button with new users to see how
many would use it, and far fewer did than we needed to justify building it properly. So
we're not building social sharing right now. That isn't a promise for later either. If
something changes, we'll tell you.
One question: who would you have shared with, and what would you have wanted them to see?
```

Note C doesn't quote the 3.1% or the 8%. The internal threshold doesn't need to be public, and "far fewer than we needed" is accurate.

---

## 5. What We Learned

```markdown
Surprised us:
- 46% of new users picked an "evening" reminder [input]. If the old default was 9 am
  [assumption, inferred from "stop pinging me at 9"], our default suited about half
  our users at most.
- The skip path is a trap. Setup completion was high (88%) [input], but the 12% who skip
  get no reminders, and they now drive most onboarding tickets [input]. A skippable step
  shouldn't switch off the core loop.
- 37 votes for social sharing turned into 3.1% taps against an 8% bar [input].
  Board votes overstated demand.

Was wrong about:
- "1.4× more often" (placeholder) → measured 1.11× on Day-7 activation, a different
  metric. The proof point was written before the evidence existed.
- PRD target of 35% → reached 34.6%. Close, but it was not met.
- [assumption] We probably assumed reminders would carry over to users who skipped
  setup → they didn't.

New questions for discovery (→ PM Discovery Researcher):
1. Do users who skip setup activate at a lower rate than control? If so, how much of
   the lift is lost to the skip path?
2. Would a default evening reminder, or reminder time inferred from when people use
   the app, match the lift for users who skip setup?
3. Do existing users need the same "pick your time" moment? The 140 Q3 tickets say yes.
   What's the cheapest way to offer it?
4. What did the 12 churned users actually ask for, and does anything in this launch
   address it?
5. Why do people vote for social sharing but not tap it? Is the need for accountability
   or for showing off, and does a different form fit either one?
```

**Iterate items for the backlog.** These come from the evidence above. They are not roadmap commitments.
- When a user skips setup, give them a default reminder or a single follow-up prompt.
- Look at an evening default for new accounts.
- Give existing users a reminder-time picker, after checking whether one already exists.

---

## 6. Hand-offs

- **PM Stakeholder Communicator:** the §1 readout. Lead with the guardrails, then the verdict and its Medium confidence, the 0.4-pt PRD miss, and the ticket rise. Make sure "1.4×" doesn't reach any deck.
- **PM Discovery Researcher:** §5 plus the 12 interview transcripts, mapped to their stated asks.
- **Support lead:** the macro goes live today (Docs Gap #1).

---

## Open questions

1. Can existing users change their reminder time in Settings today? This decides which Note A to send, or whether to send none.
2. What did the 12 churned users ask for, and did any of them come back on a new account?
3. Was "Changing your reminder time" actually updated as the launch checklist said?
4. Do we have CIs on the two guardrails? Both held on point estimates only.
5. Did every user in the 14-day experiment get a full 7-day window before Day-7 activation was read? If not, n or the rate may be off.
6. What date does the 30-day holdout end? That date is the next checkpoint.
7. How many unique people are behind the 140 reminder tickets?
8. What was the old default reminder time? (I've assumed 9 am.)

## Assumptions I made

- The CI uses a normal approximation on independent users. No clustering or repeat sign-ups were accounted for.
- Day-7 activation for both arms only counts users whose 7-day window had closed.
- The old default reminder time was 9 am, inferred from "stop pinging me at 9".
- "Getting started", the in-app FAQ and the App Store screenshots still show the pre-launch experience. I couldn't read them; this is based on the brief.
- "Changing your reminder time" may not have been updated, even though it was on the checklist.
- The settings path "[Settings → Reminders]" is a placeholder.
- The skip-path issue is a design gap and not a bug. Either way, it needs a fix.
- The fake door didn't promise a future feature to the users who tapped it. If it did, those users need their own note.
