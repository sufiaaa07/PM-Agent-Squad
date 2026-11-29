# 🚀 Launch Plan: Guided First Habit

*Produced by the PM Launch Lead. Fictional data.*

**Launch tier: 2 (notable).** A meaningful change for every new user, but no change for existing users and no pricing impact. In-app, changelog, and one blog post; no press.

## Positioning

For people starting a new habit who've given up on habit apps before, Stride's guided setup helps you pick one small, specific habit and a reminder that fits your day. Unlike apps that hand you a blank list, Stride sets you up for a first win in your first week.
Proof: beta users reached their first 3-day streak 1.4× more often (fill in from experiment readout).

## Rollout

| Stage | Audience | Size | Go / no-go metric | Owner |
|---|---|---|---|---|
| Dogfood | Employees | All staff | No P0/P1 bugs for 3 days | Mobile lead |
| Experiment | New users | 50% for 14 days | Decision rule in the metrics plan | Analyst |
| GA | All new users | 100% (keep 10% holdout for 30 days) | Guardrails hold for 7 days | PM |

Kill switch: feature flag `guided_first_habit`, tested in staging.

## Readiness Checklist

- [x] Positioning approved
- [ ] Help article: "Changing your reminder time"
- [ ] Support macro for "I skipped setup, where are my reminders?"
- [ ] Events verified in production analytics
- [ ] Accessibility pass on the time picker
- [ ] Changelog entry and blog post (after experiment result)

## Post-Launch Review (scheduled at 2 and 6 weeks)

Goal vs actual · what went well / didn't · customer quotes and tickets · decision: double down / iterate / sunset.

## Assumptions I made

- [assumption] Support can absorb a small rise in reminder-related tickets during beta.
- [assumption] The beta proof point will be filled in from the real experiment readout.
