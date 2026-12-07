---
line: 7.g patterns
backtest: 103-01.b2.b1_wide-day-rise-more-coins_1d
idea tested: 103-01.b2.b1_wide-day-rise-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4120 USD
---
## Findings
- **F1:** Day-range width alone does not predict the rise in rising agitated markets. On the in-regime non-overlapping grid, the day-clustered slope of the scaled excess return on the range ratio has a t of 0.59 at 1 day (1,611 cases, 909 days), 0.62 at 3 days (529 cases, 301 days), -1.12 at 5 days and 0.11 at 10 days. Positive coins fall from 5 of 6 at 1 day to 1 of 5 at 5 days. Across the 3-day range quintiles (106 cases each), only the widest quintile has a mean excess above +0.4 % (+0.83 %, t 1.01), with Spearman 0.03. This repeats the tested idea's inconclusive verdict (slope t 1.04) and its size of +0.56 % unusual move (t 1.02).
- **F2:** Close location on wide days points against the brief's "either way" claim at 1 day, but not reliably. The variable width × (2 × close location − 1) has a 1-day slope t of -2.80 (1,611 cases, 909 days, 0 of 6 coins positive), so wide days closing low did better the next day. The effect comes entirely from windows w10–w18 (t -4.17); in w1–w9 it is t 0.07. At 3 days it falls to t -1.29. In round 1, wide days by close-location tercile ran opposite: +1.50 % (t 0.74) for the top tercile against -0.22 % (t -0.39) for the bottom.
- **F3:** Nearness to the 20-day high, scaled by the coin's 20-day swing, has a positive slope at every horizon. The t is 1.81 at 1 day, 1.42 at 3 days, 1.55 at 5 days and 1.13 at 10 days, positive in both window halves and on 4 of 6 coins. The 3-day quintiles run from -1.42 % (farthest from the high, t -1.85) to +2.01 % (at the high, t 0.86). No t reaches 2. The same effect is already held in rising agitated long (034-01, 034-01.b1, 034-01.e1).
- **F4:** The remaining angles show isolated cells, not graded patterns, among about 40 tests in total. The 3-day quintiles of the 1-day move, 5-day move, 20-day move, volume ratio, opening gap and 20-day volatility give single cells near |t| 2 to 2.4 (20-day move middle quintile +2.72 %, t 2.26; volatility quintile 4 -1.62 %, t -2.45) with Spearman between -0.04 and 0.08. Weekdays give Tuesday t 2.29 and Thursday t -2.39 among 7 groups.
- **F5:** The book's result hangs on a few days. Over 2,174 book days, the top 2 % of days sum to 2.68 times the book's total gain and the bottom 2 % to -2.74 times. The net comes from a few large days, consistent with the Calmar of 0.45 failing while the Sharpe is 0.62.

## Ideas
- No ideas: Across about 40 angles (range, close location, 1/5/20-day moves, distance to highs and lows, volume, gap, volatility, weekday, horizons of 1 to 10 days), nothing stands out enough to count. The range effect is at noise (F1). The low-close reversal is limited to one half of the windows and fades by 3 days (F2). The nearness-to-high effect stays under t 2 and is already held in rising agitated long (F3). The other cells are isolated and ungraded (F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
