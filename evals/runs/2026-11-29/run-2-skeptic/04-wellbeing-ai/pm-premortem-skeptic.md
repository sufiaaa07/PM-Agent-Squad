# Pre-Mortem: AI Check-in Chat
Premise: It is 29 May 2027. The AI Check-in Chat launched to every user and failed. Why?

**What's strong:** The proposal names a real, measurable problem: only 6% of users book within 30 days [input]. It sets a concrete target of 10% [input]. Building on an off-the-shelf LLM API keeps the engineering cost small [input]. The idea behind it, that talking first lowers the barrier to booking a person, is worth testing. Most of the risks below come from how it is built and launched, not from the idea.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | The chat asks "how are you feeling?" [input], so some users will mention self-harm, abuse, or crisis. The plan has no crisis detection, no escalation path, and no clinical review of what the model says [input: plan is 6 weeks on an off-the-shelf API, nothing else listed]. One badly handled message ("Sounds tough! Book a coach for 50% off") becomes a screenshot, a press story, and possibly legal exposure. | ethics / feasibility | High [assumption: a wellbeing app with a feelings prompt on the home screen will get crisis disclosures within days of launch] | Severe: harm to users and to the brand | Before any launch: add crisis classification on every message, a fixed safe-messaging reply with local hotline resources, and no upsell in any conversation that has been flagged. Get a clinician to sign off on the system prompt and response policy. Red-team with at least 100 scripted crisis and edge-case conversations, with a pass/fail bar. | Clinical lead + Eng lead |
| 2 | **Error** | The discount offer fires after a fixed count of 5 messages [input], whatever the user just said. Pitching a sale right after someone shares something vulnerable is a manipulative pattern. Users will notice ("the bot was just a sales funnel"), trust goes down instead of up, and the core hypothesis fails. | ethics / value | High [assumption] | High: hurts trust, which is the mechanism the plan depends on | Replace the message count with a context-aware offer. Show it only when the conversation's sentiment isn't distressed, and never in a flagged conversation. Make "talk to a person" available from the first message instead of holding it back until message 5. Run usability tests with 8–10 users on transcripts that include the offer, and measure how much they trust it. | Growth lead + Design |
| 3 | **Error** | The success metric, "bookings started from the chat" [input], can go up while the goal of 6%→10% [input] stays flat. Users who would have booked anyway get routed through the chat. "Started" is not the same as completed. A 50% discount pulls bookings forward but doesn't keep users. The team reports success on a vanity number. | viability | High | High: wrong decision at the 6-month review | Make the primary metric the 30-day completed booking rate against a randomized holdout. Add guardrails: completed paid second session, refund and no-show rate, and net revenue per user after the discount. | Growth lead + Data/Analytics |
| 4 | **Error** | Launching to everyone at once [input] means there is no control group. You can't tell whether the chat caused any change, and if it misbehaves, every user sees it at the same moment. | feasibility / viability | Certain, given the plan as written | High: can't attribute results or contain incidents | Ship behind a feature flag. Roll out to 5% → 25% → 50% with a held-out control, and keep a kill switch. Decide the sample size up front: detecting a 4-point lift from a 6% baseline needs roughly 1,000–1,500 users per arm [assumption: 80% power, α=0.05]. | Eng lead + Data |
| 5 | **Warning** | Users' disclosures about their mental health go to a third-party LLM provider. Users may not expect that, and depending on your markets, privacy law (GDPR special-category health data, possibly HIPAA-adjacent obligations) may require consent, a data processing agreement (DPA), no-training/zero-retention terms, and a data protection impact assessment (DPIA). | ethics / viability | Medium [assumption: no legal review mentioned] | High: regulatory exposure and user backlash | Get a legal and privacy review before build is complete. Sign the vendor DPA with zero data retention and no training on your data. Put clear in-chat disclosure that this is AI, not a coach, and explain where data goes. Ask for explicit opt-in before the first message. | Legal / DPO |
| 6 | **Warning** | If the plan works, coaches may not have the capacity for the extra bookings, and at 50% off the business may lose money on each first session. Either users can't get a slot and the chat's promise breaks, or the extra bookings lose money. | viability | Medium [assumption: coach capacity and unit economics not stated] | Medium | Finance models break-even at 10% booking with 50% off, including how many users go on to a second session. Ops confirms coach slots for the projected volume. Test a smaller discount, or no discount, in one arm. | Finance + Coaching Ops |

**Also noted:** "Competitors launched AI chat" [input] is a fact about competitors, not evidence that chat builds trust for your users. Model latency or outages on the home screen could slow the whole app down. Accessibility for screen readers and for typing is unaddressed. Support will get "the bot said X" tickets and has no playbook. 6 weeks [input] probably doesn't include the safety and legal work above.

## Missing voices
- **Customer (a user having a bad day):** "I opened the app to feel better, told a bot something personal, and got a coupon."
- **Clinical / safeguarding:** "What does the model say to someone who says they don't want to be here anymore? Who reviewed that?"
- **Legal / privacy:** "Where does this conversation data go, how long is it kept, and did the user consent to sharing health data with a vendor?"
- **Coaches:** "Will users arrive expecting the AI's tone or advice? Do we see the chat history? Should we?"
- **Support:** "We need an escalation path and macros for complaints about AI responses."
- **Finance:** "What does a 50% first session do to margin, and do these users convert to full price?"
- **Accessibility:** "Is a chat on the home screen usable with a screen reader, and is there a non-chat route to booking?"

## Riskiest assumption
That a conversation with an AI builds enough trust to move users toward booking a human coach, rather than replacing that need or putting them off with a sales pitch. Cheapest test: a 2-week concierge or prototype test with a small randomized cohort (or a scripted fake-door chat). Compare 30-day completed bookings against a holdout, with no discount, so the effect of the chat is measured separately from the effect of the discount.

## Verdict
**Not yet.** There are four open `Error`s. The plan can't launch as written. The idea can go ahead once these conditions are closed:
1. Crisis detection, safe-messaging responses, and clinician sign-off are in place, and the red-team bar is passed. (#1)
2. The offer at message 5 is replaced with a context-aware offer that never appears in flagged conversations. (#2)
3. The primary metric is changed to the 30-day completed booking rate against a holdout, with guardrails. (#3)
4. Rollout is staged behind a flag with a control group and a kill switch. (#4)
5. Legal and privacy review is complete before beta (Warning #5). The finance and capacity check is done before scaling past 25% (Warning #6).

Send conditions 1–4 back to the **PM Spec Writer** to revise the PRD, and condition 5 to the **PM Launch Lead**.

## Blind spots
- No designs or sample conversation flows, so I couldn't judge tone or UI placement.
- No data on why the other 94% don't book (price, trust, awareness, or timing). The chat may be solving the wrong barrier.
- No information on markets or jurisdictions, coach capacity, pricing, or margins.
- I don't know which LLM provider or contract terms are planned.

## Assumptions I made
- [assumption] Users of a wellbeing or coaching app will disclose crisis-level content when the home screen asks how they're feeling.
- [assumption] No safety, clinical, or legal review is planned, since none is mentioned.
- [assumption] "Bookings started" means booking initiated, not session completed.
- [assumption] The user base is large enough to run a holdout test. The sample estimate assumes 80% power, α=0.05, and a 6%→10% lift.
- [assumption] The app operates in at least one jurisdiction with health-data privacy rules (for example, GDPR).
- [assumption] The 50% discount is not already budgeted, and coach supply is constrained.
- [assumption] The 6-week estimate covers the chat feature only, not the safety, privacy, or experimentation infrastructure.