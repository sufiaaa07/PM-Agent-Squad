# Pre-Mortem: Social sharing as Stride's retention fix
**Premise:** It is 2027-05-29. Stride shipped social sharing to fix retention, and it failed. Day-30 retention is still about 22%. Why?

**What's strong here:** The team already has better evidence than most. It has a clear activation definition (≥3 habit days in week one) [input], a measured baseline (D30 22%, D7 activation 31%) [input], churn interviews [input], tagged support tickets [input] and a named squad [input]. The data is good enough to make a decision. The problem is that the proposal doesn't match it.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | **Sharing doesn't fix what churned users told us is wrong.** 9 of 12 churned users described a "bad first habit" or "wrong time" story. Only 2 mentioned friends or sharing [input]. 140 Q3 tickets are tagged "reminders" [input]. Every signal we have points at the first-week setup, not at social features. | Value | High | High | Point the quarter at the 9/12 problem: a reminder time picker in onboarding plus first-habit guidance. Before building anything social, run a fake-door "Invite a friend" entry point for 2 weeks and measure tap-through [assumption: cheap to build, about 2–3 days]. | Activation squad PM |
| 2 | **Error** | **Sharing sits downstream of activation, and 69% of new users never activate** [input: 31% activation]. A user who misses their habit on day 2 because the 9:00 AM reminder fired at the wrong time has nothing to share. So the feature can only reach the users we are already keeping. | Value | High | High | Segment the current cohort: what share of D30 churners ever reached a streak or milestone worth sharing? If most churn happens before day 3, sharing can't move D30 by much. Run the query before any commitment. | Data / analytics |
| 3 | **Warning** | **The default 9:00 AM reminder may be quietly causing churn.** 58% of new users keep it [input]. That could be satisfaction or inertia. If it's inertia, a large share of users get nudged at a time that doesn't fit their routine [assumption]. | Usability | Medium–High | High | 1) Compare D7 activation for users who kept 9:00 AM vs. users who changed it. This is correlation only, but it is quick. 2) A/B test an onboarding step that asks "When do you want to do this?" against the current default. At about 1,000 users/day split 50/50, a 3-point change in D7 activation (31% → 34%) is detectable in about 8 days of enrollment plus 7 days of follow-up [assumption: 80% power, α = 0.05, about 3,800 per arm]. | Activation squad (eng + design) |
| 4 | **Warning** | **The squad can't build social properly in one quarter.** Doing sharing well takes share cards, deep links, attribution, privacy controls, abuse/report handling and app-store review of user-generated content. Four people [input] would spend the quarter on it and have nothing left for the reminder fix. | Feasibility | High | Medium | If leadership still wants social, cut it to the smallest useful version (a static share card for a streak milestone, no feed or follows) and limit it to 3 weeks. The rest of the quarter goes to #1 and #3. Write the trade-off down so it is a visible decision. | Eng lead + PM |
| 5 | **Warning** | **Sharing exposes sensitive habits.** Habit data is often personal (sobriety, medication, therapy, weight) [assumption]. A share prompt that defaults on, or a share card that names the habit, could out users or feel manipulative. That damages trust and creates privacy and legal exposure. | Ethics | Medium | High | Make sharing opt-in for each share, with habits private by default. Share cards show the streak count, not the habit name, unless the user edits it in. Get legal/privacy review before build. Ban streak-shame or "your friends will see you quit" prompts. | PM + Legal |
| 6 | **Warning** | **The success metric isn't agreed, so the argument comes back.** If the squad ships the time picker, D30 moves only 1–2 points, and nobody agreed upfront what "worked" means, the competitor-parity case for social returns next quarter. | Viability | Medium | Medium | Before build, agree with the CEO on a primary metric (D7 activation), a guardrail (D30), a target size and a decision rule. For example: "If activation is up ≥3 points, keep investing in onboarding. If not, revisit social with fake-door data." | PM + CEO |
| 7 | **Info** | **The evidence is thin in specific ways.** It comes from 12 interviews with churned users only (no retained users for contrast) [input]. We don't know what share of all tickets the 140 "reminders" tickets are [input: share not given]. Even so, the evidence agrees with itself and clearly outweighs the support for sharing. | Value | — | Low | Add 5 interviews with retained users. Pull the reminders tickets as a share of total and read 30 of them for sub-themes (wrong time, too many, not firing). This doesn't block the decision. | Research / Support |

