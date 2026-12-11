# 🕵️ Pre-Mortem: AI Check-in Chat

*Produced by the PM Pre-Mortem Skeptic. Fictional.*

**What's strong:** It targets a real, measured gap (6% booking rate), and starting with conversation instead of a hard sell is the right instinct.

**Premise:** It's six months from now. The AI check-in failed. Why?

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Error | A user in crisis gets a scripted reflection and a discount, not help | Ethics | Medium | Severe | Safety detection and escalation before any launch (see Trust & Care review) | PM + clinical lead |
| 2 | Error | The 5-message booking prompt feels like a sales trick, and users stop opening the chat | Value | High | High | Replace the fixed count with readiness signals; test with 8 users | PM |
| 3 | Warning | Bookings rise but users who booked under pressure don't return | Viability | Medium | High | Guardrail: 7-day return rate and second-session rate | Analyst |
| 4 | Warning | Launching to everyone at once means no clean comparison | Feasibility | High | Medium | 50/50 experiment with a holdout | Analyst |
| 5 | Error | The LLM says something clinical it shouldn't (diagnosis, medication) | Ethics | Medium | Severe | "Must never" list + 100-scenario test set reviewed by coaches | Eng lead |

## Missing voices
- **Coaches:** "If people arrive feeling pushed, the first session starts badly."
- **Support:** Needs a path for users who are upset by something the chat said.
- **Legal / compliance:** How chat data is stored and who can see it.

## Riskiest assumption
Talking to an AI makes people *more* ready to talk to a human. Cheapest test: a moderated prototype session with 8 target users this week.

## Verdict
**Go with conditions:** (1) safety layer and scenario tests pass before any user sees it, (2) fixed 5-message prompt replaced, (3) staged experiment instead of a full launch.

**Confidence:** High. The missing crisis handling and the fixed 5-message prompt are in the proposal itself `[input]`, so the conditions don't rest on guesses. Whether the check-in lifts bookings once they're met is a separate open question for the experiment.

## Assumptions I made

- [assumption] A clinical lead is available to review the scenario set before launch.
- [assumption] Users can tell the chat is an AI from the first message.
