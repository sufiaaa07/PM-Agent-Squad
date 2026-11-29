# Decision: Should we ship the AI Check-in Chat to all users as proposed?

**Recommendation:** Don't ship it as proposed. Approve a **4-week staged pilot with safety guardrails and a holdout group** (Option B). The proposal sends a sales offer to people right after they share how they feel, has no crisis handling, launches to everyone at once, and measures a number that can rise even if overall bookings don't.

---

## What the proposal says

- **Feature:** A friendly AI chat on the home screen asks how the user is feeling and offers a short reflection. After 5 messages it shows "Talk to a coach. Book your first session for 50% off." [input]
- **Problem:** Only 6% of users who open the app book a coaching session within 30 days. [input]
- **Reasoning:** Competitors have launched AI chat, and the growth lead believes conversation builds trust and leads to bookings. [input] We have no data yet on whether that's true for our users. [assumption]
- **Goal:** Raise the 30-day booking rate from 6% to 10%. [input]
- **Plan:** 6 weeks of engineering on an off-the-shelf LLM API, launched to all users at once. [input]
- **Success metric:** Number of bookings started from the chat. [input]

## Why not as proposed

| Issue | Why it matters |
|---|---|
| **The metric doesn't match the goal** | "Bookings started from chat" [input] counts bookings that are merely started, and bookings people would have made anyway that just moved to a new entry point. The goal is the 30-day booking rate across all users [input]. Chat bookings could go up while the overall rate stays at 6%. |
| **The offer comes right after emotional disclosure** | The upsell appears after 5 messages [input], whatever the user said. Someone describing real distress would get a discount offer. That risks users' trust and our reputation, and it is ethically questionable for a wellbeing product. [assumption] |
| **No crisis handling** | Nothing in the brief covers what happens if a user mentions self-harm or a crisis. [input: not mentioned] A general-purpose LLM writing "reflections" with no clinical guardrails can give harmful or inappropriate replies. [assumption] |
| **Sensitive data goes to a third party** | Emotional check-ins are likely health-related data. Sending them to an outside LLM API [input] may trigger privacy and regulatory duties (for example GDPR special-category data, depending on where we operate). We haven't checked this yet. [assumption] |
| **Everyone gets it at once** | With a full launch [input] we can't tell whether the chat changed booking behaviour, and any failure hits every user. |
| **We can't tell which part worked** | The chat and the 50% discount ship together. If bookings rise, we won't know if the discount alone would have done it. [assumption] |

## Options considered

| Option | Pros | Cons | Cost | Reversible? |
|---|---|---|---|---|
| **A. Ship as proposed** | Fastest to market. Matches competitors. [input] | Safety, privacy and trust risks. We can't measure the effect on the 6%→10% goal. Every user is exposed. | 6 weeks of engineering [input] | Partly. The feature can be switched off, but harm to users or our reputation can't be undone. |
| **B. Staged pilot with guardrails (recommended)** | Measures the real goal against a holdout. Limits who is exposed. Includes crisis handling. Tests the chat and the discount separately. | Slower. Needs clinical, legal and privacy review. | Roughly 6 weeks of engineering, plus about 2 weeks of review work done alongside it, plus a 4-week pilot [assumption] | Yes, because exposure is small and controlled |
| **C. Test the discount alone first, no chat** | Cheap and fast. Shows whether price is the real barrier. No AI risk. | Doesn't answer the competitor pressure. Doesn't test the idea that conversation builds trust. | About 1–2 weeks [assumption] | Yes |

### What Option B includes

1. **Crisis safeguards:** detect risk language, stop the chat, show crisis resources, and never show the offer in that session. A clinical lead reviews the prompts and responses before launch.
2. **The offer depends on context, not a message count.** Show it only when the conversation suggests coaching would help, and let the user dismiss it.
3. **Privacy and legal review** of sending check-in data to the LLM vendor before any user sees the feature.
4. **Pilot with about 10% of users in three groups:** (a) no chat and no offer, as the holdout, (b) the offer alone, (c) chat plus offer. [assumption]
5. **Primary metric:** 30-day booking rate compared with the holdout. **Guardrail metrics:** sessions where risk was flagged, user complaints, uninstalls and opt-outs, and how many started bookings are actually completed.
6. **Decision point after 4 weeks:** scale up, change course, or stop.

## What we need

**Approval to run Option B in place of a full launch, from [decision owner, TBD] by [date, TBD].**

## If we don't decide

Engineering starts the 6-week full-launch plan [input] as written. That means building a feature we can't evaluate against the 6%→10% goal, with untested crisis, privacy and trust risks affecting every user.

---

## Open questions

- **Who makes this decision, and by when?** The brief doesn't say. I need both before this memo can be sent.
- **Who is reading this?** I wrote it for product and executive leadership. If it's going to the growth lead or engineering, the framing should change.
- Do we already have crisis or escalation procedures and a clinical advisor we can use?
- Which countries do we operate in, and what has legal said, if anything, about health data and outside AI vendors?
- Is 50% off the first session already tested or used anywhere else in the funnel?
- Which competitors launched AI chat, and do we know whether it worked for them?

## Assumptions I made

- The audience is product and executive leadership, and the decision is whether to approve the proposal as written.
- The 6-week estimate doesn't include safety, clinical or privacy work.
- Emotional check-in data probably counts as sensitive or health-related data under the rules that apply to us.
- An LLM with no guardrails can produce harmful replies to users in distress.
- Showing the offer after disclosure could damage trust, and the chat's effect can't be separated from the discount's unless we test them apart.
- A 10% pilot split into three groups gives enough traffic to see a change of about 4 percentage points within 4 weeks. Data science needs to confirm this.
- Option B costs about 6 weeks of engineering plus about 2 weeks of review alongside it, then a 4-week pilot. Option C costs about 1–2 weeks.