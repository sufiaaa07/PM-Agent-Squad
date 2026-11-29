# Workflow: Decision Review

A fast, rigorous review for a PRD or a big product decision that is already written down. Run it before an exec review, a planning meeting, or any decision that is expensive to undo. It takes about 20–30 minutes.

```
 📄 Your doc ──► 🕵️ Stress test ──► 📊 Metrics check ──► ⚖️ Opportunity cost ──► 📣 Decision memo
```

## When to use it

- A PRD is "done" and about to go to review.
- Leadership has asked for a feature and you need to respond with a recommendation, not just a yes.
- Two teams want the same capacity and you need a fair way to choose.

Skip it for small, easily reversible changes. A one-line copy tweak doesn't need a pre-mortem.

## What you need before starting

| Input | Why |
|---|---|
| The doc (PRD, proposal, or one-paragraph summary) | The thing being reviewed |
| The outcome it should move, with a baseline | So the metrics check has something to test |
| 2–4 alternative uses of the same team's time | So the opportunity-cost step is real, not hypothetical |
| Who decides, and by when | So the memo ends with a clear ask |

## Steps

### 1. 🕵️ Stress test with `pm-premortem-skeptic`

```text
Use the pm-premortem-skeptic agent. Run a pre-mortem on the doc below.
Give me the top 5 failure modes ranked by likelihood × impact, the missing voices,
the riskiest assumption with its cheapest test, and a verdict.
<paste doc>
```

**Check:** every risk has a mitigation or a test. If the verdict is **Not yet**, stop here and fix the doc first.

### 2. 📊 Metrics check with `pm-metrics-analyst`

```text
Use the pm-metrics-analyst agent. Review the success metrics in this doc.
Are they precisely defined (numerator, denominator, window)? What guardrails are missing?
Is there a decision rule we can commit to before launch?
```

**Check:** there is at least one guardrail, and the success threshold is written down.

### 3. ⚖️ Opportunity cost with `pm-prioritization-strategist`

```text
Use the pm-prioritization-strategist agent. Score this initiative against these alternatives
using RICE, and show every input and its source: <list alternatives>.
Tell me what we'd have to believe for the second-best option to win.
```

**Check:** any input that is a guess is flagged as one, and any override of the scores has a stated reason.

### 4. 📣 Decision memo with `pm-stakeholder-communicator`

```text
Use the pm-stakeholder-communicator agent. Combine the three reviews above into a one-page
decision memo for <decision-maker>. Lead with the recommendation, show the options table,
list the risks we are accepting, and end with the ask and the deadline.
```

## Output

A one-page decision memo with:

- **Recommendation** and the one-sentence reason
- **Options considered**, with pros, cons, cost, and reversibility
- **Risks accepted**, with owners and mitigations (from step 1)
- **How we'll know** it worked, with a pre-registered threshold (from step 2)
- **What we give up**, and what would change our mind (from step 3)
- **The ask**: who decides, by when

## Common traps

| Trap | What to do instead |
|---|---|
| Running the review after the decision is already made | Run it while the decision can still change, or call it a retro |
| Treating the pre-mortem as a list of objections to argue with | Turn each risk into an owner and a next step |
| Making up alternatives just to have something to compare | Use real items from the backlog or roadmap |
| A memo that ends with "thoughts?" | End with one specific ask and a date |

See [`examples/wellbeing-ai-checkin`](../examples/wellbeing-ai-checkin) for a full run of this workflow, including the Trust & Care specialist.
