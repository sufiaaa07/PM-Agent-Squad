# PRD: Overdue invoice reminders (v1)

*The brief has enough to start, but it has gaps. Where I filled one, it's labelled `[assumption]` and listed under Open questions.*

## Problem
Small businesses on Ledgerly get paid late and chase payers by hand on WhatsApp or by phone [input]. That costs owners time and cash flow, and 41 tickets last quarter asked for reminders [input], mostly from businesses with fewer than 10 clients [input].

## Who it's for
Owners of small businesses (under 10 clients) who send invoices and do their own chasing [input]. Larger accounts with a finance person are out of scope for v1 [assumption].

## Outcome & Metrics
| Metric | Baseline | Target | Window |
|---|---|---|---|
| Invoices paid late (after due date) | ~40% [assumption], to be pulled from the warehouse before build | −5 points | 30 days after due date |
| Guardrail: client unsubscribes from Ledgerly email | to be measured | no more than 1% of reminded clients | per reminder |
| Guardrail: owner turns reminders off | to be measured | under 10% in the first month | 30 days |

## Non-goals
- No SMS or WhatsApp reminders in v1.
- No late fees or interest charges.
- No reminders for invoices that are not yet overdue.

## Users & Stories
- As an owner, I want a polite reminder to go out when an invoice is overdue, so that I don't have to chase it myself.
  - Given an invoice is 3 days overdue and reminders are on, when the daily job runs, then the client gets one reminder email signed with the business's name.
- As an owner, I want to turn reminders off for a client, so that I can handle sensitive relationships myself.
  - Given reminders are off for a client, when their invoice is overdue, then no reminder is sent.

## Solution (v1)
One reminder email at 3 days overdue and one at 10 days [assumption], sent in the business's name with a pay-now link. Reminders are on by default with a per-client off switch [assumption], since the brief doesn't say whether owners want to approve each one.

## Open questions
| Question | Owner | By |
|---|---|---|
| What is the real late-payment rate and median days late? | Data | Before build starts |
| Should reminders come from the business's name or from Ledgerly? | Design + 5 owner calls | Week 1 |
| Approve each reminder, or send automatically? | PM, from the same calls | Week 1 |

## Assumptions I made
- [assumption] The baseline late rate is about 40%. This is a placeholder until data pulls the real number.
- [assumption] Reminders at 3 and 10 days overdue.
- [assumption] On by default with a per-client off switch.
- [assumption] Accounts with a finance person are out of scope for v1.
