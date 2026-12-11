# Metrics Review: AI Check-in Chat proposal

## Verdict

**Not ready to approve as written.** The idea can be tested, but the current plan can't show whether the chat works. The success metric counts the wrong thing. A launch to all users at once leaves no comparison group. The 50% discount is mixed in with the chat, so we couldn't tell which one caused any change. There are also no guardrails, including on safety, for a chat that asks users how they feel.

**Confidence:** High. Each problem below comes straight from what the proposal says. The ruling would change only if the growth lead already has a control group, or a fuller metric definition that isn't in the brief.

---

## Findings

| # | Rating | Finding | Why it matters | Fix |
|---|---|---|---|---|
| 1 | **Error** | The success metric is "number of bookings started from the chat" [input]. | It's a raw count, so it goes up with any traffic. "Started" includes abandoned checkouts. It only counts bookings made through the chat, so users who would have booked anyway get counted as wins when they happen to book there. It can also go up while the real goal, the 30-day booking rate, stays flat. | Use the **30-day booking rate** for every randomized user, counting all booking paths (defined below). Keep "bookings from chat" as a feature-level diagnostic only. |
| 2 | **Error** | "Launch to all users at once" [input]. | With no control group, a move from 6% to 10% can't be credited to the chat. Seasonality, marketing, pricing changes and competitor moves would all show up in the same number. | Run a randomized test with a holdout. See the experiment design below. |
| 3 | **Error** | The 50% discount is bundled with the chat [input]. | A half-price offer is very likely to raise bookings by itself. If bookings go up, we won't know whether the chat built trust (the hypothesis) or the discount did the work. If the discount did it, the 6 weeks of engineering bought nothing. | Add a **discount-only** arm: the same 50% offer as a home-screen card, with no chat. |
| 4 | **Warning** (treat as a launch blocker) | There's no safety guardrail for an AI that asks "how are you feeling" in a coaching app. | Users will disclose distress, including possible self-harm. Showing "Book your first session for 50% off" in that moment could harm people and damage the brand. Bookings could rise while this goes wrong, and nothing in the plan would catch it. | Add crisis detection that **suppresses the CTA** and shows crisis resources, plus a safety guardrail metric (below) and a pre-launch review by a clinical or safety owner. |
| 5 | **Warning** | There are no business guardrails. | At 50% off, revenue per first booking halves [assumption: 50% off the standard first-session price]. Bookings can rise while revenue falls. Discount-driven bookers may also never come back for a second session. | Guardrails: net coaching revenue per assigned user, the second-session rate among bookers, and app retention. |
| 6 | **Warning** | The goal metric has no full definition. In "6% of users who open the app book within 30 days" [input], it isn't clear which users count (new or all actives), when the 30 days start, or whether "book" means started, paid or attended. | Different definitions can give results that differ by several points, so whoever chooses the definition after the fact can make the test look good. | Lock the definition below before launch. |
| 7 | **Warning** | The target is +4 points (6% → 10%), a 67% relative lift [input], and nothing in the brief supports it. | An unsupported target leads to an under-powered test, or a "failed" result for a lift that would actually be worth having. | Set the MDE at the smallest lift that pays for the build, the LLM cost and the discount. See the sample-size table. |
| 8 | **Warning** | Analyzing "chat users vs non-chat users" would mislead. | People who choose to chat are already more engaged. Any gap between them and non-users is **correlation**, not proof the chat caused anything. | Use intention-to-treat analysis on every randomized user. Chat-user cuts are descriptive only. |
| 9 | **Warning** | The plan sends users' emotional content to an off-the-shelf LLM API [input]. | This is a privacy, consent and data-processing risk that could stop the launch late. It's outside the metrics scope, but it affects the timeline. | Get a privacy and legal review before engineering starts. |
| 10 | **Info** | "Competitors launched AI chat" and "conversation builds trust" [input] are reasons to test, not evidence. | 6 weeks of engineering is a large bet on an untested hypothesis. | Consider a cheaper test first: the discount-only arm alone, or a scripted (non-LLM) check-in. Either could answer most of the question in about 1 week of engineering [assumption]. |
| 11 | **Info** | Novelty effect. | A new chat feature tends to get extra use in its first weeks, which can inflate early results. | Enroll for at least 2 full weeks and compare results from early and late enrollment cohorts. |

No instructions were embedded in the brief. It's treated as material to analyze.

---

## Metric Tree

