---
line: 7.b inconclusive
backtest: 114-06.c1_steady-deep-fall-continues_1d
idea tested: 114-06.c1_steady-deep-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 3.7550 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is too small to separate from zero: the main slope is +0.0039 with a date-clustered t of 1.03 (562 active cases on 102 dates), and the unusual move is +1.60 % per 28-day case (t 0.99 over 453 days), only 0.024 of the coins' usual 28-day move of 29.90 %.
- **F2:** The coins' own rise swamps the idea's small edge. The normal drift on the short side is -5.16 % per case, so a case's total move is -3.56 %, about 12 times the 0.30 % cost of a trade. The book lost -36.9 % a year (Sharpe -1.08, Sharpe minus holding's -2.04).
- **F3:** The effect is missing while the coin is in a falling trend and present otherwise. At 7 days, continuation on the forecast has a slope of -0.0014 (t -0.65, 512 cases, 149 dates) in a falling trend, against +0.0051 (t 2.60, 1104 cases, 293 dates) in a rising or choppy trend. At 28 days the same split gives t -0.27 (117 cases) against t 1.28 (259 cases).
- **F4:** Outside a falling trend the smoothness of the fall carries the effect, not its depth. At 7 days, with both components in one regression, the smoothness slope has t 2.56 and the depth slope t 0.10 (1104 cases). Inside a falling trend at 28 days the smoothness slope is -0.012 (t -1.24).
- **F5:** Active short cases continue at 7 days in a rising trend (+3.89 % beyond drift, t 3.54, 209 cases) and in a choppy trend (+3.22 %, t 3.24, 203 cases), but not in a falling one (-0.48 %, t -0.55, 331 cases). At 28 days, falling agitated cases go the wrong way: -15.6 % (t -1.90, 15 cases).
- **F6:** In rising and choppy trends, the 7-day continuation is positive in 5 of 6 years: 2018 +6.1 % (t 2.73), 2020 +5.1 % (t 3.01), 2021 +4.5 % (t 3.45). 2017 goes the other way at -2.7 % (t -1.27).
- **F7:** The 7-day continuation rests on a few coins. DOGE gives +13.7 % (t 5.39, 24 cases), XRP +6.5 % (t 3.00) and ZEC +5.9 % (t 2.87), while BTC gives only +0.9 % (t 0.59, 78 cases).
- **F8:** Inside the active cases the move is weakly graded:
- **F9:** Half the test's coins add little data: AAVE, FIL and GRT have 2 explore windows each, CRV 3, TRX 4 and DOGE 5. The available data has further coins with full folds A and D (ETH and ADA in all folds; LINK, AVAX, SOL, INJ, NEAR and others in A and D) that the test did not use.

## Ideas
- `114-06.c1.b1_steady-deep-fall-more-coins` (from F1, F2, F9): The deeper a coin's 28-day fall and the more of it came in many small down days rather than a few large drops, the further the coin keeps falling over the next 28 days.
- `114-06.c1.b2_steady-pullback-continues-briefly` (from F3, F4, F5, F6, F7, F8): In a rising market, the deeper a coin's 28-day fall and the more of it came in many small down days rather than a few large drops, the further the coin keeps falling over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
