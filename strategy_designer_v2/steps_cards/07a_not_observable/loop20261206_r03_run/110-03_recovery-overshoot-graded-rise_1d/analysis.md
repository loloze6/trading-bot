---
line: 7.a not observable
backtest: 110-03_recovery-overshoot-graded-rise_1d
idea tested: 110-03_recovery-overshoot-graded-rise
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.4907 USD
---
## Findings
- **F1:** The idea's situation in its own regime is very rare: across 7,186 coin-days on 6 coins in w1 to w18, the coin was in a rising agitated market on 1,834 days, and the situation (largest one-day fall of the last 5 days at least 2 usual moves, close above every close of the 5 days before) occurred in that regime on only 1 of them, an ETH bar in w16.
- **F2:** The situation is rare in every regime, not just this one: it occurred on 13 of 7,186 coin-days (0.18 %), and the per-window counts never exceeded 3 (w12).
- **F3:** The bottleneck is the recovery, not the fall: falls of at least 2 usual moves occurred on 666 coin-days (122 of them in rising agitated markets), yet only 13 of those were followed by a close above the prior 5-day closing high.
- **F4:** The plan needed 30 distinct days with cases; the test got 2 days and 3 cases, and the forecast was positive on only 5 bars of 7,186, so the strongly negative t (-4.68, -8.16 % per case) rests on 2 days and says nothing.
- **F5:** The regime is often unreadable, which shrinks usable days further: the agitation was `unknown` on 12 % (BTC) to 29 % (ATOM) of each coin's bars, and three explore windows (w8, w9, w10, 1,215 bars) had no rising agitated day.
- **F6:** No available data reaches the minimum. All 19 coins on all folds give roughly 9,000 rising agitated coin-days (the 25.5 % regime share seen here). At the rate seen in this regime (1 per 1,834) that yields about 5 cases. Even at the all-regime rate of 0.18 % it yields about 16, still under the 30 days required.
- **F7:** Hourly bars would not close the gap. The idea's times are in days, so cases are read once per 5-day grid cell and can only fall on distinct calendar days. The hourly files end in 2025, so they add no calendar days, and checking the situation every hour cannot multiply the days by the factor of about 2 to 6 still missing.

## Ideas
- No ideas: The plan needs 30 distinct days with cases, but at the observed rates (1 per 1,834 rising agitated coin-days, 0.18 % at best) all 19 coins on all folds would give only about 5 to 16, and no other bar size adds calendar days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