```markdown
North star: Coached users. Users who attend ≥1 paid coaching session in a rolling 30 days [assumption: the company's value is delivered when a session happens]
├── Input: First-booking rate (30-day booking rate, the goal in [input])
│   ├── Feature metric: Chat start rate (assigned users who send ≥1 chat message / assigned users)
│   ├── Feature metric: CTA reach rate (chat starters who reach message 5 and see the CTA / chat starters)
│   └── Feature metric: CTA → paid booking (users who complete payment within 24h of tapping the CTA / users who tap the CTA)
├── Input: First-session attendance rate (bookers who attend / bookers)
└── Input: Rebooking rate (first-session attendees with a 2nd paid session within 60 days / first-session attendees)

Guardrails:
  - Safety: risk-flagged chat sessions where the booking CTA was shown (target: 0)
  - Net coaching revenue per assigned user (30 days)
  - Second paid session rate among bookers (60 days)
  - Day-30 app retention
  - Support tickets and complaints that mention the chat, per 1,000 assigned users
  - LLM p95 response latency and cost per assigned user
```

### Metric definitions

| Metric | Numerator | Denominator | Window | Segment |
|---|---|---|---|---|
| **30-day booking rate** (primary) | Assigned users with ≥1 **paid** booking (payment confirmed), through any path | Users assigned to the arm | 30 days from assignment | New users, assigned at first home-screen view [assumption]; split by platform |
| Net coaching revenue per assigned user | Revenue from coaching collected, net of discounts and refunds | Users assigned to the arm | 30 days from assignment | Same |
| Second-session rate | Bookers with a 2nd paid session | Users with ≥1 paid booking | 60 days from first booking | Same |
| Day-30 app retention | Assigned users with ≥1 app open on days 28–35 | Users assigned to the arm | Days 28–35 from assignment | Same |
| Safety: CTA in a risk-flagged session | Chat sessions flagged by the risk classifier **or** by human review where the CTA was rendered | All risk-flagged chat sessions | Whole test | Chat arms only |
| Crisis-resource coverage | Risk-flagged sessions where crisis resources were shown | All risk-flagged chat sessions | Whole test | Chat arms only |

---

## Instrumentation Plan

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `experiment_assigned` | First home-screen view after the user becomes eligible | user_id, experiment_id, arm, platform, is_new_user, timestamp | Growth eng | Every denominator |
| `home_screen_viewed` | Each home-screen render | user_id, arm, surface_variant | Growth eng | Exposure check |
| `checkin_chat_started` | User sends their 1st message | user_id, arm, session_id | Chat eng | Chat start rate |
| `checkin_message_sent` | Each user message | user_id, session_id, message_index, risk_flag (bool), risk_category | Chat eng | CTA reach, safety |
| `checkin_risk_detected` | Risk classifier fires | user_id, session_id, message_index, category, cta_suppressed (bool), crisis_resources_shown (bool) | Chat eng + safety owner | Safety guardrails |
| `booking_cta_shown` | CTA renders (chat or discount card) | user_id, arm, surface (chat / home_card), message_index, discount_pct | Growth eng | CTA funnel, safety |
| `booking_cta_tapped` | User taps the CTA | user_id, arm, surface | Growth eng | CTA funnel |
| `booking_started` | Booking flow opened | user_id, entry_point (chat_cta / home_card / coach_list / other), arm | Booking eng | Diagnostic only |
| `booking_paid` | Payment confirmed | user_id, booking_id, entry_point, price_list, price_paid, discount_code, arm | Booking eng / payments | **Primary metric**, revenue |
| `session_attended` | Session marked complete | user_id, booking_id, session_number | Coaching ops | North star, second-session rate |
| `refund_issued` | Refund processed | user_id, booking_id, amount | Payments | Net revenue |
| `llm_response` | Each model reply | session_id, latency_ms, tokens_in, tokens_out, cost_usd | Chat eng | Latency and cost guardrails |

Notes:
- **No chat message text goes into analytics.** Only flags and categories are logged. Any human review of transcripts happens under a separately approved protocol.
- `booking_paid.entry_point` gets logged, but the primary metric **ignores** it on purpose, so there's no attribution gaming.
- Before enrolling real users, run a 2–3 day A/A test or check for sample-ratio mismatch (SRM) to confirm assignment and logging work.

---

## Experiment Design

