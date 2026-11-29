# Pre-Mortem: CSV export for the Ledgerly invoice list

**Premise:** It is 29 May 2027. This initiative failed. Why?

**What's strong:** This is a well-built plan. The problem is backed by real evidence: 140 requests [input], and 11 of 12 admins do this by hand every month [input]. There is a baseline for both success metrics [input], and the scope is tight with clear non-goals [input]. It reuses a service that is already in production [input]. Guardrails, flagged rollout, instant rollback, security review and support prep are all in place [input]. Most of the usual failure modes are already handled. What's left is about what happens *after* someone clicks the button.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | **The file exports fine but looks wrong in Excel.** Finance admins will open the CSV in Excel even though Excel format is a non-goal [assumption]. If the file is UTF-8 without a byte-order mark (BOM), non-ASCII customer names show up garbled. Dates and amounts may also be misread in regions that use a comma as the decimal separator, or a different date order. "Export" tickets then change topic ("my export is broken") instead of dropping below 5. | Usability | Medium [assumption] | Medium–High: directly threatens the ticket metric | **Test:** before the 10% stage, open a sample export in Excel (Windows and Mac) and Google Sheets, with a non-US locale and with invoices that include accented names and multiple currencies. Fix: add a UTF-8 BOM, use ISO dates, and output raw numbers with currency in its own column. Check what the payments-page export already does. | Eng lead |
| 2 | Warning | **CSV formula injection.** Invoice fields that customers or users control (customer name, memo, line description) and that begin with `=`, `+`, `-` or `@` run as formulas when the admin opens the file. Permissions were reviewed by security [input]. It isn't clear that cell escaping was covered too [assumption]. | Ethics / trust | Low–Medium [assumption] | High: a security incident in a finance tool | **Test:** ask security, or check the export service, to confirm that a leading `=`, `+`, `-`, `@`, tab or carriage return gets escaped. If the payments export already handles this, close the item. If not, add it before the 10% stage. | Security reviewer |
| 3 | Warning | **The emailed export for more than 10,000 rows sends invoice data outside the app's controls.** An attachment can be forwarded, sits in mailboxes indefinitely, and isn't covered by role permissions once it's sent. That conflicts with the spirit of "no PII beyond what the user can already see" [input]. | Viability (legal/trust) | Low–Medium [assumption] | Medium | **Decide:** send a time-limited, authenticated download link instead of an attachment. Only send it to the requesting user's verified address. Log each export (who, when, filter, row count). If the existing service already works this way, write that down and close the item. | PM + Security |
| 4 | Info | **The 10% week can't show whether the outcome moved.** One week at 10% is the right check for the guardrails (p95 load time, errors) [input]. It can't show the ticket or survey metrics. ~25 tickets a month × 10% × ¼ month ≈ 0.6 tickets [assumption]. | Value (measurement) | High | Low | No change to the rollout. Judge the 10% week on guardrails and export error rate only. Set an outcome read-out date (e.g., 60 days after 100%) and re-run the same 1-question survey with the same wording and the same audience as the 42-minute baseline. | PM |

**Also noted:**
- Check against the 12 interviews that the columns shown on screen are enough for reconciliation (e.g., invoice ID, payment date, status). If they aren't, the manual work only shrinks instead of going away, and "no new columns" becomes v1.1.
- Watch p95 for the export request and the emailed job separately. The 100 ms guardrail covers page load, not export latency.
- Note what happens when the filtered view is exactly 10,000 rows or close to it, and tell the user in the UI that the file will be emailed.

## Missing voices

- **Customer (finance admin):** "I open it in Excel and immediately pivot it. If dates or amounts come through as text, I'm back to fixing it by hand." (→ Risk 1)
- **Support:** This is covered: the help article and macro were reviewed [input]. They'd want a macro for "the emailed export never arrived," meaning spam filtering or the wrong address.
- **Legal / compliance:** They'd ask whether invoice data in email attachments fits customer data processing agreements, especially for EU accounts. (→ Risk 3)
- **Accessibility:** The button needs to be keyboard-reachable with a clear label. The "your export will be emailed" message needs to be announced to screen readers, not shown only as a silent toast.
- **Sales:** No concerns. This is an easy story for renewals. They will ask about Excel and scheduled exports, so the non-goals should be visible to them.
- **Finance (internal):** Low cost and an existing service. No concerns.

## Riskiest assumption

That a CSV with the on-screen columns, opened in Excel, is usable for reconciliation without cleanup. **Cheapest test:** send 3–5 of the interviewed admins a real export of their own data from staging and watch them reconcile with it (about 30 minutes each, before the 10% stage).

## Verdict

**Go.**

There are no open `Error` findings. Risks 1–3 are quick checks, and each could close in a day if the existing export service already handles it. They should be resolved during the 10% week, before moving to 100%. They don't block the 10% rollout because the flag gives instant rollback [input].

## Blind spots

- I had no access to the existing report-export service, so I can't tell whether it already handles encoding, escaping or emailed delivery safely. That is the main reason Risks 1–3 are Warnings and not closed.
- No designs, so I can't judge where the button sits, the over-10,000-rows message, or accessibility.
- No breakdown of the 140 requests by plan, region or locale, so I can't size the Excel/locale risk accurately.
- I don't know the response rate or sample size behind the 42-minute survey baseline.

## Assumptions I made

- [assumption] Most admins will open the CSV in Excel or Google Sheets, not a text editor or accounting import tool.
- [assumption] Some customers use non-US locales or non-ASCII names.
- [assumption] The security review covered permissions, not CSV cell escaping.
- [assumption] The emailed export for more than 10,000 rows is sent as an attachment, not as an authenticated link.
- [assumption] Ticket volume is spread evenly across accounts, so the 10% week will see under 1 export ticket.
- [assumption] Likelihood ratings are my estimates, not based on Ledgerly data.