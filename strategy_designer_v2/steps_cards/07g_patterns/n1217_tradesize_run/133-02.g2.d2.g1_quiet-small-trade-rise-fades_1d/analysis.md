---
line: 7.g patterns
backtest: 133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d
idea tested: 133-02.g2.d2.g1_quiet-small-trade-rise-fades
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4261 USD
---
## Findings
- **F1:** The tested idea's quiet small-trade rises show no fade. On the 10-day grid, the 66 cases of the situation (3-day rise, 3-day trade size below its 30-day norm, trade count at or under its norm) ended 1.6 % below the coin's 10-day drift of 3.45 %, with t -0.57. Bars where the book was short ended 3.3 % above drift (t 1.17, 165 cases), so the coin rose more than usual while the book was short.
- **F2:** The brief's crowd situation continues rather than reverses. Over the next 10 days, 3-day moves made with trade count above its prior 30-day norm and average trade size below its norm were followed by an excess move in their own direction of +14.7 % (t 2.68 by day, 91 cases on 45 days). Moves with trade size above its norm, the "whale" case, gave -0.2 % (t -0.13, 210 cases on 95 days).
- **F3:** Continuation is graded by the trade-count surge. The excess 10-day move in the direction of the 3-day move was -0.7 %, +0.9 % and +1.0 % in the three lowest quintiles of the 3-day trade count against its prior 30-day mean. It rose to +7.5 % (t 2.17, 90 cases on 57 days) and +10.0 % (t 2.31, 90 cases on 38 days) in the two highest.
- **F4:** Inside the top count-surge quintile, the continuation comes from shrinking trade sizes. With trade size below its norm the excess was +18.2 % (t 2.48, 49 cases on 24 days); with trade size above its norm it was +0.2 % (t 0.08, 41 cases on 27 days).
- **F5:** The count-surge continuation points the same way in both halves of the explore windows and on both sides of the move. It was +6.4 % in w14 and earlier (t 1.10, 37 cases) and +12.4 % in w15 to w18 (t 2.00, 53 cases); +11.4 % after rises (t 1.80) and +6.9 % after falls (t 1.60). It is strongest in a rising trend (+21.2 %, t 1.97, 29 cases), a long case already held by the regime map ("crowd up burst in uptrend", "rising crowd burst rise continues").
- **F6:** The book lost where coins kept rising. Its mean gain per in-position coin-day was -30.5 bps in rising with unsettled agitation, -20.7 bps in rising agitated and -57.6 bps with no regime yet. It gained +17.8 bps in choppy agitated and +31.2 bps in choppy calm.
- **F7:** Choppy-trend coins underperformed their drift over 10 days by 5.6 % (t -3.02 by day, 99 cases on 49 days). This is a regime-level level, not a graded situation, so it supports no idea here.
- **F8:** Saturday grid cases look like a big drop (-10.8 %, plain t -5.6), but day-clustered they rest on only 4 days in the later windows (t -2.10). With the many angles looked at, this is not distinguishable from chance.

## Ideas
- `133-02.g2.d2.g1.g1_crowd-burst-move-continues` (from F2, F3, F4, F5): A coin's three-day move made while its number of trades rises above its own 30-day norm and its average trade size falls below its own 30-day norm continues in the same direction over the following 10 days. The larger the jump in trade count, the larger the continuation.
- `133-02.g2.d2.g1.g2_trade-count-surge-continuation` (from F3, F5, F6): The more a coin's three-day trade count exceeds its own 30-day norm, the further its three-day move carries on over the next 10 days, beyond the coin's normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