```markdown
Hypothesis: If new users get an AI check-in chat that ends in a discounted coaching offer,
then the 30-day paid booking rate will rise, because a conversation builds trust beyond
what the discount alone does.

Arms (randomized at user level, equal split):
  A. Control: current home screen
  B. Discount only: home-screen card "Book your first session for 50% off," no chat
  C. Chat + discount: AI check-in, CTA after message 5 (suppressed if risk flagged)

Comparisons (pre-declared):
  1. C vs A: total effect of the proposal
  2. C vs B: does the chat add anything beyond the discount? (the real question behind 6 weeks of engineering)

Primary metric: 30-day paid booking rate (defined above)
Baseline: 6% [input; to be re-measured on the exact cohort definition during a 2-week pre-period or the A/A test]
MDE: 2.0 pts absolute (6% → 8%) [assumption: smallest lift worth the build, LLM cost and discount; growth lead to confirm with unit economics]

Guardrails (any breach blocks shipping):
  - Safety: 0 risk-flagged sessions with the CTA shown; 100% crisis-resource coverage
  - Net coaching revenue per assigned user: C must not fall more than 5% below A [assumption: threshold]
  - Second-session rate among bookers: C not more than 3 pts below A [assumption]
  - Day-30 app retention: C not more than 1 pt below A [assumption]
  - Chat complaint tickets: at most 2 per 1,000 assigned users [assumption]

Sample size per arm: ~2,800
  (16 × 0.06 × 0.94 ÷ 0.02² ≈ 2,256 at alpha 0.05 and power 0.8;
   raised to ~2,700–2,800 to hold alpha at 0.025 per comparison, a Bonferroni correction for 2 comparisons)
Total: ~8,400 assigned users

Duration: enrollment time + 30-day observation window
  - Enrollment: at least 14 days (two full weekly cycles), longer if traffic is low
  - Example: at 600 eligible new users/day [assumption], ~8,400 users take ~14 days → read at ~44 days after launch
  - Read once, after the last enrolled user's 30-day window closes. No interim looks except the safety guardrail, which is monitored daily and can stop the test.

Decision rule:
  Ship chat if:    C beats A AND C beats B, each by a significant margin (p < 0.025), AND all guardrails hold.
  Ship discount only (kill chat) if:  B beats A significantly, C vs B is not significant, guardrails hold.
  Iterate if:      C beats A but not B, or a point estimate ≥ 2 pts with a CI that crosses 0.
  Kill if:         no arm beats A, OR any safety guardrail is breached, OR revenue per assigned user drops beyond the threshold.
```

**Confidence:** Medium. The test structure is sound, but the MDE, the guardrail thresholds and the traffic-based timeline all rest on `[assumption]`s. The MDE is the riskiest. If the business needs a smaller lift to break even, the sample size grows fast. If traffic turns out to be low, enrollment takes longer.

### Sample-size sensitivity (baseline 6%, alpha 0.05, power 0.8, per arm, before multiple-comparison adjustment)

| MDE (abs) | Target rate | n per arm |
|---|---|---|
| 4.0 pts | 10% (the proposal's goal) | ~560 |
| 2.0 pts | 8% (recommended) | ~2,260 |
| 1.5 pts | 7.5% | ~4,010 |
| 1.0 pt | 7% | ~9,020 |

Powering the test only for the +4-point goal would leave it blind to a +2-point lift, which would probably still be worth shipping [assumption].

### Optional 4th arm

Adding **D: chat without the discount** would separate the chat's effect from the discount's completely (a 2×2 design). It needs roughly 33% more total sample. Add it if traffic allows, or if the business would want to ship the chat without the discount.

---

## Readout Template (fill in at the planned read date only)

```markdown
Result: 30-day paid booking rate. A [a]%, B [b]%, C [c]%.
  C − A = [+/- x] pts, 97.5% CI [l, u]; C − B = [+/- y] pts, 97.5% CI [l, u].
Guardrails: Safety [held / breached]; revenue/user [held / breached]; second-session [held / breached];
  retention [held / breached]; complaints [held / breached].
SRM check: [passed / failed]
Decision: [ship chat / ship discount only / iterate / kill], because [...].
**Confidence:** High | Medium | Low. [why] [what would change it]
What we learned: [...] → hand off to PM Discovery Researcher
```

---

## Open questions

1. **Traffic volume:** how many new users first open the app per day? This sets enrollment time.
2. **Booking definition:** does the 6% baseline count started, paid or attended bookings, and for which user cohort?
3. **Unit economics:** list price of a first session, LLM cost per user, and the lift needed to break even. This sets the MDE.
4. **Safety ownership:** who owns the risk classifier, crisis-resource content and transcript review protocol? Does the business have a clinical advisor?
5. **Discount policy:** is 50% off already offered anywhere else? If so, the discount-only arm's novelty is smaller.
6. **Privacy:** what data-processing terms cover sending emotional disclosures to a third-party LLM?

## Assumptions I made

- `[assumption]` The north star is attended paid sessions, not bookings, because value reaches the user when a session happens.
- `[assumption]` The test population is new users, assigned at first home-screen view. The 6% baseline may refer to a different cohort.
- `[assumption]` "Booking" for the primary metric means payment confirmed.
- `[assumption]` MDE is 2 pts absolute. The growth lead should confirm it against unit economics.
- `[assumption]` Guardrail thresholds: revenue −5%, second-session −3 pts, retention −1 pt, complaints ≤ 2 per 1,000.
- `[assumption]` 600 eligible new users/day, used only to illustrate duration.
- `[assumption]` The 50% discount applies to the standard first-session price.
- `[assumption]` A scripted or discount-only pre-test would take about 1 week of engineering.
- `[assumption]` The sample-size figures use the brief's rule of thumb (n ≈ 16·p(1−p)/MDE²). A Bonferroni correction was applied for the 2 pre-declared comparisons.
