# Pre-Mortem: Social Sharing as Stride's Retention Fix

**Premise:** It is 29 May 2027. Stride shipped social sharing to fix retention, and the initiative failed. Why?

**What's strong:** The CEO has the right problem. Day-30 retention of 22% [input] is worth a quarter of focused work, and the team already has good evidence: a funnel metric, interviews, support tags and default-setting data. Most teams start with less. The trouble is that the evidence points somewhere other than the proposed fix.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | **The fix doesn't match the cause.** 9 of 12 churned users described a "bad first habit" or "wrong time" story. Only 2 of 12 mentioned friends or sharing [input]. 140 Q3 tickets are tagged "reminders" [input], and 58% of new users keep the default 9:00 AM reminder [input]. Users mostly leave because the first habit and its timing don't fit their day. Sharing doesn't change either one. | value | High | High | Ship a reminder-time step in onboarding first: "When will you actually do this?" plus a smart default. A/B test it against the 9 AM default, with Day-7 activation as the primary metric. At ~1,000 new users/day [input], a 3-point lift on the 31% baseline needs roughly 3,700 users per arm, which is about 8 days at a 50/50 split [assumption: standard 80% power, α=0.05]. | Activation squad PM |
| 2 | **Error** | **Sharing reaches the wrong users.** People share streaks and wins. 69% of new users don't activate in week one [input], so they have nothing to share. The feature mostly reaches users who are already retained, and the 22% Day-30 cohort stays flat. | value | High | High | Before building, check where churn happens in the funnel: what share of churned users never logged 3 days? If most churn is pre-activation, sharing can't be the main lever. Run a fake-door "Share your streak" button for activated users to measure real intent cheaply. | Data analyst |
| 3 | **Warning** | **Sharing uses up the quarter.** Real social features mean invites, friend graphs, privacy settings, notification rules, abuse reporting and app-store review. With 4 people for the quarter [input], it's likely the only thing that ships [assumption: no existing social infrastructure], and the time-picker fix slips to next quarter. | feasibility | High | Medium | Time-box it. If sharing goes ahead, limit v1 to a native OS share sheet for a streak image (days, not months). No feeds and no friend graph until a test shows retention lift. | Eng lead |
| 4 | **Warning** | **Growth gets credited as retention.** Sharing may bring installs through invites and get called a win while Day-30 retention for organic users stays at 22%. Invited users may also retain differently, which muddies the cohort data. | viability | Medium | High | Write the success metric down before launch: Day-7 activation and Day-30 retention for non-invited new users, measured against a holdout. Report invited users as a separate cohort. Day-30 results arrive about 30 days late, so plan the readout date now. | PM + Data analyst |
| 5 | **Warning** | **Privacy backlash.** Habits are often sensitive: sobriety, medication, therapy, weight, prayer [assumption]. Default-on sharing, contact upload or "your friend broke their streak" notifications would surprise users and can create shame loops. That could raise churn and cause app-store or legal trouble. | ethics | Medium | High | Make sharing opt-in for each habit, with private as the default. No contact-book upload without a clear explanation. Never notify others about a missed streak. Get a privacy and legal review before beta. | PM + Legal |

**Also noted:**
- Dark mode has no retention evidence in the brief. Treat it as a polish item, not a retention bet. *(Info)*
- A time picker alone may underperform. The 58% who keep the default suggests users don't open settings, so the timing question has to sit inside onboarding, not in a settings screen. *(Info)*
- 12 interviews is a small sample from churned users only, and self-reported reasons can be wrong. Still, a 9-to-2 split is too lopsided to ignore. *(Info)*
- 140 tickets against ~90,000 Q3 sign-ups [assumption: ~1,000/day × 90 days] is about 0.15%. Most users with a bad reminder time churn without contacting support, so tickets understate the problem. *(Info)*

## Missing voices
- **Customer (churned user):** "I set up 'run' for 9 AM because that was the default. I'm at work at 9. I missed three days and felt like I'd failed. A share button wouldn't have helped."
- **Support:** "We have 140 reminder tickets in one quarter. A share feature will bring a new wave of 'who can see my habits?' tickets."
- **Legal / privacy:** "Sharing health-related habits is a sensitive-data question. We need consent rules and a data-flow review before anything is visible to others."
- **Finance:** "One squad-quarter is the whole activation budget. What Day-30 lift would justify spending it on sharing rather than onboarding?"
- **Accessibility:** "Are reminders and the onboarding time step usable with screen readers and for shift workers whose schedules change day to day?"
- **The CEO (taken seriously):** "Competitors have it." That's a fair worry about matching competitors, but it's a different goal from retention and needs its own success metric.

## Riskiest assumption
That new users churn because the app lacks social features, when 9 of 12 churned users say they churned because the first habit or its timing was wrong. **Cheapest test:** run a fake-door share button for activated users (about a week) alongside a check of how many churned users never reached 3 completed days. If most churn happens before activation, sharing is the wrong lever this quarter.

## Verdict
**Not yet** for social sharing as the retention initiative.

Conditions to revisit:
1. Ship and A/B test the onboarding reminder-time step and first-habit fix first. It's the option the evidence supports, and it reads out on Day-7 activation within about 2 weeks.
2. Run the fake-door share test and the funnel analysis from risk #2.
3. If sharing is still wanted for competitive reasons, scope v1 to a share-sheet image only, private by default, with a written success metric and a holdout.

Send this back to the **PM Spec Writer** to reframe the quarter's spec around activation, with sharing listed as a gated experiment.

## Blind spots
- No access to competitors' retention data, so I can't tell whether their social features actually drive retention.
- No breakdown of Day-30 churn by activation status, by habit type, or by whether users changed the reminder time.
- No details on what "social sharing" means in the CEO's mind (share sheet, friends, feed, accountability partners).
- No information on platform mix, notification permission rates, or existing infrastructure. These affect the effort estimates.
- No content from the 140 reminder tickets beyond the tag.

## Open questions
- What Day-30 retention target counts as success, and by when?
- Is the CEO's real goal retention, matching competitors, or user acquisition? Each needs a different metric.
- Is any social or backend infrastructure already in place?

## Assumptions I made
- [assumption] The pre-mortem date is 6 months from today (29 Nov 2026), so 29 May 2027.
- [assumption] Sample-size estimate uses 80% power, α=0.05 and a 3-point absolute lift on the 31% baseline, with 1,000 users/day split 50/50.
- [assumption] There is no existing social infrastructure, so a full social feature would take most of a 4-person quarter.
- [assumption] Some users track sensitive habits (health, sobriety, mental health).
- [assumption] Q3 had about 90 days of sign-ups at ~1,000/day.
- [assumption] Owner roles (PM, eng lead, data analyst, legal) exist or can be assigned.