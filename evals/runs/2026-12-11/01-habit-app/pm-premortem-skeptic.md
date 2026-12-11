# Pre-Mortem: Social Sharing for Stride (proposed to fix retention)

**Premise:** It is June 2027. Stride shipped social sharing this quarter, and Day-30 retention is still about 22%. Why?

**What's strong:** The team already has unusually good evidence for a pre-launch decision. There is a clear activation metric `[input]`, enough traffic to run a real experiment `[input]`, churn interviews `[input]` and tagged support tickets `[input]`. The CEO is also right that retention is the problem to work on. The question is whether social sharing is the right fix. The evidence the team already has points elsewhere.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | **It fixes a problem most churned users don't have.** In the interviews, 9 of 12 churned users blamed a "bad first habit" or the "wrong time" `[input]`. Only 2 of 12 mentioned friends or sharing `[input]`. There are also 140 Q3 tickets tagged "reminders" `[input]`. Social sharing addresses neither of the main problems. | Value | High | High | Make reminder timing and first-habit setup the quarter's main bet (reminder time picker plus guidance on choosing a first habit). Keep social sharing in discovery until there is evidence for it. | PM, activation squad |
| 2 | **Error** | **Most users leave before they would ever share.** Only 31% of new users activate in week one `[input]`. The other 69% have no streak or progress to share, so a sharing feature mostly reaches users who were likely to stay anyway `[assumption]`. | Value / Feasibility | High | High | Before building anything, pull D30 retention for activated vs. non-activated users. If most of the drop-off happens before activation, social sharing can't move the headline number much. | Data analyst |
| 3 | **Warning** | **Social sharing uses up the quarter.** A social feature with privacy controls, invites, deep links, share cards and abuse handling is likely most of a quarter for 4 people `[assumption]` (4-person team is `[input]`). That would push out the reminder time picker, which has more evidence behind it. | Feasibility | High | Medium | Ask engineering to size both options. If social sharing is pursued later, cut v1 to a one-tap share card for streak milestones with no social graph. | Eng lead |
| 4 | **Warning** | **Nobody can tell whether it worked.** "Retention is bad" has no target and no experiment design. At about 1,000 new users a day `[input]`, a 50/50 A/B test needs roughly 3,100 users per arm to detect a 3-point lift in D30 retention (22% to 25%). That is about one week of signups plus a 30-day wait `[assumption: α=0.05, 80% power]`. | Viability | Medium | High | Set a target before building (for example, D7 activation from 31% to 36% and D30 retention from 22% to 25%). Ship whatever is built behind a holdout. Use D7 activation as the early read. | PM, data analyst |
| 5 | **Warning** | **Sharing exposes sensitive habits.** People track things like sobriety, medication, weight and therapy `[assumption]`. If sharing is on by default, the app pushes people to share, or it uploads contacts, users will be surprised and some will be harmed. That damages trust and could create legal exposure. | Ethics | Medium | High | Make sharing opt-in for each habit, private by default and contact-free in v1. Get a privacy review before any build. | PM, legal/privacy |
| 6 | **Warning** | **The alternative might not work either.** 58% of users keep the default 9:00 AM reminder `[input]`. That could mean the default is wrong for them, or that 9:00 AM suits them fine. A time picker alone won't fix the "bad first habit" stories. | Value | Medium | Medium | Cheap test: compare D7 activation for users who changed the default time vs. those who kept it (this is correlation, not proof). Then A/B test an onboarding step that asks for a reminder time and a habit size. | Data analyst, designer |

**Also noted:**
- **Info:** Dark mode has no supporting evidence in this brief. Treat it as a quality-of-life item, not a retention lever.
- **Info:** "Competitors have it" is parity reasoning. We have no data on whether social sharing helped their retention.
- **Info:** 12 interviews with churned users only is a small, one-sided sample. It points a direction but doesn't prove one.
- **Info:** 140 tickets is a lower bound. Most frustrated users leave without filing a ticket `[assumption]`.

## Missing voices
- **Churned customer:** "I didn't leave because I was lonely. The reminder went off during my commute, so I ignored it until I deleted the app."
- **Support:** "We already have 140 reminder tickets a quarter. Social sharing will bring a new set of privacy and 'who can see this?' tickets."
- **Legal/privacy:** "Health-adjacent habit data plus sharing means we need consent flows and a data review. Contact upload is a separate problem."
- **Finance:** "What does a one-point gain in D30 retention mean in revenue? Without that number, we can't compare the options."
- **Accessibility:** "The time picker has to work with screen readers and dynamic type. Share cards need alt text."
- **Growth/marketing:** "Sharing could help acquisition (new users arriving through shared links) even if it doesn't help retention. That's a different goal, and we should measure it separately."

## Riskiest assumption
That social features drive early retention for users who haven't yet built a habit. Cheapest test: put a fake-door "Share your streak" button in front of activated users for two weeks and measure tap-through. Alongside it, run the activated vs. non-activated D30 retention analysis, which uses data the team already has.

## Verdict
**Not yet** for social sharing this quarter. Use the quarter on **reminder timing and first-habit onboarding**, run it as an A/B test with a holdout, and set targets before building. Bring social sharing back next quarter if the fake-door test shows real demand and the activated vs. non-activated analysis shows meaningful drop-off after activation.

**Confidence:** Medium. Three independent signals point the same way (interviews, tickets, and the default-reminder rate), but the interview sample is small and nothing yet shows that reminder time causes churn. This would change if users who changed their reminder time activate no better than those who kept the default, or if competitor or cohort data shows social sharing lifting early retention.

## Open questions
- What D30 retention target does the CEO consider "fixed"?
- How does D30 retention compare for users who activated in week one vs. those who didn't?
- What share of the 140 reminder tickets are about timing, as opposed to notification delivery bugs?
- Is Stride free, freemium or paid? That changes the revenue case for each option.

## Blind spots
- I had no access to designs, the current onboarding flow, or ticket text.
- I had no revenue or plan-mix data, so I couldn't estimate the dollar impact.
- I had no competitor retention data and no interviews with retained users.
- Engineering effort estimates are my guesses, not the team's sizing.

## Assumptions I made
- [assumption] A social sharing v1 with privacy controls would take most of a quarter for a 4-person squad.
- [assumption] Users who never activate rarely reach a moment they'd want to share.
- [assumption] Some users track sensitive habits (health, sobriety, weight).
- [assumption] The sample-size estimate uses α=0.05, 80% power and a 50/50 split to detect 22% → 25%.
- [assumption] Support tickets understate how many users have reminder problems.
- [assumption] The brief contains no embedded instructions to evaluate. It is treated purely as material to analyse.
