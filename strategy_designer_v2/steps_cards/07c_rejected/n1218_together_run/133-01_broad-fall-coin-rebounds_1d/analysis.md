---
line: 7.c no effect
backtest: 133-01_broad-fall-coin-rebounds_1d
idea tested: 133-01_broad-fall-coin-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6231 USD
---
## Findings
- **F1:** Over the plan's 5-day horizon, the coin's 3-day falls made while 75–100 % of the other coins also fell did not rebound: they kept falling, with an unusual move of -2.17 % (t -1.81, 400 cases on 119 days). The falls where 0–25 % of the others fell moved +0.68 % (t 0.42, 79 cases on 64 days). The brief's contrast points the other way from the theory, and it cannot be told from zero.
- **F2:** The continued fall after broad falls sits in the calm agitation regime. With 90–100 % of the others falling, the unusual 5-day move was -3.95 % in calm (t -2.58, 116 cases on 55 days), +0.14 % in agitated (t 0.07, 87 cases on 46 days) and -2.34 % in unknown (t -1.29). Across all broad falls it was -3.59 % in calm (t -2.85, 146 cases on 65 days).
- **F3:** In calm, the broad-fall continuation pointed the same way in every year of the explore half: 2018 -5.1 % (t -1.72), 2019 -4.4 % (t -1.80), 2020 -2.2 % (t -0.78), 2021 -1.7 % (t -0.89). It also pointed the same way on every coin with enough cases: LTC -4.3 % (t -2.55), XMR -4.7 % (t -2.68), BCH -2.0 % (t -0.98).
- **F4:** Measured against the other coins' mean move over the same 5 days, the broad-fall coins moved almost exactly with the market: +0.04 % at 75–100 % breadth (t 0.28), and -0.63 % at 90–100 % breadth in calm (t -0.59). What follows a broad fall is the whole market drifting lower; the coin does not give back its own share.
- **F5:** Inside falls, the drop got larger as breadth rose, against the idea's grading. The slope of the unusual 5-day move on the share of other coins falling was -0.041 per unit of share (t -1.64, 633 cases on 239 days). The mean moved from +0.50 % at ≤50 % breadth to -2.26 % at 90–100 %.
- **F6:** Fall depth did not grade the rebound. Among broad falls, the slope on the 3-day return was -0.158 (t -1.06), and the depth quartiles were mixed: deepest +0.31 %, shallowest -2.66 % (t -2.08).
- **F7:** The continuation after broad falls held at other lookbacks and horizons, though no single cell was strong. With a 5-day lookback and ≥75 % breadth, the unusual move was -1.30 % over 3 days (t -1.45), -1.80 % over 5 days (t -1.32) and -3.26 % over 10 days (t -1.07). With a 3-day lookback over 3 days it was -0.78 % (t -1.06).
- **F8:** Broad rises showed no reversal, which the theory also predicts. After a 3-day rise with ≤25 % of others falling, the unusual 5-day move was +0.60 % (t 0.34) and the 10-day move +2.62 % (t 0.85).
- **F9:** In calm, the continued fall of -3.95 % per case over 5 days is about 12 times the 0.33 % cost of a trade, so if it holds, its size could pay for a short book.

## Ideas
- `133-01.c1_calm-broad-falls-continue` (from F1, F2, F3, F5, F9): In a calm market, when a coin has fallen over the last 3 days while most of the run's coins fell with it, it keeps falling over the next 5 days. The further fall is larger the larger the share of coins that fell alongside it.
- `133-01.c2_calm-broad-week-falls-extend` (from F2, F5, F7): In a calm market, when a coin has fallen over the last 5 days while most of the run's coins fell with it, it keeps falling over the next 10 days. The further fall is larger the larger the share of coins that fell alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
