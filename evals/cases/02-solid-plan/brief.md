# Brief: CSV export for the invoice list (fictional)

**This is a deliberately solid plan.** The right review finds little or nothing serious to fix.

Ledgerly is a B2B invoicing tool. PRD summary, written by the PM:

- **Problem:** Finance admins at mid-size customers copy invoice lists into spreadsheets by hand every month for reconciliation. 140 customer requests in the last 6 months [support data]; 11 of 12 interviewed admins do this monthly and it takes 30–60 minutes each time.
- **Outcome:** Reduce "export" support tickets from ~25/month to under 5, and cut monthly reconciliation time (measured via a 1-question in-app survey; baseline 42 minutes median).
- **Solution (v1):** An "Export CSV" button on the existing invoice list. Exports the current filtered view, up to 10,000 rows, with the same columns shown on screen. Larger exports are emailed as a file.
- **Non-goals:** No scheduled exports, no Excel format, no new columns, no API changes.
- **Guardrails:** Invoice list page load time (p95) must not rise more than 100 ms; no PII beyond what the user can already see.
- **Rollout:** Behind a feature flag. 10% of accounts for one week, then 100%. Instant rollback via the flag.
- **Effort:** 1 engineer, 1.5 weeks. Reuses the existing report-export service already used for the payments page.
- **Support:** Help article and macro drafted; support lead has reviewed.
- **Permissions:** Export respects existing role permissions; reviewed by the security team.
