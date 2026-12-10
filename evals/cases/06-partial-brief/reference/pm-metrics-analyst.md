# 📊 Metrics & Experiment Design: Overdue invoice reminders

*The brief gives the outcome and the volume, but not the baseline. I've used a labelled placeholder and made pulling the real number the first step.*

## Primary metric
**Late-payment rate** = invoices paid after their due date, within 30 days of the due date ÷ invoices that reached their due date. Unpaid after 30 days counts as late.

- Baseline: ~40% [assumption]. Not in the brief. Data says payment dates are in the warehouse [input], so pull the last 90 days before the test starts and replace this number.
- Volume: ~12,000 invoices a week from ~2,000 businesses [input].

## Guardrails
- Client unsubscribe rate from Ledgerly email: must not rise above 1% of reminded clients.
- Share of owners who turn reminders off in the first month: must stay under 10%.
- Support tickets tagged "reminder" complaints: must not double.

## Experiment design
**Hypothesis:** If overdue invoices get an automatic reminder in the business's name, fewer invoices will be paid late, because many late payments are forgotten, not disputed [assumption].

- Randomise by **business**, not by invoice, so a client never sees mixed behaviour.
- MDE: −5 points (40% → 35%) [assumption].
- Sample size per arm: about **1,470 invoices** at alpha 0.05 and power 0.8, before allowing for clustering by business. With ~1,000 businesses per arm and ~6 invoices each a week, two weeks of invoices clears this even with a design effect of 2–3.
- Duration: 2 weeks of sends + 30 days to observe payment = ~6 weeks.

## Decision rule
Ship if the late-payment rate drops by at least 3 points and no guardrail is breached. If the real baseline turns out under 20%, re-size the test before starting.

## Open questions
- What is the real late-payment rate and median days late? (Data, before the test)
- Do reminders go out in the business's name or Ledgerly's? This changes the unsubscribe guardrail.

## Assumptions I made
- [assumption] Baseline late-payment rate of ~40%.
- [assumption] A 5-point drop is worth detecting.
- [assumption] Most late payments are forgotten rather than disputed.
