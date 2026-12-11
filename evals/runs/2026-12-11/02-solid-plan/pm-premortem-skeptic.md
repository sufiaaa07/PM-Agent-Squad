# Pre-Mortem: CSV Export for the Invoice List (Ledgerly)

Premise: It is June 11, 2027. This initiative failed. Why?

**What's strong:** This is a well-built plan, and it's hard to find serious failure modes in it.

- **Demand is real.** There were 140 requests in 6 months, and 11 of 12 interviewed admins do this by hand every month. [input]
- **The baseline is measured.** Median reconciliation time is 42 minutes. [input]
- **v1 is tightly scoped,** with clear non-goals. [input]
- **It reuses an export service** that is already in production on the payments page. [input]
- **Rollout is safe:** behind a flag, with instant rollback. [input]
- **The guardrails make sense.** [input]
- **Support and security** have already reviewed it. [input]

The risks below are about details, not the direction.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | **CSV formula injection.** Fields that customers or their clients can edit (client name, invoice memo, reference) may start with `=`, `+`, `-` or `@`. When a finance admin opens the file in Excel or Sheets, the cell runs as a formula. The security review covered *permissions* [input]. It isn't clear that it covered how the *output* is encoded. [assumption] | Ethics / feasibility | Low–Med | High (security incident in a finance tool) | **Test:** check whether the payments-page export service already escapes leading formula characters. If it doesn't, add a prefix or quoting step and a unit test before the 10% ramp. This takes about half a day. | Eng lead + security |
| 2 | Warning | **The file opens but doesn't help reconciliation.** "Same columns shown on screen" [input] may mean display formatting, such as `$1,234.00`, local-format dates, or status badges. In that case amounts land as text, so `SUM` and `VLOOKUP` fail. Accented client names can also garble in Excel without a UTF-8 BOM. Admins would still have to clean the data by hand, so reconciliation time barely moves. [assumption] | Value / usability | Medium | Medium (misses the time-saved outcome; tickets shift from "how do I export" to "export is broken") | **Test:** before the ramp, export a real 500-row view and open it in Excel (Windows and Mac) and Google Sheets. Amounts should be numbers, dates should be ISO or unambiguous, and the file should be UTF-8 with a BOM. Watch the first-week tickets for formatting complaints. | PM + eng |
| 3 | Warning | **Large exports have no upper limit, and the export service is shared.** Exports over 10,000 rows are emailed [input], but the plan sets no ceiling. One account exporting several years of invoices, or many admins exporting on the 1st of the month, could queue up behind payments exports or slow them down. | Feasibility | Low–Med | Medium (hurts an existing feature that isn't part of this launch) | Set a hard ceiling or chunking rule for emailed exports. Make sure invoice jobs can't starve payments jobs: separate queue or per-account rate limit. Add an alert on export queue depth. During the 10% week, check whether the email is a signed, expiring link or an attachment. | Eng lead |
| 4 | Info | **The 10% week can't read the ticket metric.** At about 25 tickets a month [input], 10% of accounts for one week means 0–1 tickets. That's noise. Whether "<5/month" was met can only be judged about 4–6 weeks after reaching 100%. | Viability | High | Low | No change needed. Judge the 10% week on errors, p95 load time and export success rate. Set a date for the ticket and survey readout about 6 weeks after full rollout. | PM |

**Also noted:**
- The button needs a keyboard focus state and an accessible label. Large exports need a confirmation message that screen readers announce ("We'll email your file").
- Filtered exports should say in the file or filename which filter was applied, so admins don't reconcile a partial list by mistake.
- People who answer the in-app survey may be keener than average. Compare the before and after answers from the same group, not overall averages.

## Missing voices
- **Customer (finance admin):** "I need amounts as numbers and an invoice ID I can match against my bank feed. If I have to reformat it, I'll keep copying by hand." (See risk 2.)
- **Support:** Covered. Support has reviewed the article and macro. [input] They'll want a known-issues line for "my export hasn't arrived by email."
- **Legal / data protection:** Emailed files put invoice data in inboxes, where Ledgerly can't revoke it. An expiring link is safer than an attachment, and Ledgerly should check this fits its data-retention commitments. [assumption]
- **Sales / finance:** Nothing notable. There are no pricing or packaging changes. [input]
- **Accessibility:** Minor. See "Also noted."

## Riskiest assumption
The columns already on screen, exported as-is, are enough for monthly reconciliation without manual cleanup. **Cheapest test:** send 3–5 of the interviewed admins a sample CSV made from their own data with the existing payments export service. Ask them to try their normal reconciliation with it. This takes about 2 days and no new build.

## Verdict
**Go.** No findings are rated Error. Risks 1–3 are cheap checks that should be done during the 10% week, before going to 100%. They don't block the start.
**Confidence:** High. The demand, scope, reuse, review and rollback plan are all backed by evidence in the brief, and none of the open items needs a redesign. If the export service turns out not to escape formula characters, risk 1 becomes an Error that must be fixed before *any* exposure, which would make this "Go with conditions."

## Blind spots
- I haven't seen the designs or the actual column list, so I can't tell whether amounts and dates are exported as raw values or as display text.
- I can't see how the existing export service is built: whether it escapes formula characters, how its queue works, or whether it sends a link or an attachment.
- I can't see what the security review covered beyond permissions.
- I have no data on the size of the largest accounts' invoice lists.

## Open questions
- Does the payments-page export already handle formula injection and UTF-8 encoding?
- Is the email for large exports an attachment or an expiring authenticated link? What's the maximum export size?
- Are the 140 requests [input] spread across many accounts, or concentrated in a few large ones?

## Assumptions I made
- [assumption] The security review focused on role permissions and didn't look at how the CSV output is encoded.
- [assumption] Some on-screen columns use display formatting, such as currency symbols and local date formats.
- [assumption] Some invoice text fields can be edited by customers or their clients, so they could contain formula characters.
- [assumption] The report-export service uses one shared queue for payments and invoices.
- [assumption] The owners are role-based suggestions (PM, eng lead, security). The brief names no individual owners.
- [assumption] The 6-month premise date of June 11, 2027 is based on today's date.
