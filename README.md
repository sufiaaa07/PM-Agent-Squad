# 🧭 PM Agent Squad

**An open source team of AI product-management agents that take an idea from discovery to launch.**

Most AI prompt libraries give you a single "Product Manager" persona. Real product work is a team sport: someone digs into the problem, someone challenges the plan, someone does the math, someone tells leadership, and someone makes sure the work is finished after the merge. PM Agent Squad gives you **nine core agents plus a specialist** and **ready-made workflows** that hand work to each other the way a strong product team does.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agents](https://img.shields.io/badge/agents-10-blue)](agents)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 👥 Meet the squad

| | Agent | Stage | What it produces |
|---|---|---|---|
| 🔎 | [Discovery Researcher](agents/pm-discovery-researcher.md) | Discover | Problem brief, interview guide, assumption map |
| 🧩 | [Problem Framer](agents/pm-problem-framer.md) | Frame | Opportunity solution tree, 3+ options, press release |
| 📝 | [Spec Writer](agents/pm-spec-writer.md) | Define | One-page PRD with non-goals and acceptance criteria |
| 📊 | [Metrics Analyst](agents/pm-metrics-analyst.md) | Measure | Metric tree, instrumentation plan, A/B test design |
| 🕵️ | [Pre-Mortem Skeptic](agents/pm-premortem-skeptic.md) | Challenge | Ranked risks, missing voices, Go / No-go verdict |
| ⚖️ | [Prioritization Strategist](agents/pm-prioritization-strategist.md) | Prioritize | RICE table, Now / Next / Later roadmap, trade-off note |
| 🚀 | [Launch Lead](agents/pm-launch-lead.md) | Launch | Positioning, staged rollout, readiness checklist |
| 📣 | [Stakeholder Communicator](agents/pm-stakeholder-communicator.md) | Align | Leadership update, decision memo, escalation note |
| 🔁 | [Post-Launch Lead](agents/pm-post-launch-lead.md) | Follow through | Docs gap list, release notes, notes to the customers who asked, metrics readout |

**Specialist, for sensitive products** (mental health, healthcare, wellbeing, money):

| | Agent | Joins at | What it produces |
|---|---|---|---|
| 🫶 | [Trust & Care Designer](agents/pm-trust-and-care-designer.md) | Discover → Define → Challenge | Hesitation map, AI safety requirements, readiness-based human handoff, sensitive-scenario test set |

Each agent has a clear identity, critical rules it won't break, an input check (it says what's missing instead of guessing), templates for its deliverables, and a defined hand-off to the next agent. Reviewers rate findings as `Error`, `Warning`, or `Info`.

## 🔄 Workflows

| Workflow | Use it when |
|---|---|
| [Idea → Launch](workflows/idea-to-launch.md) | You have a new idea or feature request and want to take it all the way to a measured launch |
| [Decision Review](workflows/decision-review.md) | You have a PRD or big decision and need a fast, rigorous review before a meeting |
| [Weekly PM Operating Rhythm](workflows/weekly-pm-operating-rhythm.md) | You want a repeatable weekly loop for discovery, delivery, and communication |

```
 🔎 Discover ─► 🧩 Frame ─► 📝 Define ─► 📊 Measure ─► 🕵️ Challenge ─► ⚖️ Prioritize ─► 🚀 Launch ─► 📣 Align ─► 🔁 Follow through
```

## 📚 See it in action

Two fully worked, fictional examples:

| Example | Workflow | What it shows |
|---|---|---|
| [Habit app onboarding](examples/habit-app-onboarding) | Idea → Launch | All 9 core agents, from a CEO's feature request to a measured launch and the follow-up after it |
| [Wellbeing AI check-in](examples/wellbeing-ai-checkin) | Decision Review + Trust & Care | Reviewing someone else's proposal and changing it rather than killing it: readiness-based handoff, a safety layer, and better metrics |

The [first example](examples/habit-app-onboarding) runs the full squad on a fictional habit app. It starts with a CEO asking for "social sharing" and ends with the team shipping something different, backed by evidence, with a written trade-off. It shows all nine outputs end to end, including a sample-size calculation, a RICE override explained in the open, and an honest note to the people who asked for social sharing and didn't get it.

## ✅ How we know it works

The agents are tested against [fixed test cases](evals). Each case is a brief with a known good answer, and lists what each agent's answer must and must never contain. They include a solid plan where the right answer is "nothing serious to fix", a one-line brief where agents must say what's missing instead of making things up, and a partial brief where they must fill the gaps as labelled assumptions. CI checks that every reference answer passes, every deliberately bad answer is caught, and every "must never" check can actually fire. Checks are frozen before a live run, so they can't be bent to fit the answers. Because an agent could pass a word check without doing the thing, a [judge script](evals#scoring-with-the-judge) also has a fixed model grade each answer, and every score is kept so you can see whether a change to an agent helped. **Latest live run ([29 Nov 2026](evals/runs/2026-11-29)):** 10 of 16 passed first time, 15 of 16 after fixing over-strict checks, and the one real miss was fixed and passed 5 of 5 re-runs. You can run the same checks on your own agent outputs:

```bash
python3 evals/check.py --outputs runs/2026-11-29
```

For what it looks like in a normal chat, see the [hands-on test](docs/hands-on-test.md): the Spec Writer refusing a vague dashboard ask, then turning a real therapy-booking problem into a PRD.

## ⚡ Quick start

### Claude Code

```bash
git clone https://github.com/sufiaaa07/PM-Agent-Squad.git
cd PM-Agent-Squad
./scripts/install.sh            # copies agents to ~/.claude/agents
```

Then in any Claude Code session:

```text
Use the pm-discovery-researcher agent. Here's the feature request and what I know: ...
```

Each agent's `name` (for example `pm-spec-writer`) is how Claude Code finds it, and its `tools` line limits it to reading and writing files (plus web search for the research-heavy agents).

### Any other AI tool (ChatGPT, Gemini, Cursor, Copilot, ...)

Open an agent file, copy its contents into the system prompt or custom instructions, and start the conversation. Each file is plain Markdown with a small YAML header.

## 🧠 Design principles

> **"Fall in love with the problem, not your solution."** This is the rule the whole squad is built around.

1. **Problem before solution.** The first agent rewrites feature requests as problems.
2. **Evidence or it's a hypothesis.** Claims without data are labeled as such.
3. **Options, not answers.** At least three options, including a "do less" one.
4. **Decide success before launch.** Metrics and decision rules are locked in advance.
5. **Make trade-offs explicit.** Every "yes" names what it says "no" to.
6. **Bottom line up front.** Every stakeholder message leads with the point and the ask.

## 💬 Feedback that shaped it

Not every comment changes the project, but these did:

| Feedback | From | What changed |
|---|---|---|
| It only checks file format, not answer quality. Names and tool access don't fit Claude Code. | An outside review of v1 | Claude Code names, limited tools per agent, fuller workflows, a second worked example, and the [eval suite](evals) |
| Most of the work happens after the merge: docs, release notes, telling the customers who asked. | A LinkedIn comment | The 🔁 [Post-Launch Lead](agents/pm-post-launch-lead.md) and an after-the-merge test case |
| Freeze checks before a run, prove every check can fail, and test the messy middle between a full and a one-line brief. | A Reddit comment on the evals | [Frozen checks, a planted bad answer per check, and a partial-brief case](evals#what-changed-after-feedback) |
| Word checks can be gamed, confidence means something different per agent, there's no record over time, and the input rules are copy-pasted. | An open source developer | [A judge run with a fixed model, one confidence scale for the squad, a score history, and shared rules in one place](evals#round-2-an-open-source-developer) |

I wrote about this in [I Stopped Building in Private. Strangers on Reddit Made My Project Better.](https://medium.com/@sufiaaa07/i-stopped-building-in-private-strangers-on-reddit-made-my-project-better-6eedcd3a470b)

Have feedback? [Open an issue](https://github.com/sufiaaa07/PM-Agent-Squad/issues).

## 👋 About

Built by [Sufia](https://github.com/sufiaaa07), a product manager in Hyderabad working on product, tech and AI. The Trust & Care Designer comes from building products in mental health: the biggest barrier is often hesitation, not price, and AI support has to hand people over to a human when *they* are ready.

## 🙈 Known blind spots

Be honest with yourself about what this squad can't do:

- **It only knows what you give it.** The agents don't see your analytics, your users, or your codebase unless you paste them in. Garbage in, confident-sounding garbage out, which is why every agent must label `[input]` vs `[assumption]` and say `INSUFFICIENT INPUT:` when the brief is too thin.
- **It can't replace talking to users.** The Discovery Researcher can plan interviews and synthesize notes. It can't run them.
- **Numbers are only as good as the inputs.** RICE scores and sample sizes are correct for the inputs given; if the baseline or traffic is wrong, so is the answer.
- **It isn't a clinician, lawyer, or security reviewer.** The Trust & Care Designer flags where an expert is needed. It doesn't replace one.
- **The judge is a model too.** Pattern checks catch missing pieces; the [judge](evals/judge-prompt.md) grades quality, but it's the same model family that runs the agents, so it can share their blind spots. Read the quotes it gives, not just the number.
- **It's new.** The cases cover a handful of scenarios. More cases (and more real-world use) will find gaps.

## 🤝 Contributing

Ideas for new agents (Pricing Strategist, User Interviewer, Competitive Analyst, PM Interview Coach) and new workflows are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

[MIT](LICENSE). Agent file format inspired by [agency-agents](https://github.com/msitarzewski/agency-agents) ([credits](CREDITS.md)).
