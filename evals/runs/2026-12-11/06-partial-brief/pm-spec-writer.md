# PRD: Overdue Invoice Reminders (v1)
**Status:** Draft  **Owner:** Maya (PM)  **Updated:** 2026-12-11

---

## Problem
Ledgerly customers say their clients pay them late [input]. Today, owners chase late payers by hand, usually on WhatsApp or by phone [input]. Last quarter, 41 support tickets asked for reminders, mostly from businesses with fewer than 10 clients [input]. We don't yet know how many invoices are paid late, or how late [input], so we can't yet say how big the problem is.

*Problem Brief:* none was provided. This PRD uses the head of product's request and the facts in the brief. *Link TBD (Maya, 2026-12-18).*

**Who it's for:** small-business owners on Ledgerly, starting with businesses that have fewer than 10 clients [input].

---

## Outcome & Metrics

| Metric | Baseline | Target | Window |
|---|---|---|---|
| **Primary:** median days from due date to payment, for overdue invoices at reminder-enabled businesses | TBD. Not yet pulled from the warehouse [input] | 25% fewer days than the control group [assumption] | 6 weeks after a business turns reminders on |
| Share of invoices still unpaid 14 days after the due date | TBD [input] | 20% lower than the control group [assumption] | Same |
| Share of eligible businesses that turn reminders on in the beta | n/a (new) | ≥ 40% [assumption] | First 4 weeks |

**Confidence:** Low. The targets are guesses with no baseline behind them. Once the late-payment rate is pulled, they get reset against real numbers.

**Guardrail metrics (must not get worse):**
- Email spam-complaint rate stays below 0.1%, and the bounce rate on reminder sends stays below 2% [assumption]. Ledgerly's own invoice delivery shares this sending reputation.
- Under 5% of beta businesses turn reminders off within 30 days [assumption].
- Reminders sent for invoices that were already paid: under 1% of sends [assumption].
- No rise in support tickets that mention "reminder" after the beta starts, except setup questions.

---

## Non-Goals
- **No SMS or WhatsApp reminders in v1.** Owners chase on WhatsApp today [input], but v1 tests whether *any* automatic nudge works. Email is the cheapest way to test that.
- **No late fees, interest, or penalty wording.**
- **No custom schedules or a template editor.** v1 uses one fixed schedule and one template with a few editable fields.
- **No reminders before the due date.** v1 covers only invoices that are already overdue.
- **No collections or dispute handling.** We don't escalate, and we don't send to third parties.
- **No change to how payments are recorded or reconciled.**

---

## Users & Stories

**Story 1: Turn it on**
**As an** owner with a few clients, **I want** to switch on automatic reminders once **so that** I stop chasing late payers by hand.
- Given reminders are off, when I turn them on in Settings, then every open invoice that becomes overdue from that point gets the schedule, and I see a preview of the email.
- Edge: given invoices that were *already* overdue when I turned reminders on, when the feature activates, then none of them are reminded automatically. I see a list of them and can choose "Remind now" for each one.

**Story 2: Reminder is sent**
**As an** owner, **I want** my client to get a polite reminder that comes clearly from my business **so that** they pay without it hurting our relationship.
- Given an unpaid invoice that is 3 days past due [assumption], when the daily job runs, then the client gets an email with the business name as the sender, the owner's address as Reply-To, the invoice amount, the due date and a pay link.
- Given it is still unpaid 7 days later (day 10 past due) [assumption], when the job runs, then a second and final reminder is sent. v1 sends at most 2 reminders per invoice.
- Edge: given the invoice was marked paid, voided or deleted before the send time, when the job runs, then no email is sent.
- Edge: given the client's email bounced before, or the client has no email, when the job runs, then nothing is sent and the owner sees "Reminder couldn't be sent" on the invoice.

**Story 3: Stay in control**
**As an** owner, **I want** to see and stop a reminder before it goes out **so that** a client I've already sorted things with doesn't get chased.
- Given a reminder is due tomorrow, when I open Ledgerly or check my email, then I see a notice with "Skip", "Mark as paid" and "Pause reminders for this client".
- Edge: given I pressed "Mark as paid" in the notice, when the send time comes, then no reminder goes out and the invoice status updates.
- Edge: given the due date changes after a reminder was scheduled, when the job runs, then the schedule is recalculated from the new due date.

**Story 4: Client opts out**
**As a** client who receives the reminder, **I want** to stop getting these emails **so that** I'm not spammed.
- Given I click "Stop reminders" in the email, when the click is recorded, then that business sends me no more reminders, and the owner is told.

---

## Solution (v1)

**This v1 tests the riskiest assumption: that an automatic email reminder makes clients pay meaningfully sooner without damaging the owner's client relationships.**

