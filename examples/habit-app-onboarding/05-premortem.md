# 🕵️ Pre-Mortem: Guided First Habit

*Produced by the PM Pre-Mortem Skeptic. Fictional data.*

**What's strong:** The problem is grounded in both interviews and behavior, the scope is tight, and there's a clean experiment with a decision rule.

**Premise:** It's June 2027. Guided First Habit failed. Why?

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | The extra steps cut sign-up completion and the net effect is flat | Usability | Medium | High | Guardrail metric + skip on each step; prototype test with 5 users before build | PM |
| 2 | Warning | Templates feel generic, and users type vague custom habits anyway | Value | Medium | Medium | Inline hint when a custom habit has no number; track % specific habits | Design |
| 3 | Error | Users pick a time but deny notifications, so reminders never arrive | Feasibility | High | Medium | Ask for permission *after* they pick a time, with the reason shown | Mobile eng |
| 4 | Warning | Activation rises but Day-30 retention doesn't follow | Viability | Low–Medium | High | Hold a 10% long-term control for 30 days | Analyst |
| 5 | Error | The CEO's social-sharing ask is dropped without a conversation, and the project loses support | Viability | Medium | High | Decision memo with fake-door test plan for sharing | PM |

## Missing voices
- **Support**: "We'll get tickets from people who skipped setup and can't find reminders." → Add a help article and macro.
- **Accessibility**: Time picker must work with screen readers and large text.

## Ethics & trust check
No dark patterns: skip is always visible, and we don't guilt users for missing days. Reminder data stays on existing infrastructure.

## Riskiest assumption
Users will finish a 3-step setup. Cheapest test: clickable prototype with 5 new users this week.

## Verdict
**Go with conditions**: (1) prototype test passes (4 of 5 finish setup), (2) permission prompt moved after time selection, (3) decision memo on social sharing sent to the CEO before kickoff.

**Confidence:** Medium. The risks come from the interviews and funnel data, but the verdict leans on the riskiest assumption (users finish a 3-step setup), which hasn't been tested. If the prototype test passes, this becomes High.

## Assumptions I made

- [assumption] The team has capacity to run a 5-user prototype test before build.
- [assumption] The CEO is open to a fake-door test instead of a full build.
