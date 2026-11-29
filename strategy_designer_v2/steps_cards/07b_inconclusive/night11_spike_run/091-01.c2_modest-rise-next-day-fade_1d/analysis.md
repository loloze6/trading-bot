---
line: 7.b inconclusive
backtest: 091-01.c2_modest-rise-next-day-fade_1d
idea tested: 091-01.c2_modest-rise-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2183 USD
---
## Findings
- **F1:** The test's main measure is on the side the idea predicts but short of the bar. The mean short-side next-day move beyond the coin's drift is +0.19 % (t 1.48, cases pooled by day, 5,398 cases on 1,500 days), and its size is +0.27 % unusual move (t 1.93, 1,325 days, strength 0.050).
- **F2:** The effect is graded in the direction the idea states. On the explore half's case bars, by quintile of the scaled rise, the next-day short-side move is +0.60 %, +0.79 %, +0.51 %, +0.24 % and −0.01 % (t 1.33, 1.77, 1.25, 0.65, −0.02; about 265 cases each; mean rise 0.09, 0.26, 0.48, 0.78 and 1.67 usual moves). This matches step 5's supporting Welch t of −2.48.
- **F3:** The effect is spread thinly rather than living in one place, so the problem is too few cases for its size. 7 of 10 coins are positive, but only LTC (+0.69 %, t 2.74, 329 cases) and XMR (+0.75 %, t 2.39, 273 cases) reach t 2. 13 of 17 explore windows are positive, with the best at w15 (t 2.00).
- **F4:** Splitting by the depth of the 60-day fall does not isolate the effect. Shallow falls (mean −17 %) give +0.62 % (t 2.06, 314 cases), middle falls (−30 %) give +0.39 % (t 1.00) and the deepest (−47 %) give +0.18 % (t 0.31). Every tercile is positive, so narrowing would only cut cases.
- **F5:** The move shows on the idea's own one-day horizon only. On falling up days on a non-overlapping grid, the smallest-rise tercile gives +0.72 % at 1 day (t 1.76, 312 cases). Over 2, 3 and 5 days the same tercile gives +0.10 %, −1.08 % and −1.09 % (t 0.11, −1.25, −0.72).
- **F6:** Modest up days in falling markets are followed by a weaker next day than down days in the same markets. On down days the short-side next-day move is −0.07 % (t −0.25, 1,037 cases), against +0.40 % (t 1.33, 934 cases) on all up days.
- **F7:** The size is below what a trade costs. The total move per case is +0.19 % and the unusual move +0.27 %, against 0.32 % per trade (0.6 and 0.8 times). The book lost −3.5 % a year with a Sharpe of −0.29.

## Ideas
- `091-01.c2.b1_modest-rise-fade-more-coins` (from F1, F2, F3, F4): In a falling market, the smaller a coin's one-day rise in its usual daily moves (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
