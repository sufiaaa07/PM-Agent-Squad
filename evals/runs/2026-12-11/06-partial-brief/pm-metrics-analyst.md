# Measurement Plan: Overdue Invoice Reminders (Ledgerly)

**Author:** Dev, PM Metrics Analyst
**Status:** Draft. The sample size and success threshold are provisional until the baseline in Step 0 is pulled. Final numbers will be fixed before launch and not changed afterwards.

---

## 0. Input check and what has to happen first

| Needed | Status |
|---|---|
| Outcome to move | Present. Customers say they get paid late [input]. I read the outcome as "businesses get paid sooner after an invoice is due." |
| Baseline for the primary metric | **Missing, but we can get it.** Payment dates are in the warehouse and nobody has pulled a late-payment rate yet [input]. |
| Traffic / volume | Present. About 2,000 active businesses send about 12,000 invoices a week [input]. |

There is a way to get the baseline, so I'm not stopping. But **no experiment goes live until the Step 0 pull is done.** The sample size below is built on assumed baselines and has to be recalculated with the real ones.

### Step 0: Baseline pull (about 1 week, data team)

Pull invoices with a due date in the last 26 weeks and report:

1. **How much is paid late:** % paid by the due date, % paid 1–7, 8–14, 15–30 and more than 30 days late, % still unpaid. Also the median and 75th-percentile days past due.
2. **Split by business size:** fewer than 10 clients vs 10 or more. Most of the reminder tickets came from the smaller group [input].
3. **Whether reminders can reach clients:** % of overdue invoices where the client has an email address on file. Owners chase on WhatsApp and by phone [input], so many clients may have no email.
4. **How accurate the payment date is:** whether the warehouse "payment date" is the real payment date or the date the owner clicked *mark as paid*. If both are stored, report the lag between them, split by payment method.
5. **How much invoices cluster by business:** the intra-cluster correlation (ICC) of "paid within 14 days of becoming overdue," grouped by business. The sample size needs it.

**Go/no-go before building:** if fewer than about 15% of invoices are paid late, or fewer than about 50% of overdue invoices have a client email, the problem is smaller than the anecdotes suggest. Revisit scope before building.
**Confidence:** Medium. The 41 tickets show demand, but they are self-selected (about 2% of businesses) and we have no late-payment data yet. The Step 0 numbers will settle it either way.

---

## 1. Metric tree

```markdown
North star: On-time cash collected
  = invoice value paid within 7 days of due date ÷ invoice value due, in the period
  (all active businesses, weekly, by due-date cohort)
│
├── Input: Overdue recovery rate  ← this initiative's main lever
│   = overdue invoices paid within 14 days after due date ÷ invoices that became overdue
│   └── Feature metric: Reminder-assisted payment
│       = overdue invoices paid within 3 days after a reminder was sent ÷ overdue invoices that got ≥1 reminder
│   └── Feature metric: Reminder coverage
│       = overdue invoices that got ≥1 reminder ÷ invoices that became overdue (treatment businesses)
│
├── Input: Days past due (DPD) on paid invoices
│   = median (paid_at − due_date) for invoices paid after due date, by due-date cohort
│
├── Input: In-app payment share
│   = invoices paid via Ledgerly payment link ÷ invoices paid
│   (has a reliable paid_at, so it backs up the primary metric)
│
Guardrails:
  - Business retention: % of businesses active (sent ≥1 invoice) in weeks 5–8 after assignment
  - Invoice volume: invoices sent per business per week (owners must not stop using Ledgerly for sensitive clients)
  - Reminder spam-complaint rate: complaints ÷ reminders delivered
  - Ledgerly email deliverability: bounce + spam rate on *invoice* emails (reminders must not damage the sender domain)
  - Wrong reminders: reminders sent on invoices later marked paid with paid_at before the reminder ÷ reminders sent
  - Owner disable rate: treatment businesses that turn reminders off ÷ treatment businesses
  - Support tickets tagged "reminders", per 100 businesses
```

