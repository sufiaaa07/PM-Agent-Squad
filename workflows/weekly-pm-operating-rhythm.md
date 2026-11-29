# Workflow: Weekly PM Operating Rhythm

A lightweight weekly loop that keeps discovery, delivery, and communication moving at the same time, so discovery doesn't stop the moment delivery gets busy. Each day takes 20–45 minutes.

## The week at a glance

| Day | Agent | Focus | Output |
|---|---|---|---|
| Monday | ⚖️ `pm-prioritization-strategist` | Re-check priorities | Updated Now / Next / Later, with a note on anything that moved |
| Tuesday | 🔎 `pm-discovery-researcher` | Listen to users | Ranked themes from this week's interviews, tickets, and reviews |
| Wednesday | 📊 `pm-metrics-analyst` | Read the numbers | Experiment check-ins, guardrail status, readouts for finished tests |
| Thursday | 🕵️ `pm-premortem-skeptic` | Look ahead | Pre-mortem on the next spec or launch in the pipeline |
| Friday | 📣 `pm-stakeholder-communicator` | Close the loop | Weekly leadership update with one ask |

## Set up once

Create a running file for each week, for example `weekly/2026-W48.md`, with these headings:

```markdown
# Week 2026-W48

## Monday: Priorities
## Tuesday: Discovery
## Wednesday: Metrics
## Thursday: Look-ahead
## Friday: Update
## Decisions made this week
## Carry over to next week
```

Each agent reads last week's file and appends its own section to this week's.

## Daily prompts

**Monday: Priorities**
```text
Use the pm-prioritization-strategist agent. Read last week's file in weekly/.
Has anything we learned changed the Now / Next / Later? List what moved and why,
and flag any "Now" item that has lost its owner or its outcome.
```

**Tuesday: Discovery**
```text
Use the pm-discovery-researcher agent. Here are this week's notes, tickets, and reviews: <paste>.
Cluster them into themes ranked by frequency × severity, with a quote for each.
Which theme is new, and which existing assumption does it challenge?
```

**Wednesday: Metrics**
```text
Use the pm-metrics-analyst agent. Here are the current numbers for our live experiments and
north-star inputs: <paste>. Which experiments have reached sample size? Are any guardrails at risk?
Write a short readout for anything that is ready for a decision.
```

**Thursday: Look-ahead**
```text
Use the pm-premortem-skeptic agent. Here is the next spec or launch in the pipeline: <paste>.
Run a short pre-mortem: top 3 risks, one missing voice, and a verdict.
```

**Friday: Update**
```text
Use the pm-stakeholder-communicator agent. Read this week's file in weekly/.
Write the weekly leadership update: status color, bottom line, progress tied to outcomes,
risks with owners, and exactly one ask with a date.
```

## Keeping it healthy

- **Skip a day, not the week.** If you only have time for one, do Friday. Stakeholders notice silence first.
- **Decisions go in the log.** Anything decided during the week goes under "Decisions made this week", with the reason. This is the most useful part of the file three months later.
- **Monthly zoom-out.** On the last Friday of each month, ask the Prioritization Strategist to read all four weekly files and say whether the roadmap still matches what you've learned.
- **Sensitive products.** If you work in health, wellbeing, or money, add `pm-trust-and-care-designer` to Thursday's review once a month, focused on hesitation points and safety.
