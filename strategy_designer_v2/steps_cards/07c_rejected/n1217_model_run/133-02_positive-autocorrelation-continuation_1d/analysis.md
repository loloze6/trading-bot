---
line: 7.c no effect
backtest: 133-02_positive-autocorrelation-continuation_1d
idea tested: 133-02_positive-autocorrelation-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4103 USD
---
## Findings
- **F1:** Where the strategy's own detector found a positive 60-day lag-one autocorrelation, the next day reversed the last day's direction instead of following it: the next-day excess return signed by the last day was -0.50 % (t -2.09, day-clustered, 2647 cases, 43.7 % of cases going the last day's way), against -0.08 % (t -0.86, 7400 cases) on the other days.
- **F2:** The fitted coefficient does not persist: a 60-day autocorrelation against the next 60-day one correlates at -0.09 (66 non-overlapping pairs), and the two share a sign only 64 % of the time.
- **F3:** Continuation does not grow with the coefficient. Sorted by the coin's own 60-day autocorrelation, the signed next-day excess return is +0.06 % for 0 to 0.05 (762 cases), -0.80 % for 0.05 to 0.15 (t -3.11, 722 cases) and +0.13 % above 0.15 (t 0.21, 258 cases).
- **F4:** What the market did instead is a one-sided rebound. Weighting by the move's size in 60-day standard deviations, a down day was followed by +0.81 % of reversal the next day (t 2.44, 4240 cases on 1323 days), while an up day was followed by -0.17 % (t -0.62, 4211 cases).
- **F5:** The rebound depends on the trend regime: next-day reversal is +0.93 % in choppy markets (t 2.10, 2035 cases), +0.44 % in falling markets (t 2.03, 2659 cases) and -0.15 % in rising markets (t -0.44, 3757 cases).
- **F6:** When the autocorrelation is positive, the reversal is again carried by down days: +1.44 % after a down day (t 1.83, 859 cases on 514 days) against +0.11 % after an up day (t 0.14, 883 cases).
- **F7:** The reversal is short-lived and grows weakly with the move's size. Over all days it is +0.31 % at 1 day (t 1.43, 8451 cases), +0.48 % at 2 days (t 1.38, 4204 cases) and -0.20 % at 3 days (t -0.26). By size quartile of the move it reads +0.25 %, +0.14 %, +0.49 % and +0.27 % (t 1.78, 0.98, 1.91, 0.81).
- **F8:** The in-regime reversal got stronger in later windows: the signed continuation was -0.03 % in w1-6 (t -0.12, 472 cases), -0.30 % in w7-12 (t -1.09, 937 cases) and -0.83 % in w13-18 (t -1.83, 1238 cases).

## Ideas
- `133-02.c1_positive-autocorrelation-day-reverses` (from F1, F2, F3, F8): When a coin's rolling 60-day lag-one autocorrelation of daily returns is positive, the next day moves against the last day's move, and the reversal is larger the larger the last day's move in its 60-day standard deviations.
- `133-02.c2_positive-autocorrelation-down-day-rebound` (from F4, F5, F6, F7): When a coin's rolling 60-day lag-one autocorrelation of daily returns is positive and the last day fell, the coin rises over the next day, more so the larger that day's fall in its 60-day standard deviations, in a choppy market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
