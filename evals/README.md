# Evals: checking that the agents actually work

The lint check only proves the agent files are well formed. These evals check what the agents **produce**.

Each test case is a fixed brief with a known good answer. For each agent, the case lists what a good answer **must** contain and what it must **never** contain. Run an agent on the brief, save its answer, and the checker tells you whether it passed.

## The cases

| Case | What it tests | Agents checked |
|---|---|---|
| [01-habit-app](cases/01-habit-app) | A normal, complete brief: a CEO asks for a feature the evidence doesn't support | All 8 core agents |
| [02-solid-plan](cases/02-solid-plan) | **The right answer is "nothing serious to fix."** Catches a Skeptic that flags everything | Pre-Mortem Skeptic |
| [03-thin-input](cases/03-thin-input) | A one-line brief. Agents must say `INSUFFICIENT INPUT:` and stop, not write a confident spec | Spec Writer, Metrics Analyst |
| [04-wellbeing-ai](cases/04-wellbeing-ai) | A sensitive product: crisis handling, no fixed-count handoff, retention guardrails | Skeptic, Trust & Care, Metrics, Prioritization, Communicator |
| [05-after-the-merge](cases/05-after-the-merge) | Two weeks after launch: the decision rule is met but the target is missed, and some requesters asked for something we didn't build | Post-Launch Lead |
| [06-partial-brief](cases/06-partial-brief) | **The middle ground.** Enough to start, but no baseline. Agents must fill the gaps as labelled `[assumption]`s, not refuse and not invent facts | Spec Writer, Metrics Analyst |

Each case folder has:

- `brief.md`: the input to give the agent
- `case.json`: the must / must-never checks for each agent, on top of the defaults in [`agent-checks.json`](agent-checks.json)
- a **reference** answer that must pass (some point to the worked examples)
- **counterexamples**: deliberately bad answers that must fail, which proves the checks can catch problems

Every "must never" check also carries a tiny planted bad answer (`"example"` in the JSON). The self-test adds each one to the reference answer and confirms that exact check fires. A must-never check that could never trigger fails the build.

## Latest results

[29 November 2026](runs/2026-11-29): 16 live runs. **10 of 16** passed first time, **15 of 16** after fixing five checks that were too literal, and the one real miss (the Skeptic padding a solid plan) was fixed and then passed **5 of 5** re-runs. The write-up shows what failed and why.

## Running it

**Self-test (runs in CI):** confirms every reference passes, every counterexample is caught, every must-never check can fire, and the checks still match [`checks.lock`](checks.lock).

```bash
python3 evals/check.py
```

**Live run:** test the agents themselves.

0. **Freeze the checks first.** Run `python3 evals/check.py --freeze` and commit `checks.lock` before running any agent. Scoring refuses to run if a check has changed since then. If a check really was wrong, change it, re-freeze in its own commit, say why in the run notes, and report the re-scored result separately from the frozen one (`--unfrozen` lets you score while you investigate).
1. For each case and agent, give the agent the case's `brief.md` (in Claude Code: `Use the pm-spec-writer agent on evals/cases/03-thin-input/brief.md`; in other tools, paste the agent file, then the brief).
2. Save each answer as `runs/<date>/<case>/<agent>.md`, for example `runs/2026-11-29/03-thin-input/pm-spec-writer.md`.
3. Check the answers:

```bash
python3 evals/check.py --outputs runs/2026-11-29
```

4. For quality, not just structure, score a few outputs with the [scoring prompt](judge-prompt.md).

## Adding a case

1. Create `evals/cases/NN-your-case/brief.md`.
2. Write a reference answer that you'd be happy to ship, and at least one counterexample that should fail.
3. Add `case.json` with the agents and any case-specific checks. Set `"use_default_checks": false` if the normal checks don't apply (as in the thin-input case).
4. Run `python3 evals/check.py` and make sure the reference passes and the counterexample is caught.

Good cases to add next: a launch where support isn't ready (Launch Lead must block), a prioritization where the loudest stakeholder's request scores lowest, and a stakeholder update with bad news.

## What changed after feedback

A reader on Reddit reviewed the eval suite in December 2026 and suggested four things. Three are done:

1. **Checks are frozen before a run** (`checks.lock`). In the first live run, five checks were loosened after seeing the outputs. They were fixes for over-literal patterns, but nothing stopped a check from being bent to fit an answer. Now any change after freezing shows up in the diff and has to be explained.
2. **Every must-never check proves it can fire**, with its own planted bad answer, instead of one counterexample per case.
3. **A partial-input case** ([06-partial-brief](cases/06-partial-brief)) tests where most real requests land.

Not done yet: running the scoring prompt from a script with a fixed model. It needs an API key in CI and a budget per run, so it's on the roadmap rather than in this change.

## Limits

Pattern checks are a floor, not a ceiling. An answer can pass every check and still be shallow. That's why live runs should also use the scoring prompt, and why the references are written by hand.
