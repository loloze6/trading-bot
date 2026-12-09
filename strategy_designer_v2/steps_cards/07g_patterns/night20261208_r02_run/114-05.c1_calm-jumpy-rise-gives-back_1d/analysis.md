---
line: 7.g patterns
backtest: 114-05.c1_calm-jumpy-rise-gives-back_1d
idea tested: 114-05.c1_calm-jumpy-rise-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3981 USD
---
## Findings
- **F1:** The book's loss comes from the coins' own drift, not from timing: on 2,608 coin-days in a position it lost 23.5 bps a day, of which 20.4 bps came from being short coins that rose on average and only 3.1 bps from timing (t -0.33).
- **F2:** Shorting in rising trends cost the most: the book lost 52.8 bps a day in a rising trend (t -3.16, 1,017 coin-days in a position), against 0.1 bps in a falling trend (t 0.01, 915) and -11.3 bps in a choppy trend (t -0.70, 676). The jumpy-rise short fought the continuation the map already holds in rising markets (23 rising calm long strategies).
- **F3:** The brief's own theme does not stand out on the 14-day grid. The coin's 28-day path efficiency predicts the 14-day excess return with t 1.73 over all 444 cases. Inside calm regimes the slope turns negative: choppy calm t -0.14, falling calm t -0.44, rising calm t -0.29. The lowest-efficiency quintile is the only clearly low one (-2.7 %, t -1.64), and the other quintiles are not monotone (Q3 +5.1 % t 1.67, Q4 +2.3 % t 0.77).
- **F4:** The share of a rise carried by the 3 top days gives no gradient. The low-share quartile shows +1.4 % excess (t 0.38, 58 cases) and the rest +3.0 % (t 1.42, 173 cases), the opposite of a give-back.
- **F5:** Short-horizon continuation is not stable across horizons or regimes. The 5-day z-scored return predicts the 3-day excess at t 3.77 overall and t 2.63 in falling calm, but at 7 days falling calm reads t -0.38. The day's close position predicts the 7-day excess at t 3.72 in rising agitated, but the 3-day excess only at t 0.61.
- **F6:** Weekday patterns appear on raw next-day returns but not on excess returns. Raw next-day returns into Friday and Saturday reach 51.8 bps (t 3.47) and 59.7 bps (t 4.26) on about 1,275 coin-days each. These counts treat the same day on several coins as separate cases, and drift is not removed. On the 3-day excess grid only the Saturday start reaches t 2.45, one of 7 weekdays tested.

## Ideas
- No ideas: Across about 80 tests, no pattern holds across horizons once the number of tests and the clustering of coins on the same day are counted. The angles were the theme's smoothness and top-day share, 1-day and 5-day returns, close position, volatility level, regime, weekday, and the book's gain split. The only clear result (F2) repeats the rising-market continuation the regime map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
