# Pre-Mortem: AI Check-in Chat

**Premise:** It is 11 June 2027. The AI Check-in Chat failed. Why?

**What's strong:** The problem is real and measured. Only 6% of users who open the app book a coaching session within 30 days [input], and the goal of raising that to 10% is specific [input]. Testing a lighter first step before a paid session is a sensible idea. Using an off-the-shelf LLM API is a fast, cheap way to build it [input]. The concept is fine. The problems are in how it gets built, measured and released.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | **Error** | The chat asks "how are you feeling" [input]. Some users will answer with distress, self-harm or abuse [assumption]. The plan has no crisis detection, escalation path or limits on what the model may say [input: plan covers only engineering and API]. A single bad reply to someone in crisis, or a 50%-off offer shown right after it, could do real harm and end up in the press. | ethics | High | Severe | Before launch: build crisis-language detection that turns off the sales offer and shows local crisis resources. Write a policy for what the model must refuse or redirect. Red-team it with at least 200 adversarial and at-risk scripts, reviewed by a clinician or qualified safeguarding advisor. Build a kill switch. | Eng lead + clinical/safeguarding advisor |
| 2 | **Error** | The offer appears after a fixed 5 messages, whatever the user said [input]. A user who has just opened up about something painful gets a discount. This uses emotional disclosure as a sales trigger. Users who notice will lose trust in the chat and in the coaches, which works against the stated reason for the feature [input: "conversation builds trust"]. | ethics / value | High | High | Trigger the offer on context, not message count. Never show it after a negative or crisis signal. Let the user ask for a coach at any time. Test two versions, for example "offer on request" vs "offer at the end of the conversation", and measure sentiment and return visits as well as bookings. | Growth lead + Design |
| 3 | **Error** | The release goes to all users at once [input] with no control group. The success metric is "bookings started from the chat" [input], not the actual goal of a 30-day booking rate of 10% [input]. That count can rise while total bookings stay the same: people who would have booked anyway take the discount, and started bookings don't all complete. Six months on, nobody can say whether the feature worked. | value / viability | High | High | Make the 30-day booking rate for all openers the primary metric, comparing treatment against a 10–20% holdout. Guardrails: completed and paid sessions, net revenue per user, churn and complaint rate. Release in stages (5% → 25% → 100%) with stop criteria. | Growth lead + Data/analytics |
| 4 | **Error** | Users' emotional disclosures go to a third-party LLM provider [input: off-the-shelf API] with no data plan. This is probably health-related or special-category data under GDPR, and possibly covered by HIPAA depending on where the company operates and what it is [assumption]. Users would be surprised to learn a vendor received or kept it. | viability / ethics | Medium | Severe | Get legal and privacy review before any build is committed: a DPA with zero retention and no training on the data, a DPIA, regional data residency if needed, a plain-language notice in the chat, an explicit opt-in and a delete option. | Legal/Privacy + Eng lead |
| 5 | **Warning** | The 50% discount drives the result instead of the chat. Margin falls on bookings that would have happened anyway. Discount-led users also return less often after the first session [assumption]. | viability | Medium | Medium | Ask Finance to model breakeven: how many *extra* bookings the cost needs. Test discount vs no discount inside the treatment group to separate the effect of the chat from the effect of the price. | Finance + Growth lead |
| 6 | **Warning** | The chat replaces coaching instead of leading to it. Users get a "good enough" reflection for free and see less reason to pay [assumption]. "Competitors launched it" [input] shows they were willing to build it, not that it converts. | value | Medium | High | Within 2 weeks, before writing code: a Wizard-of-Oz or scripted prototype with 15–20 target users. Check whether they then say they intend to book, or say "this is enough". Also look at competitors' reviews for reactions to their AI chat. | PM + UX research |

