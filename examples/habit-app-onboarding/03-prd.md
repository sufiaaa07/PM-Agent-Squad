# 📝 PRD: Guided First Habit

*Produced by the PM Spec Writer. Fictional data.*

Status: Approved   Owner: PM, Activation squad   Updated: 2026-11-29

## Problem
New users create vague habits and keep a reminder time that doesn't fit their day, so 69% never reach a first win in week one. See [Problem Brief](01-problem-brief.md).

## Outcome & Metrics
| Metric | Baseline | Target | Window |
|---|---|---|---|
| Day-7 activation (completed a habit on ≥3 days) | 31% | 35% | First 7 days |
| Setup completion rate | n/a | ≥ 85% | Session 1 |
| Day-30 retention (lagging) | 22% | 26% | End of Q1 |

Guardrails: sign-up-to-home conversion must not drop more than 2 points; reminder opt-out rate must not rise.

## Non-Goals
- No social or sharing features in this version.
- No AI-generated habit suggestions.
- No changes for existing users; new users only.
- No paywall or pricing changes in onboarding.

## Users & Stories

**As a** new user, **I want** to pick a small, specific habit from examples **so that** I can succeed in my first week.
- Given I'm on step 1, when I choose a category (sleep, move, read, mind), then I see 4 tiny habit templates with a number and a trigger ("Read 5 pages after dinner").
- Given I want my own habit, when I type it, then I can save it, with a hint if it has no number or trigger.
- Edge: given I skip setup, when I land on home, then I see a single "Start my first habit" card.

**As a** new user, **I want** to choose when I'm reminded **so that** the reminder arrives at a useful moment.
- Given I'm on step 2, when I pick morning, afternoon, evening, or a custom time, then the reminder is scheduled for that time.
- Edge: given I deny notification permission, when I finish setup, then I see a one-line note and the habit still saves.

## Solution (v1)
A 3-step flow after sign-up: (1) pick a category and a template, (2) pick a reminder time, (3) confirmation with "Your first check-in is tonight at 8:30." Behind a feature flag, 50/50 test against the current flow.

## Out of v1 (later)
- Streak freeze and kinder copy after a miss (Opportunity C).
- Personalized templates based on usage.

## Risks & Dependencies
| Risk / dependency | Owner | Mitigation |
|---|---|---|
| Extra steps reduce sign-up completion | PM | Guardrail metric; "skip" on every step |
| Notification scheduling across time zones | Eng lead | Reuse existing scheduler; QA in 3 time zones |
| Template copy quality | Design | Test 5 templates with users before build |

## Open Questions
| Question | Owner | Due |
|---|---|---|
| Should templates differ by country? | Design | 2026-12-06 |
| Do we show the flow to users who come back after 30 days? | PM | 2026-12-10 |

## Assumptions I made

- [assumption] Adding up to 3 setup steps won't cost more than 2 points of sign-up completion.
- [assumption] The existing notification scheduler can handle custom times.
