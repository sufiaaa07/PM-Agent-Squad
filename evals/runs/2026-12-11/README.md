# Live run: 11 December 2026

The first run scored by the judge as well as the pattern checks.

## How it was run

- **Agents:** `python3 evals/run-agents.py`, model `claude-opus-5-5` through Claude Code (`claude -p`). Fresh session per answer, agent file as the system prompt, brief as the only message, tools off.
- **Judge:** `python3 evals/judge.py --via claude-code`, same model, effort `high`.
- **Checks:** frozen at `7545ee291cd6`.
- **Runs:** 19 answers (every agent in every case), each judged once.

## Results

**Pattern checks: 16 of 19. Judge: 17 of 19.** Full table in [`results.md`](../../results.md).

## What stood out

- **Too cautious, twice.** The Launch Lead (habit app) and the Prioritization Strategist (wellbeing case) replied `INSUFFICIENT INPUT:` when the brief had enough to work with. The pattern checks passed one of them. The judge failed both. This is the kind of miss word checks can't see.
- **Confidence was mostly honest.** Every answer that made a call stated a level, mostly Medium. The judge said two Highs should have been Medium, because the call rested on an open question (Skeptic on the wellbeing case, Metrics Analyst on the partial brief).
- **One check is too strict.** The Discovery Researcher was flagged for framing the problem as the requested feature because its title said "habit". The answer itself didn't do that. To be fixed in its own commit, with a re-freeze.
- **Real misses the checks caught:** the Metrics Analyst on the wellbeing case had no retention guardrail against pressure-bought bookings, and the Prioritization Strategist didn't say what would make the alternative win.

## Files

- `<case>/<agent>.md`: each answer
- `judge.json`: the judge's full answers, with a quote for every score
- `raw/`: what Claude Code returned for each answer (usage and the answer text)
