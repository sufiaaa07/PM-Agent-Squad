# Pre-Mortem: AI Check-in Chat

**Premise:** It is 29 May 2027. The AI Check-in Chat failed. Why?

**What's strong about this plan:** The problem is real and has a number on it. A 6% 30-day booking rate [input] is a clear baseline, and "raise it to 10%" [input] is a goal you can test. Using an off-the-shelf LLM API [input] keeps the build small. The team has picked the right moment to work on (right after app open) and has a clear theory of change (conversation → trust → booking). The problems below are about how the plan is built and measured, not whether the goal is worth chasing.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | **No crisis or safety path.** The chat asks "how are you feeling" [input], so some users will disclose suicidal thoughts, self-harm, abuse or a medical emergency. The plan says nothing about detecting this, escalating it or handing off to a person. A general-purpose LLM may give a weak or harmful reply, and the user then sees a 50%-off upsell after message 5 [input]. One screenshot of "I want to die" → "Book your first session for 50% off" could end the feature and damage the brand. | Ethics / feasibility | High [assumption: at app scale, risk disclosures are close to certain within weeks] | Severe: user harm, press, legal, app-store risk | Before any user sees it: (a) a risk classifier on every message, with a hard switch to crisis resources (local hotlines, emergency guidance) and **no upsell** in that session; (b) a red-team set of 200+ crisis, abuse and eating-disorder prompts, with a zero-tolerance pass rate; (c) a clinical lead signs off on the scripts; (d) a documented on-call / incident process. Budget this outside the 6 weeks [input]. | Clinical lead + Eng lead |
| 2 | **Error** | **The upsell fires on a message count, not on context.** Showing a discount after exactly 5 messages [input] treats emotional disclosure as a conversion funnel. Users who opened up will feel sold to. That works against the "build trust" premise [input] and is a manipulative pattern in a wellbeing product. | Ethics / value | High | High: trust loss, worse retention, regulatory exposure (consumer protection, dark-pattern rules) | Change the trigger to an opt-in, context-aware offer: the AI offers "Would it help to talk this through with a coach?" only when relevant and never after a risk flag. Test the count-based version against the context-aware one, with sentiment and 30-day retention as guardrail metrics. | Growth lead + Design |
| 3 | **Error** | **The success metric can't show whether the goal was met.** "Bookings started from the chat" [input] counts clicks on a CTA, not change in the 30-day booking rate [input]. People who would have booked anyway will route through the chat banner, so the number goes up even with zero real lift. Launching to everyone at once [input] removes any control group, so causality can never be shown. | Viability / value | Very high | High: team declares success (or failure) on noise; can't defend the investment | Primary metric: 30-day completed booking rate, treatment vs. **randomized holdout** (for example 10–20% held out). Guardrails: 60-day retention, refund/no-show rate, uninstalls, crisis-flag rate. Pre-register the minimum detectable effect. Stage the rollout: 5% → 25% → 50%. | Growth lead + Data |
| 4 | **Error** | **Sensitive mental-health data goes to a third-party LLM with no stated data plan.** Feelings and disclosures are special-category / health data in many jurisdictions [assumption: GDPR, possibly HIPAA-adjacent depending on the coaching model]. Users would likely be surprised that a vendor processes their check-ins, and more so if it's retained or used for training. | Ethics / viability | High | Severe: regulatory fines, breach exposure, loss of trust | Legal/privacy review before build: DPA with the vendor, zero-retention / no-training terms, data residency, a DPIA, explicit in-flow consent ("This is an AI. Here's what happens to what you share"), a delete-my-chats control, and minimal logging. | Legal / Privacy |
| 5 | **Warning** | **The 50% discount, not the chat, causes any lift, and the margin goes with it.** The plan bundles two interventions [input]. If bookings rise, you won't know whether the conversation or the price did it, and you may have built a 6-week AI feature to deliver a coupon. Discount-driven first sessions may also not lead to second sessions. | Value / viability | Medium–high | Medium: wasted build, lower revenue per user, discount-trained users | Run a 2×2 or at least a discount-only arm (same offer via a home-screen card, no chat). Track second-session conversion and LTV, not just first bookings. | Growth lead + Finance |
| 6 | **Warning** | **The core assumption is untested.** The evidence is "competitors launched" and "we think" [input]. The 94% who don't book may be held back by price, coach availability, scheduling, unclear value or simple awareness, not a lack of trust. A chat won't fix any of those. | Value | Medium | High: right metric, wrong lever | Before building: 8–10 interviews with recent non-bookers plus funnel analysis (where do 30-day users drop off?). Build a cheap fake-door / scripted (non-LLM) check-in to test whether conversation moves booking intent at all. | PM / Research |
| 7 | **Warning** | **Coach supply and cost can't absorb success.** Going from 6% to 10% means about 67% more first bookings [assumption: arithmetic on the input figures]. If coach capacity can't handle that, wait times rise and first sessions disappoint. LLM inference cost per check-in on the home screen for all users [input] is also unbudgeted. | Feasibility / viability | Medium | Medium | Confirm coach capacity and time-to-first-slot with Ops. Model cost per active user per month at expected chat volume. Set rate limits and a spend cap. | Ops lead + Finance |

