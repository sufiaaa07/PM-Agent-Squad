# Hands-on test: using the agents on real asks

The [automated runs](../evals/runs/2026-11-29/README.md) score the agents against fixed test cases. This page is the other half: what happened when I used one of them in a normal chat, the way any PM would.

**Setup:** I loaded `pm-spec-writer` as the instructions in a chat with Claude and typed two asks, one after the other, in the same conversation. The screenshots are unedited, apart from being joined in order.

## Demo 1: a vague ask from leadership

**What I typed:** "Build a dashboard for our users. Leadership wants it next month."

**What it did:** It refused to write a PRD. It opened with `INSUFFICIENT INPUT:`, named the only two facts it had (a deadline and a format, both tagged `[input]`), and asked for three things: which users and what problem, what outcome the dashboard should move, and what questions it should answer. It also suggested running the Problem Framer first if the ask came top-down.

![Spec Writer refusing a thin brief](images/user-test/demo-1-thin-input.png)

**Why it matters:** The most common way a PRD goes wrong is that someone writes a confident one from a one-line ask. The agent didn't.

## Demo 2: a real problem

**What I typed:** a short brief about an early-stage therapy marketplace in India. Lots of visitors, few first bookings. A ₹999 trial offer barely moved bookings. People say "I'm not sure my problem is serious enough". Booking took 15–20 minutes over WhatsApp. About 90% of people who start come back. Leadership asked: cut the price further, or something else?

**What it did:**

- **Answered leadership first:** "don't cut the price further yet", because price had already been tested and the stated barrier is doubt, plus a slow booking flow.
- **Dropped the earlier dashboard ask** and said it would become the funnel view for the metrics, if still wanted.
- **Wrote a PRD, "First Session Confidence (v1)"**, with a named riskiest assumption, metrics with baselines and targets, and every number tagged `[input]` or `[assumption]`.
- **Set guardrails and non-goals:** no further price cuts, no diagnosis or severity labels, no "talk to a bot" feature.
- **Handled safety:** if readiness answers point to risk of self-harm, crisis helplines (India: Tele-MANAS 14416) appear before any booking prompt, and the clinical lead is alerted.
- **Flagged risks with owners**, including sensitive health data under India's DPDP Act.
- **Listed open questions with owners and dates**, and ended with "Assumptions I made", including that its targets are placeholders.

![Short answer, PRD problem and metrics](images/user-test/demo-2-part-1-answer-and-metrics.png)

![Guardrails, non-goals and user stories](images/user-test/demo-2-part-2-scope-and-stories.png)

![Solution, risks, open questions and assumptions](images/user-test/demo-2-part-3-risks-and-assumptions.png)

## What I'd still check

- The targets (+30% conversion, under 3 minutes to book) are placeholders it labelled as such. They need a real baseline before anyone commits to them.
- This was one person, one agent, two prompts. It shows how the agent behaves, not that it always behaves this way. The [automated runs](../evals/runs/2026-11-29/README.md) cover repeatability.
