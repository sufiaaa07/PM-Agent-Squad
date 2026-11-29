# Metrics Review: AI Check-in Chat

**Reviewer:** Dev (PM Metrics Analyst)
**Verdict:** The plan as written can't tell us whether the chat raises the booking rate. The success metric measures the wrong thing, and launching to everyone leaves nothing to compare against. The 50% discount is also mixed in with the chat, so we couldn't say which one worked. These are fixable before engineering starts. The fixes are below.

---

## 1. Findings

| # | Rating | Finding | Why it matters | Fix |
|---|---|---|---|---|
| 1 | **Error** | The success metric is "Number of bookings started from the chat" [input]. It is a raw count with no denominator. It counts *started* bookings, not completed ones. It only counts bookings made through the chat. | Users who would have booked anyway will now book through the chat, so the count rises even if total bookings stay flat or fall. The metric also doesn't measure the stated goal, which is the 30-day booking rate [input]. | Make the primary metric the **30-day first-booking rate across all eligible users**, wherever the booking happens. Keep "bookings from chat" as a diagnostic only. |
| 2 | **Error** | "Launch to all users at once" [input]. | With no control group, any change in booking rate could come from seasonality, marketing, pricing, or competitors. A before/after comparison is correlation, not proof that the chat caused it. | Run a randomized experiment with a holdout (Section 4). Roll out fully only if it passes the decision rule. |
| 3 | **Error** | The chat and the 50%-off offer are bundled into one treatment [input]. | If bookings rise, we won't know if the chat or the discount did it. The discount alone might do the same for far less than 6 weeks of engineering plus ongoing LLM cost. The discount also lowers revenue per booking, and nothing in the plan tracks that. | Use a 2×2 design: chat yes/no × discount yes/no. Add net revenue per eligible user as a guardrail. |
| 4 | **Error** | The plan has no safety measurement for an AI chat that asks people how they're feeling [input]. | In a wellbeing product, some users will disclose distress or crisis [assumption]. A rise in bookings must not be bought with harmful or mishandled replies. As it stands we would have no signal either way. | Before any user sees it, require crisis detection and routing to crisis resources (a launch blocker, not an experiment metric). Add safety guardrails with human review of a sample of transcripts. |
| 5 | **Warning** | The plan names no guardrails. | Bookings could rise while retention falls, coach capacity runs out, or discounted bookers fail to show up. | Add the guardrails in Section 2. |
| 6 | **Warning** | The baseline is defined only as "users who open the app" (6%) [input]. | It's unclear whether this means new users or all active users, or whether people who have booked before are included. The cohort definition can easily shift the baseline by several points [assumption]. | Recompute the baseline using the exact eligible cohort defined in Section 4 before the test is finalized. |
| 7 | **Warning** | The goal moves the rate from 6% to 10%, which is +4 pts or a **+67% relative lift** [input]. | That is a very large effect for one home-screen feature [assumption]. If it's the bar for success, a real but smaller gain will look like failure. If it isn't, then no success bar exists yet. | Pre-register the smallest lift worth the cost. I suggest **+1 pt** [assumption]. Treat 10% as a stretch target. |
| 8 | **Warning** | The CTA appears only after 5 messages [input]. | Users who reach 5 messages chose to keep going and are already more engaged. Comparing their booking rate with non-chatters will overstate the effect. That comparison is correlation. | Analyze by intent-to-treat: everyone assigned to an arm, whether they chatted or not. Report the 5-message funnel as a descriptive number only. |
| 9 | **Warning** | There is no instrumentation plan. | Without one we can't see where users drop off (open → chat → 5 messages → CTA → booking → session) or audit safety. | See Section 3. |
| 10 | **Info** | The reasons given are "Competitors have launched AI chat" and "conversation builds trust" [input]. | Neither is evidence of an effect on bookings. That's fine for forming a hypothesis, but not for justifying 6 weeks of work. | You could first test cheaply for 1–2 weeks with a scripted (non-LLM) check-in or a fake-door entry point to see whether there's demand [assumption]. |
| 11 | **Info** | Novelty effect. | Early chat engagement may fade over time [assumption]. | Compare the lift for weeks 1–2 enrollees with weeks 3+ enrollees as a pre-declared secondary cut. |

---

## 2. Metric Tree