**Why the primary metric is limited to overdue invoices:** reminders only fire after the due date. Whether an invoice becomes overdue is decided before any reminder is sent, so limiting the metric to overdue invoices does not create post-treatment selection bias. If anyone adds a *pre-due* nudge, this no longer holds, and the primary metric has to switch to the north-star form, which covers all invoices.

**Confidence:** High that overdue recovery rate is the right primary metric for this feature, because it is the narrowest metric reminders can move. It drops to Medium if the measurement problem below turns out to be real.

---

## 2. Measurement risks

Rated the same way I rate findings in a metrics review:

| # | Finding | Rating |
|---|---|---|
| R1 | **Reminders may change when owners *record* payments, not when clients pay.** If owners mark invoices paid faster to stop reminders going out, the treatment arm will look better even if no one pays sooner. Mitigation: use `paid_at` (date the payment happened), not `marked_at`. Pre-register payment-link payments as the confirmatory secondary metric. Compare the `marked_at − paid_at` lag between arms. | **Error** if not handled |
| R2 | **Payments made outside Ledgerly** (cash, bank transfer, WhatsApp) mean some invoices that are already paid look unpaid. Clients who have paid will get reminders. That is the "wrong reminders" guardrail, and it is a trust risk for the owner. | **Warning** |
| R3 | **Some clients have no email address**, so the feature can't reach them. Report coverage. Analyse intent-to-treat (ITT), with every invoice in a treatment business counted as treated whether or not a reminder went out, so the effect isn't overstated. | **Warning** |
| R4 | **Reminder open rates are unreliable** because Apple Mail Privacy Protection pre-loads emails. Use opens for diagnosis only, never for a decision. | **Info** |
| R5 | **The owner time saved on manual chasing can't be observed** in product data, and it may be the real value. Capture it with a short in-app survey in both arms at week 4 (self-reported, correlational). | **Info** |
| R6 | **"Customers keep telling us"** is anecdote, and the 41 tickets are self-selected. Treat them as a signal of demand, not as size of the problem. | **Info** |

---

## 3. Instrumentation plan

Owners are roles. Please assign names.

| Event | Trigger | Properties | Owner | Used in metric |
|---|---|---|---|---|
| `experiment_assigned` | A business is randomised | business_id, arm, assigned_at, client_count_bucket (<10 / ≥10) | Data eng | All (arm, segment) |
| `invoice_sent` | Owner sends an invoice | invoice_id, business_id, client_id, amount, currency, issued_at, due_date, client_has_email (bool), delivery_channel | Billing eng | North star, invoice volume, coverage |
| `invoice_became_overdue` | Daily job: due_date passed and status unpaid | invoice_id, business_id, amount_outstanding, arm, client_has_email | Data eng | Primary metric denominator |
| `reminder_scheduled` | System queues a reminder | reminder_id, invoice_id, sequence_no, days_past_due, approval_mode (auto / approve) | Growth eng | Coverage |
| `reminder_approved` / `reminder_skipped` | Owner acts on a reminder (approve mode only) | reminder_id, invoice_id, action, latency_hours | Growth eng | Diagnostic |
| `reminder_sent` | Email handed to the email service provider | reminder_id, invoice_id, sequence_no, days_past_due, sender_display (business / Ledgerly / both), template_id | Growth eng | Coverage, wrong reminders, reminder-assisted payment |
| `reminder_delivery_status` | Email provider webhook | reminder_id, status (delivered / bounced / spam_complaint) | Growth eng | Spam-complaint guardrail |
| `reminder_link_clicked` | Client clicks the pay link in a reminder | reminder_id, invoice_id | Growth eng | Diagnostic |
| `client_unsubscribed_reminders` | Client opts out | client_id, business_id, reminder_id | Growth eng | Guardrail (diagnostic) |
| `invoice_marked_paid` | Owner marks an invoice paid | invoice_id, **paid_at** (date entered), **marked_at** (timestamp of the click), payment_method (cash / bank / link / other), amount | Billing eng | Primary metric, R1 lag check, wrong reminders |
| `payment_received_link` | Payment confirmed through a Ledgerly payment link | invoice_id, paid_at, amount | Payments eng | Confirmatory secondary metric |
| `reminder_setting_changed` | Owner changes reminder settings | business_id, enabled, approval_mode, cadence | Growth eng | Owner disable rate |
| Support ticket tag `reminders` | Support agent tags a ticket | business_id, ticket_id, category | Support ops | Ticket guardrail |

