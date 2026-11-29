# Pre-Mortem: CSV export for the invoice list (Ledgerly)

Premise: It is 29 May 2027. This initiative failed. Why?

**What's strong:** This is a well-built plan. The problem is backed by evidence from two sources: 140 requests [input] and 11 of 12 interviewed admins [input]. The outcome metrics have real baselines (~25 tickets/month, 42 min median) [input]. Scope is tight and the non-goals are explicit. It reuses an export service that already runs in production [input]. It has a page-load guardrail, a flagged rollout with instant rollback, and sign-off from support and security [input]. I found no failure mode likely enough to stop the launch. What follows are small, cheap items to close during the 1.5-week build.

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | **CSV/formula injection.** Some on-screen fields are entered by customers or end clients, such as customer name, memo or reference. A value starting with `=`, `+`, `-` or `@` runs as a formula when an admin opens the file in Excel. The security review covered role permissions [input]. I don't know whether it covered the file contents [assumption]. | ethics / feasibility | Medium | High (security incident involving a finance user's machine) | Check whether the payments export service already escapes these values. If it doesn't, prefix a `'` to cells that start with those characters. Add a unit test with a malicious invoice name. Ask security to confirm this was in scope. | Eng + Security |
| 2 | Warning | **The file "works" but doesn't save time.** Admins open it in Excel [assumption: most do; Excel export is a non-goal]. Excel then breaks it: non-ASCII customer names get garbled (no UTF-8 BOM), invoice numbers lose leading zeros, dates switch day and month, and amounts have currency symbols attached so they become text. Admins clean the file up by hand, and the 42-minute median barely moves. | usability / value | Medium | Medium (misses the reconciliation-time outcome) | Have 3 of the 12 interviewed admins test a real export in their own spreadsheet tool before the flag goes to 10%. Write UTF-8 with a BOM, export amounts as raw numbers with currency in its own column, and use ISO dates. | PM + Eng |
| 3 | Warning | **Month-end load spike goes untested.** Reconciliation happens monthly [input], so exports will bunch up on the last and first days of the month. The 10% week may not include a month-end [assumption], so the shared report-export service (which also serves the payments page [input]) first meets peak load at 100%. That queues or slows payments exports too. | feasibility | Medium | Medium (two features degrade at once) | Schedule the 10% week to cover a month-end, or load-test at month-end volume × 100% of accounts. Add queue depth and export latency alerts alongside the p95 page-load guardrail. | Eng |
| 4 | Warning | **Emailed exports leave the permission boundary.** Exports over 10,000 rows go out as an email file [input]. Attachments get forwarded, sit in inboxes indefinitely, may break mail size limits, or go to a stale address. That weakens the "no PII beyond what the user can see" guardrail [input] once the file is out of the app. | ethics / viability | Low–Medium | Medium | Send an authenticated, expiring download link instead of an attachment, and only to the requesting user's verified email. Log every export (who, when, filter, row count) for audit. | Eng + Security |

**Also noted:** ticket mix may shift from "how do I export" to "export looks wrong", so tag both in support (Info) · a 1-question in-app survey will have low response and self-selection, so report n alongside the median (Info) · decide whether the export is the current page or all filtered rows, and label the button to match (Info) · make sure the button is keyboard-reachable and the "we'll email you" state is announced to screen readers (Info).

## Missing voices

- **Finance admin (customer):** "Please don't make me reformat it. Numbers should be numbers and dates should be dates."
- **Support:** "Already covered, which is good. But please add a tag for 'export output problems' so we can tell a success from a new kind of ticket."
- **Sales / CS:** "Larger accounts will ask straight away for scheduled exports and Excel. We need a line on when, if ever." Put this in the help article or the CS FAQ.
- **Legal / compliance:** "Do export logs exist if a customer asks who pulled their invoice data?" This is covered by the mitigation in #4.
- **Finance (internal):** No concern. Cost is low and reuses existing infrastructure.
- **Accessibility:** Minor. See Also noted.

## Riskiest assumption

That a CSV with the on-screen columns is clean enough to drop straight into an admin's reconciliation spreadsheet. **Cheapest test:** before the 10% rollout, send 3 interviewed admins a real export from their own account, watch them use it in their spreadsheet tool, and time it.

## Verdict

**Go.** There are no `Error` findings. Each of the four `Warning`s has an owner and a fix that fits in the 1.5-week estimate. Of the four, #1 (formula injection) is the one I'd most want checked before 100%. Send #2 and #3 back to the PM Spec Writer as acceptance criteria, and #3's rollout timing to the PM Launch Lead.

## Blind spots

- I haven't seen the actual list columns, so I can't tell which fields are user-entered (#1) or how they're formatted (#2).
- I don't know the current capacity or headroom of the report-export service.
- I don't know whether the security review covered file contents or only permissions.
- I have no data on account size, so I don't know how many accounts will hit the 10,000-row email path.

## Assumptions I made

- [assumption] Most admins open the CSV in Excel or Google Sheets, not a dedicated reconciliation tool.
- [assumption] Some on-screen columns hold free text that customers or end clients can edit.
- [assumption] The security review looked at role permissions, not CSV content escaping.
- [assumption] Export demand bunches up around month-end.
- [assumption] The 10% rollout week is not yet scheduled to include a month-end.
- [assumption] The large-export email currently sends an attachment rather than an expiring link.