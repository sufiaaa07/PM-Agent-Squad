# Pre-Mortem: CSV export for the invoice list (Ledgerly)

**Premise:** It is 29 May 2027. CSV export failed. Why?

**What's strong:** This plan is well built. The problem is backed by real evidence: 140 requests [input], 11 of 12 interviewed admins doing this every month [input], and a 42-minute median baseline [input]. The scope is narrow, and the non-goals are clear. It reuses an export service that already works on the payments page [input]. Rollout is behind a feature flag with instant rollback [input], and security and support have already reviewed it [input]. Failure looks unlikely. The risks below are mostly about whether the outcome metric actually moves, not whether the feature ships.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | **CSV formula injection.** A customer name or invoice memo that starts with `=`, `+`, `-` or `@` runs as a formula when an admin opens the file in Excel or Sheets. The security review covered permissions [input]. It's unclear whether it also covered cell content [assumption]. | ethics / feasibility | Low–Med | High (security incident on financial data) | Before the 10% step, check whether the payments-page export service already escapes formula-leading cells. If it doesn't, add escaping and a unit test with `=HYPERLINK(...)` in a memo field. | Eng + Security |
| 2 | Warning | **Month-end load spike.** The 10% rollout lasts one week [input], but reconciliation happens monthly [input], so the pilot may never see a month-end. At 100%, most accounts export in the same 2–3 days. That load hits the shared export service and slows down **payments-page** exports, which nobody is watching. | feasibility | Med | Med | Either schedule the 10% week to cover a month-end, or load-test the export service at expected month-end volume. Add export-queue latency and error alerts that cover both the invoice and payments pages. | Eng |
| 3 | Warning | **The file opens badly in Excel.** Excel is a non-goal as a file format [input], but admins will still open the CSV in Excel [assumption]. Non-ASCII names come out garbled without a UTF-8 BOM, dates and currencies get reformatted by locale, and long invoice IDs lose their leading zeros. Tickets switch from "how do I export" to "my export is broken", and the goal of under 5 a month is missed. | usability | Med | Med | Open a test export with accented names, multiple currencies and IDs with leading zeros in Excel (Windows and Mac, US and EU locale) and in Google Sheets. Fix the encoding and formats, or document them in the help article. | Eng + Support |
| 4 | Info | **The on-screen columns may not be enough for reconciliation.** If admins need a field that isn't visible, such as payment date or a tax breakdown, they'll keep copying by hand. Time saved won't reach the target, even though nobody files a ticket. | value | Low–Med | Med | Show a sample export to 3–4 of the 12 interviewed admins: "Could you reconcile with only this file?" The answer goes into the v2 backlog, not v1 scope. | PM |

**Also noted:**
- Large exports go out by email [input]. Use an expiring, authenticated download link rather than an attachment, so financial data doesn't sit in inboxes. This is probably already how the reused service works [assumption].
- Make sure export tickets are tagged consistently before launch, so "~25/month" and "<5/month" are counted the same way.
- The 1-question survey will overrepresent engaged admins. Treat it as a trend signal, not an exact measurement.
- The button needs a keyboard focus state and an accessible label.
- Let CSMs at the accounts that requested this know when it reaches 100%. It's a cheap goodwill win.

## Missing voices
- **Customer (finance admin):** "Great, but will the file open cleanly in Excel, and does it have everything I reconcile against?" (risks 3 and 4)
- **Support:** "Once export exists, the next tickets will be 'my CSV looks wrong.' Give us a macro for encoding and date issues." (risk 3)
- **Security / Legal:** "Permissions are covered. Formula injection and emailed files are separate questions." (risk 1, Also noted)
- **Payments-page owners:** "You're sharing our export service at month-end. Who gets paged?" (risk 2)
- **Sales / CS:** "140 customers asked for this. Tell me when it ships so I can close the loop with them."
- **Finance (internal):** No concerns. Effort is low and no new infrastructure is needed.

## Ethics & Trust Check
- **Harm or exclusion:** None found. Export follows existing role permissions [input], so nobody gains new access. Accessibility is a minor item (Also noted).
- **Dark patterns:** None. The metric goes down only when users genuinely save time.
- **Data:** Only data the user can already see goes into the file [input]. Users won't be surprised by what's in it. What could surprise them is where it ends up: emailed files and formula injection (risk 1).

## Riskiest assumption
Exporting only the columns already on screen is enough for admins to stop copying by hand. **Cheapest test:** a 15-minute sample-file check with 3–4 of the admins you already interviewed.

## Verdict
**Go.** There are no `Error` findings. Start the 10% rollout as planned. Risks 1 and 2 have owners and should be closed before moving from 10% to 100%. Risk 1 is a quick check that is probably already handled. Risks 3 and 4 can run alongside the rollout.

## Blind spots
- I had no access to the export service's code or config, so I couldn't confirm escaping, encoding or email delivery.
- I don't know which columns the invoice list shows, or whether users can configure them.
- I have no data on account size or how many accounts will hit the 10,000-row email path.
- I haven't seen the security review's scope, the help article or the macro.

## Open questions
- Did the security review cover file contents and email delivery, or only permissions?
- How many accounts regularly have more than 10,000 invoices in a filtered view?
- How are "export" support tickets tagged today?

## Assumptions I made
- [assumption] Most admins open the CSV in Excel or Google Sheets.
- [assumption] The security review covered role permissions but not CSV formula injection.
- [assumption] Most reconciliation exports happen in the same few days around month-end.
- [assumption] The payments-page export service hasn't been tested at month-end volume across all accounts.
- [assumption] The reused service sends large exports as an expiring link, not an attachment.
- [assumption] Invoice fields such as customer name and memo can contain free text that users type.