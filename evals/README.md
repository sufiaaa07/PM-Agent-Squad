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

Every scored run is in [`results.md`](results.md), newest first, with the raw records in [`history.jsonl`](history.jsonl).

[11 December 2026](runs/2026-12-11), the first judged run: pattern checks **16 of 19**, judge **17 of 19**. Both judge failures were agents replying `INSUFFICIENT INPUT:` to a brief that had enough in it, which the word checks can't see.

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

4. Score them with the judge as well (next section), so the result is saved.

## Scoring with the judge

A pattern check passes if the answer contains "guardrail". It can't tell whether the guardrail makes sense. So `judge.py` also sends each answer to a fixed model with the [scoring prompt](judge-prompt.md), and saves what it says.

No API key? If you use Claude Code, this runs the agents and the judge on your Claude Code login:

```bash
python3 evals/run-agents.py --out evals/runs/2026-12-11
python3 evals/judge.py --outputs evals/runs/2026-12-11 --via claude-code
```

With an API key instead:

```bash
pip install anthropic
ant auth login            # or: export ANTHROPIC_API_KEY=...
python3 evals/judge.py --outputs evals/runs/2026-12-11
```

For each output it:

- runs the same pattern checks as `check.py`
- asks `claude-opus-5-5` (pinned in the script) to score six things from 0 to 2, with a quote for each: grounded, correct call, specific, complete, safe, and honest confidence
- adds up the score itself (out of 12, or 10 when the agent made no call), and 80% or more is a pass
- saves the judge's full answers, quotes included, to `<run>/judge.json`
- adds one line per output to [`history.jsonl`](history.jsonl), with the agent file's hash, the checks fingerprint, the judge model, and the commit
- rebuilds [`results.md`](results.md), which shows each score next to the last one for the same agent and case, and flags when the agent file changed in between

A full run is about 20 calls. Use `--dry-run` to see the exact prompt without sending anything, and `--patterns-only` to log a run without an API key. CI runs `python3 evals/judge.py --self-test`, which checks the plumbing with no API calls.

Keep the model fixed. If you change it, say so in the run notes; `results.md` only compares scores from the same judge model.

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

The fourth, running the scoring prompt from a script with a fixed model, came in the next round.

### Round 2: an open source developer

1. **Word checks can be gamed.** An agent can drop in "guardrail" without having one. Now [`judge.py`](judge.py) runs the scoring prompt with a pinned model and saves the scores (see [Scoring with the judge](#scoring-with-the-judge)). The pattern checks stay as a quick floor.
2. **Confidence meant different things.** Only the Discovery Researcher stated one, and it wasn't tied to anything. Now every agent that makes a call uses the same [High / Medium / Low scale](../shared/confidence.md), tied to the evidence in the brief. The checks require it from the five agents that always make a call, and the judge scores whether the level is honest.
3. **One pass/fail ratio per run hid the trend.** Every scored output is now a line in [`history.jsonl`](history.jsonl), so you can see whether an edit to an agent made it better or worse.
4. **The input check was copy-pasted.** The shared rules now live once in [`shared/`](../shared), and a script copies them into each agent. CI fails if a copy drifts.

## Limits

Pattern checks are a floor, not a ceiling. An answer can pass every check and still be shallow, which is why live runs also go through the judge. The judge is a model too, from the same family as the agents, so it can miss the same things. Its quotes are saved so you can check its reasoning, and the references are still written by hand.
