---
line: 7.g patterns
backtest: 092-02_choppy-range-low-breakdown-fall_1d
idea tested: 092-02_choppy-range-low-breakdown-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4969 USD
---
## Findings
- **F1:** The book is mostly a short bet on the coins, not a timing bet. Its daily returns correlate -0.43 with the coins' own. Its worst tenth of days lost -1.40 % while the coins rose +6.29 %, and its best tenth gained +1.26 % while they fell -5.95 %. Six of its ten middle deciles earned 0.000 (flat). So its yearly return of -7.0 % is mostly the short side paying the coins' upward drift (normal drift in the case's direction -0.67 % per 5 days).
- **F2:** The tested closeness-to-the-low grading carries no size that would pay. Trades split by entry forecast lost -2.96 %, -5.26 %, -3.78 % and -2.83 % net per trade from the largest to the smallest quarter (about 145 trades each, won 29 to 32 %). The unusual move per case is +0.38 % (t 0.98), against a trade cost of 0.37 %.
- **F3:** In a choppy market (60-day return within ±10 %, 123 grid cases on 58 days), every measure of where the coin has gone over the past weeks points the same way as its next 5 days. The Spearman correlations with the next 5-day excess return are +0.32 for distance below the 30-day high (day-grouped t 1.94), +0.31 for the 20-day return (t 1.67), +0.27 for the 30-day return (t 1.46) and +0.19 for the 5-day return (t 1.44). The same measures in rising markets (286 cases) are -0.14 to +0.04, and in falling markets (324 cases) +0.00 to +0.09.
- **F4:** Inside the choppy cases the 5-day return sorts the next 5 days nearly in order. By quintile from the deepest fall to the largest rise, the excess return is -6.2 % (t -2.41), -4.3 % (t -2.13), +1.4 %, +5.8 % (t 2.21) and +15.0 %, about 25 cases each. By the 30-day return, the quintile that fell most (-42 % to -14 %) went on to lose -7.9 % more than usual (t -3.34), against +16.2 % for the quintile that rose most.
- **F5:** Over all profiles, the continuation holds only for moderate declines, not deep ones. The second quintile of the 5-day return (-8.6 % to -2.6 %) lost -3.2 % more than usual (t -4.26, 283 cases), while the deepest quintile gained +0.3 %. The second quintile of distance below the 30-day high (-32 % to -20 %) lost -3.7 % (t -4.49, 221 cases), while the deepest gained +0.3 %. This is an inverted shape, not a grading, so no idea is written from it.
- **F6:** Weekdays differ, but not reliably enough to act on. Over all cases, 5-day excess returns from Wednesday and Thursday closes were -2.6 % and -2.5 % (t -2.76 and -2.90, about 210 cases each), and from Monday and Friday +2.6 % and +2.7 % (t 2.47 and 2.39). Split into early and late windows, Wednesday is t -1.91 and -1.01 and Thursday t -1.13 and -1.03. No half reaches t 2, and a weekday is a condition, not a grading, so no idea is written from it.

## Ideas
- `092-02.g2_choppy-monthly-slide-keeps-falling` (from F3, F4, F1): In a choppy market, the larger a coin's fall over the past 30 days, the larger its further fall over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `092-02.g1_choppy-range-position-continuation` (from F3, F4): In a choppy market, the farther a coin's close is below its highest close of the past 30 days, the larger its fall over the next 5 days. The nearer it is to that high, the larger its rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