**Dark mode** is not in the table on purpose. Nothing in the brief connects it to retention. It's a reasonable backlog item, but it doesn't belong in a quarter with an activation goal.

## Missing voices
- **Churned customer:** "I set up a habit I couldn't keep, got pinged at 9 AM when I was on the train, missed two days and felt like I'd already failed."
- **Support:** "We had 140 reminder tickets in Q3. Ask us what they actually say before you build anything. Some may be 'notification didn't fire' bugs that a time picker won't fix."
- **Legal/privacy:** "What gets shared, to whom, and is it on by default? Health-adjacent habits need care, and app stores scrutinize user-generated content."
- **Finance:** "How much does a 1-point gain in D30 or activation actually add in revenue? Without that, we can't compare a 3-week build to a full-quarter build." [assumption: no revenue model given]
- **Accessibility:** "A time picker has to work with screen readers and large text. Dark mode also matters for light-sensitive users, but that's a separate case from retention."
- **CEO:** "Competitors have social, and I don't want to fall behind." This is a legitimate positioning concern. It should be handled as a positioning decision, not passed off as a retention fix.
- **Sales:** Not applicable [assumption: Stride is a consumer app with no sales team].

## Riskiest assumption
The assumption is that social sharing will raise Day-30 retention, even though 9 of 12 churned users point at first-habit and reminder-timing problems. **Cheapest test:** a 2-week fake-door "Share your streak / Invite a friend" button, plus the cohort query in #2 to see how many churners ever reach a shareable moment.

## Verdict
**Not yet** on social sharing as the retention initiative.

To reconsider it, we need two things:
1. Fake-door tap-through and cohort data showing that a meaningful share of churners reach a shareable moment.
2. The ethics and privacy defaults in #5 agreed with Legal.

**Recommended instead:** Go with conditions on a **reminder time picker in onboarding plus first-habit guidance**, run as an A/B test against the 9:00 AM default. The conditions are:
- agree the metric and decision rule with the CEO (#6)
- read the reminders tickets first, to separate timing problems from delivery bugs (#7)
- build the picker to be accessible.

Send to the **PM Spec Writer** to scope the onboarding time-picker and first-habit spec.

## Blind spots
- No access to the current onboarding flow or designs, or to whether a time picker already exists somewhere in settings.
- No breakdown of the reminders tickets, no notification-permission opt-in rates, and no data on whether reminders are actually delivered.
- No revenue or monetization model, so I can't price a retention point.
- No data on how competitors' social features affect their retention. "Competitors have it" is not evidence that it works.
- No information on how many users currently share screenshots of their own accord.

## Open questions
- What D30 or activation target counts as success this quarter?
- Is the 9:00 AM default set per habit or per account, and can users change it during onboarding today?
- What do the 2 sharing-related interviews actually say: wanting accountability, or wanting to show off?

## Assumptions I made
- [assumption] The sample-size estimate in #3 assumes 80% power, α = 0.05, and an even split of the ~1,000 daily new users.
- [assumption] A fake-door entry point takes about 2–3 days to build.
- [assumption] Some Stride habits are sensitive (health, sobriety, mental health).
- [assumption] Users keep the 9:00 AM default partly out of inertia, not because it suits them. Test #3 checks this.
- [assumption] A full social feature (deep links, privacy, moderation) would take most of a 4-person quarter.
- [assumption] Stride is a consumer app with no sales team.
- [assumption] The 140 reminders tickets may include delivery bugs as well as timing complaints.