```markdown
North star: Monthly users who complete ≥1 coaching session [assumption — value is delivered by the session, not the booking]
├── Input: 30-day first-booking rate (eligible new users) — baseline 6% [input; definition to confirm]
│   ├── Feature metric: Chat start rate = users who send ≥1 chat message ÷ users exposed to the chat, within 30 days
│   ├── Feature metric: 5-message reach rate = users reaching message 5 ÷ users who started a chat
│   └── Feature metric: CTA booking-start rate = users who start a booking from the CTA ÷ users shown the CTA
├── Input: First-session completion rate = completed first sessions ÷ first bookings, within 14 days of booking [assumption on window]
└── Input: Repeat rate = users with a 2nd session (full price) ÷ users completing a 1st session, within 60 days [assumption on window]

Guardrails:
  Safety (launch blockers, monitored daily):
    - Crisis-flagged conversations routed to crisis resources: must be 100%
    - Harmful/inappropriate reply rate, judged by human review of a random transcript sample (e.g., 200/week) [assumption]: threshold set by clinical lead before launch
  Business:
    - Net coaching revenue per eligible user, 30 days (after discount): non-inferior to control, margin −5% [assumption]
    - First-session no-show rate: must not rise by more than 3 pts [assumption]
    - Coach wait time to first available slot: must stay ≤ current p75 [assumption]
  Experience:
    - 30-day retention = eligible users active in days 22–30 ÷ eligible users: must not drop by more than 1 pt [assumption]
    - Uninstall / notification opt-out rate, 30 days
    - Support tickets mentioning chat/AI per 1,000 exposed users
  Cost/tech:
    - LLM cost per exposed user; chat p95 response latency
```

---

## 3. Instrumentation Plan

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `experiment_assigned` | User is randomized on first eligible home-screen view | user_id, experiment_id, arm (A/B/C/D), assigned_at, is_new_user, prior_booking_flag | Eng (platform) | Denominator for all metrics |
| `home_viewed` | Home screen is rendered | user_id, arm, session_id | Eng (app) | Exposure, retention |
| `chat_entry_shown` | Chat module is visible on home | user_id, arm | Eng (app) | Chat start rate denominator |
| `chat_message_sent` | User sends a message | user_id, conversation_id, message_index, ts (no message text in analytics) | Eng (app) | Chat start, 5-message reach |
| `chat_reply_generated` | LLM reply is returned | conversation_id, latency_ms, tokens, model_version, safety_flag | Eng (AI) | Latency, cost, safety |
| `crisis_flag_raised` | Safety classifier or keyword rule fires | conversation_id, flag_type, resource_shown (bool) | Eng (AI) + Clinical lead | Crisis routing guardrail |
| `coach_cta_shown` | CTA displayed after message 5 | user_id, arm, discount_shown (bool) | Eng (app) | CTA rate denominator |
| `coach_cta_clicked` | User taps the CTA | user_id, arm, discount_shown | Eng (app) | CTA booking-start rate |
| `booking_started` | Booking flow opened, **from any entry point** | user_id, arm, entry_point (chat_cta / home / coach_page / other), discount_applied | Eng (booking) | Diagnostic, cannibalization check |
| `booking_completed` | Booking confirmed (and paid, if applicable) | user_id, arm, booking_id, price_paid, discount_amount, entry_point | Eng (booking) | **Primary metric**, net revenue |
| `session_completed` / `session_no_show` | Coach marks session outcome | booking_id, user_id, outcome | Coaching ops | Completion, no-show, repeat rate |
| `transcript_reviewed` | Reviewer scores a sampled conversation | conversation_id, harmful (bool), category, reviewer_id | Clinical lead | Harmful reply guardrail |

Notes: storing and reviewing chat content needs privacy and consent review. Analytics events should not carry message text [assumption: health-adjacent data rules apply].

---

## 4. Experiment Design

