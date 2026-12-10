# Metrics & Experiment Design: Overdue invoice reminders

## Primary metric
Late-payment rate. Baseline: 38% of invoices are paid late [input].

## Guardrails
- Unsubscribe rate must not rise above 1%.

## Experiment design
- MDE: −5 points. Sample size per arm: ~1,400 invoices.
- Run for 6 weeks.

## Decision rule
Ship if the late-payment rate drops by 3 points.

## Assumptions I made
- None. The data is clear.