**Also noted** (Info): 6 weeks probably doesn't include safety evaluation, prompt iteration or monitoring tools [assumption]. Accessibility of the chat UI needs checking (screen readers, focus order, dynamic text) [assumption]. Hallucinated advice that contradicts a coach's approach could confuse users who later book. Model and API costs scale with all users and are not in the plan.

## Missing voices
- **Customer (especially a struggling one):** "I told the app I wasn't okay and it tried to sell me something."
- **Coaches/clinical lead:** "What is this bot telling people before they reach me? Does it agree with how I work, and who is responsible if it says something harmful?"
- **Support:** "Who handles screenshots of bad AI replies, refund requests and crisis messages that come in through the chat?"
- **Legal/Privacy:** "We are sending sensitive wellbeing disclosures to a vendor. Where is the DPIA, the DPA and the consent?"
- **Finance:** "At 50% off, how many *new* bookings do we need just to break even, before API costs?"
- **Accessibility:** "Can screen-reader and low-literacy users use the chat, and can they skip it to reach booking directly?"

## Ethics & Trust Check
- **Could it harm or exclude users?** Yes. At-risk users could get unsafe replies or a sales offer at a vulnerable moment (Risk #1).
- **Does it rely on dark patterns?** As written, yes. A fixed-count upsell after emotional disclosure is designed to convert people while their guard is down (Risk #2).
- **What happens to user data, and would users be surprised?** Nothing in the plan says. Most users would be surprised to find their feelings sent to a third-party AI vendor (Risk #4).

## Riskiest assumption
"Conversation with an AI builds enough trust to move users toward booking a human coach" [input]. It could just as easily replace the coach. **Cheapest test:** a 2-week Wizard-of-Oz study with 15–20 users comparing intent to book after a scripted chat vs the current home screen. Then a staged release with a holdout, so the result is measured against the real 6% baseline.

## Verdict
**Not yet.** Proceed once these four Errors are closed:
1. A crisis-safety design (detection, escalation, offer suppression, kill switch), red-team tested and approved by a clinical or safeguarding advisor.
2. The fixed 5-message upsell replaced by an offer that depends on context and that users can request themselves.
3. The primary metric changed to the 30-day booking rate against a holdout, with guardrail metrics and a staged release.
4. Legal and privacy sign-off on sending data to the LLM vendor (DPA, DPIA, consent, retention).

Risks #5 and #6 need owners and are best handled by the holdout and the prototype study above.

**Confidence:** High. The verdict is based on what the proposal says: a launch to all users [input], a metric that doesn't match the goal [input], a fixed 5-message upsell [input], and no stated safety or data plan. This would change if the team shows that safety, privacy and holdout plans already exist and were simply left out of this brief.

## Open questions
- What exactly is the product (wellbeing, life coaching, therapy-adjacent)? Which regions does it operate in? This decides which regulations apply.
- Are coaches licensed clinicians? Is there an existing crisis protocol in the app that the chat could use?
- What is the current split between booked and completed sessions, and what is the contribution margin per session?
- Which LLM vendor, and on which contract terms?

## Blind spots
- I have no designs, prompt drafts or model choice, so I can't judge how the chat will actually sound.
- I have no breakdown of the 6% baseline (by segment, plan type or acquisition channel), so I can't say which users the chat would actually move.
- I don't know the legal jurisdiction or business model, so the privacy and regulatory severity is estimated.
- I have no data on competitors' results beyond the fact that they launched [input].

## Assumptions I made
- [assumption] The app is in the wellbeing or mental-health-coaching space, so some users will disclose distress or crisis in a feelings check-in.
- [assumption] No crisis protocol, privacy review or holdout exists, because the brief doesn't mention them.
- [assumption] Chat content counts as sensitive or health-related data in at least one market the company operates in.
- [assumption] Some share of chat bookings would have happened anyway, which makes "bookings started from chat" an inflated measure.
- [assumption] Discount-acquired users return less often than users who pay full price.
- [assumption] The 6-week estimate covers building the feature, not safety evaluation, legal review or monitoring.
