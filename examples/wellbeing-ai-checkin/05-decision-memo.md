# 📣 Decision Memo: AI Check-in Chat

*Produced by the PM Stakeholder Communicator. Fictional.*

# Decision: Should we build the AI check-in chat this quarter?

**Recommendation:** Yes, in a revised form. Ship a shorter booking flow first, then an AI check-in that hands people to a coach when they show they're ready, not after a fixed 5 messages, with a safety layer tested before any user sees it.

**Confidence:** Medium. The booking gap and the crisis risk are clear from the data and the reviews, but whether an AI check-in makes people more ready to talk to a coach is untested. A moderated test with 8 users this week would move this.

| Option | Pros | Cons | Cost | Reversible? |
|---|---|---|---|---|
| **Revised check-in + shorter booking flow** (recommended) | Keeps the growth goal; designed for trust; measurable | 4 weeks longer than proposed | 10 person-weeks | Yes (flag + holdout) |
| Original proposal | Fastest | Pressure risk, no safety layer, metric can mislead | 6 person-weeks | Hard to undo damage to trust |
| Shorter booking flow only | Cheap, high confidence | Doesn't address hesitation before booking | 2 person-weeks | Yes |

**Risks we're accepting**
- The check-in may not lift bookings at all (confidence 50%). Mitigation: experiment with a clear stop rule.
- 4 more weeks before launch. Mitigation: the booking flow ships in week 2 and should show early gains.

**How we'll know it worked:** 30-day booking rate +1.5 pts or more, with 7-day return and second-session rate holding, and crisis escalation at 15 minutes or less.

**Conditions before launch**
1. Clinical lead signs off on the scenario test set (100% pass on crisis cases).
2. No booking offers in any conversation with a crisis signal.
3. 50/50 experiment, not a full launch.

**Ask:** Approval from the CEO and the clinical lead by Friday, Dec 4.
**If we don't decide:** The booking-flow work starts Monday either way; the check-in slips a week.

## Assumptions I made

- [assumption] The CEO and clinical lead can both decide by Friday.