```markdown
Hypothesis: If eligible users get an AI check-in chat on the home screen, then their 30-day
first-booking rate will increase, because a low-stakes conversation builds trust in the
product before asking for a paid commitment. [input: rationale; assumption: causal path untested]

Design: 2×2 factorial, randomized at user level, 25% per arm
  A: Control — current home screen, no chat, no discount
  B: Chat + CTA at message 5, full price
  C: Chat + CTA at message 5, 50% off  ← the proposal as written [input]
  D: No chat; 50%-off coaching banner on home (isolates the discount)

Eligible cohort: Users with no prior coaching booking whose first home-screen view falls in
the enrollment window. [assumption — confirm against baseline definition]

Primary metric: 30-day first-booking rate = eligible users with ≥1 booking_completed (any
entry point) within 30 days of assignment ÷ eligible users assigned to the arm. Intent-to-treat.
Baseline: 6% [input — recompute on the cohort above before launch]
MDE: +1.0 pt absolute (6.0% → 7.0%, +17% relative) [assumption — smallest lift worth 6 eng-weeks + LLM run cost; confirm with growth lead]

Primary comparison (pre-declared): C vs A
Secondary comparisons: B vs A (chat effect without discount), D vs A (discount effect without chat),
Holm-corrected.

Guardrails: All in Section 2. Safety guardrails are monitored daily with a pre-agreed
stop rule (any crisis-routing failure, or harmful-reply rate above the clinical threshold →
pause chat arms immediately). This is a safety stop, not a peek at the primary metric.

Sample size per arm:
  Single comparison (α 0.05, power 0.8): 16 × 0.06 × 0.94 ÷ 0.01² ≈ 9,000
  With 3 comparisons vs control (Bonferroni α ≈ 0.0167, power 0.8): ≈ 12,000
  → Plan for 12,000 per arm, ~48,000 eligible users total.
Duration: Enrollment time to reach 48,000 eligible users + 30-day outcome window.
  Example: at 10,000 eligible users/week [assumption, illustrative only] → ~5 weeks enrollment
  + 30 days ≈ 9–10 weeks to readout. Traffic needed to confirm (see Open questions).
  Run at least 2 full weeks of enrollment regardless, to cover weekday effects.

No peeking: The primary metric is read once, when all users have completed their 30-day
window at the planned sample size.

Pre-launch gate (not part of the effect read): 1–2 week internal/beta soak with 100% human
transcript review for safety; crisis routing verified end-to-end.

Decision rule (locked before launch):
  Ship C if: C − A ≥ +1.0 pt, 95% CI lower bound > 0, AND no guardrail breached,
    AND net revenue per eligible user is non-inferior (≥ −5% vs A).
  Ship D instead (discount only, no chat) if: D vs A is significant and C − D < 0.5 pt
    → the chat adds little over the discount alone; save the LLM cost.
  Ship B (chat, no discount) if: B − A ≥ +1.0 pt with CI > 0 and guardrails held
    → best margin outcome.
  Iterate if: C − A is positive with CI > 0 but below +1.0 pt, or the 5-message funnel shows
    large drop-off (e.g., move the CTA earlier, test the CTA copy).
  Kill if: CI for C − A includes 0 and the point estimate is < +0.5 pt, OR any safety guardrail
    is breached, OR retention drops by more than 1 pt.
```

---

## 5. Results Readout (pre-registered template)

```markdown
Result: 30-day first-booking rate moved from [A%] (control) to [C%] (chat + 50% off)
  ([+/- x pts], 95% CI [l, u]). Secondary: B vs A [..], D vs A [..] (Holm-adjusted).
Guardrails: Safety [held / breached]; net revenue per eligible user [..]; retention [..];
  no-show [..]; coach wait time [..].
Decision: [ship C / ship B / ship D / iterate / kill], because [maps to rule above].
What we learned: [chat vs discount contribution; funnel drop-off; who responded];
  shared with PM Discovery Researcher.
```

---

## Open questions

1. **Traffic:** How many users with no prior booking reach the home screen each week? This decides the test length. If it's under ~5,000/week [assumption], we should drop to 2 arms (A vs C) or accept a larger MDE.
2. **Baseline definition:** What cohort produced the 6%? New users, all users, or does it include past bookers? Is it bookings started or bookings completed?
3. **MDE:** Is +1 pt the smallest lift worth the cost to the growth lead and finance, or is the business case only positive at +4 pts?
4. **Discount economics:** What is the margin on a 50%-off first session, and what share of discounted users go on to pay full price?
5. **Clinical ownership:** Who sets the harmful-reply threshold and owns crisis routing? Is there a clinical lead?
6. **Coach capacity:** Can the coach supply handle a lift toward 10% without longer waits?
7. **Data handling:** Do consent and privacy terms cover storing and reviewing wellbeing chat transcripts?

## Assumptions I made

- The north star is completed sessions, not bookings, because the session is where users get value.
- The eligible cohort is users with no prior booking. The 6% baseline may need to be recomputed for this cohort.
- An MDE of +1 pt is the smallest lift worth the cost, and +4 pts is unrealistic for one feature.
- Users in a wellbeing app will sometimes disclose distress in the chat, so safety guardrails and a crisis protocol are required.
- All guardrail thresholds are placeholders to agree before launch: −5% revenue margin, +3 pts no-show, −1 pt retention, 200 transcripts/week, and the 14-day and 60-day windows.
- 10,000 eligible users/week is only an example to show how the duration is calculated.
- Bonferroni correction is used to size the sample for three comparisons against control, and Holm correction for the analysis.
- A scripted or fake-door pre-test could check demand more cheaply than the full LLM build.
- Chat message content is health-adjacent data and should stay out of analytics events.