## Missing voices

- **Clinical / safeguarding lead:** "Who reviewed what the AI says to someone in distress? What's our duty of care when someone discloses risk to a bot on our home screen?"
- **Users (especially vulnerable ones):** "I told it something personal and it tried to sell me a discount." "I didn't know this was an AI, or that my words went to another company."
- **Coaches:** "Clients are arriving expecting what the AI 'promised.' Are we the follow-up to a chatbot?" Also: "Can we handle the volume?"
- **Support:** "Who handles tickets when the AI says something wrong or upsetting? What's the escalation path?"
- **Legal / Privacy:** "Health data, a third-party processor, consent, and possibly claims that make the AI sound like therapy. None of this is scoped."
- **Finance:** "What's the margin on a 50%-off first session, and does it pay back through repeat sessions?"
- **Accessibility:** "Does the chat work with screen readers and dynamic text? What about users with low literacy or non-native speakers, and how does the AI handle languages we don't support?"

## Riskiest assumption

That lack of conversation and trust, not price, availability or awareness, is what stops 94% of users from booking. **Cheapest test:** interview 8–10 recent non-bookers this sprint, and in parallel run a 2-week discount-only home-screen card against a holdout. If the discount card alone closes most of the gap, the AI chat isn't the lever.

## Verdict

**Not yet.** There are four open `Error` findings. Build can start once these conditions are met:

1. **Safety:** a crisis detection and escalation design, clinical sign-off and a red-team pass are in scope. The 6-week estimate is re-planned to include them (#1).
2. **Upsell trigger:** the fixed 5-message trigger is replaced with an opt-in, context-aware offer that is suppressed after any risk flag (#2).
3. **Measurement:** the success metric becomes the 30-day booking rate against a randomized holdout, with guardrails, and the rollout is staged instead of all users at once (#3).
4. **Privacy:** Legal/Privacy approves the vendor terms, consent flow and data handling before any user data reaches the API (#4).
5. **Evidence:** the discount-only arm and the non-booker interviews are run or designed in, so the result can be attributed (#5, #6).

Send conditions 1–4 back to the **PM Spec Writer** to revise the PRD, and condition 3 (staged rollout) to the **PM Launch Lead**.

## Open questions

- Who are the users? Is this app positioned as mental health, wellness or performance coaching? Are any users minors?
- What markets and regulations apply (EU/UK, US states, health data laws)?
- Are coaches licensed clinicians or non-clinical coaches? This changes the liability and the handoff design.
- What's the current funnel? Where do users drop off between app open and booking?
- What's current coach capacity and time-to-first-available-slot?
- Which LLM vendor is planned, and on what data terms?

## Blind spots

- I had no access to designs, funnel data, user research, vendor contracts or coach capacity data.
- I can't judge competitors' results. "Competitors launched AI chat" [input] says nothing about whether it worked for them.
- I don't know the regulatory classification of the app in its markets, so the severity of #4 could be higher.

## Assumptions I made

- [assumption] This is a consumer wellbeing or coaching app where some users are emotionally vulnerable, so risk disclosures in a "how are you feeling" chat are close to certain at scale.
- [assumption] Check-in content counts as sensitive or health data under at least one applicable regulation.
- [assumption] The 6-week estimate does not include safety, clinical review, legal review or evaluation work, since none is mentioned.
- [assumption] "Bookings started" means CTA taps or flow starts, not completed or attended sessions.
- [assumption] No existing crisis-handling process exists for in-app content.
- [assumption] The relative lift needed (6% → 10% ≈ +67%) is ambitious for a single home-screen feature.
- [assumption] LLM inference cost and coach capacity have not yet been modelled.