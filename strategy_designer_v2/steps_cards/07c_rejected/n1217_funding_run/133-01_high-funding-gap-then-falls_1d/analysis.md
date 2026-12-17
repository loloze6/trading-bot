---
line: 7.c no effect
backtest: 133-01_high-funding-gap-then-falls_1d
idea tested: 133-01_high-funding-gap-then-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3824 USD
---
## Findings
- **F1:** Over the plan's 7-day horizon the market did the opposite of the idea: on the non-overlapping 7-day grid, the 7-day excess return rises steadily with the funding gap across quintiles: -2.42 % (t -1.40), -1.52 %, +0.14 %, +1.19 %, +2.61 % (t 1.01), with mean gaps of -14.1, -5.7, -2.2, +2.0 and +19.5 (about 109 cases each, 544 in all); the verdict's short-side weighted mean was -1.44 % (t -1.35, 1,645 cases).
- **F2:** At 7 to 10 days this continuation is real in direction but not sure. Funding above its 90-day mean is followed by +2.08 % excess over 7 days (t 0.64, 185 cases) and +4.33 % over 10 days (t 1.14, 136 cases). Funding below it is followed by -1.07 % and -2.44 %. The graded continuation has t 0.74 at 7 days and 1.56 at 10 days, on 68 and 47 grid days.
- **F3:** Most of the 7-day continuation is the coin's own recent momentum. The gap rises with the past 7-day return (Spearman 0.45). In a joint regression of the 7-day excess on both, the gap keeps a positive slope (0.0027 per unit, t 2.86, not day-clustered) and the past 7-day return gets -0.057 (t -1.06).
- **F4:** The continuation is not consistent across windows or coins. Its 7-day mean is -1.6 % in w15, +1.4 % in w16, +3.7 % in w17 and +1.2 % in w18. It is positive on 8 of 10 coins, with shares of positive cases of only 0.49 to 0.62. By trend it is +2.6 % in choppy (t 1.52), +1.4 % in rising (t 0.53) and -0.5 % in falling (t -0.21).
- **F5:** At 21 days the idea's own direction appears. Funding above its 90-day mean is followed by -16.0 % excess return over 21 days (t -3.06), but on only 46 cases on 20 grid days, against +6.5 % (t 0.64) when funding is below its mean. The gap's rank correlation with the 21-day excess is -0.15 (p 0.05).
- **F6:** The 21-day fall is clearer on the raw funding level. Its rank correlation with the 21-day excess is -0.35 (p 0.000006, 160 cases). The top fifth by funding is followed by mean excess returns of -32 %, -18 %, -46 % and -25 % in w15 to w18, and is negative on 9 of 10 coins. These come from few distinct dates, so a shared market fall may carry them.
- **F7:** The idea's size cannot pay this cost. The verdict measures an unusual move of -0.50 % per case over 7 days (t -1.10, 904 days; strength -0.029) against a trade cost of 0.33 %. The book lost: Sharpe -1.01, yearly return -34.4 %.

## Ideas
- `133-01.c1_high-funding-gap-slow-unwind` (from F5, F6, F1): The further a coin's average funding rate over the last day sits above its own average over the past 90 days, the more its price falls over the next 21 days.
- `133-01.c2_funding-gap-short-term-continuation` (from F1, F2, F3): The further a coin's average funding rate over the last day sits above its own average over the past 90 days, the more its price rises over the next 10 days, and the further below, the more it falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