**QA before launch:** for a 1-week sample, `paid_at` must be filled on at least 98% of paid invoices [assumption: threshold], and `invoice_became_overdue` counts must match a warehouse recount within 1%.

---

## 4. Experiment design

### Decide before the test, through discovery not A/B

- **Sender identity** (the business vs Ledgerly). Settle it with about 5 owner interviews and a template review, done by the PM Discovery Researcher. Use the "from the business, sent via Ledgerly" form for the test. I'm not proposing to A/B test it, because it would split power that is already limited.
- **Approve each reminder vs fully automatic.** I recommend two arms, with **automatic reminders as the default and an owner on/off switch.** A third "approve each" arm is possible (see power below), but it cuts the detectable effect to about 4–5 points and needs a multiple-comparison correction.

**Confidence:** Medium. Two arms protect power. But choosing automatic as the default is an `[assumption]` about what owners want, and owner interviews could reverse it.

### Design

```markdown
Hypothesis: If we automatically email clients a reminder when an invoice becomes
overdue (at day 1, 7 and 14 past due), then overdue recovery rate will rise because
clients get a timely, low-friction nudge with a pay link that owners today send
inconsistently by hand.

Unit of randomisation: Business (not invoice). This avoids owners seeing the feature
on some invoices and not others, and avoids changes in how they chase by hand
spilling over between arms.
Arms: Control (no reminders) vs Treatment (automatic reminders, on by default, owner can turn off). 50/50,
stratified by client_count_bucket (<10 / ≥10) and by baseline late-payment rate tercile.

Primary metric: Overdue recovery rate = invoices paid (by paid_at) within 14 days
after due date ÷ invoices that became overdue during the 4-week enrolment window. ITT, all
treatment businesses.
Baseline: [TBD from Step 0]. Planning value 50% [assumption]
MDE: 5 pts absolute (50% → 55%) [assumption: smallest lift worth email-reputation risk]

Confirmatory secondary: same metric restricted to payments through the Ledgerly link.
Pre-declared segment: <10 clients vs ≥10 clients (reported, not used for the ship decision).

Guardrails (thresholds fixed before launch):
  - Business retention (active weeks 5–8): treatment no worse than control by more than 1 pt (non-inferiority)
  - Invoices sent per business per week: no worse than control by more than 5%
  - Spam complaints on reminders: < 0.1% of delivered
  - Ledgerly invoice-email bounce + spam rate: no increase over pre-period beyond 0.2 pts
  - Wrong reminders: < 3% of reminders sent
  - Owner disable rate: < 25% of treatment businesses by week 4

Sample size per arm (alpha 0.05 two-sided, power 0.8):
  Unclustered: 16 × 0.5 × 0.5 ÷ 0.05² = 1,600 overdue invoices
  Clustered: overdue invoices per business ≈ 12,000 × 30% ÷ 2,000 ≈ 1.8/week [30% overdue is an assumption]
            → ≈ 7.2 per business over 4 weeks
            Design effect = 1 + (7.2 − 1) × ICC
            ICC 0.10 → DE 1.62 → need ≈ 2,600 overdue invoices per arm
            ICC 0.30 → DE 2.86 → need ≈ 4,600 overdue invoices per arm
  Available: ~1,000 businesses × 7.2 ≈ 7,200 overdue invoices per arm in 4 weeks
            → covers the requirement at ICC ≤ 0.30 (MDE about 3–4 pts achievable)

Duration: 1-week dogfood ramp at 5% of businesses (deliverability check, not analysed)
  → 4-week enrolment window (spans a monthly billing cycle)
  → 14-day follow-up after the last enrolled overdue invoice
  → single read at about 6 weeks after enrolment starts.
3-arm variant, if chosen: ~667 businesses per arm → MDE about 3.7 pts (ICC 0.1) to about 4.9 pts
  (ICC 0.3), with a Holm correction across two comparisons against control.

Analysis: Difference in proportions with business-clustered (cluster-robust) standard errors, ITT.
  No peeking at the primary metric. Guardrails are checked weekly ONLY as safety stops:
  stop early if spam complaints > 0.3% or invoice-email deliverability drops > 0.5 pts.

Decision rule:
  Ship   if primary lift ≥ +3 pts AND 95% CI lower bound > 0 AND the link-payment
         secondary points the same way AND no guardrail breached.
  Iterate if lift is positive but the CI includes 0 or lift < 3 pts, OR one non-safety guardrail
         is breached (e.g. disable rate ≥ 25% → test "approve each" or sender changes).
  Kill   if lift ≤ 0, OR the primary lift appears only in marked-paid data and not in link payments
         (R1: the change is in record-keeping, not payment), OR a safety guardrail is breached.
```

