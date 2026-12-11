# 🕵️ Pre-Mortem: CSV export for the invoice list

**What's strong:** [input] The problem is backed by support data and interviews, the scope is small and reversible, non-goals are explicit, it reuses an existing export service, and support and security have already reviewed it. This is a well-prepared plan.

**Premise:** It's six months from now and this didn't deliver. Why?

| # | Severity | Failure mode | Category | Likelihood | Impact | Mitigation or test | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Warning | Admins export, but still reformat columns by hand, so time saved is small | Value | Low | Medium | Ask 3 admins to try the export on real data during the 10% rollout | PM |
| 2 | Info | Very large accounts hit the 10,000-row limit often and rely on the email path | Usability | Low | Low | Track share of exports that go to email; revisit if > 20% | PM |

## Missing voices
None significant. Support, security, and engineering have reviewed. [input]

## Riskiest assumption
[assumption] The on-screen columns are the ones admins need for reconciliation. Cheapest test: the 3-admin check above.

## Verdict
**Go.** No blocking issues. Ship behind the flag as planned.

**Confidence:** High. Support data, interviews, and the security review are all in the brief `[input]`. The riskiest assumption (the right columns) doesn't change the call: if it's wrong, the fix is small and the export is still useful.

## Blind spots
- I haven't seen the actual column list or designs.

## Assumptions I made
- [assumption] The existing export service has handled similar volumes on the payments page without issues.
