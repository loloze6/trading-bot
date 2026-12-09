---
line: 7.c no effect
backtest: 114-01.b1.e2_agitated-smooth-rise-continues_1d
idea tested: 114-01.b1.e2_agitated-smooth-rise-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4103 USD
---
## Findings
- **F1:** Across all coins, on agitated 14-day grid cases, grading on 28-day rise times smoothness predicts nothing: slope 0.005, t 0.17 (180 cases, 73 days). It predicts nothing at 7 days either (t -0.91, 385 cases) or at 28 days (t -0.30, 87 cases). This matches step 5's t of 0.13 and its unusual move of +0.65 % per case (t 0.52), against a total move of +2.66 % of which +2.01 % is the coins' normal drift, so the book's profit is mostly the drift.
- **F2:** The mirror side carries the effect in agitated markets. There, the stronger and smoother the 28-day fall, the lower the next 14-day excess return: slope -0.077, t -2.58 (180 cases, 73 days). Over the next 28 days the slope is -0.166, t -2.88 (90 cases, 37 days). In calm markets the same grading is flat: t -0.02 at 14 days, +0.76 at 28 days.
- **F3:** The fall grading is monotonic among agitated 28-day falls over the next 14 days. The excess return is +2.5 % in the weakest tercile of fall-times-smoothness (22 cases), +0.5 % in the middle (34) and -5.9 % in the strongest (25). The strongest tercile's total move is -1.3 %, against a trade cost of 0.30 %.
- **F4:** The fall grading points the same way on most of the data, all regimes together, 14 days. It is negative on all 6 coins with enough cases (t from -0.36 on BTC to -1.58 on ZEC) and in 5 of 6 years (2018 the exception, t +1.12). Smoothness alone does not separate from fall size, though: on falls, the coefficients are |return| t -0.48 and |efficiency| t -0.66.
- **F5:** Smoothness does not grade rises in agitated markets over the next 14 days. The smoothest tercile of rises earns +0.7 % excess (32 cases), against +10.7 % for the middle tercile (31) and +5.3 % for the choppiest (36). Agitated rises as a whole carry +5.5 % mean excess, but grading by signed signal inside them gives t -0.43 (99 cases).

## Ideas
- `114-01.b1.e2.c1_agitated-smooth-fall-continues` (from F2, F3, F4): In an agitated market, the more a coin has fallen over the past 28 days and the more smoothly it fell, the more it keeps falling over the next 14 days.
- `114-01.b1.e2.c2_agitated-smooth-fall-month` (from F2, F4): In an agitated market, the more a coin has fallen over the past 28 days and the more smoothly it fell, the more it keeps falling over the next 28 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
