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

Each case folder has:

- `brief.md`: the input to give the agent
- `case.json`: the must / must-never checks for each agent, on top of the defaults in [`agent-checks.json`](agent-checks.json)
- a **reference** answer that must pass (some point to the worked examples)
- **counterexamples**: deliberately bad answers that must fail, which proves the checks can catch problems

## Latest results

[29 November 2026](runs/2026-11-29): 16 live runs. **10 of 16** passed first time, **15 of 16** after fixing five checks that were too literal, and the one real miss (the Skeptic padding a solid plan) was fixed and then passed **5 of 5** re-runs. The write-up shows what failed and why.

## Running it

**Self-test (runs in CI):** confirms every reference passes and every counterexample is caught.

```bash
python3 evals/check.py
```

**Live run:** test the agents themselves.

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

## Limits

Pattern checks are a floor, not a ceiling. An answer can pass every check and still be shallow. That's why live runs should also use the scoring prompt, and why the references are written by hand.