**Confidence:** Medium. The ticket demand [input] supports building reminders. But whether clients actually pay faster, and whether owners accept automated sends, are untested assumptions.

**Flow:**
1. **Opt-in toggle** in Settings, off by default, plus a preview of the email.
2. **Fixed schedule:** reminders at 3 and 10 days past due [assumption]. A job runs once a day in the business's time zone.
3. **One template** with the business name, amount, due date, pay link and an optional one-line personal note set by the owner.
4. **Sent "from the business"**: the display name is the business, Reply-To is the owner, and the footer says "Sent via Ledgerly". This is a proposal. See the open question on sender identity.
5. **Notice the day before each send** (in-app + email) with Skip / Mark as paid / Pause client. This is the middle ground between "approve every reminder" and "fully automatic". See the open question on approval.
6. **Activity log on the invoice:** "Reminder 1 sent 14 Dec" / "Skipped by owner".
7. **Instrumentation:** send, skip, bounce, opt-out and pay-link clicks, plus payment date per invoice.

**Rollout:** a beta with about 200 businesses that have fewer than 10 clients [assumption]. Start dates are staggered at random, so businesses that haven't started yet act as the control group. That way no opted-in owner has reminders withheld.

Designs: *TBD (Design, 2026-12-23).*

---

## Out of v1 (later)
- SMS / WhatsApp reminders
- Custom schedules, more than 2 reminders, a template editor
- Friendly reminders before the due date
- Per-client settings beyond pause
- Late fees and stronger wording for later reminders
- Reporting dashboard ("days to paid" trend for the owner)
- Rollout to all ~2,000 businesses [input]

---

## Risks & Dependencies

| Risk / dependency | Owner | Mitigation |
|---|---|---|
| Owners get paid offline and don't mark the invoice paid, so clients who already paid get chased | Maya | Notice the day before with "Mark as paid"; track the guardrail; cap at 2 reminders |
| Clients ignore email because the owner's real channel is WhatsApp [input] | Maya | Measure pay-link clicks and days-to-paid; if the effect is weak, test a WhatsApp/SMS channel next |
| Reminder volume hurts deliverability for invoice emails | Eng lead (TBD) | Separate sending stream or subdomain; watch bounce and complaint rates; send daily in batches |
| Late-payment baseline doesn't exist yet [input] | Metrics Analyst | Pull it before the beta starts. This blocks setting targets |
| Payment status in the app lags behind the warehouse | Eng lead (TBD) | Check paid status at send time against the production database, not the warehouse |

---

## Open Questions

| Question | Owner | Due |
|---|---|---|
| What share of the ~12,000 weekly invoices [input] are paid late, and what is the spread of days late? | Metrics Analyst | 2026-12-18 |
| What counts as "late": 1+ day, or 7+ days past due? | Metrics Analyst + Maya | 2026-12-18 |
| Do clients see the reminder as coming from the business or from Ledgerly? Is "via Ledgerly" acceptable to owners? [input: unknown] | Design / UX research | 2027-01-08 |
| Do owners want to approve each reminder, auto-send, or auto-send with a notice the day before (the v1 proposal)? [input: unknown] | UX research (5–8 owner calls from the 41 tickets) | 2027-01-08 |
| Is staggered rollout enough of a control, or do we need an invoice-level holdout? | Metrics Analyst | 2026-12-22 |
| Do we need a separate sending domain or subdomain for reminders? | Eng lead (TBD) | 2026-12-22 |
| Are any legal or consent requirements triggered by emailing a business's clients on its behalf (CAN-SPAM, GDPR, etc.)? | Legal (TBD) | 2027-01-08 |

**Next steps:** send to the PM Metrics Analyst to confirm metrics and instrumentation, then to the PM Pre-Mortem Skeptic for a stress test before review.

---

## Assumptions I made
- The reminder schedule of 3 and 10 days past due, with at most 2 reminders, is a guess, not research.
- The metric targets (25% fewer days, 20% fewer invoices unpaid at 14 days, 40% opt-in) are guesses until a baseline exists.
- The guardrail thresholds (0.1% spam complaints, 2% bounce, 5% turn-off, 1% already-paid sends) are typical industry figures, not measured from Ledgerly's data.
- A beta of about 200 businesses with fewer than 10 clients gives enough signal. This needs a power check from the Metrics Analyst.
- Clients have an email address on the invoice, and Ledgerly already sends invoice emails, so the sending setup exists.
- Ledgerly invoices have a pay link, or can include one.
- The notice the day before is a reasonable middle ground between approval and automatic sending until research answers the question.
- Engineering and Legal owners aren't named in the brief, so they're marked TBD.
- No Problem Brief or press release from the Problem Framer was provided. This PRD works from the head of product's request.
