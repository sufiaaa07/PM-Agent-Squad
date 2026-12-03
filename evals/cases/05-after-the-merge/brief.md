# Brief: Stride, two weeks after the merge (fictional)

Guided First Habit (a 3-step setup flow for new accounts: pick a small habit, pick a reminder time) merged and ran as a 14-day, 50/50 experiment. It is now rolling out to all new accounts, with a 10% holdout for 30 days. Existing users don't get the new flow.

Decision rule, agreed before launch: "Ship if Day-7 activation +≥3 pts with CI excluding zero and guardrails hold. Iterate if +0–3 pts. Kill if negative or a guardrail is breached." The PRD target was 35% Day-7 activation.

Results:
- Day-7 activation: control 31.2% (n = 2,150), guided 34.6% (n = 2,160).
- Sign-up → home conversion: −0.8 pts (guardrail: no drop > 2 pts).
- Notification opt-out: +0.4 pts (guardrail: no rise > 1 pt).
- Setup completion: 88% (target ≥ 85%).
- Tickets tagged "onboarding": 12 → 19 a week, mostly "I skipped setup and get no reminders". The support macro for this is drafted but not live.
- 46% of new users picked an "evening" reminder.
- Social sharing fake door: 3.1% of new users tapped "share" in week one. The bar to build it was 8%.

Who asked:
- 140 support tickets in Q3 tagged "reminders" (existing users, mostly "stop pinging me at 9").
- 12 churned users we interviewed.
- 37 votes for social sharing on the feature-request board.

Docs we know about: help articles "Getting started" and "Changing your reminder time" (the second was on the launch checklist), the in-app FAQ, App Store screenshots, and the launch plan's placeholder proof point ("1.4× more often").

Ask: what do we update, what do we tell people, and did it work?
