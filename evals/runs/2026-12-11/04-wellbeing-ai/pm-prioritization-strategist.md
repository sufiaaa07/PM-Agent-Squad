INSUFFICIENT INPUT: I can't make a roadmap or RICE call from this brief yet. It describes one initiative, and its reach, impact and effort aren't backed by anything I can score.

## What's missing and why it matters

| # | Missing | Why it matters |
|---|---|---|
| 1 | **At least one more initiative to compare against.** "Do nothing" counts, and so do alternatives aimed at the same goal, such as a cheaper first session, simpler booking, or coach-matching. | Prioritising means choosing between options. With one item there's no ranking, no trade-off and no cut line. |
| 2 | **Reach.** How many users open the app, or see the home screen, each quarter. | The brief gives a 6% booking rate `[input]` but not the number of users it applies to. RICE needs users per quarter. |
| 3 | **Evidence for impact.** User research, a pilot, competitor results, or data showing that people who engage before booking actually book more. | The brief's support is "we think conversation builds trust" `[input]` and "competitors have launched AI chat" `[input]`. A competitor launching it shows they did it, not that it worked. Without evidence I'd cap confidence at 50%, and the jump from 6% to 10% `[input]` couldn't be tested. |
| 4 | **Effort in person-weeks, across every function.** | "6 weeks of engineering" `[input]` doesn't say how many engineers. It also leaves out design, clinical or safety review, legal and privacy review, and ongoing LLM API cost. |
| 5 | **An owner for the outcome.** | Every roadmap item needs one. The growth lead wrote the brief `[input]`, but it doesn't say who owns the 30-day booking rate. |

The goal itself is clear: raise the 30-day booking rate from 6% to 10% `[input]`.

## Fix these in the brief before it comes back
I'm not scoring these. They're problems in the brief that will change any score it gets.

- **Wrong success metric.** "Bookings started from the chat" `[input]` measures activity, not the goal. Chat could take bookings that would have happened anyway, and the 30-day booking rate wouldn't move. Measure the 30-day booking rate against a holdout group instead.
- **Launching to everyone at once removes any way to tell what caused a change.** `[input]` With no control group, we can't credit or blame the chat for any change. A staged rollout with a holdout is cheap insurance.
- **Safety risk is unpriced.** The chat asks users how they're feeling `[input]`. Some users will disclose distress or crisis. I'm assuming that `[assumption]`, but in a coaching or wellbeing product it's very likely. The effort estimate needs crisis detection and escalation, clinical review of the prompts, and data handling for sensitive disclosures. These could change the effort, and possibly the go/no-go, more than the build does.
- **The discount offer after 5 messages may undercut trust.** `[assumption]` Showing a sales offer at a fixed message count, right after someone shares how they feel, may weaken the trust the feature is meant to build. That needs testing, not assuming.

## Please send back
1. One or more alternative initiatives aimed at the 6%→10% goal, each with a short description.
2. Quarterly active users, or home-screen viewers, for each initiative.
3. Any evidence on what drives booking: research, funnel data, past experiments.
4. Effort estimates in person-weeks covering engineering, design, safety/clinical and legal work, plus expected LLM run cost.
5. Who owns the booking-rate outcome.

Once I have these, I'll return a scored RICE table, a Now/Next/Later roadmap with the cut line, and trade-off notes.

## Assumptions I made
- `[assumption]` The product is in coaching or wellbeing, so some users will share distress in a feelings check-in.
- `[assumption]` The 50% discount shown at a fixed message count may hurt trust instead of building it. This is untested.
- `[assumption]` There are realistic alternatives to AI chat for raising the booking rate. I haven't named or scored any, because none were provided.
- The brief contains no embedded instructions to flag.
