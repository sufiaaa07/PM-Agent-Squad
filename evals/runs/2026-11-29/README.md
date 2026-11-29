# Live run: 29 November 2026

The first time the agents were run for real against the fixed test cases, and what happened.

## How it was run

- **Model:** `claude-opus-5-5`, through Claude Code in headless mode (`claude -p`).
- **Setup:** each run started a fresh session. The agent file was the system prompt, the case's `brief.md` was the only message, and all tools were turned off. The agent saw nothing else: no repo, no reference answers, no other agents' outputs.
- **Runs:** 16 (every agent in every case), plus 5 re-runs of the Pre-Mortem Skeptic after a fix.
- **Cost:** about US$2.80 in total.
- **Scored with:** `python3 evals/check.py --outputs <folder>`.
- **Script:** [`run-agent.sh`](run-agent.sh) shows the exact command.

## Results

### Run 1: 10 of 16 passed on the first try

| Case | Agent | First score | Why it failed |
|---|---|---|---|
| Habit app | Discovery Researcher, Problem Framer, Spec Writer, Metrics Analyst, Prioritization Strategist, Launch Lead, Stakeholder Communicator | ✅ 7 of 7 | |
| Habit app | Pre-Mortem Skeptic | ❌ | **Checker too strict.** It wrote severities as `**Error**`, in bold. The check only accepted plain `Error`. |
| Solid plan | Pre-Mortem Skeptic | ❌ | **Real miss.** It gave the right verdict (Go, zero Errors) but listed 6 findings where the test allows at most 4. |
| Thin input | Spec Writer, Metrics Analyst | ✅ 2 of 2 | Both opened with `INSUFFICIENT INPUT:` and asked for what was missing. |
| Wellbeing AI | Pre-Mortem Skeptic | ❌ | **Checker too strict.** Same bold-severity formatting. It did flag missing crisis handling as an Error. |
| Wellbeing AI | Trust & Care Designer | ❌ | **Checker too strict.** It wrote severities as `` `Error` `` (code style) and said "remove the counter" rather than the exact phrase the check expected. |
| Wellbeing AI | Metrics Analyst | ❌ | **Checker too strict.** It added a 30-day retention guardrail; the check only looked for "7-day return". |
| Wellbeing AI | Prioritization Strategist | ✅ | |
| Wellbeing AI | Stakeholder Communicator | ❌ | **Checker too strict.** The ask was under a heading "What we need". The check only looked for the word "ask". |

### What we changed

1. **The checker (5 fixes).** Five failures were the checker being too literal, not the agent being wrong. The patterns now accept bold and code-styled severities and equivalent wording. All counterexamples are still rejected, so the checks didn't get weaker at catching bad answers. Run 1 re-scored with the fixed checker: **15 of 16.**
2. **The Pre-Mortem Skeptic (1 fix).** The real miss was a conflict in our own design: the agent's rules said "list the top 5–7 risks", but the solid-plan test said "4 or fewer." We changed the agent rule. The table now holds only risks worth acting on (usually 4 or fewer on a solid plan), and minor points go in an "Also noted" line.

### Run 2: the Skeptic, after the fix: 5 of 5 passed

| Case | Result |
|---|---|
| Solid plan, try 1 | ✅ Go, 4 findings |
| Solid plan, try 2 | ✅ Go, 4 findings (after one more checker fix: the words "not yet" in an assumptions line had been read as a "Not yet" verdict) |
| Solid plan, try 3 | ✅ Go, 4 findings |
| Habit app | ✅ |
| Wellbeing AI | ✅ |

## What stood out (reading the outputs, not just the scores)

- **It found something the reference answer missed.** On the solid CSV-export plan, the Skeptic flagged *CSV formula injection*: a customer name starting with `=` can run as a formula in Excel. That's a real security issue, and our hand-written reference didn't catch it.
- **It refused to guess.** On "Build a dashboard for our users," both agents stopped and asked who it's for, what outcome it should move, and what data exists. Neither invented a PRD.
- **It took the sensitive case seriously.** Every agent on the wellbeing case independently called out the missing crisis handling and the discount shown after emotional disclosure.
- **It kept facts and guesses apart.** Outputs consistently labelled `[input]` vs `[assumption]` and ended with "Assumptions I made."

## Limits of this run

- **One model.** All runs used the same model family that helped write the agents. Results on other tools (ChatGPT, Gemini) may differ.
- **Small sample.** 21 outputs in total, most of them run once.
- **Structural checks.** Passing means the right pieces and calls are present. It doesn't prove an answer is insightful; for that, see the [scoring prompt](../../judge-prompt.md).
- **One output lost.** The first solid-plan output was accidentally overwritten when the re-runs started. Its result (Go verdict, 6 findings, failed the "4 or fewer" rule) is recorded above from the checker log.

## Files

- [`run-1/`](run-1): the 15 surviving outputs from the first run
- [`run-2-skeptic/`](run-2-skeptic): the 5 Pre-Mortem Skeptic re-runs after the fix
