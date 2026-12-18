---
line: 7.c no effect
backtest: 133-03.c2_lone-rise-in-uptrend_1d
idea tested: 133-03.c2_lone-rise-in-uptrend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4379 USD
---
## Findings
- **F1:** A lone rise did not carry on more than a broad one in the rising regime. A 3-day rise with net breadth at or below 0 was followed by an unusual 10-day move of +5.80 % (t 0.62, 26 cases on 19 days). A 3-day rise with positive breadth was followed by +5.11 % (t 0.98, 75 cases on 44 days). Over all regimes the two were +1.98 % (t 0.49, 67 cases) and +1.25 % (t 0.50, 199 cases), so the brief's contrast is absent.
- **F2:** Neither grading the idea names shows up.
- **F3:** What the market did instead sits in the choppy regime. There a 3-day rise made with most coins rising was followed by an unusual move of -7.97 % over 15 days (t -2.79, 50 cases on 24 days). The same sign holds at -1.61 % over 10 days (t -0.67) and -3.92 % over 20 days (t -0.48). In the rising regime the same broad rise went on, at +5.11 % over 10 days (t 0.98) and +9.81 % over 15 days (t 0.77).
- **F4:** Broad 3-day falls showed no reliable rebound.
- **F5:** Using a 5-day window instead of 3 days did not change the picture. In the rising regime, lone 5-day rises gave +2.17 % over 10 days (t 0.23, 34 cases) against +4.54 % for broad ones (t 0.90, 74 cases). The book's Sharpe of 1.00 was 0.037 below holding the coins, so what it earned was the rising market's drift (+1.40 % per case), not the lone rise.

## Ideas
- `133-03.c2.c1_broad-rise-reverts-in-chop` (from F3, F1): In a choppy market, when a coin has risen over the last 3 days together with most of the run's coins, it gives part of that rise back over the next 15 days, and the give-back is larger the larger the share of coins that rose with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