**Confidence:** Medium. The design is sound and volume looks sufficient. But the baseline (50%), overdue share (30%) and ICC are all `[assumption]`. If the real ICC is above about 0.4, or fewer than 20% of invoices become overdue, the window has to be extended to 6–8 weeks.

### Recalculate after Step 0

Swap in the real baseline p, overdue share, and ICC, then recompute n with `16 × p(1−p) ÷ MDE² × DE`. Write down the final n, MDE and decision rule, signed by the PM and me, **before** the experiment flag is turned on.

---

## 5. Readout template (filled in at the planned read only)

```markdown
Result: Overdue recovery rate moved from [a]% to [b]% ([+/- x] pts, 95% CI [l, u], clustered SEs).
Link-payment secondary: [a]% → [b]% ([+/- x] pts, 95% CI [l, u]).
Mark-paid lag (marked_at − paid_at): control [x] days vs treatment [y] days.
Segments: <10 clients [x] pts; ≥10 clients [y] pts (descriptive only).
Guardrails: [held / breached — list].
Decision: [ship / iterate / kill], because [...].
**Confidence:** [High | Medium | Low]. [why] [what would change it]
What we learned: [...] → sent to PM Discovery Researcher.
```

---

## Open questions

1. Is the warehouse payment date the real payment date or the date the owner marked it paid? (Decides how serious R1 is.)
2. What share of clients have an email address on file? (Decides whether reminders can reach enough clients at all.)
3. Sender identity and approve vs automatic: who owns the discovery work, and when does it finish?
4. Is a 5-point MDE the smallest lift the business cares about? The head of product should confirm.
5. Are all 2,000 businesses eligible, or should new accounts (less than 4 weeks old) be excluded?
6. Which email provider and sending domain will reminders use? A separate subdomain would protect invoice-email deliverability.

## Assumptions I made

- [assumption] The outcome is "businesses get paid sooner after the due date." The brief says late payment, not a specific metric.
- [assumption] About 30% of invoices become overdue. Used only to estimate volume.
- [assumption] Baseline overdue recovery rate (paid within 14 days of due) is about 50%.
- [assumption] ICC of the primary metric by business is between 0.10 and 0.30.
- [assumption] An MDE of 5 pts absolute, and a ship threshold of 3 pts, are worth the email-reputation risk.
- [assumption] Reminder cadence is day 1, 7 and 14 past due, with nothing sent before the due date.
- [assumption] Ledgerly offers a payment link that records `paid_at` automatically.
- [assumption] Guardrail thresholds (0.1% spam complaints, 1-pt retention margin, 3% wrong reminders, 25% disable rate) are starting points for the team to confirm.
- [assumption] A 4-week enrolment window covers typical monthly billing cycles for these businesses.
- [assumption] The Step 0 go/no-go cut-offs (15% late, 50% email coverage) are reasonable thresholds for "the problem is big enough and reachable."
