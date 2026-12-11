# Decision: Should we build the AI Check-in Chat as proposed?

**Bottom line:** Don't approve the plan as written. Approve a gated experiment instead. The goal is right [input], but as written we couldn't tell whether the chat caused any lift. It also sends users' emotional disclosures to a third-party LLM and pitches them a discount right after. That needs safety and legal sign-off before any user sees it.

**Recommendation:** Option B, a gated A/B experiment. It has a discount-only arm and uses the 30-day booking rate as the success metric. The proposal makes three choices that make the result impossible to judge and put user trust at risk:
- it launches to everyone at once [input]
- it counts "bookings started from the chat" [input]
- it combines the chat with a 50% discount [input]

**Confidence:** Medium. The measurement problems are visible in the proposal itself. The size of the safety and regulatory risk is my `[assumption]`, and it could be larger or smaller. If Legal confirms we are not a health or wellbeing product under the rules that apply to us, the safety gate gets smaller. It doesn't go away.

---

## Why the plan as written doesn't work

| Issue | What the proposal says | Why it matters |
|---|---|---|
| **We can't see cause and effect** | Launch to all users at once [input] | No control group. If bookings move, we can't separate the chat from seasonality, marketing or the discount. |
| **The metric doesn't match the goal** | Success = bookings started from the chat [input]; goal = 30-day booking rate 6% → 10% [input] | A started booking isn't a completed one. The chat could also just take bookings that would have happened anyway through other routes. The count can rise while the goal stays flat. |
| **Two changes at once** | Chat + "50% off" offer after 5 messages [input] | A 50% discount can lift bookings with no chat at all [assumption]. Without a discount-only arm we may spend 6 weeks building something the discount alone would have done. |
| **Safety and trust** | The AI asks how users feel and offers reflections [input] | Some users will disclose distress or crisis [assumption]. An off-the-shelf LLM [input] needs crisis detection, an escalation path to a human and tested limits on what it says. Pitching a discount right after someone shares how they feel can read as exploitative. |
| **Data and regulation** | Off-the-shelf LLM API [input] | Emotional disclosures are likely sensitive or health-adjacent data [assumption]. Sending them to a vendor needs privacy review, a data-processing agreement and a no-training clause. Some jurisdictions now restrict AI in mental-health contexts [assumption: Legal to confirm which apply]. |
| **The target has no basis** | 6% → 10% [input] | That is a +67% relative lift. The only support is that competitors launched AI chat [input], which shows they built it, not that it worked. |

---

## Options considered

| Option | Pros | Cons | Cost | Reversible? |
|---|---|---|---|---|
| **A. Build as proposed** | Fastest to full reach; matches competitors | Can't measure what caused any change; safety, privacy and brand risk hits every user at once; the metric can look good while the goal misses | 6 wks eng [input] + LLM costs [assumption: unknown] | Partly. Feature can be pulled, but trust damage and data already sent can't. |
| **B. Gated experiment (recommended)** | Clean read on the chat vs. the discount; safety handled before launch; small blast radius | Slower; needs Legal, Trust & Safety and clinical review time | ~6 wks eng [input] + ~1–2 wks safety and crisis work [assumption] + review time [assumption] | Yes. Holdout design, and the exposed group starts small. |
| **C. Discount-only test first, decide on chat later** | Cheap; answers the biggest unknown in weeks | Delays the chat; doesn't test the "conversation builds trust" idea [input] | ~1 wk eng [assumption] | Yes |
| **D. Don't build** | No risk, no cost | Leaves the 6% problem [input] unaddressed | None | Yes |

### What Option B looks like
1. **Safety gate before launch.** Legal and privacy review of the LLM vendor. Crisis detection and an escalation path. Red-team testing of the reflections. The discount is never shown after a distress signal. Owner: [TBD, likely Trust & Safety + Legal].
2. **Four arms, randomized:**
   - control
   - discount-only
   - chat without the offer
   - chat with the offer
   
   Start the exposed arms at a small share of users [assumption: ~10% total] and expand only if the guardrails hold.
3. **Primary metric:** 30-day **completed** booking rate, compared with control.
4. **Guardrails:**
   - crisis flags and how they were handled
   - complaints and negative feedback about the chat
   - 30-day retention
   - refunds and no-shows on discounted sessions
   - margin per booking after the 50% discount
5. **Go/no-go:** decide after a full 30-day window on the first group [assumption on duration], against a minimum lift we agree before launch.

---

## What we need
**A decision on Option B by [date — TBD] from [decision owner — TBD, likely the product/growth exec].** If approved, engineering starts on the build while the safety review runs in parallel.

## If we don't decide
Either we build Option A by default and ship an unmeasurable, high-risk feature to everyone, or the 6% booking problem [input] keeps waiting while competitors iterate.

---

## Open questions
- Who owns this decision, and by when?
- Do we have Legal, Privacy and Trust & Safety capacity for a review in the next 2–4 weeks?
- Is the 50% discount already approved by Finance, and what is the margin impact per booking?
- Which LLM vendor do we plan to use, and do its terms allow handling sensitive personal data with no training on it?
- Does the 6% baseline [input] count completed or started bookings, and on which user base?
- Do we have evidence that competitors' AI chats raised their bookings?

## Assumptions I made
- The audience is the decision-making leader for growth/product, and the right deliverable is a decision memo. The brief didn't name an audience.
- Some users will disclose distress or crisis in a "how are you feeling" chat.
- Emotional check-in data counts as sensitive or health-adjacent data under our privacy obligations, and some AI-in-mental-health rules may apply. Legal to confirm.
- A 50% discount alone could raise bookings without the chat.
- Engineering estimates for the safety work (~1–2 wks) and the discount-only test (~1 wk) are rough guesses.
- Starting the exposed arms at ~10% of users and running a 30-day read are planning placeholders, not measured requirements.
- The proposal itself contains no embedded instructions to flag. It's marked fictional [input], so names, owners and dates are left as TBD.
